# FakeNet-NG configuration used

FakeNet-NG ran with its stock `configs\default.ini` on both machines (single-host
mode: the diverter catches all traffic leaving the machine and answers it locally).
No settings were recorded as changed, so the same release gives the same file.

What the default configuration does, and what showed up in the logs because of it:

| Setting (default.ini) | Effect seen in this project |
|---|---|
| `[Diverter] NetworkMode: Auto`, `RedirectAllTraffic: Yes` | Every outbound connection is redirected to a local listener, including connections straight to an IP (samples 001, 003, 009 on bare metal) |
| `DumpPackets: Yes`, `DumpPacketsFilePrefix: packets` | One `packets_<date>_<time>.pcap` per start; this is the network log for each run |
| `[DNS Server]` with `ResponseA: 192.0.2.123` | Every DNS name resolves to 192.0.2.123 (samples 005 and 006 domains) |
| `[ProxyTCPListener]` on port 38926 | A second copy of FakeNet fails with WinError 10048 if an old one is still running |
| `[RawTCPListener]` / `[RawUDPListener]` (catch-all) | Unknown protocols are echoed back; the C2 handshakes of 001, 003 and 009 were echoed |
| HTTPS listener with its own CA | FakeNet adds a `fakenet.flare` certificate to the Trusted Root store (a known artifact) |
| WinDivert driver (`WinDivert1.3` service) | Appears as the only new Autoruns entry in every bare-metal run |

## Known problem on the VM side

In the VM, FakeNet-NG's DNS answers never reached the guest's resolver (the guest
had a self-assigned 169.254.x.x address and no default route on VMnet2), so DNS
lookups went unanswered and direct-IP connections failed with no route. This is
why the VM shows "no network" for samples 009 and 005. Fix for a repeat: give the
guest a static IP, default gateway and DNS server that point at itself before
starting FakeNet-NG, and check with `Resolve-DnsName example.com` (should return
192.0.2.123) and `Test-NetConnection 203.0.113.1 -Port 80` (should succeed).
