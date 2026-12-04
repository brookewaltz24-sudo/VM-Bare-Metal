# Bare-Metal vs. VM Malware Analysis

**Brooke Waltz · CYBR 498W Cybersecurity Capstone · Christopher Newport University · Fall 2026**
**Faculty Mentor: Dr. Mohammad Almalag**

This project tests whether VM-aware malware still behaves differently in a free VM sandbox than on a low-cost bare-metal PC, using current malware samples and free tools.

> **Result:** 4 of 8 samples behaved differently between the VM and bare metal. Only 1 of these differences (sample 001, ValleyRAT) is not explained by differences in the setup. That sample crashed in the VM within half a second, while on bare metal it injected into `svchost.exe`, contacted its C2 server and deleted itself. The other 3 differences came from the VM's broken simulated network (009), Windows Defender catching a sample in the VM only (003), and a payload that a user opened in the VM only (006).
> Full write-up: [`analysis/results.md`](analysis/results.md).

**No malware samples are stored in this repository.** It holds only hashes, sanitized logs and analysis. User names, computer names, SIDs and e-mail addresses are removed, and malicious domains and IPs are defanged (for example `45.137.70[.]55`).

## Repository map

| Path | Contents |
|---|---|
| [`analysis/results.md`](analysis/results.md) | **Start here.** Side-by-side comparison of all 8 samples on the 5 criteria, causes, and what it means |
| [`docs/System_Vision.md`](docs/System_Vision.md) | Purpose, goals, scope and success criteria |
| [`docs/Stakeholders.md`](docs/Stakeholders.md) | Stakeholders, their concerns, and user stories |
| [`docs/Architecture.md`](docs/Architecture.md) | Architecture, network isolation and data-flow diagrams (`docs/diagrams/`) |
| [`docs/Limitations.md`](docs/Limitations.md) | Limitations, threats to validity and what to do differently |
| [`docs/Project Proposal.docx-4.pdf`](docs/) | Original project proposal |
| [`samples/sample_list.md`](samples/sample_list.md) | The 10 candidate samples, their SHA-256 hashes, tags and run order |
| [`setup/`](setup/) | How each environment was built, the containment plan, and tool hardening |
| [`calibration/`](calibration/) | Pafish and al-khaser screenshots before and after VM hardening, and on bare metal |
| [`scripts-checklists/`](scripts-checklists/) | Pre-run, during-run and post-run checklists for each environment |
| [`bare-metal-tools/`](bare-metal-tools/) | The scripts and configuration used to monitor the bare-metal machine, the tool manifest, and the Clonezilla reset guide |
| [`scripts/`](scripts/) | Python analysis scripts that turn raw logs into the reports in `runs/` |
| [`runs/`](runs/) | Sanitized per-run reports for all 16 runs (8 samples × 2 environments) |

## How to review the results (no malware needed)

1. Read [`analysis/results.md`](analysis/results.md): the summary table, then the per-sample tables.
2. Check any claim against that run's folder in [`runs/`](runs/README.md). For example, for sample 001:
   - `runs/run03_sample001/vm/procmon_summary.md` shows two crashes (0xC0000005) and WerFault;
   - `runs/run03_sample001/baremetal/procmon_summary.md` shows the self-deleting `cmd.exe` and the `svchost.exe` connection to `18.166.93[.]101:670`;
   - [`runs/pcap_summary_baremetal.md`](runs/pcap_summary_baremetal.md) shows the same connection on the wire.
3. Re-run the analysis scripts on the published Procmon extracts to see they reproduce the summaries:

   ```bash
   pip install -r scripts/requirements.txt
   cd scripts
   python3 procmon_summary.py ../runs/run03_sample001/baremetal/procmon_sample_events.csv 08f52a82
   ```

   (The full reports were produced from the raw logs. The extracts contain only the sample's own events, so the summary sections match but the row counts are smaller.)

## How to replicate the environments

You need the following:

- a laptop that can run VMware Workstation, with enough RAM for the Windows guest (16 GB was used) plus a small Ubuntu analysis VM;
- a used office PC (a Dell OptiPlex 7010 was used here) with no Wi-Fi or Bluetooth;
- a network switch with nothing else plugged in;
- a spare hard drive for the Clonezilla image;
- three USB sticks: Clonezilla boot, sample transfer and log transfer.

**Do this only in an isolated lab. Live malware can damage systems and data.**

1. **Build the VM environment** following [`setup/vm_environment.md`](setup/vm_environment.md) and [`setup/tool_hardening.md`](setup/tool_hardening.md):
   - Windows 10 guest on a host-only VMnet with no NAT or bridge;
   - the `.vmx` edits in [`bare-metal-tools/config/vmx_hardening.txt`](bare-metal-tools/config/vmx_hardening.txt);
   - Procmon, Regshot, Autoruns and FakeNet-NG in one folder, renamed;
   - a clean snapshot.

   Give the guest a static IP, gateway and DNS server pointing at itself, so that FakeNet-NG's DNS works. This was the biggest mistake in this project (see [`docs/Limitations.md`](docs/Limitations.md)).
2. **Build the bare-metal environment** following [`setup/bare-metal-environment.md`](setup/bare-metal-environment.md):
   - install the same Windows 10 build and tools;
   - disable PXE and Wake-on-LAN in the BIOS;
   - connect the PC only to the isolated switch;
   - save a Clonezilla image to the spare drive ([`bare-metal-tools/clonezilla_restore.md`](bare-metal-tools/clonezilla_restore.md)).
3. **Calibrate** with Pafish and al-khaser on both machines (compare with [`calibration/`](calibration/)).
4. **Control the variables this project did not.** Configure Windows Defender identically on both machines (or turn it off on both), use the same Regshot build, and do not interact with the desktop during a run.
5. **Run each sample** with the checklist in [`scripts-checklists/`](scripts-checklists/) and the scripts in [`bare-metal-tools/scripts/`](bare-metal-tools/scripts/):
   1. `verify_sample.ps1`;
   2. `start_monitoring.ps1`;
   3. Regshot 1st shot and Autoruns save;
   4. run the sample and wait 15 minutes;
   5. Regshot compare and Autoruns save;
   6. `stop_monitoring.ps1`.
6. **Move logs out and reset.** Copy only the CSV, TXT, ARN and PCAP files out, through a dedicated log disk or USB. Check them with `intake_logs.sh` on an analysis VM, then reset the machine (snapshot revert or Clonezilla re-image).
7. **Analyze** on the analysis VM, which never runs the samples:

   ```bash
   cd scripts
   python3 procmon_summary.py LOG.CSV <hash-prefix> --out procmon_summary.md --extract procmon_sample_events.csv
   python3 regshot_filter.py VM_report.txt BM_report.txt --label VM --label2 "Bare metal" --keyword <hash-prefix> --out regshot_filtered.md
   python3 arn_diff.py before.arn after.arn --out autoruns_diff.md
   python3 pcap_summary.py pcap_summary.md "Run 1=packets_....pcap"
   ```

   Then compare the two environments on the 5 criteria in [`analysis/results.md`](analysis/results.md#method).

## Environments at a glance

| | VM | Bare metal |
|---|---|---|
| Machine | Windows 10 guest, VMware Workstation, 16 GB, 4 vCPU (CAPE on a sibling Ubuntu VM) | Dell OptiPlex 7010, i5-3470 (no vPro/AMT), Intel HD 2500, no wireless hardware |
| Network | VMnet2 host-only, no route out | Isolated switch, no uplink |
| Simulated internet | FakeNet-NG | FakeNet-NG |
| Monitoring | Procmon, Regshot, Autoruns | Same tools, renamed and hidden |
| Reset | Snapshot revert | Clonezilla re-image (checksum-verified) |
| Window per run | 15 minutes | 15 minutes |

## Status

- Environments built, isolated and validated (Milestone 1, 10/21).
- All 8 samples run in both environments, logs collected (Milestone 2).
- Comparison, analysis and documentation complete (final submission, December 2026).
