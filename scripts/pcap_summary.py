#!/usr/bin/env python3
"""Summarize FakeNet-NG / tcpdump packet captures from a malware run.

For each capture: time range, packet count, DNS names asked for, TLS server
names (SNI), HTTP requests, DHCP requests and replies (a reply would mean a
real network answered, i.e. broken isolation), ICMP unreachable messages, and
TCP connections made straight to a public IP address without a DNS lookup
(hard-coded C2 addresses show up here). Names and IPs that are not routine
Windows traffic are defanged (example[.]com, 203.0.113[.]5).

Usage:
  python3 pcap_summary.py OUT.md LABEL=capture.pcap [LABEL2=capture2.pcap ...]

Append @FROM or @FROM~TO (UTC, "YYYY-MM-DD HH:MM:SS") to a capture to keep only
packets in that window, e.g. "VM run 3=vm.pcap@2026-10-28 01:15:32". Useful when
FakeNet-NG kept appending to one capture across snapshot reverts.

Requires: dpkt (pip install dpkt)
"""
import collections
import datetime as dt
import socket
import struct
import sys

import dpkt

from scrub import defang_ip, defang_name, is_benign_name, is_private_ip, Scrubber

FAKENET_DNS_ANSWER = "192.0.2.123"   # FakeNet-NG's default fake address


def ip_str(b):
    return socket.inet_ntop(socket.AF_INET if len(b) == 4 else socket.AF_INET6, b)


def sni(data):
    """Return the server name from a TLS ClientHello, or None."""
    try:
        if len(data) < 6 or data[0] != 0x16 or data[5] != 0x01:
            return None
        i = 9 + 2 + 32                         # record hdr(5) + hs hdr(4) + version + random
        i += 1 + data[i]                       # session id
        i += 2 + struct.unpack(">H", data[i:i + 2])[0]   # cipher suites
        i += 1 + data[i]                       # compression
        end = i + 2 + struct.unpack(">H", data[i:i + 2])[0]
        i += 2
        while i + 4 <= end:
            et, el = struct.unpack(">HH", data[i:i + 4])
            if et == 0:
                n = struct.unpack(">H", data[i + 7:i + 9])[0]
                return data[i + 9:i + 9 + n].decode("ascii", "replace")
            i += 4 + el
    except (IndexError, struct.error):
        pass
    return None


def summarize(path, t_from=None, t_to=None):
    st = dict(packets=0, first=None, last=None)
    dns_q = collections.Counter()
    resolved = set()
    snis, http = collections.Counter(), collections.Counter()
    dhcp_req = dhcp_rep = icmp_unreach = 0
    direct = collections.OrderedDict()     # (dst, port) -> (first time, count, first payload bytes)
    sources = collections.Counter()
    with open(path, "rb") as f:
        try:
            rd = dpkt.pcap.Reader(f)
        except ValueError:
            f.seek(0)
            rd = dpkt.pcapng.Reader(f)
        link = rd.datalink()
        for ts, buf in rd:
            if (t_from and ts < t_from) or (t_to and ts > t_to):
                continue
            st["packets"] += 1
            st["first"] = st["first"] or ts
            st["last"] = ts
            try:
                if link == dpkt.pcap.DLT_EN10MB:
                    ip = dpkt.ethernet.Ethernet(buf).data
                elif link in (dpkt.pcap.DLT_RAW, 101, 228):
                    ip = dpkt.ip.IP(buf)
                elif link == dpkt.pcap.DLT_NULL:
                    ip = dpkt.loopback.Loopback(buf).data
                else:
                    ip = dpkt.ip.IP(buf)
            except (dpkt.UnpackError, IndexError):
                continue
            if not isinstance(ip, dpkt.ip.IP):
                continue
            src, dst = ip_str(ip.src), ip_str(ip.dst)
            sources[src] += 1
            l4 = ip.data
            if isinstance(l4, dpkt.icmp.ICMP) and l4.type == 3:
                icmp_unreach += 1
            elif isinstance(l4, dpkt.udp.UDP):
                if 53 in (l4.sport, l4.dport):
                    try:
                        d = dpkt.dns.DNS(l4.data)
                        if d.qr == dpkt.dns.DNS_Q:
                            for q in d.qd:
                                dns_q[q.name.lower()] += 1
                        else:
                            for an in d.an:
                                if an.type == dpkt.dns.DNS_A:
                                    resolved.add(ip_str(an.rdata))
                    except (dpkt.UnpackError, IndexError):
                        pass
                elif l4.dport == 67:
                    dhcp_req += 1
                elif l4.dport == 68:
                    dhcp_rep += 1
            elif isinstance(l4, dpkt.tcp.TCP):
                data = bytes(l4.data)
                syn = (l4.flags & dpkt.tcp.TH_SYN) and not (l4.flags & dpkt.tcp.TH_ACK)
                if syn and not is_private_ip(dst) and dst != FAKENET_DNS_ANSWER and dst not in resolved:
                    k = (dst, l4.dport)
                    t0, n, pl = direct.get(k, (ts, 0, b""))
                    direct[k] = (t0, n + 1, pl)
                if data:
                    k = (dst, l4.dport)
                    if k in direct and not direct[k][2]:
                        t0, n, _ = direct[k]
                        direct[k] = (t0, n, data[:16])
                    name = sni(data)
                    if name:
                        snis[name.lower()] += 1
                    elif data[:4] in (b"GET ", b"POST", b"HEAD", b"PUT "):
                        try:
                            req = dpkt.http.Request(data)
                            http[f"{req.method} {req.headers.get('host', dst)}{req.uri[:80]}"] += 1
                        except (dpkt.UnpackError, dpkt.NeedData, ValueError):
                            pass
    return st, dns_q, snis, http, dhcp_req, dhcp_rep, icmp_unreach, direct, sources


def fmt_time(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S") if ts else "-"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out_path, pairs = sys.argv[1], [a.split("=", 1) for a in sys.argv[2:]]
    S = Scrubber()
    rows, sections = [], []
    def parse_t(x):
        return dt.datetime.strptime(x.strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc).timestamp() if x and x.strip() else None

    for label, path in pairs:
        t_from = t_to = None
        if "@" in path:
            path, win = path.split("@", 1)
            a, _, b = win.partition("~")
            t_from, t_to = parse_t(a), parse_t(b)
        st, dns_q, snis, http, dreq, drep, icmp, direct, sources = summarize(path, t_from, t_to)
        unusual = sorted({n for n in list(dns_q) + list(snis) if not is_benign_name(n)})
        mins = (st["last"] - st["first"]) / 60 if st["first"] else 0
        rows.append(f"| {label} | {fmt_time(st['first'])} | {fmt_time(st['last'])[11:]} | {mins:.1f} | "
                    f"{st['packets']:,} | {sum(dns_q.values())} | {len(unusual)} | {len(direct)} | "
                    f"{dreq} sent / **{drep}** received | {icmp} |")
        s = [f"\n## {label}\n", f"File: `{path.rsplit('/', 1)[-1].split('-', 1)[-1] if len(path.rsplit('/', 1)[-1].split('-', 1)[0]) == 8 else path.rsplit('/', 1)[-1]}`" +
             (f" (window from {fmt_time(t_from)}{' to ' + fmt_time(t_to) if t_to else ''} UTC)" if t_from else "") + "\n"]
        s.append("**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** " +
                 (", ".join(f"`{defang_ip(ip)}:{port}` at {fmt_time(t)[11:]} ({n} SYN; first bytes `{pl.hex()}`)"
                            for (ip, port), (t, n, pl) in direct.items()) or "none"))
        s.append("\n**Unusual DNS / TLS names (not routine Windows traffic):** " +
                 (", ".join(f"`{defang_name(n)}`" for n in unusual) or "none"))
        s.append("\n**Top DNS queries:**\n")
        s += [f"- {c} x `{S(defang_name(n))}`" for n, c in dns_q.most_common(10)] or ["- none"]
        s.append("\n**TLS server names:** " + (", ".join(f"`{defang_name(n)}` ({c})" for n, c in snis.most_common(10)) or "none"))
        s.append("\n**HTTP requests:**\n")
        s += [f"- {c} x {S(r)}" for r, c in http.most_common(8)] or ["- none"]
        s.append("\n**Packet sources:** " + ", ".join(f"`{defang_ip(ip)}` ({c})" for ip, c in sources.most_common(4)))
        sections.append("\n".join(s))
    head = ["# Packet capture summary\n",
            "Times are the capture clock (UTC). FakeNet-NG records some packets twice (before and after "
            "redirecting them), so counts can be double the real number of requests. A DHCP reply would "
            "mean a real network answered; 0 received supports isolation.\n",
            "| Run | Start | End | Minutes | Packets | DNS queries | Unusual names | Direct-IP connections | DHCP | ICMP unreachable |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    open(out_path, "w", encoding="utf-8").write("\n".join(head + rows + sections) + "\n")
    print("wrote", out_path)


if __name__ == "__main__":
    main()
