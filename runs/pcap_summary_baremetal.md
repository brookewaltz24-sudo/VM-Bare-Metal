# Packet capture summary

Times are the capture clock (UTC). FakeNet-NG records some packets twice (before and after redirecting them), so counts can be double the real number of requests. A DHCP reply would mean a real network answered; 0 received supports isolation.

| Run | Start | End | Minutes | Packets | DNS queries | Unusual names | Direct-IP connections | DHCP | ICMP unreachable |
|---|---|---|---|---|---|---|---|---|---|
| Run 1 / 007 | 2026-11-04 04:55:02 | 05:23:15 | 28.2 | 3,801 | 145 | 0 | 0 | 15 sent / **0** received | 5 |
| Run 2 / 009 | 2026-11-04 05:40:42 | 05:58:50 | 18.1 | 1,224 | 24 | 0 | 1 | 1 sent / **0** received | 0 |
| Run 3 / 001 | 2026-11-07 01:35:47 | 01:53:25 | 17.6 | 1,239 | 51 | 0 | 1 | 1 sent / **0** received | 0 |
| Run 4 / 002 | 2026-11-09 20:23:17 | 20:51:09 | 27.9 | 1,160 | 38 | 0 | 0 | 1 sent / **0** received | 0 |
| Run 5 / 003 | 2026-11-09 20:30:49 | 20:55:03 | 24.2 | 7,003 | 170 | 0 | 1 | 1 sent / **0** received | 1 |
| Run 6 / 006 | 2026-11-10 20:39:45 | 21:00:33 | 20.8 | 11,486 | 297 | 0 | 0 | 1 sent / **0** received | 4 |
| Run 7 / 005 | 2026-11-10 20:51:03 | 21:11:35 | 20.5 | 2,719 | 65 | 3 | 0 | 1 sent / **0** received | 0 |
| Run 8 / 004 | 2026-11-10 20:36:28 | 20:57:14 | 20.8 | 6,962 | 166 | 0 | 0 | 1 sent / **0** received | 2 |

## Run 1 / 007

File: `packets_20261103_205501.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 52 x `www.msftconnecttest.com`
- 24 x `ctldl.windowsupdate.com`
- 14 x `<host>.local`
- 12 x `wpad.nam.int.local`
- 12 x `slscr.update.microsoft.com`
- 8 x `settings-win.data.microsoft.com`
- 4 x `_ldap._tcp.dc._msdcs.nam.int.local`
- 4 x `_googlecast._tcp.local`
- 2 x `nav.smartscreen.microsoft.com`
- 2 x `fs.microsoft.com`

**TLS server names:** `slscr.update.microsoft.com` (24), `settings-win.data.microsoft.com` (18), `www.bing.com` (16), `nav.smartscreen.microsoft.com` (6), `fp.msedge.net` (6), `fs.microsoft.com` (4), `edge.microsoft.com` (4), `api.msn.com` (2), `config.edge.skype.com` (2), `arc.msn.com` (2)

**HTTP requests:**

- 100 x GET www.msftconnecttest.com/connecttest.txt
- 4 x GET wpad.nam.int.local/wpad.dat
- 4 x GET wpad/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?901782a9642a8c0f
- 2 x GET www.msftconnecttest.com/redirect
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?ab1a4bf4afc05139
- 2 x GET www.msftconnecttest.com/favicon.ico
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?341b80313739529e

**Packet sources:** `10.151.4.2` (2817), `192.0.2.123` (820), `127.0.0.1` (132), `224.0.0.251` (18)

## Run 2 / 009

File: `packets_20261103_214042.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** `23.224.221[.]82:4096` at 05:43:21 (1 SYN; first bytes `773634202020`)

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 9 x `ctldl.windowsupdate.com`
- 6 x `wpad.nam.int.local`
- 4 x `<host>.local`
- 2 x `settings-win.data.microsoft.com`
- 1 x `82.221.224.23.in-addr.arpa`
- 1 x `time.windows.com`
- 1 x `checkappexec.microsoft.com`

**TLS server names:** `www.bing.com` (18), `settings-win.data.microsoft.com` (8), `checkappexec.microsoft.com` (4), `fp.msedge.net` (4)

**HTTP requests:**

- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?09cfebb7563fdcdd
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?02e94b2ab0ad1861
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?b82be937f8326042
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?b385c5e8e9a66f7a
- 2 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?a1b0ffaff6a7dfc7
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?50f98e0ce2a16cda
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?3a4f4aa09f376fc6

**Packet sources:** `10.151.4.2` (914), `192.0.2.123` (269), `127.0.0.1` (33), `224.0.0.251` (4)

## Run 3 / 001

File: `packets_20261106_173546.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** `18.166.93[.]101:670` at 01:46:00 (1 SYN; first bytes `3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a3a`)

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 8 x `wpad.nam.int.local`
- 8 x `slscr.update.microsoft.com`
- 8 x `settings-win.data.microsoft.com`
- 4 x `<host>.local`
- 4 x `ctldl.windowsupdate.com`
- 2 x `fs.microsoft.com`
- 2 x `go.microsoft.com`
- 2 x `www.bing.com`
- 1 x `251.0.0.224.in-addr.arpa`
- 1 x `b.f.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.2.0.f.f.ip6.arpa`

**TLS server names:** `www.bing.com` (26), `settings-win.data.microsoft.com` (18), `slscr.update.microsoft.com` (16), `fs.microsoft.com` (4), `go.microsoft.com` (4), `fp.msedge.net` (4), `cxcs.microsoft.net` (4), `api.msn.com` (2), `v10.events.data.microsoft.com` (2), `checkappexec.microsoft.com` (2)

**HTTP requests:**

- 4 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?38273660253d4856
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?1c5d74530d46a8c8
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?12b8edc1a00e6f93
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?279cfc77ff4768e5

**Packet sources:** `10.151.4.2` (930), `192.0.2.123` (255), `127.0.0.1` (47), `224.0.0.251` (4)

## Run 4 / 002

File: `packets_20261109_122316.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 11 x `ctldl.windowsupdate.com`
- 4 x `<host>.local`
- 4 x `ocsp.digicert.com`
- 2 x `settings-win.data.microsoft.com`
- 2 x `checkappexec.microsoft.com`
- 2 x `wpad.nam.int.local`
- 2 x `ocsp.trust-provider.com`
- 2 x `www.intel.com`
- 2 x `certificates.intel.com`
- 2 x `crl3.digicert.com`

**TLS server names:** `www.bing.com` (18), `settings-win.data.microsoft.com` (8), `fp.msedge.net` (6), `checkappexec.microsoft.com` (4)

**HTTP requests:**

- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?a6ce658504e76691
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?20d752561584b07c
- 2 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?a5cf8807f6ea3983
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?36d06ce49ecc8fc3
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?7c4ef3df84b4ee03
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?c0f6bd9e9d56cca4
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/authrootstl.cab?7fa2e79f371948ed

**Packet sources:** `10.151.4.2` (885), `192.0.2.123` (251), `127.0.0.1` (20), `224.0.0.251` (4)

## Run 5 / 003

File: `packets_20261109_123048.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** `45.137.70[.]55:5888` at 20:35:00 (1 SYN; first bytes `04`)

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 42 x `ctldl.windowsupdate.com`
- 38 x `displaycatalog.mp.microsoft.com`
- 33 x `slscr.update.microsoft.com`
- 15 x `settings-win.data.microsoft.com`
- 6 x `wpad.nam.int.local`
- 4 x `<host>.local`
- 4 x `go.microsoft.com`
- 4 x `ocsp.digicert.com`
- 2 x `fs.microsoft.com`
- 2 x `time.windows.com`

**TLS server names:** `displaycatalog.mp.microsoft.com` (76), `slscr.update.microsoft.com` (64), `settings-win.data.microsoft.com` (34), `www.bing.com` (18), `g.live.com` (8), `go.microsoft.com` (8), `fs.microsoft.com` (4), `fp.msedge.net` (4), `v10.events.data.microsoft.com` (4), `api.msn.com` (2)

**HTTP requests:**

- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?353d80e6467eba4f
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?7365841d9faceedd
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?fcd5620476c90f48
- 2 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?1449008ed8355449
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?1734b6cf8a3fcc96
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?5288a0023d2e1265
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?93b207bd47ad3126

**Packet sources:** `10.151.4.2` (5201), `192.0.2.123` (1750), `127.0.0.1` (41), `45.137.70[.]55` (7)

## Run 6 / 006

File: `packets_20261110_123944.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 76 x `displaycatalog.mp.microsoft.com`
- 58 x `ctldl.windowsupdate.com`
- 49 x `watson.events.data.microsoft.com`
- 43 x `slscr.update.microsoft.com`
- 25 x `settings-win.data.microsoft.com`
- 6 x `wpad.nam.int.local`
- 4 x `<host>.local`
- 4 x `config.edge.skype.com`
- 4 x `ocsp.digicert.com`
- 2 x `fs.microsoft.com`

**TLS server names:** `displaycatalog.mp.microsoft.com` (152), `watson.events.data.microsoft.com` (98), `slscr.update.microsoft.com` (80), `settings-win.data.microsoft.com` (50), `www.bing.com` (24), `g.live.com` (8), `config.edge.skype.com` (8), `fs.microsoft.com` (4), `msedge.api.cdp.microsoft.com` (4), `v10.events.data.microsoft.com` (4)

**HTTP requests:**

- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?34614794efddbc62
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?7305741c736bc4c7
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?55464f59bf120619
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?9108fa869905c87a
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?09a8573c9bf8de45
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?fe8def4d9f742103
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?3ae24541e63a67d9
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?fc8324ab26fd1230

**Packet sources:** `10.151.4.2` (8567), `192.0.2.123` (2893), `127.0.0.1` (22), `224.0.0.251` (4)

## Run 7 / 005

File: `packets_20261110_125103.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** `cap-recheck[.]org`, `recap-check[.]org`, `systemformating[.]rest`

**Top DNS queries:**

- 20 x `ctldl.windowsupdate.com`
- 7 x `wpad.nam.int.local`
- 6 x `dns.msftncsi.com`
- 4 x `<host>.local`
- 4 x `www.bing.com`
- 4 x `ocsp.digicert.com`
- 2 x `fs.microsoft.com`
- 2 x `ocsp.trust-provider.com`
- 2 x `www.intel.com`
- 2 x `certificates.intel.com`

**TLS server names:** `www.bing.com` (12), `fs.microsoft.com` (4), `settings-win.data.microsoft.com` (4), `recap-check[.]org` (2), `cap-recheck[.]org` (2), `systemformating[.]rest` (2), `checkappexec.microsoft.com` (2), `fp.msedge.net` (2)

**HTTP requests:**

- 4 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?37a1d73425c84058
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?8c5450320b2f8b4d
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?eb1c6076a855ded7
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?7e4dffac26b14335
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?e52eed0af9011084
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?db794ef487b55164
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?bd9f983eb6ca3002

**Packet sources:** `10.151.4.2` (2049), `192.0.2.123` (642), `127.0.0.1` (20), `224.0.0.251` (4)

## Run 8 / 004

File: `packets_20261110_123627.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 39 x `ctldl.windowsupdate.com`
- 38 x `displaycatalog.mp.microsoft.com`
- 25 x `slscr.update.microsoft.com`
- 20 x `watson.events.data.microsoft.com`
- 15 x `settings-win.data.microsoft.com`
- 8 x `wpad.nam.int.local`
- 4 x `<host>.local`
- 2 x `dns.msftncsi.com`
- 2 x `fs.microsoft.com`
- 2 x `config.edge.skype.com`

**TLS server names:** `displaycatalog.mp.microsoft.com` (76), `slscr.update.microsoft.com` (48), `watson.events.data.microsoft.com` (40), `settings-win.data.microsoft.com` (34), `www.bing.com` (22), `g.live.com` (4), `fs.microsoft.com` (4), `config.edge.skype.com` (4), `fp.msedge.net` (4), `go.microsoft.com` (4)

**HTTP requests:**

- 4 x GET wpad.nam.int.local/wpad.dat
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?3b9cc056d7309abb
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/pinrulesstl.cab?aab8838004e5a06c
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?9f643e4c238e202e
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?a7e1e204cf57fd48
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?3d670f681154246c
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?303cbbdc62419012
- 2 x GET ctldl.windowsupdate.com/msdownload/update/v3/static/trustedr/en/disallowedcertstl.cab?8001af3ed724c519

**Packet sources:** `10.151.4.2` (5189), `192.0.2.123` (1746), `127.0.0.1` (22), `224.0.0.251` (4)
