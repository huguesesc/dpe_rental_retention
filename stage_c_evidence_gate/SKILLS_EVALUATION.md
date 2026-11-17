# Small skills evaluation
10 November 2026 · One existing data-quality skill · No installation

**Verdict: useful checklist coverage, no demonstrated causal improvement in research quality.** Keep the existing workflow; do not create another skill from this exercise.

## Skill and procedure

Applied existing `data-analytics:analyze-data-quality`:
`C:/Users/Hugues Esclapez/.codex/plugins/cache/openai-curated-remote/data-analytics/1.1.0-exp-baseline/skills/analyze-data-quality/SKILL.md`.
The required `dev-data-toolkit` routed the work toward grain, join and provenance checks. It was guidance, not a second experimental treatment. No upstream repositories, installers, model APIs or global configuration were used.

The selected skill asks for explicit grain and keys, schema/null checks, duplicates, relationship cardinality, temporal provenance, concrete downstream risks and reproducible evidence. Relevant shared quality/source-selection references were read. The user's fixed Markdown/CSV deliverables took precedence over generic notebook/report conventions.

Comparison: a **nested, nonblinded checklist comparison on the same frozen input**, not two independent agents or a randomized experiment. The skill was read before execution. The baseline was the ordinary audit mandated by the assignment; additional checks were then reported separately. We cannot attribute all extra findings to the skill, because the user and earlier reports already emphasized provenance and ambiguous identities.

## Actual checks and findings

| Procedure | Checks executed | Observed result / decision consequence |
|---|---|---|
| Baseline | Historical SHA-256, decompression, schema width, unique certificate IDs, cohort filter and forward join degree | Five retained file hashes match; 3429 unique certificates, 318 selected, 400 associations; 72 multi-group cases. These reproduce known findings, not new skill discoveries. |
| Skill-assisted extension | Reverse cardinality: group→certificate and address→certificate | 87 of 220 cohort building groups and 67 of 182 address keys contain multiple certificates; maximum nine per group. A unique address/group cannot be substituted for dwelling identity. |
| Skill-assisted extension | Full-column missingness; certificate scope; parent-child integrity; pair duplication | All 318 are typed individual-dwelling certificates; 230 lack building area; no orphan certificate IDs or duplicated relation pairs. Essential energy/area numerics are populated, but legal reference-area/climate validation is missing. |
| Skill-assisted extension | Temporal provenance and conflicting vintages | Establishment dates span 2021-07-13 to 2023-09-02. October snapshot is kept distinct from historical data and unsuccessful November refresh. Two of three October labels disagree with conditional 2024 classifications. |
| Domain check required beyond generic skill | Legal threshold interpolation, flooring, climate applicability, area precision, observed vs hypothetical treatment | 47 classifications depend on altitude scenario. Synthetic area rounding changes a boundary class. The generic skill does not provide the French legal rules. |

Frozen inputs are the five hashes in `HISTORICAL_DATA_REPRODUCTION.md`; no input changed between procedures. Baseline and additional metrics are saved in `derived/audit_findings.json`; independent SQL and reverse-cardinality outputs are in `derived/independent_join_check.json`. Reproduction is one standard-library command, with 17 tests and recorded return codes.

## Acceptance checks

- Preserve historical bytes and all ambiguous links: **PASS**.
- Reproduce reported counts without manipulating inclusion criteria: **PASS**.
- Separate certificate, building, address and dwelling units: **PASS in output semantics**; actual dwelling identification remains **FAIL/UNRESOLVED**.
- Produce verified observed 2024-only treatment for a linked rental panel: **NOT MET**. All 318 verified labels remain explicitly unresolved; no rental outcomes supplied.
- Demonstrate that the skill detects more errors than an equally careful ordinary audit: **NOT ESTABLISHED**.

No previously valid published result was shown false uniquely because of the skill. The comparison exposes failure modes—join inflation, reversed key assumptions and vintage mixing—and adds quantified diagnostics. A future controlled benchmark would need a preregistered baseline, blinded cases and known errors; this task does not justify launching one.

## Limits and cost

The skill cannot verify Sref from an ambiguous source column, recover unavailable legal/HTTP metadata, certify apartment identity, obtain restricted access, distinguish genuine occupancy from coding changes, or establish identification. Those required source-specific investigation and remain partly unresolved.

Its general reporting/notebook scaffolding would have created redundant artifacts, so it was not adopted. Column-level missingness is useful but all 105 columns are irrelevant to many questions; the report focuses on variables that affect this measurement. The transferable result is modest: reciprocal join tests and dated-variable provenance are useful checks here. There is no evidence of general improvement in economics research, and no demonstrated gap requiring a new skill.
