# Buffon leaderboard: Pi Harness Score — PROVISIONAL

> **PROVISIONAL.** The run was not on quiet dedicated hardware by the runner's own detection. These grades are for reading, never for publication, and never a public leaderboard row.
>
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: the calibration gate failed (max CV 5.2% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 1 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

**Trust: Noisy** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 10.

## Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

## Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pig-096-rs (PiG 0.9.6, ten Rust SDK extensions, packed cell) | **85 (B)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 85-85 | 85-85, rank 1-1 |
| 2 | pig-096-go (PiG 0.9.6, ten Go SDK extensions, packed cell) | **82 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 82-82 | 81-83, rank 2-2 |
| 3 | pig-096-lisp (PiG 0.9.6, ten Common Lisp SDK extensions, packed cell) | **77 (C+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 77-77 | 75-79, rank 3-3 |
| 4 | pig-096-py (PiG 0.9.6, ten Python SDK extensions, packed cell) | **72 (C-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 71-73 | 70-75, rank 4-4 |
| 5 | pig-096-ts (PiG 0.9.6, ten TypeScript extensions, Node, packed cell) | **68 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 68-68 | 68-68, rank 5-5 |

## Below the reference — PROVISIONAL

- **pig-096-ts**: ext10 68 (D+) at 1.15x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*

