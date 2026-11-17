# Evidence and sources

Sections 1–4 record the **25 October 2026** discovery investigation. Section 5 records the resumed checks on **26 October and 10 November 2026**, including fresh source retrievals. This register distinguishes observations actually inspected from documentation and possible access routes. Literature review was targeted, not exhaustive. Source-specific review depths are recorded below and in [DISCOVERY_ASSESSMENT.md](DISCOVERY_ASSESSMENT.md). Selected observations and reproduction instructions are embedded in the four canonical documents.

## 1. Exactly what the three matched certificates establish

### Historical source and selection

The [BDNB 2023-01.a archive](https://bdnb.io/archives_data/bdnb_millesime_2023_01_a/) is a versioned CSTB release. Its official catalogue dates publication to 17 January 2024. The [version-specific dictionary](https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2023-01-a/millesime_2023-01-a_doc/documentation.xlsx), actually downloaded and inspected, states a **September 2023 DPE source vintage**, covering **1 July 2021–4 September 2023** for the 2021-method source (`sources`, row 21). The dictionary identifies a certificate-level table and Licence Ouverte. This is a pre-reform snapshot, **not necessarily an untouched copy of each certificate as first issued**.

The [Lozère departmental ZIP](https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2023-01-a/millesime_2023-01-a_dep48/open_data_millesime_2023-01-a_dep48_csv.zip) has a reported size of 55,231,950 bytes and Last-Modified of 25 January 2024, 15:08:38 GMT. The whole ZIP was **not downloaded**. HTTP Range requests retrieved a 65,557-byte archive tail, a 30-byte local header, and the **373,253-byte compressed `csv/dpe_logement.csv` member**. The decompressed member is 2,820,595 bytes.

At **16:34:32 UTC**, inspection found 3,429 rows, 105 columns and 3,429 unique certificate identifiers; 1,849 rows use the 2021 method. There are 318 small-apartment certificate records with positive area at most 40 m². These are certificate counts, not a housing-stock estimate. The sample comprises the first three F/G small-apartment records under the 2021 method in file order. All three happened to be F. Selection was diagnostic and non-random; Lozère was chosen for a small archive component.

At **16:34:51 UTC**, a bounded [ADEME API](https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/lines) request for those three identifiers returned three exact certificate matches. No dwelling-occupancy or transaction match was attempted.

### Labels and relevant dates

| Certificate number | Archived establishment and reception dates | Archived label | Reconstructed 2024-only label | Current label, retrieved 25 Oct 2026 | Current last-modification date |
|---|---|---|---|---|---|
| 2148E0110193B | Both 28 July 2021 | F | **E**, conditional on assumptions below | **D** | 25 March 2026 |
| 2148E0172007N | Both 12 August 2021 | F | **F**, conditional on assumptions below | **E** | 29 January 2026 |
| 2148E0258409R | Both 3 September 2021 | F | **Not calculated** | **F** | 29 January 2026 |

The current records retain their original 2021 establishment dates. These dates therefore cannot date the label currently returned. Neither last modification nor archive publication dates establish first owner awareness, attestation generation, listing disclosure or transaction negotiation.

### Numerical observations preserved

EP = primary energy, kWhEP/m²/year; EF = final energy, kWhEF/m²/year; GES = kgCO2e/m²/year. Values below preserve source precision. Area is the source's dwelling-area field in m².

| Certificate | Archive area / EP / EF / GES | Current area / EP / EF / GES | Current climate zone and altitude category |
|---|---|---|---|
| 2148E0110193B | 15.75 / 387.553585261114 / 168.50155880918 / 12.18 | 15.8 / 320.1 / 168.5 / 12.1 | H2d; below 400 m |
| 2148E0172007N | 22 / 386.486356299116 / 168.037546217007 / 12.32 | 22 / 319.2 / 168 / 12.3 | H2d; 400–800 m |
| 2148E0258409R | 26.19 / 387 / 323 / 92 | 26.2 / 367.8 / 323 / 92 | H2d; above 800 m |

### Transparent 2024-only calculations

The final order's annex requires flooring the energy/emissions indicators and linear interpolation of area thresholds; the worse component determines the overall class. The calculation holds archived inputs fixed, assumes archived dwelling area is the relevant reference area for this attestation calculation, and uses the current altitude category as time-invariant. No 2026 energy-conversion change is applied. Final legal table: [order](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000049446315), [readable JO PDF mirror, pp.4–6](https://www.cneji.fr/wp-content/uploads/2024/04/DPE-Decret-JO-20-04-2024.pdf).

- **15.75 m²:** D/E energy threshold = `333 + 0.75 × (325 − 333) = 327`; E/F = `421 + 0.75 × (412 − 421) = 414.25`. Floored EP = 387, hence E. Floored GES = 12 gives B. Overall **E**. Using today's rounded area of 15.8 still yields E.
- **22 m²:** E/F threshold = 375; F/G = 466. Floored EP = 386, hence F. Floored GES = 12 gives C. Overall **F**.
- The third record's altitude and emissions require their own applicable-table check. It is deliberately **not assigned a 2024 treatment status** in this assessment.

These calculations were independently checked by the institutional research agent against the preserved rows and final legal table. They are predicted classifications, not observed 2024 attestations.

### Attribution: what is and is not established

**Established:** a frozen pre-reform certificate/input pathway exists for an actual sample; three exact IDs survive into today's public export; two current labels differ from the archived labels; current labels cannot simply define 2024 treatment. The first certificate's current D exceeds its reconstructed 2024 E. The second's current E would falsely suggest a 2024 upgrade when its reconstructed 2024 label remains F.

**Not established:** when an attestation was generated or used, whether an owner saw it, whether the building underwent works, whether the dwelling was rented or sold, or whether the sample represents a broader population. The third record's unchanged class does not mean its calculations were unchanged.

The [official coefficient FAQ](https://rt-re-batiment.developpement-durable.gouv.fr/faq-dpe-modification-du-facteur-de-conversion-en-a1021.html) documents the electricity primary-energy coefficient changing from 2.3 to 1.9 in January 2026. The first two records' old and current EP/EF ratios are consistent with that change. This supports a specific contamination explanation, but does not reconstruct every intermediate database operation or exclude other corrections. Surface precision also differs. The legal possibility of reclassification without works is not evidence that these particular properties experienced no works.

## 2. Bounded reproduction and hashes

SHA-256 values recorded during retrieval:

| Object | SHA-256 |
|---|---|
| BDNB historical dictionary, 95,825 bytes | `ab59d3116481177a399660ad325c043af1782872974d54a52b97b11d742447c2` |
| Lozère compressed certificate member | `9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d` |
| Decompressed historical CSV | `d1a0312c1474623f6423f67d0de150cac1019974bf346dc8fa2979c20c97d8b2` |
| Current three-record ADEME response | `cdf82b50b360f1d18aa74fabce8fd01380945f44291e649c802fe149ed6cdb4b` |

The following Python snippet reproduces the historical member and three-record query with `requests`. It refuses a server that ignores the byte range. It verifies the historical member before parsing and downloads no full ZIP. Current response ordering, metadata and values can change, so the historical table above is the record of this inspection, not a promise of identical future API output.

```python
import csv, hashlib, io, zlib
import requests

url = ('https://open-data.s3.fr-par.scw.cloud/'
       'bdnb_millesime_2023-01-a/millesime_2023-01-a_dep48/'
       'open_data_millesime_2023-01-a_dep48_csv.zip')
start, size = 33937789, 373253
end = start + size - 1
with requests.get(url, headers={'Range': f'bytes={start}-{end}',
                               'Accept-Encoding': 'identity'},
                  stream=True, timeout=45) as response:
    assert response.status_code == 206
    assert response.headers['Content-Range'].startswith(f'bytes {start}-{end}/')
    payload = response.raw.read(size + 1)
assert len(payload) == size
assert hashlib.sha256(payload).hexdigest() == (
    '9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d')
raw = zlib.decompress(payload, -15)
assert hashlib.sha256(raw).hexdigest() == (
    'd1a0312c1474623f6423f67d0de150cac1019974bf346dc8fa2979c20c97d8b2')
rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')), delimiter=';'))
ids = ['2148E0110193B', '2148E0172007N', '2148E0258409R']
fields = ['identifiant_dpe', 'date_etablissement_dpe',
          'surface_habitable_logement', 'conso_5_usages_ep_m2',
          'conso_5_usages_ef_m2', 'emission_ges_5_usages_m2', 'classe_bilan_dpe']
print('Historical rows:', len(rows))
for row in rows:
    if row['identifiant_dpe'] in ids:
        print({key: row[key] for key in fields})
params = {'size': 3, 'qs': 'numero_dpe:(' + ' OR '.join(ids) + ')',
          'select': ','.join(['numero_dpe', 'date_etablissement_dpe',
          'date_derniere_modification_dpe', 'surface_habitable_logement',
          'classe_altitude', 'zone_climatique', 'conso_5_usages_par_m2_ep',
          'conso_5_usages_par_m2_ef', 'emission_ges_5_usages_par_m2',
          'etiquette_dpe', 'etiquette_ges'])}
response = requests.get('https://data.ademe.fr/data-fair/api/v1/datasets/'
                        'dpe03existant/lines', params=params, timeout=45)
response.raise_for_status()
print(response.json()['results'])
```

The core extraction and query were executed during this investigation; this compact reproduction snippet packages those operations. It is not a new empirical pipeline. Scratch raw files remain under the system temporary research directory; the selected observations, versioned URL, offsets and hashes above provide the durable record within the requested four files.

## 3. Additional primary evidence and review depth

### DPE institutions and outcome routes

| Source | Review/access depth and what it establishes |
|---|---|
| [12 February 2024 ministry announcement](https://www.ecologie.gouv.fr/actualites/dpe-etiquettes-plus-equitables-logements-petite-surface); [13 February release](https://www.ecologie.gouv.fr/presse/gouvernement-annonce-simplification-du-diagnostic-performance-energetique) | Dated primary pages read. Announcement and simulator information precede July implementation; not individual adoption evidence. |
| [Final order](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000049446315); [JO mirror](https://www.cneji.fr/wp-content/uploads/2024/04/DPE-Decret-JO-20-04-2024.pdf) | Final PDF pp.1–7 read; direct legal access encountered 403. Confirms final rule, dates, existing-certificate attestation and threshold tables. Draft proposals were not used as the final rule. |
| [Ministry DPE guidance](https://www.ecologie.gouv.fr/politiques-publiques/diagnostic-performance-energetique-dpe); [rental rules](https://www.ecologie.gouv.fr/politiques-publiques/location-gel-loyers-passoires-energetiques) | Relevant current guidance sections read. Attaching attestation, validity, lease-based application and disclosure; current guidance is not a preserved 2024 exposure record. |
| [ADEME metadata](https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant) | Actual JSON, dictionary and change journal inspected. Metadata fetched 16:16:29 UTC, 89,336 bytes; SHA-256 `f24f593095894fcc77d327068ae21e439562e1761ee13e2b1ad61a374bc25c5f`. Public active-record view, Licence Ouverte 2.0. No first-attestation/download/disclosure field found. Private logs remain unknown. |
| [Current combined attestation template](https://rt-re-batiment.developpement-durable.gouv.fr/IMG/pdf/dpe_pef_attestation_nouvelle_etiquette_pef_petite_surface.pdf) | Both pages inspected. Combines 2024 and 2026 changes; generic establishment date cannot establish first market use. No household attestation generated. |
| [ANAH March 2024 notice](https://www.anah.gouv.fr/actualites/maprimerenov-les-textes-reglementaires-sont-publies); [landlord extension](https://www.anah.gouv.fr/presse/l-anah-reaffirme-son-engagement-en-faveur-de-la-renovation-de-l-habitat-prive); [July guide](https://www.anah.gouv.fr/sites/default/files/2024-07/Anah-FR-Guide_des_aides_20240715-WEB-pages.pdf) | Primary notices and guide pp.19–21 read. May/July policy changes and conditional F/G bonus. Does not establish the treatment of every reclassified certificate in subsidy assessment. |
| [CEREMA access portal](https://portaildf.cerema.fr/home); [access levels](https://portaildf.cerema.fr/aide/quels-sont-les-trois-niveaux); [API description](https://www.data.gouv.fr/dataservices/api-donnees-foncieres) | Public documentation reviewed. Research organizations can fall within eligible access categories, subject to authorization. Public and detailed restricted services differ. No project authorization or microdata extract obtained. |
| [CASD DPE–Fidéli product](https://www.casd.eu/source/base-dpe-dans-les-residences-principales-avec-variable-dappariement-a-fideli-et-poids-de-calage/) | Source page reviewed, not data accessed. Documents a linkage variable and weights for a particular recent certificate window. Does not supply the old-certificate cohort automatically. |
| [Fidéli training material](https://www.casd.eu/wp/wp-content/uploads/Support_Formation_FIDELI_20220607.pdf) | Relevant identifier slide reviewed. IDs in the documented version are not invariant across vintages. Current longitudinal linkage must be established rather than assumed. |
| [Notarial green-value report, 2024 transactions](https://portail.documentation.developpement-durable.gouv.fr/pub/PACOUV00268611-valeur-verte-des-logements-france-transactions-202.html); [SDES notarial processing](https://www.statistiques.developpement-durable.gouv.fr/exploitation-des-donnees-issues-des-bases-notariales-perval-bien-et-base-de-references-immobilieres) | Report methods/results and processing documentation reviewed. Label-linked transaction analysis exists; access and selection differ from public DVF. Aggregate post-reform label shares do not identify uptake or causal effects. |

### Permis de louer: institutional records versus outcomes

| Source | Review/access depth and what it establishes |
|---|---|
| [ANIL](https://www.anil.org/aj-autorisation-prealable-declaration-mise-en-location/); [Service Public](https://www.service-public.gouv.fr/particuliers/vosdroits/F34210); [ministry November 2024 FAQ](https://www.ecologie.gouv.fr/sites/default/files/documents/2024%2011%2006-FAQ-%20APML%20DML_2.pdf) | Primary/legal guidance read. APML/DML timing, covered tenancy changes, exclusions, silence rule, advance notice and local implementation. |
| [Lille 22 C 0092, 29 April 2022](https://static.lillemetropole.fr/deliberations/pdf/22_C_0092.PDF) | Seven-page primary document, particularly pp.1–3. Administrative repair/authorization statistics and qualitative assessment of delay. No causal counterfactual or application microdata. |
| [Lille 25 C 0223, 27 June 2025](https://diffuweb.lillemetropole.fr/static/nobrowse/assemblees/deliberations/25_C_0223.PDF) | Six-page primary document read. CAF matching, case handling and perimeter changes. Counts of communes across APML/DML/subdivision policies are not counts of independent authorization-policy shocks. |
| [Lille current APML polygons](https://data.lillemetropole.fr/geoserver/ogc/features/v1/collections/mel_habitat:hab_pdl_apml/items?f=application%2Fgeo%2Bjson&limit=3); [catalogue](https://www.data.gouv.fr/datasets/autorisation-prealable-a-la-mise-en-location) | **Downloaded and inspected** at 16:17:38 UTC: HTTP 200, 39,725 bytes, three returned polygons of 24 matched. Wattrelos `59650`/object 140; Armentières `59017`/141; La Madeleine `59368`/142. Geometry, object and commune IDs present; no historical treatment dates or outcomes. Catalogue Licence Ouverte 2.0. Response SHA-256 `a1c5aad91770cea4855a6126546df226f78b51c8af6a947e89d9051e124db495`; dynamic timestamp can change the hash. |
| [Blank APML form](https://www.formulaires.service-public.gouv.fr/gf/cerfa_15652.do); [blank DML form](https://www.formulaires.service-public.gouv.fr/gf/cerfa_15651.do) | Both six-page forms inspected. APML has filing/location/property fields; DML also has contract date. Neither establishes a rent series or invariant dwelling key. **Forms, not completed applications.** |
| [Aix–Marseille–Provence/Pertuis service agreement, 16 December 2021](https://deliberations.ampmetropole.fr/documents/metropole/deliberations/2021/12/16/ANNEXE/9177_04_1_a1_dirhab_CM161221_Permis_Louer_V011221.pdf) | Reporting and works-follow-up clauses, pp.4–6 and 9, read. Specifies production of relevant administrative records; no actual case extract accessed. Urban-renewal overlap is a design concern. |
| [Public LOVAC aggregate series](https://www.data.gouv.fr/datasets/logements-vacants-du-parc-prive-par-commune-departement-region-france-de-2020-a-2026) | Documentation reviewed. Commune aggregates and source changes are not a dwelling-level perimeter panel. Detailed access and longitudinal comparability remain unresolved. |

Academic references, findings and limitations are linked individually in the assessment. Full texts or selected full-text sections were inspected for Sejas-Portillo et al., Ghosh et al., Civel et al., Fuerst et al., Samuel et al., Petersen et al. (2022) and Mével. The Garel–Cheng published article, Lu–Spaenjers and Garel's July 2026 working paper were only partly accessible; conclusions about their overlap remain limited accordingly. Primary article sections were reviewed for the later licensing studies. No claim of exhaustive 2024–26 coverage is made.

## 4. Processing notes and limits

Research began at approximately 16:10 UTC. Work was brought to a close following the user's instruction to wrap up; no claim is made that two or three hours elapsed. Parallel institutional, literature and alternative-mechanism research was synthesized by the primary agent. Existing research packages were read only.

An initial bounded Paris archive prefix contained older-method DPEs and did not establish 2024 eligibility. A default comma parse initially produced an incorrect schema and was corrected to the actual semicolon delimiter before interpreting results. The smaller Lozère member then supplied the historical observations reported above. Ordinary Observatoire requests encountered a browser challenge; a separate XML route returned 504. Those failures were not treated as proof that all historical data were unavailable. Some publisher/legal full-text routes returned 403, so review depth is explicitly limited or a final-document mirror identified.

No large national download, causal regression, household attestation generation, external contact, paid access, dashboard or deployment occurred. No access to restricted housing microdata is implied. The investigation establishes a promising route and a concrete next uncertainty; it does not establish an economic effect.

## 5. Stage B evidence — 26 October and 10 November 2026

### Observed linkage, and its correct grain

On 26 October at 12:49 UTC, a bounded byte-range extraction retrieved the **125,980-byte compressed** `csv/rel_batiment_groupe_dpe_logement.csv` member from the same Lozère archive used above. It decompressed to 671,986 bytes. Its seven columns are `batiment_groupe_id`, `identifiant_dpe`, `code_departement_insee`, `cle_interop_adr`, `adresse_brut`, `adresse_geocodee`, and `fiabilite_geocodage`. It contains no individual fiscal dwelling identifier or occupancy observation.

The 10 November local audit reconciled all records with the earlier certificate table:

| Check | Actual result | Interpretation |
|---|---:|---|
| Certificate rows / distinct certificate IDs | 3,429 / 3,429 | Unique certificates; distinct dwellings are not counted. |
| Relation rows / distinct certificate–building-group pairs | 4,339 / 4,339 | No duplicate pairs, but not a one-to-one join. |
| Distinct IDs in relation table / building groups | 3,429 / 2,484 | All certificate IDs have a relation. |
| 2021-method apartment certificates with area >0 and ≤40 m² | 318 | The previously reported diagnostic population. |
| Certificates linked to 1 / 2 / 3 / 4 groups | 246 / 63 / 8 / 1 | **72/318 (22.6%)** have multiple building-group links. |
| Rows after joining this small-certificate cohort to relations | 400 | Counting rows would inflate certificate contributions by 82, or 25.8%. |
| Small certificates with a Mende address-key candidate | 135 | A possible bounded local cohort exists; rental status and unique dwellings remain unknown. |

Python set/count logic and a separate SQLite `COUNT(DISTINCT building)` query agreed on the degree distribution. Multiple links are a relationship-resolution issue, not proof that any particular certificate is erroneous. Even the 246 single-group cases are not automatically unique apartment matches.

The additional three-record ADEME query on **26 October 12:49:21 UTC** found:

| Certificate | Historical building group | Historical and returned BAN key agree | Returned RNB ID | Returned floor | Position/unit complement |
|---|---|---|---|---|---|
| 2148E0110193B | bdnb-bg-JN1P-DYXY-LWFP | `48095_0570_00003` | `4NPMCTYANN8W` | Missing | Both missing |
| 2148E0172007N | bdnb-bg-X4UU-CXQA-W4YG | `48095_0875_00027` | Missing | Missing | Both missing |
| 2148E0258409R | bdnb-bg-SXBF-M85H-LZSM | `48140_0920_00123` | `SS8TMYSXRF53` | 0 | Both missing |

The respective historical groups contain four, seven and two distinct certificate IDs. These may include different apartments and repeat certificates; they are **not apartment counts**. Source geocoding quality is “très fiable” for all three, which concerns location rather than individual dwelling identity. The inspected ADEME schema offers certificate, building, address and some unit-description fields, but no public `idlocal`/fiscal dwelling key was identified. Two building IDs and one floor value do not settle the apartment match.

**No occupancy microdata were accessed. The twenty-dwelling match rate is not available, rather than zero.** These three rows test only the public certificate/address/building pathway.

### Outcome freshness: a demonstrated measurement obstacle

**B1 — [CEREMA CCTHP methodology](https://doc-datafoncier.cerema.fr/doc/guide/ff/ccthp-occupation-du-local-dhabitation), full relevant method read and refreshed 10 November.** Updating deteriorated following the housing-tax reform. The 2025 correction preserves vacancy identified in 1767biscom, retains non-vacant raw codes, carries forward a non-vacant 2024 code in some inconsistent-vacancy cases, and assigns NULL in remaining cases. It is partial and limited to 2025. Historically the field also involved an approximately one-year lag.

**Analytical implication:** a repeated rental code can reflect administrative persistence. Access to the corrected file would not establish fresh rental retention. Its documented correction addresses vacancy inconsistencies, not a complete new enumeration of rental versus owner occupation. This is a limitation of this outcome route; it does not establish that every record is wrong or that a validated subset is impossible.

**B2 — [CEREMA Q&A, 5 February 2026, p.1](https://datafoncier.cerema.fr/sites/datafoncier/files/inline-files/RDV%20DF%2010%20-%20QR_1.pdf), downloaded and reread.** Corrected occupancy access is limited to LOVAC-entitled actors; other actors need an agreement with an eligible organization. Ordinary FF access does not confer it. The same document identifies RNB as a building identifier. These access and grain distinctions remain relevant to the proposed test.

**B3 — [ONRE, housing energy classes at 1 January 2025](https://www.statistiques.developpement-durable.gouv.fr/media/8813/download?inline=), November 2025 report, pp.2 and 5 checked.** The report explicitly dates occupancy status to **1 January 2022**, although its energy-stock estimates concern 2025. The post-reform DPE window is therefore not evidence of post-reform tenure. This is suitable stock-classification evidence, not observed rental retention after July 2024.

### Alternatives: what was actually established

**B4 — [CASD Fidéli source catalogue](https://www.casd.eu/en/source/housing-and-individual-demographic-file/), live HTML retrieved 10 November.** Available products listed are 2015–2024. No 2025 product was listed. This is not proof that no newer file exists elsewhere. A linked 2024 DOI (`10.34724/CASD.295.6455.V1`) returned DOI-not-found; a usable recent layout or post-July-2024 observation was not independently established through that route. No access request was sent. Reference dates must be verified from actual variables rather than inferred from a release-year label.

**B5 — [CASD weighted DPE–Fidéli product](https://www.casd.eu/source/base-dpe-dans-les-residences-principales-avec-variable-dappariement-a-fideli-et-poids-de-calage/), live source description retrieved 10 November.** The documented DPE window is October 2024–March 2025. It does not document a longitudinal tenure panel covering the old-certificate stock. Calibration weights do not supply the missing histories of units that never recertify.

A targeted refresh also encountered the [14 October 2026 Senate report](https://www.senat.fr/rap/l26-047/l26-0475.html), which discusses proposed improvements to GMBI collection/sharing. Legislative proposals are not a delivered research extract. No newly usable GMBI research endpoint was established. This bounded check does not assert the absence of every legal or institutional access route.

The closest Civel et al. paper's existing PDF was reread at its dataset appendix: it uses earlier occupancy vintages and a matching procedure rather than a universal DPE–dwelling key. Its ability to study an earlier tightening does not establish a clean 2024–25 outcome series for this reform.

### New provenance and reproduction

The original Lozère archive URL in section 1 also contains the relation member. Compressed data start **138242**, length **125980**; SHA-256 `fb7ed04c07ec5e4211ab6366c4161a036fdac323ee5596765999c995d68d91a0`. Decompressed SHA-256: `ed91669368fca27ad9a7b60114418fc19d5f42af1f82760b1931d3cd48041817`.

The following extends section 2's reproduction snippet, reusing its historical `rows` and archive `url`. It reproduces the key join result from bounded public bytes:

```python
from collections import defaultdict, Counter
start, size = 138242, 125980
with requests.get(url, headers={'Range': f'bytes={start}-{start+size-1}',
                               'Accept-Encoding': 'identity'},
                  stream=True, timeout=45) as response:
    assert response.status_code == 206
    assert response.headers['Content-Range'].startswith(
        f'bytes {start}-{start+size-1}/')
    payload = response.raw.read(size + 1)
assert len(payload) == size
assert hashlib.sha256(payload).hexdigest() == (
    'fb7ed04c07ec5e4211ab6366c4161a036fdac323ee5596765999c995d68d91a0')
relation_raw = zlib.decompress(payload, -15)
assert hashlib.sha256(relation_raw).hexdigest() == (
    'ed91669368fca27ad9a7b60114418fc19d5f42af1f82760b1931d3cd48041817')
relations = list(csv.DictReader(io.StringIO(
    relation_raw.decode('utf-8-sig')), delimiter=';'))
groups = defaultdict(set)
for record in relations:
    groups[record['identifiant_dpe']].add(record['batiment_groupe_id'])
small = [r for r in rows if r['arrete_2021'] == '1'
         and r['type_batiment_dpe'] == 'appartement'
         and r['surface_habitable_logement']
         and 0 < float(r['surface_habitable_logement']) <= 40]
degrees = Counter(len(groups[r['identifiant_dpe']]) for r in small)
assert degrees == {1: 246, 2: 63, 3: 8, 4: 1}
print(len(small), degrees, sum(k*v for k, v in degrees.items()))
```

The October linkage API call used the same three-ID `qs` as section 2 and selected `numero_dpe`, `numero_dpe_remplace`, `id_rnb`, `numero_rpls_logement`, `identifiant_ban`, `adresse_ban`, `nom_commune_ban`, `code_insee_ban`, `numero_etage_appartement`, `position_logement_dans_immeuble`, `complement_adresse_batiment`, `complement_adresse_logement`, and `surface_habitable_logement`. Response: 1,268 bytes, SHA-256 `f957004c28d13a558bc85c8cecd7a72266b3794a8d7e4a1cf27ab949b33947e5`. Its values are an October snapshot, not freshly queried November observations.

Fresh document retrievals on **10 November, 13:43 UTC**, all HTTP 200, with decoded-body hashes:

| Source | Bytes | SHA-256 |
|---|---:|---|
| B1 methodology HTML | 87,767 | `311b16c0382453a1ee26f117c00af1282f6d3d771c51a1e640e207c9dbbbff11` |
| B2 access Q&A PDF | 153,412 | `d7ee620925c9e162d27ef58c8ab1d306168ea0f5f051379d09554bad3250c381` |
| B3 ONRE PDF | 438,170 | `50c12246a0c7fbb581304ab082ce0557ed515a11de718b45d752a135c3fce788` |
| B4 Fidéli catalogue HTML | 217,658 | `2b484deaff6cd2b707d0fa26dcfa6b669c6b9fc5299d0c2159bd02fae543778e` |
| B5 DPE–Fidéli catalogue HTML | 120,465 | `7b659e9fc2ee57ecf1bc9a809a224634c282de3c0909010e6b101d30d17bc0a5` |

CASD responses required gzip decoding before text inspection; hashes above refer to decoded content. The ONRE PDF matches the October file hash. HTML wrappers can change without a substantive data change. Scratch raw files and checks remain in `research_discovery_20261026` and `research_discovery_20261110` beneath the system temporary directory; the tables, exact source references, hashes and reproduction code here preserve the key evidence in the canonical output.

The public-source audit is complete to this bounded scope. The authorized outcome extraction and twenty-dwelling test remain **pending**, not passed. No additional agents, institutional contact, paid access, regression or full empirical implementation were used during the resumed work.

The user confirmed on 10 November that no relevant institutional access is currently confirmed. This is a project-specific access dependency, not an institutional denial or proof that the datasets cannot be obtained. The dev-data-toolkit's grain, join, provenance and analytical-validity checks, together with the scoped analyze-data-quality workflow, guided this audit. The reports retain the Stage A economic recommendation while correcting the proposed outcome pathway.
