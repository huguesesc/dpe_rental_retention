# Certificate measurement review

These offline checks extend the existing evidence gate without changing frozen evidence. They do **not** link dwellings or measure rental retention. Use Python 3 and the standard library from the repository root:

```sh
python -B measurement_review/sensitivity.py
python -B -m unittest discover -s measurement_review
python -B measurement_review/synthetic_graph/replacement_graph.py measurement_review/synthetic_graph/fixture.json
python -B -m unittest discover -s measurement_review/synthetic_graph
```

## Altitude scenario sensitivity

Start with the existing audit's 318 historical *certificates*, 106 classed F/G. For each certificate, compare the historical F/G indicator with the two audit predictions for the low and high regimes. Count an exit when a historical F/G changes to a modelled A–E; an entry is the reverse. These words refer to **labels**, never to leaving or entering the rental market. The program sums over independently permitted assignments per certificate, retaining distinct (exit, entry) pairs and publishing only aggregates. Unknown or inconsistent labels are errors, never silently coded as non-F/G.

| Model assumption | Number of modelled F/G labels | Exits | Entries | Distinct exit/entry pairs |
|---|---:|---:|---:|---:|
| Unrestricted low/high assignment | 72–110 | 8–34 | 0–12 | 351 |
| Hold three conditional predictions fixed | 73–110 | 8–33 | 0–12 | 338 |

The conditional row assumes the three later recorded altitude/zone descriptions apply to the historical certificates, and that the audit's reference-area proxy is appropriate. One of the three changes the lower endpoint. Under independent assignments, 33 exits and 12 entries can coexist, giving 85 modelled F/G certificates. Shared geographical assignments would not necessarily permit this combination. The interval is **not** a confidence interval or a bound on legal or observed treatment.

## Replacement graph: synthetic example only

The separate graph demonstration accepts only fictitious `SYN-` identifiers. The directed edge goes from the explicitly declared predecessor to its successor. Missing predecessors, branches, conflicts and cycles are flagged for review rather than silently picking a latest record. The terminal of a simple observed chain is relative to that extract, not proof of legal validity, inspection, renovation or dwelling identity. Shared building tags and same-number attestations do not establish replacement edges. No real certificate graph is produced.

Actual rental retention remains unmeasured. To change that status requires authorized longitudinal evidence identifying the same dwelling and independently measuring rental use before and after the relevant date. A certificate change, a building match, or another simulated scenario is not a substitute. See the [outcome access decision](../stage_c_evidence_gate/OUTCOME_ACCESS_DECISION.md).
