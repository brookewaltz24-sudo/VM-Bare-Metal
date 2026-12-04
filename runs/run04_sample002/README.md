# Run 4 · Sample 002 · Injector

**Verdict: Same.** Cause: -. Full comparison: [`analysis/results.md`](../../analysis/results.md).

| File | Contents |
|---|---|
| [`baremetal/autoruns_diff.md`](baremetal/autoruns_diff.md) | Autoruns entries added/removed (bare metal) |
| [`baremetal/procmon_sample_events.csv`](baremetal/procmon_sample_events.csv) | Sanitized Procmon extract (sample tree, crashes, Defender records, other-process connections) (bare metal) |
| [`baremetal/procmon_summary.md`](baremetal/procmon_summary.md) | Procmon summary of the sample process tree (bare metal) |
| [`regshot_filtered.md`](regshot_filtered.md) | Regshot comparison (VM vs bare metal), Windows noise filtered out |
| [`vm/procmon_sample_events.csv`](vm/procmon_sample_events.csv) | Sanitized Procmon extract (sample tree, crashes, Defender records, other-process connections) (VM) |
| [`vm/procmon_summary.md`](vm/procmon_summary.md) | Procmon summary of the sample process tree (VM) |

## Notes

- VM Autoruns snapshots: only run 8 has a VM before/after pair.
- The VM Regshot report comes from a later re-run (11/3), not the same attempt as the VM Procmon log and capture.

Packet captures for all runs: [`../pcap_summary_vm.md`](../pcap_summary_vm.md), [`../pcap_summary_baremetal.md`](../pcap_summary_baremetal.md).
