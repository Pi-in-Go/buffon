# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (10)**: calibration_cv 5.2%, aa_cv_cpu 5.1%, aa_gap_max 9.3%, aa_floor_max 28.4%, flagged_fraction 100.0%, foreign_cpu_p95 7.1%, clock_deviation 28.8%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: the calibration gate failed (max CV 5.2% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 1 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

| field | value |
|---|---|
| reference arm | pi-node |
| arms | pi-node, pig-096-go, pig-096-lisp, pig-096-py, pig-096-rs, pig-096-ts (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `b8276b10dd0e7bb226e384c5f607dd5327401ad6b9c0a78babdfc897ec9bdafc` |
| runner commit / tree | `d59743869b21` / `cf24c57f9fa3` |
| run 1 | site `None` (None), 24 measured + 1 warm-up rounds, harness CPUs `26,27,28,29`, mock CPUs `30`, Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz, kernel 5.15.0-208-generic, meter rusage; load before/after 1.3 / 1.4; calibration: CV 5.2% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

10 notes: calibration_cv 5.2%, aa_cv_cpu 5.1%, aa_gap_max 9.3%, aa_floor_max 28.4%, flagged_fraction 100.0%, foreign_cpu_p95 7.1%, clock_deviation 28.8%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 5.2% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 5.1% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print-ext10 chat teardown_ms pig-096-py-b: 18.7%; overhead/print-ext10 chat teardown_ms pig-096-rs: 18.6%; overhead/print-ext10 chat teardown_ms pig-096-rs-b: 18.4% |
| A/A gap between a harness and its own copy, largest cell | 9.3% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/rpc-ext10 chat ready_cpu_ms pig-096-rs: 9.3%; overhead/rpc-ext10 chat extensions_ready_cpu_ms pig-096-rs: 9.1%; overhead/rpc-ext10 chat ready_ms pig-096-rs: 8.1% |
| A/A noise floor, worst scored cell | 28.4% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/print-ext10 chat teardown_ms: 28.4%; overhead/print-ext10 chat teardown_ms: 25.2%; overhead/print-ext10 chat first_request_ms: 23.4% |
| Measured samples with at least one host flag | 100.0% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 7.1% | up to 1.0% | note | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 28.8% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 3.4% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.6% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| A/A noise floor, median over scored cells | 2.9% | up to 3.0% | ok | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. |
| Measured values flagged by the MAD rule | 0.4% | up to 2.0% | ok | Share of measured values far from the median of their cell. Outliers are counted and never removed. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Samples that waited more than 1 s for the host to quiet down | 0.0% | up to 1.0% | ok | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 1.1% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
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
> - run 1: the calibration gate failed (max CV 5.2% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 1 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

**Trust: Noisy** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 10.

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pig-096-rs (PiG 0.9.6, ten Rust SDK extensions, packed cell) | **85 (B)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 85-85 | 85-85, rank 1-1 |
| 2 | pig-096-go (PiG 0.9.6, ten Go SDK extensions, packed cell) | **82 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 82-82 | 81-83, rank 2-2 |
| 3 | pig-096-lisp (PiG 0.9.6, ten Common Lisp SDK extensions, packed cell) | **77 (C+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 77-77 | 75-79, rank 3-3 |
| 4 | pig-096-py (PiG 0.9.6, ten Python SDK extensions, packed cell) | **72 (C-)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 71-73 | 70-75, rank 4-4 |
| 5 | pig-096-ts (PiG 0.9.6, ten TypeScript extensions, Node, packed cell) | **68 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 64.1 MB; linux-x64 | 68-68 | 68-68, rank 5-5 |

### Below the reference — PROVISIONAL

- **pig-096-ts**: ext10 68 (D+) at 1.15x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| pig-096-go | 32/32 | overhead | 7 | 0 | 2 | 20 |
| pig-096-lisp | 32/32 | overhead | 8 | 0 | 4 | 17 |
| pig-096-py | 32/32 | overhead | 9 | 0 | 7 | 13 |
| pig-096-rs | 32/32 | overhead | 7 | 0 | 2 | 20 |
| pig-096-ts | 32/32 | overhead | 13 | 0 | 4 | 12 |

## pig-096-go against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.45 | 60.5 | 17.5 [16.8, 18.0] | 4.5% | 8.5% | 11.0% / 2.0% | 0.313 / 1.57 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 10.4 | 68.9 | 6.64 [6.39, 7] | 7.5% | 9.7% | 11.4% / 4.7% | 1.46 / 4.36 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 30.9 | 201 | 6.49 [6.22, 6.68] | 5.3% | 6.4% | 7.6% / 3.7% | 2.6 / 13.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 24.9 | 149 | 6 [5.78, 6.11] | 3.7% | 7.8% | 7.9% / 3.7% | 2.01 / 6.15 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 34.9 | 199 | 5.71 [5.64, 5.88] | 4.7% | 5.1% | 6.4% / 1.5% | 1.95 / 2.79 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,272 | 3,958 | 1.74 [1.71, 1.82] | 4.9% | 4.7% | 6.2% / 1.5% | 177 / 67.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 42.5 | 63.2 | 1.49 [1.48, 1.55] | 3.7% | 5.8% | 7.0% / 1.3% | 3.38 / 1.12 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,502 | 192 | 0.128 [0.121, 0.14] | 8.8% | 6.5% | 8.5% / 9.6% | 202 / 23 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,442 | 162 | 0.112 [0.104, 0.121] | 9.4% | 6.5% | 8.6% / 11.0% | 187 / 23.9 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 1,002 | 125 | 0.125 [0.114, 0.144] | 15.1% | 9.3% | 11.7% / 12.8% | 180 / 24.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 158 | 59.6 | 0.376 [0.372, 0.382] | 1.9% | 0.8% | 1.0% / 2.6% | 2.7 / 1.59 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 59.8 | 0.375 [0.364, 0.381] | 3.8% | 0.9% | 1.0% / 6.1% | 2.88 / 2.96 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 49.3 | 21.8 | 0.443 [0.394, 0.488] | 10.7% | 14.1% | 17.1% / 12.7% | 12.6 / 4.37 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,054 | 150 | 0.143 [0.134, 0.165] | 12.6% | 9.3% | 11.6% / 11.4% | 184 / 20.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,382 | 152 | 0.11 [0.105, 0.117] | 10.0% | 5.5% | 7.0% / 12.2% | 97.4 / 18.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 963 | 143 | 0.149 [0.145, 0.157] | 7.2% | 7.7% | 9.5% / 12.6% | 89.5 / 9.05 | 2 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 58.2 | 0.381 [0.378, 0.386] | 1.5% | 0.9% | 1.1% / 1.2% | 2.5 / 1.17 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 82.7 | 0.412 [0.408, 0.42] | 2.6% | 2.1% | 2.8% / 2.2% | 6.97 / 2.41 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 83.6 | 0.417 [0.414, 0.427] | 3.0% | 2.2% | 2.9% / 1.8% | 7.08 / 2.57 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,381 | 151 | 0.109 [0.105, 0.116] | 10.0% | 5.5% | 7.0% / 12.3% | 95.7 / 18.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 958 | 124 | 0.13 [0.125, 0.136] | 8.8% | 7.8% | 9.6% / 12.6% | 89.9 / 9.67 | 2 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 58.0 | 0.379 [0.377, 0.384] | 1.4% | 0.9% | 1.1% / 1.2% | 2.5 / 1.08 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 31.8 | 13.1 | 0.412 [0.372, 0.433] | 14.9% | 9.1% | 7.9% / 15.5% | 3.19 / 2.12 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-096-lisp against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.45 | 85.5 | 24.8 [23.7, 25.8] | 4.7% | 8.5% | 11.0% / 5.2% | 0.313 / 4.82 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 10.4 | 86.4 | 8.33 [8.02, 8.76] | 7.5% | 9.7% | 11.4% / 6.0% | 1.46 / 6.54 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 24.9 | 198 | 7.97 [7.63, 8.16] | 3.7% | 7.8% | 7.9% / 4.1% | 2.01 / 8.94 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 30.9 | 207 | 6.68 [6.43, 6.97] | 5.3% | 6.4% | 7.6% / 4.3% | 2.6 / 11.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 34.9 | 205 | 5.87 [5.77, 6.07] | 4.7% | 5.1% | 6.4% / 2.1% | 1.95 / 5.22 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,272 | 4,050 | 1.78 [1.75, 1.87] | 4.9% | 4.7% | 6.2% / 2.3% | 177 / 140 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 42.5 | 63.5 | 1.49 [1.47, 1.53] | 3.7% | 5.8% | 7.0% / 1.7% | 3.38 / 1.12 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 206 | 1.03 [1.02, 1.04] | 1.3% | 2.2% | 2.9% / 1.0% | 7.08 / 3.18 | 4 / 0 | 0.00025 | yes ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 200 | 0.999 [0.991, 1.01] | 1.4% | 2.1% | 2.8% / 1.4% | 6.97 / 3.54 | 4 / 0 | 0.108 | yes ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 31.8 | 29.5 | 0.927 [0.851, 0.951] | 11.4% | 9.1% | 7.9% / 10.1% | 3.19 / 2.98 | 0 / 0 | 0.0008 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,502 | 201 | 0.134 [0.127, 0.144] | 8.8% | 6.5% | 8.5% / 10.2% | 202 / 24.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,442 | 164 | 0.114 [0.108, 0.124] | 11.6% | 6.5% | 8.6% / 10.8% | 187 / 22.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 1,002 | 137 | 0.137 [0.127, 0.155] | 23.4% | 9.3% | 11.7% / 12.0% | 180 / 24.8 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 158 | 93.2 | 0.588 [0.581, 0.597] | 2.7% | 0.8% | 1.0% / 2.1% | 2.7 / 2.54 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 92.8 | 0.582 [0.575, 0.592] | 3.8% | 0.9% | 1.0% / 2.7% | 2.88 / 2.88 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,855 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,855 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 49.3 | 30.3 | 0.616 [0.546, 0.727] | 18.3% | 14.1% | 17.1% / 16.3% | 12.6 / 9.53 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,054 | 177 | 0.168 [0.155, 0.19] | 19.4% | 9.3% | 11.6% / 10.7% | 184 / 28.8 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,382 | 149 | 0.108 [0.103, 0.118] | 7.9% | 5.5% | 7.0% / 11.5% | 97.4 / 28.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 963 | 137 | 0.142 [0.132, 0.154] | 8.6% | 7.7% | 9.5% / 10.9% | 89.5 / 25.6 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 92.8 | 0.607 [0.603, 0.613] | 1.1% | 0.9% | 1.1% / 0.8% | 2.5 / 0.766 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,381 | 149 | 0.108 [0.103, 0.117] | 7.9% | 5.5% | 7.0% / 11.6% | 95.7 / 28.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 958 | 112 | 0.117 [0.113, 0.13] | 9.1% | 7.8% | 9.6% / 12.1% | 89.9 / 23.6 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 92.8 | 0.607 [0.603, 0.613] | 1.1% | 0.9% | 1.1% / 0.8% | 2.5 / 0.766 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,124 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## pig-096-py against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.45 | 48.7 | 14.1 [13.5, 14.9] | 7.8% | 8.5% | 11.0% / 7.0% | 0.313 / 4.74 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 10.4 | 59.1 | 5.7 [5.49, 6.02] | 8.4% | 9.7% | 11.4% / 7.4% | 1.46 / 5.91 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 24.9 | 134 | 5.38 [5.12, 5.58] | 5.0% | 7.8% | 7.9% / 6.0% | 2.01 / 10.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 30.9 | 159 | 5.12 [4.85, 5.3] | 5.4% | 6.4% | 7.6% / 5.7% | 2.6 / 11.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 34.9 | 154 | 4.42 [4.36, 4.57] | 4.7% | 5.1% | 6.4% / 2.9% | 1.95 / 6.97 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,272 | 4,188 | 1.84 [1.79, 1.93] | 4.9% | 4.7% | 6.2% / 3.5% | 177 / 244 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 42.5 | 59.0 | 1.39 [1.38, 1.43] | 3.9% | 5.8% | 7.0% / 2.8% | 3.38 / 1.75 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 963 | 1,237 | 1.28 [1.19, 1.35] | 10.9% | 7.7% | 9.5% / 9.3% | 89.5 / 196 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 958 | 1,219 | 1.27 [1.17, 1.34] | 12.1% | 7.8% | 9.6% / 9.2% | 89.9 / 196 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,442 | 1,218 | 0.845 [0.757, 0.913] | 21.3% | 6.5% | 8.6% / 10.7% | 187 / 204 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 1,002 | 1,203 | 1.2 [1.06, 1.33] | 22.2% | 9.3% | 11.7% / 11.0% | 180 / 202 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,054 | 1,232 | 1.17 [1.03, 1.3] | 21.0% | 9.3% | 11.6% / 10.7% | 184 / 196 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,382 | 1,238 | 0.896 [0.817, 0.921] | 11.7% | 5.5% | 7.0% / 9.1% | 97.4 / 192 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,381 | 1,238 | 0.897 [0.818, 0.922] | 11.7% | 5.5% | 7.0% / 9.1% | 95.7 / 191 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,502 | 1,251 | 0.833 [0.748, 0.899] | 20.1% | 6.5% | 8.5% / 10.4% | 202 / 199 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 158 | 92.4 | 0.583 [0.578, 0.591] | 1.4% | 0.8% | 1.0% / 1.4% | 2.7 / 1.85 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 90.9 | 0.571 [0.564, 0.584] | 1.9% | 0.9% | 1.0% / 2.7% | 2.88 / 3.16 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 49.3 | 24.4 | 0.495 [0.45, 0.571] | 28.4% | 14.1% | 17.1% / 18.2% | 12.6 / 6.58 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 91.7 | 0.599 [0.593, 0.605] | 1.1% | 0.9% | 1.1% / 0.7% | 2.5 / 1.03 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 126 | 0.626 [0.62, 0.636] | 1.4% | 2.1% | 2.8% / 1.3% | 6.97 / 2.24 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 126 | 0.627 [0.624, 0.636] | 1.3% | 2.2% | 2.9% / 1.1% | 7.08 / 1.19 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 91.7 | 0.599 [0.593, 0.606] | 1.1% | 0.9% | 1.1% / 0.7% | 2.5 / 1.03 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 31.8 | 19.7 | 0.619 [0.574, 0.643] | 11.4% | 9.1% | 7.9% / 9.7% | 3.19 / 2.33 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-096-rs against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.45 | 44.6 | 12.9 [12.3, 13.5] | 6.3% | 8.5% | 11.0% / 5.7% | 0.313 / 3.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 10.4 | 51.7 | 4.98 [4.84, 5.16] | 7.5% | 9.7% | 11.4% / 6.7% | 1.46 / 2.67 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 24.9 | 123 | 4.93 [4.75, 5.11] | 5.4% | 7.8% | 7.9% / 5.4% | 2.01 / 6.63 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 30.9 | 143 | 4.61 [4.43, 4.78] | 5.3% | 6.4% | 7.6% / 4.5% | 2.6 / 8.99 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 34.9 | 145 | 4.15 [4.04, 4.27] | 4.7% | 5.1% | 6.4% / 2.5% | 1.95 / 5.27 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 42.5 | 57.5 | 1.35 [1.33, 1.39] | 3.7% | 5.8% | 7.0% / 2.8% | 3.38 / 2.12 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,272 | 2,888 | 1.27 [1.25, 1.33] | 4.9% | 4.7% | 6.2% / 2.1% | 177 / 79 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,502 | 156 | 0.104 [0.0976, 0.112] | 11.9% | 6.5% | 8.5% / 11.6% | 202 / 23.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,442 | 129 | 0.0897 [0.0803, 0.0969] | 15.2% | 6.5% | 8.6% / 12.7% | 187 / 21.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 1,002 | 98.7 | 0.0985 [0.0851, 0.11] | 22.2% | 9.3% | 11.7% / 15.4% | 180 / 23.9 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 158 | 50.5 | 0.319 [0.312, 0.325] | 2.9% | 0.8% | 1.0% / 2.4% | 2.7 / 2.22 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 49.2 | 0.308 [0.304, 0.32] | 4.4% | 0.9% | 1.0% / 3.8% | 2.88 / 3.13 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 49.3 | 21.1 | 0.429 [0.378, 0.485] | 25.2% | 14.1% | 17.1% / 18.6% | 12.6 / 5.58 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,054 | 121 | 0.115 [0.106, 0.128] | 15.9% | 9.3% | 11.6% / 13.6% | 184 / 21.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,382 | 122 | 0.0881 [0.0825, 0.0931] | 16.9% | 5.5% | 7.0% / 11.5% | 97.4 / 15.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 963 | 117 | 0.122 [0.116, 0.131] | 12.2% | 7.7% | 9.5% / 15.2% | 89.5 / 12.3 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 48.6 | 0.318 [0.314, 0.323] | 2.8% | 0.9% | 1.1% / 1.4% | 2.5 / 1.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 78.6 | 0.392 [0.388, 0.398] | 2.0% | 2.1% | 2.8% / 1.6% | 6.97 / 2.15 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 79.2 | 0.395 [0.393, 0.401] | 2.2% | 2.2% | 2.9% / 1.2% | 7.08 / 1.64 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,381 | 121 | 0.0878 [0.0823, 0.093] | 17.4% | 5.5% | 7.0% / 11.6% | 95.7 / 15.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 958 | 101 | 0.105 [0.1, 0.111] | 11.6% | 7.8% | 9.6% / 13.1% | 89.9 / 11.7 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 48.5 | 0.317 [0.314, 0.322] | 2.8% | 0.9% | 1.1% / 1.3% | 2.5 / 0.851 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 31.8 | 12.4 | 0.39 [0.362, 0.405] | 11.4% | 9.1% | 7.9% / 10.9% | 3.19 / 1.13 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-096-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 24 | 3.45 | 54.6 | 15.8 [15.1, 16.3] | 4.5% | 8.5% | 11.0% / 2.4% | 0.313 / 1.59 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 24 | 10.4 | 74.5 | 7.18 [6.95, 7.51] | 7.5% | 9.7% | 11.4% / 2.3% | 1.46 / 2.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 30.9 | 203 | 6.55 [6.34, 6.72] | 5.3% | 6.4% | 7.6% / 1.3% | 2.6 / 2.55 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 24 | 24.9 | 160 | 6.42 [6.19, 6.53] | 3.7% | 7.8% | 7.9% / 2.2% | 2.01 / 4.33 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 24 | 34.9 | 197 | 5.65 [5.57, 5.83] | 4.7% | 5.1% | 6.4% / 0.6% | 1.95 / 1.28 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 2,272 | 4,737 | 2.08 [2.06, 2.18] | 4.9% | 4.7% | 6.2% / 1.5% | 177 / 44.7 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 24 | 42.5 | 71.5 | 1.68 [1.67, 1.74] | 3.7% | 5.8% | 7.0% / 0.8% | 3.38 / 1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 200 | 282 | 1.41 [1.4, 1.42] | 1.3% | 2.2% | 2.9% / 1.1% | 7.08 / 3.51 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 200 | 279 | 1.39 [1.38, 1.41] | 1.4% | 2.1% | 2.8% / 1.0% | 6.97 / 3 | 4 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 24 | 153 | 169 | 1.1 [1.1, 1.11] | 1.1% | 0.9% | 1.1% / 0.6% | 2.5 / 0.892 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 24 | 153 | 168 | 1.1 [1.1, 1.11] | 1.1% | 0.9% | 1.1% / 0.6% | 2.5 / 1.08 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 24 | 158 | 165 | 1.04 [1.03, 1.05] | 1.4% | 0.8% | 1.0% / 1.5% | 2.7 / 1.38 | 0 / 2 | 0.00025 | yes ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 24 | 159 | 165 | 1.03 [1.03, 1.04] | 1.2% | 0.9% | 1.0% / 1.4% | 2.88 / 1.45 | 0 / 1 | 0.00025 | yes ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 24 | 49.3 | 45.7 | 0.928 [0.884, 0.989] | 11.3% | 14.1% | 17.1% / 7.8% | 12.6 / 4.63 | 2 / 0 | 0.767 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 24 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 24 | 31.8 | 32.5 | 1.02 [0.91, 1.07] | 11.4% | 9.1% | 7.9% / 11.1% | 3.19 / 4.51 | 0 / 0 | 0.572 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,502 | 875 | 0.582 [0.538, 0.629] | 14.0% | 6.5% | 8.5% / 9.0% | 202 / 96.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 1,442 | 800 | 0.555 [0.516, 0.599] | 14.5% | 6.5% | 8.6% / 9.5% | 187 / 93 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 24 | 1,002 | 579 | 0.578 [0.526, 0.64] | 16.3% | 9.3% | 11.7% / 10.5% | 180 / 63.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 24 | 1,054 | 634 | 0.601 [0.542, 0.668] | 15.4% | 9.3% | 11.6% / 9.9% | 184 / 64.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 24 | 1,382 | 819 | 0.593 [0.579, 0.614] | 5.5% | 5.5% | 7.0% / 6.5% | 97.4 / 52.4 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 24 | 963 | 677 | 0.703 [0.686, 0.739] | 7.2% | 7.7% | 9.5% / 7.3% | 89.5 / 45.4 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 1,381 | 817 | 0.591 [0.579, 0.613] | 5.4% | 5.5% | 7.0% / 6.5% | 95.7 / 52.5 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 24 | 958 | 646 | 0.674 [0.66, 0.71] | 7.2% | 7.8% | 9.6% / 7.4% | 89.9 / 48.3 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 24 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| pi-node | overhead/print-ext10 | chat | 10 | 7.3% | 12.6% | wall_ms |
| pi-node | overhead/rpc-ext10 | chat | 19 | 4.5% | 11.4% | teardown_ms |
| pig-096-go | overhead/print-ext10 | chat | 10 | 7.2% | 15.1% | first_request_ms |
| pig-096-go | overhead/rpc-ext10 | chat | 20 | 2.6% | 14.9% | teardown_ms |
| pig-096-lisp | overhead/print-ext10 | chat | 10 | 7.0% | 23.4% | first_request_ms |
| pig-096-lisp | overhead/rpc-ext10 | chat | 20 | 2.1% | 9.4% | teardown_ms |
| pig-096-py | overhead/print-ext10 | chat | 10 | 20.1% | 28.4% | teardown_ms |
| pig-096-py | overhead/rpc-ext10 | chat | 20 | 4.1% | 12.1% | ready_ms |
| pig-096-rs | overhead/print-ext10 | chat | 10 | 11.9% | 25.2% | teardown_ms |
| pig-096-rs | overhead/rpc-ext10 | chat | 20 | 2.9% | 17.4% | ready_cpu_ms |
| pig-096-ts | overhead/print-ext10 | chat | 10 | 11.3% | 16.3% | first_request_ms |
| pig-096-ts | overhead/rpc-ext10 | chat | 20 | 0.8% | 9.2% | teardown_ms |

Minimum detectable effect of the reference's A/A pair over all cells: median 5.5%, worst 14.1%. A difference smaller than the cell's MDE cannot be seen in this run.

## Cell ids and rerun commands — PROVISIONAL

Every cell has an id, `<run id>::<workload>@<api>#<metric>`. `python3 -m buffon rerun <cell id> --site <your site profile>` repeats the plan of the run that holds the cell (its arms, rounds, seed and parameters) for that workload and API only, on your host, and compares your result with the original. The raw samples of every cell are in the run directory's raw.json; this report is generated from them and from nothing else, and `buffon verify` regenerates it to check that no number was edited.

| workload | api | metric | cell id |
|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | requests | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | side_requests | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#side_requests` |
| overhead/print-ext10 | chat | teardown_ms | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | `2027-01-01-linux-x64-languages::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | request_bytes | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | requests | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | side_requests | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#side_requests` |
| overhead/rpc-ext10 | chat | teardown_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_extension_cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_extension_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | `2027-01-01-linux-x64-languages::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## Noise report — PROVISIONAL

How noisy this run was, from its own samples and the telemetry taken around each one (docs/TELEMETRY.md). The A/A figures compare each arm with its own identical copy, so they show what the host does to two runs of the same executable.

### Per metric

| metric | cells | A/A gap median | A/A gap worst | A/A floor median | A/A floor worst | CV median | CV worst | outliers / values | drift median |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cpu_ms | 2 | 1.2% | 5.5% | 5.9% | 20.1% | 5.1% | 12.1% | 1 / 576 | 2.1% |
| extensions_ready_cpu_ms | 1 | 2.3% | 9.1% | 9.0% | 16.9% | 9.3% | 12.3% | 2 / 288 | 4.7% |
| extensions_ready_ms | 1 | 1.6% | 3.9% | 7.9% | 12.2% | 10.2% | 16.9% | 5 / 288 | 5.5% |
| extensions_ready_rss_mib | 1 | 0.3% | 1.2% | 1.0% | 2.8% | 0.9% | 1.8% | 0 / 288 | 0.4% |
| first_request_cpu_ms | 1 | 3.1% | 7.5% | 13.1% | 21.3% | 10.8% | 12.7% | 0 / 288 | 3.5% |
| first_request_ms | 1 | 4.5% | 7.8% | 19.2% | 23.4% | 11.9% | 16.7% | 0 / 288 | 2.2% |
| peak_mem_mib | 2 | 0.4% | 1.1% | 1.4% | 2.9% | 1.7% | 2.8% | 7 / 576 | 0.7% |
| peak_rss_mib | 2 | 0.4% | 0.9% | 1.6% | 4.4% | 1.8% | 6.1% | 6 / 576 | 0.7% |
| ready_cpu_ms | 1 | 2.3% | 9.3% | 8.9% | 17.4% | 9.3% | 12.3% | 2 / 288 | 4.7% |
| ready_ms | 1 | 1.9% | 8.1% | 8.9% | 12.1% | 10.3% | 15.6% | 4 / 288 | 4.4% |
| ready_rss_mib | 1 | 0.2% | 1.3% | 1.1% | 2.8% | 0.9% | 1.8% | 0 / 288 | 0.4% |
| request_bytes | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 576 | 0.0% |
| request_bytes_per_turn | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 576 | 0.0% |
| requests | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 576 | 0.0% |
| side_requests | 2 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 576 | n/a |
| teardown_ms | 2 | 3.6% | 7.2% | 11.0% | 28.4% | 13.1% | 18.7% | 5 / 576 | 8.3% |
| turn_cpu_mean_ms | 1 | 0.4% | 1.3% | 1.9% | 4.7% | 2.2% | 6.4% | 1 / 288 | 1.2% |
| turn_cpu_ms | 1 | 0.5% | 1.2% | 3.9% | 5.4% | 4.4% | 8.0% | 0 / 288 | 1.1% |
| turn_extension_cpu_ms | 1 | 0.3% | 0.6% | 2.1% | 3.4% | 2.5% | 3.4% | 1 / 288 | 0.6% |
| turn_harness_added_ms | 1 | 0.8% | 3.7% | 4.6% | 7.8% | 5.3% | 11.0% | 0 / 288 | 2.0% |
| turn_host_cpu_ms | 1 | 0.2% | 1.7% | 2.1% | 3.9% | 2.3% | 7.0% | 0 / 288 | 0.0% |
| turn_turn_gap_ms | 1 | 1.2% | 1.9% | 5.6% | 8.4% | 6.3% | 11.4% | 0 / 288 | 3.3% |
| turn_wall_ms | 1 | 0.3% | 1.9% | 3.4% | 5.4% | 4.4% | 10.5% | 0 / 288 | 2.1% |
| wall_ms | 1 | 3.9% | 6.8% | 15.7% | 21.0% | 11.1% | 14.1% | 0 / 288 | 2.5% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 576 measured (576 ok, 0 failed), 24 warm-up; telemetry on 576 of 576 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 5.2% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 576 passed at once, 0 waited (longest 0.0 s, 0.0 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 7.1% of the sample's CPU time. Clock: largest deviation 28.8% from the median 1532 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 576 of 576 (foreign_busy 18, clock_moved 576).
- Telemetry cost: the collector's thread used 23.21 ms median per sample (worst 81.48 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 1.3 / 1.4; pinned CPUs busy over the run: mean 21.0%, max 39.0%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 576):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-ts-b | overhead/rpc-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-096-ts | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-py-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-py | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-rs-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-rs | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-lisp-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-lisp | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-go | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-py-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-py | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-rs-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-rs | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-lisp-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-lisp | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-096-ts-b | overhead/print-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-096-ts | overhead/print-ext10 | openai-completions | 1 | foreign_busy, clock_moved |
| pig-096-go | overhead/print-ext10 | openai-completions | 2 | clock_moved |

### Samples and rounds not in the statistics

| reason | samples | rounds |
|---|---:|---:|
| warm-up round (kept in the raw data, excluded from the statistics by rule) | 24 | 1 |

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
| pi-node | 1.12.0 | @earendil-works/pi-coding-agent@1.12.0 | integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==`<br>package_lock_sha256 `723aded789de275b7270d54bd36f651275f070aa0f063001518df7536c740b85` | node 24.22.2; linux-x64 | `4a0ee6940989e98d840ae13162cf635372a14e78e0301cf04b86dae6ae748b6e` | `e79626f2dd6f94aa45d30f3fa63cd84319a6eefcd150b353cfaf274366926774` |
| pig-096-go | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `79065797538b224d3ba8e1c46ce731c4a88bc4e7547f5f71b5d8af4b94da4c68` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-096-lisp | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `6639974879d95e804694d0bf2689b36ff12a3d283afd19aca6c1710048012f68` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-096-py | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `705029b7fe64e026779cd6cf952e43b2e857643de2c4f2a19eb72731b2a1e5bb` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-096-rs | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `36c3165047d94584647f57ce11a4ebd773d86764a54b8d9b245df3e436e30192` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-096-ts | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `7bbac9263545aa2f7ff2a752e8396b9a941117e27f6cb7330f07d7bdecae9515` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |

## Arms and environment — PROVISIONAL

| arm | version | version line | executable sha256 | footprint | install | licence |
|---|---|---|---|---|---|---|
| pi-node | 1.12.0 | 1.12.0 | `e79626f2dd6f94aa` | 125.6 MB + node 202 MB | npm ci --ignore-scripts (@earendil-works/pi-coding-agent) | MIT |
| pig-096-go | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
| pig-096-lisp | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
| pig-096-py | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
| pig-096-rs | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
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
| idle_before | {"26": 0.0, "27": 0.0, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0033} |
| idle_after | {"26": 0.0, "27": 0.0, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0} |
| load_before | [1.29833984375, 1.9833984375, 1.515625] |
| load_after | [1.44287109375, 2.3955078125, 2.470703125] |
| throttled_usec | 0 |
| cpumon | {"samples": 1636, "pinned_busy_mean": 0.21028300119855192, "pinned_busy_max": 0.3900809198566916, "host_busy_mean": 0.03145202845774562} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **pi-node**: `HOME=<work>/pi-node-a-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-sqa8y_0u/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-sqa8y_0u/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-print-ext10-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/state`
- **pig-096-go**: `HOME=<work>/pig-096-go-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-a-print-ext10-openai/home/.local/state`
- **pig-096-go-b**: `HOME=<work>/pig-096-go-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-go-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-go-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-go-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-go-b-print-ext10-openai/home/.local/state`
- **pig-096-lisp**: `HOME=<work>/pig-096-lisp-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/sbcl/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-lisp-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-lisp-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-lisp-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-lisp-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-lisp-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-lisp-a-print-ext10-openai/home/.local/state`
- **pig-096-lisp-b**: `HOME=<work>/pig-096-lisp-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/sbcl/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-lisp-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-lisp-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-lisp-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-lisp-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-lisp-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-lisp-b-print-ext10-openai/home/.local/state`
- **pig-096-py**: `HOME=<work>/pig-096-py-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/python/python/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-py-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-py-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-py-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-py-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-py-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-py-a-print-ext10-openai/home/.local/state`
- **pig-096-py-b**: `HOME=<work>/pig-096-py-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/python/python/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-py-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-py-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-py-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-py-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-py-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-py-b-print-ext10-openai/home/.local/state`
- **pig-096-rs**: `CARGO_HOME=/bench/work/buffon-sqa8y_0u/shared/cargo-home`, `HOME=<work>/pig-096-rs-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/rust/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-rs-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-rs-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-rs-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-rs-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-rs-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-rs-a-print-ext10-openai/home/.local/state`
- **pig-096-rs-b**: `CARGO_HOME=/bench/work/buffon-sqa8y_0u/shared/cargo-home`, `HOME=<work>/pig-096-rs-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-sqa8y_0u/runtimes/rust/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-rs-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-rs-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-rs-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-rs-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-rs-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-rs-b-print-ext10-openai/home/.local/state`
- **pig-096-ts**: `HOME=<work>/pig-096-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-a-print-ext10-openai/home/.local/state`
- **pig-096-ts-b**: `HOME=<work>/pig-096-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-sqa8y_0u/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-sqa8y_0u/shared/pig-home`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-ts-b-print-ext10-openai/home/.local/state`

### Runtime settings

Buffon pins CPUs but sets no runtime tuning of its own. An arm runs at its harness's shipped default except for the variables its manifest sets:

| arm | set by the manifest | left at the harness default |
|---|---|---|
| pi-node | `NODE_COMPILE_CACHE={install_dir}/node-compile-cache` | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-go | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-lisp | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-py | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-rs | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096-ts | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |

---
*PROVISIONAL: generated from 1 run directory by `buffon report`; 10 notes: calibration_cv 5.2%, aa_cv_cpu 5.1%, aa_gap_max 9.3%, aa_floor_max 28.4%, flagged_fraction 100.0%, foreign_cpu_p95 7.1%, clock_deviation 28.8%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
