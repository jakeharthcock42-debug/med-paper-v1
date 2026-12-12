# Paper 02 conference abstract v3 (2019–2023 WONDER mortality), primary version

Draft for review. Not submitted. Format target (≤1,800 characters across Introduction, Methods, Results and Conclusions; title ≤15 words, not counted) is a target recommended through GUPPI, not confirmed by Jake. 2019–2023 mortality is from CDC WONDER (9-decimal exports in `raw/wonder/`, analysed by `scripts/c04_wonder_mortality.py`); incidence and stage are from State Cancer Profiles (`scripts/c02_conference_analysis.py`). Mortality-to-incidence ratios and county analyses are not used. Every number traces to a file and line below.

## Abstract

**Title:** Lower Incidence, Similar Mortality: Black–White Oral Cavity and Pharynx Cancer in Mississippi Versus the US

**Introduction:** Nationally, Black Americans have lower oral cavity and pharynx cancer mortality than White Americans. We compared this pattern in Mississippi with the rest of the US.

**Methods:** Ecological analysis of public aggregate data (CDC WONDER; State Cancer Profiles) for Black and White non-Hispanic residents of Mississippi, the US, and 4 bordering states: age-adjusted mortality, incidence, and late-stage (regional or distant) diagnosis, 2019–2023. The primary outcome was the Mississippi vs US-excluding-Mississippi ratio of Black/White mortality rate ratios (RRs); states were secondary (Holm correction). This hierarchy was set after reviewing preliminary results (Bonferroni correction, 20 tests). Confidence intervals (CIs) are approximate.

**Results:** Mississippi's Black residents had lower incidence than White residents (9.5 vs 15.6 per 100,000; RR, 0.61; 95% CI, 0.55–0.67) but not lower mortality (3.8 vs 3.4; RR, 1.12; 0.95–1.32). The mortality RR excluding Mississippi was 0.83 (0.80–0.85); the ratio of RRs was 1.35 (1.14–1.60; P<.001; Bonferroni-20 P=.009), and 1.34 (1.13–1.59) for the whole US. The incidence ratio of RRs versus the US was 0.99 (0.90–1.09). Late stage was more common in Black residents (73.1% vs 64.8% of all cases, including unstaged), but the late-stage incidence rate was lower (RR, 0.69; 0.62–0.77). Mississippi's mortality RR exceeded Alabama's (0.70; ratio of RRs, 1.60; Holm P<.001) and Tennessee's (0.78; 1.44; Holm P=.009; Bonferroni-20 P=.06), but not Louisiana's or Arkansas's (ratios, 1.12, 1.10; Holm P=.64).

**Conclusions:** Mississippi's Black/White mortality RR exceeded the US RR; incidence RRs were similar. Ecological data cannot say why. Limitations: bridged-race incidence versus single-race mortality, the 2020 incidence dip, and approximate CIs.

## Counts

Measured by `scripts/c03_count_abstract.py`:

```
title words: 15
chars, 4 sections, without labels: 1755
chars, 4 sections, with labels: 1800
words incl. title and labels: 269
```

## Numbers and sources

| Number(s) | Definition | Source (paths relative to papers/02-oral-pharynx-cancer-disparities/conference/ unless noted) |
|---|---|---|
| 2019–2023; 100,000; 95; 4 | Study period, rate unit, CI level, number of neighboring states | raw/wonder/q1_states_precise.txt footer (Year/Month, Calculate Rates Per) |
| 9.5; 15.6 | MS incidence per 100,000, Black NH vs White NH, 2019–2023 (SCP) | processed/conference_results.csv line 2–3 |
| 0.61; 0.55–0.67 | MS incidence RR, Black/White, approximate CI | processed/conference_results.csv line 4 |
| 3.8; 3.4 | MS age-adjusted mortality per 100,000, 2019–2023 (WONDER, 9-decimal export) | processed/wonder_mortality_2019_2023.csv line 2–3; raw/wonder/q1_states_precise.txt line 50–51 |
| 1.12; 0.95–1.32 | MS Black/White mortality RR, approximate CI (1.1197; 0.947–1.323) | processed/wonder_mortality_2019_2023.csv line 4 |
| 0.83; 0.80–0.85 | US-excluding-MS Black/White mortality RR (0.8267) | processed/wonder_mortality_2019_2023.csv line 22 |
| 1.35; 1.14–1.60 | PRIMARY: MS / US-excluding-MS ratio of mortality RRs (P = 0.00045) | processed/wonder_mortality_2019_2023.csv line 23 |
| P<.001 | Primary P = 0.00045 (unadjusted) | processed/wonder_mortality_2019_2023.csv line 23 |
| Bonferroni-20 P=.009 | min(1, 20 x 0.00045) = 0.0091 | processed/wonder_mortality_2019_2023.csv line 23 (column p_bonf20) |
| 1.34; 1.13–1.59 | Sensitivity: MS / all-US ratio of mortality RRs | processed/wonder_mortality_2019_2023.csv line 25 |
| 0.99; 0.90–1.09 | MS/US ratio of incidence RRs | processed/conference_results.csv line 38 |
| 73.1; 64.8 | MS late-stage share, % of all cases including unstaged (SCP) | processed/conference_results.csv line 11–12 |
| 0.69; 0.62–0.77 | MS late-stage incidence RR (6.9 vs 10.0 per 100,000) | processed/conference_results.csv line 7 |
| 0.70; 1.60 | AL Black/White mortality RR (0.6982); MS/AL ratio of RRs (1.6037); Holm P = 0.00037 (written P<.001) | processed/wonder_mortality_2019_2023.csv line 7; processed/wonder_mortality_2019_2023.csv line 27 |
| 0.78; 1.44 | TN Black/White mortality RR (0.7757); MS/TN ratio of RRs (1.4435) | processed/wonder_mortality_2019_2023.csv line 16; processed/wonder_mortality_2019_2023.csv line 30 |
| .009; .06 | TN Holm P = 0.0088; Bonferroni-20 P = 0.0585 | processed/wonder_mortality_2019_2023.csv line 30 |
| 1.12; 1.10 | MS/LA ratio (1.1192) and MS/AR ratio (1.0989) | processed/wonder_mortality_2019_2023.csv line 29; processed/wonder_mortality_2019_2023.csv line 28 |
| .64 | Holm P = 0.6376 for both LA and AR | processed/wonder_mortality_2019_2023.csv line 29; processed/wonder_mortality_2019_2023.csv line 28 |
| 2020 | Single-year MS incidence RR was lowest in 2020 (0.54 vs 0.57-0.69 in 2019, 2021-2023) | processed/conference_results.csv line 44; processed/conference_results.csv line 42; processed/conference_results.csv line 46; processed/conference_results.csv line 48; processed/conference_results.csv line 50 |
