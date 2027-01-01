# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (11)**: calibration_cv 9.9%, aa_cv_cpu 11.0%, aa_gap_max 54.1%, aa_floor_median 10.2%, aa_floor_max 49450.0%, outlier_fraction 2.7%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil)
> - run 1: the calibration gate failed (max CV 9.9% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 4 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan, bloodborne-053, bolt-174, pi-node, pig-096, pig-jan (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `575c41413c328cda1e41d9d1ca3bbed5a77d3a8bceb7a77affeaf3d73a8cf759` |
| runner commit / tree | `de96bab8185d` / `ffc3892d9b19` |
| run 1 | site `linux-x64` (local), 12 measured + 1 warm-up rounds, harness CPUs `4,5,6,7`, mock CPUs `8`, Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz, kernel 5.15.0-208-generic, meter rusage; load before/after 1.1 / 1.1; calibration: CV 9.9% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

11 notes: calibration_cv 9.9%, aa_cv_cpu 11.0%, aa_gap_max 54.1%, aa_floor_median 10.2%, aa_floor_max 49450.0%, outlier_fraction 2.7%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 9.9% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 11.0% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print chat peak_rss_mib pig-jan-b: 122.4%; overhead/print chat peak_rss_mib pig-096: 120.2%; overhead/print chat peak_rss_mib pig-096-b: 107.9% |
| A/A gap between a harness and its own copy, largest cell | 54.1% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. longsession/resume-n chat turn_cpu_ms blood-jan: 54.1%; overhead/print-tools chat turn_cpu_ms pig-jan: 30.8%; overhead/print-tools chat turn_gap_ms pig-jan: 29.4% |
| A/A noise floor, median over scored cells | 10.2% | up to 3.0% | note | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. overhead/version - peak_mem_mib: 49450.0%; overhead/version - peak_mem_mib: 47000.0%; overhead/version - peak_mem_mib: 271.8% |
| A/A noise floor, worst scored cell | 49450.0% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/version - peak_mem_mib: 49450.0%; overhead/version - peak_mem_mib: 47000.0%; overhead/version - peak_mem_mib: 271.8% |
| Measured values flagged by the MAD rule | 2.7% | up to 2.0% | note | Share of measured values far from the median of their cell. Outliers are counted and never removed. overhead/print chat peak_rss_mib pig-jan-b: 5; overhead/version - peak_mem_mib blood-jan: 5; overhead/version - peak_mem_mib blood-jan-b: 5 |
| Measured samples with at least one host flag | 100.0% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 27.9% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 4 (schedutil), 5 (schedutil), 6 (schedutil), 7 (schedutil) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 1.3% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.7% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 0.0% | up to 1.0% | ok | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 0.7% | up to 1.0% | ok | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 1.2% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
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
> - run 1: the calibration gate failed (max CV 9.9% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 4 samples waited for the host to quiet down (longest 2 s) and 0 gave up waiting

**Trust: Noisy** (host class B). SMT siblings [40, 41, 42, 43, 44] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 11.

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 2/9 (7 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 (1-3) | blood-jan (pi-blood 0.1.14-alpha) | **100 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 17.3 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 1 (1-3) | bloodborne-053 (bloodborne 0.5.3) | **100 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 11.0 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 1 (1-3) | bolt-174 (Pi-Bolt 1.7.4) | **100 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 168.7 MB; linux-x64 | 100-100 | 94-100, rank 1-5 |
| 4 (4-5) | pig-jan (PiG #836 57ba1ebc7f) | **98 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | source build (cross-built into the bundle); 64.4 MB; linux-x64 | 98-98 | 96-100, rank 1-4 |
| 5 (4-5) | pig-096 (PiG 0.9.6) | **98 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 64.3 MB; linux-x64 | 98-98 | 96-100, rank 1-5 |

Entries whose 95% intervals overlap are tied in rank: a range in brackets is the best and worst rank the interval allows. If the rank changes across the four weight profiles (equal, cpu-heavy, memory-heavy, extension-heavy) the last column says so.

### Below the reference — PROVISIONAL

No entry scores below the reference in a family it covers.

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| blood-jan | 41/41 | longsession | 1 | 0 | 1 | 10 |
| blood-jan | 41/41 | overhead | 4 | 0 | 2 | 20 |
| bloodborne-053 | 40/41 | longsession | 3 | 0 | 1 | 8 |
| bloodborne-053 | 40/41 | overhead | 4 | 1 | 2 | 18 |
| bolt-174 | 41/41 | longsession | 3 | 0 | 1 | 8 |
| bolt-174 | 41/41 | overhead | 4 | 0 | 2 | 20 |
| pig-096 | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-096 | 41/41 | overhead | 0 | 0 | 3 | 23 |
| pig-jan † | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-jan † | 41/41 | overhead | 0 | 0 | 3 | 23 |

† `pig-jan`: Local source build targeting Pi 1.12.0+8af3093b.

## blood-jan against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 12 | 6,758 | 9,348 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print | chat | request_bytes | wire | bytes | 12 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 12 | 122,346 | 142,074 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 13,594 | 15,786 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 12 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,019 | 55.3 | 0.0543 [0.052, 0.0632] | 38.7% | 7.8% | 7.6% / 20.0% | 58.5 / 8.61 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 12 | 121 | 24.6 | 0.203 [0.2, 0.204] | 1.7% | 1.6% | 1.2% / 1.2% | 1.68 / 0.256 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 12 | 121 | 24.9 | 0.206 [0.203, 0.207] | 1.7% | 1.6% | 1.2% / 1.1% | 1.68 / 0.254 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 859 | 36.3 | 0.0423 [0.0401, 0.0464] | 21.4% | 8.8% | 7.9% / 17.7% | 56.4 / 5.96 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 12 | 599 | 36.1 | 0.0603 [0.0526, 0.0668] | 25.9% | 13.2% | 10.8% / 18.7% | 31.4 / 8.27 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 12 | 112 | 16.5 | 0.147 [0.145, 0.149] | 1.6% | 1.4% | 0.9% / 1.4% | 1.01 / 0.281 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 12 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 132 | 16.0 | 0.121 [0.115, 0.166] | 75.4% | 16.2% | 9.6% / 29.6% | 7.06 / 4.04 | 0 / 3 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 12 | 123 | 27.0 | 0.22 [0.16, 0.292] | 69.8% | 18.5% | 10.8% / 39.4% | 12.8 / 14.6 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 12 | 919 | 25.3 | 0.0275 [0.0247, 0.0324] | 16.4% | 12.5% | 10.6% / 12.0% | 126 / 3.03 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 870 | 22.4 | 0.0257 [0.0233, 0.0307] | 13.4% | 13.0% | 10.8% / 11.8% | 131 / 2.63 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 12 | 598 | 19.1 | 0.0319 [0.0275, 0.0395] | 19.9% | 19.3% | 16.2% / 12.7% | 151 / 2.16 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 12 | 117 | 15.2 | 0.13 [0.127, 0.132] | 2.1% | 1.9% | 1.7% / 1.6% | 2.84 / 0.36 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 12 | 117 | 5.08 | 0.0433 [0.0422, 0.0471] | 21.3% | 1.8% | 1.8% / 24.7% | 3.09 / 0.231 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 12 | 40.8 | 2.18 | 0.0534 [0.0502, 0.0685] | 50.1% | 9.9% | 13.3% / 21.7% | 2.03 / 0.714 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 12 | 642 | 23.0 | 0.0359 [0.0309, 0.0442] | 18.6% | 18.3% | 15.7% / 11.8% | 150 / 3.47 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,222 | 48.5 | 0.0397 [0.0362, 0.0443] | 17.1% | 13.4% | 9.8% / 13.9% | 154 / 4.81 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 942 | 21.9 | 0.0232 [0.0217, 0.0277] | 15.8% | 15.6% | 10.8% / 11.5% | 125 / 2.84 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 12 | 672 | 18.6 | 0.0276 [0.0251, 0.0338] | 24.1% | 22.8% | 15.0% / 13.5% | 120 / 2.71 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 12 | 138 | 15.4 | 0.112 [0.11, 0.114] | 3.4% | 2.2% | 2.0% / 1.5% | 2.97 / 0.301 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 12 | 140 | 15.4 | 0.11 [0.109, 0.111] | 2.3% | 0.9% | 0.9% / 1.5% | 0.906 / 0.301 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 12 | 34.9 | 3.13 | 0.0897 [0.0807, 0.105] | 25.4% | 33.9% | 21.7% / 13.0% | 4.93 / 0.458 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 23.0 | 2.66 | 0.115 [0.0932, 0.161] | 63.2% | 10.5% | 12.7% / 26.8% | 4.08 / 1.39 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 12 | 9.24 | 2.97 | 0.321 [0.265, 0.405] | 53.1% | 14.4% | 14.5% / 24.2% | 0.965 / 1.21 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 12 | 828 | 71.1 | 0.0859 [0.0761, 0.112] | 54.1% | 19.2% | 13.3% / 21.3% | 137 / 16.5 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 12 | 672 | 7.01 | 0.0104 [0.0101, 0.0117] | 17.8% | 15.6% | 11.6% / 9.5% | 73.7 / 0.352 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 12 | 105 | 1.51 | 0.0144 [0.00422, 0.0147] | 271.8% | 1.1% | 1.0% / 52.8% | 0.848 / 1.09 | 0 / 5 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 11 | 105 | 5.01 | 0.0479 [0.0478, 0.0564] | 17.5% | 1.6% | 1.5% / 7.8% | 0.812 / 0.447 | 1 / 3 | 0.00195 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 12 | 487 | 3.85 | 0.0079 [0.00734, 0.00934] | 17.4% | 23.1% | 16.8% / 6.4% | 80.2 / 0.284 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bloodborne-053 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 12 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 12 | 6,758 | 11,831 | 1.75 [1.75, 1.75] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 12 | 122,346 | 174,591 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 13,594 | 19,399 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 12 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### Inconclusive (outside the floor, interval includes 1) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/version | - | peak_mem_mib | memory | MiB | 3 | 105 | 1.2 | 0.0114 [0.0111, 0.0114] | 0.7% | 1.1% | 1.0% / 2.2% | 0.848 / 0.0254 | 0 / 0 | 0.25 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 12 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,019 | 31.9 | 0.0313 [0.0289, 0.0347] | 10.3% | 7.8% | 7.6% / 11.7% | 58.5 / 5.25 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 12 | 121 | 20.1 | 0.166 [0.163, 0.167] | 1.7% | 1.6% | 1.2% / 0.8% | 1.68 / 0.228 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 12 | 121 | 20.1 | 0.166 [0.163, 0.167] | 1.7% | 1.6% | 1.2% / 0.8% | 1.68 / 0.228 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 859 | 17.7 | 0.0206 [0.0194, 0.0234] | 10.0% | 8.8% | 7.9% / 11.1% | 56.4 / 2.62 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 12 | 599 | 15.1 | 0.0252 [0.0239, 0.0283] | 13.4% | 13.2% | 10.8% / 10.9% | 31.4 / 2.18 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 12 | 112 | 15.0 | 0.134 [0.132, 0.134] | 2.1% | 1.4% | 0.9% / 1.4% | 1.01 / 0.185 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 132 | 9.25 | 0.0703 [0.0636, 0.087] | 24.0% | 16.2% | 9.6% / 20.0% | 7.06 / 3 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 12 | 123 | 28.1 | 0.228 [0.194, 0.265] | 18.9% | 18.5% | 10.8% / 19.9% | 12.8 / 5.98 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 12 | 919 | 17.2 | 0.0187 [0.0175, 0.0206] | 12.4% | 12.5% | 10.6% / 5.2% | 126 / 0.74 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 870 | 14.7 | 0.0169 [0.0157, 0.0187] | 13.4% | 13.0% | 10.8% / 3.0% | 131 / 0.48 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 12 | 598 | 13.1 | 0.0218 [0.019, 0.0252] | 19.9% | 19.3% | 16.2% / 4.4% | 151 / 0.629 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 12 | 117 | 13.2 | 0.113 [0.111, 0.114] | 1.9% | 1.9% | 1.7% / 1.1% | 2.84 / 0.217 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 12 | 117 | 6.56 | 0.056 [0.0514, 0.0592] | 10.7% | 1.8% | 1.8% / 15.5% | 3.09 / 0.747 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 12 | 40.8 | 5.42 | 0.133 [0.122, 0.147] | 22.6% | 9.9% | 13.3% / 13.0% | 2.03 / 0.747 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 12 | 642 | 19.8 | 0.0308 [0.0274, 0.0353] | 18.6% | 18.3% | 15.7% / 4.0% | 150 / 0.809 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,222 | 27.9 | 0.0228 [0.022, 0.0252] | 14.3% | 13.4% | 9.8% / 7.4% | 154 / 1.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 942 | 14.2 | 0.0151 [0.0144, 0.0173] | 15.8% | 15.6% | 10.8% / 10.8% | 125 / 1.19 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 12 | 672 | 12.3 | 0.0182 [0.0168, 0.0214] | 24.1% | 22.8% | 15.0% / 11.2% | 120 / 1.26 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 12 | 138 | 14.2 | 0.103 [0.103, 0.105] | 3.4% | 2.2% | 2.0% / 0.8% | 2.97 / 0.131 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 12 | 140 | 13.1 | 0.0938 [0.093, 0.0947] | 2.8% | 0.9% | 0.9% / 2.4% | 0.906 / 0.162 | 1 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 12 | 34.9 | 6.42 | 0.184 [0.175, 0.205] | 25.4% | 33.9% | 21.7% / 14.5% | 4.93 / 0.496 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 23.0 | 1.47 | 0.0637 [0.0566, 0.0719] | 29.3% | 10.5% | 12.7% / 13.4% | 4.08 / 0.122 | 0 / 3 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 12 | 9.24 | 5.17 | 0.56 [0.532, 0.659] | 23.1% | 14.4% | 14.5% / 6.1% | 0.965 / 0.368 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 12 | 828 | 83.2 | 0.1 [0.0916, 0.114] | 29.0% | 19.2% | 13.3% / 15.3% | 137 / 8.81 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 12 | 672 | 2.59 | 0.00386 [0.00354, 0.00498] | 30.9% | 15.6% | 11.6% / 17.7% | 73.7 / 0.724 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | wall_ms | wall | ms | 12 | 487 | 1.33 | 0.00273 [0.00223, 0.00386] | 54.3% | 23.1% | 16.8% / 23.6% | 80.2 / 0.516 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bolt-174 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 12 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 12 | 6,758 | 8,741 | 1.29 [1.29, 1.29] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 12 | 122,346 | 140,778 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 13,594 | 15,642 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 12 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 12 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,019 | 53.9 | 0.0529 [0.0509, 0.0567] | 15.1% | 7.8% | 7.6% / 12.6% | 58.5 / 5.03 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 12 | 121 | 42.2 | 0.349 [0.344, 0.352] | 1.7% | 1.6% | 1.2% / 0.6% | 1.68 / 0.432 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 12 | 121 | 42.2 | 0.35 [0.345, 0.352] | 1.7% | 1.6% | 1.2% / 0.5% | 1.68 / 0.4 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 859 | 33.5 | 0.039 [0.0375, 0.0415] | 20.3% | 8.8% | 7.9% / 13.3% | 56.4 / 3.73 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 12 | 599 | 29.7 | 0.0495 [0.0484, 0.0545] | 19.6% | 13.2% | 10.8% / 13.1% | 31.4 / 3.53 | 1 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 12 | 112 | 36.9 | 0.329 [0.327, 0.33] | 1.6% | 1.4% | 0.9% / 0.5% | 1.01 / 0.102 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 132 | 13.5 | 0.103 [0.096, 0.131] | 35.6% | 16.2% | 9.6% / 23.3% | 7.06 / 3.24 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 12 | 123 | 18.4 | 0.15 [0.14, 0.204] | 69.3% | 18.5% | 10.8% / 33.0% | 12.8 / 4.24 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 12 | 919 | 39.4 | 0.0429 [0.0383, 0.0492] | 14.3% | 12.5% | 10.6% / 11.1% | 126 / 6.17 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 870 | 36.0 | 0.0414 [0.0362, 0.0471] | 13.4% | 13.0% | 10.8% / 11.6% | 131 / 5.75 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 12 | 598 | 33.0 | 0.0553 [0.0469, 0.0653] | 19.9% | 19.3% | 16.2% / 11.7% | 151 / 4.48 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 12 | 117 | 37.1 | 0.317 [0.313, 0.321] | 1.9% | 1.9% | 1.7% / 0.3% | 2.84 / 0.104 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 12 | 117 | 35.8 | 0.305 [0.297, 0.313] | 5.2% | 1.8% | 1.8% / 3.0% | 3.09 / 1.18 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 12 | 40.8 | 2.93 | 0.0719 [0.0638, 0.0828] | 22.3% | 9.9% | 13.3% / 17.1% | 2.03 / 0.567 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 12 | 642 | 37.7 | 0.0587 [0.05, 0.0718] | 18.6% | 18.3% | 15.7% / 11.0% | 150 / 6.68 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,222 | 58.0 | 0.0475 [0.0438, 0.0525] | 14.1% | 13.4% | 9.8% / 10.2% | 154 / 7.03 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 942 | 32.2 | 0.0342 [0.033, 0.041] | 18.0% | 15.6% | 10.8% / 11.6% | 125 / 4.54 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 12 | 672 | 31.0 | 0.0461 [0.0415, 0.0554] | 24.1% | 22.8% | 15.0% / 13.5% | 120 / 5.13 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 12 | 138 | 39.2 | 0.285 [0.282, 0.29] | 3.4% | 2.2% | 2.0% / 0.5% | 2.97 / 0.283 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 12 | 140 | 39.0 | 0.279 [0.276, 0.28] | 0.9% | 0.9% | 0.9% / 2.0% | 0.906 / 0.379 | 1 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 12 | 34.9 | 2.73 | 0.0783 [0.0707, 0.0972] | 25.4% | 33.9% | 21.7% / 22.4% | 4.93 / 0.597 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 23.0 | 1.91 | 0.0828 [0.0656, 0.0973] | 37.0% | 10.5% | 12.7% / 20.8% | 4.08 / 0.689 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 12 | 9.24 | 1.87 | 0.203 [0.16, 0.24] | 35.5% | 14.4% | 14.5% / 20.3% | 0.965 / 0.547 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 12 | 828 | 72.3 | 0.0873 [0.0812, 0.0984] | 24.7% | 19.2% | 13.3% / 9.4% | 137 / 8.31 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 12 | 672 | 10.5 | 0.0156 [0.0147, 0.018] | 12.0% | 15.6% | 11.6% / 7.1% | 73.7 / 0.98 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 12 | 105 | 0.49 | 0.00469 [0.00454, 0.00967] | 114.0% | 1.1% | 1.0% / 63.3% | 0.848 / 0.283 | 0 / 3 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 12 | 105 | 6.22 | 0.0594 [0.0503, 0.0744] | 36.0% | 1.6% | 1.5% / 21.7% | 0.812 / 2.18 | 1 / 0 | 0.00195 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 12 | 487 | 9.06 | 0.0186 [0.0173, 0.0222] | 17.4% | 23.1% | 16.8% / 7.5% | 80.2 / 0.846 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-096 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 12 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/version | - | peak_mem_mib | memory | MiB | 12 | 105 | 1.94 | 0.0185 [3.73e-05, 0.0186] | 49450.0% | 1.1% | 1.0% / 73.6% | 0.848 / 1.93 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,019 | 87.2 | 0.0856 [0.0812, 0.0904] | 12.9% | 7.8% | 7.6% / 12.3% | 58.5 / 6.51 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 12 | 121 | 48.1 | 0.398 [0.391, 0.401] | 1.9% | 1.6% | 1.2% / 0.8% | 1.68 / 0.502 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 12 | 121 | 48.1 | 0.398 [0.391, 0.401] | 1.9% | 1.6% | 1.2% / 0.8% | 1.68 / 0.502 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 859 | 69.0 | 0.0803 [0.0763, 0.0877] | 10.7% | 8.8% | 7.9% / 12.5% | 56.4 / 5.85 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 12 | 599 | 60.4 | 0.101 [0.0975, 0.111] | 13.5% | 13.2% | 10.8% / 12.9% | 31.4 / 5.82 | 1 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 12 | 112 | 43.3 | 0.386 [0.381, 0.389] | 1.6% | 1.4% | 0.9% / 1.0% | 1.01 / 0.56 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 12 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 12 | 6,758 | 6,728 | 0.996 [0.996, 0.996] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 1 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 132 | 12.4 | 0.0945 [0.0911, 0.104] | 48.9% | 16.2% | 9.6% / 14.6% | 7.06 / 1.07 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 12 | 123 | 38.1 | 0.31 [0.284, 0.364] | 24.2% | 18.5% | 10.8% / 16.4% | 12.8 / 6.72 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 12 | 919 | 31.2 | 0.034 [0.0311, 0.0378] | 12.4% | 12.5% | 10.6% / 11.5% | 126 / 2.22 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 870 | 27.3 | 0.0314 [0.0291, 0.0356] | 13.4% | 13.0% | 10.8% / 11.1% | 131 / 1.68 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 12 | 598 | 23.1 | 0.0386 [0.0341, 0.0461] | 19.9% | 19.3% | 16.2% / 12.4% | 151 / 1.77 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 12 | 117 | 36.6 | 0.313 [0.304, 0.319] | 3.3% | 1.9% | 1.7% / 2.5% | 2.84 / 0.874 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 12 | 117 | 5.57 | 0.0475 [0.0358, 0.0519] | 44.0% | 1.8% | 1.8% / 120.2% | 3.09 / 1.16 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 12 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | teardown_ms | wall | ms | 12 | 40.8 | 2.82 | 0.069 [0.0632, 0.0879] | 49.3% | 9.9% | 13.3% / 22.5% | 2.03 / 0.957 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 12 | 642 | 28.4 | 0.0442 [0.0383, 0.0517] | 18.6% | 18.3% | 15.7% / 12.9% | 150 / 3.15 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,222 | 64.2 | 0.0525 [0.0495, 0.0616] | 15.9% | 13.4% | 9.8% / 11.8% | 154 / 10.6 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 942 | 29.6 | 0.0314 [0.0299, 0.0351] | 18.9% | 15.6% | 10.8% / 9.9% | 125 / 2.9 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 12 | 672 | 24.6 | 0.0366 [0.0344, 0.0431] | 24.1% | 22.8% | 15.0% / 17.6% | 120 / 3.7 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 12 | 138 | 40.8 | 0.297 [0.294, 0.302] | 3.5% | 2.2% | 2.0% / 1.5% | 2.97 / 0.643 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 12 | 140 | 39.8 | 0.284 [0.278, 0.291] | 3.7% | 0.9% | 0.9% / 3.4% | 0.906 / 1.24 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 12 | 122,346 | 122,130 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 13,594 | 13,570 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 12 | 34.9 | 3.12 | 0.0894 [0.0801, 0.12] | 28.7% | 33.9% | 21.7% / 21.6% | 4.93 / 1.45 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 23.0 | 2.36 | 0.103 [0.0829, 0.129] | 46.0% | 10.5% | 12.7% / 21.4% | 4.08 / 0.86 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 12 | 9.24 | 2.13 | 0.231 [0.204, 0.294] | 38.2% | 14.4% | 14.5% / 19.1% | 0.965 / 0.717 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 12 | 828 | 78.7 | 0.095 [0.0844, 0.116] | 21.3% | 19.2% | 13.3% / 18.3% | 137 / 16.2 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 12 | 672 | 10.6 | 0.0157 [0.0155, 0.0179] | 15.8% | 15.6% | 11.6% / 7.4% | 73.7 / 1.03 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_rss_mib | memory | MiB | 12 | 105 | 5.57 | 0.0532 [0.0525, 0.0535] | 7.2% | 1.6% | 1.5% / 15.5% | 0.812 / 0.0391 | 1 / 5 | 0.00195 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 12 | 487 | 8.59 | 0.0176 [0.0172, 0.0209] | 18.1% | 23.1% | 16.8% / 6.5% | 80.2 / 0.958 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-jan against pi-node — PROVISIONAL

> **Read this first:** Local source build targeting Pi 1.12.0+8af3093b.

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 12 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 12 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/version | - | peak_mem_mib | memory | MiB | 12 | 105 | 1.84 | 0.0176 [3.73e-05, 0.0177] | 47000.0% | 1.1% | 1.0% / 73.6% | 0.848 / 1.84 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,019 | 84.1 | 0.0826 [0.0797, 0.111] | 33.2% | 7.8% | 7.6% / 18.4% | 58.5 / 31.4 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 12 | 121 | 49.2 | 0.408 [0.402, 0.413] | 1.8% | 1.6% | 1.2% / 1.3% | 1.68 / 0.809 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 12 | 121 | 49.2 | 0.408 [0.402, 0.413] | 1.8% | 1.6% | 1.2% / 1.3% | 1.68 / 0.809 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 12 | 859 | 67.4 | 0.0785 [0.0747, 0.105] | 30.4% | 8.8% | 7.9% / 18.5% | 56.4 / 26 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 12 | 599 | 59.0 | 0.0985 [0.0957, 0.133] | 35.4% | 13.2% | 10.8% / 19.2% | 31.4 / 22.2 | 1 / 3 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 12 | 112 | 44.2 | 0.395 [0.388, 0.398] | 1.8% | 1.4% | 0.9% / 1.4% | 1.01 / 0.919 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 12 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 12 | 6,758 | 6,728 | 0.996 [0.996, 0.996] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 132 | 12.2 | 0.0924 [0.0884, 0.142] | 54.9% | 16.2% | 9.6% / 25.0% | 7.06 / 6.83 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 12 | 123 | 41.5 | 0.338 [0.305, 0.377] | 23.6% | 18.5% | 10.8% / 12.5% | 12.8 / 5.63 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 12 | 919 | 32.6 | 0.0354 [0.0334, 0.0407] | 16.5% | 12.5% | 10.6% / 7.8% | 126 / 3.74 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 870 | 28.6 | 0.0329 [0.0304, 0.038] | 14.2% | 13.0% | 10.8% / 8.6% | 131 / 2.52 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 12 | 598 | 24.1 | 0.0403 [0.0356, 0.0516] | 19.9% | 19.3% | 16.2% / 22.6% | 151 / 2.89 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 12 | 117 | 37.2 | 0.318 [0.312, 0.323] | 2.0% | 1.9% | 1.7% / 1.4% | 2.84 / 0.589 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 12 | 117 | 5.99 | 0.0511 [0.0492, 0.186] | 269.5% | 1.8% | 1.8% / 104.5% | 3.09 / 9.13 | 0 / 4 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 12 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | teardown_ms | wall | ms | 12 | 40.8 | 2.73 | 0.067 [0.063, 0.0984] | 48.7% | 9.9% | 13.3% / 24.2% | 2.03 / 1.3 | 2 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 12 | 642 | 29.4 | 0.0457 [0.0407, 0.0556] | 18.6% | 18.3% | 15.7% / 18.9% | 150 / 3.41 | 0 / 2 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 12 | 1,222 | 59.3 | 0.0485 [0.0464, 0.0559] | 20.4% | 13.4% | 9.8% / 12.5% | 154 / 7.77 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 12 | 942 | 27.1 | 0.0288 [0.0277, 0.0319] | 15.8% | 15.6% | 10.8% / 4.6% | 125 / 1.72 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 12 | 672 | 22.9 | 0.034 [0.0321, 0.0386] | 24.1% | 22.8% | 15.0% / 5.4% | 120 / 1.45 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 12 | 138 | 41.6 | 0.302 [0.299, 0.308] | 3.4% | 2.2% | 2.0% / 1.5% | 2.97 / 0.419 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 12 | 140 | 40.5 | 0.289 [0.272, 0.298] | 7.6% | 0.9% | 0.9% / 4.6% | 0.906 / 3.28 | 1 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 12 | 122,346 | 122,130 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 12 | 13,594 | 13,570 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00244 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 12 | 34.9 | 3.33 | 0.0954 [0.0701, 0.124] | 38.7% | 33.9% | 21.7% / 29.3% | 4.93 / 1.68 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 12 | 23.0 | 2.04 | 0.0886 [0.0801, 0.133] | 52.0% | 10.5% | 12.7% / 22.9% | 4.08 / 0.991 | 0 / 3 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 12 | 9.24 | 1.86 | 0.202 [0.19, 0.283] | 46.6% | 14.4% | 14.5% / 20.8% | 0.965 / 0.803 | 0 / 1 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 12 | 828 | 74.2 | 0.0896 [0.0735, 0.104] | 31.6% | 19.2% | 13.3% / 19.3% | 137 / 19.5 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 12 | 672 | 11.0 | 0.0163 [0.0159, 0.0186] | 12.0% | 15.6% | 11.6% / 7.8% | 73.7 / 0.769 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_rss_mib | memory | MiB | 12 | 105 | 5.74 | 0.0549 [0.0264, 0.0567] | 114.2% | 1.6% | 1.5% / 31.8% | 0.812 / 3.07 | 1 / 4 | 0.00195 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 12 | 487 | 8.88 | 0.0182 [0.0175, 0.0215] | 17.4% | 23.1% | 16.8% / 6.9% | 80.2 / 0.503 | 0 / 0 | 0.00244 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan | longsession/resume-n | chat | 12 | 1.6% | 75.4% | turn_cpu_ms |
| blood-jan | overhead/print | chat | 10 | 13.4% | 50.1% | teardown_ms |
| blood-jan | overhead/print-tools | chat | 12 | 12.3% | 63.2% | turn_cpu_ms |
| blood-jan | overhead/version | - | 4 | 17.8% | 271.8% | peak_mem_mib |
| bloodborne-053 | longsession/resume-n | chat | 12 | 2.1% | 24.0% | turn_cpu_ms |
| bloodborne-053 | overhead/print | chat | 10 | 6.2% | 22.6% | teardown_ms |
| bloodborne-053 | overhead/print-tools | chat | 12 | 14.3% | 29.3% | turn_cpu_ms |
| bloodborne-053 | overhead/version | - | 2 | 54.3% | 54.3% | wall_ms |
| bolt-174 | longsession/resume-n | chat | 12 | 1.5% | 69.3% | turn_wall_ms |
| bolt-174 | overhead/print | chat | 10 | 13.2% | 22.3% | teardown_ms |
| bolt-174 | overhead/print-tools | chat | 12 | 18.0% | 37.0% | turn_cpu_ms |
| bolt-174 | overhead/version | - | 4 | 36.0% | 114.0% | peak_mem_mib |
| pi-node | longsession/resume-n | chat | 12 | 1.7% | 15.6% | turn_wall_ms |
| pi-node | overhead/print | chat | 10 | 12.4% | 19.9% | first_request_ms |
| pi-node | overhead/print-tools | chat | 12 | 15.8% | 25.4% | teardown_ms |
| pi-node | overhead/version | - | 4 | 12.0% | 17.4% | wall_ms |
| pig-096 | longsession/resume-n | chat | 12 | 1.9% | 48.9% | turn_cpu_ms |
| pig-096 | overhead/print | chat | 10 | 11.0% | 49.3% | teardown_ms |
| pig-096 | overhead/print-tools | chat | 12 | 18.9% | 46.0% | turn_cpu_ms |
| pig-096 | overhead/version | - | 4 | 18.1% | 49450.0% | peak_mem_mib |
| pig-jan | longsession/resume-n | chat | 12 | 1.8% | 54.9% | turn_cpu_ms |
| pig-jan | overhead/print | chat | 10 | 16.5% | 269.5% | peak_rss_mib |
| pig-jan | overhead/print-tools | chat | 12 | 14.7% | 52.0% | turn_cpu_ms |
| pig-jan | overhead/version | - | 4 | 114.2% | 47000.0% | peak_mem_mib |

Minimum detectable effect of the reference's A/A pair over all cells: median 7.8%, worst 33.9%. A difference smaller than the cell's MDE cannot be seen in this run.

## Cell ids and rerun commands — PROVISIONAL

Every cell has an id, `<run id>::<workload>@<api>#<metric>`. `python3 -m buffon rerun <cell id> --site <your site profile>` repeats the plan of the run that holds the cell (its arms, rounds, seed and parameters) for that workload and API only, on your host, and compares your result with the original. The raw samples of every cell are in the run directory's raw.json; this report is generated from them and from nothing else, and `buffon verify` regenerates it to check that no number was edited.

| workload | api | metric | cell id |
|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | requests | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| longsession/resume-n | chat | session_growth_bytes | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | side_requests | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#side_requests` |
| longsession/resume-n | chat | turn_cpu_ms | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | requests | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print | chat | side_requests | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#side_requests` |
| overhead/print | chat | teardown_ms | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | requests | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/print-tools | chat | side_requests | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#side_requests` |
| overhead/print-tools | chat | teardown_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## Noise report — PROVISIONAL

How noisy this run was, from its own samples and the telemetry taken around each one (docs/TELEMETRY.md). The A/A figures compare each arm with its own identical copy, so they show what the host does to two runs of the same executable.

### Per metric

| metric | cells | A/A gap median | A/A gap worst | A/A floor median | A/A floor worst | CV median | CV worst | outliers / values | drift median |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cpu_ms | 4 | 2.3% | 21.7% | 14.3% | 38.7% | 11.0% | 20.8% | 12 / 576 | 5.2% |
| first_request_cpu_ms | 2 | 3.8% | 12.9% | 13.8% | 18.9% | 10.8% | 12.9% | 2 / 288 | 2.7% |
| first_request_ms | 2 | 3.7% | 10.6% | 15.7% | 24.1% | 12.6% | 28.8% | 8 / 288 | 4.1% |
| peak_mem_mib | 4 | 0.4% | 3.5% | 1.9% | 49450.0% | 1.5% | 73.6% | 34 / 557 | 0.6% |
| peak_rss_mib | 4 | 0.5% | 15.0% | 2.8% | 269.5% | 2.3% | 122.4% | 44 / 552 | 0.6% |
| ready_cpu_ms | 1 | 4.5% | 8.0% | 15.5% | 30.4% | 12.8% | 19.5% | 3 / 144 | 6.3% |
| ready_ms | 1 | 5.3% | 9.4% | 16.6% | 35.4% | 13.0% | 24.2% | 8 / 144 | 5.5% |
| ready_rss_mib | 1 | 0.4% | 0.8% | 1.6% | 2.1% | 1.3% | 1.5% | 1 / 144 | 0.4% |
| request_bytes | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 432 | 0.0% |
| request_bytes_per_turn | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 432 | 0.0% |
| requests | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 432 | 0.0% |
| session_growth_bytes | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 3 / 144 | 0.0% |
| side_requests | 3 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 432 | n/a |
| teardown_ms | 2 | 4.4% | 12.5% | 24.0% | 50.1% | 19.2% | 29.3% | 4 / 288 | 9.5% |
| turn_cpu_ms | 2 | 4.0% | 54.1% | 41.5% | 75.4% | 20.4% | 30.3% | 21 / 288 | 6.9% |
| turn_gap_ms | 1 | 12.9% | 29.4% | 36.9% | 53.1% | 18.2% | 26.6% | 5 / 144 | 14.7% |
| turn_wall_ms | 1 | 6.2% | 27.5% | 23.9% | 69.8% | 17.9% | 39.4% | 5 / 144 | 11.8% |
| wall_ms | 3 | 3.1% | 27.8% | 17.8% | 54.3% | 13.1% | 29.9% | 11 / 432 | 5.9% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 576 measured (576 ok, 0 failed), 48 warm-up; telemetry on 576 of 576 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 9.9% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 572 passed at once, 4 waited (longest 1.5 s, 6.0 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 0.0% of the sample's CPU time. Clock: largest deviation 27.9% from the median 1507 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 576 of 576 (foreign_busy 1, clock_moved 576, gate_waited 4).
- Telemetry cost: the collector's thread used 10.63 ms median per sample (worst 20.78 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 1.1 / 1.1; pinned CPUs busy over the run: mean 9.2%, max 33.5%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 576):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-096 | overhead/print | openai-completions | 1 | clock_moved |
| pig-jan-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-jan | overhead/print | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan-b | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053-b | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053 | overhead/print | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print | openai-completions | 1 | clock_moved |
| pi-node | overhead/print | openai-completions | 1 | clock_moved |
| pig-jan-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| pig-jan | overhead/print-tools | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print-tools | openai-completions | 1 | clock_moved |
| blood-jan-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| blood-jan | overhead/print-tools | openai-completions | 1 | clock_moved |
| bloodborne-053-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| bloodborne-053 | overhead/print-tools | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| pi-node | overhead/print-tools | openai-completions | 1 | clock_moved |
| pig-096-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| pig-096 | overhead/print-tools | openai-completions | 1 | clock_moved |
| bolt-174-b | longsession/resume-n | openai-completions | 1 | clock_moved |

### Samples and rounds not in the statistics

| reason | samples | rounds |
|---|---:|---:|
| warm-up round (kept in the raw data, excluded from the statistics by rule) | 48 | 1 |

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
| blood-jan | 0.1.14-alpha | https://github.com/arhen/pi-blood/releases/download/v0.1.14-alpha/pi-blood-linux-x86_64.tar.gz | artifact_sha256 `d41fa6a73319d5c118472e641d0ab6ef7a2397ed30020efff84b2a3b4e6234b8` | linux-x64 | `a198f26fc89cdba5825d479bbc95af4b345be94dcef71b3a7e1583b9b046e786` | `e35984874f6b439124f89ebbcd78375270a229b37c1ed120a8a76aae8ee9b212` |
| bloodborne-053 | 0.5.3 | https://github.com/sxnzs/bloodborne/releases/download/v0.5.3/bloodborne-linux-x64.tar.gz | artifact_sha256 `c81fab0a39a632b3fe572bf11f7001dead322f45fcf5d3f16080b5c71d70812a` | linux-x64 | `bde7db4f5988a06f6e38c47f36c7b7e3a8ec8034d4db72ca481fd7e832a1febf` | `5915abf9a64271cf16ba306f7f2e1a1f5cb6e5b393b2d4197d403b7e2f6f6b7f` |
| bolt-174 | 1.7.4 | https://github.com/opensec-git/Pi-Bolt/releases/download/pi-bolt-v1.7.4/pi-bolt-linux-x64.tar.xz | artifact_sha256 `3982eee5a3f8dd7cf5c0fbf5870d59adb99edee45d202705a78c833e520edaa9` | linux-x64 | `8f5823068fbbdf64381dfbdd83d0a8e8ce6c06f0c3100a53c8f3a1cfda1a3b97` | `2174492f6b98babf8f7aedc66c597835affd0f43dc9362d0129288fcf195eeea` |
| pi-node | 1.12.0 | @earendil-works/pi-coding-agent@1.12.0 | integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==`<br>package_lock_sha256 `723aded789de275b7270d54bd36f651275f070aa0f063001518df7536c740b85` | node 24.22.2; linux-x64 | `4a0ee6940989e98d840ae13162cf635372a14e78e0301cf04b86dae6ae748b6e` | `e79626f2dd6f94aa45d30f3fa63cd84319a6eefcd150b353cfaf274366926774` |
| pig-096 | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `9d6760aff1bd30672bdcacfbaa51eee2863fecc9cb4d7132ba24bf6a0c7c3a8f` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |
| pig-jan | 57ba1ebc7f+1.12.0 | git 57ba1ebc7f030eab2adec602ee947d1c80263a12 | tree `8e169e12b12e157f065a7b5ea48e33e290f65aa8` | go build -p 12 -trimpath -buildvcs=false -ldflags -s -w -o {out} {package}; toolchain go 1.27.5; linux-x64 | `6a2f16f05b7263d2d14333c08950d2d98a1054d0bbd7223f1e261f0f76da06a4` | `9810feaa99fc45186a358a6f78cab896cd31d04dc9c448c8256cedae2be19283` |

## Arms and environment — PROVISIONAL

| arm | version | version line | executable sha256 | footprint | install | licence |
|---|---|---|---|---|---|---|
| blood-jan | 0.1.14-alpha | 0.1.14-alpha | `e35984874f6b4391` | 17.3 MB | release archive (https://github.com/arhen/pi-blood/releases/download/v0.1.14-) | MIT |
| bloodborne-053 | 0.5.3 | 0.5.3 | `5915abf9a64271cf` | 11.0 MB | release archive (https://github.com/sxnzs/bloodborne/releases/download/v0.5.3) | MIT |
| bolt-174 | 1.7.4 | Pi-Bolt 1.7.4, Pi 1.12.0, linux-x64, JIT off | `2174492f6b98babf` | 168.7 MB | release archive (https://github.com/opensec-git/Pi-Bolt/releases/download/pi-) | MIT |
| pi-node | 1.12.0 | 1.12.0 | `e79626f2dd6f94aa` | 125.6 MB + node 202 MB | npm ci --ignore-scripts (@earendil-works/pi-coding-agent) | MIT |
| pig-096 | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.3 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |
| pig-jan | 57ba1ebc7f+1.12.0 | 1.12.0 | `9810feaa99fc4518` | 64.4 MB | source build (cross-built into the bundle) (57ba1ebc7f030eab2adec602ee947d1c80263a12) | MIT |

**pig-jan:** Local source build targeting Pi 1.12.0+8af3093b.

A/A copies run the same executable as their original (same sha256), installed as their own copy of the install tree.

Built from source at a pinned commit: `pig-jan`. A third party can rebuild such an arm only when its commit is public; the pinned commit of `pig-tip` is a merge on a private integration branch, so its result needs an independent reproduction before it is final (docs/DESIGN.md section 10).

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
| idle_before | {"4": 0.0, "5": 0.0, "6": 0.0, "7": 0.0, "40": 0.0, "41": 0.0, "42": 0.0, "43": 0.0} |
| idle_after | {"4": 0.0, "5": 0.0033, "6": 0.0, "7": 0.0, "40": 0.0, "41": 0.0, "42": 0.0, "43": 0.0} |
| load_before | [1.1376953125, 1.03076171875, 0.73779296875] |
| load_after | [1.09326171875, 1.09912109375, 0.90869140625] |
| throttled_usec | 0 |
| cpumon | {"samples": 388, "pinned_busy_mean": 0.0921563489711889, "pinned_busy_max": 0.33534843869002284, "host_busy_mean": 0.012427439213048893} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **blood-jan**: `HOME=<work>/blood-jan-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-a-version-openai/home/.agent`, `TMPDIR=<work>/blood-jan-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-a-version-openai/home/.local/state`
- **blood-jan-b**: `HOME=<work>/blood-jan-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-b-version-openai/home/.agent`, `TMPDIR=<work>/blood-jan-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-b-version-openai/home/.local/state`
- **bloodborne-053**: `BLOODBORNE_TRANSPORT=native`, `HOME=<work>/bloodborne-053-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/bloodborne-053-a-version-openai/home/.agent`, `TMPDIR=<work>/bloodborne-053-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bloodborne-053-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bloodborne-053-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bloodborne-053-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bloodborne-053-a-version-openai/home/.local/state`
- **bloodborne-053-b**: `BLOODBORNE_TRANSPORT=native`, `HOME=<work>/bloodborne-053-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/bloodborne-053-b-version-openai/home/.agent`, `TMPDIR=<work>/bloodborne-053-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bloodborne-053-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bloodborne-053-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bloodborne-053-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bloodborne-053-b-version-openai/home/.local/state`
- **bolt-174**: `HOME=<work>/bolt-174-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-a-version-openai/home/.agent`, `TMPDIR=<work>/bolt-174-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-a-version-openai/home/.local/state`
- **bolt-174-b**: `HOME=<work>/bolt-174-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-b-version-openai/home/.agent`, `TMPDIR=<work>/bolt-174-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-b-version-openai/home/.local/state`
- **pi-node**: `HOME=<work>/pi-node-a-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-i2f2pq2i/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-version-openai/home/.agent`, `TMPDIR=<work>/pi-node-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-version-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-i2f2pq2i/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-version-openai/home/.agent`, `TMPDIR=<work>/pi-node-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-version-openai/home/.local/state`
- **pig-096**: `HOME=<work>/pig-096-a-version-openai/home`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-096-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-a-version-openai/home/.local/state`
- **pig-096-b**: `HOME=<work>/pig-096-b-version-openai/home`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-096-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-b-version-openai/home/.local/state`
- **pig-jan**: `HOME=<work>/pig-jan-a-version-openai/home`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-jan-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-a-version-openai/home/.local/state`
- **pig-jan-b**: `HOME=<work>/pig-jan-b-version-openai/home`, `PATH=/bench/work/buffon-i2f2pq2i/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-jan-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-jan-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `TMPDIR=<work>/pig-jan-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-jan-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-jan-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-jan-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-jan-b-version-openai/home/.local/state`

### Runtime settings

Buffon pins CPUs but sets no runtime tuning of its own. An arm runs at its harness's shipped default except for the variables its manifest sets:

| arm | set by the manifest | left at the harness default |
|---|---|---|
| blood-jan | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bloodborne-053 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bolt-174 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pi-node | `NODE_COMPILE_CACHE={install_dir}/node-compile-cache` | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-jan | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |

### Declared divergences

Where an arm does different work by its own account, its median is shown and not compared (no ratio, no grade):

| arm | workloads | metrics | reason | source |
|---|---|---|---|---|
| bolt-174 | `streaming/tui-*` | all | Pi-Bolt's fullscreen TUI scrolls the rows that only moved (a scroll region) and draws only the rows that changed | https://github.com/opensec-git/Pi-Bolt/blob/pi-bolt-v1.7.4/packages/tui/src/tui-alt-screen.ts |

---
*PROVISIONAL: generated from 1 run directory by `buffon report`; 11 notes: calibration_cv 9.9%, aa_cv_cpu 11.0%, aa_gap_max 54.1%, aa_floor_median 10.2%, aa_floor_max 49450.0%, outlier_fraction 2.7%, flagged_fraction 100.0%, clock_deviation 27.9%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
