# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (11)**: calibration_cv 6.7%, aa_cv_cpu 6.5%, aa_gap_max 12.5%, aa_floor_max 46.9%, flagged_fraction 100.0%, foreign_cpu_p95 49.3%, gate_slow_fraction 10.6%, clock_deviation 45.1%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave)
> - run 1: CPUs 52-55,148-151 were busy with other work before the run (up to 14%)
> - run 1: CPUs 52-55,148-151 were busy with other work after the run (up to 12%)
> - run 1: the calibration gate failed (max CV 6.7% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 72 samples waited for the host to quiet down (longest 36 s) and 0 gave up waiting

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan-ext, bolt-174, pi-node, pig-095-go, pig-095-ts, pig-096-go, pig-096-ts (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `df95a4a1c284e17eed087bab984c3e6cbf6b139e627ee8bd1b056d53954b3d24` |
| runner commit / tree | `06db254acac9` / `5b17f27fe2c5` |
| run 1 | site `None` (None), 24 measured + 1 warm-up rounds, harness CPUs `52,53,54,55`, mock CPUs `56`, Intel(R) Xeon(R) Platinum 8468, kernel 6.8.0-124-generic, meter rusage; load before/after 13.6 / 20.1; calibration: CV 6.7% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

11 notes: calibration_cv 6.7%, aa_cv_cpu 6.5%, aa_gap_max 12.5%, aa_floor_max 46.9%, flagged_fraction 100.0%, foreign_cpu_p95 49.3%, gate_slow_fraction 10.6%, clock_deviation 45.1%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 6.7% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 6.5% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/rpc-ext10 chat teardown_ms pig-095-go-b: 76.3%; overhead/rpc-ext10 chat teardown_ms blood-jan-ext: 41.9%; overhead/rpc-ext10 chat teardown_ms blood-jan-ext-b: 37.8% |
| A/A gap between a harness and its own copy, largest cell | 12.5% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/rpc-ext10 chat teardown_ms pig-096-ts: 12.5%; overhead/print-ext10 chat cpu_ms blood-jan-ext: 10.8%; overhead/print-ext10 chat teardown_ms blood-jan-ext: 9.2% |
| A/A noise floor, worst scored cell | 46.9% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/print-ext10 chat teardown_ms: 46.9%; overhead/rpc-ext10 chat teardown_ms: 44.9%; overhead/rpc-ext10 chat teardown_ms: 38.9% |
| Measured samples with at least one host flag | 100.0% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 49.3% | up to 1.0% | note | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 10.6% | up to 1.0% | note | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 45.1% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 2.4% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.5% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| A/A noise floor, median over scored cells | 2.9% | up to 3.0% | ok | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. |
| Measured values flagged by the MAD rule | 1.9% | up to 2.0% | ok | Share of measured values far from the median of their cell. Outliers are counted and never removed. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 0.9% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
| No change point in the reference arm's per-round series | yes | yes | ok | The host's speed did not shift during the run. A shift moves every comparison the same way. |
| At least 12 measured rounds | yes | yes | ok | With fewer rounds the intervals are wide. |
| Every arm has an A/A copy | yes | yes | ok | Without a copy there is no noise floor for that harness. |
| No harness connected outside the loopback | yes | yes | ok | A harness that talks to the network is not measured alone. |
| Every executable and install tree unchanged during the run | yes | yes | ok | A changed executable means the arm is not what the lock names. |
| Telemetry recorded for every measured sample | yes | yes | ok | Telemetry is how the other checks see the host. |
| No CPU quota (cpu.max) on the arm cgroup or any ancestor | yes | yes | ok | A quota can throttle a sample. |

The usual ranges are published in docs/HEALTH.md and are the same for every run. The notes are recomputed from the raw data by `buffon verify`; they are not stored in raw.json.
The A/A rows compare each harness with its own identical copy. A pair counts as different only when its gap is significant and also larger than 1%.

## Buffon leaderboard: Pi Harness Score — PROVISIONAL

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

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | blood-jan-ext (pi-blood 0.1.14-alpha (ext10)) | **99 (A+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 17.3 MB; linux-x64 | 99-100 | 98-100, rank 1-1 |
| 2 | bolt-174 (Pi-Bolt 1.7.4) | **93 (A)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 168.7 MB; linux-x64 | 92-93 | 90-96, rank 2-2 |
| 3 | pig-095-go (PiG 0.9.5, ten Go SDK extensions, packed cell) | **83 (B)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 82-83 | 82-84, rank 3-3 |
| 4 | pig-096-go (PiG 0.9.6, ten Go SDK extensions, packed cell) | **81 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 81-82 | 80-83, rank 4-4 |
| 5 | pig-096-ts (PiG 0.9.6, ten TypeScript extensions, Node, packed cell) | **69 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 68-69 | 68-69, rank 5-5 |
| 6 | pig-095-ts (PiG 0.9.5, ten TypeScript extensions, Node, packed cell) | **67 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 66-67 | 65-68, rank 6-6 |

### Below the reference — PROVISIONAL

- **pig-095-ts**: ext10 67 (D+) at 1.27x the reference's cost
- **pig-096-ts**: ext10 69 (D+) at 1.10x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| blood-jan-ext | 32/32 | overhead | 5 | 0 | 3 | 21 |
| bolt-174 | 32/32 | overhead | 4 | 0 | 2 | 23 |
| pig-095-go | 32/32 | overhead | 7 | 0 | 3 | 19 |
| pig-095-ts | 32/32 | overhead | 14 | 0 | 2 | 13 |
| pig-096-go | 32/32 | overhead | 9 | 0 | 2 | 18 |
| pig-096-ts | 32/32 | overhead | 15 | 0 | 2 | 12 |

## blood-jan-ext against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.26M | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 63,223 | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 2.43 | 1.07 [1, 1.13] | 6.0% | 6.3% | 6.1% / 11.0% | 0.238 / 0.233 | 0 / 0 | 0.00855 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 30.8 | 1.37 [1.22, 1.81] | 38.9% | 12.6% | 16.5% / 41.9% | 5.23 / 17 | 0 / 0 | 0.018 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 114 | 0.113 [0.101, 0.121] | 26.8% | 2.9% | 5.0% / 17.6% | 22.9 / 27 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 49.2 | 0.051 [0.0487, 0.0532] | 15.4% | 2.9% | 5.1% / 11.0% | 20.2 / 6.3 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 43.1 | 0.0627 [0.0599, 0.0667] | 14.7% | 3.3% | 5.2% / 11.8% | 19.1 / 5.82 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 18.0 | 0.116 [0.116, 0.117] | 0.8% | 0.8% | 0.9% / 4.5% | 1.54 / 0 | 0 / 5 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 16.5 | 0.106 [0.105, 0.112] | 4.3% | 0.8% | 1.0% / 9.2% | 2.22 / 1.12 | 0 / 4 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 24.0 | 0.665 [0.57, 0.789] | 33.8% | 9.1% | 8.0% / 32.1% | 2.45 / 8.87 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 67.2 | 0.0925 [0.0883, 0.104] | 16.6% | 3.3% | 5.0% / 16.0% | 18.7 / 14.1 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 352 | 0.237 [0.229, 0.245] | 7.5% | 4.3% | 6.7% / 10.9% | 35 / 34 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 46.1 | 0.0512 [0.0488, 0.0542] | 12.2% | 5.2% | 9.0% / 12.4% | 26 / 6.6 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 44.1 | 0.069 [0.0667, 0.0721] | 13.9% | 6.1% | 9.6% / 13.2% | 16.3 / 6.95 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 20.0 | 0.129 [0.128, 0.129] | 0.9% | 0.8% | 1.0% / 0.8% | 1.46 / 0.188 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 18.0 | 0.0921 [0.0915, 0.093] | 1.1% | 2.1% | 2.7% / 4.6% | 4.1 / 0.375 | 0 / 8 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 21.5 | 0.107 [0.106, 0.107] | 1.4% | 2.4% | 2.6% / 0.9% | 3.38 / 0.158 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 45.9 | 0.0511 [0.0486, 0.0541] | 12.2% | 5.2% | 9.0% / 12.5% | 25.6 / 6.67 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 41.9 | 0.0662 [0.0627, 0.0688] | 13.3% | 6.1% | 9.6% / 13.9% | 15.5 / 6.42 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 19.9 | 0.129 [0.128, 0.129] | 0.9% | 0.8% | 1.0% / 0.8% | 1.47 / 0.188 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 11.6 | 0.511 [0.497, 0.529] | 5.8% | 8.5% | 12.9% / 10.3% | 1.02 / 0.751 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 11.2 | 0.572 [0.558, 0.592] | 5.3% | 4.0% | 3.9% / 10.2% | 1.12 / 0.559 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 11.0 | 0.393 [0.393, 0.42] | 7.0% | 7.3% | 9.4% / 9.3% | 1.12 / 0.625 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 4.96 | 0.633 [0.612, 0.655] | 5.5% | 6.0% | 6.3% / 9.6% | 0.709 / 0.252 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 15.2 | 0.907 [0.883, 0.927] | 3.6% | 4.1% | 5.0% / 7.3% | 1.01 / 0.22 | 0 / 2 | 0.0011 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## bolt-174 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 9,972 | 1.26 [1.26, 1.26] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 9,972 | 1.26 [1.26, 1.26] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.27M | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 63,278 | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 135 | 0.135 [0.132, 0.137] | 3.6% | 2.9% | 5.0% / 3.9% | 22.9 / 6.38 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 94.9 | 0.0983 [0.0959, 0.101] | 6.6% | 2.9% | 5.1% / 4.1% | 20.2 / 4.98 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 87.0 | 0.126 [0.123, 0.13] | 5.2% | 3.3% | 5.2% / 4.2% | 19.1 / 4.73 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 52.5 | 0.339 [0.337, 0.349] | 2.9% | 0.8% | 0.9% / 1.8% | 1.54 / 1.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 53.4 | 0.343 [0.338, 0.346] | 2.2% | 0.8% | 1.0% / 1.4% | 2.22 / 1.14 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 13.7 | 0.381 [0.35, 0.461] | 46.9% | 9.1% | 8.0% / 26.5% | 2.45 / 6.45 | 1 / 2 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 103 | 0.141 [0.137, 0.148] | 4.7% | 3.3% | 5.0% / 5.3% | 18.7 / 8.86 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 204 | 0.137 [0.134, 0.143] | 3.7% | 4.3% | 6.7% / 6.1% | 35 / 12.3 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 92.9 | 0.103 [0.0994, 0.111] | 9.6% | 5.2% | 9.0% / 6.7% | 26 / 10.5 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 86.7 | 0.136 [0.131, 0.143] | 7.8% | 6.1% | 9.6% / 6.8% | 16.3 / 9.54 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 54.0 | 0.348 [0.346, 0.351] | 1.3% | 0.8% | 1.0% / 0.9% | 1.46 / 0.701 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 57.0 | 0.292 [0.29, 0.301] | 2.6% | 2.1% | 2.7% / 2.3% | 4.1 / 1.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 60.2 | 0.299 [0.296, 0.301] | 1.4% | 2.4% | 2.6% / 0.8% | 3.38 / 0.384 | 1 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 92.7 | 0.103 [0.0993, 0.111] | 9.5% | 5.2% | 9.0% / 6.7% | 25.6 / 10.5 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 84.1 | 0.133 [0.128, 0.14] | 7.9% | 6.1% | 9.6% / 7.1% | 15.5 / 9.23 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 54.0 | 0.348 [0.346, 0.351] | 1.3% | 0.8% | 1.0% / 0.9% | 1.47 / 0.721 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 15.9 | 0.707 [0.642, 0.883] | 36.1% | 12.6% | 16.5% / 30.5% | 5.23 / 7 | 0 / 0 | 0.00195 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 2.87 | 0.127 [0.121, 0.141] | 9.2% | 8.5% | 12.9% / 20.3% | 1.02 / 0.546 | 3 / 2 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 2.58 | 0.131 [0.128, 0.135] | 6.2% | 4.0% | 3.9% / 5.1% | 1.12 / 0.153 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 0.705 | 0.31 [0.289, 0.338] | 13.7% | 6.3% | 6.1% / 14.7% | 0.238 / 0.126 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 3.25 | 0.116 [0.107, 0.128] | 16.7% | 7.3% | 9.4% / 19.2% | 1.12 / 0.5 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 1.97 | 0.252 [0.245, 0.266] | 11.3% | 6.0% | 6.3% / 9.1% | 0.709 / 0.209 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 6.69 | 0.399 [0.384, 0.414] | 10.1% | 4.1% | 5.0% / 7.8% | 1.01 / 0.562 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## pig-095-go against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 22.9 | 10.1 [9.7, 10.6] | 5.5% | 6.3% | 6.1% / 4.7% | 0.238 / 0.866 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 76.1 | 3.88 [3.82, 3.96] | 5.3% | 4.0% | 3.9% / 3.7% | 1.12 / 2.05 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 59.7 | 3.56 [3.45, 3.66] | 3.6% | 4.1% | 5.0% / 4.4% | 1.01 / 2.32 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 27.2 | 3.47 [3.36, 3.57] | 5.5% | 6.0% | 6.3% / 6.2% | 0.709 / 1.63 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 77.8 | 3.43 [3.38, 3.56] | 5.8% | 8.5% | 12.9% / 4.6% | 1.02 / 3.93 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 34.9 | 1.56 [1.24, 1.87] | 29.5% | 12.6% | 16.5% / 31.0% | 5.23 / 14.1 | 0 / 0 | 0.0031 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 1,693 | 1.14 [1.12, 1.17] | 4.3% | 4.3% | 6.7% / 4.4% | 35 / 73.2 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 37.5 | 1.04 [0.953, 1.28] | 24.8% | 9.1% | 8.0% / 29.6% | 2.45 / 18.4 | 1 / 0 | 0.837 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 195 | 0.194 [0.174, 0.221] | 17.6% | 2.9% | 5.0% / 21.3% | 22.9 / 49.9 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 107 | 0.11 [0.108, 0.116] | 9.2% | 2.9% | 5.1% / 25.2% | 20.2 / 8.93 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 79.3 | 0.115 [0.111, 0.121] | 10.6% | 3.3% | 5.2% / 31.6% | 19.1 / 9.87 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 52.5 | 0.339 [0.337, 0.345] | 2.9% | 0.8% | 0.9% / 3.3% | 1.54 / 1.88 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 51.8 | 0.333 [0.324, 0.343] | 8.6% | 0.8% | 1.0% / 8.8% | 2.22 / 4.32 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 120 | 0.166 [0.154, 0.178] | 12.2% | 3.3% | 5.0% / 25.7% | 18.7 / 18.6 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 105 | 0.116 [0.111, 0.122] | 7.3% | 5.2% | 9.0% / 22.5% | 26 / 12.5 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 137 | 0.215 [0.197, 0.222] | 11.1% | 6.1% | 9.6% / 17.5% | 16.3 / 19.3 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 60.7 | 0.391 [0.39, 0.394] | 0.7% | 0.8% | 1.0% / 0.5% | 1.46 / 0.611 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 75.0 | 0.384 [0.374, 0.393] | 2.0% | 2.1% | 2.7% / 2.8% | 4.1 / 2.98 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 81.7 | 0.406 [0.402, 0.409] | 1.4% | 2.4% | 2.6% / 0.6% | 3.38 / 0.879 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 104 | 0.116 [0.11, 0.122] | 7.5% | 5.2% | 9.0% / 22.6% | 25.6 / 12.8 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 91.0 | 0.144 [0.138, 0.15] | 6.8% | 6.1% | 9.6% / 25.3% | 15.5 / 9.44 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 60.7 | 0.391 [0.389, 0.394] | 0.7% | 0.8% | 1.0% / 0.5% | 1.47 / 0.609 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 58,898 | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 16.0 | 0.571 [0.554, 0.609] | 4.8% | 7.3% | 9.4% / 8.6% | 1.12 / 1.62 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

## pig-095-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 16.3 | 7.17 [6.71, 7.53] | 6.9% | 6.3% | 6.1% / 7.5% | 0.238 / 1.45 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 79.7 | 3.55 [2.92, 4.02] | 17.9% | 12.6% | 16.5% / 20.2% | 5.23 / 20.2 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 26.3 | 3.36 [3.25, 3.47] | 6.1% | 6.0% | 6.3% / 7.7% | 0.709 / 1.67 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 65.5 | 3.34 [3.25, 3.42] | 5.3% | 4.0% | 3.9% / 4.4% | 1.12 / 3.47 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 55.4 | 3.31 [3.21, 3.44] | 5.0% | 4.1% | 5.0% / 5.5% | 1.01 / 3.57 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 69.7 | 3.08 [3.02, 3.18] | 5.8% | 8.5% | 12.9% / 4.5% | 1.02 / 3.3 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 81.9 | 2.27 [1.99, 2.38] | 28.2% | 9.1% | 8.0% / 18.8% | 2.45 / 19.2 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 386 | 1.92 [1.88, 1.95] | 5.8% | 2.4% | 2.6% / 4.6% | 3.38 / 16.4 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 373 | 1.91 [1.88, 1.95] | 4.9% | 2.1% | 2.7% / 4.5% | 4.1 / 20.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 2,235 | 1.5 [1.48, 1.54] | 2.5% | 4.3% | 6.7% / 4.5% | 35 / 91.7 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 195 | 1.26 [1.24, 1.27] | 1.4% | 0.8% | 1.0% / 2.1% | 1.46 / 5.15 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 195 | 1.26 [1.24, 1.27] | 1.5% | 0.8% | 1.0% / 2.2% | 1.47 / 5.21 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 184 | 1.18 [1.17, 1.2] | 2.2% | 0.8% | 1.0% / 12.1% | 2.22 / 2.86 | 0 / 3 | 0.0011 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 178 | 1.15 [1.14, 1.16] | 2.5% | 0.8% | 0.9% / 1.8% | 1.54 / 3.01 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 776 | 0.771 [0.751, 0.802] | 6.2% | 2.9% | 5.0% / 7.6% | 22.9 / 58 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 621 | 0.644 [0.633, 0.661] | 3.0% | 2.9% | 5.1% / 5.5% | 20.2 / 35.4 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 433 | 0.629 [0.613, 0.644] | 4.2% | 3.3% | 5.2% / 6.8% | 19.1 / 28 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 511 | 0.704 [0.688, 0.72] | 5.1% | 3.3% | 5.0% / 6.6% | 18.7 / 29.9 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 650 | 0.723 [0.709, 0.734] | 2.8% | 5.2% | 9.0% / 10.0% | 26 / 21 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 529 | 0.828 [0.807, 0.844] | 2.5% | 6.1% | 9.6% / 6.9% | 16.3 / 23.1 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 642 | 0.714 [0.701, 0.725] | 3.1% | 5.2% | 9.0% / 10.4% | 25.6 / 22.4 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 474 | 0.749 [0.735, 0.764] | 2.5% | 6.1% | 9.6% / 7.1% | 15.5 / 16.5 | 3 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 58,898 | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 17.0 | 0.607 [0.607, 0.625] | 3.7% | 7.3% | 9.4% / 4.6% | 1.12 / 0.625 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

## pig-096-go against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 28.7 | 12.6 [12.2, 13.2] | 5.5% | 6.3% | 6.1% / 5.2% | 0.238 / 1.47 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 91.0 | 4.64 [4.54, 4.77] | 5.3% | 4.0% | 3.9% / 4.1% | 1.12 / 3.81 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 73.3 | 4.37 [4.2, 4.5] | 5.0% | 4.1% | 5.0% / 5.1% | 1.01 / 4.64 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 34.1 | 4.35 [4.15, 4.47] | 6.6% | 6.0% | 6.3% / 5.2% | 0.709 / 1.76 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 92.6 | 4.08 [4.01, 4.18] | 5.8% | 8.5% | 12.9% / 3.6% | 1.02 / 2.89 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 36.3 | 1.62 [1.25, 1.9] | 44.9% | 12.6% | 16.5% / 35.6% | 5.23 / 19.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 1,954 | 1.32 [1.29, 1.34] | 3.0% | 4.3% | 6.7% / 3.1% | 35 / 79.7 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 46.5 | 1.29 [1.11, 1.47] | 22.1% | 9.1% | 8.0% / 21.2% | 2.45 / 15.2 | 1 / 0 | 0.0008 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 29.8 | 1.06 [1.05, 1.1] | 3.7% | 7.3% | 9.4% / 4.0% | 1.12 / 1 | 3 / 0 | 0.0303 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 226 | 0.225 [0.208, 0.232] | 13.7% | 2.9% | 5.0% / 9.9% | 22.9 / 28.7 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 109 | 0.113 [0.11, 0.125] | 8.8% | 2.9% | 5.1% / 9.2% | 20.2 / 17.5 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 83.3 | 0.121 [0.116, 0.129] | 10.6% | 3.3% | 5.2% / 10.0% | 19.1 / 10.5 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 52.5 | 0.339 [0.337, 0.349] | 4.3% | 0.8% | 0.9% / 2.9% | 1.54 / 3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 52.5 | 0.337 [0.332, 0.365] | 7.3% | 0.8% | 1.0% / 7.9% | 2.22 / 7 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 132 | 0.182 [0.168, 0.194] | 10.4% | 3.3% | 5.0% / 10.5% | 18.7 / 24.4 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 105 | 0.116 [0.11, 0.121] | 6.5% | 5.2% | 9.0% / 8.2% | 26 / 12.2 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 120 | 0.187 [0.18, 0.225] | 14.5% | 6.1% | 9.6% / 13.3% | 16.3 / 30.9 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 61.4 | 0.395 [0.393, 0.398] | 0.9% | 0.8% | 1.0% / 0.5% | 1.46 / 0.665 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 79.5 | 0.407 [0.4, 0.416] | 2.9% | 2.1% | 2.7% / 2.5% | 4.1 / 2.97 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 85.9 | 0.426 [0.422, 0.429] | 1.4% | 2.4% | 2.6% / 1.2% | 3.38 / 0.973 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 104 | 0.116 [0.109, 0.121] | 6.7% | 5.2% | 9.0% / 8.2% | 25.6 / 12.1 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 80.3 | 0.127 [0.121, 0.141] | 13.3% | 6.1% | 9.6% / 13.6% | 15.5 / 15.2 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 61.3 | 0.395 [0.393, 0.397] | 0.9% | 0.8% | 1.0% / 0.5% | 1.47 / 0.66 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## pig-096-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 2.28 | 24.1 | 10.6 [10.3, 11.1] | 5.5% | 6.3% | 6.1% / 4.2% | 0.238 / 1.14 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 16.8 | 67.9 | 4.05 [3.93, 4.13] | 3.6% | 4.1% | 5.0% / 3.6% | 1.01 / 3.27 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 7.84 | 31.2 | 3.99 [3.85, 4.11] | 5.5% | 6.0% | 6.3% / 4.5% | 0.709 / 1.27 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 19.6 | 72.9 | 3.72 [3.65, 3.79] | 5.3% | 4.0% | 3.9% / 3.3% | 1.12 / 2.31 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 22.7 | 75.2 | 3.32 [3.25, 3.42] | 5.8% | 8.5% | 12.9% / 4.7% | 1.02 / 4.39 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 22.4 | 59.3 | 2.64 [2.26, 3.32] | 29.9% | 12.6% | 16.5% / 25.8% | 5.23 / 24.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 36.1 | 80.4 | 2.23 [1.96, 2.4] | 31.6% | 9.1% | 8.0% / 16.9% | 2.45 / 20.3 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,485 | 2,167 | 1.46 [1.44, 1.5] | 2.9% | 4.3% | 6.7% / 3.2% | 35 / 81.8 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 201 | 280 | 1.39 [1.38, 1.4] | 1.4% | 2.4% | 2.6% / 0.9% | 3.38 / 2.92 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 195 | 271 | 1.39 [1.37, 1.4] | 1.3% | 2.1% | 2.7% / 0.9% | 4.1 / 3.43 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 155 | 172 | 1.11 [1.1, 1.11] | 0.7% | 0.8% | 1.0% / 0.2% | 1.46 / 0.427 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 155 | 172 | 1.11 [1.1, 1.11] | 0.7% | 0.8% | 1.0% / 0.3% | 1.47 / 0.476 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 28.0 | 30.5 | 1.09 [1.09, 1.13] | 3.7% | 7.3% | 9.4% / 4.3% | 1.12 / 1.25 | 3 / 0 | 0.0008 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 156 | 164 | 1.05 [1.05, 1.06] | 0.8% | 0.8% | 1.0% / 1.7% | 2.22 / 2.58 | 0 / 2 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 155 | 158 | 1.02 [1, 1.03] | 1.0% | 0.8% | 0.9% / 1.7% | 1.54 / 3 | 0 / 0 | 0.0003 | yes ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,007 | 703 | 0.699 [0.677, 0.71] | 5.7% | 2.9% | 5.0% / 6.3% | 22.9 / 68.8 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 965 | 529 | 0.548 [0.539, 0.558] | 2.9% | 2.9% | 5.1% / 5.1% | 20.2 / 21.1 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 688 | 392 | 0.57 [0.559, 0.58] | 2.8% | 3.3% | 5.2% / 6.4% | 19.1 / 12.7 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 727 | 474 | 0.653 [0.634, 0.669] | 5.3% | 3.3% | 5.0% / 6.3% | 18.7 / 30.1 | 2 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 900 | 544 | 0.604 [0.593, 0.615] | 2.4% | 5.2% | 9.0% / 3.8% | 26 / 14.9 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 638 | 478 | 0.748 [0.73, 0.759] | 3.5% | 6.1% | 9.6% / 3.1% | 16.3 / 19.4 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 899 | 541 | 0.602 [0.59, 0.613] | 2.4% | 5.2% | 9.0% / 3.7% | 25.6 / 15.3 | 2 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 633 | 433 | 0.683 [0.667, 0.696] | 2.2% | 6.1% | 9.6% / 3.3% | 15.5 / 18.4 | 3 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan-ext | overhead/print-ext10 | chat | 10 | 14.7% | 33.8% | teardown_ms |
| blood-jan-ext | overhead/rpc-ext10 | chat | 19 | 4.1% | 38.9% | teardown_ms |
| bolt-174 | overhead/print-ext10 | chat | 10 | 3.6% | 46.9% | teardown_ms |
| bolt-174 | overhead/rpc-ext10 | chat | 19 | 7.8% | 36.1% | teardown_ms |
| pi-node | overhead/print-ext10 | chat | 10 | 1.1% | 5.1% | teardown_ms |
| pi-node | overhead/rpc-ext10 | chat | 19 | 1.4% | 13.9% | teardown_ms |
| pig-095-go | overhead/print-ext10 | chat | 10 | 9.2% | 24.8% | teardown_ms |
| pig-095-go | overhead/rpc-ext10 | chat | 20 | 3.0% | 29.5% | teardown_ms |
| pig-095-ts | overhead/print-ext10 | chat | 10 | 3.0% | 28.2% | teardown_ms |
| pig-095-ts | overhead/rpc-ext10 | chat | 20 | 2.9% | 17.9% | teardown_ms |
| pig-096-go | overhead/print-ext10 | chat | 10 | 8.8% | 22.1% | teardown_ms |
| pig-096-go | overhead/rpc-ext10 | chat | 20 | 3.0% | 44.9% | teardown_ms |
| pig-096-ts | overhead/print-ext10 | chat | 10 | 2.8% | 31.6% | teardown_ms |
| pig-096-ts | overhead/rpc-ext10 | chat | 20 | 2.5% | 29.9% | teardown_ms |

Minimum detectable effect of the reference's A/A pair over all cells: median 3.3%, worst 12.6%. A difference smaller than the cell's MDE cannot be seen in this run.

## Cell ids and rerun commands — PROVISIONAL

Every cell has an id, `<run id>::<workload>@<api>#<metric>`. `python3 -m buffon rerun <cell id> --site <your site profile>` repeats the plan of the run that holds the cell (its arms, rounds, seed and parameters) for that workload and API only, on your host, and compares your result with the original. The raw samples of every cell are in the run directory's raw.json; this report is generated from them and from nothing else, and `buffon verify` regenerates it to check that no number was edited.

| workload | api | metric | cell id |
|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | requests | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | side_requests | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#side_requests` |
| overhead/print-ext10 | chat | teardown_ms | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | requests | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | side_requests | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#side_requests` |
| overhead/rpc-ext10 | chat | teardown_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_extension_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_extension_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## Noise report — PROVISIONAL

How noisy this run was, from its own samples and the telemetry taken around each one (docs/TELEMETRY.md). The A/A figures compare each arm with its own identical copy, so they show what the host does to two runs of the same executable.

### Per metric

| metric | cells | A/A gap median | A/A gap worst | A/A floor median | A/A floor worst | CV median | CV worst | outliers / values | drift median |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cpu_ms | 2 | 0.8% | 10.8% | 4.0% | 26.8% | 6.5% | 21.3% | 11 / 672 | 2.1% |
| extensions_ready_cpu_ms | 1 | 0.8% | 4.6% | 6.5% | 12.2% | 8.6% | 27.2% | 8 / 336 | 3.1% |
| extensions_ready_ms | 1 | 1.1% | 6.5% | 7.8% | 14.5% | 9.4% | 31.1% | 11 / 336 | 1.1% |
| extensions_ready_rss_mib | 1 | 0.2% | 0.8% | 0.9% | 1.4% | 0.8% | 2.1% | 1 / 336 | 0.2% |
| first_request_cpu_ms | 1 | 0.8% | 7.2% | 6.6% | 15.4% | 6.4% | 25.2% | 8 / 336 | 1.9% |
| first_request_ms | 1 | 1.8% | 7.4% | 5.2% | 14.7% | 7.8% | 31.6% | 11 / 336 | 2.7% |
| peak_mem_mib | 2 | 0.1% | 2.9% | 2.3% | 4.9% | 2.5% | 9.7% | 45 / 672 | 0.2% |
| peak_rss_mib | 2 | 0.3% | 2.3% | 1.4% | 8.6% | 1.5% | 17.0% | 24 / 672 | 0.7% |
| ready_cpu_ms | 1 | 0.9% | 4.5% | 6.7% | 12.2% | 8.6% | 27.2% | 8 / 336 | 3.1% |
| ready_ms | 1 | 1.1% | 7.3% | 6.8% | 13.3% | 9.2% | 29.2% | 9 / 336 | 3.7% |
| ready_rss_mib | 1 | 0.2% | 0.8% | 0.9% | 1.5% | 0.8% | 2.2% | 1 / 336 | 0.2% |
| request_bytes | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| request_bytes_per_turn | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| requests | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| side_requests | 2 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 672 | n/a |
| teardown_ms | 2 | 4.3% | 12.5% | 29.7% | 46.9% | 24.9% | 76.3% | 6 / 672 | 11.8% |
| turn_cpu_mean_ms | 1 | 0.8% | 4.0% | 3.1% | 9.2% | 4.8% | 20.3% | 13 / 336 | 1.7% |
| turn_cpu_ms | 1 | 0.7% | 2.3% | 3.5% | 6.2% | 4.3% | 10.2% | 5 / 336 | 1.8% |
| turn_extension_cpu_ms | 1 | 0.4% | 2.1% | 3.5% | 5.8% | 4.4% | 4.8% | 3 / 336 | 1.4% |
| turn_harness_added_ms | 1 | 0.4% | 1.7% | 5.5% | 13.7% | 5.7% | 16.1% | 4 / 336 | 2.8% |
| turn_host_cpu_ms | 1 | 0.0% | 7.7% | 3.7% | 16.7% | 7.5% | 27.4% | 20 / 336 | 0.0% |
| turn_turn_gap_ms | 1 | 1.7% | 4.6% | 5.5% | 11.3% | 6.5% | 16.2% | 5 / 336 | 1.8% |
| turn_wall_ms | 1 | 1.1% | 4.9% | 3.6% | 10.1% | 5.0% | 10.1% | 4 / 336 | 2.5% |
| wall_ms | 1 | 1.8% | 4.7% | 5.3% | 16.6% | 7.9% | 25.7% | 9 / 336 | 3.1% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 672 measured (672 ok, 0 failed), 28 warm-up; telemetry on 672 of 672 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 6.7% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 601 passed at once, 71 waited (longest 35.6 s, 178.7 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 49.3% of the sample's CPU time. Clock: largest deviation 45.1% from the median 1525 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 672 of 672 (foreign_busy 163, clock_moved 671, gate_waited 71, swap 7).
- Telemetry cost: the collector's thread used 18.64 ms median per sample (worst 49.38 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 13.6 / 20.1; pinned CPUs busy over the run: mean 22.3%, max 56.4%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 672):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-ts-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-ts | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-096-go-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/rpc-ext10 | openai-completions | 1 | clock_moved, gate_waited |
| pig-095-ts-b | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095-ts | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095-go-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-095-go | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved, gate_waited |
| bolt-174 | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| blood-jan-ext | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-096-go-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-095-ts-b | overhead/print-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095-ts | overhead/print-ext10 | openai-completions | 1 | clock_moved, gate_waited |
| pig-095-go-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-095-go | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-ext10 | openai-completions | 1 | clock_moved, gate_waited |

### Samples and rounds not in the statistics

| reason | samples | rounds |
|---|---:|---:|
| warm-up round (kept in the raw data, excluded from the statistics by rule) | 28 | 1 |

Flags (buffon/report/thresholds.py):

- `throttled`: CFS throttled the sample's cgroup, an ancestor or the session (1 period or more)
- `foreign_busy`: the pinned CPUs were busy beyond the sample's own CPU time by more than 3% of their capacity (and 2 clock ticks per sqrt(CPU))
- `steal`: a hypervisor took more than 0.1% of the pinned CPUs' capacity
- `clock_moved`: the pinned CPUs' clock moved by more than 5% during the sample
- `gate_waited`: the quiet-host gate needed more than one reading before the sample started
- `swap`: the host swapped 1 page or more during the sample
- `thermal`: the pinned CPUs were thermally throttled 1 time or more during the sample
- `memory_events`: the kernel reported a memory.high, memory.max or OOM event for the sample's cgroup

## Failures, cannot-run and egress — PROVISIONAL

### Failed samples (every attempt is in the raw data; none is dropped)

None.

### Cannot run (never counted as a loss, win or tie)

None.

### Egress

Method: isolated-network-namespace. Any connection to a non-loopback address fails the sample and the run.
No harness connected outside the loopback.

## Not measured — PROVISIONAL

Projects that resemble Pi implementations and were left out, with the reason:

| project | reason |
|---|---|
| chinudotdev/pi-go | a Go library for building agents, not a runnable coding agent: there is no command to start, so there is nothing to put through a workload |
| qiz029/pi-agent-go | a Go SDK (client) for Pi's RPC protocol: it drives a Pi process, it is not an implementation of Pi; measuring it would measure Pi |
| rcarmo/go-ai | an inference API library (the model layer under rcarmo/gi), not a coding agent |

## Provenance — PROVISIONAL

Pins of the arms exactly as the run recorded them (arms.lock sha256 `df95a4a1c284e17eed087bab984c3e6cbf6b139e627ee8bd1b056d53954b3d24`). A third party who checks out the runner commit gets the same pins, and `buffon rerun` repeats a cell with them.

| arm | exact version | source | checksums | build | manifest sha256 | executable sha256 |
|---|---|---|---|---|---|---|
| blood-jan-ext | 0.1.14-alpha | https://github.com/arhen/pi-blood/releases/download/v0.1.14-alpha/pi-blood-linux-x86_64.tar.gz | artifact_sha256 `d41fa6a73319d5c118472e641d0ab6ef7a2397ed30020efff84b2a3b4e6234b8` | linux-x64 | `1c4944504dbfc061757053d46300cc19228372dbe82d1d6a0fe8ae476695c04f` | `e35984874f6b439124f89ebbcd78375270a229b37c1ed120a8a76aae8ee9b212` |
| bolt-174 | 1.7.4 | https://github.com/opensec-git/Pi-Bolt/releases/download/pi-bolt-v1.7.4/pi-bolt-linux-x64.tar.xz | artifact_sha256 `3982eee5a3f8dd7cf5c0fbf5870d59adb99edee45d202705a78c833e520edaa9` | linux-x64 | `8f5823068fbbdf64381dfbdd83d0a8e8ce6c06f0c3100a53c8f3a1cfda1a3b97` | `2174492f6b98babf8f7aedc66c597835affd0f43dc9362d0129288fcf195eeea` |
| pi-node | 1.12.0 | @earendil-works/pi-coding-agent@1.12.0 | integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==`<br>package_lock_sha256 `723aded789de275b7270d54bd36f651275f070aa0f063001518df7536c740b85` | node 24.22.2; linux-x64 | `4a0ee6940989e98d840ae13162cf635372a14e78e0301cf04b86dae6ae748b6e` | `e79626f2dd6f94aa45d30f3fa63cd84319a6eefcd150b353cfaf274366926774` |
| pig-095-go | 0.9.5 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig-0.9.5-linux-amd64.tar.gz | artifact_sha256 `0529a6ddf72a20d13c813df8cdfcafb66640238c3bf22d1c479cf0f302a975fd` | linux-x64 | `cc6f17887852eaec4d2aea6723003efa1babf9cc27152772375170e12658a103` | `a9da4964d9c0fd84e4795033b8d535c254c4be3babcdb5e42486379625741f8c` |
| pig-095-ts | 0.9.5 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig-0.9.5-linux-amd64.tar.gz | artifact_sha256 `0529a6ddf72a20d13c813df8cdfcafb66640238c3bf22d1c479cf0f302a975fd` | linux-x64 | `abb3b98a9cb9ec50ab667766407019f677c31379bea3e74139e7e13c69e56b3b` | `a9da4964d9c0fd84e4795033b8d535c254c4be3babcdb5e42486379625741f8c` |
| pig-096-go | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `79065797538b224d3ba8e1c46ce731c4a88bc4e7547f5f71b5d8af4b94da4c68` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-096-ts | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `7bbac9263545aa2f7ff2a752e8396b9a941117e27f6cb7330f07d7bdecae9515` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |

## Arms and environment — PROVISIONAL

| arm | version | version line | executable sha256 | footprint | install | licence |
|---|---|---|---|---|---|---|
| blood-jan-ext | 0.1.14-alpha | 0.1.14-alpha | `e35984874f6b4391` | 17.3 MB | release archive (https://github.com/arhen/pi-blood/releases/download/v0.1.14-) | MIT |
| bolt-174 | 1.7.4 | Pi-Bolt 1.7.4, Pi 1.12.0, linux-x64, JIT off | `2174492f6b98babf` | 168.7 MB | release archive (https://github.com/opensec-git/Pi-Bolt/releases/download/pi-) | MIT |
| pi-node | 1.12.0 | 1.12.0 | `e79626f2dd6f94aa` | 125.6 MB + node 202 MB | npm ci --ignore-scripts (@earendil-works/pi-coding-agent) | MIT |
| pig-095-go | 0.9.5 | 1.9.0 | `a9da4964d9c0fd84` | 64.0 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig) | MIT |
| pig-095-ts | 0.9.5 | 1.9.0 | `a9da4964d9c0fd84` | 64.0 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig) | MIT |
| pig-096-go | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
| pig-096-ts | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |

A/A copies run the same executable as their original (same sha256), installed as their own copy of the install tree.

### Run 1 facts

| field | value |
|---|---|
| cpu_model | Intel(R) Xeon(R) Platinum 8468 |
| logical_cpus | 192 |
| pinned_cpus | 52-55 |
| mock_cpus | 56 |
| governors | {"52": "powersave", "53": "powersave", "54": "powersave", "55": "powersave"} |
| fixed_clock | false |
| smt_active | true |
| cpus_allowed | 52-56 |
| container | container |
| node | null |
| pod | null |
| kernel | 6.8.0-124-generic |
| memory_gib | 1511.5 |
| idle_before | {"52": 0.1409, "53": 0.1271, "54": 0.1367, "55": 0.1342, "148": 0.0878, "149": 0.1047, "150": 0.1074, "151": 0.1044} |
| idle_after | {"52": 0.057, "53": 0.0644, "54": 0.0606, "55": 0.0642, "148": 0.1171, "149": 0.0906, "150": 0.0671, "151": 0.0574} |
| load_before | [13.625, 18.0791015625, 19.69970703125] |
| load_after | [20.06298828125, 25.99951171875, 23.224609375] |
| throttled_usec | 0 |
| cpumon | {"samples": 1141, "pinned_busy_mean": 0.2230008461849206, "pinned_busy_max": 0.5636363636363636, "host_busy_mean": 0.1016847290145437} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **blood-jan-ext**: `HOME=<work>/blood-jan-ext-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-ext-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/state`
- **blood-jan-ext-b**: `HOME=<work>/blood-jan-ext-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-ext-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/state`
- **bolt-174**: `HOME=<work>/bolt-174-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/state`
- **bolt-174-b**: `HOME=<work>/bolt-174-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/state`
- **pi-node**: `HOME=<work>/pi-node-a-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-v497hbi8/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-v497hbi8/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/state`
- **pig-095-go**: `HOME=<work>/pig-095-go-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-v497hbi8/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-go-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-go-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-go-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.local/state`
- **pig-095-go-b**: `HOME=<work>/pig-095-go-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-v497hbi8/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-go-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-go-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-go-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.local/state`
- **pig-095-ts**: `HOME=<work>/pig-095-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.local/state`
- **pig-095-ts-b**: `HOME=<work>/pig-095-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.local/state`
- **pig-096-go**: `HOME=<work>/pig-096-go-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-v497hbi8/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/state`
- **pig-096-go-b**: `HOME=<work>/pig-096-go-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-v497hbi8/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/state`
- **pig-096-ts**: `HOME=<work>/pig-096-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/state`
- **pig-096-ts-b**: `HOME=<work>/pig-096-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-v497hbi8/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-v497hbi8/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/state`

### Runtime settings

Buffon pins CPUs but sets no runtime tuning of its own. An arm runs at its harness's shipped default except for the variables its manifest sets:

| arm | set by the manifest | left at the harness default |
|---|---|---|
| blood-jan-ext | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bolt-174 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pi-node | `NODE_COMPILE_CACHE={install_dir}/node-compile-cache` | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-095-go | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-095-ts | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-go | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-ts | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |

### Declared divergences

Where an arm does different work by its own account, its median is shown and not compared (no ratio, no grade):

| arm | workloads | metrics | reason | source |
|---|---|---|---|---|
| bolt-174 | `streaming/tui-*` | all | Pi-Bolt's fullscreen TUI scrolls the rows that only moved (a scroll region) and draws only the rows that changed | https://github.com/opensec-git/Pi-Bolt/blob/pi-bolt-v1.7.4/packages/tui/src/tui-alt-screen.ts |

---
*PROVISIONAL: generated from 1 run directory by `buffon report`; 11 notes: calibration_cv 6.7%, aa_cv_cpu 6.5%, aa_gap_max 12.5%, aa_floor_max 46.9%, flagged_fraction 100.0%, foreign_cpu_p95 49.3%, gate_slow_fraction 10.6%, clock_deviation 45.1%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
