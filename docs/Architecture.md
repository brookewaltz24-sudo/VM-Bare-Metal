---
title: "Architecture Diagrams"
subtitle: "Bare-Metal vs. VM Malware Analysis"
author: "Brooke Waltz · CYBR 498W Capstone"
date: "Fall 2026"
---

# 1. Lab architecture and network isolation

![Lab architecture: the VM environment (left) and bare-metal environment (right), each inside its own isolation boundary, both feeding logs to the Ubuntu analysis VM](diagrams/architecture.png)

**Virtual machine environment.** The host laptop runs VMware Workstation, and its own Wi-Fi and Ethernet are turned off during runs. The guest machines are:

- a hardened Windows 10 guest (16 GB RAM, 4 vCPU), where the samples run;
- an Ubuntu Server VM with CAPE Sandbox, which was built and validated but not used to launch the samples (they were run by hand).

Both VMs sit on **VMnet2**, a custom host-only network with no NAT or bridged adapter. So there is no route from the guest to the host's network or to the internet. Shared folders, clipboard and drag-and-drop are disabled during runs. The guest is reset by reverting to a clean snapshot. The `.vmx` hardening lines are in `bare-metal-tools/config/vmx_hardening.txt`.

**Bare-metal environment.** The bare-metal machine is a Dell OptiPlex 7010. Its hardware matters for isolation:

- It has an i5-3470 CPU, which is not vPro, so there is no Intel AMT out-of-band management.
- It has Intel HD 2500 graphics.
- It has no Wi-Fi or Bluetooth hardware at all.
- PXE boot and Wake-on-LAN are disabled in the BIOS.

Its only network connection is an isolated switch with no uplink. It runs the same Windows 10 image and the same tools, renamed and started hidden. It is reset by restoring a checksum-verified Clonezilla image from a separate hard drive, which is unplugged whenever Windows is running.

**Simulated internet.** On both machines, FakeNet-NG intercepts all outbound traffic, answers every DNS name with 192.0.2.123, accepts any connection and saves every packet to a `.pcap` file. A sample therefore "sees" an internet, but nothing leaves the machine. On bare metal this worked as designed. In the VM, DNS answers never reached the guest (see `docs/Limitations.md`).

**Isolation evidence.** None of the 16 captures contains a DHCP reply from a real network or any traffic to or from a real outside host. Every packet came from the machine itself or from FakeNet-NG.

# 2. Data and logging flow

![Data and logging flow for one run: reset, start monitoring, run the sample, stop and export, move logs out, then analysis on the Ubuntu VM](diagrams/dataflow.png)

Each run follows the same five steps on both machines. The raw logs are:

- the Procmon CSV;
- the Regshot report;
- the Autoruns `.arn` before/after pair;
- the FakeNet-NG `.pcap`.

They leave the infected machine only as data files. VM logs go through a dedicated virtual log disk, and OptiPlex logs through a single-purpose USB stick that is wiped after each transfer. They are opened only on the Ubuntu analysis VM, never on the host.

There, four Python scripts in `scripts/` reduce each log to what the sample did. They all share `scrub.py`, which removes personal and machine identifiers and defangs malicious indicators. The output is the sanitized per-run reports in `runs/` and the comparison in `analysis/results.md`.

# 3. Components

| Component | VM environment | Bare-metal environment |
|---|---|---|
| Hardware | Host laptop, VMware Workstation | Dell OptiPlex 7010 office PC (i5-3470, Intel HD 2500) |
| Operating system | Windows 10 guest | Same Windows 10 image |
| Network | VMnet2 host-only, no NAT or bridge | Isolated switch, no uplink; no wireless hardware |
| Network simulation | FakeNet-NG (DNS not working, see limitations) | FakeNet-NG (`netreport.exe.exe`) |
| Process / file / registry / network events | Process Monitor | Process Monitor (`svchelper.exe.exe`) |
| Registry before/after | Regshot 1.9.0 x64 ANSI | Regshot 1.9.0 x64 Unicode (`sysutil.exe.exe`) |
| Autostart entries | Autoruns | Autoruns (`sysreport.exe.exe`) |
| Antivirus | Windows Defender on (definitions updated during the project) | Windows Defender on (definitions from the image date) |
| Reset | Snapshot revert | Clonezilla re-image, image checksum-verified |
| Logs out | Virtual log disk | Single-purpose log USB, wiped after use |
| Analysis | Ubuntu analysis VM, Python 3 scripts | (same) |
