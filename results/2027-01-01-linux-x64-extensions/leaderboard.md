# Buffon leaderboard: Pi Harness Score — PROVISIONAL

> **PROVISIONAL.** The run was not on quiet dedicated hardware by the runner's own detection. These grades are for reading, never for publication, and never a public leaderboard row.
>
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil)
> - run 1: the calibration gate failed (max CV 10.0% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

**Trust: Noisy** (host class B). SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 10.

## Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

## Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | blood-jan-ext (pi-blood 0.1.14-alpha (ext10)) | **100 (A+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 17.3 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 2 | bolt-174 (Pi-Bolt 1.7.4) | **95 (A)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 168.7 MB; linux-x64 | 94-96 | 91-99, rank 2-2 |
| 3 | pig-jan-go-fused (PiG #836 57ba1ebc7f, ten Go SDK extensions fused into a Piglet Binary) | **89 (B+)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 65.5 MB; linux-x64 | 88-89 | 86-91, rank 3-3 |
| 4 | pig-jan-go-packed (PiG #836 57ba1ebc7f, ten Go SDK extensions, packed cell) | **82 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 64.4 MB; linux-x64 | 81-82 | 81-83, rank 4-4 |
| 5 | pig-jan-ts (pig-jan, ten TypeScript extensions, Node, packed cell) | **68 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 64.4 MB; linux-x64 | 68-68 | 67-68, rank 5-5 |

## Below the reference — PROVISIONAL

- **pig-jan-ts**: ext10 68 (D+) at 1.15x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*

