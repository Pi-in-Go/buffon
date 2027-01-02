# buffon report card — PROVISIONAL

Family scores per entry (reference = 70, C-). Losses against the reference are listed first; a cell marked LOSS scores under 70.

## Losses first — PROVISIONAL

- pig-096-ts / ext10: 68 (D+), 1.15x the reference's cost

## Entry x family — PROVISIONAL

| entry | core | ext10 | streaming | large-write | long-session | scale | search | reliability | devloop | overall |
|---|---|---|---|---|---|---|---|---|---|---|
| pi-node | not run | 70 C- | not run | not run | not run | not run | not run | not run | not run | **70 (C-)** PROVISIONAL |
| pig-096-go | not run | 82 B- | not run | not run | not run | not run | not run | not run | not run | **82 (B-)** PROVISIONAL |
| pig-096-lisp | not run | 77 C+ | not run | not run | not run | not run | not run | not run | not run | **77 (C+)** PROVISIONAL |
| pig-096-py | not run | 72 C- | not run | not run | not run | not run | not run | not run | not run | **72 (C-)** PROVISIONAL |
| pig-096-rs | not run | 85 B | not run | not run | not run | not run | not run | not run | not run | **85 (B)** PROVISIONAL |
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
| pig-096-go | core | not-run | the reference has no cells in this family in this run |
| pig-096-go | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-go | large-write | not-run | the method has no workload for this family yet |
| pig-096-go | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-go | scale | not-run | the method has no workload for this family yet |
| pig-096-go | search | not-run | the method has no workload for this family yet |
| pig-096-go | reliability | not-run | the reference has no fault results in this run |
| pig-096-go | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-lisp | core | not-run | the reference has no cells in this family in this run |
| pig-096-lisp | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-lisp | large-write | not-run | the method has no workload for this family yet |
| pig-096-lisp | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-lisp | scale | not-run | the method has no workload for this family yet |
| pig-096-lisp | search | not-run | the method has no workload for this family yet |
| pig-096-lisp | reliability | not-run | the reference has no fault results in this run |
| pig-096-lisp | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-py | core | not-run | the reference has no cells in this family in this run |
| pig-096-py | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-py | large-write | not-run | the method has no workload for this family yet |
| pig-096-py | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-py | scale | not-run | the method has no workload for this family yet |
| pig-096-py | search | not-run | the method has no workload for this family yet |
| pig-096-py | reliability | not-run | the reference has no fault results in this run |
| pig-096-py | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-rs | core | not-run | the reference has no cells in this family in this run |
| pig-096-rs | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-rs | large-write | not-run | the method has no workload for this family yet |
| pig-096-rs | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-rs | scale | not-run | the method has no workload for this family yet |
| pig-096-rs | search | not-run | the method has no workload for this family yet |
| pig-096-rs | reliability | not-run | the reference has no fault results in this run |
| pig-096-rs | devloop | not-run | the reference has no cells in this family in this run |
| pig-096-ts | core | not-run | the reference has no cells in this family in this run |
| pig-096-ts | streaming | not-run | the reference has no cells in this family in this run |
| pig-096-ts | large-write | not-run | the method has no workload for this family yet |
| pig-096-ts | long-session | not-run | the reference has no cells in this family in this run |
| pig-096-ts | scale | not-run | the method has no workload for this family yet |
| pig-096-ts | search | not-run | the method has no workload for this family yet |
| pig-096-ts | reliability | not-run | the reference has no fault results in this run |
| pig-096-ts | devloop | not-run | the reference has no cells in this family in this run |

Classes (from the arm manifests and the run, never by hand): NA-scope is excluded from the mean and counts against coverage; NA-missing scores 0; NA-unmeasurable gives the entry no overall score until Buffon can drive it; NA-held is not listed; not-run is a family with no workload or no reference data in this run.

