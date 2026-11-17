# Historical DPE reproduction and treatment audit
10 November 2026 · Europe/Paris · Stage B feasibility

**The reported cohort and linkage counts reproduce exactly from hash-matched historical bytes. A verified dwelling-level 2024 treatment vector does not yet exist.** The folder name `stage_c_evidence_gate` does not change the scientific stage.

Evidence labels: **Reported** = earlier document assertion; **Inspected** = artifact/source opened; **Recomputed** = calculation from retained inputs; **Executed** = successful command; **Unresolved** = evidence insufficient.

## Recovery and provenance

**Inspected / Recomputed.** Recovered the exact previously documented research scratch files from the three named temporary research directories, without changing them. These were already retrieved public research inputs, not a new ADEME response. Their origins, recovery timestamps, sizes and hashes are in [cache_recovery.json](logs/cache_recovery.json). Five files match the hashes in the preserved project report. The DPE raw-deflate stream independently decompresses to the retained CSV.

Original departmental source: [BDNB Lozère ZIP](https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2023-01-a/millesime_2023-01-a_dep48/open_data_millesime_2023-01-a_dep48_csv.zip), release `2023-01.a`, [version catalogue](https://bdnb.io/archives_data/bdnb_millesime_2023_01_a/). Original metadata records ZIP size 55,231,950 bytes and Last-Modified 25 January 2024 15:08:38 GMT. These are **retained historical metadata**, not independently refreshed HTTP headers. See `raw/original_zip_directory.json`, `raw/original_archive_directory.json` and `raw/original_ademe_request.json`.

| Retained object | Bytes | SHA-256 | Status |
|---|---:|---|---|
| raw/dpe_logement.deflate | 373253 | 9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d | Compressed bytes match |
| raw/dpe_logement.csv | 2820595 | d1a0312c1474623f6423f67d0de150cac1019974bf346dc8fa2979c20c97d8b2 | Decompressed bytes match |
| raw/relations.csv | 671986 | ed91669368fca27ad9a7b60114418fc19d5f42af1f82760b1931d3cd48041817 | Decompressed bytes match |
| raw/ademe_20261025.json | 1562 | cdf82b50b360f1d18aa74fabce8fd01380945f44291e649c802fe149ed6cdb4b | October label/input snapshot matches |
| raw/ademe_linkage_20261026.json | 1268 | f957004c28d13a558bc85c8cecd7a72266b3794a8d7e4a1cf27ab949b33947e5 | October identifier snapshot matches |

DPE member: `csv/dpe_logement.csv`, compressed payload bytes **33937789–34311041** inclusive. The recorded local-header offset 33937739 is not the payload offset.
Relation member: compressed payload bytes **138242–264221** inclusive, length 125980; **Reported** compressed hash `fb7ed04c07ec5e4211ab6366c4161a036fdac323ee5596765999c995d68d91a0`. That compressed member was not recovered; its decompressed CSV was.

**Unresolved recovery gaps.** Direct Python HTTP requests failed before obtaining responses with Windows socket permission error 10013. Node fetch also failed; Scrapling reported no active session. Web text retrieval worked, but the bounded ADEME query and binary dictionaries were inaccessible through that tool. These are execution/access limitations, not evidence that the sources have disappeared. No repeated unchanged attempts or bulk archive downloads were made.

The dictionary XLSX was not recovered: expected prior hash `ab59d3116481177a399660ad325c043af1782872974d54a52b97b11d742447c2`. Its September 2023 DPE source vintage and 1 July 2021–4 September 2023 coverage remain **Reported**, precisely located in `../EVIDENCE_AND_SOURCES.md:9`, dictionary sheet `sources`, row 21. The recovered cohort itself has establishment dates 13 July 2021–2 September 2023. Neither archive dating nor a matching hash proves that values were untouched since original certificate issuance.

## Cohort and units

**Recomputed** from UTF-8 semicolon CSVs, not from the report's totals:

| Check | Result |
|---|---:|
| Certificate rows / unique certificate IDs / fields | 3429 / 3429 / 105 |
| 2021-method certificates | 1849 |
| 2021-method apartment certificates with 0 < archived dwelling area <= 40 | 318 |
| Certificates with 1 / 2 / 3 / 4 building-group associations | 246 / 63 / 8 / 1 |
| Distinct certificate–building-group associations | 400 |
| Multi-group certificates | 72 / 318 = 22.64% |
| Extra rows if associations are mistaken for certificates | 82 / 318 = 25.79% |

Filter: `arrete_2021 == '1'`, `type_batiment_dpe == 'appartement'`, positive `surface_habitable_logement <= 40`. This reproduces the historical sample; it is **not** independently verified Sref eligibility or a rental-stock denominator. All 318 have certificate type `dpe arrêté 2021 3cl logement`; none is typed as a whole-building certificate in this field. Several certificates can still concern the same dwelling.

The 4339-row, seven-field relation table contains no duplicate certificate/group pairs or orphan certificate IDs. The cohort maps to **220 building groups**; **87** groups contain multiple cohort certificates, maximum nine. There are **182 nonempty address keys**, of which **67** contain multiple certificates. All 400 links are retained in `derived/cohort_building_associations.csv`. Python sets and independent in-memory SQLite aggregation agree; query and results are in `derived/independent_join_check.json`.

Identity distinctions: certificate number identifies an assessment; BDNB group and RNB identify building entities; BAN/interop keys identify addresses. None supplies an apartment identifier here. Even a single-group match is not a resolved dwelling. October linkage responses returned two RNB IDs, three BAN IDs and **no RPLS ID field for any of the three records**; omission does not establish that the dwellings are private rentals or absent from RPLS.

Full observed schemas and selected units are in `derived/source_schema.json`. EP and EF are primary/final kWh per m² per year; emissions are kg CO2eq per m² per year. Required numeric inputs are populated for all 318, but the archive lacks an independently validated Sref, climate zone and altitude. Missingness for all 105 fields is in `derived/audit_findings.json`; 230 cohort records lack building area. Blank optional fields are not zero.

## The 2024-only classification

**Inspected law; Recomputed conditional classifications.** The [25 March 2024 order](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000049446315), effective 1 July, supplies the final tables (Annex 1 §§1.2–1.2.2). The classifier floors EP/GES indicators, interpolates thresholds at unrounded area, applies strict upper bounds and takes the worse component. High-altitude thresholds require the appropriate zone. Exactly 800 m remains unresolved by this categorical interface; it is never assigned automatically.

Article 1 defines Sref using habitable area plus specified heated ancillary spaces. Article 2 shows heated verandas were already included in the old method: blindly adding them would double-count. Article 3 preserves the underlying original calculations for attestations and leaves the original certificate valid without one. Thus the archive area is a **plausible operational proxy**, not independently proven Sref. No observed attestation or landlord take-up was recovered.

`derived/legal_thresholds_2024.csv` contains all 33 normal and 33 high-altitude rows, parsed from a retained legal-text capture. `scripts/classification.py` implements the threshold-only calculation, not a 3CL engine. Its area>40 behavior is the standard classification table, not eligibility for reform relief.

| Certificate | Historical F; archived area / EP / GES | Conditional 2024 label | October 2026 label | Interpretation |
|---|---|---|---|---|
| 2148E0110193B | 15.75 / 387.553585261114 / 12.18 | E | D | F→E if area and October H2d/<400 m are valid |
| 2148E0172007N | 22 / 386.486356299116 / 12.32 | F | E | Current label would falsely imply a 2024 F→E transition |
| 2148E0258409R | 26.19 / 387 / 92 | F | F | H2d/>800 m; energy E but emissions F |

The third calculation extends the earlier report, which explicitly left it uncalculated (`../EVIDENCE_AND_SOURCES.md:43`). The three cases were selected diagnostically in the earlier work, not randomly.

`DPE_TREATMENT_AUDIT.csv` contains **318 certificate rows**, all candidate groups and explicit missing statuses. Only these three have a conditional single-table classification; the remainder have two scenarios. **All 318 `verified_2024_label` values are UNRESOLVED.** This is not a claim that none can ultimately be classified.

Under the area proxy, **47/318 classifications differ between normal and high-altitude tables**. Twelve historical E certificates become F in the blind normal-table scenario. Do not interpret that as reform-induced worsening: unknown original altitude applicability and input provenance invalidate such a transition claim. Scenario counts are diagnostics, not estimated treatment shares.

The October labels differ from conditional 2024 labels in two of three cases. The [ministry's coefficient guidance](https://www.ecologie.gouv.fr/actualites/evolutions-du-calcul-du-dpe-reponses-vos-questions) confirms the separate 2026 electricity change, and combined attestations incorporate the small-area thresholds. The old/new EP ratios in the first two cases are consistent with it; neither the ratios nor modification dates exclude corrections or works. A further [2027 coefficient change](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054747079) is already legislated and must be separated in any extended follow-up. No fresh November ADEME values were obtained.

Keep G→F and F→E separate. In metropolitan ordinary rental regulation, G→F moves past the G deadline while remaining F/G; F→E also leaves the F/G category. Lease signature/renewal timing matters, and the earlier final-energy condition cannot be inferred from EP. These are potential legal channels, not observed behavior. [Ministry rental guidance](https://www.ecologie.gouv.fr/politiques-publiques/location-gel-loyers-passoires-energetiques).

## Reproduction and limits

**Executed:** `python -B scripts/reproduce.py` from this folder, or the full relative path from the research root. Python standard library only; no network, package installation or project pipeline. It rebuilds tables and runs **17 passing tests**: known conditional cases, strict boundaries, flooring, interpolation, area endpoints, high-altitude rules, worse-component logic, invalid inputs, separate mechanisms, hashes, decompression, cohort targets, unresolved outcome statuses and four protected document hashes. See `logs/reproduction_run.json` and [REPRODUCE.md](REPRODUCE.md).

A synthetic boundary case demonstrates why rounding area is unsafe: EP=414 and GES=0 classifies E at area 15.75 but F at 15.8. Synthetic tests do not validate observed Sref or official ADEME implementation. No official certificate-level attestation comparison was possible.

**What is established:** an offline reproducible historical certificate/linkage measurement sample and a tested conditional classifier.
**What is not:** unique dwellings, private-rental membership, verified 2024-only treatment, actual attestation use, works, rental continuation, population representativeness or causal identification.
