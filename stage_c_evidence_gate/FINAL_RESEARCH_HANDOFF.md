# Research-director handoff
10 November 2026 · DPE Stage B evidence gate

**Historical reproducibility is repaired. Treatment and rental-outcome feasibility remain conditional.** This is a reproducible certificate measurement study, not a paper-ready causal design.

## Independently established

- Recovered historical public-data scratch files and retained them within the project. Five SHA-256 comparisons match prior records. The retained DPE compressed payload independently decompresses to the exact CSV.
- Recomputed **3429 certificate records; 318 small-apartment certificates; 246/63/8/1 certificates linked to 1/2/3/4 building groups; 400 associations**. Independent SQL agrees. No target counts were forced.
- **72/318 certificates have multiple group links.** Even the other 246 lack a verified apartment identity. Reverse checks find 87 groups and 67 address keys with multiple cohort certificates.
- Built the 2024 legal threshold table and classifier, preserving unrounded area and both energy/emissions criteria. The three historical F examples yield **E, F, F conditionally**, versus **D, E, F** in the preserved October 2026 snapshot. The third conditional calculation is new.
- Generated a **318-row treatment/linkage audit**. All verified 2024 labels remain UNRESOLVED: source-area equivalence and frozen climate inputs are not fully established. **47/318** are altitude-sensitive under the area proxy.
- **17 tests pass**, with raw hashes, decompression, numerical boundaries, cohort checks and protected-report checks. The offline script also independently compares Python and SQLite join counts.

Evidence and precise locators: [historical reproduction](HISTORICAL_DATA_REPRODUCTION.md), [certificate audit](DPE_TREATMENT_AUDIT.csv), `derived/audit_findings.json`, `derived/independent_join_check.json`, `logs/reproduction_run.json`.

## Consequential outcome findings

The current files can measure **historical certificate classifications, linkage ambiguity and conditional reclassification sensitivity**. They cannot measure rental retention or renovation behavior. No economic effect is estimable from this package alone.

**Private rental stock:** no verified researcher-accessible post-reform panel was established. Fidéli's inspected catalogue stops at 2024; a newer product or usable post-reform observation remains unknown. CCTHP's updating and 2025 carry-forward rules are a demonstrated measurement obstacle. GMBI has relevant declarative variables, but may omit intrayear tenancies and does not establish an accessible versioned research panel. LOVAC documents collection breaks and a restricted vacancy-focused scope.

**Social rental stock:** RPLS specifications give a credible annual occupancy/lease route, conditional on access and individual-certificate matching. Public RPLS was not verified to contain the required outcome fields. Label-dependent coding is material: a vacant G-rated dwelling may be coded withdrawn; a later offered-status change is not a tenant arrival. Building DPEs can also be copied across dwellings.

**Renovation:** CASD documents MPR nationally instructed products through 2026. That supports an access inquiry for subsidized applications/payments/works, not total renovation or an already matched old-certificate panel. It is a narrower alternative, not a substitute silently inserted into the rental question.

Sources, population limits and the precise **unsent** institutional request are in [OUTCOME_ACCESS_DECISION.md](OUTCOME_ACCESS_DECISION.md).

## What remains reported or unresolved

The archive's September 2023 source-vintage description comes from the previous dictionary inspection; the original XLSX was not recovered. The compressed relation-member hash remains reported; its decompressed CSV hash was verified. Historic response metadata are retained, not freshly authenticated. Direct binary HTTP was blocked by the local socket restriction; one bounded web ADEME refresh also failed. October certificate data were never relabeled as November observations.

Sref, actual apartment linkage, individual attestation use, original-to-current correction history, actual works, fresh rental states, field completeness in restricted extracts and the user's access eligibility remain unresolved. The archived sample is geographically narrow and selected for extraction convenience; it is not representative of small rented dwellings.

## Next assignment and user decision

**Ready for another Stage B access/measurement pilot, conditionally; not ready for an effect-estimation pilot.**

Recommended next step: have an institutional sponsor review the unsent private-stock feasibility request. Deliverable: a written custodian response identifying actual observation years, allowed fields and linkage keys, followed—only if permitted—by a 20-dwelling diagnostic with separate G→F/F→E/unchanged counts and explicit failures. The earlier 8/10-per-group criterion is an operational gate, not statistical power.

The user must decide whether to authorize contact and identify a sponsor. If private-stock access fails, explicitly choose a social RPLS pilot, subsidized-renovation question, or retain the descriptive measurement study. No contact, paid access or restricted-data download has been made.

## Skills and preservation

The existing data-quality skill supported reciprocal joins, missingness and provenance checks. The comparison was nested and nonblinded; it does **not** establish that the skill outperforms a careful baseline. No new skill or installation is justified. See [SKILLS_EVALUATION.md](SKILLS_EVALUATION.md).

The four original project documents match their initial hashes. Deliberate writes are confined to `stage_c_evidence_gate`; the final manifest lists them. This is not a claim that every unrelated workspace file was monitored. No original code, dataset or conclusion was edited, and no Git operation, publication, institutional contact or causal regression was performed.

Run offline with `python -B scripts/reproduce.py` from this folder. See [REPRODUCE.md](REPRODUCE.md), [SOURCE_REGISTER.csv](SOURCE_REGISTER.csv) and `logs/EXECUTION_LOG.md`. Stop here for director review.
