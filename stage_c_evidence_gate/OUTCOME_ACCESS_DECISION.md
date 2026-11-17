# Outcome-access decision
10 November 2026 · Stage B feasibility · No institution contacted

**Decision: NO-GO for estimating private rental retention from the available project data. CONDITIONAL GO for an access-and-linkage pilot.** The project has certificates, not a rental panel. No inspected public source establishes the full historical private rental stock with reliable post-July-2024 states. This is a finding about verified access and measurement, not proof that suitable restricted data do not exist.

The strongest specified rental outcome is **annual occupied social tenancy, supported by lease and departure dates**, conditional on restricted RPLS access, individual-DPE linkage and unchanged reporting coverage. It changes the population from private landlords to social housing providers. For the original private-rental question, the next step is a sponsored feasibility request concerning Fidéli/GMBI, not another regression on DPE labels.

## Routes assessed

| Route | Population, identity and time | Outcomes/history/access | Decision |
|---|---|---|---|
| Public RPLS | Ordinary social-provider housing; annual 1 January snapshots. Public catalogue includes 2022–2025; 2025 release published 20 January 2026. | Public description exposes structural/address/DPE information. Exact public dictionary download failed. Stable public ID, occupancy, lease events and withdrawal fields **not verified in a delivered public file**. | Useful frame/measurement candidate, not an established rental outcome panel. Do not transfer restricted collection fields to the public release. [Release](https://www.statistiques.developpement-durable.gouv.fr/54-millions-de-logements-locatifs-sociaux-en-france-au-1er-janvier-2025?list-chiffres=true); [catalogue metadata](https://www.data.gouv.fr/api/1/datasets/donnees-detaillees-au-logement-du-repertoire-des-logements-locatifs-des-bailleurs-sociaux-rpls/). |
| Restricted RPLS | Social-provider dwelling ID `L_IDENT_REP`, internal ID `L_IDENT_INT`, fiscal ID `L_IDENT_FISCAL`, DPE number `L_DPE_NUM_REF`. Snapshot date differs from submission/correction date. | Collection includes occupancy, lease, departure, offer and exit fields. Original/revised annual snapshots and retained exits must be requested. User eligibility and permitted fields unconfirmed. | Most concrete rental pilot, **only if a social-housing question is accepted**. [SDES access categories and processing information](https://www.statistiques.developpement-durable.gouv.fr/repertoire-des-logements-locatifs-des-bailleurs-sociaux-rpls-0). |
| Fidéli, via CASD | Broad tax-based housing/resident system, including private tenure. Local/fiscal identifiers exist in source assembly; stable researcher linkage and split/merge handling require layout confirmation. | Catalogue lists 2015–2024. A release-year label does not establish a post-reform observation. No current extract/layout demonstrates fresh 2025/2026 tenure here. Institutional project approval and secure access needed. | Best first private-stock inquiry, **not an available post-reform panel**. [CASD source](https://www.casd.eu/en/source/housing-and-individual-demographic-file/), available-products and description sections. |
| Weighted DPE–Fidéli product | 2025 product; DPE observations October 2024–March 2025, linked/calibrated to main residences. | Weights and an existing matching variable are useful; they do not create outcomes for the frozen 2023 certificates or nonrecertifying dwellings. Access restricted. | Useful linkage precedent, not proof the old cohort can be followed. [CASD description](https://www.casd.eu/source/base-dpe-dans-les-residences-principales-avec-variable-dappariement-a-fideli-et-poids-de-calage/). |
| Fichiers fonciers CCTHP | Tax premises/PEV structure; `idlocal` and invariant require cross-year checks and PEV aggregation. Not every premises record equals a dwelling. | CEREMA states updating stopped after housing-tax abolition. The 2025 repair retains some raw nonvacant codes, copies some 2024 nonvacant codes, uses LOVAC vacancy, otherwise NULL. Corrected occupancy restricted to LOVAC-entitled actors. | **Demonstrated freshness obstacle**, not just an access obstacle. A changed/nonmissing 2025 code cannot establish new rental use. [CEREMA field/method](https://doc-datafoncier.cerema.fr/doc/ff/pb21_pev/ccthp), method and access sections. |
| GMBI/DGFiP occupancy declarations | Owners' premises, private and other housing; fiscal invariant, with provisional identifiers for new premises. Declarative occupation/start/end dates, not automatically observed tenancy events. | 2025 specification covers changes from 2 January 2024–1 January 2025. Changes and corrections can close, cancel or replace entries. Multiple intrayear occupations may be reduced to the 1 January occupant. Retained submission history and researcher extract unconfirmed. | Potential annual private-use route, **not a complete lease-event register**. Need event date, declaration date, correction flag and persistence rules. [DGFiP 2025 specification](https://www.impots.gouv.fr/sites/default/files/media/1_metier/3_partenaire/bailleurs/cahier_des_charges_v1.0.2025.pdf), §§3.1–3.5, pp.7–11, Annex 1. |
| Detailed LOVAC / public aggregates | Private vacancy-focused system; public commune aggregates do not identify individual homes. Detailed eligibility is restricted. | Public documentation identifies a GMBI collection break and a 2025 switch to explicitly declared vacancy. A vacancy frame does not itself observe occupied rental stock or every transition out of renting. Detailed layout and annual linkage not inspected here. | Retain as complementary vacancy validation, not substitute full rental denominator. [Public series](https://www.data.gouv.fr/datasets/logements-vacants-du-parc-prive-par-commune-departement-region-france-de-2020-a-2026); detailed limits supported by CEREMA above. |
| Property-manager records | A manager's portfolio, with internal dwelling and lease histories if retained. Coverage excludes unmanaged stock and exits may be manager changes. | Could observe tenant entry/exit, lease dates, works and attestations. No local data or permission exists. | Feasible alternative only after agreement, explicit portfolio population and exit audit. This is a proposed route, not inspected data. |

GMBI requires no new declaration when nothing changes; prefilled data therefore need a last-confirmed date. Its fiscal purpose and owner-reported dates do not establish a verified rental-stock panel. The inspected file interface is for large owners and does not validate the completeness of every smaller owner's reporting. [DGFiP public guidance](https://www.impots.gouv.fr/particulier/questions/suis-je-concerne-par-le-service-en-ligne-biens-immobiliers-disponible-dans).

## The RPLS measurement trap

**Inspected**, January 2025 specification v4.16, [52-page source](https://www.statistiques.developpement-durable.gouv.fr/media/2634/download):

- `L_MODE`: 1 leased; 2 offered/vacant; 3 empty/not offered; 4 association; 5 other occupied; 6 temporary accommodation; 9 exit (pp.19,36).
- `L_BAIL` is current lease month/year; `L_DATE_DEP_DERLOCAT` is last departure date; `L_REMLOCDATE` concerns offer availability, not necessarily a new lease (pp.20,28,37,41–42).
- Nonoccupied G dwellings withdrawn from the offer are coded 3; comments explaining why are optional (p.36).
- A building DPE class can be copied onto each dwelling; 01/1900 is a missing-DPE date convention (p.38).
- Splits/mergers create new IDs and retire old units (pp.50–51). A persistent identifier is not immutable housing geometry.

**Research implication:** a 3→2 change may be administrative eligibility/availability, not a new tenant. Separate offered stock, occupied stock and new lease events. Require occupation plus event corroboration for reletting; retain all exits and distinguish sale, demolition, conversion, merge/split and provider transfer. Do not use copied building labels for individual small-dwelling relief.

SDES lists authorized public bodies and specified housing organizations, with conditions including provider objections for some disclosures. Being an individual researcher does not itself establish entitlement. The regional access page returned 403 during this run; the SDES access statement was inspected successfully.

The [RPLS FAQ](https://www.statistiques.developpement-durable.gouv.fr/media/2636/download?inline=), pp.2–3, supports ID continuity on provider transfer. It does not prove cross-year extract availability. Stated administrative retention periods likewise do not prove that researchers receive versioned historical snapshots.

## Renovation incentives

A **restricted post-reform route is documented**: [CASD MaPrimeRénov’ Instruction Nationale](https://www.casd.eu/source/maprimerenov-mpr-instruction-nationale-donnees-daides-a-la-renovation-energetique/). Its products include 2024, 2025 and 2026. It covers nationally instructed MPR Geste and part of MPR Ampleur; local instruction and unsubsidized works are outside that particular scope. Product-year and more recent mandatory fields are not proof of completed works or stable dwelling IDs.

The [combined aid–Fidéli product](https://www.casd.eu/source/aides-a-la-renovation-energetique-des-logements-avec-appariement-partiel-a-fideli/) covers 2016–2023 with incomplete matching. It is a pre-reform linkage precedent, not post-reform evidence.

An achievable narrower outcome would be **recorded subsidized applications, commitments, payments or completed works**, distinguished explicitly. Require application/decision/work-completion/payment dates, cancellation status, work type, landlord/owner-occupier status, stable dwelling link, and the nonapplicant denominator. Neither a label improvement nor a submitted aid application proves physical renovation; zero matched aid records does not prove no work. No subsidy-effect estimate or incentive-response claim is warranted.

## Unsent feasibility request

**Draft for the user's institution to review; NOT SENT.** Intended first recipients: institutional data-support/research sponsor, then SDES/INSEE/CASD or DGFiP custodians as appropriate. No access rights, affiliation, budget or endorsement is assumed.

Subject: Feasibility of longitudinal dwelling linkage for the July 2024 small-dwelling DPE reform

We seek metadata and a permitted feasibility assessment before requesting research microdata. The initial question is whether frozen pre-July-2024 individual DPE certificates can be linked to dwellings observed before and after the reform, including units with no sale, new DPE or new lease.

Please confirm:
1. Available **observation dates**, delivery vintages and access conditions for dwelling use at 1 January 2022, 2023, 2024, 2025 and 2026; any within-2024 observations; distinction between real-event dates, declaration dates, last confirmation and revisions.
2. Stable pseudonymous dwelling/local identifier and historical crosswalk for fiscal invariant, DPE number/replacement chain, RPLS ID if applicable, address, building, apartment/floor and split/merge events. Are archived individual DPE inputs/attestations linkable, rather than only the latest label? What permissions permit linkage?
3. Private/social tenure; occupied rental; offered vacancy; withdrawn/not offered; owner occupation; seasonal/secondary use; sale/demolition/conversion; lease commencement/termination, last tenant departure, and correction/missing flags. Please distinguish genuinely observed states from imputation or carry-forward.
4. Whether full annual frames, exits and unchanged/nonreporting/nonrecertifying dwellings are retained; whether original and corrected historical releases are available. A present-state extract alone is insufficient.
5. If renovation is feasible: MPR/CEE coverage and dwelling keys, application/approval/completion/payment dates, cancellation, works categories, owner tenure and locally instructed aid coverage for **2022–2026**. A separately identified aid outcome is acceptable; it will not be labeled total renovation.
6. A secure, disclosure-controlled diagnostic: counts of all eligible frozen certificates, unique/ambiguous/unmatched dwelling links, observable pre/post states, fresh versus carried-forward status, individual versus building DPEs, and exits. Cross-tabulate historical F/G and candidate 2024-only G→F, F→E and unchanged strata, without forcing unresolved assignments.

Initial engineering pilot: target **20 verified dwellings**, ten predicted relief and ten unchanged, aiming for at least **8/10 in each group** with unambiguous dwelling identity and genuinely dated pre/post use. These are operational diagnostics inherited from the project, **not power calculations or evidence that this cohort contains enough eligible rentals**. G→F and F→E counts must be reported separately; do not pool mechanisms to fill a quota. If fewer qualify, report the complete failure table and reasons. Provide no personal names or tenant identifiers outside the approved secure environment.

Please identify the responsible custodian, legal basis, sponsor requirements, secure processing arrangements, expected costs/delay and the exact smallest approved test. No data transfer or paid access is requested until the user approves those conditions.

## Next decision

Recommend an **institutionally sponsored private-stock feasibility inquiry first**, preserving the principal question. The user must choose a sponsor and authorize contact; the present assignment does neither. If fresh private-use data cannot be obtained, choose explicitly between (a) a social RPLS occupancy/reletting pilot, (b) a subsidized-renovation question with restricted MPR access, or (c) the standalone descriptive measurement study.

Before any empirical pilot: verify Sref and climate inputs, resolve actual apartment identity, establish source freshness/access, and freeze the observation denominator. Even passing those gates does not supply a causal design: adoption is unobserved, later reforms overlap, and three diagnostic examples supply no identification.
