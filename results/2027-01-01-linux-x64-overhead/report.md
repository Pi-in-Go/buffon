# buffon report — PROVISIONAL

**Trust: Noisy** (host class B). SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition Every measurement is recorded and shown whatever the label. Headline CPU metric: CPU time.

**Run notes (13)**: calibration_cv 7.5%, aa_cv_cpu 23.4%, aa_gap_max 80.0%, aa_floor_median 4.9%, aa_floor_max 582.8%, outlier_fraction 2.6%, flagged_fraction 98.4%, foreign_cpu_p95 18.1%, gate_slow_fraction 11.0%, clock_deviation 61.9%, hardware, calibration_ran, clock_policy (usual ranges: docs/HEALTH.md)

> **PROVISIONAL.** Every number in this report is provisional: at least one run was not on quiet dedicated hardware by the runner's own detection. Do not publish or compare it with another report.
>
> Why:
> - run 1: the site profile does not claim dedicated hardware
> - run 1: a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave)
> - run 1: CPUs 52-55,148-151 were busy with other work before the run (up to 9%)
> - run 1: CPUs 52-55,148-151 were busy with other work after the run (up to 8%)
> - run 1: the calibration gate failed (max CV 7.5% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition
> - run 1: 132 samples waited for the host to quiet down (longest 27 s) and 0 gave up waiting

| field | value |
|---|---|
| reference arm | pi-node |
| arms | blood-jan, bloodborne-053, bolt-174, pi-node, pig-095, pig-096 (each with an A/A copy `<id>-b` where the run had one) |
| runs | 1 |
| seed | 1012027 |
| token counts | the mock's usage: prompt tokens = request wire bytes / 4, completion tokens = one per streamed part + 12 per tool call; no tokenizer is pinned (METHODOLOGY section 3) |
| arms.lock sha256 | `df95a4a1c284e17eed087bab984c3e6cbf6b139e627ee8bd1b056d53954b3d24` |
| runner commit / tree | `06db254acac9` / `5b17f27fe2c5` |
| run 1 | site `None` (None), 24 measured + 1 warm-up rounds, harness CPUs `52,53,54,55`, mock CPUs `56`, Intel(R) Xeon(R) Platinum 8468, kernel 6.8.0-124-generic, meter rusage; load before/after 34.2 / 14.7; calibration: CV 7.5% of cpu_ms (gate 5.0%) FAILED or not run; hardware **provisional**; host class **B**; isolation **uncontained, not comparable** |
| run 1 CPU cost | **CPU time** (user + system) is the headline CPU metric: instruction counts are unavailable (perf_event_open refused ([Errno 1] Operation not permitted): perf_event_paranoid is 4; instruction counts are unavailable and CPU time is the headline for this run) |

## Run notes — PROVISIONAL

13 notes: calibration_cv 7.5%, aa_cv_cpu 23.4%, aa_gap_max 80.0%, aa_floor_median 4.9%, aa_floor_max 582.8%, outlier_fraction 2.6%, flagged_fraction 98.4%, foreign_cpu_p95 18.1%, gate_slow_fraction 11.0%, clock_deviation 61.9%, hardware, calibration_ran, clock_policy. Run notes describe the conditions of the run. They do not grade it or change a number.

| check | value | usual range | status | meaning |
|---|---:|---:|---|---|
| Calibration: CV of the reference's CPU time between identical runs | 7.5% | up to 2.0% | note | How much the reference's CPU time varied between identical calibration runs. Lower means a quieter host. |
| A/A CV of CPU metrics, median over arms and cells | 23.4% | up to 2.0% | note | How much CPU time varies from round to round for one harness. Lower means a quieter host. overhead/print chat peak_rss_mib pig-095-b: 119.2%; overhead/print chat peak_rss_mib pig-095: 113.6%; overhead/print chat peak_rss_mib pig-096-b: 105.1% |
| A/A gap between a harness and its own copy, largest cell | 80.0% | up to 5.0% | note | The largest gap between a harness and its identical copy, and the cell where it happened. overhead/print chat peak_rss_mib bolt-174: 80.0%; overhead/print-tools chat teardown_ms pig-095: 54.4%; overhead/print chat teardown_ms pig-096: 51.2% |
| A/A noise floor, median over scored cells | 4.9% | up to 3.0% | note | The smallest difference the identical copies cannot tell from noise, in the usual cell. Smaller differences than this are not resolved. overhead/print chat teardown_ms: 582.8%; overhead/print chat peak_rss_mib: 484.5%; overhead/print chat peak_rss_mib: 478.3% |
| A/A noise floor, worst scored cell | 582.8% | up to 15.0% | note | The same floor in the noisiest cell. Comparisons in that cell resolve only larger differences. overhead/print chat teardown_ms: 582.8%; overhead/print chat peak_rss_mib: 484.5%; overhead/print chat peak_rss_mib: 478.3% |
| Measured values flagged by the MAD rule | 2.6% | up to 2.0% | note | Share of measured values far from the median of their cell. Outliers are counted and never removed. overhead/print chat peak_mem_mib pig-095: 11; overhead/print-tools chat peak_mem_mib blood-jan: 10; longsession/resume-n chat peak_mem_mib blood-jan: 9 |
| Measured samples with at least one host flag | 98.4% | up to 5.0% | note | Share of samples where the host showed a disturbance: throttling, foreign CPU, steal, a clock change, swap or a memory event. |
| Foreign CPU on the pinned CPUs during a sample, p95 over samples, as a share of the sample's CPU time | 18.1% | up to 1.0% | note | CPU time that other processes used on the pinned cores during a sample, as a share of the sample's own CPU time (95th percentile). |
| Samples that waited more than 1 s for the host to quiet down | 11.0% | up to 1.0% | note | Share of samples that had to wait for the quiet-host gate. A busy host makes the gate wait. |
| Effective clock: largest deviation of a sample's mean MHz from the run median | 61.9% | up to 2.0% | note | How far a sample's mean CPU clock moved from the run median. A moving clock changes CPU time for the same work. |
| Quiet dedicated hardware by the runner's own detection | no | yes | note | On shared hardware other work can disturb the numbers. run 1 not on quiet dedicated hardware: the site profile does not claim dedicated hardware; a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave) |
| Calibration ran and the reference stayed within its 5% limit | no | yes | note | Calibration shows the host's noise before the run. Above 5% the run is labelled Noisy. run 1: no calibration, or it failed its CV gate |
| The pinned CPUs have a fixed clock policy | no | yes | note | A clock that scales with load changes CPU time for the same work. run 1: a pinned CPU scales its clock with load |
| A/A pairs with a significant gap (paired p < 0.05, before Holm) that is also larger than 1% | 4.5% | up to 5.0% | ok | Share of harness and copy pairs that differ by more than 1% and also pass a significance test. A gap under 1% on a steady counter is not counted. About 5% can happen by chance. |
| A/A gap between a harness and its own copy, median over cells | 0.5% | up to 1.0% | ok | The usual gap between a harness and its identical copy. A real difference between two harnesses should be larger than this. |
| Measured samples with CFS throttling (arm cgroup, every ancestor, session) | 0 | up to 0 | ok | Samples where the kernel held the process back for a CPU quota. Their time then describes the quota, not the harness. |
| Steal: share of the pinned CPUs' capacity taken by a hypervisor | 0.0% | up to 0.1% | ok | Share of the pinned CPUs' time that a hypervisor took away. It only matters on virtual machines. |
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
> - run 1: a pinned CPU scales its clock with load: 52 (powersave), 53 (powersave), 54 (powersave), 55 (powersave)
> - run 1: CPUs 52-55,148-151 were busy with other work before the run (up to 9%)
> - run 1: CPUs 52-55,148-151 were busy with other work after the run (up to 8%)
> - run 1: the calibration gate failed (max CV 7.5% > 5%)
> - run 1: host class B (shared, provisional): SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

**Trust: Noisy** (host class B). SMT siblings [148, 149, 150, 151, 152] of the bench CPUs are online and not reserved: a busy sibling changes every arm's CPU time; governor(s) ['powersave'] scale the clock; turbo is on; other tasks may be scheduled on the bench CPUs: they are neither isolated nor in an exclusive partition

Method version 1 (`c585418aa131`), weights profile `default`, reference `pi-node` = 70 (C-) in every family. A score of 70 is the reference's; each halving of cost in a family is +10 points and each doubling -10. A letter is the school band of the rounded score (A 90, B 80, C 70, D 60, F below; + and - at the top and bottom 3 points). Run notes: 13.

### Pi-faithful entries (faithfulness 90 or more) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 | pi-node (Pi on Node) | **70 (C-)** PROVISIONAL | 100 | 2/9 (7 not run) | npm ci --ignore-scripts; 125.6 MB + node 202 MB; linux-x64 | 70-70 | 70-70, rank 1-1 |

### Faithfulness not measured (ranked apart until it is) — PROVISIONAL

| rank (range) | entry | Pi Harness Score | Pi-faithful | coverage | cost | interval | across weight profiles |
|---|---|---|---:|---|---|---|---|
| 1 (1-2) | blood-jan (pi-blood 0.1.14-alpha) | **100 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 17.3 MB; linux-x64 | 100-100 | 100-100, rank 1-2 |
| 1 (1-2) | bloodborne-053 (bloodborne 0.5.3) | **100 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 11.0 MB; linux-x64 | 100-100 | 100-100, rank 1-1 |
| 3 (3-5) | pig-096 (PiG 0.9.6) | **98 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 64.3 MB; linux-x64 | 92-98 | 96-99, rank 3-3 |
| 4 (3-5) | pig-095 (PiG 0.9.5) | **98 (A+)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 64.1 MB; linux-x64 | 98-98 | 96-99, rank 4-4 |
| 5 (3-5) | bolt-174 (Pi-Bolt 1.7.4) | **93 (A)** PROVISIONAL | not measured | 2/9 (7 not run) | release archive; 168.7 MB; linux-x64 | 93-99 | 87-98, rank 5-5 |

Entries whose 95% intervals overlap are tied in rank: a range in brackets is the best and worst rank the interval allows. If the rank changes across the four weight profiles (equal, cpu-heavy, memory-heavy, extension-heavy) the last column says so.

### Below the reference — PROVISIONAL

No entry scores below the reference in a family it covers.

*PROVISIONAL: Pi Harness Score method 1; recompute with `buffon grade --weights FILE` from report.json.*


## Summary by axis — PROVISIONAL

Counts of cells where the arm is measurably worse (loss), inconclusive, inside the A/A floor (no measurable difference) or measurably better (win) than the reference `pi-node`. A "cannot run" cell is never counted. Coverage is the cells the arm produced values for out of all cells in the report.

| arm | coverage | family | losses | inconclusive | no measurable difference | wins |
|---|---|---|---:|---:|---:|---:|
| blood-jan | 41/41 | longsession | 1 | 0 | 1 | 10 |
| blood-jan | 41/41 | overhead | 4 | 1 | 4 | 17 |
| bloodborne-053 | 41/41 | longsession | 3 | 0 | 1 | 8 |
| bloodborne-053 | 41/41 | overhead | 4 | 1 | 2 | 19 |
| bolt-174 | 41/41 | longsession | 3 | 0 | 1 | 8 |
| bolt-174 | 41/41 | overhead | 4 | 0 | 4 | 17 |
| pig-095 | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-095 | 41/41 | overhead | 0 | 0 | 4 | 22 |
| pig-096 | 41/41 | longsession | 0 | 0 | 1 | 11 |
| pig-096 | 41/41 | overhead | 0 | 0 | 3 | 23 |

## blood-jan against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 9,348 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 1 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 7,782 | 1.38 [1.38, 1.38] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 142,074 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 15,786 | 1.16 [1.16, 1.16] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |

### Inconclusive (outside the floor, interval includes 1) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/version | - | peak_mem_mib | memory | MiB | 2 | 101 | 1.5 | 0.0148 [0.0146, 0.015] | 1.3% | 1.4% | 2.0% / 0.0% | 2.46 / 0 | 0 / 0 | 0.5 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 31.2 | 18.2 | 0.584 [0.357, 0.688] | 74.1% | 15.9% | 12.0% / 41.6% | 2.56 / 13.8 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 16.8 | 19.0 | 1.13 [1.04, 1.22] | 22.7% | 12.9% | 25.3% / 41.1% | 1.34 / 9.31 | 2 / 0 | 0.639 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 675 | 129 | 0.192 [0.17, 0.214] | 38.3% | 4.6% | 5.4% / 17.9% | 16.3 / 35.8 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 118 | 24.0 | 0.203 [0.202, 0.215] | 6.3% | 1.0% | 1.6% / 3.5% | 1.94 / 1.5 | 0 / 9 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 123 | 25.6 | 0.207 [0.207, 0.209] | 0.8% | 0.8% | 0.9% / 1.4% | 1.88 / 0.229 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 567 | 33.8 | 0.0596 [0.0559, 0.0656] | 17.7% | 5.4% | 6.6% / 16.8% | 15.6 / 7.27 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 397 | 29.0 | 0.073 [0.0668, 0.0803] | 21.7% | 6.4% | 8.1% / 18.3% | 8.37 / 6.59 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 115 | 18.9 | 0.164 [0.163, 0.165] | 0.9% | 0.7% | 0.8% / 1.0% | 1.53 / 0.299 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,217 | 0.999 [0.999, 0.999] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 90.6 | 12.1 | 0.134 [0.129, 0.142] | 18.6% | 2.8% | 5.0% / 19.1% | 5.75 / 2.22 | 0 / 6 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 80.4 | 15.4 | 0.191 [0.182, 0.236] | 20.9% | 5.3% | 5.2% / 25.4% | 5.59 / 4.92 | 0 / 5 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 646 | 74.1 | 0.115 [0.101, 0.133] | 24.5% | 3.7% | 5.0% / 21.6% | 18.8 / 25.2 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 610 | 22.1 | 0.0362 [0.033, 0.0401] | 18.6% | 3.8% | 5.2% / 24.5% | 19.9 / 6.62 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 439 | 16.3 | 0.0372 [0.0336, 0.0427] | 21.0% | 3.7% | 5.1% / 24.6% | 13.2 / 4.29 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 112 | 15.0 | 0.134 [0.133, 0.135] | 0.9% | 1.0% | 1.2% / 4.7% | 1.8 / 0 | 0 / 6 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 113 | 5.21 | 0.0462 [0.0395, 0.0474] | 33.7% | 0.9% | 1.1% / 64.1% | 1.46 / 1.75 | 0 / 5 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 473 | 34.2 | 0.0721 [0.0645, 0.0832] | 26.3% | 3.6% | 4.9% / 23.6% | 19.1 / 12.4 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 790 | 92.6 | 0.117 [0.0982, 0.133] | 22.2% | 4.6% | 4.7% / 27.0% | 21.2 / 28.6 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 611 | 23.1 | 0.0378 [0.0321, 0.0427] | 36.6% | 3.9% | 5.4% / 27.3% | 23.7 / 7.29 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 440 | 17.2 | 0.039 [0.0339, 0.045] | 36.2% | 4.9% | 7.1% / 32.3% | 9.91 / 6.32 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 129 | 16.5 | 0.128 [0.115, 0.13] | 10.0% | 1.8% | 2.5% / 4.8% | 5.06 / 1.5 | 0 / 10 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 134 | 17.6 | 0.132 [0.131, 0.132] | 1.2% | 1.0% | 1.2% / 1.0% | 2.47 / 0.166 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 16.9 | 1.53 | 0.0908 [0.0846, 0.0936] | 6.2% | 4.9% | 5.6% / 12.6% | 1.31 / 0.133 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 7.43 | 1.72 | 0.231 [0.216, 0.247] | 8.0% | 8.2% | 9.8% / 12.5% | 0.926 / 0.253 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 548 | 58.3 | 0.106 [0.0964, 0.118] | 14.7% | 5.6% | 6.7% / 17.4% | 9.69 / 13.5 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 425 | 50.2 | 0.118 [0.106, 0.142] | 26.3% | 4.7% | 8.1% / 35.2% | 19.3 / 18.1 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 4.4 | 0.0417 [0.0369, 0.0493] | 35.3% | 0.9% | 1.1% / 20.2% | 1.7 / 1.57 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 316 | 19.5 | 0.0618 [0.0475, 0.0676] | 48.7% | 4.9% | 9.7% / 37.4% | 17.6 / 7.16 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bloodborne-053 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 11,405 | 2.03 [2.03, 2.03] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 11,831 | 1.75 [1.75, 1.75] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 174,591 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 19,399 | 1.43 [1.43, 1.43] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 595,325 | 1.01 [1.01, 1.01] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### Inconclusive (outside the floor, interval includes 1) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/version | - | peak_rss_mib | memory | MiB | 2 | 105 | 3.71 | 0.0352 [0.0333, 0.0371] | 1.3% | 0.9% | 1.1% / 6.4% | 1.7 / 0.168 | 0 / 0 | 0.5 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 675 | 81.8 | 0.121 [0.114, 0.128] | 19.6% | 4.6% | 5.4% / 14.8% | 16.3 / 13.2 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 118 | 18.0 | 0.152 [0.147, 0.154] | 9.1% | 1.0% | 1.6% / 7.6% | 1.94 / 1.88 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 123 | 20.9 | 0.17 [0.169, 0.171] | 0.8% | 0.8% | 0.9% / 0.5% | 1.88 / 0.153 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 567 | 20.5 | 0.0361 [0.03, 0.0377] | 20.9% | 5.4% | 6.6% / 22.0% | 15.6 / 5.23 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 397 | 15.6 | 0.0393 [0.0334, 0.0433] | 28.5% | 6.4% | 8.1% / 24.5% | 8.37 / 4.24 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 115 | 16.0 | 0.14 [0.139, 0.141] | 0.9% | 0.7% | 0.8% / 0.7% | 1.53 / 0.146 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 90.6 | 6.87 | 0.0758 [0.0697, 0.0852] | 12.7% | 2.8% | 5.0% / 26.8% | 5.75 / 1.63 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 80.4 | 13.3 | 0.166 [0.146, 0.21] | 40.4% | 5.3% | 5.2% / 37.0% | 5.59 / 6.1 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 646 | 21.5 | 0.0333 [0.0296, 0.0358] | 19.5% | 3.7% | 5.0% / 42.0% | 18.8 / 6.08 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 610 | 18.0 | 0.0295 [0.0261, 0.0326] | 17.9% | 3.8% | 5.2% / 17.7% | 19.9 / 5.7 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 439 | 14.1 | 0.032 [0.028, 0.036] | 23.0% | 3.7% | 5.1% / 18.6% | 13.2 / 4.32 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 112 | 10.5 | 0.0935 [0.0931, 0.0942] | 0.9% | 1.0% | 1.2% / 0.0% | 1.8 / 0 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 113 | 4.51 | 0.0399 [0.0389, 0.0574] | 38.5% | 0.9% | 1.1% / 25.5% | 1.46 / 2.33 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 31.2 | 6.02 | 0.193 [0.186, 0.205] | 5.5% | 15.9% | 12.0% / 46.9% | 2.56 / 1.09 | 1 / 6 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 473 | 21.8 | 0.0461 [0.0417, 0.0499] | 18.8% | 3.6% | 4.9% / 19.8% | 19.1 / 5.26 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 790 | 30.3 | 0.0384 [0.0348, 0.0436] | 30.6% | 4.6% | 4.7% / 38.3% | 21.2 / 8.97 | 2 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 611 | 16.6 | 0.0272 [0.0242, 0.0307] | 22.2% | 3.9% | 5.4% / 20.8% | 23.7 / 5.43 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 440 | 13.1 | 0.0297 [0.0257, 0.0329] | 21.4% | 4.9% | 7.1% / 25.2% | 9.91 / 4.95 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 129 | 12.0 | 0.093 [0.0918, 0.0945] | 2.0% | 1.8% | 2.5% / 5.1% | 5.06 / 0 | 0 / 5 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 134 | 14.9 | 0.111 [0.109, 0.112] | 1.6% | 1.0% | 1.2% / 1.1% | 2.47 / 0.265 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 16.8 | 8.67 | 0.517 [0.477, 0.601] | 25.1% | 12.9% | 25.3% / 42.9% | 1.34 / 2.92 | 2 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 16.9 | 0.82 | 0.0486 [0.046, 0.0507] | 10.2% | 4.9% | 5.6% / 12.9% | 1.31 / 0.0624 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 7.43 | 5.21 | 0.701 [0.654, 0.738] | 8.0% | 8.2% | 9.8% / 5.4% | 0.926 / 0.315 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 548 | 89.0 | 0.162 [0.158, 0.169] | 11.5% | 5.6% | 6.7% / 7.6% | 9.69 / 9.47 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 425 | 3.42 | 0.00806 [0.00612, 0.0104] | 48.0% | 4.7% | 8.1% / 27.6% | 19.3 / 2.03 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 7 | 99.5 | 1.5 | 0.0151 [0.0148, 0.0152] | 1.3% | 1.4% | 2.0% / 0.0% | 2.46 / 0 | 0 / 0 | 0.0312 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 316 | 1.66 | 0.00527 [0.0051, 0.00578] | 7.7% | 4.9% | 9.7% / 24.1% | 17.6 / 0.214 | 2 / 4 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## bolt-174 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 7,676 | 1.36 [1.36, 1.36] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 8,741 | 1.29 [1.29, 1.29] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 4 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 140,778 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 15,642 | 1.15 [1.15, 1.15] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 591,596 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 113 | 36.3 | 0.321 [0.0573, 0.329] | 478.3% | 0.9% | 1.1% / 59.7% | 1.46 / 31.7 | 0 / 8 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 16.8 | 13.0 | 0.776 [0.716, 0.875] | 60.4% | 12.9% | 25.3% / 25.3% | 1.34 / 2.8 | 2 / 1 | 0.0032 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 675 | 88.7 | 0.131 [0.126, 0.134] | 8.6% | 4.6% | 5.4% / 10.3% | 16.3 / 6.43 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 118 | 40.5 | 0.343 [0.342, 0.347] | 1.3% | 1.0% | 1.6% / 1.5% | 1.94 / 0 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 123 | 43.4 | 0.352 [0.35, 0.355] | 0.8% | 0.8% | 0.9% / 0.4% | 1.88 / 0.217 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 567 | 31.7 | 0.0559 [0.053, 0.0587] | 10.5% | 5.4% | 6.6% / 20.6% | 15.6 / 3.96 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 397 | 26.3 | 0.0662 [0.0626, 0.0696] | 12.7% | 6.4% | 8.1% / 20.4% | 8.37 / 4.52 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 115 | 37.8 | 0.329 [0.328, 0.331] | 0.9% | 0.7% | 0.8% / 0.4% | 1.53 / 0.157 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 90.6 | 9.91 | 0.109 [0.105, 0.115] | 9.9% | 2.8% | 5.0% / 8.9% | 5.75 / 0.948 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 80.4 | 13.0 | 0.162 [0.155, 0.169] | 9.6% | 5.3% | 5.2% / 5.6% | 5.59 / 0.982 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 646 | 71.5 | 0.111 [0.106, 0.115] | 10.7% | 3.7% | 5.0% / 10.8% | 18.8 / 8.32 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 610 | 31.7 | 0.052 [0.0499, 0.0557] | 17.8% | 3.8% | 5.2% / 12.2% | 19.9 / 4.12 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 439 | 28.3 | 0.0644 [0.0587, 0.0693] | 22.1% | 3.7% | 5.1% / 12.4% | 13.2 / 4.93 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 112 | 34.5 | 0.307 [0.306, 0.321] | 4.3% | 1.0% | 1.2% / 2.1% | 1.8 / 1.5 | 0 / 9 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 31.2 | 11.9 | 0.381 [0.37, 0.428] | 110.8% | 15.9% | 12.0% / 39.9% | 2.56 / 2.81 | 1 / 6 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 473 | 43.0 | 0.0909 [0.0848, 0.0942] | 19.2% | 3.6% | 4.9% / 14.3% | 19.1 / 6.58 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 790 | 83.7 | 0.106 [0.104, 0.112] | 10.0% | 4.6% | 4.7% / 10.1% | 21.2 / 8.14 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 611 | 30.1 | 0.0493 [0.0476, 0.0552] | 16.6% | 3.9% | 5.4% / 12.8% | 23.7 / 6.5 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 440 | 27.0 | 0.0613 [0.0576, 0.0707] | 22.6% | 4.9% | 7.1% / 12.8% | 9.91 / 6.08 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 129 | 37.5 | 0.291 [0.287, 0.295] | 2.0% | 1.8% | 2.5% / 2.6% | 5.06 / 0 | 0 / 7 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 134 | 38.0 | 0.284 [0.281, 0.29] | 2.9% | 1.0% | 1.2% / 4.2% | 2.47 / 1.26 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 16.9 | 1.14 | 0.0675 [0.0614, 0.0742] | 17.5% | 4.9% | 5.6% / 25.8% | 1.31 / 0.226 | 0 / 2 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 7.43 | 1.91 | 0.257 [0.209, 0.313] | 41.3% | 8.2% | 9.8% / 31.3% | 0.926 / 0.904 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 548 | 66.6 | 0.121 [0.118, 0.128] | 7.3% | 5.6% | 6.7% / 12.6% | 9.69 / 7.8 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 425 | 11.3 | 0.0265 [0.0241, 0.0309] | 32.1% | 4.7% | 8.1% / 17.1% | 19.3 / 3.36 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 4.42 | 0.0419 [0.0286, 0.0567] | 97.1% | 0.9% | 1.1% / 70.3% | 1.7 / 3.09 | 0 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 316 | 8.73 | 0.0276 [0.0258, 0.0328] | 29.1% | 4.9% | 9.7% / 17.5% | 17.6 / 2.54 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-095 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 31.2 | 12.6 | 0.404 [0.379, 0.623] | 582.8% | 15.9% | 12.0% / 69.8% | 2.56 / 7.78 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 16.8 | 12.6 | 0.75 [0.686, 1.14] | 265.0% | 12.9% | 25.3% / 53.3% | 1.34 / 9.26 | 2 / 0 | 0.0065 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 675 | 104 | 0.154 [0.145, 0.174] | 21.7% | 4.6% | 5.4% / 26.9% | 16.3 / 37.6 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 118 | 45.0 | 0.381 [0.38, 0.397] | 3.3% | 1.0% | 1.6% / 3.2% | 1.94 / 1.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 123 | 50.8 | 0.412 [0.411, 0.416] | 0.8% | 0.8% | 0.9% / 0.3% | 1.88 / 0.239 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 567 | 58.0 | 0.102 [0.0958, 0.107] | 11.9% | 5.4% | 6.6% / 12.3% | 15.6 / 8.14 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 397 | 59.1 | 0.149 [0.137, 0.164] | 21.9% | 6.4% | 8.1% / 15.0% | 8.37 / 11.9 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 115 | 46.6 | 0.405 [0.404, 0.408] | 0.9% | 0.7% | 0.8% / 0.4% | 1.53 / 0.253 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,431 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,431 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 6,629 | 0.981 [0.981, 0.981] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 2 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 90.6 | 12.7 | 0.14 [0.115, 0.173] | 26.4% | 2.8% | 5.0% / 28.1% | 5.75 / 6.66 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 80.4 | 18.9 | 0.235 [0.2, 0.267] | 27.6% | 5.3% | 5.2% / 24.9% | 5.59 / 6.95 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 646 | 66.6 | 0.103 [0.0925, 0.113] | 111.8% | 3.7% | 5.0% / 52.8% | 18.8 / 26.6 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 610 | 27.6 | 0.0453 [0.0384, 0.0477] | 19.2% | 3.8% | 5.2% / 33.5% | 19.9 / 6.64 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 439 | 23.2 | 0.0528 [0.0476, 0.0557] | 15.3% | 3.7% | 5.1% / 51.8% | 13.2 / 5.11 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 112 | 36.0 | 0.321 [0.307, 0.323] | 4.3% | 1.0% | 1.2% / 2.6% | 1.8 / 1.5 | 0 / 11 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 113 | 5.85 | 0.0519 [0.0402, 0.0674] | 48.1% | 0.9% | 1.1% / 113.6% | 1.46 / 12.9 | 0 / 6 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 5,505 | 0.977 [0.977, 0.977] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 5,505 | 0.977 [0.977, 0.977] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 473 | 38.6 | 0.0815 [0.0743, 0.0957] | 44.5% | 3.6% | 4.9% / 56.3% | 19.1 / 12.8 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 790 | 79.9 | 0.101 [0.0843, 0.112] | 61.4% | 4.6% | 4.7% / 22.0% | 21.2 / 29.5 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 611 | 27.8 | 0.0454 [0.0409, 0.0515] | 32.5% | 3.9% | 5.4% / 23.3% | 23.7 / 9.95 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 440 | 22.1 | 0.0502 [0.0467, 0.0587] | 24.2% | 4.9% | 7.1% / 23.4% | 9.91 / 9.98 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 129 | 37.5 | 0.291 [0.277, 0.295] | 8.3% | 1.8% | 2.5% / 4.4% | 5.06 / 1.88 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 134 | 41.2 | 0.308 [0.305, 0.312] | 2.2% | 1.0% | 1.2% / 2.1% | 2.47 / 1.07 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 121,311 | 0.992 [0.992, 0.992] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 13,479 | 0.992 [0.992, 0.992] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 16.9 | 1.57 | 0.0933 [0.0876, 0.0966] | 6.0% | 4.9% | 5.6% / 13.3% | 1.31 / 0.179 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 7.43 | 1.92 | 0.259 [0.231, 0.291] | 23.5% | 8.2% | 9.8% / 25.8% | 0.926 / 0.565 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 548 | 64.8 | 0.118 [0.112, 0.129] | 14.5% | 5.6% | 6.7% / 13.2% | 9.69 / 12.8 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 425 | 47.8 | 0.113 [0.107, 0.12] | 10.9% | 4.7% | 8.1% / 10.8% | 19.3 / 6.49 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 16 | 99.7 | 1.5 | 0.015 [0.0149, 0.0152] | 1.3% | 1.4% | 2.0% / 44.4% | 2.46 / 0 | 0 / 1 | 0.000122 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 5.57 | 0.0528 [0.0316, 0.0557] | 54.6% | 0.9% | 1.1% / 44.5% | 1.7 / 2.95 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 316 | 18.5 | 0.0586 [0.0547, 0.0664] | 21.8% | 4.9% | 9.7% / 42.8% | 17.6 / 4.45 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## pig-096 against pi-node — PROVISIONAL

### Losses (measurably worse than the reference) — PROVISIONAL

None.

### No measurable difference (inside the A/A floor) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#requests` |
| overhead/print | chat | requests | wire | count | 24 | 1 | 1 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#requests` |
| overhead/print-tools | chat | requests | wire | count | 24 | 9 | 9 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 1 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#requests` |
| overhead/print-tools | chat | teardown_ms | wall | ms | 24 | 16.8 | 12.2 | 0.727 [0.303, 0.762] | 137.9% | 12.9% | 25.3% / 68.9% | 1.34 / 9.31 | 2 / 0 | 0.0032 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#teardown_ms` |

### Wins (measurably better than the reference) — PROVISIONAL

| workload | api | metric | kind | unit | n | reference median | arm median | ratio [95% CI] | A/A floor | MDE | CV ref / arm | IQR ref / arm | outliers ref / arm | p (Holm) | equivalent (TOST) | note | cell |
|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|---|
| longsession/resume-n | chat | cpu_ms | CPU | ms of CPU time | 24 | 675 | 106 | 0.157 [0.138, 0.184] | 36.9% | 4.6% | 5.4% / 26.1% | 16.3 / 40.6 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#cpu_ms` |
| longsession/resume-n | chat | peak_mem_mib | memory | MiB | 24 | 118 | 46.5 | 0.394 [0.385, 0.398] | 3.3% | 1.0% | 1.6% / 2.4% | 1.94 / 1.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_mem_mib` |
| longsession/resume-n | chat | peak_rss_mib | memory | MiB | 24 | 123 | 51.0 | 0.414 [0.412, 0.417] | 0.8% | 0.8% | 0.9% / 0.3% | 1.88 / 0.208 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#peak_rss_mib` |
| longsession/resume-n | chat | ready_cpu_ms | CPU | ms of CPU time | 24 | 567 | 56.3 | 0.0992 [0.0948, 0.106] | 11.8% | 5.4% | 6.6% / 14.2% | 15.6 / 8.27 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_cpu_ms` |
| longsession/resume-n | chat | ready_ms | wall | ms | 24 | 397 | 48.6 | 0.122 [0.112, 0.129] | 13.1% | 6.4% | 8.1% / 15.1% | 8.37 / 8.67 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_ms` |
| longsession/resume-n | chat | ready_rss_mib | memory | MiB | 24 | 115 | 46.5 | 0.404 [0.403, 0.407] | 0.9% | 0.7% | 0.8% / 0.3% | 1.53 / 0.131 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#ready_rss_mib` |
| longsession/resume-n | chat | request_bytes | wire | bytes | 24 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes` |
| longsession/resume-n | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 589,552 | 589,522 | 1 [1, 1] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#request_bytes_per_turn` |
| longsession/resume-n | chat | session_growth_bytes | size | bytes | 24 | 6,758 | 6,728 | 0.996 [0.996, 0.996] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#session_growth_bytes` |
| longsession/resume-n | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 90.6 | 10.1 | 0.112 [0.104, 0.115] | 11.3% | 2.8% | 5.0% / 9.7% | 5.75 / 1.33 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_cpu_ms` |
| longsession/resume-n | chat | turn_wall_ms | wall | ms | 24 | 80.4 | 33.6 | 0.418 [0.395, 0.449] | 16.1% | 5.3% | 5.2% / 11.8% | 5.59 / 4.36 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::longsession/resume-n@openai-completions#turn_wall_ms` |
| overhead/print | chat | cpu_ms | CPU | ms of CPU time | 24 | 646 | 62.7 | 0.097 [0.0742, 0.114] | 39.5% | 3.7% | 5.0% / 37.0% | 18.8 / 39.5 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#cpu_ms` |
| overhead/print | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 610 | 28.8 | 0.0472 [0.0427, 0.0518] | 20.3% | 3.8% | 5.2% / 32.1% | 19.9 / 6.23 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_cpu_ms` |
| overhead/print | chat | first_request_ms | wall | ms | 24 | 439 | 23.9 | 0.0546 [0.0486, 0.0603] | 18.6% | 3.7% | 5.1% / 37.6% | 13.2 / 5.82 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#first_request_ms` |
| overhead/print | chat | peak_mem_mib | memory | MiB | 24 | 112 | 36.0 | 0.321 [0.319, 0.326] | 4.3% | 1.0% | 1.2% / 3.0% | 1.8 / 1.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_mem_mib` |
| overhead/print | chat | peak_rss_mib | memory | MiB | 24 | 113 | 5.82 | 0.0516 [0.031, 0.308] | 484.5% | 0.9% | 1.1% / 104.2% | 1.46 / 33.4 | 0 / 8 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#peak_rss_mib` |
| overhead/print | chat | request_bytes | wire | bytes | 24 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes` |
| overhead/print | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 5,632 | 5,596 | 0.994 [0.994, 0.994] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#request_bytes_per_turn` |
| overhead/print | chat | teardown_ms | wall | ms | 24 | 31.2 | 12.2 | 0.391 [0.286, 0.621] | 87.0% | 15.9% | 12.0% / 63.6% | 2.56 / 14.2 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#teardown_ms` |
| overhead/print | chat | wall_ms | wall | ms | 24 | 473 | 38.9 | 0.0823 [0.0689, 0.0951] | 34.4% | 3.6% | 4.9% / 40.7% | 19.1 / 13.4 | 1 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print@openai-completions#wall_ms` |
| overhead/print-tools | chat | cpu_ms | CPU | ms of CPU time | 24 | 790 | 76.4 | 0.0967 [0.0771, 0.114] | 38.5% | 4.6% | 4.7% / 31.1% | 21.2 / 38.7 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#cpu_ms` |
| overhead/print-tools | chat | first_request_cpu_ms | CPU | ms of CPU time | 24 | 611 | 30.2 | 0.0494 [0.0453, 0.0567] | 28.0% | 3.9% | 5.4% / 18.6% | 23.7 / 8.42 | 1 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_cpu_ms` |
| overhead/print-tools | chat | first_request_ms | wall | ms | 24 | 440 | 24.4 | 0.0555 [0.0518, 0.0676] | 32.5% | 4.9% | 7.1% / 19.8% | 9.91 / 8.11 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#first_request_ms` |
| overhead/print-tools | chat | peak_mem_mib | memory | MiB | 24 | 129 | 38.2 | 0.297 [0.288, 0.307] | 4.0% | 1.8% | 2.5% / 2.6% | 5.06 / 1.5 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_mem_mib` |
| overhead/print-tools | chat | peak_rss_mib | memory | MiB | 24 | 134 | 41.3 | 0.309 [0.306, 0.314] | 1.7% | 1.0% | 1.2% / 2.5% | 2.47 / 1.39 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#peak_rss_mib` |
| overhead/print-tools | chat | request_bytes | wire | bytes | 24 | 122,346 | 122,130 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | n/a |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes` |
| overhead/print-tools | chat | request_bytes_per_turn | wire | bytes per turn | 24 | 13,594 | 13,570 | 0.998 [0.998, 0.998] | 0.0% | 0.0% | 0.0% / 0.0% | 0 / 0 | 0 / 0 | 0.00025 | no exact |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#request_bytes_per_turn` |
| overhead/print-tools | chat | turn_cpu_ms | CPU | ms of CPU time | 24 | 16.9 | 1.54 | 0.0912 [0.0839, 0.0985] | 9.6% | 4.9% | 5.6% / 12.0% | 1.31 / 0.231 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_cpu_ms` |
| overhead/print-tools | chat | turn_gap_ms | wall | ms | 24 | 7.43 | 1.9 | 0.255 [0.221, 0.299] | 31.2% | 8.2% | 9.8% / 29.1% | 0.926 / 0.842 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#turn_gap_ms` |
| overhead/print-tools | chat | wall_ms | wall | ms | 24 | 548 | 68.3 | 0.125 [0.11, 0.132] | 11.4% | 5.6% | 6.7% / 17.0% | 9.69 / 15.7 | 2 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/print-tools@openai-completions#wall_ms` |
| overhead/version | - | cpu_ms | CPU | ms of CPU time | 24 | 425 | 48.9 | 0.115 [0.111, 0.119] | 11.3% | 4.7% | 8.1% / 30.9% | 19.3 / 4.44 | 2 / 3 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#cpu_ms` |
| overhead/version | - | peak_mem_mib | memory | MiB | 13 | 101 | 1.5 | 0.0149 [0.0148, 0.0151] | 1.3% | 1.4% | 2.0% / 48.1% | 2.46 / 0 | 0 / 1 | 0.000732 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_mem_mib` |
| overhead/version | - | peak_rss_mib | memory | MiB | 24 | 105 | 3.93 | 0.0373 [0.0273, 0.047] | 97.9% | 0.9% | 1.1% / 35.9% | 1.7 / 2.52 | 0 / 0 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#peak_rss_mib` |
| overhead/version | - | wall_ms | wall | ms | 24 | 316 | 19.2 | 0.0609 [0.0585, 0.068] | 21.8% | 4.9% | 9.7% / 26.2% | 17.6 / 4.39 | 2 / 1 | 0.00025 | no ±5.0% |  | `2027-01-01-linux-x64-overhead::overhead/version@-#wall_ms` |

## A/A noise floor — PROVISIONAL

Each arm's A/A copy `<id>-b` is the same executable run in the same rounds. The floor of a cell is the largest deviation from 1 the copy's ratio-of-medians interval allows; a difference between arms smaller than the floor is reported as no measurable difference. The table gives, per arm and workload, the median and the maximum floor over the scored metrics, and the reference's minimum detectable effect at 80% power.

| arm | workload | api | cells | median floor | max floor | worst metric |
|---|---|---|---:|---:|---:|---|
| blood-jan | longsession/resume-n | chat | 12 | 6.3% | 38.3% | cpu_ms |
| blood-jan | overhead/print | chat | 10 | 21.0% | 74.1% | teardown_ms |
| blood-jan | overhead/print-tools | chat | 12 | 10.0% | 36.6% | first_request_cpu_ms |
| blood-jan | overhead/version | - | 3 | 35.3% | 48.7% | wall_ms |
| bloodborne-053 | longsession/resume-n | chat | 12 | 9.1% | 40.4% | turn_wall_ms |
| bloodborne-053 | overhead/print | chat | 10 | 17.9% | 38.5% | peak_rss_mib |
| bloodborne-053 | overhead/print-tools | chat | 12 | 10.2% | 30.6% | cpu_ms |
| bloodborne-053 | overhead/version | - | 2 | 48.0% | 48.0% | cpu_ms |
| bolt-174 | longsession/resume-n | chat | 12 | 0.3% | 12.7% | ready_ms |
| bolt-174 | overhead/print | chat | 10 | 17.8% | 478.3% | peak_rss_mib |
| bolt-174 | overhead/print-tools | chat | 12 | 10.0% | 60.4% | teardown_ms |
| bolt-174 | overhead/version | - | 3 | 32.1% | 97.1% | peak_rss_mib |
| pi-node | longsession/resume-n | chat | 12 | 1.2% | 6.6% | turn_wall_ms |
| pi-node | overhead/print | chat | 10 | 2.3% | 5.5% | teardown_ms |
| pi-node | overhead/print-tools | chat | 12 | 2.0% | 8.0% | turn_gap_ms |
| pi-node | overhead/version | - | 4 | 2.9% | 3.3% | wall_ms |
| pig-095 | longsession/resume-n | chat | 12 | 3.3% | 27.6% | turn_wall_ms |
| pig-095 | overhead/print | chat | 10 | 19.2% | 582.8% | teardown_ms |
| pig-095 | overhead/print-tools | chat | 12 | 14.5% | 265.0% | teardown_ms |
| pig-095 | overhead/version | - | 4 | 21.8% | 54.6% | peak_rss_mib |
| pig-096 | longsession/resume-n | chat | 12 | 3.3% | 36.9% | cpu_ms |
| pig-096 | overhead/print | chat | 10 | 20.3% | 484.5% | peak_rss_mib |
| pig-096 | overhead/print-tools | chat | 12 | 11.4% | 137.9% | teardown_ms |
| pig-096 | overhead/version | - | 4 | 21.8% | 97.9% | peak_rss_mib |

Minimum detectable effect of the reference's A/A pair over all cells: median 2.8%, worst 15.9%. A difference smaller than the cell's MDE cannot be seen in this run.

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
| cpu_ms | 4 | 5.1% | 24.5% | 21.9% | 111.8% | 23.4% | 56.2% | 32 / 1152 | 7.3% |
| first_request_cpu_ms | 2 | 2.3% | 10.0% | 18.9% | 36.6% | 18.8% | 40.0% | 7 / 576 | 3.5% |
| first_request_ms | 2 | 4.3% | 10.7% | 21.7% | 36.2% | 21.2% | 53.5% | 11 / 576 | 4.4% |
| peak_mem_mib | 4 | 0.0% | 4.5% | 2.0% | 10.0% | 2.6% | 48.1% | 74 / 987 | 0.0% |
| peak_rss_mib | 4 | 0.4% | 80.0% | 1.7% | 484.5% | 2.3% | 119.2% | 56 / 1105 | 1.3% |
| ready_cpu_ms | 1 | 3.4% | 7.5% | 11.8% | 20.9% | 14.0% | 22.0% | 6 / 288 | 5.6% |
| ready_ms | 1 | 3.4% | 10.0% | 17.4% | 28.5% | 15.1% | 24.5% | 6 / 288 | 2.6% |
| ready_rss_mib | 1 | 0.2% | 0.4% | 0.6% | 0.9% | 0.6% | 1.2% | 2 / 288 | 0.3% |
| request_bytes | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| request_bytes_per_turn | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| requests | 3 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0 / 864 | 0.0% |
| session_growth_bytes | 1 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 20 / 288 | 0.0% |
| side_requests | 3 | n/a | n/a | n/a | n/a | n/a | n/a | 0 / 864 | n/a |
| teardown_ms | 2 | 4.4% | 54.4% | 67.2% | 582.8% | 41.6% | 84.8% | 30 / 576 | 11.0% |
| turn_cpu_ms | 2 | 2.7% | 6.1% | 10.0% | 26.4% | 12.8% | 28.6% | 23 / 576 | 2.9% |
| turn_gap_ms | 1 | 2.6% | 6.9% | 15.7% | 41.3% | 17.6% | 31.3% | 0 / 288 | 7.0% |
| turn_wall_ms | 1 | 2.7% | 9.2% | 18.5% | 40.4% | 19.5% | 49.6% | 10 / 288 | 8.9% |
| wall_ms | 3 | 3.1% | 20.2% | 16.7% | 48.7% | 19.7% | 56.3% | 23 / 864 | 4.9% |

A/A gap: the copy's median against the arm's, per cell. A/A floor: the largest deviation from 1 the copy's ratio interval allows (METHODOLOGY section 6). CV: the standard deviation of an arm's rounds over their mean. Outliers: a measured value is an outlier when |x - median| > 5 x 1.4826 x MAD of its arm's values in that cell (needs 4 values; with MAD 0, any different value). Outliers are counted, never removed. Drift: the Theil-Sen trend of an arm's rounds times the rounds spanned, as a share of its median.

### Run 1

- Samples: 1152 measured (1152 ok, 0 failed), 48 warm-up; telemetry on 1152 of 1152 ok samples. Sources read: cgroup_throttle, cpufreq, loadavg, meminfo, pressure, proc_stat, schedstat, vmstat.
- Calibration: CV 7.5% of cpu_ms on pi-node (gate 5.0%), FAILED or not run.
- CFS throttling: 0 samples, 0 us in all; the session's cgroup lost 0 us over the whole run.
- Quiet-host gate: 1025 passed at once, 127 waited (longest 26.8 s, 268.8 s in all), 0 gave up.
- Steal: 0.000% of the pinned CPUs' capacity. Foreign CPU on the pinned CPUs: p95 18.1% of the sample's CPU time. Clock: largest deviation 61.9% from the median 1397 MHz. iowait is recorded in every sample and never gated.
- Failed samples: 0 arm, 0 infrastructure (the arm is not charged for those); 0 ladder stops (a swarm rung that hit the kernel's limit: a result, not a failure). CPU quota on the arm cgroup or an ancestor: none.
- Flagged samples: 1133 of 1152 (foreign_busy 96, clock_moved 1131, gate_waited 127, swap 2).
- Telemetry cost: the collector's thread used 11.55 ms median per sample (worst 43.49 ms), on the runner's CPUs, outside the pinned set.
- Host load before / after: 34.2 / 14.7; pinned CPUs busy over the run: mean 15.4%, max 44.4%.

Flagged samples (kept in the statistics unless the report is made with `--drop-flagged`; the first 25 of 1133):

| arm | workload | api | round | flags |
|---|---|---|---:|---|
| pig-096-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-096 | overhead/print | openai-completions | 1 | clock_moved |
| pig-095-b | overhead/print | openai-completions | 1 | clock_moved |
| pig-095 | overhead/print | openai-completions | 1 | clock_moved, gate_waited |
| bolt-174-b | overhead/print | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan-b | overhead/print | openai-completions | 1 | clock_moved |
| blood-jan | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053-b | overhead/print | openai-completions | 1 | clock_moved |
| bloodborne-053 | overhead/print | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print | openai-completions | 1 | foreign_busy, clock_moved |
| pi-node | overhead/print | openai-completions | 1 | clock_moved |
| pig-095-b | overhead/print-tools | openai-completions | 1 | foreign_busy, clock_moved |
| pig-095 | overhead/print-tools | openai-completions | 1 | clock_moved, gate_waited |
| bolt-174-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| bolt-174 | overhead/print-tools | openai-completions | 1 | clock_moved |
| blood-jan-b | overhead/print-tools | openai-completions | 1 | clock_moved |
| blood-jan | overhead/print-tools | openai-completions | 1 | foreign_busy, clock_moved |
| bloodborne-053-b | overhead/print-tools | openai-completions | 1 | foreign_busy, clock_moved, gate_waited |
| bloodborne-053 | overhead/print-tools | openai-completions | 1 | clock_moved |
| pi-node-b | overhead/print-tools | openai-completions | 1 | foreign_busy, clock_moved |
| pi-node | overhead/print-tools | openai-completions | 1 | clock_moved |
| pig-096-b | overhead/print-tools | openai-completions | 1 | clock_moved, gate_waited |
| pig-096 | overhead/print-tools | openai-completions | 1 | clock_moved, gate_waited |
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

Pins of the arms exactly as the run recorded them (arms.lock sha256 `df95a4a1c284e17eed087bab984c3e6cbf6b139e627ee8bd1b056d53954b3d24`). A third party who checks out the runner commit gets the same pins, and `buffon rerun` repeats a cell with them.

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
| idle_before | {"52": 0.0508, "53": 0.094, "54": 0.057, "55": 0.0471, "148": 0.061, "149": 0.0673, "150": 0.0537, "151": 0.0503} |
| idle_after | {"52": 0.0673, "53": 0.0608, "54": 0.0774, "55": 0.0535, "148": 0.0508, "149": 0.0746, "150": 0.0608, "151": 0.0644} |
| load_before | [34.19189453125, 24.68115234375, 20.9619140625] |
| load_after | [14.71826171875, 18.57177734375, 19.89013671875] |
| throttled_usec | 0 |
| cpumon | {"samples": 873, "pinned_busy_mean": 0.15373208173782027, "pinned_busy_max": 0.4442467205904264, "host_busy_mean": 0.10193296680357865} |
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
- **pi-node**: `HOME=<work>/pi-node-a-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-bg8lk4hx/arms/pi-node-a/node-compile-cache`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-a-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-a-version-openai/home/.local/state`
- **pi-node-b**: `HOME=<work>/pi-node-b-version-openai/home`, `NODE_COMPILE_CACHE=/bench/work/buffon-bg8lk4hx/arms/pi-node-b/node-compile-cache`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PI_CODING_AGENT_DIR=<work>/pi-node-b-version-openai/home/.agent`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pi-node-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pi-node-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pi-node-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pi-node-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pi-node-b-version-openai/home/.local/state`
- **pig-095**: `HOME=<work>/pig-095-a-version-openai/home`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-095-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-a-version-openai/home/.local/state`
- **pig-095-b**: `HOME=<work>/pig-095-b-version-openai/home`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-095-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-095-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-095-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-095-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-095-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-095-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-095-b-version-openai/home/.local/state`
- **pig-096**: `HOME=<work>/pig-096-a-version-openai/home`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-a-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-a-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-a-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-a-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-a-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-a-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-a-version-openai/home/.local/state`
- **pig-096-b**: `HOME=<work>/pig-096-b-version-openai/home`, `PATH=/bench/work/buffon-bg8lk4hx/runtimes/node/node-v24.22.2-linux-x64/bin:/usr/bin:/bin`, `PIG_CODING_AGENT_DIR=<work>/pig-096-b-version-openai/home/.agent`, `PIG_HOME=<work>/pig-096-b-version-openai/disk/pig`, `PIG_OFFLINE=1`, `PI_OFFLINE=1`, `PI_SKIP_VERSION_CHECK=1`, `PI_TELEMETRY=0`, `TMPDIR=<work>/pig-096-b-version-openai/disk/tmp`, `XDG_CACHE_HOME=<work>/pig-096-b-version-openai/disk/cache`, `XDG_CONFIG_HOME=<work>/pig-096-b-version-openai/home/.config`, `XDG_DATA_HOME=<work>/pig-096-b-version-openai/home/.local/share`, `XDG_STATE_HOME=<work>/pig-096-b-version-openai/home/.local/state`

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
*PROVISIONAL: generated from 1 run directory by `buffon report`; 13 notes: calibration_cv 7.5%, aa_cv_cpu 23.4%, aa_gap_max 80.0%, aa_floor_median 4.9%, aa_floor_max 582.8%, outlier_fraction 2.6%, flagged_fraction 98.4%, foreign_cpu_p95 18.1%, gate_slow_fraction 11.0%, clock_deviation 61.9%, hardware, calibration_ran, clock_policy; the raw samples are in each directory's raw.json. The same data as report.html, report.json, summary.csv, rounds.csv, noise.csv and telemetry.csv.*
