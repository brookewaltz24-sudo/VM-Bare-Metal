---
title: "Stakeholder Identification"
subtitle: "Bare-Metal vs. VM Malware Analysis"
author: "Brooke Waltz · CYBR 498W Capstone"
date: "Fall 2026"
---

# Primary stakeholders

| Stakeholder | Who they are | What they need from this project | What the project gives them |
|---|---|---|---|
| **IT technicians** | Help-desk and system administrators at small organizations who are handed a suspicious file and must decide quickly whether it is dangerous | To know whether a free VM sandbox's "nothing happened" can be trusted, and when a check on real hardware is worth the time | The results (1 of 8 samples hid its behavior in the VM for a reason the setup does not explain), a checklist of setup mistakes that make a sandbox look clean, and a low-cost bare-metal procedure |
| **Cybersecurity students** | Students learning malware analysis on a budget, often with a laptop and free tools | A safe, documented lab they can rebuild, and an honest picture of what VM sandboxes miss | The architecture, step-by-step setup and run scripts, containment plan, analysis scripts, and the lessons learned in `docs/Limitations.md` |
| **Small security teams** | Two- to ten-person teams that triage malware without enterprise sandboxes or detonation hardware | Evidence for whether to add a bare-metal box next to their free sandbox, and what it costs | The cost/benefit finding: a used office PC plus Clonezilla is enough to catch the kind of difference seen in sample 001, as long as both sides are configured the same |

# Secondary stakeholders

| Stakeholder | Interest |
|---|---|
| **Faculty mentor and course instructor** (Dr. Almalag, CYBR 498W) | A complete, reproducible capstone with documentation, code, sanitized logs and a clear answer to the research question |
| **Free sandbox and tool maintainers** (CAPE, FakeNet-NG, Sysinternals) | The project reports concrete friction points: FakeNet-NG DNS not reaching a host-only VM guest, Procmon's `/Terminate` requirement, Regshot build differences |
| **The security research community** | An updated, small-scale data point on the BareBox (2011) finding, using current malware and tools |
| **Anyone near the lab** | The containment plan protects the home and university networks and the analyst's own devices |

# Stakeholder concerns and how they were addressed

| Concern | How the project addresses it |
|---|---|
| "Is it safe to run live malware?" | Air-gapped bare-metal machine on an isolated switch with no uplink. Host-only VM network. Dedicated sample and log USB drives. Re-imaging or snapshot revert after every run. No DHCP reply or real traffic in any of the 16 captures |
| "Can I rebuild this without special hardware?" | Dell OptiPlex 7010 (used office PC), free tools only. Every command is in `bare-metal-tools/` and the README |
| "Will publishing the logs leak anything?" | `scripts/scrub.py` removes user names, computer names, SIDs and e-mail addresses. Malicious domains and IPs are defanged. Raw logs and samples are not published |
| "Are the differences really VM detection?" | Each difference is traced to a cause in `analysis/results.md`. Only 1 of 4 is attributed to the environment itself |

# User stories

These stories describe what each stakeholder can do with the deliverables. Their outcomes are checked against the results in `analysis/results.md`.

1. **As an IT technician**, I want to know whether a VM sandbox can show a suspicious file as harmless when it is not, **so that** I know when to escalate to a bare-metal check.
   *Answer:* Yes. Sample 001 crashed in the VM within half a second, but on bare metal it injected into a Windows process, contacted its C2 server and deleted itself.
2. **As an IT technician**, I want a short list of setup mistakes that make a sandbox look clean, **so that** I do not mistake my own misconfiguration for malware evasion.
   *Answer:* A broken simulated network (009, 005), antivirus left on and updated differently (003), and user interaction during the run (006). See "What this means".
3. **As a cybersecurity student**, I want step-by-step instructions and scripts to rebuild both environments, **so that** I can repeat the experiment with my own samples.
   *Answer:* `README.md`, `setup/`, `bare-metal-tools/` and `scripts/`.
4. **As a student**, I want to see how each sample behaved in each environment side by side, **so that** I can learn what VM-aware behavior looks like in Procmon, Regshot, Autoruns and network captures.
   *Answer:* `runs/runNN_sampleXXX/` for each sample, plus the per-sample tables in `analysis/results.md`.
5. **As a small security team lead**, I want to know what a bare-metal setup costs in time and hardware, and what it found, **so that** I can decide whether to add one.
   *Answer:* One used PC, a spare hard drive for the Clonezilla image and a few USB sticks, plus a full re-image and log transfer after every run (the slowest part of the project). Among 8 samples it found 1 hidden behavior that the VM missed.
6. **As the instructor**, I want sanitized logs and the code that produced the comparison, **so that** I can verify the conclusions without handling live malware.
   *Answer:* The `runs/` reports and Procmon extracts are generated by the scripts in `scripts/`. No samples or raw logs are included.
