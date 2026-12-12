# Paper 02 conference abstract, backup version

Draft for review. Not submitted. Format target (250–500 words including title and headings) is GUPPI's recommendation and is not yet confirmed by Jake. Every number traces to `processed/conference_results.csv` (written by `scripts/c02_conference_analysis.py`) or a raw USCS line, listed below.

## Abstract

**Title:** Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States

**Introduction:** Nationally, Black Americans die of oral cavity and pharynx cancer less often than White Americans. A PubMed search found no population-based description of this pattern for Mississippi. We compared the Black/White mortality pattern in Mississippi with the US and neighboring states.

**Methods:** This ecological analysis used public aggregate data from State Cancer Profiles and U.S. Cancer Statistics for Black and White non-Hispanic residents. Outcomes were age-adjusted mortality (2020–2024) and incidence and stage (2019–2023). Late stage was regional or distant disease. The primary outcome was the Mississippi/US ratio of Black/White mortality rate ratios (RRs). Secondary comparisons were Alabama, Arkansas, Louisiana, and Tennessee, with Holm correction; secondary outcomes were incidence and stage. This hierarchy was set after reviewing preliminary results, which had used a Bonferroni correction for 20 tests. Confidence intervals (CIs) were approximated from published CIs.

**Results:** In Mississippi, Black residents had lower incidence than White residents (9.5 vs 15.6 per 100,000; 595 vs 1,852 cases; RR, 0.61; 95% CI, 0.55–0.67) but similar mortality (3.7 vs 3.5; 228 vs 438 deaths; RR, 1.06; 95% CI, 0.89–1.25). The US mortality RR was 0.80 (95% CI, 0.76–0.84). The Mississippi/US ratio of RRs was 1.32 (95% CI, 1.11–1.57; Bonferroni P=.03). It was 1.24–1.41 across the rounding of published rates and 1.28 (95% CI, 1.07–1.54) with U.S. Cancer Statistics rates. Against the US excluding Mississippi, the crude (not age-adjusted) ratio was 1.42 (95% CI, 1.21–1.68). The incidence RR was similar to the US (ratio, 0.99; 95% CI, 0.90–1.09). Late-stage share was higher in Black residents (73.1% vs 64.8% of all cases, including unstaged cases; ratio, 1.13; 95% CI, 1.06–1.20), while the late-stage incidence rate was lower (RR, 0.69; 95% CI, 0.62–0.77). Mississippi's mortality ratio exceeded Alabama's (1.56; 95% CI, 1.23–1.98; Holm P<.001) and Tennessee's (1.38; 95% CI, 1.08–1.77; Holm P=.03). Louisiana (1.12; 95% CI, 0.90–1.40) and Arkansas (1.06; 95% CI, 0.79–1.42) were not significant after correction.

**Conclusions:** In Mississippi, lower incidence in Black residents was not accompanied by lower mortality, unlike the national pattern, and the Mississippi/US difference held across sensitivity checks. These ecological data cannot explain the gap. Mortality and incidence cover different years, incidence uses bridged race and mortality single race, the 2020 incidence dip may affect the incidence ratio, and unstaged cases by race are not public. Individual-level registry data are needed to test whether stage, treatment, or access explain the difference.

## Counts

Measured by `scripts/c03_count_abstract.py`:

```
title words: 14
chars, 4 sections, without labels: 2639
chars, 4 sections, with labels: 2684
words incl. title and labels: 406
```

## Numbers and sources

| Number(s) | Definition | Source (paths relative to papers/02-oral-pharynx-cancer-disparities/conference/ unless noted) |
|---|---|---|
| 9.5; 15.6 | MS incidence per 100,000, Black NH vs White NH, 2019–2023 (SCP) | processed/conference_results.csv line 2–3 |
| 0.61; 0.55–0.67 | MS incidence RR, Black/White, approximate CI | processed/conference_results.csv line 4 |
| 3.7; 3.5 | MS mortality per 100,000, 2020–2024 (SCP) | processed/conference_results.csv line 8–9 |
| 1.06; 0.89–1.25 | MS mortality RR, approximate CI | processed/conference_results.csv line 10 |
| 0.80; 0.76–0.84 | US mortality RR, Black/White, 2020–2024 (SCP) | processed/conference_results.csv line 16 |
| 1.32; 1.11–1.57 | PRIMARY: MS/US ratio of mortality RRs (p = 0.0017) | processed/conference_results.csv line 17 |
| 1.24; 1.41 | Range of the primary ratio consistent with rounding of the 4 published rates | processed/conference_results.csv line 18–19 |
| 1.42; 1.21–1.68 | Crude (not age-adjusted) MS/(US excluding MS) ratio of mortality RRs, exact counts | processed/conference_results.csv line 28 |
| 0.99; 0.90–1.09 | MS/US ratio of incidence RRs | processed/conference_results.csv line 38 |
| 73.1; 64.8 | MS late-stage share, % of all cases including unstaged (SCP) | processed/conference_results.csv line 11–12 |
| 1.13; 1.06–1.20 | Ratio of late-stage shares | processed/conference_results.csv line 13 |
| 0.69; 0.62–0.77 | MS late-stage incidence RR (6.9 vs 10.0 per 100,000) | processed/conference_results.csv line 7 |
| 1.56 | MS/AL ratio of mortality RRs; Holm p = 0.0009 (written P<.001) | processed/conference_results.csv line 31 |
| 1.38 | MS/TN ratio; Holm p = 0.0308 (written P=.03) | processed/conference_results.csv line 37 |
| 1.12 | MS/LA ratio; Holm p = 0.64 | processed/conference_results.csv line 35 |
| 1.06 | MS/AR ratio; Holm p = 0.71 | processed/conference_results.csv line 33 |
| 2020–2024; 2019–2023; 100,000; 95; 4 | Periods, rate unit, CI level, number of neighboring states | SCP footnotes |
| 595; 1,852 | Exact 5-year cases 2019–2023 (USCS) | phase1/raw/uscs/byarea_oral_states.csv line 978, phase1/raw/uscs/byarea_oral_states.csv line 996 |
| 228; 438 | Exact 5-year deaths 2020–2024 (USCS) | phase1/raw/uscs/byarea_oral_states.csv line 864, phase1/raw/uscs/byarea_oral_states.csv line 1017 |
| 1.23–1.98; 1.08–1.77; 0.90–1.40; 0.79–1.42 | CIs for the MS/AL, MS/TN, MS/LA, MS/AR ratios | processed/conference_results.csv line 31, processed/conference_results.csv line 37, processed/conference_results.csv line 35, processed/conference_results.csv line 33 |
| 1.28; 1.07–1.54 | Primary ratio with USCS rates (19 age groups) | processed/conference_results.csv line 24 |
| 20 | Earlier Bonferroni analysis: 20 tests; Bonferroni-adjusted p for the primary = 0.034 (written P=.03) | processed/conference_results.csv line 41 |
| 2020 | Single-year incidence RR in MS was lowest in 2020 (0.54 vs 0.57–0.69 in other years) | processed/conference_results.csv line 44 |
