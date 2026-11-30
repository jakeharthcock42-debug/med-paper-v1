# 04 — Maternal and Infant Outcomes: Black–White Gaps and Obstetric Access Across Mississippi Counties

**Working title**: Black–White Differences in Birth Outcomes and Obstetric Care Access Across Mississippi's 82 Counties: a Public-Data Ecological Analysis  
**Status**: **Public-data analysis complete; abstract draft-v1 written and prose-revised 2026-11-28 (350 words).** Public-data-only by Jake's decision (2026-11-27); no UMMC pull needed.  
**Natural fit**: OB/GYN, pediatrics, family medicine; MAFP and Research Day.  
**Novelty check (PubMed, 2026-11-27)**: Mississippi birth-outcome papers exist (e.g., Eudy 2009, Lower Delta infant mortality; Smith 2014, Delta maternal mortality; Sandlin 2015, Delta fetal mortality), but no county-level analysis linking Mississippi obstetric-service availability to Black–White birth outcomes was found. Moderate novelty; the state-level Black–White gaps are well known, so the contribution is the county-level gap uniformity and the obstetric access mapping.

## Research question
How large are Black–White differences in low birth weight, teen births, and infant mortality across Mississippi counties, how are they related to county socioeconomic context, and how are obstetric hospital and OB-GYN availability distributed and related to county preterm birth and low birth weight?

## Specific aims (all public)
1. Quantify Black vs White differences in low birth weight (LBW), teen birth rate, and infant mortality at county level (where published) and statewide, and add state preterm and infant mortality figures by race from NCHS/MSDH/March of Dimes sources.
2. Test whether the Black–White LBW gap varies with county poverty, segregation, primary care supply, or rurality.
3. Map obstetric access (hospitals with obstetric care, OB-GYN physicians, APN midwives) and the share of births in counties without it; test association with preterm birth and LBW after adjustment.

## Hypotheses and results
| # | Hypothesis | Test | Result |
|---|---|---|---|
| H1 | Black LBW exceeds White LBW in most counties | Paired Wilcoxon, counties with both values (CHR 2018–24) | **Supported.** Black higher in 77 of 77 counties; median 17.9% vs 8.78%; p = 2.5e-14. State: 17.65% vs 8.65% |
| H2 | Black teen birth rate exceeds White | Paired Wilcoxon | **Supported.** Black higher in 50 of 71 counties; median 33.4 vs 26.9 per 1,000; p = 9.8e-5. State 31.62 vs 21.08 |
| H3 | The Black–White LBW gap is larger in poorer, more segregated, or less-served counties | Spearman; OLS (HC3), n = 74 | **Not supported.** Gap uncorrelated with segregation (rho −0.02), Black child poverty (−0.003), PCP supply (−0.03); R² = 0.04. The gap is a near-uniform ~9 percentage points |
| H4 | Counties without a hospital offering obstetric care have higher preterm and LBW rates after adjustment | OLS and birth-weighted WLS (HC3) adjusting child poverty, % Black, nonmetro | **Not supported.** Preterm: OB hospital −0.08 pp (−0.93 to 0.77) OLS; WLS +0.26 (−0.54 to 1.06). LBW: +0.29 (−0.33 to 0.92) OLS; WLS +0.42 (−0.06 to 0.89). Unadjusted medians equal (preterm 17.0 vs 17.3%) |
| H5 (descriptive) | Obstetric services are concentrated in a minority of counties | Counts | **Supported.** 55 of 82 counties (67%) have no hospital with obstetric care and hold 37.5% of births; 42 (51%) have neither an obstetric hospital nor an OB-GYN, with 23.7% of births (76% nonmetro) |
| H6 (exploratory) | Teen birth rate is lower where an obstetric hospital exists | Mann-Whitney | **Supported unadjusted.** 29.2 vs 33.1 per 1,000; p = 0.0135 |
| State | Mississippi infant mortality and preterm birth exceed the US, with a Black–White gap | Published NCHS, MSDH and March of Dimes values | IMR 2022 9.11 (highest of any state; NVSR); Black 12.1 vs White 7.2 (MSDH, RR 1.68); preterm 2022–24 Black 18.5% vs White 12.7% (RR 1.46) |

County LBW tracks child poverty (rho 0.73) and % Black (rho 0.84); the % Black association is largely compositional (the county rate averages a high-LBW Black group and a lower-LBW White group), so it is not evidence of a county-level causal effect. County poverty alone: +2.31 pp LBW per 10 pp child poverty (1.85–2.77), R² = 0.62; adding % Black, poverty is no longer significant (+0.42; −0.46 to 1.31) while % Black is +0.92 per 10 pp (0.54–1.29), R² = 0.73.

## Data sources (all public; aggregates only)
| Source | URL | Years | Use |
|---|---|---|---|
| County Health Rankings 2025 and supplement (25 Mar 2026): NCHS natality and linked files | https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation | LBW and teen births 2018–2024; infant mortality 2017–2023 | County and race-specific outcomes (published counties only) |
| HRSA AHRF 2024–2025 | https://data.hrsa.gov/data/download?data=AHRF | OB-GYN MDs (AMA masterfile 2023); hospitals with obstetric care (AHA 2023); APN midwives with NPI 2023; 3-yr average births and preterm births 2021–23 (NCHS natality); population 2023 | Obstetric access, preterm births |
| NCHS NVSR 73(5), Infant Mortality in the US, 2022 | https://www.cdc.gov/nchs/data/nvsr/nvsr73/nvsr73-05.pdf | 2022 | State IMR (MS 9.11) |
| Mississippi State Department of Health, Child Death Review 2021–2022 | https://msdh.ms.gov/resources/media/21025.pdf | 2022; 2013–2022 | IMR by race (Black 12.1, White 7.2) |
| March of Dimes PeriStats (NCHS final natality) | https://www.marchofdimes.org/peristats/data?obj=1&reg=99&slev=4&sreg=28&stop=63&top=3 | 2022–2024 average | Preterm by race (Black 18.5%, White 12.7%) |
| NCHS VSRR 35, Births: Provisional Data for 2023 | https://www.cdc.gov/nchs/data/vsrr/vsrr035.pdf | 2023 | US preterm by race (Black 14.65%, White 9.45%); MS 14.95% |
| USDA RUCC 2023; Delta Regional Authority list; CDC PLACES 2025 | see `data-sources.md` | | Rurality, Delta indicator |

Reproducibility: `scripts/public-data/` (`p04.py`, `p04b.py`, `build_ahrf.py`, `build_master.py`) and `results/` here.

## Limits
- CHR race-specific county values are published only for larger counties (infant mortality: only 37 counties overall, 9 with both Black and White), so county results over-represent larger counties and infant mortality county analysis is not feasible.
- Ecological; compositional effects; no individual-level adjustment (age, parity, insurance, risk factors).
- AHRF county preterm % (births with gestation <37 weeks, 3-yr average 2021–23) gives a birth-weighted statewide figure of 16.9% vs the official NCHS state preterm rate of 14.95% (2023); definitions may differ, so the county preterm variable is used only for within-state comparisons.
- "Obstetric access" here is hospital obstetric care (AHA survey 2023), OB-GYN physicians (AMA masterfile) and NPI midwives; it excludes family physicians who deliver, birth centers, and distance to care, so it is narrower than the March of Dimes "maternity care desert" definition.
- State race comparisons use different periods (MSDH 2022; PeriStats 2022–24; US 2023) and are descriptive.
- CDC WONDER natality county/state queries are not available by API (national-only per CDC), and MSTAHRS is interactive; neither was scripted. [PENDING if Jake wants them done manually]
- PRAMS Mississippi data are not in the public data.cdc.gov PRAMStat files (2011 and earlier only); not used.

## Deferred / not used (UMMC RDW)
Per Jake's 2026-11-27 decision, Papers 02–05 use public data only. The earlier UMMC Patient Cohort Explorer request (delivery encounters by method and race; hypertensive disorders O10–O16, gestational diabetes O24, postpartum hemorrhage O72, preterm labor O60; postpartum visit within 12 weeks; insurance) is **not used**. It would add UMMC-only clinical outcomes and care-use patterns that public aggregates cannot show; it remains a possible later extension.

## Next actions
- [x] Abstract written and revised 2026-11-27 against [`guides/abstract-review-2026-11-27.md`](../../guides/abstract-review-2026-11-27.md) (Jake approved applying the fixes; 312 words, project limit ≤500). Rate ratio 1.68 and isolated p-value dropped (no CI or counts in the repo); “unrelated to” softened; NCHS/HRSA/OLS/SEs/OB-GYN spelled out.
- [x] Abstract prose revised 2026-11-28 (Jake asked that Background carry the Introduction’s “why it matters” story, without leaving the writing guide; 350 words). Prior review fixes retained. No new numbers.
- [ ] Jake to review the revised `draft-v1.md` abstract and choose venue (MAFP / Research Day).
- [ ] Optional manual: CDC WONDER natality (state level by race: preterm, prenatal care timing) and MSTAHRS county birth/infant death counts; suppress cells under 11.
- [ ] Optional: replace AHRF preterm variable with CDC WONDER county-group data for validation.

- [ ] Fill in [PENDING] sources in the Numbers and sources table (US infant-mortality rates 10.9 and 4.5, and the US overall preterm figure 10.41%, are not yet excerpted from the cited NCHS publications in `data-sources.md`).

## Files
- `draft-v1.md` — abstract (revised 2026-11-28, 350 words), intro, methods, results tables, discussion, references
- `results/p04_results.md` — CHR county Black–White analyses
- `results/p04b_results.md` — AHRF obstetric access analyses
- `results/p04_county_dataset.csv`, `results/p04_county_dataset_ahrf.csv` — county aggregates (82 rows)

## Numbers and sources

This table lists every data number in the latest draft (`draft-v1.md`). Section numbers, citation numbers, word counts, revision dates, and analysis conventions are omitted. The same statistic is given one row even when it recurs. Sources come only from this repository. Untraced sources are marked **[PENDING]**.

| Number | Where it appears (draft file + section) | Source |
|---|---|---|
| Mississippi infant mortality 9.11 per 1,000 live births in 2022, the highest of any state (50 states and DC) | `draft-v1.md` Abstract (Background); Introduction; Results paragraph after Table 1 | NCHS, Infant Mortality in the United States, 2022, NVSR 73(5). https://www.cdc.gov/nchs/data/nvsr/nvsr73/nvsr73-05.pdf. `data-sources.md` §4k; paper README sources table. |
| Mississippi IMR 2022, Black NH 12.1 vs White NH 7.2 per 1,000 | `draft-v1.md` Abstract (Background and Results); Introduction; Table 1 | Mississippi State Department of Health, Child Death Review of 2021 and 2022 deaths (Feb 2025). https://msdh.ms.gov/resources/media/21025.pdf (MSDH Vital Records; CDC WONDER). `data-sources.md` §4k. |
| CHR years: LBW and teen births 2018–2024; infant mortality 2017–2023; AHRF obstetric hospitals, OB-GYN physicians, and preterm births 2021–2023; 82 counties | `draft-v1.md` Abstract (Methods); Methods (Sources) | CHR 2025 / 25 March 2026 supplement; HRSA AHRF 2024–2025. `data-sources.md` §4d and §4i. |
| Statewide LBW 17.65% Black vs 8.65% White (2018–24), RR 2.04 | `draft-v1.md` Abstract (Results); Table 1 | CHR 2026 supplement. `results/p04_results.md`. |
| Teen births per 1,000 (2018–24): Black 31.62 vs White 21.08, RR 1.50 | `draft-v1.md` Table 1 | CHR 2026 supplement. `results/p04_results.md`. |
| Infant mortality rate ratio 1.68 (12.1 / 7.2); US Black 10.9 and US White 4.5 per 1,000 (2022) | `draft-v1.md` Table 1 (RR and US columns); abstract keeps the two Mississippi rates only | Mississippi 12.1 and 7.2: MSDH 2025 as above. Draft Table 1 source column also cites “CDC (NVSR)” for the row. US Black 10.9 and US White 4.5: **[PENDING]** (not excerpted in `data-sources.md` or the paper README, which record only the Mississippi NVSR/MSDH figures). |
| Preterm birth, Mississippi 2022–2024: Black 18.5% vs White 12.7%, RR 1.46; US 2023: Black 14.65%, White 9.45% | `draft-v1.md` Abstract (Results) (MS race-specific only); Table 1 | March of Dimes PeriStats (NCHS final natality), Mississippi 2022–2024 average, retrieved 2026-11-27: https://www.marchofdimes.org/peristats/data?obj=1&reg=99&slev=4&sreg=28&stop=63&top=3. US figures: NCHS VSRR 35, Births: Provisional Data for 2023, https://www.cdc.gov/nchs/data/vsrr/vsrr035.pdf. `data-sources.md` §4k. |
| Mississippi overall preterm 14.95% in 2023 vs US 10.41% | `draft-v1.md` Results paragraph after Table 1 | Mississippi 14.95%: NCHS VSRR 35, recorded in `data-sources.md` §4k. US overall 10.41%: **[PENDING]** (not excerpted in `data-sources.md`, which records US race-specific 14.65% and 9.45% from VSRR 35 but not a US overall 10.41% figure). |
| County LBW, n = 77: White median 8.78%, Black median 17.9%; Black > White in 77 of 77; Wilcoxon p = 2.5e-14; gap of about 9 percentage points | `draft-v1.md` Abstract (Results) (17.9% vs 8.8%; 77 counties; about 9 points); Table 2; Discussion | CHR 2026 supplement, race-specific LBW where published. `results/p04_results.md`. |
| County teen births, n = 71: White median 26.9, Black median 33.4 per 1,000; Black > White in 50; Wilcoxon p = 9.8e-5 | `draft-v1.md` Table 2 | CHR 2026 supplement. `results/p04_results.md`. |
| County infant deaths per 1,000, n = 9: White median 6.37, Black median 11.5; Black > White in 9; Wilcoxon p = 0.004 | `draft-v1.md` Table 2 | CHR infant mortality, race-specific published counties only. `results/p04_results.md`. |
| County LBW gap unrelated to segregation (rho −0.02), Black child poverty (−0.003), PCP supply (−0.03), or nonmetro status (0.18, p = 0.12); OLS R² = 0.04 (n = 74) | `draft-v1.md` Abstract (Results) (R²=0.04; not associated with poverty, segregation, PCP supply, or rurality); paragraph after Table 2 | CHR covariates; `results/p04_results.md`. |
| No hospital with obstetric care: 55 of 82 counties (67%); 13,026 average annual births (37.5% of state); 76% nonmetro | `draft-v1.md` Abstract (Results); Table 3; Discussion (“two thirds”) | HRSA AHRF 2024–2025, short-term general hospitals with obstetric care (AHA survey 2023) and 3-year average births 2021–2023. `results/p04b_results.md`. |
| No OB-GYN and no obstetric hospital: 42 of 82 (51%); 8,240 births (23.7%); 76% nonmetro | `draft-v1.md` Abstract (Results); Table 3 | AHRF 2023 OB-GYN MDs and obstetric hospitals; `results/p04b_results.md`. |
| No OB-GYN, hospital, or NPI midwife: 38 of 82 (46%); 7,128 births (20.5%); 79% nonmetro | `draft-v1.md` Table 3 | AHRF plus APN midwives with NPI, 2023. `results/p04b_results.md`. |
| Statewide 309 non-federal OB-GYN physicians, 33 hospitals with obstetric care in 27 counties, and 30 APN midwives with NPI | `draft-v1.md` paragraph after Table 3 | AHRF 2024–2025. `results/p04b_results.md`. |
| Preterm % (n = 80): unadjusted medians 17.0 (OB hospital) vs 17.3 (none); OLS coef −0.08 (95% CI −0.93 to 0.77); WLS +0.26 (−0.54, 1.06) | `draft-v1.md` Abstract (Results) (OLS); Table 4 | AHRF preterm births 2021–2023 and obstetric-hospital indicator, adjusted as in the Table 4 header. `results/p04b_results.md`. |
| LBW % (n = 81): unadjusted medians 12.5 vs 12.8; OLS +0.29 (−0.33 to 0.92); WLS +0.42 (−0.06, 0.89) | `draft-v1.md` Abstract (Results) (OLS); Table 4 | CHR LBW and AHRF obstetric-hospital indicator. `results/p04b_results.md`. |
| Percent Black in adjusted models: preterm +0.82 pp per 10 pp (95% CI 0.46–1.18); LBW +0.93 (0.64–1.22) | `draft-v1.md` paragraph after Table 4 | `results/p04b_results.md`. |
| Teen births lower in counties with an obstetric hospital (median 29.2 vs 33.1 per 1,000; p = 0.0135, unadjusted) | `draft-v1.md` paragraph after Table 4 | CHR teen births and AHRF obstetric-hospital indicator. `results/p04b_results.md`. |
| AHRF preterm definition differs from the NCHS official state rate (16.9% birth-weighted vs 14.95%) | `draft-v1.md` Discussion (Limits) | `data-sources.md` §4i and `results/p04b_results.md` (AHRF 16.9% population/birth-weighted; NCHS VSRR 35 Mississippi 14.95% in 2023). |
| Ethics note: AHRF births and preterm values are 3-year averages with minimum 13 per year | `draft-v1.md` Methods (Ethics) | Recorded in the draft Methods from the AHRF 3-year average birth/preterm variables (`data-sources.md` §4i). |
