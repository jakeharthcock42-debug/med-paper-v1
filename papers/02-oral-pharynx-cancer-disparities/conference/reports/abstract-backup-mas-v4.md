# Paper 02 conference abstract v4, backup (250–500 words)

Draft for review. Not submitted. Format target: 250–500 words including title and headings. Mortality: CDC WONDER 2019–2023 (9-decimal exports in `raw/wonder/`, `scripts/c04_wonder_mortality.py`). Incidence and stage: State Cancer Profiles 2019–2023 (`scripts/c02_conference_analysis.py`). No mortality-to-incidence ratio and no county analysis. No venue name in the abstract text. Every number traces to a file and line below. Prepared 2026-12-12 under Jake's typed approval of the v4 package (chat, 3:44 PM CT). Changes from v3: `changelog-v4.md`. AI-use disclosure: AI tools helped draft and check this abstract; disclose this if the venue asks, and confirm the wording with the faculty mentor.

## Abstract

**Title:** Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States

**Introduction:** Nationally, Black Americans have lower oral cavity and pharynx cancer mortality than White Americans. We found no Mississippi-specific report of this pattern in a PubMed search (December 2026). We asked whether the Black/White mortality pattern in Mississippi differs from the rest of the US and from neighboring states, and examined incidence and stage at diagnosis.

**Methods:** This ecological study used public aggregate data from CDC WONDER (underlying cause of death, ICD-10 C00–C14, single race, 2000 US standard population) and State Cancer Profiles for Black and White non-Hispanic residents of Mississippi, the US, the US excluding Mississippi, and Alabama, Arkansas, Louisiana, and Tennessee. Age-adjusted mortality, incidence, and late-stage (regional or distant) diagnosis cover 2019–2023. The primary outcome was the ratio of Black/White mortality rate ratios (RRs), Mississippi versus the US excluding Mississippi. The whole US was a sensitivity comparison. Secondary comparisons were the four neighboring states, with Holm correction; secondary outcomes were incidence and stage. This hierarchy was set after reviewing preliminary results, which had used a Bonferroni correction for 20 tests; Bonferroni-20 P values are reported alongside. Confidence intervals (CIs) for ratios are approximate (log-normal, from exported standard errors).

**Results:** In Mississippi, incidence was lower in Black than White residents (9.5 vs 15.6 per 100,000; 595 vs 1,852 cases; RR, 0.61; 95% CI, 0.55–0.67), but the mortality RR was 1.12 (3.8 vs 3.4 per 100,000; 227 vs 420 deaths; 95% CI, 0.95–1.32). Elsewhere in the US, the mortality RR was 0.83 (95% CI, 0.80–0.85). The ratio of RRs was 1.35 (95% CI, 1.14–1.60; P<.001; Bonferroni-20 P=.009), and 1.34 (95% CI, 1.13–1.59) versus the whole US. The ratio of incidence RRs versus the US was 0.99 (95% CI, 0.90–1.09). A larger share of Black than White cases were late stage (73.1% vs 64.8% of all cases, including unstaged; ratio, 1.13; 95% CI, 1.06–1.20), but the late-stage incidence rate was lower (6.9 vs 10.0 per 100,000; RR, 0.69; 95% CI, 0.62–0.77). Mississippi's mortality RR exceeded Alabama's (0.70; ratio of RRs, 1.60; 95% CI, 1.27–2.03; Holm P<.001) and Tennessee's (0.78; ratio, 1.44; 95% CI, 1.13–1.84; Holm P=.009; Bonferroni-20 P=.06). Ratios versus Louisiana (RR 1.00; ratio, 1.12; 95% CI, 0.90–1.40) and Arkansas (RR 1.02; ratio, 1.10; 95% CI, 0.82–1.48) were not significant (Holm P=.64).

**Conclusions:** Mississippi's Black/White mortality RR exceeded the RR in the rest of the US, while the ratio of incidence RRs (0.99) was not significant. Mississippi's own mortality RR was not significantly above 1. These ecological data cannot identify causes. Limitations include bridged-race incidence versus single-race mortality, possible misclassification of race on death certificates, the 2020 COVID-19 disruption of cancer diagnoses, approximate CIs, a comparison hierarchy set after preliminary results, and the lack of public unstaged-case counts by race. Individual-level registry data are needed to test whether stage, treatment, or access explain the pattern.

## Counts

Measured by `scripts/c03_count_abstract.py` (Python len of Unicode characters, spaces included; with-labels count adds "Label: " prefixes):

```
title words: 14
chars, 4 sections, without labels: 3090
chars, 4 sections, with labels: 3135
words incl. title and labels: 479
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
| 1.34; 1.13–1.59 | Sensitivity: MS / all-US ratio of mortality RRs (1.3399; 1.131–1.587) | processed/wonder_mortality_2019_2023.csv line 25 |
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
| 595; 1,852 | Exact 5-year cases 2019–2023 (USCS) | phase1/raw/uscs/byarea_oral_states.csv line 978; phase1/raw/uscs/byarea_oral_states.csv line 996 |
| 227; 420 | MS deaths, Black vs White, 2019–2023 (WONDER) | raw/wonder/q1_states_precise.txt lines 50–51 |
| 3.8; 3.4 | MS age-adjusted mortality per 100,000 (3.8187; 3.4106) | processed/wonder_mortality_2019_2023.csv line 2–3 |
| 1.00; 1.02 | LA and AR Black/White mortality RRs (1.0004; 1.0189) | processed/wonder_mortality_2019_2023.csv line 13; processed/wonder_mortality_2019_2023.csv line 10 |
| 1.27–2.03; 1.13–1.84; 0.90–1.40; 0.82–1.48 | CIs for MS/AL, MS/TN, MS/LA, MS/AR ratios of RRs | processed/wonder_mortality_2019_2023.csv line 27; processed/wonder_mortality_2019_2023.csv line 30; processed/wonder_mortality_2019_2023.csv line 29; processed/wonder_mortality_2019_2023.csv line 28 |
| 6.9; 10.0 | MS late-stage incidence per 100,000, Black vs White (SCP) | processed/conference_results.csv line 5–6 |
| 1.13; 1.06–1.20 | Ratio of late-stage shares | processed/conference_results.csv line 13 |
| 10; 00; 14 | ICD-10 codes C00–C14 (query definition) | raw/wonder/q1_states_precise.txt footer (ICD-10 Codes) |
| 2000 | 2000 US standard population | raw/wonder/q1_states_precise.txt footer line 143 |
| 2026 | PubMed search run 2026-12-12 (query M2, 6 records, none a Mississippi Black/White comparison) | phase1/raw/pubmed/pubmed_results.json (run line 2; query M2 line 74) |
