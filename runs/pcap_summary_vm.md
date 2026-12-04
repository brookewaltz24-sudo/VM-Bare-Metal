# Packet capture summary

Times are the capture clock (UTC). FakeNet-NG records some packets twice (before and after redirecting them), so counts can be double the real number of requests. A DHCP reply would mean a real network answered; 0 received supports isolation.

| Run | Start | End | Minutes | Packets | DNS queries | Unusual names | Direct-IP connections | DHCP | ICMP unreachable |
|---|---|---|---|---|---|---|---|---|---|
| Run 1 / 007 | 2026-10-27 23:46:18 | 00:12:51 | 26.6 | 2,579 | 1887 | 0 | 0 | 0 sent / **0** received | 692 |
| Run 2 / 009 | 2026-10-28 00:34:25 | 00:51:30 | 17.1 | 1,893 | 1353 | 0 | 0 | 0 sent / **0** received | 506 |
| Run 3 / 001 | 2026-10-28 01:15:33 | 01:36:18 | 20.7 | 2,004 | 1458 | 0 | 0 | 0 sent / **0** received | 528 |
| Run 4 / 002 | 2026-10-28 02:40:23 | 03:03:23 | 23.0 | 2,224 | 1672 | 0 | 0 | 0 sent / **0** received | 552 |
| Run 5 / 003 | 2026-10-28 13:15:14 | 13:36:05 | 20.8 | 940 | 270 | 0 | 0 | 0 sent / **0** received | 376 |
| Run 6 / 006 | 2026-10-28 13:52:16 | 14:13:16 | 21.0 | 3,007 | 2337 | 2 | 0 | 0 sent / **0** received | 648 |
| Run 7 / 005 | 2026-10-28 14:25:00 | 14:48:42 | 23.7 | 2,966 | 2270 | 2 | 0 | 0 sent / **0** received | 696 |
| Run 8 / 004 | 2026-11-03 18:58:53 | 19:19:59 | 21.1 | 2,666 | 2030 | 0 | 0 | 0 sent / **0** received | 636 |

## Run 1 / 007

File: `packets_20261027_135919.pcap` (window from 2026-10-27 23:46:18 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 836 x `mobile.events.data.microsoft.com`
- 690 x `self.events.data.microsoft.com`
- 130 x `config.edge.skype.com`
- 90 x `settings-win.data.microsoft.com`
- 49 x `edge.microsoft.com`
- 22 x `officeclient.microsoft.com`
- 10 x `fd.api.iris.microsoft.com`
- 10 x `arc.msn.com`
- 10 x `fp.msedge.net`
- 10 x `time.windows.com`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2579)

## Run 2 / 009

File: `packets_20261027_135919.pcap` (window from 2026-10-28 00:32:48 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 601 x `mobile.events.data.microsoft.com`
- 452 x `self.events.data.microsoft.com`
- 88 x `config.edge.skype.com`
- 70 x `settings-win.data.microsoft.com`
- 62 x `edge.microsoft.com`
- 20 x `watson.events.data.microsoft.com`
- 10 x `82.221.224.23.in-addr.arpa`
- 10 x `arc.msn.com`
- 10 x `250.255.255.239.in-addr.arpa`
- 10 x `3.0.0.0.1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.2.0.f.f.ip6.arpa`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (1877), `127.0.0.1` (16)

## Run 3 / 001

File: `packets_20261027_135919.pcap` (window from 2026-10-28 01:15:32 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 738 x `mobile.events.data.microsoft.com`
- 456 x `self.events.data.microsoft.com`
- 86 x `config.edge.skype.com`
- 62 x `edge.microsoft.com`
- 30 x `watson.events.data.microsoft.com`
- 20 x `settings-win.data.microsoft.com`
- 10 x `arc.msn.com`
- 10 x `255.255.254.169.in-addr.arpa`
- 10 x `3.0.0.0.1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.2.0.f.f.ip6.arpa`
- 10 x `time.windows.com`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2004)

## Run 4 / 002

File: `packets_20261027_135919.pcap` (window from 2026-10-28 02:40:00 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 614 x `mobile.events.data.microsoft.com`
- 430 x `self.events.data.microsoft.com`
- 254 x `config.edge.skype.com`
- 88 x `edge.microsoft.com`
- 40 x `settings-win.data.microsoft.com`
- 30 x `g.live.com`
- 30 x `www.bing.com`
- 20 x `ctldl.windowsupdate.com`
- 20 x `mr-prod-t.msedge.net`
- 10 x `p-ring.msedge.net`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2224)

## Run 5 / 003

File: `packets_20261028_061513.pcap`

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 51 x `settings-win.data.microsoft.com`
- 34 x `mobile.events.data.microsoft.com`
- 29 x `displaycatalog.mp.microsoft.com`
- 22 x `config.edge.skype.com`
- 19 x `cr.m365copilotapp.svc.cloud.microsoft`
- 16 x `slscr.update.microsoft.com`
- 12 x `edge.microsoft.com`
- 12 x `fe2cr.update.microsoft.com`
- 11 x `ctldl.windowsupdate.com`
- 11 x `c.pki.goog`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (922), `127.0.0.1` (12), `224.0.0.251` (6)

## Run 6 / 006

File: `packets_20261027_135919.pcap` (window from 2026-10-28 13:51:59 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** `sbido[.]com`, `xumeno[.]com`

**Top DNS queries:**

- 758 x `mobile.events.data.microsoft.com`
- 500 x `self.events.data.microsoft.com`
- 250 x `ecs.office.com`
- 244 x `config.edge.skype.com`
- 100 x `settings-win.data.microsoft.com`
- 99 x `sbido[.]com`
- 70 x `edge.microsoft.com`
- 70 x `fe3cr.delivery.mp.microsoft.com`
- 60 x `fe2cr.update.microsoft.com`
- 50 x `xumeno[.]com`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2997), `127.0.0.1` (10)

## Run 7 / 005

File: `packets_20261027_135919.pcap` (window from 2026-10-28 14:25:00 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** `cap-recheck[.]org`, `recap-check[.]org`

**Top DNS queries:**

- 574 x `mobile.events.data.microsoft.com`
- 446 x `self.events.data.microsoft.com`
- 370 x `ecs.office.com`
- 282 x `config.edge.skype.com`
- 108 x `settings-win.data.microsoft.com`
- 90 x `fe3cr.delivery.mp.microsoft.com`
- 70 x `fe2cr.update.microsoft.com`
- 60 x `edge.microsoft.com`
- 50 x `g.live.com`
- 40 x `ctldl.windowsupdate.com`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2966)

## Run 8 / 004

File: `packets_20261027_135919.pcap` (window from 2026-11-03 18:58:49 to 2026-11-03 19:20:00 UTC)

**Direct connections to public IPs (no DNS lookup; likely hard-coded C2):** none

**Unusual DNS / TLS names (not routine Windows traffic):** none

**Top DNS queries:**

- 636 x `self.events.data.microsoft.com`
- 388 x `ecs.office.com`
- 388 x `mobile.events.data.microsoft.com`
- 198 x `config.edge.skype.com`
- 120 x `g.live.com`
- 70 x `edge.microsoft.com`
- 70 x `slscr.update.microsoft.com`
- 50 x `settings-win.data.microsoft.com`
- 20 x `v10.events.data.microsoft.com`
- 20 x `ctldl.windowsupdate.com`

**TLS server names:** none

**HTTP requests:**

- none

**Packet sources:** `169.254.116.89` (2666)
