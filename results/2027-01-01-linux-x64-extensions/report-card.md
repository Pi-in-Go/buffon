# buffon report card — PROVISIONAL

Family scores per entry (reference = 70, C-). Losses against the reference are listed first; a cell marked LOSS scores under 70.

## Losses first — PROVISIONAL

- pig-095-ts / ext10: 67 (D+), 1.24x the reference's cost
- pig-096-ts / ext10: 68 (D+), 1.17x the reference's cost

## Entry x family — PROVISIONAL

| entry | core | ext10 | streaming | large-write | long-session | scale | search | reliability | devloop | overall |
|---|---|---|---|---|---|---|---|---|---|---|
| pi-node | not run | 70 C- | not run | not run | not run | not run | not run | not run | not run | **70 (C-)** PROVISIONAL |
| blood-jan-ext | not run | 100 A+ | not run | not run | not run | not run | not run | not run | not run | **100 (A+)** PROVISIONAL |
| bolt-174 | not run | 95 A | not run | not run | not run | not run | not run | not run | not run | **95 (A)** PROVISIONAL |
| pig-095-go | not run | 83 B | not run | not run | not run | not run | not run | not run | not run | **83 (B)** PROVISIONAL |
| pig-095-ts | not run | 67 D+ LOSS | not run | not run | not run | not run | not run | not run | not run | **67 (D+)** PROVISIONAL |
| pig-096-go | not run | 82 B- | not run | not run | not run | not run | not run | not run | not run | **82 (B-)** PROVISIONAL |
| pig-096-ts | not run | 68 D+ LOSS | not run | not run | not run | not run | not run | not run | not run | **68 (D+)** PROVISIONAL |

## Why a cell is not a score

| entry | family | class | reason |
|---|---|---|---|
| pi-node | core | not-run | the reference has no cells in this family in this run |
| pi-node | streaming | not-run | the reference has no cells in this family in this run |
| pi-node | large-write | not-run | the method has no workload for this family yet |
| pi-node | long-session | not-run | the reference has no cells in this family in this run |
| pi-node | scale | not-run | the method has no workload for this family yet |
| pi-node | search | not-run | the method has no workload for this family yet |
| pi-node | reliability | not-run | the reference has no fault results in this run |
| pi-node | devloop | not-run | the reference has no cells in this family in this run |
| blood-jan-ext | core | not-run | the reference has no cells in this family in this run |
| blood-jan-ext | streaming | not-run | the reference has no cells in this family in this run |
| blood-jan-ext | large-write | not-run | the method has no workload for this family yet |
| blood-jan-ext | long-session | not-run | the reference has no cells in this family in this run |
| blood-jan-ext | scale | not-run | the method has no workload for this family yet |
| blood-jan-ext | search | not-run | the method has no workload for this family yet |
| blood-jan-ext | reliability | not-run | the reference has no fault results in this run |
| blood-jan-ext | devloop | not-run | the reference has no cells in this family in this run |
| bolt-174 | core | not-run | the reference has no cells in this family in this run |
| bolt-174 | streaming | not-run | the reference has no cells in this family in this run |
| bolt-174 | large-write | not-run | the method has no workload for this family yet |
| bolt-174 | long-session | not-run | the reference has no cells in this family in this run |
| bolt-174 | scale | not-run | the method has no workload for this family yet |
| bolt-174 | search | not-run | the method has no workload for this family yet |
| bolt-174 | reliability | not-run | the reference has no fault results in this run |
| bolt-174 | devloop | not-run | the reference has no cells in this family in this run |
| pig-095-go | core | not-run | the reference has no cells in this family in this run |
| pig-095-go | streaming | not-run | the reference has no cells in this family in this run |
| pig-095-go | large-write | not-run | the method has no workload for this family yet |
| pig-095-go | long-session | not-run | the reference has no cells in this family in this run |
| pig-095-go | scale | not-run | the method has no workload for this family yet |
| pig-095-go | search | not-run | the method has no workload for this family yet |
| pig-095-go | reliability | not-run | the reference has no fault results in this run |
| pig-095-go | devloop | not-run | the reference has no cells in this family in this run |
| pig-095-ts | core | not-run | the reference has no cells in this family in this run |
| pig-095-ts | streaming | not-run | the reference has no cells in this family in this run |
| pig-095-ts | large-write | not-run | the method has no workload for this family yet |
| pig-095-ts | long-session | not-run | the reference has no cells in this family in this run |
| pig-095-ts | scale | not-run | the method has no workload for this family yet |
| pig-095-ts | search | not-run | the method has no workload for this family yet |
| pig-095-ts | reliability | not-run | the reference has no fault results in this run |
| pig-095-ts | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-go | core | not-run | the reference has no cells in this family in this run |
| pig-096-go | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-go | large-write | not-run | the method has no workload for this family yet |
| pig-096-go | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-go | scale | not-run | the method has no workload for this family yet |
| pig-096-go | search | not-run | the method has no workload for this family yet |
| pig-096-go | reliability | not-run | the reference has no fault results in this run |
| pig-096-go | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-ts | core | not-run | the reference has no cells in this family in this run |
| pig-096-ts | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-ts | large-write | not-run | the method has no workload for this family yet |
| pig-096-ts | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-ts | scale | not-run | the method has no workload for this family yet |
| pig-096-ts | search | not-run | the method has no workload for this family yet |
| pig-096-ts | reliability | not-run | the reference has no fault results in this run |
| pig-096-ts | devloop | not-run | the reference has no cells in this family in this run |

Classes (from the arm manifests and the run, never by hand): NA-scope is excluded from the mean and counts against coverage; NA-missing scores 0; NA-unmeasurable gives the entry no overall score until Buffon can drive it; NA-held is not listed; not-run is a family with no workload or no reference data in this run.

