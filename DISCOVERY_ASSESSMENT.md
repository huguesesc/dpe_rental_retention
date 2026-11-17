# Discovery assessment: administrative classifications and housing use

Initial research: 25 October 2026. Updated **10 November 2026** with the resumed Stage B data audit. This is a focused discovery assessment, not a causal study or an exhaustive literature review. The revised discovery criteria govern this assessment; the earlier tournament's paper-readiness gates do not.

| Candidate | Discovery verdict | Empirical readiness | Recommendation |
|---|---|---|---|
| A. Small-dwelling DPE reclassification | **GO** | **NOT YET ESTABLISHED** | Resolve the demonstrated outcome-data problem before the twenty-dwelling test. |
| B. *Permis de louer*: preventive rental-quality enforcement | **GO** | **NOT YET ESTABLISHED** | Retain as the second direction; do not launch it concurrently. |

## Stage B update — 10 November 2026

The historical-input discovery remains valid, and a further bounded archive extraction establishes address/building links for the three certificates. A full check of the already downloaded small-apartment cohort finds **72 of 318 certificates linked to multiple building groups**. A direct join creates 400 rows from 318 certificates. These are certificate-to-building relationships, not unique dwelling matches or independent economic observations.

The outcome problem is more substantive than a missing login. CEREMA's documented 2025 occupancy repair does not establish a fresh rental-status observation for every dwelling. The proposed use of ordinary Fichiers fonciers/DV3F occupancy as a ready-made pre/post rental panel is therefore unsupported. Restricted access alone would not resolve the measurement issue. The separate access restriction and repair method are documented in [EVIDENCE_AND_SOURCES.md, Stage B evidence](EVIDENCE_AND_SOURCES.md#5-stage-b-evidence--26-october-and-10-november-2026).

Fidéli remains a plausible alternative, but an authorized, suitable post-reform extract and its longitudinal linkage have not been verified. No rental-status transitions were observed. The twenty-dwelling pilot was **not executed**, so no match-success percentage or treatment effect is reported. This is a demonstrated problem with the proposed outcome route, not evidence that the economic mechanism is uninteresting or that every alternative is infeasible.

The next test remains the certificate-to-housing-use audit, with an explicit prerequisite: obtain a schema and authorized sample that distinguish freshly observed status from carried-forward or imputed status. The revised protocol is in [NEXT_FEASIBILITY_TESTS.md](NEXT_FEASIBILITY_TESTS.md). Switching automatically to *permis de louer* would not avoid its own need for actual occupancy outcomes.

## A. DPE reclassification: does regulatory relief preserve rental housing?

### Economic question and importance

**When an existing small dwelling can obtain a better official energy classification without renovation, does the resulting regulatory relief preserve long-term rental use, or does it mainly change the property's value and the owner's investment incentives?**

The primary behavioral outcome worth pursuing is continued or resumed long-term rental use, as distinct from owner occupation, vacancy, secondary use or sale. Sale is a separate event: a landlord-to-landlord sale need not remove a rental dwelling.

This matters because energy standards combine environmental objectives with housing-supply constraints. Correcting a classification rule can reduce compliance costs and prevent withdrawal of usable homes, while also weakening incentives to improve their physical performance. The direction and welfare balance are not predetermined. A rise in the market value of affected property would not, by itself, establish better housing access or social welfare.

### What the institution changes

The final order was signed on 25 March 2024, published on 20 April and effective from 1 July. It changed classification thresholds for small dwellings. For eligible pre-existing certificates issued under the July 2021 method, an ADEME attestation can replace the label while leaving the original diagnostic calculations intact. Obtaining it does not require a new diagnostic visit or physical improvement. Without the attestation, the original certificate remains valid. Any person can download the attestation; generation would therefore not necessarily establish owner adoption. See [the final order, article 3](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000049448815) and [ministry operational guidance](https://www.ecologie.gouv.fr/politiques-publiques/diagnostic-performance-energetique-dpe).

The economically relevant treatment is not a generic one-letter improvement. Assuming a valid revised label is invoked, metropolitan rental rules imply the following distinctions. Lease timing, enforcement and other rent controls still matter. [Ministry rental FAQ](https://www.ecologie.gouv.fr/politiques-publiques/location-gel-loyers-passoires-energetiques)

| Transition | Immediate class-based rent restriction | Energy-decency schedule | Main potential response |
|---|---|---|---|
| G to F | F/G rent freeze remains | G's 2025 deadline becomes F's 2028 deadline | Deferral of near-term compliance; possible rental retention. |
| F to E | Leaves the F/G rent-freeze category | 2028 becomes 2034 | Rent-setting flexibility, subject to other rules, and a longer compliance horizon. |
| G to E | Leaves F/G | 2025 becomes 2034 | Both channels. |
| E to D | Neither label is F/G | Leaves the E-class 2034 deadline under this schedule | Longer-run regulatory option value as well as a different label. |
| No label change | Current category unchanged | Current deadline unchanged | Relaxed thresholds may still reduce the work needed to reach a better future category. |

These deadlines apply through relevant new, renewed or tacitly renewed leases. They are not dates on which all affected tenancies end or all dwellings disappear. An F-to-E transition removes one legal impediment to rent increases; it does not authorize unconstrained increases or retrospective recovery of missed increases.

### Three mechanisms that must remain separate

**Rental eligibility and participation — strongest primary mechanism.** A change in the expected cost and timing of compliance changes the return to remaining a landlord, renovating, selling or changing use. G-to-F relief is particularly relevant to the 2025 deadline; F-to-E relief also changes the rent-freeze category. Regulatory relief need not reverse the response to a tightening: earlier works, sales and changes of use can be costly to undo.

**Housing-market capitalization — a useful secondary outcome.** A better label could change beliefs or attention, expected rental income, future compliance expenditure and resale options. A price response would combine these channels. Even a buyer intending to occupy the dwelling can value its future rental option. This is therefore not automatically a pure-information experiment, and owner occupiers are not automatically a regulation-free comparison group.

**Renovation incentives — an important trade-off, harder to measure.** Reduced compliance pressure could delay work. Conversely, a lower remaining cost of reaching a target class or altered financing incentives could encourage some investments. New certificates and label upgrades are not reliable measures of physical work on their own. The reform coincided with changes to MaPrimeRénov': simplified access from May and an extension of the accompanied pathway to additional landlord groups in July. The July guide also contains a bonus linked to leaving F/G. How a 2024 attestation interacts with the audit used for a particular subsidy remains unverified. [ANAH March notice](https://www.anah.gouv.fr/actualites/maprimerenov-les-textes-reglementaires-sont-publies), [July guide, pp.19–21](https://www.anah.gouv.fr/sites/default/files/2024-07/Anah-FR-Guide_des_aides_20240715-WEB-pages.pdf)

### Existing knowledge and the potential contribution

The closest research already goes well beyond documenting a correlation between energy labels and prices.

| Study and review depth | What it establishes or investigates | Implication for this project |
|---|---|---|
| Sejas-Portillo, Moro and Stowasser (2025), AEJ: Applied; selected full-paper sections | English/Welsh label thresholds, transaction prices and subsequent efficiency investments; discontinuity-based evidence of category effects. | Label salience and investment responses are established research questions. [Paper](https://eprints.gla.ac.uk/341887/1/341887.pdf) |
| Ghosh, McConnell and Millán-Quijano (2026), IFS WP26/32; selected full-paper sections | A UK change in marketing disclosure prominence, using transaction data and differences across label groups. | Information presentation and disclosure timing are already serious competitors. [Paper](https://ifs.org.uk/sites/default/files/2026-05/WP202632-Information-disclosure-and-the-valuation-of-energy-efficiency-in-housing-markets.pdf) |
| Garel and Cheng (2026), JEEM; publisher abstract and section extracts, not the full paper | French rental-standard announcement and capitalization into house prices, using 2014–24 transactions. | Neither France nor the capitalization of rental restrictions is a new contribution. [Published article](https://doi.org/10.1016/j.jeem.2026.103412) |
| Civel, Creti, Fack and Herrera-Araujo (2026), CEC WP03; full PDF, selected methods/results | French apartments, rental status and sales; combines housing-demand analysis with evidence of rental withdrawal around the tightening. Authors discuss limitations to causal interpretation. | This is the nearest competitor for rental participation. Its occupancy and linkage construction also provides a concrete data pathway. [Paper](https://www.chaireeconomieduclimat.org/wp-content/uploads/2026/04/WP_03-2026_The-effect-of-phasing-out-energy-inefficient-dwellings-from-the-housing-market-a-housing.pdf) |
| Fuerst, Huang and Sheppard (2026), Energy Policy; accepted manuscript | UK minimum standards, advertised rents and sales. It finds no clear rent effect and a small sales response in its design. | Neither a higher rent nor a sale can be presumed to measure a supply reduction. [Manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/31a6c1e5-e040-49a9-80c6-dea30765dbb3/content) |
| Lu and Spaenjers (2025), Real Estate Economics; abstract/author materials | French label misreporting, bunching and pricing heuristics, including asking prices. | Certification behavior and seller pricing can generate apparent label effects. [Article](https://doi.org/10.1111/1540-6229.12535) |
| Garel (July 2026), working paper; abstract/author listing only | The 2021 introduction of binding emissions in French certificates and price capitalization. | Administrative metric changes themselves are not an untouched research topic. [Working paper](https://ssrn.com/abstract=7040238) |

The **potential incremental contribution** is narrower: how relief from an energy constraint affects actual housing use among already-certified small dwellings, and whether adjustment to relief differs from adjustment to tightening. It would distinguish retaining housing from merely changing its administrative category. This could matter for designing corrections and exemptions without overstating their supply effects. It is a research hypothesis, not a verified originality claim. A study that merely reports a post-2024 price premium would face much stronger competition.

### What the data investigation actually established

A bounded extraction of the historical BDNB archive recovered 3,429 certificate records in Lozère, including 1,849 under the 2021 method and 318 small-apartment certificate records. Three archived F certificates matched today's ADEME records by certificate number. Today's labels are D, E and F. Holding archived inputs fixed, the 2024-only calculation yields E for the first and F for the second; the third was not recalculated. Thus one current comparison would overstate a 2024 upgrade and another would falsely attribute an upgrade to 2024. The exact rows, calculations, dates, hashes and limits are in [EVIDENCE_AND_SOURCES.md](EVIDENCE_AND_SOURCES.md).

This is a substantive improvement in feasibility: pre-reform certificate inputs are recoverable for a real sample. It is **not** a dwelling-level outcome panel, an attestation history, or evidence that either owner reacted. The archive has a September 2023 source vintage; it is not necessarily the exact original state at certificate issuance in 2021. Lozère was chosen for a small archive component, not as a representative rental market.

| Information needed | Realistic route | Current evidence/access status |
|---|---|---|
| Frozen label, energy inputs, area and certificate ID | Versioned BDNB 2023-01.a | **Downloaded and inspected** for the bounded Lozère component. |
| Current certificate values | ADEME API | **Downloaded and inspected**, three exact matches. Current values mix vintages. |
| Dwelling use before and after reform, including non-sellers | A validated, authorized occupancy source; potentially Fidéli or detailed administrative/management records | **No outcome observations accessed.** The resumed audit documents a serious break in the proposed Fichiers fonciers occupancy route; the existence of older research using it does not validate a 2024–25 panel. |
| Sales and prices | Public DVF; richer DV3F or notarial data under access conditions | Public sale route documented; no new transaction sample collected. Public DVF does not establish rental use or disclosure timing. |
| Advertised or contractual rents and first disclosure | Listing archives, lease records, richer research-access files | **Unverified** for the needed cohort. No usable sample obtained. |
| Physical renovations | Works/subsidy records or validated technical evidence | **Unverified** at the matched dwelling level. Repeat DPEs alone are insufficient. |

The CASD documents a DPE–Fidéli linkage product, but its stated October 2024–March 2025 certificate window is not a ready-made panel of the pre-reform stock. A dataset containing only new post-reform certificates would select on market activity and investment. [CASD source](https://www.casd.eu/source/base-dpe-dans-les-residences-principales-avec-variable-dappariement-a-fideli-et-poids-de-calage/)

### Timing, identification possibilities and uncertainty

The public announcement was on 12 February 2024; a ministry release the following day described a simulator available before formal attestation generation. Prior institutional discussion existed in 2023. July is therefore not a defensible universal first-information date. Certificate issuance, attestation generation, first advertisement, accepted offer, preliminary contract, final deed and lease renewal must remain distinct. The inspected public API contains no individual first-attestation or disclosure date. A current “last modification” date is an administrative update, not exposure. [Announcement](https://www.ecologie.gouv.fr/actualites/dpe-etiquettes-plus-equitables-logements-petite-surface), [simulator release](https://www.ecologie.gouv.fr/presse/gouvernement-annonce-simplification-du-diagnostic-performance-energetique)

An eventual panel comparison could define eligibility mechanically from frozen inputs, then follow housing use in cohorts with different predicted relief. This would avoid selecting treated units because their owners obtained a new certificate. Event studies or differences in changes could be informative if pre-reform behavior, timing and comparison units support them. Eligibility is correlated with size, fuel, efficiency and location; it is not randomly assigned. More controls do not settle that problem. The 40 m² boundary is not the default design.

Unchanged-label small units also benefit from relaxed thresholds for future renovations. Comparing them with immediate label changers would therefore target the incremental effect of immediate reclassification, not necessarily the total policy. New-label adoption is endogenous. The 2025 G deadline, simultaneous subsidy reforms and the 2026 electricity coefficient change further complicate interpretation. Annual use records could support an eligibility-based analysis, but not precise individual disclosure effects.

**Next test:** determine whether a small, preselected certificate cohort can be linked to actual pre/post dwelling use, including properties with no new sale or DPE. The resumed audit shows why the observation source and its freshness must be established before expanding that sample. The single operational test is specified in [NEXT_FEASIBILITY_TESTS.md](NEXT_FEASIBILITY_TESTS.md).

## B. Permis de louer: better housing through repair or through selection?

### Economic question, mechanism and importance

**When a landlord must obtain permission before a new letting, does enforcement produce repairs followed by re-letting, or does part of the apparent quality improvement reflect withdrawal or letting outside the authorization process?**

France already has housing-decency obligations. The institutional change is earlier detection and enforcement, with the burden of establishing compliance shifted toward the owner before a new tenancy. It can improve safety and tenant protection, but can also introduce costs, delay or incentives to avoid the process. These responses must be measured rather than assumed.

The key distinction is between prior authorization (*APML*) and declaration after letting (*DML*). DML is due within 15 days after signature; APML precedes letting. Relevant new lettings and tenant changes are covered, while renewals and tacit continuations are generally excluded. HLM housing and specified state-convention housing are excluded; receiving a CAF housing benefit alone is not a general exemption. A one-month silence rule can produce tacit authorization. Lack of authorization does not automatically invalidate a lease. [ANIL institutional account](https://www.anil.org/aj-autorisation-prealable-declaration-mise-en-location/), [Service Public](https://www.service-public.gouv.fr/particuliers/vosdroits/F34210)

The turnover trigger is economically distinctive: frequently re-let properties face more opportunities for screening, while incumbent tenants may remain in unscreened housing. Turnover can itself respond to regulation, so restricting analysis to observed post-policy new tenants would create selection. APML and DML are not clean “inspection versus no inspection” categories; implementation and inspections vary.

### Existing knowledge and possible contribution

| Closest study and review depth | What is already known | Remaining opening |
|---|---|---|
| Samuel, Schwartz and Tan (2021), Contemporary Economic Policy; author manuscript | Baltimore registration/vacancy data and a calibrated model examine quality, rents and informal housing. The counterfactual simulations are not a quasi-experiment. [Paper](https://kerrymtan.github.io/econ/research/InformalHousing_SamuelSchwartzTan.pdf) | Generic quality-versus-informality trade-offs are established; a new study needs actual transitions. |
| Petersen et al. (2022), BMJ Open; full paper | London selective licensing, matched staggered comparisons and area outcomes. Some favorable area findings are sensitive to excluding Olympic Newham; turnover and composition complicate interpretation. [Paper](https://researchonline.lshtm.ac.uk/id/eprint/4669152/1/Petersen_etal_2022_Impact-of-selective-licensing-schemes.pdf) | Follow the same properties and, where possible, occupants rather than equating better area averages with repairs. |
| Mével (2024), Métropolitiques; full article | French interviews across 12 authorities describe preventive enforcement and the changed burden of proof. [Article](https://metropolitics.org/IMG/pdf/met_mevel.pdf) | French institutional novelty alone is insufficient; economic outcomes remain the useful extension. |
| Cowan and Marsh (online 2025), Housing Studies; primary article sections | UK licensing implementation varies with local capacity and practice. [Article](https://www.tandfonline.com/doi/full/10.1080/02673037.2025.2591792) | Legal adoption is not an adequate measure of enforcement intensity. |
| Petersen et al. (2026), Environment and Planning B; primary article sections | Licensing adoption is selective across local authorities. [Article](https://journals.sagepub.com/doi/10.1177/23998083251411371) | Staggered adoption does not establish exogenous assignment. |

A useful contribution could measure the sequence **initial condition → required repair → verified repair → authorization → actual letting**, together with properties that leave the observed process. This would separate genuine improvement from selection and identify whom turnover-based enforcement misses. A careful descriptive contribution is plausible before a causal design is established.

### Concrete outcome pathways and evidence

Lille Métropole's April 2022 deliberation reports more than 900 dwellings brought into conformity and subsequent authorization after works for 57% of refusals. It also states that professionals' feared slowdown had not materialized. These are administrative assessments, not independently audited causal effects. They support a real repair mechanism and warn against presuming that licensing necessarily reduces supply. [Deliberation 22 C 0092, pp.1–3](https://static.lillemetropole.fr/deliberations/pdf/22_C_0092.PDF)

The June 2025 deliberation documents case management and matching with CAF information to identify some non-applicants. This makes a broader outcome pathway plausible, though CAF matching cannot by itself enumerate all rentals. [Deliberation 25 C 0223](https://diffuweb.lillemetropole.fr/static/nobrowse/assemblees/deliberations/25_C_0223.PDF)

A three-polygon Lille API sample was actually downloaded and inspected: it contains commune identifiers and geometry, but no historical adoption dates or outcomes. The national blank APML form contains location and filing information but no realized lease date or rent; the DML form adds the contract date. Neither blank form provides a national invariant dwelling key. An Aix–Marseille–Provence service agreement requires follow-up reporting on decisions, visits and verified works. This establishes that relevant records can be produced, not that a research microdataset is publicly downloadable. Sources and exact access statuses are recorded in [EVIDENCE_AND_SOURCES.md](EVIDENCE_AND_SOURCES.md).

The ideal outcomes are completed repairs, actual days without occupancy, subsequent rental use and rent paid. Processing days are not vacancy days; approval is not a signed lease; fewer recorded violations can reflect less inspection; disappearance from the file is an unknown destination. Unlicensed letting is not synonymous with untaxed activity or an invalid tenancy. Detailed case records and an independent occupancy denominator are both needed.

### Identification possibilities and remaining uncertainty

An initial transition audit could establish useful descriptive facts. Later perimeter expansions or staggered implementation could support comparative panels if comparable areas, credible pre-trends and complete outcome coverage can be established. These are possibilities, not identified natural experiments. Localities target degraded housing; implementation follows local capacity and political choice; at least six months' advance notice permits anticipation. Urban renewal, DPE standards, anti-subdivision measures and spillovers into neighboring areas can coincide with licensing. Apartment vintage restrictions do not automatically supply a credible discontinuity. [Ministry implementation FAQ](https://www.ecologie.gouv.fr/sites/default/files/documents/2024%2011%2006-FAQ-%20APML%20DML_2.pdf)

The next useful investigation for this reserve candidate would be whether old application cohorts can be followed from repair requirements to actual occupancy, retaining refusals, incomplete files and known non-applicants. That investigation has not been launched. Outcome access and unit linkage are unverified; no denial of access or evidence of project infeasibility has been established.

## Comparative judgment and uncertainty labels

DPE has the stronger immediate Stage B case because a national rule creates reconstructible, differentiated relief for an existing certificate cohort, and the historical-input pathway has now been demonstrated. Permis de louer has a coherent enforcement mechanism and tangible administrative activity, but both treatment histories and usable outcome records require more local reconstruction. Neither has earned a paper-level GO.

| Status | Correct application here |
|---|---|
| **Unknown** | Individual DPE awareness/disclosure timing; the practical availability of an alternative occupancy extract with genuinely updated status. |
| **Unverified** | Certificate-to-individual-dwelling linkage; suitable post-reform Fidéli observations; linked licensing-to-lease records. Plausible routes remain, but the required microdata were not inspected. |
| **Blocked in a particular route** | The public DPE export cannot supply first-attestation/disclosure timing. Ordinary CCTHP cannot be assumed to provide fresh post-reform rental status. No authorized outcome extract has been established for the twenty-dwelling test. |
| **Infeasible** | No whole candidate is classified this way on the available evidence. A public-only, precisely timed information-exposure study is not currently supported. |

Licence IV remains an untested exploratory lead; it was not made the automatic alternative. No previously rejected flood or Montignac design was reopened.
