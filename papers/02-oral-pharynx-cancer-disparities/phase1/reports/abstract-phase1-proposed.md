# Paper 02 abstract, Phase 1 proposed revision

Proposed only. It does not replace draft-v3. Needs independent review and Jake's typed approval before any use.

## Abstract

**Title:** Lower Incidence but Similar Mortality for Oral Cavity and Pharynx Cancer in Black Mississippians: An Ecological Comparison With Neighboring States

**Background:** Black residents of Mississippi are diagnosed with oral cavity and pharynx cancer less often than White residents, which would be expected to bring lower mortality. A PubMed search found no population-based, race-stratified analysis of its incidence, stage, and mortality in Mississippi. The primary aim was to compare these measures by race in Mississippi, neighboring states, and the US; the secondary aim was to describe how county late-stage share relates to dentist and primary care physician supply.

**Methods:** This ecological analysis used public aggregate data. State Cancer Profiles supplied age-adjusted incidence and stage (2019–2023) and mortality (2020–2024) for Black and White non-Hispanic residents of Mississippi, Alabama, Arkansas, Louisiana, Tennessee, and the US. U.S. Cancer Statistics supplied exact counts and single-year rates. Late stage was regional or distant. The mortality-to-incidence ratio (M:I) divided mortality by incidence. Rate ratios (RRs) and approximate 95% confidence intervals (CIs) were derived from published CIs, unadjusted for multiple comparisons. Spearman correlation related county late-stage share to dentists per 10,000 and primary care physicians per 100,000.

**Results:** Incidence was lower in Black than White Mississippians (9.5 vs 15.6 per 100,000; 595 vs 1,852 cases; RR, 0.61; 95% CI, 0.55–0.67) but similar mortality (3.7 vs 3.5; 228 vs 438 deaths; RR, 1.06; 95% CI, 0.89–1.25). The M:I was 0.39 vs 0.22, higher for Black residents in each year 2019–2023. Late-stage diagnosis was more common in Black residents (73.1% vs 64.8% of all cases, including unstaged cases; ratio, 1.13; 95% CI, 1.06–1.20). Incidence RRs were similar across areas (0.57–0.70). The mortality RR was higher in Mississippi than in the US (0.80; ratio of RRs, 1.32; 95% CI, 1.11–1.57) and Alabama (0.68), and did not differ from Arkansas (1.00), Louisiana (0.94), or, after Bonferroni correction, Tennessee (0.76). Of 82 counties, 34 had a published late-stage share (72.9% of residents); the other 48 were more rural, poorer, and more Black, with fewer dentists (median 2.2 vs 3.2 per 10,000). In the 34 counties, fewer dentists (rho, −0.51; 95% CI, −0.74 to −0.19) and fewer primary care physicians (rho, −0.45; 95% CI, −0.70 to −0.12) correlated with higher late-stage share. A count-weighted model adjusted for child poverty and nonmetro status was imprecise (−1.24 percentage points per dentist per 10,000; 95% CI, −2.75 to 0.27), as was the unadjusted weighted model. County incidence did not differ by metro status (count-weighted difference, 1.10 per 100,000; 95% CI, −0.36 to 2.56).

**Conclusions:** In Mississippi, lower incidence in Black residents was not matched by lower mortality, unlike the national pattern. Counties with fewer clinicians had higher late-stage share, but the adjusted estimate was imprecise and the most rural counties lacked data. The M:I compares rates from different periods and is not survival, and county associations do not apply to individuals. Subsite, papillomavirus status, and treatment were unmeasured. Individual-level registry data are needed to test whether stage and access to care explain the mortality gap.

## Proposed changes vs draft-v3 (draft-v3.md is unchanged)

Every number retained from draft-v3 is unchanged. **Removed:** men's M:I 0.44/0.24; the median county incidence 14.6 vs 13.9 and "54 counties" (the metro vs nonmetro difference 1.10, −0.36 to 2.56 is kept); the 72% tobacco or alcohol figure; the "about 435 of 595" and "about 1,200 of 1,850" late-stage counts. **Changed:** case and death counts (item 6). Each change and its reason:

1. **Title:** "An Ecological Analysis" becomes "An Ecological Comparison With Neighboring States". Reason: names the design and the new benchmarking (Workstream 2).
2. **Background, search claim:** "PubMed title searches found no Mississippi race-stratified analysis" becomes "A PubMed search found no population-based, race-stratified analysis". Reason: the Workstream 6 search used title and abstract fields with saved strings; the one Mississippi head and neck cancer study found (PMID 41776941) is a single-center surgical cohort, so "population-based" is the accurate limit. The search log is in `ws6_pubmed_log.md`.
3. **Background, cuts:** removes the tobacco and alcohol sentence (72%) and the national survival sentence. Reason: word budget; both suit the manuscript Introduction.
4. **Aims:** a primary aim (racial disparities in incidence, stage and mortality, with comparison areas) and a secondary aim (county clinician supply and late-stage share), following the Phase 1 plan.
5. **Methods:** adds Alabama, Arkansas, Louisiana, Tennessee, the US and U.S. Cancer Statistics (exact counts, single-year rates); keeps "approximate" for the CIs and adds "unadjusted for multiple comparisons". Dropped: "82 counties", the names Area Health Resources Files and County Health Rankings, the sentence that case counts were five times the average annual counts (exact counts now), the rule that cells under 16 cases are suppressed, and "in counties with a published share" (stated in Results). Reason: new analyses; word budget. All of this remains in the manuscript Methods.
6. **Counts:** "about 595 vs 1,850 cases" becomes "595 vs 1,852 cases" and "about 230 vs 440 deaths" becomes "228 vs 438 deaths". Reason: exact 5-year counts from U.S. Cancer Statistics (Workstream 1). Changes printed numbers, so it needs Jake's typed confirmation.
7. **Late stage:** "about 435 of 595 vs 1,200 of 1,850 cases" becomes "73.1% vs 64.8% of all cases, including unstaged cases". Reason: exact late-stage counts are not public, and the SCP percentages must not be paired with USCS counts (different sources, and the denominator includes unstaged cases). The ratio and CI are unchanged.
8. **M:I:** men's M:I removed; the single-year check (Black M:I higher in each year 2019–2023) added. Reason: the check addresses the incidence-mortality period mismatch; word budget.
9. **Benchmarking added:** incidence RR 0.57–0.70 across areas; mortality RR higher in Mississippi than in the US (ratio of RRs 1.32, 1.11–1.57) and Alabama; not different from Arkansas or Louisiana, or Tennessee after Bonferroni correction for 20 tests. Reason: Workstream 2. The sentence that Mississippi's late-stage share ratio is similar to the US and the comparison states except Tennessee (verified in `ws2_benchmark_report.md`) was left out for word count.
10. **County selection added:** 34 of 82 counties, 72.9% of residents; the other 48 are more rural, poorer and more Black, with fewer dentists (2.2 vs 3.2 per 10,000). Reason: Workstream 4.
11. **Robustness:** the adjusted count-weighted model and the unadjusted weighted model are both reported as imprecise. Dropped: "Every leave-one-out estimate stayed negative" (in `ws5_robustness_report.md`). Reason: Workstream 5; the weaker adjusted result avoids overstating the county association.
12. **Metro vs nonmetro incidence:** restored as "County incidence did not differ by metro status (count-weighted difference, 1.10 per 100,000; 95% CI, −0.36 to 2.56)", without the medians and county count. Reason: it is a null result reported in draft-v3, and rurality now drives the county-selection point.
13. **Conclusions:** adds the national contrast and the two county limits (imprecise adjusted estimate; most rural counties lack data). Dropped: "diagnosis at a late stage was more common" and "These ecological data cannot show why". Kept: "The M:I compares rates from different periods and is not survival" and the ecological limit. "Subsite, human papillomavirus status, and treatment were not measured" is reworded as "unmeasured".

Not changed: mortality RR 1.06 (0.89–1.25) and White mortality 3.5 come from State Cancer Profiles. U.S. Cancer Statistics gives 3.6 and RR 1.03 (0.86–1.23) because it uses 19 rather than 20 age groups (see `ws1_validation_report.md`). Jake should decide which source the paper cites.

## Numbers and sources

| Number(s) | Definition | Source (phase1/ paths) |
|---|---|---|
| 9.5; 15.6; 0.61; 0.55–0.67 | Incidence per 100,000, Black NH vs White NH, MS 2019–2023; RR and CI | SCP export (raw/scp_exports_bundle.txt, MS_inc_28/07); processed/ws1_validation_table.csv; reports/ws2_benchmark_output.md |
| 595; 1,852 | Exact 5-year case counts 2019–2023, Black NH, White NH | USCS BYAREA (raw/uscs/byarea_oral_states.csv); reports/ws1_validation_output.md |
| 3.7; 3.5; 1.06; 0.89–1.25 | Mortality per 100,000 2020–2024 and RR (SCP, 20 age groups; USCS gives 3.6 and 1.03) | SCP MS_mort_28/07; ws1_validation_table.csv |
| 228; 438 | Exact 5-year deaths 2020–2024 | USCS BYAREA |
| 0.39; 0.22 | M:I = mortality rate / incidence rate (SCP) | ws1_validation_table.csv |
| 2019–2023 | Single-year M:I from USCS, Black > White every year (0.33–0.44 vs 0.19–0.27); also the incidence and stage period | processed/ws1_uscs_single_year.csv |
| 73.1; 64.8; 1.13; 1.06–1.20 | Late-stage share (percent of all cases, denominator includes unstaged cases; SCP) and ratio of shares | SCP MS_late_28/07; ws1_validation_table.csv |
| 0.57; 0.70 | Range of Black/White incidence RR across AL, AR, LA, TN, US | processed/ws2_disparity_measures.csv |
| 0.80; 1.32; 1.11–1.57 | US mortality RR; MS/US ratio of RRs (CI conservative: MS is part of US); Bonferroni threshold 0.05/20 = 0.0025, passed only by US (p = 0.0017) and AL (p = 0.0002) | processed/ws2_ms_vs_comparators.csv |
| 0.68; 1.00; 0.94; 0.76 | Black/White mortality RR in AL, AR, LA, TN | processed/ws2_disparity_measures.csv |
| 82; 34; 48; 72.9 | Counties total, with and without a published all-race late-stage share; share of state population in the 34 | reports/ws4_county_bias_output.md |
| 2.2; 3.2; 10,000 | Median dentists per 10,000 (AHRF 2023), suppressed vs published counties; 'more rural, poorer, more Black' = rural 100.0 vs 59.4%, child poverty 30.0 vs 23.5%, Black 43.7 vs 30.7% (p = 0.003) | reports/ws4_county_bias_output.md |
| 0.51; 0.74; 0.19 | Spearman rho, dentists per 10,000 vs late-stage share, Bonett–Wright CI (written −0.51, −0.74 to −0.19) | reports/ws5_robustness_output.md |
| 0.45; 0.70; 0.12; 100,000 | Spearman rho, PCP per 100,000 (CHR) vs late-stage share (written −0.45, −0.70 to −0.12) | reports/ws5_robustness_output.md |
| 1.24; 2.75; 0.27 | WLS (weights = case count, HC3), dentist coefficient adjusted for child poverty and nonmetro (written −1.24, −2.75 to 0.27); unadjusted weighted −1.08 (−2.18 to 0.01) and the full specification table are in ws5 | reports/ws5_robustness_output.md |
| 1.10; 0.36; 2.56 | Count-weighted nonmetro minus metro difference in county incidence per 100,000 (1.10; −0.36 to 2.56); unchanged from draft-v3 | results/p02_abstract_cis.md; ws1_validation_table.csv |
| 95 | CI level | SCP footnotes |
