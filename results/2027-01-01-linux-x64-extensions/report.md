# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (10)**: calibration_cv 10.0%, aa_cv_cpu 6.7%, aa_gap_max 42.5%, aa_floor_median 6.0%, aa_floor_max 61.0%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil)
> - run 1: the calibration gate failed (max CV 10.0% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan-ext, bolt-174, pi-node, pig-jan-go-fused, pig-jan-go-packed, pig-jan-ts (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `575c41413c328cda1e41d9d1ca3bbed5a77d3a8bceb7a77affeaf3d73a8cf759` |
| runner commit / tree | `70c962e54b3d` / `5a38c78adb2c` |
| run 1 | site `linux-x64` (local), 12 measured + 1 warm-up rounds, harness CPUs `4,5,6,7`, mock CPUs `8`, Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz, kernel 5.15.0-208-generic, meter rusage; load before/after 1.0 / 1.4; calibration: CV 10.0% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

10 notes: calibration_cv 10.0%, aa_cv_cpu 6.7%, aa_gap_max 42.5%, aa_floor_median 6.0%, aa_floor_max 61.0%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 10.0% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 6.7% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print-ext10 chat wall_ms blood-jan-ext-b: 29.1%; overhead/print-ext10 chat teardown_ms blood-jan-ext: 28.2%; overhead/print-ext10 chat teardown_ms blood-jan-ext-b: 26.6% |
| A/A gap between a harness and its own copy, largest cell | 42.5% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/rpc-ext10 chat extensions_ready_ms bolt-174: 42.5%; overhead/rpc-ext10 chat ready_ms bolt-174: 42.0%; overhead/rpc-ext10 chat ready_cpu_ms bolt-174: 40.1% |
| A/A noise floor, median over scored cells | 6.0% | up to 3.0% | note | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. overhead/print-ext10 chat teardown_ms: 61.0%; overhead/print-ext10 chat teardown_ms: 53.1%; overhead/rpc-ext10 chat extensions_ready_ms: 51.4% |
| A/A noise floor, worst scored cell | 61.0% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/print-ext10 chat teardown_ms: 61.0%; overhead/print-ext10 chat teardown_ms: 53.1%; overhead/rpc-ext10 chat extensions_ready_ms: 51.4% |
| Measured samples with at least one host flag | 100.0% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 27.9% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 2.3% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.6% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| Measured values flagged by the MAD rule | 0.9% | up to 2.0% | ok | Share of measured values far from the median of their cell. Outliers are counted and never removed. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 0.0% | up to 1.0% | ok | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 0.0% | up to 1.0% | ok | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 1.3% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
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
> - run 1: a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil)
> - run 1: the calibration gate failed (max CV 10.0% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

**Trust: Noisy** (host class B). SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 10.

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 1/9 (8 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | blood-jan-ext (pi-blood 0.1.14-alpha (ext10)) | **100 (A+)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 17.3 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 2 | bolt-174 (Pi-Bolt 1.7.4) | **95 (A)** PROVISIONAL | not measured | 1/9 (8 not run) | release archive; 168.7 MB; linux-x64 | 94-96 | 91-99, rank 2-2 |
| 3 | pig-jan-go-fused (PiG #836 57ba1ebc7f, ten Go SDK extensions fused into a Piglet Binary) | **89 (B+)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 65.5 MB; linux-x64 | 88-89 | 86-91, rank 3-3 |
| 4 | pig-jan-go-packed (PiG #836 57ba1ebc7f, ten Go SDK extensions, packed cell) | **82 (B-)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 64.4 MB; linux-x64 | 81-82 | 81-83, rank 4-4 |
| 5 | pig-jan-ts (pig-jan, ten TypeScript extensions, Node, packed cell) | **68 (D+)** PROVISIONAL | not measured | 1/9 (8 not run) | source build (cross-built into the bundle); 64.4 MB; linux-x64 | 68-68 | 67-68, rank 5-5 |

### Below the reference — PROVISIONAL

- **pig-jan-ts**: ext10 68 (D+) at 1.15x the reference's cost

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| blood-jan-ext | 32/32 | overhead | 7 | 0 | 3 | 19 |
| bolt-174 | 32/32 | overhead | 4 | 0 | 2 | 23 |
| pig-jan-go-fused | 32/32 | overhead | 10 | 0 | 2 | 17 |
| pig-jan-go-packed | 32/32 | overhead | 9 | 0 | 2 | 18 |
| pig-jan-ts | 32/32 | overhead | 13 | 0 | 4 | 12 |

## blood-jan-ext against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 12 | 3.41 | 6.3 | 1.85 [1.76, 2.12] | 8.6% | 11.7% | 9.7% / 4.8% | 0.35 / 0.519 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 12 | 24.6 | 43.0 | 1.75 [1.61, 1.95] | 10.8% | 12.1% | 10.8% / 6.4% | 3.07 / 4.87 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 12 | 9.96 | 13.7 | 1.37 [1.32, 1.57] | 18.3% | 15.3% | 12.9% / 3.2% | 1.58 / 0.387 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 12 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 7,928 | 10,132 | 1.28 [1.28, 1.28] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 12 | 1.18M | 1.26M | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 59,170 | 63,223 | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 12 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 31.0 | 28.8 | 0.929 [0.902, 1.02] | 13.5% | 9.0% | 8.1% / 1.1% | 3.48 / 0.504 | 0 / 0 | 0.0425 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,515 | 63.1 | 0.0416 [0.0369, 0.0481] | 21.9% | 8.9% | 6.6% / 16.9% | 171 / 11.5 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 1,457 | 56.8 | 0.039 [0.0353, 0.0451] | 21.2% | 8.6% | 6.6% / 16.6% | 169 / 8.98 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 12 | 1,018 | 53.9 | 0.053 [0.0473, 0.0641] | 22.4% | 13.0% | 9.7% / 17.1% | 174 / 8.61 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 157 | 18.8 | 0.12 [0.118, 0.121] | 1.6% | 0.7% | 0.9% / 1.0% | 1.91 / 0.269 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 158 | 17.8 | 0.113 [0.0955, 0.118] | 18.8% | 0.7% | 1.0% / 10.2% | 2.97 / 3.36 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 12 | 48.4 | 5.52 | 0.114 [0.0864, 0.161] | 61.0% | 30.4% | 14.4% / 28.2% | 6.18 / 2.8 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 12 | 1,069 | 61.9 | 0.0579 [0.0507, 0.069] | 23.3% | 13.4% | 9.8% / 17.1% | 183 / 11 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 2,200 | 598 | 0.272 [0.254, 0.29] | 8.8% | 7.5% | 5.5% / 6.0% | 178 / 68.5 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 12 | 1,371 | 53.7 | 0.0392 [0.0376, 0.0587] | 40.7% | 8.2% | 5.9% / 24.5% | 53 / 28.9 | 1 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 12 | 949 | 58.7 | 0.0619 [0.0579, 0.0879] | 36.2% | 11.4% | 8.0% / 23.6% | 52.9 / 27.4 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 12 | 154 | 18.3 | 0.119 [0.118, 0.121] | 2.0% | 0.9% | 0.8% / 0.9% | 1.64 / 0.255 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 199 | 19.0 | 0.0955 [0.0945, 0.0965] | 3.3% | 3.6% | 2.4% / 1.1% | 2.8 / 0.257 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 199 | 19.0 | 0.0955 [0.0945, 0.0965] | 3.3% | 3.6% | 2.4% / 1.1% | 2.8 / 0.257 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 1,369 | 53.6 | 0.0391 [0.0375, 0.0587] | 40.9% | 8.2% | 5.9% / 24.5% | 52.5 / 28.9 | 1 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 12 | 944 | 54.4 | 0.0576 [0.0536, 0.082] | 38.2% | 11.4% | 8.0% / 24.1% | 52.7 / 25.8 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 12 | 154 | 18.3 | 0.119 [0.118, 0.121] | 2.0% | 0.9% | 0.9% / 0.9% | 1.71 / 0.255 | 3 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 12 | 30.3 | 5.11 | 0.169 [0.155, 0.193] | 17.3% | 14.1% | 11.5% / 5.3% | 4.87 / 0.471 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 12 | 35.0 | 28.2 | 0.807 [0.763, 0.898] | 12.9% | 8.5% | 7.4% / 3.4% | 4.2 / 1.73 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 12 | 42.0 | 26.8 | 0.637 [0.593, 0.695] | 12.0% | 10.7% | 8.4% / 4.4% | 4.25 / 1.75 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |

## bolt-174 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 12 | 7,928 | 9,972 | 1.26 [1.26, 1.26] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 7,928 | 9,972 | 1.26 [1.26, 1.26] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 12 | 1.18M | 1.27M | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 59,170 | 63,278 | 1.07 [1.07, 1.07] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 12 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,515 | 135 | 0.0894 [0.0816, 0.115] | 34.3% | 8.9% | 6.6% / 19.1% | 171 / 38.1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 1,457 | 130 | 0.0896 [0.0817, 0.115] | 35.0% | 8.6% | 6.6% / 19.2% | 169 / 36.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 12 | 1,018 | 123 | 0.121 [0.111, 0.164] | 35.5% | 13.0% | 9.7% / 20.7% | 174 / 37.1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 157 | 53.8 | 0.343 [0.339, 0.345] | 1.6% | 0.7% | 0.9% / 0.7% | 1.91 / 0.571 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 158 | 52.1 | 0.33 [0.328, 0.335] | 2.7% | 0.7% | 1.0% / 1.5% | 2.97 / 0.565 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 12 | 48.4 | 4.43 | 0.0914 [0.0797, 0.119] | 42.9% | 30.4% | 14.4% / 25.4% | 6.18 / 1.43 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 12 | 1,069 | 129 | 0.121 [0.11, 0.162] | 35.1% | 13.4% | 9.8% / 19.7% | 183 / 37.4 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 2,200 | 249 | 0.113 [0.103, 0.141] | 27.1% | 7.5% | 5.5% / 15.4% | 178 / 71.1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 12 | 1,371 | 122 | 0.0888 [0.0838, 0.134] | 47.9% | 8.2% | 5.9% / 24.1% | 53 / 64.1 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 12 | 949 | 117 | 0.123 [0.116, 0.189] | 51.4% | 11.4% | 8.0% / 24.5% | 52.9 / 62.3 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 12 | 154 | 52.5 | 0.342 [0.34, 0.345] | 1.2% | 0.9% | 0.8% / 0.6% | 1.64 / 0.234 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 199 | 58.8 | 0.295 [0.293, 0.298] | 3.3% | 3.6% | 2.4% / 0.5% | 2.8 / 0.241 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 199 | 58.8 | 0.295 [0.293, 0.299] | 3.3% | 3.6% | 2.4% / 0.5% | 2.8 / 0.309 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 1,369 | 122 | 0.0888 [0.0838, 0.134] | 47.9% | 8.2% | 5.9% / 24.1% | 52.5 / 64 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 12 | 944 | 114 | 0.121 [0.115, 0.186] | 49.6% | 11.4% | 8.0% / 24.6% | 52.7 / 60.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 12 | 154 | 52.5 | 0.342 [0.34, 0.346] | 1.2% | 0.9% | 0.9% / 0.6% | 1.71 / 0.234 | 3 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 12 | 30.3 | 8.09 | 0.267 [0.24, 0.301] | 27.3% | 14.1% | 11.5% / 4.5% | 4.87 / 0.536 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 12 | 35.0 | 5.6 | 0.16 [0.151, 0.182] | 12.9% | 8.5% | 7.4% / 9.0% | 4.2 / 0.372 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 31.0 | 5.34 | 0.172 [0.165, 0.193] | 13.5% | 9.0% | 8.1% / 8.2% | 3.48 / 0.22 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 12 | 3.41 | 0.747 | 0.219 [0.201, 0.251] | 13.0% | 11.7% | 9.7% / 9.1% | 0.35 / 0.0809 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 12 | 42.0 | 5.75 | 0.137 [0.118, 0.156] | 20.0% | 10.7% | 8.4% / 11.4% | 4.25 / 1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 12 | 9.96 | 2.76 | 0.277 [0.262, 0.327] | 18.3% | 15.3% | 12.9% / 8.4% | 1.58 / 0.189 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 12 | 24.6 | 11.5 | 0.467 [0.432, 0.525] | 13.9% | 12.1% | 10.8% / 11.8% | 3.07 / 0.919 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |

## pig-jan-go-fused against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 12 | 3.41 | 16.4 | 4.81 [4.61, 5.3] | 16.8% | 11.7% | 9.7% / 12.1% | 0.35 / 1.6 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 12 | 24.6 | 70.4 | 2.87 [2.78, 3.16] | 10.8% | 12.1% | 10.8% / 5.7% | 3.07 / 3.39 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 12 | 9.96 | 26.4 | 2.65 [2.38, 2.91] | 18.3% | 15.3% | 12.9% / 8.0% | 1.58 / 3.58 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 31.0 | 53.4 | 1.72 [1.66, 1.88] | 13.5% | 9.0% | 8.1% / 5.3% | 3.48 / 3.15 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 12 | 35.0 | 54.5 | 1.56 [1.52, 1.71] | 12.9% | 8.5% | 7.4% / 3.0% | 4.2 / 2.37 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 12 | 42.0 | 54.2 | 1.29 [1.25, 1.4] | 12.0% | 10.7% | 8.4% / 2.7% | 4.25 / 2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 12 | 7,928 | 8,150 | 1.03 [1.03, 1.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 7,928 | 8,150 | 1.03 [1.03, 1.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 12 | 1.18M | 1.20M | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 59,170 | 59,786 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 12 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,515 | 105 | 0.0696 [0.0656, 0.0834] | 28.1% | 8.9% | 6.6% / 13.6% | 171 / 21.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 1,457 | 89.5 | 0.0614 [0.0571, 0.0711] | 24.2% | 8.6% | 6.6% / 13.2% | 169 / 14.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 12 | 1,018 | 72.9 | 0.0716 [0.066, 0.0867] | 29.4% | 13.0% | 9.7% / 14.3% | 174 / 11.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 157 | 50.7 | 0.323 [0.317, 0.327] | 4.7% | 0.7% | 0.9% / 2.9% | 1.91 / 1.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 158 | 49.2 | 0.311 [0.305, 0.323] | 7.9% | 0.7% | 1.0% / 4.5% | 2.97 / 1.86 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 12 | 48.4 | 14.6 | 0.302 [0.275, 0.379] | 53.1% | 30.4% | 14.4% / 18.8% | 6.18 / 3.84 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 12 | 1,069 | 89.2 | 0.0834 [0.0774, 0.109] | 33.1% | 13.4% | 9.8% / 16.2% | 183 / 27.1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 2,200 | 1,174 | 0.534 [0.505, 0.555] | 8.8% | 7.5% | 5.5% / 2.4% | 178 / 39.7 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 12 | 1,371 | 77.0 | 0.0562 [0.0529, 0.0586] | 23.7% | 8.2% | 5.9% / 7.5% | 53 / 5.14 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 12 | 949 | 90.3 | 0.0951 [0.0924, 0.101] | 10.5% | 11.4% | 8.0% / 6.7% | 52.9 / 2.67 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 12 | 154 | 50.7 | 0.33 [0.329, 0.333] | 1.2% | 0.9% | 0.8% / 0.8% | 1.64 / 0.196 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 199 | 92.1 | 0.462 [0.447, 0.476] | 6.5% | 3.6% | 2.4% / 3.9% | 2.8 / 5.01 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 199 | 92.1 | 0.462 [0.447, 0.476] | 6.6% | 3.6% | 2.4% / 3.8% | 2.8 / 5.01 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 1,369 | 76.7 | 0.056 [0.0528, 0.0585] | 23.9% | 8.2% | 5.9% / 7.5% | 52.5 / 5.14 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 12 | 944 | 87.9 | 0.0931 [0.0905, 0.0985] | 10.6% | 11.4% | 8.0% / 6.8% | 52.7 / 2.76 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 12 | 154 | 50.6 | 0.33 [0.328, 0.334] | 1.2% | 0.9% | 0.9% / 0.8% | 1.71 / 0.298 | 3 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 12 | 30.3 | 9.66 | 0.319 [0.296, 0.38] | 30.0% | 14.1% | 11.5% / 11.8% | 4.87 / 1.72 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-jan-go-packed against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 12 | 3.41 | 60.7 | 17.8 [17.1, 19.5] | 8.6% | 11.7% | 9.7% / 3.4% | 0.35 / 2.94 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 12 | 9.96 | 68.2 | 6.85 [6.57, 7.86] | 18.3% | 15.3% | 12.9% / 2.5% | 1.58 / 1.11 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 31.0 | 201 | 6.5 [6.28, 7.18] | 13.5% | 9.0% | 8.1% / 2.1% | 3.48 / 6.71 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 12 | 24.6 | 150 | 6.09 [5.84, 6.69] | 10.8% | 12.1% | 10.8% / 2.3% | 3.07 / 4.51 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 12 | 35.0 | 199 | 5.69 [5.51, 6.25] | 12.9% | 8.5% | 7.4% / 1.4% | 4.2 / 2.49 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 2,200 | 3,946 | 1.79 [1.72, 1.87] | 8.8% | 7.5% | 5.5% / 1.6% | 178 / 63.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 12 | 42.0 | 62.5 | 1.49 [1.44, 1.63] | 12.0% | 10.7% | 8.4% / 1.0% | 4.25 / 0.625 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 12 | 1.18M | 1.18M | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 59,170 | 59,234 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | requests | wire | count | 12 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,515 | 194 | 0.128 [0.123, 0.142] | 20.9% | 8.9% | 6.6% / 6.5% | 171 / 13.4 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 1,457 | 162 | 0.112 [0.106, 0.124] | 27.2% | 8.6% | 6.6% / 7.5% | 169 / 17.4 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 12 | 1,018 | 134 | 0.132 [0.115, 0.154] | 25.8% | 13.0% | 9.7% / 11.8% | 174 / 15.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 157 | 60.1 | 0.383 [0.376, 0.394] | 3.6% | 0.7% | 0.9% / 2.6% | 1.91 / 2.21 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 158 | 59.7 | 0.378 [0.36, 0.393] | 10.7% | 0.7% | 1.0% / 4.9% | 2.97 / 4.37 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 12 | 7,928 | 7,860 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 7,928 | 7,860 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 12 | 48.4 | 22.2 | 0.459 [0.414, 0.583] | 42.9% | 30.4% | 14.4% / 13.8% | 6.18 / 4.47 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 12 | 1,069 | 160 | 0.15 [0.137, 0.177] | 17.9% | 13.4% | 9.8% / 10.0% | 183 / 19.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 12 | 1,371 | 146 | 0.107 [0.103, 0.121] | 15.7% | 8.2% | 5.9% / 12.6% | 53 / 22.1 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 12 | 949 | 140 | 0.147 [0.135, 0.16] | 16.0% | 11.4% | 8.0% / 12.4% | 52.9 / 20.8 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 12 | 154 | 58.7 | 0.382 [0.379, 0.386] | 1.2% | 0.9% | 0.8% / 1.4% | 1.64 / 0.838 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 199 | 83.3 | 0.418 [0.415, 0.424] | 3.3% | 3.6% | 2.4% / 1.6% | 2.8 / 1.44 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 199 | 84.4 | 0.423 [0.421, 0.429] | 3.3% | 3.6% | 2.4% / 1.4% | 2.8 / 0.932 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 1,369 | 146 | 0.106 [0.103, 0.12] | 15.5% | 8.2% | 5.9% / 12.7% | 52.5 / 21.8 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 12 | 944 | 120 | 0.127 [0.115, 0.14] | 11.7% | 11.4% | 8.0% / 12.3% | 52.7 / 21.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 12 | 154 | 58.7 | 0.382 [0.378, 0.386] | 1.6% | 0.9% | 0.9% / 1.3% | 1.71 / 0.976 | 3 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 12 | 30.3 | 13.3 | 0.44 [0.367, 0.517] | 46.8% | 14.1% | 11.5% / 13.2% | 4.87 / 2.82 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |

## pig-jan-ts against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/rpc-ext10 | chat | turn_harness_added_ms | wall | ms | 12 | 3.41 | 55.4 | 16.2 [15.7, 17.9] | 8.6% | 11.7% | 9.7% / 2.1% | 0.35 / 1.19 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_harness_added_ms` |
| overhead/rpc-ext10 | chat | turn_turn_gap_ms | wall | ms | 12 | 9.96 | 73.4 | 7.37 [7.06, 8.54] | 18.3% | 15.3% | 12.9% / 2.8% | 1.58 / 3.54 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_turn_gap_ms` |
| overhead/rpc-ext10 | chat | turn_wall_ms | wall | ms | 12 | 24.6 | 157 | 6.41 [6.18, 7.19] | 10.8% | 12.1% | 10.8% / 2.0% | 3.07 / 4.53 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_wall_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 31.0 | 198 | 6.4 [6.2, 7.07] | 13.5% | 9.0% | 8.1% / 1.4% | 3.48 / 2.79 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_ms` |
| overhead/rpc-ext10 | chat | turn_cpu_mean_ms | wall | ms | 12 | 35.0 | 194 | 5.55 [5.37, 6.1] | 12.9% | 8.5% | 7.4% / 0.7% | 4.2 / 0.693 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_cpu_mean_ms` |
| overhead/rpc-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 2,200 | 4,621 | 2.1 [2.02, 2.19] | 8.8% | 7.5% | 5.5% / 0.8% | 178 / 33.5 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#cpu_ms` |
| overhead/rpc-ext10 | chat | turn_host_cpu_ms | CPU | ms of CPU time | 12 | 42.0 | 71.5 | 1.7 [1.64, 1.85] | 12.0% | 10.7% | 8.4% / 0.9% | 4.25 / 1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#turn_host_cpu_ms` |
| overhead/rpc-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 199 | 287 | 1.44 [1.43, 1.46] | 3.3% | 3.6% | 2.4% / 1.0% | 2.8 / 3.09 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_rss_mib` |
| overhead/rpc-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 199 | 284 | 1.42 [1.41, 1.44] | 3.3% | 3.6% | 2.4% / 1.1% | 2.8 / 2.41 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#peak_mem_mib` |
| overhead/rpc-ext10 | chat | extensions_ready_rss_mib | memory | MiB | 12 | 154 | 170 | 1.11 [1.1, 1.12] | 1.2% | 0.9% | 0.8% / 0.6% | 1.64 / 1.72 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_rss_mib` |
| overhead/rpc-ext10 | chat | ready_rss_mib | memory | MiB | 12 | 154 | 170 | 1.11 [1.1, 1.12] | 1.2% | 0.9% | 0.9% / 0.6% | 1.71 / 1.72 | 3 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_rss_mib` |
| overhead/print-ext10 | chat | peak_mem_mib | memory | MiB | 12 | 157 | 166 | 1.06 [1.05, 1.07] | 1.6% | 0.7% | 0.9% / 2.5% | 1.91 / 1.53 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_mem_mib` |
| overhead/print-ext10 | chat | peak_rss_mib | memory | MiB | 12 | 158 | 166 | 1.05 [1.04, 1.06] | 1.7% | 0.7% | 1.0% / 2.1% | 2.97 / 1.4 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#requests` |
| overhead/print-ext10 | chat | teardown_ms | wall | ms | 12 | 48.4 | 43.1 | 0.889 [0.849, 1.05] | 42.9% | 30.4% | 14.4% / 9.4% | 6.18 / 4.66 | 1 / 0 | 0.427 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#teardown_ms` |
| overhead/rpc-ext10 | chat | requests | wire | count | 12 | 40.0 | 40.0 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#requests` |
| overhead/rpc-ext10 | chat | teardown_ms | wall | ms | 12 | 30.3 | 29.3 | 0.968 [0.866, 1.11] | 19.4% | 14.1% | 11.5% / 11.1% | 4.87 / 4.44 | 0 / 0 | 0.953 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print-ext10 | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,515 | 842 | 0.555 [0.512, 0.606] | 19.8% | 8.9% | 6.6% / 8.3% | 171 / 67.7 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#cpu_ms` |
| overhead/print-ext10 | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 1,457 | 770 | 0.529 [0.486, 0.581] | 21.0% | 8.6% | 6.6% / 8.6% | 169 / 74.4 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_cpu_ms` |
| overhead/print-ext10 | chat | first_request_ms | wall | ms | 12 | 1,018 | 558 | 0.548 [0.499, 0.638] | 26.3% | 13.0% | 9.7% / 10.1% | 174 / 60.8 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#first_request_ms` |
| overhead/print-ext10 | chat | request_bytes | wire | bytes | 12 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes` |
| overhead/print-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 7,928 | 7,853 | 0.991 [0.991, 0.991] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#request_bytes_per_turn` |
| overhead/print-ext10 | chat | wall_ms | wall | ms | 12 | 1,069 | 606 | 0.567 [0.518, 0.658] | 23.1% | 13.4% | 9.8% / 9.2% | 183 / 59.1 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/print-ext10@openai-completions#wall_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_cpu_ms | CPU | ms of CPU time | 12 | 1,371 | 796 | 0.58 [0.559, 0.601] | 11.0% | 8.2% | 5.9% / 4.2% | 53 / 43.9 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_cpu_ms` |
| overhead/rpc-ext10 | chat | extensions_ready_ms | wall | ms | 12 | 949 | 649 | 0.684 [0.657, 0.72] | 11.3% | 11.4% | 8.0% / 5.6% | 52.9 / 45.6 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#extensions_ready_ms` |
| overhead/rpc-ext10 | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 1,369 | 794 | 0.58 [0.559, 0.6] | 11.0% | 8.2% | 5.9% / 4.2% | 52.5 / 43.1 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_cpu_ms` |
| overhead/rpc-ext10 | chat | ready_ms | wall | ms | 12 | 944 | 622 | 0.659 [0.627, 0.696] | 11.5% | 11.4% | 8.0% / 5.2% | 52.7 / 46 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#ready_ms` |
| overhead/rpc-ext10 | chat | request_bytes | wire | bytes | 12 | 1.18M | 1.18M | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes` |
| overhead/rpc-ext10 | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 59,170 | 59,080 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-extensions::overhead/rpc-ext10@openai-completions#request_bytes_per_turn` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan-ext | overhead/print-ext10 | chat | 10 | 21.2% | 61.0% | teardown_ms |
| blood-jan-ext | overhead/rpc-ext10 | chat | 19 | 5.3% | 40.9% | ready_cpu_ms |
| bolt-174 | overhead/print-ext10 | chat | 10 | 34.3% | 35.5% | first_request_ms |
| bolt-174 | overhead/rpc-ext10 | chat | 19 | 9.1% | 51.4% | extensions_ready_ms |
| pi-node | overhead/print-ext10 | chat | 10 | 8.4% | 42.9% | teardown_ms |
| pi-node | overhead/rpc-ext10 | chat | 19 | 8.6% | 18.3% | turn_turn_gap_ms |
| pig-jan-go-fused | overhead/print-ext10 | chat | 10 | 24.2% | 53.1% | teardown_ms |
| pig-jan-go-fused | overhead/rpc-ext10 | chat | 19 | 6.5% | 30.0% | teardown_ms |
| pig-jan-go-packed | overhead/print-ext10 | chat | 10 | 15.9% | 27.2% | first_request_cpu_ms |
| pig-jan-go-packed | overhead/rpc-ext10 | chat | 20 | 1.7% | 46.8% | teardown_ms |
| pig-jan-ts | overhead/print-ext10 | chat | 10 | 15.9% | 26.3% | first_request_ms |
| pig-jan-ts | overhead/rpc-ext10 | chat | 20 | 1.5% | 19.4% | teardown_ms |

Minimum detectable effect of the reference's A/A pair over all cells: median 8.2%, worst 30.4%. A difference smaller than the cell's MDE cannot be seen in this run.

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
| cpu_ms | 2 | 5.2% | 17.5% | 14.3% | 34.3% | 6.7% | 22.0% | 0 / 288 | 2.9% |
| extensions_ready_cpu_ms | 1 | 2.1% | 40.0% | 19.7% | 47.9% | 11.7% | 24.5% | 6 / 144 | 4.8% |
| extensions_ready_ms | 1 | 1.5% | 42.5% | 13.7% | 51.4% | 11.7% | 24.5% | 5 / 144 | 2.9% |
| extensions_ready_rss_mib | 1 | 0.3% | 0.4% | 1.0% | 2.0% | 0.7% | 1.4% | 2 / 144 | 0.4% |
| first_request_cpu_ms | 1 | 9.6% | 14.9% | 22.7% | 35.0% | 13.9% | 22.3% | 0 / 144 | 6.8% |
| first_request_ms | 1 | 5.8% | 14.8% | 26.0% | 35.5% | 14.8% | 23.7% | 0 / 144 | 7.5% |
| peak_mem_mib | 2 | 0.4% | 2.3% | 1.6% | 6.5% | 1.3% | 3.9% | 5 / 288 | 1.1% |
| peak_rss_mib | 2 | 0.5% | 4.6% | 2.4% | 18.8% | 1.9% | 10.4% | 4 / 288 | 0.9% |
| ready_cpu_ms | 1 | 2.1% | 40.1% | 19.7% | 47.9% | 11.7% | 24.5% | 6 / 144 | 4.7% |
| ready_ms | 1 | 0.8% | 42.0% | 11.6% | 49.6% | 12.2% | 24.6% | 1 / 144 | 5.4% |
| ready_rss_mib | 1 | 0.2% | 0.4% | 1.1% | 2.0% | 0.7% | 1.3% | 3 / 144 | 0.4% |
| request_bytes | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 288 | 0.0% |
| request_bytes_per_turn | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 288 | 0.0% |
| requests | 2 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 288 | 0.0% |
| side_requests | 2 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 288 | n/a |
| teardown_ms | 2 | 6.3% | 25.0% | 28.7% | 61.0% | 12.1% | 28.2% | 1 / 288 | 8.3% |
| turn_cpu_mean_ms | 1 | 1.1% | 3.9% | 5.4% | 12.9% | 3.2% | 11.0% | 2 / 144 | 1.2% |
| turn_cpu_ms | 1 | 1.1% | 2.7% | 5.0% | 13.5% | 4.3% | 13.3% | 2 / 144 | 2.9% |
| turn_extension_cpu_ms | 1 | 0.1% | 0.2% | 1.1% | 1.3% | 1.1% | 1.9% | 0 / 144 | 1.6% |
| turn_harness_added_ms | 1 | 1.3% | 4.7% | 7.3% | 16.8% | 7.0% | 15.8% | 1 / 144 | 2.9% |
| turn_host_cpu_ms | 1 | 0.5% | 4.3% | 6.4% | 20.0% | 4.3% | 13.4% | 4 / 144 | 1.0% |
| turn_turn_gap_ms | 1 | 0.8% | 3.3% | 5.6% | 18.3% | 6.2% | 13.1% | 1 / 144 | 1.2% |
| turn_wall_ms | 1 | 2.0% | 4.6% | 8.4% | 13.9% | 6.0% | 14.2% | 0 / 144 | 2.7% |
| wall_ms | 1 | 5.5% | 13.7% | 23.2% | 35.1% | 16.4% | 29.1% | 0 / 144 | 5.4% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 288 measured (288 ok, 0 failed), 24 warm-up; telemetry on 288 of 288 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 10.0% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 288 passed at once, 0 waited (longest 0.0 s, 0.0 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 0.0% of the sample's CPU time. Clock: largest deviation 27.9% from the median 1455 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 288 of 288 (clock_moved 288).
- Telemetry cost: the collector's thread used 18.57 ms median per sample (worst 59.29 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 1.0 / 1.4; pinned CPUs busy over the run: mean 18.5%, max 38.3%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 288):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-jan-ts-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-ts | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-packed-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-packed | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-fused-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-fused | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/rpc-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-packed-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-packed | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-fused-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-fused | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| blood-jan-ext | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pi-node | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-ts-b | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-ts | overhead/print-ext10 | openai-completions | 1 | clock_moved |
| pig-jan-go-packed | overhead/print-ext10 | openai-completions | 2 | clock_moved |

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

Pins of the arms exactly as the run recorded them (arms.lock sha256 `575c41413c328cda1e41d9d1ca3bbed5a77d3a8bceb7a77affeaf3d73a8cf759`). A third party who checks out the runner commit gets the same pins, and `buffon rerun` repeats a cell with them.

| arm | exact version | source | checksums | build | manifest sha256 | executable sha256 |
|---|---|---|---|---|---|---|
| blood-jan-ext | 0.1.14-alpha | https://github.com/arhen/pi-blood/releases/download/v0.1.14-alpha/pi-blood-linux-x86_64.tar.gz | artifact_sha256 `d41fa6a73319d5c118472e641d0ab6ef7a2397ed30020efff84b2a3b4e6234b8` | linux-x64 | `1c4944504dbfc061757053d46300cc19228372dbe82d1d6a0fe8ae476695c04f` | `e35984874f6b439124f89ebbcd78375270a229b37c1ed120a8a76aae8ee9b212` |
| bolt-174 | 1.7.4 | https://github.com/opensec-git/Pi-Bolt/releases/download/pi-bolt-v1.7.4/pi-bolt-linux-x64.tar.xz | artifact_sha256 `3982eee5a3f8dd7cf5c0fbf5870d59adb99edee45d202705a78c833e520edaa9` | linux-x64 | `8f5823068fbbdf64381dfbdd83d0a8e8ce6c06f0c3100a53c8f3a1cfda1a3b97` | `2174492f6b98babf8f7aedc66c597835affd0f43dc9362d0129288fcf195eeea` |
| pi-node | 1.12.0 | @earendil-works/pi-coding-agent@1.12.0 | integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==`<br>package_lock_sha256 `723aded789de275b7270d54bd36f651275f070aa0f063001518df7536c740b85` | node 24.22.2; linux-x64 | `4a0ee6940989e98d840ae13162cf635372a14e78e0301cf04b86dae6ae748b6e` | `e79626f2dd6f94aa45d30f3fa63cd84319a6eefcd150b353cfaf274366926774` |
| pig-jan-go-fused | 57ba1ebc7f+1.12.0 | git 57ba1ebc7f030eab2adec602ee947d1c80263a12 | tree `8e169e12b12e157f065a7b5ea48e33e290f65aa8` | go build -p 12 -trimpath -buildvcs=false -ldflags -s -w -o {out} {package}; toolchain go 1.27.5; linux-x64 | `0402cfc19ca3c8717e7610e236e6a8bcac2c504df1e450797dbb45a88769e1c7` | `33fc8776c6739013a12a61bd722b16a6f99c25e993de00d3328ab446977435f1` |
| pig-jan-go-packed | 57ba1ebc7f+1.12.0 | git 57ba1ebc7f030eab2adec602ee947d1c80263a12 | tree `8e169e12b12e157f065a7b5ea48e33e290f65aa8` | go build -p 12 -trimpath -buildvcs=false -ldflags -s -w -o {out} {package}; toolchain go 1.27.5; linux-x64 | `b5f6a7fbb890126504dea5ecf72dd9d927dff0c8eca89c790f52a997557f861a` | `9810feaa99fc45186a358a6f78cab896cd31d04dc9c448c8256cedae2be19283` |
| pig-jan-ts | 57ba1ebc7f+1.12.0 | git 57ba1ebc7f030eab2adec602ee947d1c80263a12 | tree `8e169e12b12e157f065a7b5ea48e33e290f65aa8` | go build -p 12 -trimpath -buildvcs=false -ldflags -s -w -o {out} {package}; toolchain go 1.27.5; linux-x64 | `016b51b660e93f484023edbd26a8922d383053dd2806a6022dda88c664017302` | `9810feaa99fc45186a358a6f78cab896cd31d04dc9c448c8256cedae2be19283` |

## Arms and environment — PROVISIONAL

| arm | version | version line | executable sha256 | footprint | install | licence |
|---|---|---|---|---|---|---|
| blood-jan-ext | 0.1.14-alpha | 0.1.14-alpha | `e35984874f6b4391` | 17.3 MB | release archive (https://github.com/arhen/pi-blood/releases/download/v0.1.14-) | MIT |
| bolt-174 | 1.7.4 | Pi-Bolt 1.7.4, Pi 1.12.0, linux-x64, JIT off | `2174492f6b98babf` | 168.7 MB | release archive (https://github.com/opensec-git/Pi-Bolt/releases/download/pi-) | MIT |
| pi-node | 1.12.0 | 1.12.0 | `e79626f2dd6f94aa` | 125.6 MB + node 202 MB | npm ci --ignore-scripts (@earendil-works/pi-coding-agent) | MIT |
| pig-jan-go-fused | 57ba1ebc7f+1.12.0 | 1.12.0 | `33fc8776c6739013` | 65.5 MB | source build (cross-built into the bundle) (57ba1ebc7f030eab2adec602ee947d1c80263a12) | MIT |
| pig-jan-go-packed | 57ba1ebc7f+1.12.0 | 1.12.0 | `9810feaa99fc4518` | 64.4 MB | source build (cross-built into the bundle) (57ba1ebc7f030eab2adec602ee947d1c80263a12) | MIT |
| pig-jan-ts | 57ba1ebc7f+1.12.0 | 1.12.0 | `9810feaa99fc4518` | 64.4 MB | source build (cross-built into the bundle) (57ba1ebc7f030eab2adec602ee947d1c80263a12) | MIT |

A/A copies run the same executable as their original (same sha256), installed as their own copy of the install tree.

Built from source at a pinned commit: `pig-jan-go-fused`, `pig-jan-go-packed`, `pig-jan-ts`. A third party can rebuild such an arm only when its commit is public; the pinned commit of `pig-tip` is a merge on a private integration branch, so its result needs an independent reproduction before it is final (docs/DESIGN.md section 10).

### Run 1 facts

| field | value |
|---|---|
| cpu_model | Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz |
| logical_cpus | 72 |
| pinned_cpus | 4-7 |
| mock_cpus | 8 |
| governors | {"4": "schedutil", "5": "schedutil", "6": "schedutil", "7": "schedutil"} |
| fixed_clock | false |
| smt_active | true |
| cpus_allowed | 4-8,40-44 |
| container | container |
| node | null |
| pod | null |
| kernel | 5.15.0-208-generic |
| memory_gib | 755.7 |
| idle_before | {"4": 0.0033, "5": 0.0, "6": 0.0, "7": 0.0033, "40": 0.0067, "41": 0.0, "42": 0.0, "43": 0.0033} |
| idle_after | {"4": 0.0, "5": 0.0, "6": 0.0, "7": 0.0, "40": 0.0033, "41": 0.0, "42": 0.0, "43": 0.0} |
| load_before | [1.00146484375, 1.06884765625, 0.91064453125] |
| load_after | [1.44287109375, 1.74169921875, 1.435546875] |
| throttled_usec | 0 |
| cpumon | {"samples": 592, "pinned_busy_mean": 0.1846069671172592, "pinned_busy_max": 0.3827812678469446, "host_busy_mean": 0.0240795386036735} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **blood-jan-ext**: `HOME=<work>/blood-jan-ext-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-a-print-ext10-openai/home/.agent`, `TMPDIR=<work>/blood-jan-ext-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-a-print-ext10-openai/home/.local/state`
- **blood-jan-ext-b**: `HOME=<work>/blood-jan-ext-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-ext-b-print-ext10-openai/home/.agent`, `TMPDIR=<work>/blood-jan-ext-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-ext-b-print-ext10-openai/home/.local/state`
- **bolt-174**: `HOME=<work>/bolt-174-a-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-a-print-ext10-openai/home/.agent`, `TMPDIR=<work>/bolt-174-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-a-print-ext10-openai/home/.local/state`
- **bolt-174-b**: `HOME=<work>/bolt-174-b-print-ext10-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-b-print-ext10-openai/home/.agent`, `TMPDIR=<work>/bolt-174-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-b-print-ext10-openai/home/.local/state`
- **pi-node**: `HOME=<work>/pi-node-a-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-bmhqqqrr/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-print-ext10-openai/home/.agent`, `TMPDIR=<work>/pi-node-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-print-ext10-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-print-ext10-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-bmhqqqrr/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-print-ext10-openai/home/.agent`, `TMPDIR=<work>/pi-node-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-print-ext10-openai/home/.local/state`
- **pig-jan-go-fused**: `HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-go-fused-a-print-ext10-openai/home/.agent`, `PIG_HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-go-fused-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-go-fused-a-print-ext10-openai/home/.local/state`
- **pig-jan-go-fused-b**: `HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-go-fused-b-print-ext10-openai/home/.agent`, `PIG_HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-go-fused-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-go-fused-b-print-ext10-openai/home/.local/state`
- **pig-jan-go-packed**: `HOME=<work>/pig-jan-go-packed-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-bmhqqqrr/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-go-packed-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-bmhqqqrr/shared/pig-home`, `PIG_OFFLINE=1`, `PIG_SDK_GO_ROOT=/bench/work/buffon-bmhqqqrr/src/pig-jan/extensions/sdk`, `TMPDIR=<work>/pig-jan-go-packed-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-go-packed-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-go-packed-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-go-packed-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-go-packed-a-print-ext10-openai/home/.local/state`
- **pig-jan-go-packed-b**: `HOME=<work>/pig-jan-go-packed-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/bench/work/buffon-bmhqqqrr/runtimes/go/go/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-go-packed-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-bmhqqqrr/shared/pig-home`, `PIG_OFFLINE=1`, `PIG_SDK_GO_ROOT=/bench/work/buffon-bmhqqqrr/src/pig-jan/extensions/sdk`, `TMPDIR=<work>/pig-jan-go-packed-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-go-packed-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-go-packed-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-go-packed-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-go-packed-b-print-ext10-openai/home/.local/state`
- **pig-jan-ts**: `HOME=<work>/pig-jan-ts-a-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-ts-a-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-bmhqqqrr/shared/pig-home`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-ts-a-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-ts-a-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-ts-a-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-ts-a-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-ts-a-print-ext10-openai/home/.local/state`
- **pig-jan-ts-b**: `HOME=<work>/pig-jan-ts-b-print-ext10-openai/home`, `PATH=/bench/work/buffon-bmhqqqrr/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-ts-b-print-ext10-openai/home/.agent`, `PIG_HOME=/bench/work/buffon-bmhqqqrr/shared/pig-home`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-ts-b-print-ext10-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-ts-b-print-ext10-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-ts-b-print-ext10-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-ts-b-print-ext10-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-ts-b-print-ext10-openai/home/.local/state`

### Runtime settings

Buffon pins CPUs but sets no runtime tuning of its own. An arm runs at its harness's shipped default except for the variables its manifest sets:

| arm | set by the manifest | left at the harness default |
|---|---|---|
| blood-jan-ext | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bolt-174 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pi-node | `NODE_COMPILE_CACHE={install_dir}/node-compile-cache` | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-jan-go-fused | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-jan-go-packed | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-jan-ts | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |

### Declared divergences

Where an arm does different work by its own account, its median is shown and not compared (no ratio, no grade):

| arm | workloads | metrics | reason | source |
|---|---|---|---|---|
| bolt-174 | `streaming/tui-*` | all | Pi-Bolt's fullscreen TUI scrolls the rows that only moved (a scroll region) and draws only the rows that changed | https://github.com/opensec-git/Pi-Bolt/blob/pi-bolt-v1.7.4/packages/tui/src/tui-alt-screen.ts |

## Piglet arms — PROVISIONAL

Each is one binary: a base Piglet plus the slots listed. The arms they are compared with are in the arm table above.

| arm | what it is | slots | binary size |
|---|---|---|---|
| pig-jan-go-fused | base Piglet + slots, one binary | bench-ext-01, bench-ext-02, bench-ext-03, bench-ext-04, bench-ext-05, bench-ext-06, bench-ext-07, bench-ext-08, bench-ext-09, bench-ext-10 | 65.5 MB |

---
*PROVISIONAL: generated from 1 run directory by `buffon report`; 10 notes: calibration_cv 10.0%, aa_cv_cpu 6.7%, aa_gap_max 42.5%, aa_floor_median 6.0%, aa_floor_max 61.0%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
