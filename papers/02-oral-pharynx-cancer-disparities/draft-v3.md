# Lower Incidence but Similar Mortality for Oral Cavity and Pharynx Cancer in Black Mississippians: An Ecological Analysis

**Status**: draft-v3 (2026-12-12). Jake chose “the oral cancer paradox” as the research question; draft-v2 is unchanged. Abstract is 456 words including section labels (473 with the 17-word title; 476 with NRHA’s 3-word poster tag; limit ≤500). Part B (breast and colorectal cancer) is out of the abstract and kept in Section 5 as a companion analysis. All numbers are from published aggregates and reproducible with `scripts/public-data/`; SCP values were re-checked on the live site 2026-12-12 (no differences). Public-data only. Open: IRB/RDW confirmation [PENDING], venue choice, co-authors.

## Abstract (draft-v3, 2026-12-12; 456 words incl. section labels; title 17 words; limit ≤500 incl. title; four-heading format)
**Background:** Black residents of Mississippi are diagnosed with oral cavity and pharynx cancer less often than White residents, which would be expected to bring lower mortality. Tobacco or alcohol use accounts for an estimated 72% of head and neck cancers, and national studies show racial differences in survival and patterns of care. PubMed title searches found no Mississippi race-stratified analysis of oral cavity and pharynx cancer incidence, stage, and mortality. The aim was to test whether lower Black incidence in Mississippi is matched by lower mortality, and to describe how late-stage diagnosis relates to county dentist and primary care physician supply.

**Methods:** This ecological analysis used public aggregate data for Mississippi and its 82 counties. State Cancer Profiles supplied age-adjusted incidence and stage (2019–2023) and mortality (2020–2024) for Black and White non-Hispanic residents. Late stage was regional or distant disease. The mortality-to-incidence ratio (M:I) divided the mortality rate by the incidence rate. Rate ratios and approximate 95% confidence intervals (CIs) were derived from published CIs, and case counts were five times the published average annual counts. County analyses used the counties with a published late-stage share (cells under 16 cases in 5 years are suppressed). Spearman correlation related late-stage share to dentists per 10,000 residents (Area Health Resources Files) and primary care physicians (County Health Rankings).

**Results:** Black residents had lower incidence than White residents (9.5 vs 15.6 per 100,000; about 595 vs 1,850 cases; rate ratio [RR], 0.61; 95% CI, 0.55–0.67). Mortality was similar (3.7 vs 3.5; about 230 vs 440 deaths; RR, 1.06; 95% CI, 0.89–1.25). The M:I was 0.39 for Black and 0.22 for White residents (men, 0.44 and 0.24). Late-stage diagnosis was more common in Black residents (73.1% vs 64.8%; about 435 of 595 vs 1,200 of 1,850 cases; ratio of late-stage shares, 1.13; 95% CI, 1.06–1.20). Among 34 counties with a published late-stage share, counties with fewer dentists had higher late-stage share (rho, −0.51; 95% CI, −0.74 to −0.19), as did counties with fewer primary care physicians (rho, −0.45; 95% CI, −0.70 to −0.12). Median county incidence was similar in nonmetro and metro counties (14.6 vs 13.9; 54 counties; count-weighted difference, 1.10 per 100,000; 95% CI, −0.36 to 2.56).

**Conclusions:** In Mississippi, lower incidence of oral cavity and pharynx cancer in Black residents was not accompanied by lower mortality, and diagnosis at a late stage was more common. Counties with fewer dentists and primary care physicians had higher late-stage share. These ecological data cannot show why. The M:I compares rates from different periods and is not survival, county associations do not apply to individuals, and subsite, human papillomavirus status, and treatment were not measured. Individual-level registry data are needed to test whether stage and access to care explain the mortality gap.

## 1. Introduction
Head and neck cancers have a large attributable fraction from tobacco and alcohol. In a pooled analysis of 17 case-control studies in the INHANCE consortium, tobacco or alcohol use accounted for an estimated 72% of head and neck cancers overall, 64% of oral cavity cancers, and 72% of pharyngeal cancers (Hashibe 2009). Rural populations have higher incidence of tobacco-associated cancers, including oral cavity and pharynx, than urban populations (Zahnd 2018). National registry studies show Black–White differences in survival for oral and oropharyngeal cancer (Osazuwa-Peters 2016) and in patterns of care (Shavers 2003), and HPV-associated cancer incidence clusters geographically (Burus 2026).

Mississippi is predominantly rural: 53.7% of residents (1,590,489 of 2,961,279) lived in rural areas in the 2020 Census (US Census Bureau 2020), and 15.6% of adults (95% CI 14.1–17.2) reported current cigarette smoking in the 2023 Behavioral Risk Factor Surveillance System (CDC 2023). Other Mississippi cancer work has described esophageal cancer by race and county (Walker 2023), colorectal cancer mortality and segregation in the Delta (Kruse-Diehr 2021), and Delta cancer mortality overall (Zahnd 2017). In PubMed title searches on 2026-11-27 we did not find a Mississippi-specific, race-stratified analysis of oral cavity and pharynx cancer incidence, stage, and mortality. A 2026-12-12 re-run of the title searches (queries and hit counts in `results/p02_pubmed_search_log.md`) found no such analysis; the 2026-11-27 query strings were not saved.

**The question.** In Mississippi, Black non-Hispanic residents are diagnosed with oral cavity and pharynx cancer about 40% less often than White non-Hispanic residents (incidence rate ratio 0.61), yet die of it at about the same rate (mortality rate ratio 1.06). Lower incidence would be expected to bring lower mortality. Why it does not is the question for this paper.

**Aims.** (1) Quantify the incidence and mortality contrast, and the mortality-to-incidence ratio (M:I), by race, statewide and in men. (2) Test whether late-stage share is higher in Black residents. (3) Describe how county late-stage share relates to dentist and primary care physician supply. (4) Describe county incidence by rurality and county correlates (exploratory).

**Hypotheses.** A1 Black incidence is lower and mortality similar or higher. A2 Late-stage share is higher in Black residents. A3 (exploratory) Nonmetro counties have higher incidence. A4 (exploratory) County incidence rises with smoking and binge drinking and falls with dentist and PCP supply. A5 (exploratory) Late-stage share falls with dentist and PCP supply.

## 2. Methods
**Design.** Cross-sectional ecological analysis of publicly available aggregate data. No patient-level data. No UMMC data were used.

**Sources.** (all public; URLs and years in `README.md` and `data-sources.md`)
- *State Cancer Profiles* (https://statecancerprofiles.cancer.gov/): oral cavity and pharynx; age-adjusted incidence 2019–2023, mortality 2020–2024, late-stage (regional + distant) counts and percent 2019–2023; all races, White NH, Black NH (also male-only); county, state, and US rows. SCP suppresses cells with fewer than 16 cases in 5 years.
- *USDA ERS Rural-Urban Continuum Codes 2023* (metro 1–3; nonmetro 4–9).
- *HRSA AHRF 2024–2025*: dentists in private practice (ADA masterfile, 2023; per 10,000 residents, written 10k in the tables), MD and DO primary care physicians excluding residents (2023), dental and primary-care HPSA codes (2025; descriptive), Census 2023 population.
- *CDC PLACES*: 2025 release (BRFSS 2023): current smoking, binge drinking, uninsured 18–64; 2023 release (BRFSS 2020): dental visit, as sensitivity. PLACES estimates are model-based (multilevel regression and poststratification; Greenlund 2022), so associations with demographic or poverty variables are partly circular. The 2024/2025 releases give implausibly low Mississippi dental-visit values (4.9–12.9%) and were not used.
- *County Health Rankings* (2025; supplement 2026-03-25): PCP and dentists per 100,000, child poverty, % Black.
- *US Census Bureau 2020 urban and rural population by state* and *CDC BRFSS Prevalence Data, 2023* (Mississippi current smoking): Introduction context only, not analysis inputs.
- Sources used only for the companion analysis (Section 5) are listed in `README.md`.

**Analysis.** State rates as published. Late stage is regional or distant disease. M:I is the published mortality rate (2020–2024) divided by the published incidence rate (2019–2023), a descriptive ratio of age-adjusted rates from different periods; it is not survival. Rate ratios (Black/White) with approximate 95% CIs from published CIs on the log scale. Case and death counts are five times the SCP average annual counts (approximate; SCP rounds annual counts). Late-stage proportions are compared with chi-square on counts reconstructed from the average annual late-stage and all-stage counts ×5 (approximate); the late-stage ratio (Black/White) has a log-scale 95% CI and the difference a Newcombe 95% CI. County analyses are restricted to counties with published rates. Rural vs metro: Mann-Whitney and WLS (weights = average annual count; HC3). Correlates: Spearman, with Fisher z (Bonett-Wright) 95% CIs for the late-stage correlations; OLS with HC3 for incidence. See `results/p02_abstract_cis.md` and `scripts/public-data/p02_abstract_cis.py`. Primary tests: A1 and A2 (state level). County tests are exploratory, two-sided α = 0.05 unadjusted (Bonferroni α = 0.01 shown for the five hypotheses). Python (pandas, scipy, statsmodels); scripts in `scripts/public-data/`.

**Ethics.** Only published aggregates are used; no cell under 11 events is reported from public sources and SCP’s own suppression (fewer than 16 cases in 5 years) is respected. Not human-subjects research on identifiable data; confirm with the UMMC IRB whether any determination letter is required before submission. [PENDING: IRB/RDW confirmation]

## 3. Results
### 3.1 Incidence, mortality, and the mortality-to-incidence ratio
**Table 1. Mississippi oral cavity & pharynx cancer by race/ethnicity (SCP)**

| Group | Incidence/100k (95% CI), 2019–23 | Mortality/100k (95% CI), 2020–24 | % late stage | Mortality-to-incidence ratio |
|---|---|---|---|---|
| All races, Mississippi | 13.4 (12.9–14.0) | 3.6 (3.3–3.9) | 66.8 | 0.27 |
| White NH | 15.6 (14.9–16.4) | 3.5 (3.2–3.9) | 64.8 | 0.22 |
| Black NH | 9.5 (8.8–10.4) | 3.7 (3.2–4.2) | 73.1 | 0.39 |
| US (SEER+NPCR) | 12.3 (12.2–12.3) | 2.7 (2.7–2.7) | 64.9 | 0.22 |
| Men, White NH | 23.4 (22.1–24.8) | 5.5 (4.8–6.1) | — | 0.24 |
| Men, Black NH | 15.4 (13.9–17.0) | 6.7 (5.7–7.8) | — | 0.44 |

Black/White incidence rate ratio 0.61 (0.55–0.67); mortality rate ratio 1.06 (0.89–1.25); late stage chi2 = 13.81, p < 0.001 (approximate). Mortality-to-incidence ratios compare rates from different periods and are descriptive.

Counts (SCP average annual count ×5; approximate): incidence about 595 cases (Black) vs 1,850 (White), and mortality about 230 deaths (Black) vs 440 (White). The M:I was 0.39 for Black and 0.22 for White residents, and 0.44 and 0.24 in men. These are descriptive ratios without confidence intervals [PENDING: no interval for the M:I is in the repository].

### 3.2 Stage at diagnosis
Late-stage counts and intervals: about 435 of 595 Black and 1,200 of 1,850 White cases were late stage (five times the SCP average annual counts, 87 of 119 and 240 of 370; SCP rounds annual counts, so these are approximate). The ratio of late-stage shares was 1.13 (approximate 95% CI 1.06–1.20) and the difference 8.2 percentage points (approximate 95% CI 4.0–12.3), computed from the reconstructed counts. Source: `results/p02_abstract_cis.md`.

### 3.3 County dentist and primary care supply and late-stage share
**Table 2. County correlates (Spearman); incidence n = 54, % late stage n = 34**

| Variable | rho (incidence) | p | rho (% late) | p |
|---|---|---|---|---|
| Dentists in private practice per 10k (AHRF 2023) | −0.329 | 0.015 | −0.514 | 0.002 |
| Dentists per 100k (CHR) | −0.263 | 0.054 | −0.488 | 0.003 |
| PCP per 100k (CHR) | −0.160 | 0.249 | −0.454 | 0.007 |
| Current smoking (PLACES 2023) | 0.026 | 0.851 | 0.199 | 0.260 |
| Binge drinking (PLACES 2023) | 0.116 | 0.405 | — | — |
| Dental visit past year (PLACES, BRFSS 2020) | −0.042 | 0.766 | −0.090 | 0.613 |
| Dental HPSA code (AHRF 2025) | 0.026 | 0.851 | −0.023 | 0.899 |
| % Black NH | −0.176 | 0.204 | −0.370 | 0.031 |
| Child poverty % | −0.103 | 0.459 | −0.042 | 0.812 |

Table 2 late-stage correlations with 95% CIs (Fisher z; `results/p02_abstract_cis.md`): dentists per 10k rho −0.514 (−0.74 to −0.19; n = 34); PCP per 100k rho −0.454 (−0.70 to −0.12; n = 34). Both are exploratory, ecological, and limited to the 34 counties with a published late-stage share.

### 3.4 County incidence by rurality (exploratory)
**Table 3. County incidence by metro status (54 counties with published rates)**

| Group | n counties | Median (IQR), per 100k | Test |
|---|---|---|---|
| Metro (RUCC 1–3) | 15 | 13.9 (12.2–14.6) | Mann-Whitney p = 0.306 |
| Nonmetro (RUCC 4–9) | 39 | 14.6 (12.4–16.4) | WLS difference +1.10 (−0.36 to 2.56), p = 0.138 |

Adjusted OLS for incidence (smoking, dental visit, nonmetro, child poverty, dentists/10k; n = 54, R² = 0.14): dentists −0.53 per 10k (95% CI −1.10 to 0.04), p = 0.069. Full output: `results/p02_results.md`, `results/p02b_results.md`. The bootstrap percentile 95% CI for the dentist late-stage correlation was −0.76 to −0.19 (`results/p02_abstract_cis.md`).

## 4. Discussion (outline)
- **Principal finding:** Black residents of Mississippi have lower incidence of oral cavity and pharynx cancer than White residents (RR 0.61) but similar mortality (RR 1.06), so the descriptive M:I is higher (0.39 vs 0.22; men 0.44 vs 0.24). Late-stage share is also higher (73.1% vs 64.8%; ratio 1.13). The data show that the pattern exists; they cannot show why.
- **What could explain it (not tested here):** later detection and less access to dental or primary care touchpoints; differences in treatment, follow-up, or comorbidity; differences in subsite or HPV status (oropharynx vs oral cavity); incidence and mortality measured in different periods. Only stage and county supply can be examined with public data.
- **County findings:** fewer dentists and PCPs go with higher late-stage share (rho −0.51 and −0.45, n = 34). These are exploratory, share variance with urbanicity, and use published counties that are larger and less poor than suppressed ones. County incidence did not differ by rurality or track smoking or binge drinking. County results do not apply to individuals.
- **Limits:** M:I is not survival and compares different periods; SCP suppression; ecological design; no subsite, HPV, treatment, or follow-up data; model-based covariates; PLACES dental visit excluded for a 2022 data issue; counts, chi-square, and rate ratios are approximate because they are derived from published rounded counts and CIs; one state.
- **Implications and next steps:** dental and primary care visits as detection touchpoints; individual-level registry data (stage, subsite, HPV status, treatment, survival by race) could test the pathways. [UMMC data deferred by decision; see README.] A companion analysis of breast and colorectal cancer (Section 5) asks a related question for screenable cancers.

## 5. Companion analysis (secondary; not in the abstract): breast and colorectal cancer (former Paper 05)
Colorectal cancer screening is recommended from age 45 (USPSTF 2021) and is generally delivered through primary care. Mississippi’s Delta has documented gaps in breast and cervical cancer screening (Hall 2004), distinct breast cancer subtype patterns (Zahnd 2019), and high gastrointestinal cancer burden (Whatley 2014); recent reviews address colorectal cancer outcomes and screening (Koutha 2025; Vijayakumar 2025) and gaps in breast cancer research (Barsha 2025). This section keeps the former Paper 05 results unchanged from draft-v2 for a possible companion paper. Its hypotheses are B1 Mississippi exceeds the US in breast and colorectal mortality and late-stage share; B2 Black breast and colorectal mortality exceeds White with similar incidence; B3–B4 Delta and nonmetro counties have lower screening, and PCP supply is associated with screening; B5 higher county screening is associated with lower late-stage share; B6 (exploratory) PCP supply is associated with lower late-stage share. Sources used only here: County Health Rankings Medicare fee-for-service mammography and flu vaccination, CDC PLACES screening measures (2025 release, BRFSS 2022; 2023 release, BRFSS 2020), and the Delta Regional Authority county list. Methods are as in Section 2, with WLS weighted by late-stage average annual count as a sensitivity for breast. Primary tests: B1 and B2 (state level).

**Table 4. Mississippi vs US (SCP; rates per 100,000 with 95% CI)**

| Cancer | Measure | Mississippi | US |
|---|---|---|---|
| Colorectal | Incidence | 45.7 (44.6–46.7) | 36.9 (36.9–37.0) |
| Colorectal | Mortality | 17.5 (16.9–18.1) | 12.7 (12.7–12.8) |
| Colorectal | % late stage | 63.0 | 60.2 |
| Breast | Incidence | 125.9 (123.5–128.3) | 133.0 (132.8–133.3) |
| Breast | Mortality | 23.6 (22.6–24.6) | 18.9 (18.8–19.0) |
| Breast | % late stage | 35.1 | 30.7 |
| Cervix | Incidence | 9.0 (8.4–9.7) | 7.5 (7.4–7.6) |
| Cervix | Mortality | 3.6 (3.2–4.0) | 2.1 (2.1–2.2) |
| Cervix | % late stage | 55.7 | 53.3 |

**Table 5. Mississippi Black vs White non-Hispanic (SCP)**

| Cancer | Measure | Black NH | White NH | Rate ratio (approx. 95% CI) |
|---|---|---|---|---|
| Colorectal | Incidence | 51.2 (49.3–53.2) | 44.0 (42.8–45.3) | 1.16 |
| Colorectal | Mortality | 21.8 (20.6–23.1) | 15.8 (15.1–16.6) | 1.38 (1.28–1.49) |
| Breast | Incidence | 130.6 (126.6–134.8) | 125.5 (122.5–128.6) | 1.04 (1.00–1.08) |
| Breast | Mortality | 29.5 (27.6–31.5) | 20.7 (19.6–21.9) | 1.43 (1.31–1.55) |

**Table 6. County screening by Delta (DRA, n=47) vs non-DRA (n=35), median %**

| Measure | DRA | Non-DRA | p |
|---|---|---|---|
| Medicare mammography (CHR 2023) | 40 | 44 | 0.003 |
| Mammography, women 50–74 (PLACES 2022) | 72.6 | 72.4 | 0.93 |
| Colorectal screening, 45–75 (PLACES 2022) | 54.7 | 55.1 | 0.17 |

**Table 7. County late-stage share (Spearman; breast n=69, colorectal n=75)**

| Predictor | Breast % late rho (p) | Colorectal % late rho (p) |
|---|---|---|
| Medicare mammography (CHR) | −0.33 (0.006) | — |
| PLACES mammography 2022 / CRC screening 2022 | 0.10 (0.40) | −0.04 (0.75) |
| PLACES 2020 mammography / CRC screening | 0.12 (0.32) | −0.11 (0.34) |
| PCP per 10k (AHRF) | −0.37 (0.002) | −0.32 (0.005) |
| Child poverty % | 0.51 (<0.001) | −0.17 (0.15) |
| % Black NH | 0.43 (<0.001) | −0.22 (0.054) |

Adjusted (OLS, HC3): breast late-stage on Medicare mammography −0.04 (−0.35, 0.27), PCP/10k −0.48 (−0.86, −0.10), child poverty/10 +2.85 (1.19, 4.50), nonmetro −0.85 (−3.76, 2.05); R² = 0.35 (n = 69). Colorectal late-stage on PLACES screening +0.14 (−0.70, 0.99), PCP/10k −0.91 (−1.55, −0.27); R² = 0.15 (n = 75). Black vs White Medicare mammography medians 42% vs 41% (n = 81, p = 0.41); the median county difference (Black minus White) is 1.0 point (bootstrap 95% CI −1.0 to 2.0; `results/p02_abstract_cis.md`). Full output (kept for provenance in the former Paper 05 folder): `../05-screening-gaps-cancer-stage/results/p05_results.md`, `p05b_results.md`.

## References (verified)
1. Hashibe M, Brennan P, Chuang SC, et al. Interaction between tobacco and alcohol use and the risk of head and neck cancer: pooled analysis in the INHANCE consortium. *Cancer Epidemiol Biomarkers Prev.* 2009;18(2):541–550. https://pubmed.ncbi.nlm.nih.gov/19190158/
2. Zahnd WE, James AS, Jenkins WD, et al. Rural–urban differences in cancer incidence and trends in the United States. *Cancer Epidemiol Biomarkers Prev.* 2018;27(11):1265–1274. doi:10.1158/1055-9965.EPI-17-0430
3. Greenlund KJ, Lu H, Wang Y, et al. PLACES: Local Data for Better Health. *Prev Chronic Dis.* 2022;19:210459. doi:10.5888/pcd19.210459
4. Osazuwa-Peters N, Massa ST, Christopher KM, et al. Race and sex disparities in long-term survival of oral and oropharyngeal cancer in the United States. *J Cancer Res Clin Oncol.* 2016;142:521–528. doi:10.1007/s00432-015-2061-8 (PMID 26507889)
5. Shavers VL, Harlan LC, Winn D, Davis WW. Racial/ethnic patterns of care for cancers of the oral cavity, pharynx, larynx, sinuses, and salivary glands. *Cancer Metastasis Rev.* 2003;22:25–38. doi:10.1023/a:1022255800411 (PMID 12716034)
6. Burus T, Lang Kuhs KA, Deshmukh AA, et al. Geographic clusters of human papillomavirus-associated cancer incidence in the US, 2008–2022. *Prev Med.* 2026;203:108491. doi:10.1016/j.ypmed.2025.108491
7. Walker A, Abnet CC, Shiels MS. Racial and geographical disparities in oesophageal cancer incidence, mortality and county-level risk factors in the state of Mississippi. *BMJ Public Health.* 2023;1. doi:10.1136/bmjph-2023-000316
8. Kruse-Diehr AJ, McDaniel JT, Lewis-Thames MW, et al. Racial residential segregation and colorectal cancer mortality in the Mississippi Delta region. *Prev Chronic Dis.* 2021;18:E14. doi:10.5888/pcd18.200483
9. Zahnd WE, Jenkins WD, Mueller-Luckey GS. Cancer mortality in the Mississippi Delta region: descriptive epidemiology and needed future research and interventions. *J Health Care Poor Underserved.* 2017;28:315–328. doi:10.1353/hpu.2017.0025
10. National Cancer Institute and CDC. State Cancer Profiles. https://statecancerprofiles.cancer.gov/ (accessed 2026-11-26).
11. HRSA National Center for Health Workforce Analysis. Area Health Resources Files 2024–2025. https://data.hrsa.gov/data/download?data=AHRF (accessed 2026-11-27).
12. US Preventive Services Task Force. Screening for colorectal cancer: US Preventive Services Task Force recommendation statement. *JAMA.* 2021;325(19):1965–1977.
13. Hall HI, Jamison PM, Coughlin SS, Uhler RJ. Breast and cervical cancer screening among Mississippi Delta women. *J Health Care Poor Underserved.* 2004;15:375–389. doi:10.1353/hpu.2004.0042
14. Zahnd WE, Sherman RL, Klonoff-Cohen H, et al. Disparities in breast cancer subtypes among women in the lower Mississippi Delta Region states. *Cancer Causes Control.* 2019;30:591–601. doi:10.1007/s10552-019-01168-0
15. Whatley Z, Daram SR, Yousuf S, et al. Gastrointestinal cancers in Mississippi. *South Med J.* 2014;107:229–234. doi:10.1097/SMJ.0000000000000093
16. Koutha S, Vijayakumar S, Young CC. Colorectal cancer in Mississippi: how to change the tide of bad news to a success story? *Cureus.* 2025;17:e90164. doi:10.7759/cureus.90164
17. Vijayakumar S, Koutha S, Young C, et al. Current status of colorectal cancer screenings: tailoring them to Mississippi's rural geography, demographics, infrastructure and community needs. *Cureus.* 2025;17:e97517. doi:10.7759/cureus.97517
18. Barsha RAA, Miller-Kleinhenz J. Left behind: the unmet need for breast cancer research in Mississippi. *Cancers (Basel).* 2025;17(10):1652. doi:10.3390/cancers17101652
19. US Census Bureau. 2020 Census urban and rural population by state (State_Urban_Rural_Pop_2020_2010.xlsx). https://www2.census.gov/geo/docs/reference/ua/State_Urban_Rural_Pop_2020_2010.xlsx (accessed 2026-12-12)
20. Centers for Disease Control and Prevention. Behavioral Risk Factor Surveillance System Prevalence Data (2011 to present), adults who are current smokers, Mississippi, 2023. https://data.cdc.gov/resource/dttw-5yxu.json (accessed 2026-12-12)

## Revision log
- 2026-11-27: Abstract revised against [`guides/abstract-review-2026-11-27.md`](../../guides/abstract-review-2026-11-27.md) (Jake approved applying the fixes). Dropped isolated p-values for late-stage diagnosis, metro/nonmetro incidence, and Medicare mammography (no 95% CIs were available, or would have required rounded reconstructed counts). Added an approximate 95% CI (1.00–1.08) for the breast incidence ratio 1.04, computed from published rate CIs with the same log-normal method already used in Methods (see [`results/abstract-ci-breast-incidence-rr.md`](results/abstract-ci-breast-incidence-rr.md)); the Table 5 cell was updated to match. Softened the conclusions so they do not claim treatment or follow-up were measured. Spelled out NPCR, NCHS, USDA, and HRSA at first use. Word count is 370. No new source numbers were introduced.
- 2026-11-28: Abstract Background rewritten in three sentences from the manuscript Introduction (72% tobacco/alcohol attributable fraction; rural tobacco-associated incidence; Delta screening and gastrointestinal cancer burden; no prior Mississippi combined analysis). Methods and Results smoothed; “predicted” changed to “associated with”; Conclusions echo the gap and point to stage and clinician supply, not screening rates alone. All 2026-11-27 review fixes retained. Word count is 451. No new numbers were introduced (the 72% figure was already in the Introduction).
- 2026-12-03: Abstract redrafted at Jake’s request (approved in chat) in four run-in headings (Background, Methods, Results, Conclusions), using Paper 01’s Dec 1 sent abstract as the voice model and following the 2026-11-28 standing instruction to carry the Introduction’s “why it matters” story into a tight Background. Title changed to the retitled framing (“Racial and Geographic Disparities in Oral, Pharynx, and Screenable Cancers in Mississippi”) with the design subtitle kept. Background now cites the 72% tobacco/alcohol fraction, rural tobacco-associated incidence, Black–White differences in survival and care, Delta screening gaps and gastrointestinal burden, and the PubMed title-search gap, and ends with the primary aim (Part A) and second aim (Part B). Methods define late stage (regional or distant, from the Sources list) and now say “regression with robust standard errors” (OLS with HC3) in place of “robust regression.” Results name the 54 and 34 counties behind the county contrasts (Tables 2 and 3) and state the covariates in the breast model (child poverty and metro status, with Medicare mammography and primary care supply); the −0.04 is now attributed to Medicare mammography only (the earlier text also named model-based screening, but −0.04 is the Medicare mammography coefficient in the breast model). Cut from the abstract to fit the word count (all still in the Results tables or text and in the README Numbers table): oral cavity and pharynx primary care rho −0.45 (p = 0.007), colorectal primary care −0.91 (−1.55 to −0.27), the adjusted colorectal screening estimate, and Delta vs non-Delta Medicare mammography 40% vs 44%. Word count is 479 including labels (475 without). No new numbers were introduced and no analysis numbers changed. The body, tables, references, and earlier log entries are unchanged.
- 2026-12-12: draft-v2 written from draft-v1 after Jake typed “Lets move forward with abstrac 02” (2026-12-12). Abstract (478 words incl. labels, four headings) now gives case counts and 95% CIs for the late-stage contrast (about 435 of 595 vs 1,200 of 1,850; ratio 1.13, 1.06–1.20), the dentist rho (−0.74 to −0.19), the Medicare mammography Black–White county difference (−1.0 to 2.0), and carries the existing weighted metro–nonmetro CI (−0.36 to 2.56). Cut to fit the word count (all still in the body): Mississippi vs US mortality for the three cancers, the 53.7% rural share, the gastrointestinal burden clause, the PCP rho for oral cavity and pharynx, and the P value for the dentist rho. Introduction: the Mississippi smoking and rural-share [PENDING] is filled (2020 Census; CDC BRFSS 2023), the unsourced clause “has large racial differences in health outcomes” was removed, and a sentence points to the 2026-12-12 PubMed re-run log. Methods: added the interval methods. Results: added the counts and CIs after Table 1, Table 3 and Table 7. References 19 and 20 added. SCP figures re-checked live on 2026-12-12 (`results/p02_scp_live_check.md`): no differences. draft-v1.md is unchanged.
- 2026-12-12: draft-v3 written from draft-v2 after Jake chose “the oral cancer paradox” (typed 2026-12-12: “Go with the oral cancer paradox”). New title and abstract built on one question (why Black residents’ lower incidence of oral cavity and pharynx cancer is not matched by lower mortality). Abstract 456 words incl. labels (17-word title; 473 total). Dropped from the abstract: all of Part B (breast and colorectal cancer, Medicare mammography, the PCP-adjusted breast model) and the Delta/screening framing. Added to the abstract: five-year case and death counts (about 595 vs 1,850 cases; 230 vs 440 deaths), the M:I (0.39 vs 0.22; men 0.44 vs 0.24), and the PCP late-stage rho with a 95% CI (−0.70 to −0.12; new in `results/p02_abstract_cis.md`). Introduction, Methods, Results, and Discussion reorganized around the question; Part B tables and text kept unchanged as Section 5. References unchanged (12–18 are cited only in Section 5). draft-v1.md and draft-v2.md are unchanged.
