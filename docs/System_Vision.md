---
title: "System Vision Document"
subtitle: "Bare-Metal vs. VM Malware Analysis"
author: "Brooke Waltz · CYBR 498W Capstone · Faculty Mentor: Dr. Mohammad Almalag"
date: "Fall 2026"
---

# Problem

Modern malware often checks whether it is running inside a virtual machine (VM) and, if it is, hides its real behavior: it goes quiet, exits early or crashes. Free malware sandboxes, the tools that students, IT technicians and small security teams can actually afford, are almost all VM-based. If VM-aware malware still fools them, the people with the fewest resources have a blind spot they cannot see.

Research has shown this gap before. In 2011, Kirat, Vigna and Kruegel's *BareBox* ran malware on real hardware and found samples that stayed silent in virtual machines. BareBox was custom research infrastructure, though, which is out of reach for a student or a small team. Fifteen years later, both malware and VM hardening have changed.

# Purpose

The project answers one practical question:

> If someone uses only free tools and a low-cost secondary PC, will they see malware behave differently on bare metal than in a VM sandbox, with today's malware and today's tools?

The answer is meant to help someone decide whether a bare-metal check of a suspicious file is worth the extra time and hardware, or whether a free VM sandbox result can be trusted.

# Goals

1. **Build two comparable environments.** One is a hardened Windows 10 VM (VMware Workstation, with CAPE Sandbox set up alongside it). The other is a bare-metal Dell OptiPlex 7010 with the same Windows 10 image. Both run the same monitoring tools, and both are isolated from every real network.
2. **Keep it low-cost and reproducible.** Use only free tools (Process Monitor, Autoruns, Regshot, FakeNet-NG, Clonezilla, Wireshark, Ubuntu) and a used office PC. Document every step so someone else can rebuild it.
3. **Run real, current, VM-aware malware safely.** Use 8 samples from MalwareBazaar that are tagged anti-VM or VM-detecting, each verified by SHA-256 before every run. Keep every run contained, and reset each machine after every run.
4. **Compare behavior on fixed criteria.** For each sample, compare 5 things across the two environments: whether it ran to completion, the file changes, the registry changes, the outbound network activity and any persistence. A sample counts as *behaving differently* when 2 or more criteria differ.
5. **Explain every difference.** Separate differences caused by malware detecting the VM from differences caused by the setup itself (networking, antivirus or user actions).
6. **Publish safely.** Share the code, the sanitized logs and the documentation in a public GitHub repository, with no malware files, no personal data and all malicious domains and IPs defanged.

# Scope

**In scope:**

- 8 samples, each run once per environment (16 runs), with a 15-minute observation window per run.
- Windows 10 only.
- Behavior observed through Procmon, Regshot, Autoruns and FakeNet-NG packet captures.
- Python scripts that summarize and compare the logs.

**Out of scope:**

- Reverse-engineering the samples' code.
- Building a new sandbox or detection tool.
- Firmware-level integrity checking (a BIOS recovery image is kept instead).
- Statistically significant sample sizes.

# Result in one sentence

4 of the 8 samples behaved differently between the VM and bare metal. Only 1 of those differences (sample 001, ValleyRAT, which crashed in the VM but ran and contacted its server on bare metal) is not explained by differences in the setup itself. The other 3 came from the VM's broken simulated network, from Windows Defender catching a sample in the VM only, and from a payload that was opened by a user in the VM only.

# Success criteria

| Criterion | Status |
|---|---|
| Both environments built, isolated and validated | Met (Milestone 1). No DHCP reply or real traffic in any capture |
| At least 8 VM-aware samples run in both environments, with logs | Met: 8 samples, 16 runs |
| Side-by-side comparison on the 5 criteria for every sample | Met: `analysis/results.md` |
| Reproducible instructions and sanitized public repository | Met: `README.md`, `bare-metal-tools/`, `scripts/` |
| Practical guidance for the target audience | Met: "What this means" in `analysis/results.md` |
