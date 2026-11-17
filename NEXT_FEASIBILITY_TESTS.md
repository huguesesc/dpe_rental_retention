# The single next Stage B test

Updated **10 November 2026**. The public-source and identifier audit has been executed. **The twenty-dwelling occupancy test has not:** no suitable authorized outcome extract was available. This protocol now incorporates the documented occupancy-variable break and the measured building-link ambiguity.

**Access status confirmed by the user on 10 November:** no university-approved CEREMA, Fidéli/CASD or rental-record access is currently confirmed. The next action therefore requires an institutional access check, not another public-data download.

## Current result and immediate action

The public archive supports historical certificate reconstruction and location matching. It does not supply the individual apartment's rental status. Ordinary Fichiers fonciers occupancy cannot be accepted as a fresh 2024–25 observation merely because the file has a recent vintage. The 2025 correction can retain earlier codes. [Evidence and exact results](EVIDENCE_AND_SOURCES.md#5-stage-b-evidence--26-october-and-10-november-2026)

**Before selecting twenty units, establish one usable outcome source.** The next useful deliverable is a compact access-and-variable specification for an existing authorized dataset, with an inspected small extract when access permits. It must answer:

| Required item | Evidence needed |
|---|---|
| Observation date | A genuinely observed status before the reform and one after 1 July 2024, preferably extending beyond the relevant 2025 lease deadline. Distinguish reference date, declaration date and file-release date. |
| Rental-use definition | Actual tenant/owner/vacancy information; ability to distinguish long-term rental from other use. A vacant/non-vacant flag alone is insufficient. |
| Freshness and provenance | Which values were newly observed, carried forward or imputed, and how this is recorded. Persistent codes cannot be assumed to mean persistent behavior. |
| Dwelling identity | A stable unit key or documented longitudinal crosswalk, plus an auditable way to link the historical certificate to that apartment. Building or address identity alone does not pass. |
| Denominator | Dwellings remain observable without a sale, new DPE, benefit claim or change of property manager. Explain actual coverage and attrition. |
| Access | Confirmed institutional authorization for the particular source, years, fields and linkage—not general eligibility or a catalogue listing. |

The first candidate should be an institutionally available Fidéli or equivalent occupancy source with verified post-reform dates and construction; fresh administrative or rental-management histories could also satisfy the same specification for a clearly defined population. **No such source is currently established.** An agreement granting corrected CCTHP access would not, on its own, satisfy the freshness requirement. No institution has been contacted and no access application submitted.

The specification above is ready for a university supervisor or institutional data steward. The focused enquiry is: **Does an existing approved project or accessible product contain dwelling-level rental status actually observed before and after July 2024, with status provenance, continuing non-transactors and a lawful linkage route to historical DPEs?** Request confirmation of the exact version, field names and observation dates before pursuing onboarding, funding or a larger extract. The most useful reply would include a relevant dictionary and permission to inspect a small sample; a general assurance that “Fidéli/FF is available” would not resolve feasibility. This enquiry has been prepared in this document, not sent.

A documented, authorized extract meeting these requirements permits the twenty-unit audit below. A catalogue without variables, an old status carried into a new file, or uncertain apartment identity does not. If an institutionally accessible alternative cannot be established, defer this rental-retention implementation; do not manufacture an outcome from sales or changes in label counts. A narrower disclosure or capitalization project would require its own outcome and originality check, not an automatic relabeling of this test.

## Can the historical DPE cohort be followed into actual housing use?

**Decisive question:** Can pre-reform certificates be linked to the same dwellings' pre/post rental status, including dwellings with no subsequent sale or new DPE?

This is more valuable than downloading more current labels. The historical-input route has been demonstrated. The central remaining bottleneck is observing economically meaningful behavior without selecting only properties that transact or recertify. The public preconditions have now been investigated, but the actual occupancy test remains **unexecuted**.

### Data and scope

Use one coherent local market and a **20-dwelling target sample**, selected from the historical BDNB 2023-01.a certificate cohort before observing post-reform outcomes. Aim for ten units with predicted relief across a rental-rule boundary and ten comparable small units with unchanged labels. This is a diagnostic sample, not a powered effect study. The Lozère demonstration does not dictate the eventual market.

Required inputs are:

1. Historical certificate identifiers, area, energy/emissions inputs, original label and available address/building linkage; apply the final 2024 rule while holding historical inputs fixed. Flag reference-area or altitude ambiguity rather than silently assigning treatment.
2. A **lawfully authorized and freshness-validated** occupancy extract meeting the specification above. Ideally observations cover 2023 and 2025, with 2024 for timing, but reference dates and released fields must be checked. Neither ordinary CCTHP nor a recent DPE–Fidéli product automatically meets this requirement. For the eventual rental-retention cohort, establish pre-reform private rental use; do not infer it from a small floor area or possession of a DPE.
3. Sale information where available to distinguish a transfer from a change in use. Price estimation is outside this test.

Research-access routes are documented, but authorization, suitable recent occupancy fields and an actual extract have **not** been obtained. The public audit has identified a specific measurement problem in one route; alternatives remain unverified. No synthetic or address-only proxy should be presented as a pass.

### Procedure

1. Freeze the sample and predicted 2024 groups. Record its certificate-vintage restriction and preserve ambiguous cases. Do not select on today's label, later sale, later certificate or successful outcome match.
2. Inspect the outcome dictionary and a bounded extract. Establish the reference date, meaning and source of rental/occupancy fields, and any breaks caused by tax-reporting changes. Distinguish private rental, owner occupation, secondary use, vacancy and unknown only where the fields support them.
3. Link at the **individual dwelling** level using documented administrative keys or auditable unit-level corroboration. A building/address match in a multi-apartment property is not sufficient. Record candidate multiplicity and any cross-vintage key changes.
4. Follow every sampled unit across the available waves, including those with no sale or new DPE. Do not call an unmatched or missing record a rental exit. Flag transactions whose buyer/use cannot be classified.
5. Produce a transition and missingness audit by predicted-relief group. Report the observation dates and duration represented. Do not estimate a treatment effect, interpret small-sample transitions causally, or use this sample to assess population effect size.

### Expected deliverable

One auditable, access-compliant 20-row linkage table, plus a short coverage table. Each row should contain: historical certificate ID or protected study key; original and predicted labels; source and certainty of the dwelling match; pre/post reference dates; observed use or explicit unknown; sale indicator/date where available; new-DPE indicator; and the reason for every unresolved classification. Protected microdata must remain in the authorized environment; an exported report can contain aggregate counts and permitted examples.

### Success and failure

**Practical pass:** at least eight of the ten intended records in each group can be uniquely linked and have interpretable, appropriately dated use observations on both sides of the reform, with coverage extending to non-transactors and non-recertifiers. Fresh observations must be distinguishable from carried-forward or imputed values. The 8/10 rule is an operational debugging target, not a statistical threshold or proof of representativeness. All losses must be explained; differential missingness could invalidate a numerical pass. An absence of observed exits in twenty units is not failure: recoverability, not the effect sign, is being tested. This criterion has not yet been evaluated.

**Repairable failure:** ambiguity is concentrated in a documented field, market or linkage step and a specific alternative key/source can plausibly resolve it. Revise that step before expanding the sample.

**Failure of this outcome pathway:** only building matches, post-reform certificates or completed sales can be observed; continued rental use cannot be distinguished from missingness; or the available occupancy field has an unresolved break that prevents meaningful pre/post comparison. This would require narrowing the question or considering the reserve candidate. It would not prove the DPE mechanism uninteresting.

**Access pending:** no authorized sample is available. Classify this as a concrete access dependency, not empirical success and not demonstrated global infeasibility.

A pass would justify a larger Stage B coverage and comparison-group investigation. It would not establish parallel trends, policy exogeneity, precise exposure timing or originality. Annual use data could support an eligibility-based study; they would still not identify a pure information effect timed to individual disclosure.
