# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (9)**: calibration_cv 5.3%, aa_cv_cpu 8.3%, aa_gap_max 18.6%, aa_floor_max 50.9%, flagged_fraction 100.0%, clock_deviation 41.3%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: the calibration gate failed (max CV 5.3% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 1 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan-ext, bolt-174, pi-node, pig-095-go, pig-095-ts, pig-096-go, pig-096-ts (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `b8276b10dd0e7bb226e384c5f607dd5327401ad6b9c0a78babdfc897ec9bdafc` |
| runner commit / tree | `d59743869b21` / `cf24c57f9fa3` |
| run 1 | site `None` (None), 24 measured + 1 warm-up rounds, harness CPUs `26,27,28,29`, mock CPUs `30`, Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz, kernel 5.15.0-208-generic, meter rusage; load before/after 0.5 / 1.4; calibration: CV 5.3% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

9 notes: calibration_cv 5.3%, aa_cv_cpu 8.3%, aa_gap_max 18.6%, aa_floor_max 50.9%, flagged_fraction 100.0%, clock_deviation 41.3%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 5.3% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 8.3% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print-ext10 chat teardown_ms bolt-174-b: 25.7%; overhead/print-ext10 chat first_request_ms bolt-174: 25.4%; overhead/print-ext10 chat wall_ms bolt-174: 24.9% |
| A/A gap between a harness and its own copy, largest cell | 18.6% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/rpc-ext10 chat ready_cpu_ms blood-jan-ext: 18.6%; overhead/rpc-ext10 chat extensions_ready_cpu_ms blood-jan-ext: 18.5%; overhead/print-ext10 chat first_request_ms bolt-174: 17.6% |
| A/A noise floor, worst scored cell | 50.9% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/print-ext10 chat first_request_ms: 50.9%; overhead/print-ext10 chat wall_ms: 47.7%; overhead/print-ext10 chat first_request_cpu_ms: 47.5% |
| Measured samples with at least one host flag | 100.0% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 41.3% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 1.9% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.5% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| A/A noise floor, median over scored cells | 2.5% | up to 3.0% | ok | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. |
| Measured values flagged by the MAD rule | 0.8% | up to 2.0% | ok | Share of measured values far from the median of their cell. Outliers are counted and never removed. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 0.2% | up to 1.0% | ok | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 0.1% | up to 1.0% | ok | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 1.0% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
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
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: the calibration gate failed (max CV 5.3% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 1 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

**Trust: Noisy** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 9.

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | blood-jan-ext (pi-blood 0.1.14-alpha (ext10)) | **100 (A+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 17.3 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 2 | bolt-174 (Pi-Bolt 1.7.4) | **95 (A)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 168.7 MB; linux-x64 | 94-95 | 91-99, rank 2-2 |
| 3 | pig-095-go (PiG 0.9.5, ten Go SDK extensions, packed cell) | **83 (B)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 83-83 | 82-83, rank 3-3 |
| 4 | pig-096-go (PiG 0.9.6, ten Go SDK extensions, packed cell) | **82 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 82-82 | 81-83, rank 4-4 |
| 5 | pig-096-ts (PiG 0.9.6, ten TypeScript extensions, Node, packed cell) | **68 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 67-68 | 67-68, rank 5-5 |
| 6 | pig-095-ts (PiG 0.9.5, ten TypeScript extensions, Node, packed cell) | **67 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.0 MB; linux-x64 | 67-67 | 67-67, rank 6-6 |

### Below the reference — PROVISIONAL

- **pig-095-ts**: ext10 67 (D+) at 1.24x the reference's cost
- **pig-096-ts**: ext10 68 (D+) at 1.17x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| blood-jan-ext | 32/32 | overhead | 7 | 0 | 3 | 19 |
| bolt-174 | 32/32 | overhead | 4 | 0 | 2 | 23 |
| pig-095-go | 32/32 | overhead | 6 | 0 | 2 | 21 |
| pig-095-ts | 32/32 | overhead | 12 | 0 | 4 | 13 |
| pig-096-go | 32/32 | overhead | 7 | 0 | 2 | 20 |
| pig-096-ts | 32/32 | overhead | 14 | 0 | 3 | 12 |

## blood-jan-ext against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 6.44 | 1.97 [1.89, 2.13] | 10.4% | 9.9% | 12.3% / 5.3% | 0.513 / 0.334 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 42.8 | 1.85 [1.74, 1.95] | 13.0% | 9.1% | 11.1% / 5.5% | 3.07 / 3.97 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 13.1 | 1.38 [1.31, 1.5] | 14.7% | 9.0% | 12.5% / 4.6% | 1.52 / 0.689 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.26M | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 63,223 | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 28.9 | 0.968 [0.933, 1] | 11.9% | 7.7% | 8.8% / 2.7% | 2.89 / 0.408 | 0 / 1 | 0.0926 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 60.1 | 0.0407 [0.0389, 0.0438] | 14.6% | 5.3% | 8.0% / 18.7% | 117 / 11.5 | 0 / 3 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 54.8 | 0.0386 [0.037, 0.0409] | 13.6% | 5.1% | 8.0% / 18.9% | 102 / 10.7 | 0 / 5 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 51.6 | 0.0526 [0.0499, 0.0565] | 24.4% | 7.3% | 11.0% / 20.0% | 105 / 10.8 | 0 / 5 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 18.8 | 0.118 [0.117, 0.12] | 1.3% | 1.0% | 1.1% / 1.1% | 2.53 / 0.259 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 17.7 | 0.111 [0.0967, 0.117] | 21.8% | 1.0% | 1.2% / 10.1% | 3.2 / 3.44 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 4.99 | 0.102 [0.0895, 0.17] | 40.0% | 15.6% | 16.4% / 24.1% | 14 / 2.37 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 57.9 | 0.0561 [0.0535, 0.0686] | 22.0% | 7.5% | 11.0% / 20.9% | 114 / 18.6 | 0 / 2 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 580 | 0.262 [0.253, 0.278] | 10.0% | 6.2% | 5.1% / 4.7% | 146 / 40.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 54.0 | 0.0396 [0.038, 0.0466] | 37.1% | 7.4% | 5.1% / 16.9% | 77.4 / 12.1 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 59.4 | 0.0632 [0.0604, 0.0687] | 24.8% | 10.8% | 7.3% / 15.6% | 79 / 8.65 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 18.4 | 0.12 [0.118, 0.12] | 1.9% | 1.0% | 1.0% / 1.3% | 1.92 / 0.276 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 19.1 | 0.0955 [0.0947, 0.0964] | 2.0% | 2.5% | 3.0% / 2.6% | 4.85 / 0.331 | 6 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 19.1 | 0.0955 [0.0947, 0.0963] | 2.0% | 2.5% | 3.0% / 2.4% | 4.85 / 0.287 | 6 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 53.8 | 0.0395 [0.0379, 0.0464] | 37.2% | 7.4% | 5.1% / 17.0% | 77.5 / 12 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 54.7 | 0.0585 [0.0552, 0.0646] | 30.5% | 10.9% | 7.3% / 16.7% | 80.5 / 9.47 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 18.4 | 0.12 [0.118, 0.12] | 1.9% | 1.0% | 1.0% / 1.3% | 1.92 / 0.276 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 5.32 | 0.161 [0.144, 0.168] | 9.9% | 11.9% | 15.4% / 9.1% | 6.11 / 0.517 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 27.8 | 0.823 [0.796, 0.873] | 8.0% | 5.3% | 7.4% / 3.2% | 3.08 / 1.34 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 26.0 | 0.623 [0.607, 0.702] | 11.3% | 6.3% | 8.3% / 4.3% | 5.25 / 2 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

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
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 123 | 0.083 [0.0787, 0.119] | 46.9% | 5.3% | 8.0% / 24.4% | 117 / 64.2 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 117 | 0.0825 [0.0783, 0.119] | 47.5% | 5.1% | 8.0% / 24.7% | 102 / 61.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 116 | 0.119 [0.107, 0.165] | 50.9% | 7.3% | 11.0% / 25.4% | 105 / 63.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 53.9 | 0.34 [0.338, 0.344] | 1.2% | 1.0% | 1.1% / 0.7% | 2.53 / 0.417 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 52.7 | 0.331 [0.327, 0.337] | 1.8% | 1.0% | 1.2% / 1.3% | 3.2 / 1.23 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 5.21 | 0.107 [0.0911, 0.146] | 36.2% | 15.6% | 16.4% / 21.6% | 14 / 1.52 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 127 | 0.123 [0.108, 0.167] | 47.7% | 7.5% | 11.0% / 24.9% | 114 / 65.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 265 | 0.12 [0.108, 0.135] | 23.8% | 6.2% | 5.1% / 13.3% | 146 / 59.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 138 | 0.101 [0.0857, 0.128] | 46.4% | 7.4% | 5.1% / 21.1% | 77.4 / 59 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 133 | 0.141 [0.119, 0.181] | 47.4% | 10.8% | 7.3% / 21.5% | 79 / 57.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 52.6 | 0.343 [0.342, 0.344] | 0.7% | 1.0% | 1.0% / 0.4% | 1.92 / 0.158 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 59.0 | 0.294 [0.293, 0.297] | 1.0% | 2.5% | 3.0% / 0.6% | 4.85 / 0.504 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 59.0 | 0.295 [0.293, 0.297] | 1.0% | 2.5% | 3.0% / 0.6% | 4.85 / 0.479 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 138 | 0.101 [0.0857, 0.128] | 46.5% | 7.4% | 5.1% / 21.1% | 77.5 / 59 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 130 | 0.14 [0.117, 0.178] | 47.2% | 10.9% | 7.3% / 21.5% | 80.5 / 56.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 52.6 | 0.343 [0.342, 0.344] | 0.7% | 1.0% | 1.0% / 0.4% | 1.92 / 0.158 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 8.36 | 0.253 [0.23, 0.267] | 10.1% | 11.9% | 15.4% / 7.9% | 6.11 / 0.972 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 5.57 | 0.165 [0.15, 0.176] | 10.6% | 5.3% | 7.4% / 8.9% | 3.08 / 0.766 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 5.22 | 0.175 [0.163, 0.186] | 11.9% | 7.7% | 8.8% / 7.7% | 2.89 / 0.554 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 0.692 | 0.212 [0.2, 0.228] | 10.4% | 9.9% | 12.3% / 6.9% | 0.513 / 0.0665 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 5.5 | 0.132 [0.129, 0.147] | 11.3% | 6.3% | 8.3% / 10.7% | 5.25 / 0.625 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 2.69 | 0.283 [0.26, 0.31] | 14.7% | 9.0% | 12.5% / 7.0% | 1.52 / 0.246 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 10.9 | 0.472 [0.4, 0.522] | 20.9% | 9.1% | 11.1% / 15.4% | 3.07 / 3.17 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## pig-095-go against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 47.7 | 14.6 [14.0, 15.7] | 10.4% | 9.9% | 12.3% / 2.5% | 0.513 / 1.81 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 55.7 | 5.86 [5.54, 6.33] | 14.7% | 9.0% | 12.5% / 3.4% | 1.52 / 1.47 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 171 | 5.73 [5.52, 5.93] | 11.9% | 7.7% | 8.8% / 3.1% | 2.89 / 7.57 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 122 | 5.25 [4.97, 5.47] | 13.0% | 9.1% | 11.1% / 3.2% | 3.07 / 3.37 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 167 | 4.94 [4.79, 5.22] | 8.0% | 5.3% | 7.4% / 1.1% | 3.08 / 1.54 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 3,357 | 1.52 [1.47, 1.56] | 7.3% | 6.2% | 5.1% / 1.1% | 146 / 34.8 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 196 | 0.133 [0.126, 0.14] | 7.3% | 5.3% | 8.0% / 9.7% | 117 / 19.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 166 | 0.117 [0.111, 0.124] | 8.0% | 5.1% | 8.0% / 10.4% | 102 / 17.7 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 132 | 0.134 [0.128, 0.145] | 13.8% | 7.3% | 11.0% / 10.5% | 105 / 19.4 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 59.3 | 0.374 [0.369, 0.381] | 2.0% | 1.0% | 1.1% / 2.3% | 2.53 / 2.05 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 57.2 | 0.359 [0.352, 0.375] | 5.8% | 1.0% | 1.2% / 6.9% | 3.2 / 3.64 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 20.0 | 0.41 [0.382, 0.549] | 36.2% | 15.6% | 16.4% / 11.3% | 14 / 3.43 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 156 | 0.152 [0.143, 0.165] | 12.0% | 7.5% | 11.0% / 9.9% | 114 / 18.8 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 157 | 0.115 [0.109, 0.121] | 10.0% | 7.4% | 5.1% / 6.5% | 77.4 / 12.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 169 | 0.18 [0.171, 0.189] | 13.4% | 10.8% | 7.3% / 9.7% | 79 / 17.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 57.8 | 0.377 [0.371, 0.381] | 2.0% | 1.0% | 1.0% / 1.7% | 1.92 / 1.69 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 78.1 | 0.39 [0.389, 0.394] | 1.0% | 2.5% | 3.0% / 1.2% | 4.85 / 1.05 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 78.7 | 0.393 [0.391, 0.397] | 0.8% | 2.5% | 3.0% / 1.2% | 4.85 / 0.983 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 157 | 0.115 [0.109, 0.121] | 10.2% | 7.4% | 5.1% / 6.5% | 77.5 / 13 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 137 | 0.147 [0.139, 0.153] | 13.6% | 10.9% | 7.3% / 11.0% | 80.5 / 11.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 57.8 | 0.377 [0.371, 0.381] | 2.0% | 1.0% | 1.0% / 1.7% | 1.92 / 1.69 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 58,898 | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 12.6 | 0.382 [0.35, 0.408] | 13.2% | 11.9% | 15.4% / 8.4% | 6.11 / 1.55 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 34.0 | 0.814 [0.8, 0.907] | 11.3% | 6.3% | 8.3% / 1.5% | 5.25 / 0.125 | 0 / 10 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

## pig-095-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 41.6 | 12.7 [12.3, 13.7] | 10.4% | 9.9% | 12.3% / 3.7% | 0.513 / 2.51 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 65.4 | 6.88 [6.53, 7.41] | 14.7% | 9.0% | 12.5% / 3.1% | 1.52 / 2.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 188 | 6.3 [6.09, 6.52] | 11.9% | 7.7% | 8.8% / 1.9% | 2.89 / 3.08 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 141 | 6.1 [5.78, 6.39] | 13.0% | 9.1% | 11.1% / 2.9% | 3.07 / 5.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 200 | 5.92 [5.74, 6.26] | 8.0% | 5.3% | 7.4% / 1.5% | 3.08 / 4.06 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 5,142 | 2.33 [2.26, 2.39] | 7.3% | 6.2% | 5.1% / 2.3% | 146 / 135 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 374 | 1.87 [1.76, 1.93] | 6.2% | 2.5% | 3.0% / 6.1% | 4.85 / 40.5 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 373 | 1.86 [1.76, 1.93] | 5.9% | 2.5% | 3.0% / 5.9% | 4.85 / 40.4 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 54.3 | 1.64 [1.49, 1.74] | 11.7% | 11.9% | 15.4% / 10.7% | 6.11 / 7.45 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 195 | 1.27 [1.25, 1.3] | 4.8% | 1.0% | 1.0% / 4.3% | 1.92 / 13.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 195 | 1.27 [1.25, 1.3] | 4.5% | 1.0% | 1.0% / 4.1% | 1.92 / 12.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 185 | 1.16 [1.16, 1.18] | 1.4% | 1.0% | 1.1% / 1.2% | 2.53 / 2.77 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 55.1 | 1.13 [1.09, 1.51] | 36.2% | 15.6% | 16.4% / 6.1% | 14 / 3.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 43.0 | 1.03 [1.02, 1.15] | 11.3% | 6.3% | 8.3% / 1.3% | 5.25 / 1 | 0 / 0 | 0.00045 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 1,067 | 0.723 [0.696, 0.77] | 6.9% | 5.3% | 8.0% / 10.2% | 117 / 89.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 993 | 0.7 [0.671, 0.742] | 7.0% | 5.1% | 8.0% / 10.8% | 102 / 84.7 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 660 | 0.673 [0.638, 0.718] | 9.2% | 7.3% | 11.0% / 12.6% | 105 / 70.1 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 118 | 0.741 [0.733, 0.754] | 1.7% | 1.0% | 1.2% / 1.7% | 3.2 / 3.56 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,762 | 0.979 [0.979, 0.979] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 716 | 0.694 [0.66, 0.753] | 10.2% | 7.5% | 11.0% / 11.7% | 114 / 65.4 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 1,053 | 0.772 [0.749, 0.813] | 10.0% | 7.4% | 5.1% / 9.4% | 77.4 / 133 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 771 | 0.82 [0.781, 0.849] | 13.4% | 10.8% | 7.3% / 9.8% | 79 / 77.1 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 1,045 | 0.767 [0.746, 0.807] | 10.2% | 7.4% | 5.1% / 9.7% | 77.5 / 143 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 744 | 0.796 [0.756, 0.828] | 13.6% | 10.9% | 7.3% / 10.1% | 80.5 / 86.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 58,898 | 0.995 [0.995, 0.995] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## pig-096-go against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 60.3 | 18.5 [17.7, 19.9] | 10.4% | 9.9% | 12.3% / 3.6% | 0.513 / 2.72 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 68.7 | 7.23 [6.8, 7.81] | 14.7% | 9.0% | 12.5% / 3.9% | 1.52 / 2.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 202 | 6.78 [6.5, 7.01] | 11.9% | 7.7% | 8.8% / 3.6% | 2.89 / 6.09 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 149 | 6.42 [6.08, 6.68] | 13.0% | 9.1% | 11.1% / 3.0% | 3.07 / 4.07 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 198 | 5.86 [5.69, 6.19] | 8.0% | 5.3% | 7.4% / 1.1% | 3.08 / 2.21 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 3,929 | 1.78 [1.72, 1.83] | 7.3% | 6.2% | 5.1% / 1.7% | 146 / 65.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 63.0 | 1.51 [1.48, 1.67] | 11.3% | 6.3% | 8.3% / 1.8% | 5.25 / 1.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 195 | 0.132 [0.126, 0.138] | 6.9% | 5.3% | 8.0% / 8.5% | 117 / 17.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 164 | 0.116 [0.11, 0.121] | 8.0% | 5.1% | 8.0% / 8.9% | 102 / 16.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 131 | 0.133 [0.124, 0.145] | 13.7% | 7.3% | 11.0% / 10.7% | 105 / 19.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 59.8 | 0.378 [0.372, 0.384] | 2.1% | 1.0% | 1.1% / 2.4% | 2.53 / 2.23 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 59.7 | 0.374 [0.369, 0.385] | 7.0% | 1.0% | 1.2% / 5.2% | 3.2 / 2.89 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 21.6 | 0.443 [0.419, 0.61] | 36.2% | 15.6% | 16.4% / 11.5% | 14 / 3.51 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 156 | 0.152 [0.142, 0.164] | 11.3% | 7.5% | 11.0% / 10.1% | 114 / 19.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 154 | 0.113 [0.109, 0.122] | 12.3% | 7.4% | 5.1% / 14.7% | 77.4 / 21.5 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 149 | 0.158 [0.148, 0.168] | 14.6% | 10.8% | 7.3% / 14.1% | 79 / 24.3 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 58.3 | 0.38 [0.376, 0.383] | 1.6% | 1.0% | 1.0% / 1.2% | 1.92 / 0.967 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 82.0 | 0.41 [0.407, 0.415] | 1.2% | 2.5% | 3.0% / 1.7% | 4.85 / 1.94 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 82.7 | 0.413 [0.409, 0.418] | 1.4% | 2.5% | 3.0% / 1.7% | 4.85 / 2.48 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 154 | 0.113 [0.108, 0.122] | 12.3% | 7.4% | 5.1% / 14.7% | 77.5 / 21.1 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 125 | 0.133 [0.125, 0.152] | 18.1% | 10.9% | 7.3% / 14.7% | 80.5 / 23.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 58.3 | 0.38 [0.376, 0.383] | 1.5% | 1.0% | 1.0% / 1.3% | 1.92 / 0.972 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 12.8 | 0.387 [0.346, 0.403] | 12.9% | 11.9% | 15.4% / 10.0% | 6.11 / 1.42 | 1 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-096-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.26 | 54.4 | 16.7 [16.0, 17.9] | 10.4% | 9.9% | 12.3% / 2.6% | 0.513 / 1.98 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 9.5 | 74.0 | 7.79 [7.38, 8.47] | 14.7% | 9.0% | 12.5% / 2.3% | 1.52 / 2.58 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 23.2 | 158 | 6.82 [6.45, 7.12] | 13.0% | 9.1% | 11.1% / 2.5% | 3.07 / 4.7 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 29.8 | 202 | 6.76 [6.53, 6.98] | 11.9% | 7.7% | 8.8% / 1.2% | 2.89 / 2.5 | 0 / 1 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 33.8 | 197 | 5.83 [5.67, 6.16] | 8.0% | 5.3% | 7.4% / 0.5% | 3.08 / 1.52 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,210 | 4,746 | 2.15 [2.08, 2.21] | 7.3% | 6.2% | 5.1% / 1.0% | 146 / 68.1 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 41.8 | 71.5 | 1.71 [1.69, 1.91] | 11.3% | 6.3% | 8.3% / 0.8% | 5.25 / 1 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 282 | 1.41 [1.39, 1.42] | 1.1% | 2.5% | 3.0% / 1.2% | 4.85 / 5.85 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 279 | 1.39 [1.38, 1.41] | 1.1% | 2.5% | 3.0% / 1.2% | 4.85 / 5.56 | 6 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 33.0 | 38.1 | 1.15 [1.02, 1.23] | 10.5% | 11.9% | 15.4% / 9.2% | 6.11 / 4.74 | 1 / 0 | 0.00285 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 169 | 1.1 [1.09, 1.11] | 0.7% | 1.0% | 1.0% / 0.7% | 1.92 / 1.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 169 | 1.1 [1.09, 1.1] | 0.7% | 1.0% | 1.0% / 0.7% | 1.92 / 1.89 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 159 | 164 | 1.04 [1.03, 1.05] | 1.2% | 1.0% | 1.1% / 1.6% | 2.53 / 1.7 | 0 / 2 | 0.0003 | yes ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 165 | 1.03 [1.03, 1.05] | 1.6% | 1.0% | 1.2% / 1.6% | 3.2 / 1.46 | 0 / 2 | 0.0003 | yes ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 48.8 | 49.2 | 1.01 [0.928, 1.35] | 36.2% | 15.6% | 16.4% / 11.1% | 14 / 5.63 | 0 / 0 | 0.0527 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,477 | 897 | 0.607 [0.567, 0.641] | 11.0% | 5.3% | 8.0% / 9.1% | 117 / 96.5 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,418 | 821 | 0.579 [0.542, 0.606] | 11.5% | 5.1% | 8.0% / 9.3% | 102 / 88.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 980 | 600 | 0.612 [0.571, 0.648] | 12.5% | 7.3% | 11.0% / 11.3% | 105 / 75.6 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,032 | 651 | 0.631 [0.584, 0.678] | 11.9% | 7.5% | 11.0% / 10.8% | 114 / 84.2 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,364 | 826 | 0.605 [0.581, 0.631] | 10.0% | 7.4% | 5.1% / 6.1% | 77.4 / 54.9 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 940 | 666 | 0.709 [0.683, 0.756] | 13.4% | 10.8% | 7.3% / 6.8% | 79 / 64.2 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,362 | 824 | 0.605 [0.58, 0.631] | 10.2% | 7.4% | 5.1% / 6.1% | 77.5 / 54.8 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 935 | 647 | 0.692 [0.659, 0.726] | 13.6% | 10.9% | 7.3% / 7.0% | 80.5 / 50.7 | 0 / 0 | 0.0003 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.0003 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan-ext | overhead/print-ext10 | chat | 10 | 14.6% | 40.0% | teardown_ms |
| blood-jan-ext | overhead/rpc-ext10 | chat | 19 | 2.9% | 37.2% | ready_cpu_ms |
| bolt-174 | overhead/print-ext10 | chat | 10 | 29.8% | 50.9% | first_request_ms |
| bolt-174 | overhead/rpc-ext10 | chat | 19 | 7.0% | 47.4% | extensions_ready_ms |
| pi-node | overhead/print-ext10 | chat | 10 | 6.0% | 36.2% | teardown_ms |
| pi-node | overhead/rpc-ext10 | chat | 19 | 9.9% | 14.7% | turn_turn_gap_ms |
| pig-095-go | overhead/print-ext10 | chat | 10 | 7.3% | 13.8% | first_request_ms |
| pig-095-go | overhead/rpc-ext10 | chat | 20 | 1.6% | 13.2% | teardown_ms |
| pig-095-ts | overhead/print-ext10 | chat | 10 | 5.1% | 7.6% | first_request_ms |
| pig-095-ts | overhead/rpc-ext10 | chat | 20 | 2.8% | 11.7% | teardown_ms |
| pig-096-go | overhead/print-ext10 | chat | 10 | 7.0% | 13.7% | first_request_ms |
| pig-096-go | overhead/rpc-ext10 | chat | 20 | 1.6% | 18.1% | ready_ms |
| pig-096-ts | overhead/print-ext10 | chat | 10 | 8.9% | 12.5% | first_request_ms |
| pig-096-ts | overhead/rpc-ext10 | chat | 20 | 1.1% | 10.5% | teardown_ms |

Minimum detectable effect of the reference's A/A pair over all cells: median 5.3%, worst 15.6%. A difference smaller than the cell's MDE cannot be seen in this run.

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
| cpu_ms | 2 | 1.1% | 16.1% | 7.1% | 46.9% | 8.3% | 24.4% | 5 / 672 | 2.4% |
| extensions_ready_cpu_ms | 1 | 1.9% | 18.5% | 10.0% | 46.4% | 10.6% | 21.1% | 4 / 336 | 5.8% |
| extensions_ready_ms | 1 | 4.3% | 12.0% | 13.4% | 47.4% | 12.6% | 21.5% | 1 / 336 | 8.7% |
| extensions_ready_rss_mib | 1 | 0.2% | 1.4% | 1.6% | 4.8% | 1.2% | 4.7% | 1 / 336 | 0.3% |
| first_request_cpu_ms | 1 | 2.1% | 16.0% | 8.0% | 47.5% | 10.6% | 24.7% | 6 / 336 | 3.8% |
| first_request_ms | 1 | 2.0% | 17.6% | 13.7% | 50.9% | 12.3% | 25.4% | 6 / 336 | 5.8% |
| peak_mem_mib | 2 | 0.3% | 1.1% | 1.2% | 5.9% | 1.5% | 5.9% | 18 / 672 | 0.7% |
| peak_rss_mib | 2 | 0.4% | 8.7% | 1.7% | 21.8% | 1.9% | 10.3% | 19 / 672 | 0.7% |
| ready_cpu_ms | 1 | 1.8% | 18.6% | 10.2% | 46.5% | 10.6% | 21.1% | 4 / 336 | 5.9% |
| ready_ms | 1 | 2.7% | 12.3% | 13.6% | 47.2% | 12.4% | 21.5% | 3 / 336 | 6.6% |
| ready_rss_mib | 1 | 0.2% | 1.4% | 1.5% | 4.5% | 1.2% | 4.4% | 0 / 336 | 0.4% |
| request_bytes | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| request_bytes_per_turn | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| requests | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 672 | 0.0% |
| side_requests | 2 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 672 | n/a |
| teardown_ms | 2 | 2.4% | 12.2% | 10.6% | 40.0% | 11.0% | 25.7% | 1 / 672 | 4.4% |
| turn_cpu_mean_ms | 1 | 0.4% | 2.6% | 1.4% | 10.6% | 1.6% | 8.9% | 1 / 336 | 0.5% |
| turn_cpu_ms | 1 | 0.5% | 4.4% | 2.5% | 11.9% | 3.0% | 8.8% | 4 / 336 | 1.3% |
| turn_extension_cpu_ms | 1 | 0.3% | 0.6% | 1.4% | 1.6% | 1.5% | 2.1% | 0 / 336 | 0.3% |
| turn_harness_added_ms | 1 | 0.4% | 1.5% | 2.8% | 10.4% | 3.6% | 13.0% | 1 / 336 | 1.3% |
| turn_host_cpu_ms | 1 | 0.0% | 5.8% | 1.8% | 11.3% | 1.6% | 10.7% | 10 / 336 | 0.0% |
| turn_turn_gap_ms | 1 | 0.6% | 2.5% | 2.9% | 14.7% | 3.5% | 13.2% | 2 / 336 | 2.8% |
| turn_wall_ms | 1 | 0.7% | 6.0% | 2.6% | 20.9% | 3.1% | 15.4% | 0 / 336 | 3.1% |
| wall_ms | 1 | 1.9% | 14.1% | 11.9% | 47.7% | 11.6% | 24.9% | 3 / 336 | 6.4% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 672 measured (672 ok, 0 failed), 28 warm-up; telemetry on 672 of 672 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 5.3% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 671 passed at once, 1 waited (longest 1.5 s, 1.5 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 0.2% of the sample's CPU time. Clock: largest deviation 41.3% from the median 1383 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 672 of 672 (foreign_busy 3, clock_moved 672, gate_waited 1).
- Telemetry cost: the collector's thread used 20.21 ms median per sample (worst 76.81 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 0.5 / 1.4; pinned CPUs busy over the run: mean 19.4%, max 39.5%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 672):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-ts-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-ts | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-095-ts-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-095-ts | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-095-go-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-095-go | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-095-ts-b | overhead/print-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095-ts | overhead/print-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095-go-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-095-go | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |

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

Pins of the arms exactly as the run recorded them (arms.lock sha256 `b8276b10dd0e7bb226e384c5f607dd5327401ad6b9c0a78babdfc897ec9bdafc`). A third party who checks out the runner commit gets the same pins, and `buffon rerun` repeats a cell with them.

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
| cpu_model | Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz |
| logical_cpus | 72 |
| pinned_cpus | 26-29 |
| mock_cpus | 30 |
| governors | {"26": "schedutil", "27": "schedutil", "28": "schedutil", "29": "schedutil"} |
| fixed_clock | false |
| smt_active | true |
| cpus_allowed | 26-30 |
| container | container |
| node | null |
| pod | null |
| kernel | 5.15.0-208-generic |
| memory_gib | 755.7 |
| idle_before | {"26": 0.0, "27": 0.0033, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0} |
| idle_after | {"26": 0.0, "27": 0.0, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0} |
| load_before | [0.4794921875, 0.9228515625, 1.54052734375] |
| load_after | [1.39111328125, 1.69677734375, 1.81005859375] |
| throttled_usec | 0 |
| cpumon | {"samples": 1620, "pinned_busy_mean": 0.1940258971760202, "pinned_busy_max": 0.3952050919377652, "host_busy_mean": 0.02644846188004645} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **blood-jan-ext**: `HOME=<work>/blood-jan-ext-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-ext-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/state`
- **blood-jan-ext-b**: `HOME=<work>/blood-jan-ext-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-ext-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/state`
- **bolt-174**: `HOME=<work>/bolt-174-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/state`
- **bolt-174-b**: `HOME=<work>/bolt-174-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/state`
- **pi-node**: `HOME=<work>/pi-node-a-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-jn8wl8lp/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-jn8wl8lp/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/state`
- **pig-095-go**: `HOME=<work>/pig-095-go-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-jn8wl8lp/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-go-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-go-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-go-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-go-a-print-ext10-openai/home/.local/state`
- **pig-095-go-b**: `HOME=<work>/pig-095-go-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-jn8wl8lp/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-go-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-go-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-go-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-go-b-print-ext10-openai/home/.local/state`
- **pig-095-ts**: `HOME=<work>/pig-095-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-ts-a-print-ext10-openai/home/.local/state`
- **pig-095-ts-b**: `HOME=<work>/pig-095-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-ts-b-print-ext10-openai/home/.local/state`
- **pig-096-go**: `HOME=<work>/pig-096-go-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-jn8wl8lp/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/state`
- **pig-096-go-b**: `HOME=<work>/pig-096-go-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-jn8wl8lp/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/state`
- **pig-096-ts**: `HOME=<work>/pig-096-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/state`
- **pig-096-ts-b**: `HOME=<work>/pig-096-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-jn8wl8lp/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-jn8wl8lp/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/state`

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
*PROVISIONAL: generated from 1 run directory by `buffon report`; 9 notes: calibration_cv 5.3%, aa_cv_cpu 8.3%, aa_gap_max 18.6%, aa_floor_max 50.9%, flagged_fraction 100.0%, clock_deviation 41.3%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
