# Buffon leaderboard: Pi Harness Score — PROVISIONAL

> **PROVISIONAL.** The run was not on quiet dedicated hardware by the runner's own detection. These grades are for reading, never for publication, and never a public leaderboard row.
>
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave)
> - run 1: CPUs 52-55,148-151 were busy with other work before the run (up to 14%)
> - run 1: CPUs 52-55,148-151 were busy with other work after the run (up to 12%)
> - run 1: the calibration gate failed (max CV 6.7% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

**Trust: Noisy** (host class B). SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 11.

## Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

## Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | blood-jan-ext (pi-blood 0.1.14-alpha (ext10)) | **99 (A+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 17.3 MB; linux-x64 | 99-100 | 98-100, rank 1-1 |
| 2 | bolt-174 (Pi-Bolt 1.7.4) | **93 (A)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 168.7 MB; linux-x64 | 92-93 | 90-96, rank 2-2 |
| 3 | pig-095-go (PiG 0.9.5, ten Go SDK extensions, packed cell) | **83 (B)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 82-83 | 82-84, rank 3-3 |
| 4 | pig-096-go (PiG 0.9.6, ten Go SDK extensions, packed cell) | **81 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 81-82 | 80-83, rank 4-4 |
| 5 | pig-096-ts (PiG 0.9.6, ten TypeScript extensions, Node, packed cell) | **69 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 68-69 | 68-69, rank 5-5 |
| 6 | pig-095-ts (PiG 0.9.5, ten TypeScript extensions, Node, packed cell) | **67 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 66-67 | 65-68, rank 6-6 |

## Below the reference — PROVISIONAL

- **pig-095-ts**: ext10 67 (D+) at 1.27x the reference's cost
- **pig-096-ts**: ext10 69 (D+) at 1.10x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*

