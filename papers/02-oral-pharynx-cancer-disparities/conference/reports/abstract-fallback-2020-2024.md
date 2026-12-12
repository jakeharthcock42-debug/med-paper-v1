# Paper 02 conference abstract, primary version

Draft for review. Not submitted. Format target (≤1,800 characters including spaces across Introduction, Methods, Results and Conclusions; title ≤15 words, not counted) is GUPPI's recommendation and is not yet confirmed by Jake. Every number traces to `processed/conference_results.csv` (written by `scripts/c02_conference_analysis.py`) or a raw USCS line, listed below.

## Abstract

**Title:** Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States

**Introduction:** Nationally, Black Americans die of oral cavity and pharynx cancer less often than White Americans. We compared this pattern in Mississippi with the US.

**Methods:** Ecological analysis of public aggregate data (State Cancer Profiles; U.S. Cancer Statistics) for Black and White non-Hispanic residents: age-adjusted mortality (2020–2024) and incidence and stage (2019–2023). Late stage was regional or distant. The primary outcome was the Mississippi/US ratio of Black/White mortality rate ratios (RRs); 4 neighboring states were secondary, with Holm correction. This hierarchy was set after reviewing preliminary results. Confidence intervals (CIs) are approximate.

**Results:** In Mississippi, Black residents had lower incidence than White residents (9.5 vs 15.6 per 100,000; RR, 0.61; 95% CI, 0.55–0.67) but similar mortality (3.7 vs 3.5; RR, 1.06; 0.89–1.25). The US mortality RR was 0.80 (0.76–0.84), so the Mississippi/US ratio was 1.32 (1.11–1.57); it ranged 1.24–1.41 under rounding, and the crude (not age-adjusted) ratio against the US excluding Mississippi was 1.42 (1.21–1.68). The incidence RR was similar to the US (ratio, 0.99; 0.90–1.09). Late-stage share was higher in Black residents (73.1% vs 64.8% of all cases, including unstaged; ratio, 1.13; 1.06–1.20), but the late-stage incidence rate was lower (RR, 0.69; 0.62–0.77). Mississippi's ratio exceeded Alabama's (1.56; Holm P<.001) and Tennessee's (1.38; Holm P=.03); Louisiana (1.12) and Arkansas (1.06) were not significant after correction.

**Conclusions:** Mississippi's Black/White mortality ratio exceeded the national ratio while its incidence ratio did not. Ecological data cannot explain why; mortality and incidence periods and race definitions differ.

## Counts

Measured by `scripts/c03_count_abstract.py`:

```
title words: 14
chars, 4 sections, without labels: 1687
chars, 4 sections, with labels: 1732
words incl. title and labels: 259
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
