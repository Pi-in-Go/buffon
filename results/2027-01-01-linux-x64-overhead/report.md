# buffon report — PROVISIONAL

**Trust: Shared** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (10)**: calibration_cv 5.0%, aa_cv_cpu 12.0%, aa_gap_max 69.8%, aa_floor_median 5.9%, aa_floor_max 49400.0%, outlier_fraction 2.7%, flagged_fraction 99.7%, clock_deviation 27.5%, hardware, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan, bloodborne-053, bolt-174, pi-node, pig-095, pig-096 (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `b8276b10dd0e7bb226e384c5f607dd5327401ad6b9c0a78babdfc897ec9bdafc` |
| runner commit / tree | `d59743869b21` / `cf24c57f9fa3` |
| run 1 | site `None` (None), 24 measured + 1 warm-up rounds, harness CPUs `26,27,28,29`, mock CPUs `30`, Intel(R) Xeon(R) CPU E5-2699 v3 @ 2.30GHz, kernel 5.15.0-208-generic, meter rusage; load before/after 1.1 / 0.7; calibration: CV 5.0% of cpu_ms (gate 5.0%) passed; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

10 notes: calibration_cv 5.0%, aa_cv_cpu 12.0%, aa_gap_max 69.8%, aa_floor_median 5.9%, aa_floor_max 49400.0%, outlier_fraction 2.7%, flagged_fraction 99.7%, clock_deviation 27.5%, hardware, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 5.0% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 12.0% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print chat peak_rss_mib pig-096: 113.1%; overhead/print chat peak_rss_mib pig-095-b: 98.7%; overhead/print chat peak_rss_mib pig-095: 97.5% |
| A/A gap between a harness and its own copy, largest cell | 69.8% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/version - peak_mem_mib blood-jan: 69.8%; longsession/resume-n chat turn_cpu_ms bolt-174: 35.3%; overhead/print-tools chat turn_cpu_ms blood-jan: 33.1% |
| A/A noise floor, median over scored cells | 5.9% | up to 3.0% | note | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. overhead/version - peak_mem_mib: 49400.0%; overhead/print chat peak_rss_mib: 489.0%; overhead/version - peak_mem_mib: 239.0% |
| A/A noise floor, worst scored cell | 49400.0% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/version - peak_mem_mib: 49400.0%; overhead/print chat peak_rss_mib: 489.0%; overhead/version - peak_mem_mib: 239.0% |
| Measured values flagged by the MAD rule | 2.7% | up to 2.0% | note | Share of measured values far from the median of their cell. Outliers are counted and never removed. longsession/resume-n chat session_growth_bytes pig-095: 11; overhead/version - peak_rss_mib bolt-174: 11; overhead/version - peak_mem_mib pig-096: 10 |
| Measured samples with at least one host flag | 99.7% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 27.5% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil) |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 3.5% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.6% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 0.0% | up to 1.0% | ok | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 0.0% | up to 1.0% | ok | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Samples for which the host never quieted down | 0 | up to 0 | ok | Samples that did not start because the host stayed busy. They are not in the numbers. |
| Infrastructure failures (envelope OOM, no process started, runner fault) over measured samples | 0.0% | up to 0.0% | ok | Share of samples that failed because of the host or the runner. They are never charged to a harness. |
| Arm failures over measured samples (a swarm ladder's designed stops are results and not counted) | 0.0% | up to 2.0% | ok | Share of samples where the harness itself failed. A scale sample that stopped because the kernel's limit was reached (stop_cause oom, pids or timeout) is a result and is in neither the failures nor the samples counted; a scale error stop is a failure. |
| Drift: median absolute change over the run of an arm's value, over cells | 1.0% | up to 2.0% | ok | How much a harness's value moved from the start of the run to the end. Drift means the host changed during the run. |
| No change point in the reference arm's per-round series | yes | yes | ok | The host's speed did not shift during the run. A shift moves every comparison the same way. |
| At least 12 measured rounds | yes | yes | ok | With fewer rounds the intervals are wide. |
| Every arm has an A/A copy | yes | yes | ok | Without a copy there is no noise floor for that harness. |
| No harness connected outside the loopback | yes | yes | ok | A harness that talks to the network is not measured alone. |
| Every executable and install tree unchanged during the run | yes | yes | ok | A changed executable means the arm is not what the lock names. |
| Calibration ran and the reference stayed within its 5% limit | yes | yes | ok | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. |
| Telemetry recorded for every measured sample | yes | yes | ok | Telemetry is how the other checks see the host. |
| No CPU quota (cpu.max) on the arm cgroup or any ancestor | yes | yes | ok | A quota can throttle a sample. |

The usual ranges are published in docs/HEALTH.md and are the same for every run. The notes are recomputed from the raw data by `buffon verify`; they are not stored in raw.json.
The A/A rows compare each harness with its own identical copy. A pair counts as different only when its gap is significant and also larger than 1%.

## Buffon leaderboard: Pi Harness Score — PROVISIONAL

> **PROVISIONAL.** The run was not on quiet dedicated hardware by the runner's own detection. These grades are for reading, never for publication, and never a public leaderboard row.
>
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 26 (schedutil), 27 (schedutil), 28 (schedutil), 29 (schedutil)
> - run 1: host class B (shared, provisional): SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

**Trust: Shared** (host class B). SMT siblings [62, 63, 64, 65, 66] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['schedutil'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 10.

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
| 4 (4-5) | pig-095 (PiG 0.9.5) | **98 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 64.1 MB; linux-x64 | 98-99 | 96-100, rank 1-4 |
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
| bloodborne-053 | 41/41 | longsession | 3 | 0 | 1 | 8 |
| bloodborne-053 | 41/41 | overhead | 4 | 2 | 2 | 18 |
| bolt-174 | 41/41 | longsession | 3 | 0 | 1 | 8 |
| bolt-174 | 41/41 | overhead | 4 | 0 | 2 | 20 |
| pig-095 | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-095 | 41/41 | overhead | 0 | 0 | 2 | 24 |
| pig-096 | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-096 | 41/41 | overhead | 0 | 0 | 3 | 23 |

## blood-jan against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 9,348 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 4 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 142,074 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 15,786 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 987 | 61.7 | 0.0625 [0.058, 0.0672] | 15.7% | 8.2% | 10.6% / 12.7% | 99.5 / 11.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 122 | 24.5 | 0.201 [0.199, 0.203] | 1.0% | 1.0% | 1.0% / 1.2% | 1.76 / 0.364 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 122 | 24.9 | 0.205 [0.203, 0.206] | 0.9% | 1.0% | 1.0% / 1.1% | 1.76 / 0.371 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 843 | 37.8 | 0.0449 [0.0429, 0.0485] | 10.8% | 8.1% | 10.5% / 12.3% | 115 / 4.3 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 572 | 36.0 | 0.0629 [0.0593, 0.0683] | 19.3% | 11.9% | 15.2% / 12.5% | 92.5 / 4.83 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 113 | 16.7 | 0.147 [0.146, 0.148] | 1.1% | 0.8% | 1.0% / 1.4% | 1.45 / 0.295 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 129 | 17.3 | 0.134 [0.125, 0.196] | 52.1% | 17.0% | 20.5% / 26.0% | 11.1 / 9.74 | 3 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 121 | 32.1 | 0.265 [0.235, 0.293] | 18.0% | 19.5% | 23.0% / 20.7% | 19.8 / 7.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 964 | 25.8 | 0.0267 [0.0259, 0.0285] | 10.6% | 9.9% | 10.7% / 14.1% | 88.6 / 3.39 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 916 | 23.2 | 0.0253 [0.0245, 0.0266] | 8.9% | 10.0% | 10.8% / 14.7% | 88.6 / 2.58 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 653 | 19.8 | 0.0303 [0.0292, 0.0323] | 11.7% | 14.4% | 15.1% / 23.8% | 69.9 / 2.36 | 0 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 116 | 15.1 | 0.129 [0.129, 0.131] | 2.4% | 0.9% | 1.1% / 1.5% | 1.48 / 0.321 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 117 | 5.81 | 0.0496 [0.0463, 0.0535] | 13.8% | 0.9% | 1.0% / 44.4% | 1.08 / 1.35 | 0 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 40.9 | 2.38 | 0.0582 [0.0497, 0.0678] | 31.2% | 12.0% | 13.3% / 21.2% | 1.81 / 0.853 | 5 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 695 | 24.5 | 0.0352 [0.0331, 0.0374] | 11.8% | 14.1% | 14.8% / 26.9% | 70.3 / 4.19 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,165 | 51.0 | 0.0438 [0.0398, 0.0476] | 20.8% | 7.8% | 11.2% / 16.1% | 189 / 11.9 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 884 | 24.2 | 0.0274 [0.0251, 0.0303] | 14.1% | 9.3% | 13.0% / 16.9% | 180 / 4.47 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 635 | 20.6 | 0.0325 [0.0301, 0.0369] | 15.6% | 13.1% | 17.3% / 35.1% | 164 / 4.4 | 0 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 136 | 15.4 | 0.113 [0.11, 0.114] | 3.8% | 1.9% | 2.5% / 1.3% | 5.19 / 0.274 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 140 | 15.4 | 0.11 [0.109, 0.111] | 2.2% | 1.1% | 1.4% / 1.6% | 2.23 / 0.274 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 37.1 | 3.03 | 0.0816 [0.0708, 0.0906] | 26.7% | 16.0% | 20.0% / 23.9% | 9.15 / 0.79 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 22.9 | 3.51 | 0.153 [0.0972, 0.163] | 60.9% | 6.5% | 10.0% / 24.6% | 2.56 / 1.39 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 8.84 | 3.6 | 0.407 [0.308, 0.441] | 46.8% | 8.7% | 10.4% / 21.2% | 0.909 / 1.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 798 | 85.1 | 0.107 [0.0982, 0.13] | 36.9% | 10.8% | 14.8% / 23.1% | 177 / 28.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 650 | 7.81 | 0.012 [0.0116, 0.013] | 8.8% | 9.7% | 9.0% / 9.3% | 73.5 / 0.855 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 24 | 104 | 1.5 | 0.0144 [0.0043, 0.0145] | 239.0% | 1.0% | 1.0% / 48.9% | 1.19 / 1.1 | 0 / 9 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 5.82 | 0.0557 [0.0486, 0.0591] | 20.2% | 1.0% | 1.0% / 11.3% | 1.24 / 1.16 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 470 | 4.22 | 0.00898 [0.00851, 0.0101] | 12.5% | 15.1% | 12.7% / 11.7% | 68.9 / 0.677 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bloodborne-053 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 11,831 | 1.75 [1.75, 1.75] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 4 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 174,591 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 19,399 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### Inconclusive (outside the floor, interval includes 1) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/version | - | peak_mem_mib | memory | MiB | 5 | 104 | 0.32 | 0.00307 [0.00301, 0.0119] | 1.3% | 1.0% | 1.0% / 81.9% | 1.19 / 0.00391 | 0 / 1 | 0.0625 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 3 | 105 | 1.24 | 0.0118 [0.0104, 0.0122] | 1.3% | 1.0% | 1.0% / 7.3% | 1.24 / 0.0801 | 0 / 0 | 0.25 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 987 | 30.9 | 0.0314 [0.0295, 0.033] | 6.6% | 8.2% | 10.6% / 8.6% | 99.5 / 3.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 122 | 20.0 | 0.164 [0.163, 0.165] | 0.9% | 1.0% | 1.0% / 0.6% | 1.76 / 0.114 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 122 | 20.0 | 0.164 [0.163, 0.165] | 0.9% | 1.0% | 1.0% / 0.6% | 1.76 / 0.114 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 843 | 18.1 | 0.0215 [0.0201, 0.0228] | 7.0% | 8.1% | 10.5% / 10.3% | 115 / 1.24 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 572 | 15.1 | 0.0264 [0.0243, 0.0284] | 7.5% | 11.9% | 15.2% / 10.3% | 92.5 / 1.25 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 113 | 14.9 | 0.132 [0.131, 0.133] | 1.0% | 0.8% | 1.0% / 1.0% | 1.45 / 0.138 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 129 | 9.18 | 0.0709 [0.0644, 0.0755] | 7.3% | 17.0% | 20.5% / 17.7% | 11.1 / 1.49 | 3 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 121 | 28.5 | 0.235 [0.226, 0.262] | 18.8% | 19.5% | 23.0% / 19.4% | 19.8 / 2.7 | 0 / 4 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 964 | 18.0 | 0.0187 [0.0179, 0.0193] | 8.1% | 9.9% | 10.7% / 9.2% | 88.6 / 1.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 916 | 15.1 | 0.0165 [0.0158, 0.0172] | 8.9% | 10.0% | 10.8% / 10.1% | 88.6 / 1.21 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 653 | 13.2 | 0.0202 [0.0192, 0.0214] | 11.7% | 14.4% | 15.1% / 11.1% | 69.9 / 1.22 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 116 | 13.3 | 0.114 [0.113, 0.115] | 1.0% | 0.9% | 1.1% / 2.2% | 1.48 / 0.234 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 117 | 6.64 | 0.0566 [0.0528, 0.0588] | 49.1% | 0.9% | 1.0% / 17.5% | 1.08 / 1.19 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 40.9 | 5.28 | 0.129 [0.123, 0.136] | 12.2% | 12.0% | 13.3% / 13.1% | 1.81 / 0.547 | 5 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 695 | 20.3 | 0.0292 [0.0282, 0.0304] | 11.8% | 14.1% | 14.8% / 7.9% | 70.3 / 1.28 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,165 | 28.9 | 0.0248 [0.0231, 0.026] | 8.2% | 7.8% | 11.2% / 7.4% | 189 / 2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 884 | 14.9 | 0.0168 [0.0153, 0.0181] | 8.9% | 9.3% | 13.0% / 13.3% | 180 / 1.95 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 635 | 12.7 | 0.02 [0.0185, 0.0219] | 12.2% | 13.1% | 17.3% / 15.1% | 164 / 1.28 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 136 | 14.2 | 0.104 [0.102, 0.106] | 3.8% | 1.9% | 2.5% / 2.0% | 5.19 / 0.104 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 140 | 13.1 | 0.0935 [0.0925, 0.0945] | 1.5% | 1.1% | 1.4% / 1.3% | 2.23 / 0.247 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 37.1 | 6.71 | 0.181 [0.161, 0.195] | 26.7% | 16.0% | 20.0% / 15.8% | 9.15 / 0.736 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 22.9 | 1.43 | 0.0625 [0.0472, 0.0662] | 35.4% | 6.5% | 10.0% / 15.8% | 2.56 / 0.362 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 8.84 | 5.12 | 0.579 [0.545, 0.619] | 10.2% | 8.7% | 10.4% / 5.4% | 0.909 / 0.422 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 798 | 85.6 | 0.107 [0.099, 0.116] | 11.8% | 10.8% | 14.8% / 7.4% | 177 / 9.96 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 650 | 3.02 | 0.00464 [0.00413, 0.0056] | 20.6% | 9.7% | 9.0% / 20.4% | 73.5 / 1.02 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | wall_ms | wall | ms | 24 | 470 | 1.37 | 0.00291 [0.00249, 0.00352] | 25.2% | 15.1% | 12.7% / 23.8% | 68.9 / 0.463 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bolt-174 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 8,741 | 1.29 [1.29, 1.29] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 4 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 140,778 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 15,642 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 987 | 57.7 | 0.0585 [0.0546, 0.0645] | 12.1% | 8.2% | 10.6% / 13.8% | 99.5 / 14.3 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 122 | 42.4 | 0.348 [0.345, 0.35] | 0.9% | 1.0% | 1.0% / 0.6% | 1.76 / 0.394 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 122 | 42.4 | 0.348 [0.345, 0.35] | 0.9% | 1.0% | 1.0% / 0.5% | 1.76 / 0.386 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 843 | 36.9 | 0.0438 [0.0414, 0.0484] | 10.8% | 8.1% | 10.5% / 13.8% | 115 / 7.95 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 572 | 32.4 | 0.0566 [0.0528, 0.063] | 9.9% | 11.9% | 15.2% / 13.9% | 92.5 / 7.01 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 113 | 36.9 | 0.325 [0.324, 0.327] | 1.0% | 0.8% | 1.0% / 1.0% | 1.45 / 0.279 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 129 | 14.1 | 0.109 [0.102, 0.145] | 46.6% | 17.0% | 20.5% / 22.6% | 11.1 / 6.58 | 3 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 121 | 22.3 | 0.184 [0.153, 0.24] | 71.3% | 19.5% | 23.0% / 34.5% | 19.8 / 11.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 964 | 40.4 | 0.0419 [0.0388, 0.0441] | 8.1% | 9.9% | 10.7% / 13.3% | 88.6 / 4.99 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 916 | 36.6 | 0.0399 [0.0372, 0.0424] | 8.9% | 10.0% | 10.8% / 13.5% | 88.6 / 4.41 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 653 | 33.8 | 0.0518 [0.0482, 0.0553] | 11.7% | 14.4% | 15.1% / 13.6% | 69.9 / 4.24 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 116 | 37.1 | 0.319 [0.317, 0.32] | 0.6% | 0.9% | 1.1% / 0.4% | 1.48 / 0.172 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 117 | 34.8 | 0.297 [0.295, 0.306] | 3.2% | 0.9% | 1.0% / 17.2% | 1.08 / 1.53 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 40.9 | 2.98 | 0.0728 [0.0662, 0.0808] | 14.4% | 12.0% | 13.3% / 20.6% | 1.81 / 0.711 | 5 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 695 | 38.5 | 0.0555 [0.0514, 0.0585] | 11.8% | 14.1% | 14.8% / 13.2% | 70.3 / 5.4 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,165 | 59.4 | 0.051 [0.0481, 0.0551] | 8.5% | 7.8% | 11.2% / 12.8% | 189 / 8.44 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 884 | 35.8 | 0.0405 [0.0377, 0.0431] | 8.9% | 9.3% | 13.0% / 13.0% | 180 / 3.73 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 635 | 32.7 | 0.0514 [0.048, 0.0569] | 12.2% | 13.1% | 17.3% / 13.3% | 164 / 3.59 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 136 | 39.0 | 0.286 [0.279, 0.289] | 3.8% | 1.9% | 2.5% / 0.4% | 5.19 / 0.111 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 140 | 39.0 | 0.278 [0.277, 0.28] | 1.0% | 1.1% | 1.4% / 1.3% | 2.23 / 0.14 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 37.1 | 3.02 | 0.0814 [0.0719, 0.0934] | 26.7% | 16.0% | 20.0% / 22.7% | 9.15 / 0.947 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 22.9 | 1.88 | 0.0818 [0.0709, 0.0987] | 35.0% | 6.5% | 10.0% / 19.3% | 2.56 / 0.655 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 8.84 | 2.05 | 0.232 [0.201, 0.258] | 23.5% | 8.7% | 10.4% / 29.9% | 0.909 / 0.659 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 798 | 73.7 | 0.0924 [0.0878, 0.1] | 12.1% | 10.8% | 14.8% / 20.1% | 177 / 9.24 | 0 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 650 | 10.9 | 0.0167 [0.0159, 0.0184] | 8.8% | 9.7% | 9.0% / 16.9% | 73.5 / 1.44 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 24 | 104 | 0.494 | 0.00473 [0.00459, 0.00486] | 5.3% | 1.0% | 1.0% / 51.8% | 1.19 / 0.0303 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 5.32 | 0.0509 [0.0506, 0.0676] | 32.2% | 1.0% | 1.0% / 23.5% | 1.24 / 1.8 | 0 / 11 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 470 | 9.39 | 0.02 [0.019, 0.0224] | 12.5% | 15.1% | 12.7% / 16.9% | 68.9 / 0.807 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-095 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 987 | 86.7 | 0.0879 [0.0825, 0.0992] | 26.8% | 8.2% | 10.6% / 15.8% | 99.5 / 19.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 122 | 47.6 | 0.391 [0.385, 0.395] | 1.7% | 1.0% | 1.0% / 1.9% | 1.76 / 1.57 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 122 | 47.6 | 0.391 [0.385, 0.395] | 1.7% | 1.0% | 1.0% / 1.9% | 1.76 / 1.57 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 843 | 67.7 | 0.0804 [0.0747, 0.0917] | 34.4% | 8.1% | 10.5% / 17.4% | 115 / 17.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 572 | 75.3 | 0.132 [0.122, 0.144] | 15.8% | 11.9% | 15.2% / 13.6% | 92.5 / 12.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 113 | 43.5 | 0.384 [0.379, 0.389] | 2.1% | 0.8% | 1.0% / 1.9% | 1.45 / 1.28 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,431 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,431 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 6,629 | 0.981 [0.981, 0.981] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 1 | 4 / 11 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 129 | 15.1 | 0.117 [0.106, 0.134] | 16.5% | 17.0% | 20.5% / 15.8% | 11.1 / 4.71 | 3 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 121 | 24.2 | 0.2 [0.176, 0.259] | 41.5% | 19.5% | 23.0% / 23.5% | 19.8 / 9.96 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 964 | 32.5 | 0.0337 [0.0323, 0.0359] | 8.1% | 9.9% | 10.7% / 12.3% | 88.6 / 4.44 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 916 | 28.3 | 0.0309 [0.0298, 0.0336] | 8.9% | 10.0% | 10.8% / 12.2% | 88.6 / 4.03 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 653 | 23.8 | 0.0365 [0.0353, 0.04] | 11.7% | 14.4% | 15.1% / 16.9% | 69.9 / 3.34 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 116 | 36.1 | 0.31 [0.307, 0.316] | 2.7% | 0.9% | 1.1% / 2.1% | 1.48 / 1.17 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 117 | 5.96 | 0.0508 [0.0506, 0.166] | 227.6% | 0.9% | 1.0% / 97.5% | 1.08 / 27.7 | 0 / 7 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 5,505 | 0.977 [0.977, 0.977] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 5,505 | 0.977 [0.977, 0.977] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 40.9 | 3.38 | 0.0825 [0.0677, 0.0939] | 30.1% | 12.0% | 13.3% / 24.6% | 1.81 / 1.35 | 5 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 695 | 29.7 | 0.0428 [0.0405, 0.0452] | 11.8% | 14.1% | 14.8% / 23.6% | 70.3 / 5.73 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,165 | 66.0 | 0.0566 [0.0512, 0.0594] | 12.3% | 7.8% | 11.2% / 12.2% | 189 / 9.33 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 884 | 29.0 | 0.0329 [0.0307, 0.0365] | 14.5% | 9.3% | 13.0% / 13.5% | 180 / 4.83 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 635 | 24.3 | 0.0383 [0.0362, 0.0455] | 19.5% | 13.1% | 17.3% / 25.6% | 164 / 7.53 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 136 | 40.5 | 0.297 [0.29, 0.301] | 3.8% | 1.9% | 2.5% / 1.8% | 5.19 / 0.405 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 140 | 39.7 | 0.283 [0.273, 0.287] | 4.3% | 1.1% | 1.4% / 3.7% | 2.23 / 2.46 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 121,311 | 0.992 [0.992, 0.992] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 13,479 | 0.992 [0.992, 0.992] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 37.1 | 3.28 | 0.0884 [0.0783, 0.0985] | 26.7% | 16.0% | 20.0% / 18.6% | 9.15 / 0.729 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 22.9 | 2.3 | 0.1 [0.0874, 0.125] | 40.8% | 6.5% | 10.0% / 20.7% | 2.56 / 1.06 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 8.84 | 2.2 | 0.249 [0.209, 0.304] | 39.0% | 8.7% | 10.4% / 19.7% | 0.909 / 0.852 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 798 | 81.2 | 0.102 [0.0872, 0.109] | 24.7% | 10.8% | 14.8% / 20.9% | 177 / 21.7 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 650 | 11.7 | 0.018 [0.0168, 0.0201] | 8.8% | 9.7% | 9.0% / 14.9% | 73.5 / 1.68 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 24 | 104 | 1.82 | 0.0175 [0.00876, 0.0176] | 99.6% | 1.0% | 1.0% / 65.4% | 1.19 / 1.82 | 0 / 7 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 5.44 | 0.0521 [0.0519, 0.0524] | 11.6% | 1.0% | 1.0% / 22.3% | 1.24 / 0.164 | 0 / 10 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 470 | 9.52 | 0.0202 [0.0189, 0.023] | 12.5% | 15.1% | 12.7% / 15.0% | 68.9 / 1.24 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-096 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/version | - | peak_mem_mib | memory | MiB | 24 | 104 | 1.93 | 0.0184 [3.73e-05, 0.0186] | 49400.0% | 1.0% | 1.0% / 86.0% | 1.19 / 1.93 | 0 / 10 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 987 | 86.1 | 0.0873 [0.0839, 0.0973] | 11.9% | 8.2% | 10.6% / 14.8% | 99.5 / 17.8 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 122 | 48.1 | 0.395 [0.391, 0.397] | 0.9% | 1.0% | 1.0% / 1.2% | 1.76 / 0.591 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 122 | 48.1 | 0.395 [0.391, 0.397] | 0.9% | 1.0% | 1.0% / 1.2% | 1.76 / 0.591 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 843 | 69.2 | 0.0822 [0.0789, 0.0949] | 15.0% | 8.1% | 10.5% / 15.0% | 115 / 16.8 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 572 | 61.1 | 0.107 [0.0996, 0.123] | 16.4% | 11.9% | 15.2% / 16.5% | 92.5 / 16.1 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 113 | 43.3 | 0.382 [0.38, 0.386] | 1.4% | 0.8% | 1.0% / 1.4% | 1.45 / 0.52 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 6,728 | 0.996 [0.996, 0.996] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 4 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 129 | 12.4 | 0.0962 [0.0913, 0.0996] | 45.8% | 17.0% | 20.5% / 21.9% | 11.1 / 1.22 | 3 / 5 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 121 | 38.9 | 0.321 [0.295, 0.361] | 27.5% | 19.5% | 23.0% / 13.8% | 19.8 / 8.21 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 964 | 32.5 | 0.0337 [0.032, 0.035] | 8.1% | 9.9% | 10.7% / 8.6% | 88.6 / 3.07 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 916 | 28.8 | 0.0315 [0.03, 0.0331] | 8.9% | 10.0% | 10.8% / 9.0% | 88.6 / 2.65 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 653 | 24.3 | 0.0372 [0.0354, 0.0391] | 11.7% | 14.4% | 15.1% / 19.6% | 69.9 / 2.59 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 116 | 36.2 | 0.311 [0.309, 0.314] | 3.0% | 0.9% | 1.1% / 2.1% | 1.48 / 0.806 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 117 | 5.57 | 0.0475 [0.0474, 0.0515] | 489.0% | 0.9% | 1.0% / 113.1% | 1.08 / 0.478 | 0 / 5 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 40.9 | 2.84 | 0.0694 [0.066, 0.0732] | 29.0% | 12.0% | 13.3% / 17.1% | 1.81 / 0.428 | 5 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 695 | 28.7 | 0.0413 [0.0402, 0.0435] | 12.1% | 14.1% | 14.8% / 18.5% | 70.3 / 2.58 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 1,165 | 69.1 | 0.0594 [0.0545, 0.0642] | 19.0% | 7.8% | 11.2% / 12.7% | 189 / 13.6 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 884 | 29.5 | 0.0334 [0.0297, 0.0363] | 15.1% | 9.3% | 13.0% / 14.1% | 180 / 5.92 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 635 | 24.9 | 0.0392 [0.0352, 0.0446] | 16.1% | 13.1% | 17.3% / 25.7% | 164 / 6.54 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 136 | 40.8 | 0.299 [0.291, 0.302] | 3.8% | 1.9% | 2.5% / 1.6% | 5.19 / 0.574 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 140 | 40.6 | 0.289 [0.284, 0.292] | 3.4% | 1.1% | 1.4% / 2.6% | 2.23 / 1.01 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 122,130 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 13,570 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 37.1 | 3.83 | 0.103 [0.0867, 0.118] | 39.8% | 16.0% | 20.0% / 22.0% | 9.15 / 1.2 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 22.9 | 2.94 | 0.128 [0.121, 0.139] | 49.7% | 6.5% | 10.0% / 19.2% | 2.56 / 0.744 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 8.84 | 2.64 | 0.299 [0.277, 0.32] | 47.9% | 8.7% | 10.4% / 18.5% | 0.909 / 0.597 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 798 | 88.5 | 0.111 [0.1, 0.133] | 30.3% | 10.8% | 14.8% / 20.8% | 177 / 24 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 650 | 11.6 | 0.0178 [0.017, 0.0194] | 13.0% | 9.7% | 9.0% / 12.1% | 73.5 / 1.21 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 5.57 | 0.0533 [0.0531, 0.0536] | 1.3% | 1.0% | 1.0% / 23.6% | 1.24 / 0.00391 | 0 / 10 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 470 | 9.48 | 0.0202 [0.0191, 0.0224] | 14.9% | 15.1% | 12.7% / 12.9% | 68.9 / 1.22 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan | longsession/resume-n | chat | 12 | 1.1% | 52.1% | turn_cpu_ms |
| blood-jan | overhead/print | chat | 10 | 8.5% | 31.2% | teardown_ms |
| blood-jan | overhead/print-tools | chat | 12 | 15.6% | 60.9% | turn_cpu_ms |
| blood-jan | overhead/version | - | 4 | 20.2% | 239.0% | peak_mem_mib |
| bloodborne-053 | longsession/resume-n | chat | 12 | 1.0% | 18.8% | turn_wall_ms |
| bloodborne-053 | overhead/print | chat | 10 | 4.0% | 49.1% | peak_rss_mib |
| bloodborne-053 | overhead/print-tools | chat | 12 | 7.7% | 35.4% | turn_cpu_ms |
| bloodborne-053 | overhead/version | - | 2 | 25.2% | 25.2% | wall_ms |
| bolt-174 | longsession/resume-n | chat | 12 | 0.8% | 71.3% | turn_wall_ms |
| bolt-174 | overhead/print | chat | 10 | 7.0% | 14.4% | teardown_ms |
| bolt-174 | overhead/print-tools | chat | 12 | 4.8% | 35.0% | turn_cpu_ms |
| bolt-174 | overhead/version | - | 4 | 7.4% | 32.2% | peak_rss_mib |
| pi-node | longsession/resume-n | chat | 12 | 1.0% | 8.9% | turn_wall_ms |
| pi-node | overhead/print | chat | 10 | 8.1% | 11.8% | wall_ms |
| pi-node | overhead/print-tools | chat | 12 | 8.9% | 26.7% | teardown_ms |
| pi-node | overhead/version | - | 4 | 8.8% | 12.5% | wall_ms |
| pig-095 | longsession/resume-n | chat | 12 | 2.1% | 41.5% | turn_wall_ms |
| pig-095 | overhead/print | chat | 10 | 8.9% | 227.6% | peak_rss_mib |
| pig-095 | overhead/print-tools | chat | 12 | 14.5% | 40.8% | turn_cpu_ms |
| pig-095 | overhead/version | - | 4 | 11.6% | 99.6% | peak_mem_mib |
| pig-096 | longsession/resume-n | chat | 12 | 1.4% | 45.8% | turn_cpu_ms |
| pig-096 | overhead/print | chat | 10 | 7.8% | 489.0% | peak_rss_mib |
| pig-096 | overhead/print-tools | chat | 12 | 16.1% | 49.7% | turn_cpu_ms |
| pig-096 | overhead/version | - | 4 | 14.9% | 49400.0% | peak_mem_mib |

Minimum detectable effect of the reference's A/A pair over all cells: median 6.5%, worst 19.5%. A difference smaller than the cell's MDE cannot be seen in this run.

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
| cpu_ms | 4 | 2.2% | 15.5% | 8.6% | 26.8% | 12.0% | 20.6% | 14 / 1152 | 7.3% |
| first_request_cpu_ms | 2 | 2.3% | 5.8% | 8.6% | 15.1% | 12.4% | 16.9% | 11 / 576 | 8.5% |
| first_request_ms | 2 | 1.6% | 7.7% | 9.2% | 19.5% | 15.1% | 35.1% | 31 / 576 | 8.9% |
| peak_mem_mib | 4 | 0.3% | 69.8% | 1.3% | 49400.0% | 1.9% | 86.0% | 64 / 1119 | 0.7% |
| peak_rss_mib | 4 | 0.4% | 12.7% | 1.7% | 489.0% | 2.4% | 113.1% | 87 / 1110 | 0.6% |
| ready_cpu_ms | 1 | 1.2% | 17.5% | 10.8% | 34.4% | 13.2% | 17.4% | 4 / 288 | 6.2% |
| ready_ms | 1 | 0.9% | 7.9% | 12.8% | 19.3% | 13.8% | 16.9% | 8 / 288 | 6.1% |
| ready_rss_mib | 1 | 0.3% | 0.7% | 1.1% | 2.1% | 1.3% | 1.9% | 0 / 288 | 0.5% |
| request_bytes | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| request_bytes_per_turn | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| requests | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| session_growth_bytes | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 27 / 288 | 0.0% |
| side_requests | 3 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 864 | n/a |
| teardown_ms | 2 | 7.9% | 17.4% | 21.6% | 39.8% | 19.3% | 25.5% | 14 / 576 | 7.9% |
| turn_cpu_ms | 2 | 5.4% | 35.3% | 38.1% | 60.9% | 20.6% | 26.2% | 21 / 576 | 5.9% |
| turn_gap_ms | 1 | 9.1% | 24.1% | 31.3% | 47.9% | 20.3% | 29.9% | 0 / 288 | 3.1% |
| turn_wall_ms | 1 | 5.3% | 14.1% | 23.1% | 71.3% | 23.2% | 37.6% | 4 / 288 | 10.2% |
| wall_ms | 3 | 1.2% | 10.0% | 11.8% | 36.9% | 15.6% | 26.9% | 26 / 864 | 9.2% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 1152 measured (1152 ok, 0 failed), 48 warm-up; telemetry on 1152 of 1152 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 5.0% of cpu_ms on pi-node (gate 5.0%), passed.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 1152 passed at once, 0 waited (longest 0.0 s, 0.0 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 0.0% of the sample's CPU time. Clock: largest deviation 27.5% from the median 1502 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 1148 of 1152 (clock_moved 1148).
- Telemetry cost: the collector's thread used 10.79 ms median per sample (worst 33.63 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 1.1 / 0.7; pinned CPUs busy over the run: mean 8.6%, max 32.4%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 1148):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-096 | overhead/print | openai-completions | 1 | clock_moved |
| pig-095-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-095 | overhead/print | openai-completions | 1 | clock_moved |
| bolt-174-b | overhead/print | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan-b | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053-b | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053 | overhead/print | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print | openai-completions | 1 | clock_moved |
| pi-node | overhead/print | openai-completions | 1 | clock_moved |
| pig-095-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| pig-095 | overhead/print-tools | openai-completions | 1 | clock_moved |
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

Pins of the arms exactly as the run recorded them (arms.lock sha256 `b8276b10dd0e7bb226e384c5f607dd5327401ad6b9c0a78babdfc897ec9bdafc`). A third party who checks out the runner commit gets the same pins, and `buffon rerun` repeats a cell with them.

| arm | exact version | source | checksums | build | manifest sha256 | executable sha256 |
|---|---|---|---|---|---|---|
| blood-jan | 0.1.14-alpha | https://github.com/arhen/pi-blood/releases/download/v0.1.14-alpha/pi-blood-linux-x86_64.tar.gz | artifact_sha256 `d41fa6a73319d5c118472e641d0ab6ef7a2397ed30020efff84b2a3b4e6234b8` | linux-x64 | `a198f26fc89cdba5825d479bbc95af4b345be94dcef71b3a7e1583b9b046e786` | `e35984874f6b439124f89ebbcd78375270a229b37c1ed120a8a76aae8ee9b212` |
| bloodborne-053 | 0.5.3 | https://github.com/sxnzs/bloodborne/releases/download/v0.5.3/bloodborne-linux-x64.tar.gz | artifact_sha256 `c81fab0a39a632b3fe572bf11f7001dead322f45fcf5d3f16080b5c71d70812a` | linux-x64 | `bde7db4f5988a06f6e38c47f36c7b7e3a8ec8034d4db72ca481fd7e832a1febf` | `5915abf9a64271cf16ba306f7f2e1a1f5cb6e5b393b2d4197d403b7e2f6f6b7f` |
| bolt-174 | 1.7.4 | https://github.com/opensec-git/Pi-Bolt/releases/download/pi-bolt-v1.7.4/pi-bolt-linux-x64.tar.xz | artifact_sha256 `3982eee5a3f8dd7cf5c0fbf5870d59adb99edee45d202705a78c833e520edaa9` | linux-x64 | `8f5823068fbbdf64381dfbdd83d0a8e8ce6c06f0c3100a53c8f3a1cfda1a3b97` | `2174492f6b98babf8f7aedc66c597835affd0f43dc9362d0129288fcf195eeea` |
| pi-node | 1.12.0 | @earendil-works/pi-coding-agent@1.12.0 | integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==`<br>package_lock_sha256 `723aded789de275b7270d54bd36f651275f070aa0f063001518df7536c740b85` | node 24.22.2; linux-x64 | `4a0ee6940989e98d840ae13162cf635372a14e78e0301cf04b86dae6ae748b6e` | `e79626f2dd6f94aa45d30f3fa63cd84319a6eefcd150b353cfaf274366926774` |
| pig-095 | 0.9.5 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig-0.9.5-linux-amd64.tar.gz | artifact_sha256 `0529a6ddf72a20d13c813df8cdfcafb66640238c3bf22d1c479cf0f302a975fd` | linux-x64 | `35ab6939e09fa918da58b11dc9a2dabb89f295ab92ed8ca7dfaabb1d7e2b03cd` | `a9da4964d9c0fd84e4795033b8d535c254c4be3babcdb5e42486379625741f8c` |
| pig-096 | 0.9.6 | https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig-0.9.6-linux-amd64.tar.gz | artifact_sha256 `1f94b8cba88cba51cb620e077482bc95d82583877d52d1236f20112a0eb38a42` | linux-x64 | `9d6760aff1bd30672bdcacfbaa51eee2863fecc9cb4d7132ba24bf6a0c7c3a8f` | `5e216a88b51eb184179d1ab831308e024aa0fe0c35c0e03f83cea64cd1168653` |

## Arms and environment — PROVISIONAL

| arm | version | version line | executable sha256 | footprint | install | licence |
|---|---|---|---|---|---|---|
| blood-jan | 0.1.14-alpha | 0.1.14-alpha | `e35984874f6b4391` | 17.3 MB | release archive (https://github.com/arhen/pi-blood/releases/download/v0.1.14-) | MIT |
| bloodborne-053 | 0.5.3 | 0.5.3 | `5915abf9a64271cf` | 11.0 MB | release archive (https://github.com/sxnzs/bloodborne/releases/download/v0.5.3) | MIT |
| bolt-174 | 1.7.4 | Pi-Bolt 1.7.4, Pi 1.12.0, linux-x64, JIT off | `2174492f6b98babf` | 168.7 MB | release archive (https://github.com/opensec-git/Pi-Bolt/releases/download/pi-) | MIT |
| pi-node | 1.12.0 | 1.12.0 | `e79626f2dd6f94aa` | 125.6 MB + node 202 MB | npm ci --ignore-scripts (@earendil-works/pi-coding-agent) | MIT |
| pig-095 | 0.9.5 | 1.9.0 | `a9da4964d9c0fd84` | 64.1 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.5/pig) | MIT |
| pig-096 | 0.9.6 | 1.10.0 | `5e216a88b51eb184` | 64.3 MB | release archive (https://github.com/Pi-in-Go/PiG/releases/download/v0.9.6/pig) | MIT |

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
| idle_before | {"26": 0.0, "27": 0.0, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0} |
| idle_after | {"26": 0.0, "27": 0.0, "28": 0.0, "29": 0.0, "62": 0.0, "63": 0.0, "64": 0.0, "65": 0.0} |
| load_before | [1.12255859375, 2.27734375, 2.43017578125] |
| load_after | [0.67138671875, 0.98779296875, 1.57568359375] |
| throttled_usec | 0 |
| cpumon | {"samples": 725, "pinned_busy_mean": 0.08611033143939609, "pinned_busy_max": 0.3240734073407341, "host_busy_mean": 0.012167566388418006} |
| go | null |
| node_js | null |
| python | 3.12.16 |

Variables each harness was started with beyond the host's environment (the throwaway root is `<work>`); credential-looking and proxy variables of the host are removed:

- **blood-jan**: `HOME=<work>/blood-jan-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-a-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-a-version-openai/home/.local/state`
- **blood-jan-b**: `HOME=<work>/blood-jan-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_BLOOD_DIR=<work>/blood-jan-b-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/blood-jan-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/blood-jan-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/blood-jan-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/blood-jan-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/blood-jan-b-version-openai/home/.local/state`
- **bloodborne-053**: `BLOODBORNE_TRANSPORT=native`, `HOME=<work>/bloodborne-053-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/bloodborne-053-a-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bloodborne-053-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bloodborne-053-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bloodborne-053-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bloodborne-053-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bloodborne-053-a-version-openai/home/.local/state`
- **bloodborne-053-b**: `BLOODBORNE_TRANSPORT=native`, `HOME=<work>/bloodborne-053-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/bloodborne-053-b-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bloodborne-053-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bloodborne-053-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bloodborne-053-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bloodborne-053-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bloodborne-053-b-version-openai/home/.local/state`
- **bolt-174**: `HOME=<work>/bolt-174-a-version-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-a-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-a-version-openai/home/.local/state`
- **bolt-174-b**: `HOME=<work>/bolt-174-b-version-openai/home`, `PATH=/usr/bin:/bin`, `PIBOLT_NO_AUTO_UPDATE=1`, `PI_CODING_AGENT_DIR=<work>/bolt-174-b-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/bolt-174-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/bolt-174-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/bolt-174-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/bolt-174-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/bolt-174-b-version-openai/home/.local/state`
- **pi-node**: `HOME=<work>/pi-node-a-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-hmlivmdt/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-version-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-hmlivmdt/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-version-openai/home/.local/state`
- **pig-095**: `HOME=<work>/pig-095-a-version-openai/home`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-095-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-a-version-openai/home/.local/state`
- **pig-095-b**: `HOME=<work>/pig-095-b-version-openai/home`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-095-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-b-version-openai/home/.local/state`
- **pig-096**: `HOME=<work>/pig-096-a-version-openai/home`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-a-version-openai/home/.local/state`
- **pig-096-b**: `HOME=<work>/pig-096-b-version-openai/home`, `PATH=/bench/work/buffon-hmlivmdt/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-b-version-openai/home/.local/state`

### Runtime settings

Buffon pins CPUs but sets no runtime tuning of its own. An arm runs at its harness's shipped default except for the variables its manifest sets:

| arm | set by the manifest | left at the harness default |
|---|---|---|
| blood-jan | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bloodborne-053 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| bolt-174 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pi-node | `NODE_COMPILE_CACHE={install_dir}/node-compile-cache` | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-095 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |
| pig-096 | none | GOMAXPROCS, GOGC, GOMEMLIMIT, GODEBUG, NODE_OPTIONS, NODE_COMPILE_CACHE, UV_THREADPOOL_SIZE, BUN_GARBAGE_COLLECTOR_LEVEL |

### Declared divergences

Where an arm does different work by its own account, its median is shown and not compared (no ratio, no grade):

| arm | workloads | metrics | reason | source |
|---|---|---|---|---|
| bolt-174 | `streaming/tui-*` | all | Pi-Bolt's fullscreen TUI scrolls the rows that only moved (a scroll region) and draws only the rows that changed | https://github.com/opensec-git/Pi-Bolt/blob/pi-bolt-v1.7.4/packages/tui/src/tui-alt-screen.ts |

---
*PROVISIONAL: generated from 1 run directory by `buffon report`; 10 notes: calibration_cv 5.0%, aa_cv_cpu 12.0%, aa_gap_max 69.8%, aa_floor_median 5.9%, aa_floor_max 49400.0%, outlier_fraction 2.7%, flagged_fraction 99.7%, clock_deviation 27.5%, hardware, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
