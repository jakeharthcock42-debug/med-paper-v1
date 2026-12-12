# Paper 02 conference abstract v4, primary (1,800-character format)

Draft for review. Not submitted. Format target: ≤1,800 characters across Introduction, Methods, Results and Conclusions; title ≤15 words. Mortality: CDC WONDER 2019–2023 (9-decimal exports in `raw/wonder/`, `scripts/c04_wonder_mortality.py`). Incidence and stage: State Cancer Profiles 2019–2023 (`scripts/c02_conference_analysis.py`). No mortality-to-incidence ratio and no county analysis. No venue name in the abstract text. Every number traces to a file and line below. Prepared 2026-12-12 under Jake's typed approval of the v4 package (chat, 3:44 PM CT); revised with the independent reviewer's final-check fixes F2, F3 and the Bonferroni-20 wording under Jake's typed approval (chat, 3:57 PM CT). Changes from v3: `changelog-v4.md`. AI-use disclosure: AI tools helped draft and check this abstract; disclose this if the venue asks, and confirm the wording with the faculty mentor.

## Abstract

**Title:** Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States

**Introduction:** Nationally, Black Americans have lower oral cavity and pharynx cancer mortality than White Americans. We asked whether Mississippi shows the same pattern.

**Methods:** Ecological study of public aggregate data on Black and White non-Hispanic residents of Mississippi, the US, and 4 bordering states, 2019–2023: age-adjusted mortality (CDC WONDER), incidence, and late-stage (regional or distant) diagnosis (State Cancer Profiles). The primary outcome was the ratio of Black/White mortality rate ratios (RRs), Mississippi vs the US excluding Mississippi; states were secondary (Holm correction). This hierarchy was set after preliminary results, which used a 20-test Bonferroni correction (Bonferroni-20).

**Results:** In Mississippi, incidence was lower in Black than White residents (9.5 vs 15.6 per 100,000; RR, 0.61; 95% CI, 0.55–0.67), but the mortality RR was 1.12 (0.95–1.32). Elsewhere in the US it was 0.83 (0.80–0.85), so the ratio of RRs was 1.35 (1.14–1.60; P<.001; Bonferroni-20 P=.009). The ratio of incidence RRs versus the US was 0.99 (0.90–1.09). Late stage made up 73.1% of Black and 64.8% of White cases (unstaged included), but the late-stage incidence RR was 0.69 (0.62–0.77). Mississippi's mortality RR exceeded Alabama's (0.70; ratio of RRs, 1.60; Holm P<.001) and Tennessee's (0.78; 1.44; Holm P=.009; Bonferroni-20 P=.06); Louisiana (1.12) and Arkansas (1.10) ratios were not significant (Holm P=.64).

**Conclusions:** Mississippi's Black/White mortality RR exceeded the national RR but did not differ significantly from 1. Causes cannot be inferred. Limitations: bridged-race incidence vs single-race mortality, 2020 COVID-19 disruption of diagnoses, and approximate CIs.

## Counts

Measured by `scripts/c03_count_abstract.py` (Python len of Unicode characters, spaces included; with-labels count adds "Label: " prefixes):

```
title words: 14
chars, 4 sections, without labels: 1650
chars, 4 sections, with labels: 1695
words incl. title and labels: 256
```

## Numbers and sources

| Number(s) | Definition | Source (paths relative to papers/02-oral-pharynx-cancer-disparities/conference/ unless noted) |
|---|---|---|
| 2019–2023; 100,000; 95; 4 | Study period, rate unit, CI level, number of bordering states (AL, AR, LA, TN) | raw/wonder/q1_states_precise.txt footer line 138 (Year/Month) and line 144 (Calculate Rates Per) |
| 9.5; 15.6 | MS incidence per 100,000, Black NH vs White NH, 2019–2023 (SCP) | processed/conference_results.csv line 2–3 |
| 0.61; 0.55–0.67 | MS incidence RR, Black/White, approximate CI | processed/conference_results.csv line 4 |
| 1.12; 0.95–1.32 | MS Black/White mortality RR, approximate CI (1.1197; 0.947–1.323), WONDER 2019–2023 | processed/wonder_mortality_2019_2023.csv line 4 |
| 0.83; 0.80–0.85 | US-excluding-MS Black/White mortality RR (0.8267; 0.802–0.852) | processed/wonder_mortality_2019_2023.csv line 22 |
| 1.35; 1.14–1.60 | PRIMARY: MS / US-excluding-MS ratio of mortality RRs (1.3544; 1.143–1.605) | processed/wonder_mortality_2019_2023.csv line 23 |
| P<.001 | Primary P = 0.00045 (unadjusted) | processed/wonder_mortality_2019_2023.csv line 23 |
| Bonferroni-20 P=.009 | min(1, 20 x 0.00045) = 0.0091 | processed/wonder_mortality_2019_2023.csv line 23 (column p_bonf20) |
| 1.34; 1.13–1.59 | Sensitivity: MS / all-US ratio of mortality RRs (1.3399; 1.131–1.587); not in the AAO v4 text after the final-check trim, kept in the backup | processed/wonder_mortality_2019_2023.csv line 25 |
| 0.99; 0.90–1.09 | MS/US ratio of incidence RRs (0.9887) | processed/conference_results.csv line 38 |
| 73.1; 64.8 | MS late-stage share, % of all cases including unstaged (SCP), Black vs White | processed/conference_results.csv line 11–12 |
| 0.69; 0.62–0.77 | MS late-stage incidence RR (6.9 vs 10.0 per 100,000) | processed/conference_results.csv line 7 |
| 0.70; 1.60 | AL Black/White mortality RR (0.6982); MS/AL ratio of RRs (1.6037); Holm P = 0.00037 (written P<.001) | processed/wonder_mortality_2019_2023.csv line 7; processed/wonder_mortality_2019_2023.csv line 27 |
| 0.78; 1.44 | TN Black/White mortality RR (0.7757); MS/TN ratio of RRs (1.4435) | processed/wonder_mortality_2019_2023.csv line 16; processed/wonder_mortality_2019_2023.csv line 30 |
| .009; .06 | TN Holm P = 0.0088; Bonferroni-20 P = 0.0585 | processed/wonder_mortality_2019_2023.csv line 30 |
| 1.12; 1.10 | MS/LA ratio (1.1192) and MS/AR ratio (1.0989) | processed/wonder_mortality_2019_2023.csv line 29; processed/wonder_mortality_2019_2023.csv line 28 |
| .64 | Holm P = 0.6376 for both LA and AR | processed/wonder_mortality_2019_2023.csv line 29; processed/wonder_mortality_2019_2023.csv line 28 |
| 20 | Earlier Phase 1 Bonferroni family: 20 tests | phase1/processed/ws2_ms_vs_comparators.csv lines 2–21 (20 comparisons) |
| 2020 | Single-year MS incidence RR was lowest in 2020 (0.54 vs 0.57-0.69 in 2019, 2021-2023) | processed/conference_results.csv line 44; processed/conference_results.csv line 42; processed/conference_results.csv line 46; processed/conference_results.csv line 48; processed/conference_results.csv line 50 |
| 19 | Part of the name COVID-19 (not a result) | n/a |
