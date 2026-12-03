> **MERGED INTO PAPER 02 (2026-11-27, Jake decision).** See [`../../papers/02-oral-pharynx-cancer-disparities/README.md`](../../papers/02-oral-pharynx-cancer-disparities/README.md) and its `draft-v1.md` for the merged aims, hypotheses (Part B = B1–B7), results tables, and abstract. Files below are kept for provenance.

# 05 — Cancer Screening and Stage at Diagnosis (Breast, Colorectal, Cervical) in Mississippi

**Working title**: Cancer Screening, Primary Care Supply, and Late-Stage Diagnosis of Breast and Colorectal Cancer Across Mississippi Counties: a Public-Data Ecological Analysis  
**Status**: **Merged into 02 on 2026-11-27 (Jake decision).** Folded into `papers/02-oral-pharynx-cancer-disparities` as a cancer-disparities pair (Part B of that paper). This folder is kept unchanged otherwise, for provenance; do not delete. Abstract limit (project standard, Jake 2026-11-27): ≤500 words including section labels; the merged abstract lives in Paper 02.  
**Natural fit**: Family medicine / internal medicine; MAFP and ACP Mississippi.  
**Novelty check (PubMed, 2026-11-27) — FLAG**: Mississippi breast and colorectal cancer screening and disparities have been published several times (Hall 2004 Delta screening; Zahnd 2019 Delta breast subtypes; Whatley 2014 GI cancers; Koutha 2025 and Vijayakumar 2025 colorectal cancer/screening in Mississippi; Barsha 2025 breast cancer research gaps). Our county-level screening → stage result is a null finding using model-based or Medicare-only screening measures. Recommend this be a secondary or merged abstract (e.g., combined with Paper 02 as a cancer-disparities series) rather than a standalone priority.

## Research question
In Mississippi, how do breast, colorectal, and cervical cancer incidence, mortality, and late-stage share compare with the US and by race, and are county screening rates and primary care supply associated with late-stage diagnosis?

## Specific aims (all public)
1. Compare Mississippi with the US and Black with White non-Hispanic residents for incidence, mortality, and late-stage share (SCP).
2. Describe county variation in screening (PLACES model-based; CHR Medicare mammography) by Delta (DRA) and rurality, and relate screening to PCP supply.
3. Test whether county screening and PCP supply are associated with county late-stage share (breast n=69, colorectal n=75 counties with published values).

## Hypotheses and results
| # | Hypothesis | Test | Result |
|---|---|---|---|
| H1 | Mississippi has higher mortality and late-stage share than the US for breast, colorectal, and cervical cancer | SCP state rows | **Supported.** CRC incidence 45.7 vs 36.9, mortality 17.5 vs 12.7, late 63.0% vs 60.2%. Breast incidence 125.9 vs 133.0 (lower), mortality 23.6 vs 18.9, late 35.1% vs 30.7%. Cervix incidence 9.0 vs 7.5, mortality 3.6 vs 2.1, late 55.7% vs 53.3% |
| H2 | Black mortality exceeds White, with incidence similar | Rate ratios from published CIs | **Supported.** Breast mortality 29.5 vs 20.7 (RR 1.43, 1.31–1.55) with incidence RR 1.04; CRC mortality 21.8 vs 15.8 (RR 1.38, 1.28–1.49), CRC incidence 51.2 vs 44.0 |
| H3 | Delta (DRA) and nonmetro counties have lower screening | Mann-Whitney | **Mixed.** Medicare mammography (CHR) DRA median 40% vs 44% (p = 0.003); nonmetro vs metro 42% vs 39.5% (p = 0.30). PLACES mammography and CRC screening differ by <1 point. Medicare flu vaccination lower in nonmetro (34% vs 37%, p = 0.006) |
| H4 | PCP supply is associated with screening | Spearman; OLS (HC3) | **Supported.** Medicare mammography +0.77 percentage points per additional PCP/10k (0.40–1.14; n = 82; R² = 0.37); nonmetro +2.9; CRC screening rho 0.39 with PCP per 100k |
| H5 | Counties with higher screening have lower late-stage share | Spearman; adjusted OLS/WLS | **Not supported after adjustment.** Breast late-stage vs Medicare mammography rho −0.33 (p = 0.006, n = 69) but adjusted coefficient −0.04 per point (−0.35, 0.27) after child poverty and PCP. PLACES mammography rho +0.10; PLACES CRC screening vs CRC late-stage rho −0.04 (n = 75); adjusted +0.14 (−0.70, 0.99); PLACES 2020 sensitivity −0.21 (−0.92, 0.50) |
| H6 (exploratory) | PCP supply is associated with lower late-stage share | OLS (HC3) | **Supported.** Breast late-stage −0.48 percentage points per PCP/10k (−0.86 to −0.10), p = 0.013; CRC −0.91 (−1.55 to −0.27), p = 0.005. Child poverty +2.8 pp per 10 points for breast late-stage (1.2–4.5) |
| H7 (descriptive) | Black–White Medicare mammography differs | Paired Wilcoxon (CHR, n = 81) | **No difference.** Median 42% (Black) vs 41% (White), p = 0.41; flu vaccination 31% vs 37% (p = 8e-12) |

## Data sources (all public; aggregates only)
| Source | URL | Years | Use |
|---|---|---|---|
| State Cancer Profiles (NPCR/CDC + NCHS): breast (055), colorectal (020), cervix (057) | https://statecancerprofiles.cancer.gov/ | Incidence/late stage 2019–2023; mortality 2020–2024 | Rates, % late stage, by county and (state) race |
| CDC PLACES 2025 release | https://data.cdc.gov/d/swc5-untb | BRFSS 2022: CRC screening (45–75), mammography (50–74); 2023: cholesterol screening, checkup | Model-based screening |
| CDC PLACES 2023 release | https://data.cdc.gov/d/h3ej-a9ec | BRFSS 2020: CRC screening (50–75), mammography | Sensitivity |
| County Health Rankings 2025 and 25 Mar 2026 supplement | https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation | Mammography screening 2023 (Medicare FFS women 65–74; Mapping Medicare Disparities Tool); flu vaccination 2023 | Observed (non-modeled) screening, race-specific |
| HRSA AHRF 2024–2025 | https://data.hrsa.gov/data/download?data=AHRF | PCP (MD+DO) 2023; primary-care HPSA 2025 | Access |
| USDA RUCC 2023; Delta Regional Authority list | see `data-sources.md` | | Rurality, Delta |

Reproducibility: `scripts/public-data/` (`p05.py`, `p05b.py`, `build_places2020.py`, `build_ahrf.py`, `build_master.py`, `scp_build.py`) and `results/` here.

## Limits
- PLACES screening estimates are model-based (MRP) and strongly smoothed (county ranges: CRC 49.6–62.7%, mammography 67.0–77.4%), so ecological screening–stage tests have limited power and are partly circular with demographic and poverty covariates.
- CRC screening definitions differ between PLACES releases (ages 45–75 in 2022 vs 50–75 in 2020), so levels are not comparable (median 55.0% vs 67.6%).
- CHR mammography is Medicare fee-for-service women 65–74 only; it excludes younger women and Medicare Advantage.
- SCP county late-stage % available for 69 (breast) and 75 (CRC) counties; cervical county data too sparse (incidence for 12 counties). Stage is defined as regional plus distant.
- Ecological design; screening and stage are measured in different populations and periods; no individual-level inference.

## Deferred / not used (UMMC RDW)
Per Jake's 2026-11-27 decision, Papers 02–05 use public data only. The earlier UMMC Patient Cohort Explorer request (screening procedure codes for mammography, colonoscopy/FIT, and Pap/HPV by race and primary-care encounter; stage at diagnosis from tumor registry) is **not used**. It would link screening completion to stage at the patient level, which public aggregates cannot; it remains a possible later extension.

## Next actions
- [x] Merged into Paper 02 on 2026-11-27 (Jake decision: fold 05 into 02 as a cancer pair). No further work in this folder.
- [ ] Optional manual: CDC BRFSS Mississippi state-level screening by race (SMART/BRFSS prevalence tool) to add a race-specific screening comparison without MRP smoothing.

- [ ] If this frozen draft is reused, fill in any [PENDING] sources in the Numbers and sources table. The live combined paper is in `../../papers/02-oral-pharynx-cancer-disparities/`.

## Files
- `draft-v1.md` — abstract (draft-v1), intro, methods, results tables, discussion, references
- `results/p05_results.md` — first-pass results; `results/p05b_results.md` — adjusted and sensitivity models
- `results/p05_county_dataset.csv`, `results/p05b_county_dataset.csv` — county aggregates (82 rows)

## Numbers and sources

This folder was merged into Paper 02 on 2026-11-27 and is kept for provenance. The live combined manuscript is `papers/02-oral-pharynx-cancer-disparities/draft-v1.md`. The table below traces numbers in this folder’s frozen `draft-v1.md` only.

This table lists every data number in `draft-v1.md`. Section numbers, citation numbers, word counts, revision dates, and analysis conventions are omitted. The same statistic is given one row even when it recurs. Sources come only from this repository. Untraced sources are marked **[PENDING]**.

| Number | Where it appears (draft file + section) | Source |
|---|---|---|
| 82 Mississippi counties; SCP incidence and late-stage share 2019–2023; mortality 2020–2024; SCP suppresses cells with fewer than 16 cases in 5 years; county analyses use 69 (breast) and 75 (colorectal) counties with published late-stage shares | `draft-v1.md` Abstract (Methods); Methods (Sources) | State Cancer Profiles, accessed 2026-11-26. https://statecancerprofiles.cancer.gov/. `data-sources.md` §4c; `results/p05_results.md`. |
| CDC PLACES 2025 (BRFSS 2022: colorectal screening ages 45–75, mammography ages 50–74); PLACES 2023 release (BRFSS 2020) for sensitivity (CRC ages 50–75) | `draft-v1.md` Abstract (Methods); Methods (Sources) | CDC PLACES. `data-sources.md` §4g, §4j. |
| CHR 2025 / 25 March 2026 supplement: Medicare FFS mammography, women 65–74, 2023; HRSA AHRF PCP MD+DO excluding residents, 2023; USDA RUCC 2023 | `draft-v1.md` Abstract (Methods); Methods (Sources) | `data-sources.md` §4d, §4e, §4i. |
| Colorectal cancer screening recommended from age 45 | `draft-v1.md` Introduction | USPSTF. JAMA. 2021;325(19):1965–1977. Draft References [1]. |
| Colorectal, Mississippi vs US: incidence 45.7 (44.6–46.7) vs 36.9 (36.9–37.0); mortality 17.5 (16.9–18.1) vs 12.7 (12.7–12.8); % late stage 63.0 vs 60.2 | `draft-v1.md` Abstract (Results); Table 1 | State Cancer Profiles; `results/p05_results.md`. |
| Breast, Mississippi vs US: incidence 125.9 (123.5–128.3) vs 133.0 (132.8–133.3); mortality 23.6 (22.6–24.6) vs 18.9 (18.8–19.0); % late stage 35.1 vs 30.7 | `draft-v1.md` Abstract (Results); Table 1 | State Cancer Profiles; `results/p05_results.md`. |
| Cervix, Mississippi vs US: incidence 9.0 (8.4–9.7) vs 7.5 (7.4–7.6); mortality 3.6 (3.2–4.0) vs 2.1 (2.1–2.2); % late stage 55.7 vs 53.3 | `draft-v1.md` Table 1 | State Cancer Profiles; `results/p05_results.md`. |
| Colorectal, Black NH vs White NH: incidence 51.2 (49.3–53.2) vs 44.0 (42.8–45.3), RR 1.16 (no CI in the table); mortality 21.8 (20.6–23.1) vs 15.8 (15.1–16.6), RR 1.38 (1.28–1.49) | `draft-v1.md` Abstract (Results) (mortality RR); Table 2 | State Cancer Profiles; `results/p05_results.md`. Incidence RR 1.16 is the ratio of the published rates in Table 2 (51.2 / 44.0). |
| Breast, Black NH vs White NH: incidence 130.6 (126.6–134.8) vs 125.5 (122.5–128.6), RR 1.04 (no CI in this draft’s Table 2); mortality 29.5 (27.6–31.5) vs 20.7 (19.6–21.9), RR 1.43 (1.31–1.55) | `draft-v1.md` Abstract (Results); Table 2 | State Cancer Profiles; `results/p05_results.md`. (The 1.00–1.08 CI for the incidence ratio was added later in Paper 02’s merged draft, not in this frozen file.) |
| County screening, DRA (n = 47) vs non-DRA (n = 35), medians: Medicare mammography (CHR 2023) 40 vs 44, p = 0.003; PLACES mammography 50–74 (2022) 72.6 vs 72.4, p = 0.93; colorectal screening 45–75 (PLACES 2022) 54.7 vs 55.1, p = 0.17 | `draft-v1.md` Table 3 | CHR and PLACES; DRA list in `data-sources.md` §4f. `results/p05_results.md`. |
| County late-stage Spearman (breast n = 69, colorectal n = 75): Medicare mammography vs breast late stage rho −0.33 (p = 0.006); PLACES 2022 0.10 (0.40) / −0.04 (0.75); PLACES 2020 0.12 (0.32) / −0.11 (0.34); PCP per 10k (AHRF) −0.37 (0.002) / −0.32 (0.005); child poverty % 0.51 (<0.001) / −0.17 (0.15); % Black NH 0.43 (<0.001) / −0.22 (0.054) | `draft-v1.md` Abstract (Results) (rho −0.33, p=0.006); Table 4 | `results/p05_results.md`. |
| Adjusted OLS, breast late-stage (n = 69, R² = 0.35): Medicare mammography −0.04 (−0.35, 0.27); PCP/10k −0.48 (−0.86, −0.10); child poverty/10 +2.85 (1.19, 4.50); nonmetro −0.85 (−3.76, 2.05) | `draft-v1.md` Abstract (Results); paragraph after Table 4 | `results/p05b_results.md`. |
| Adjusted OLS, colorectal late-stage (n = 75, R² = 0.15): PLACES screening +0.14 (−0.70, 0.99); PCP/10k −0.91 (−1.55, −0.27) | `draft-v1.md` Abstract (Results); paragraph after Table 4 | `results/p05b_results.md`. |
| Black vs White Medicare mammography medians 42% vs 41% (n = 81, p = 0.41) | `draft-v1.md` Abstract (Results); paragraph after Table 4 | CHR 2023 race-specific Medicare mammography, where published. `results/p05_results.md`. |
