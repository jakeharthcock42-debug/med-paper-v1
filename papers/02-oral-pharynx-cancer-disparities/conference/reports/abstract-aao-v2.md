# Paper 02 abstract v2 (2019–2023 mortality pending)

Draft for review. Not submitted. All new work on branch `paper02-conference-abstract`. Prepared 2026-12-12 under the submission sprint brief (target deadline Dec 16, 2026, 10:59 PM CT).

Changes from `abstract-conference-1800char.md` (kept unchanged as the 2020–2024 fallback, also copied to `abstract-fallback-2020-2024.md`):
- Mortality moves to the common 2019–2023 period from CDC WONDER; every 2019–2023 mortality number is a **[PENDING-WONDER]** placeholder until `scripts/c04_wonder_mortality.py` is run on the exports.
- Primary comparison is Mississippi vs the US excluding Mississippi (age-adjusted, once WONDER is in); the whole-US comparison is also shown.
- Content order: national mortality comparison, then the racial incidence difference, then stage at diagnosis (late-stage proportion and late-stage incidence rate).
- The mortality-to-incidence ratio is not used anywhere (Jake's rule). No county provider analysis.
- The statement that the comparison hierarchy was set after reviewing preliminary results is kept.

## Abstract

**Title:** Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States

**Introduction:** Nationally, Black Americans die of oral cavity and pharynx cancer less often than White Americans. We compared this Black/White mortality pattern in Mississippi with the US, then compared incidence and stage at diagnosis.

**Methods:** Ecological analysis of public aggregate data for Black and White non-Hispanic residents: age-adjusted mortality (CDC WONDER, 2019–2023) and incidence and stage (State Cancer Profiles, 2019–2023). Late stage was regional or distant. The primary outcome was the Mississippi/(US excluding Mississippi) ratio of Black/White mortality rate ratios (RRs); 4 neighboring states were secondary, with Holm correction. This hierarchy was set after reviewing preliminary results. Confidence intervals (CIs) for ratios are approximate.

**Results:** The Black/White mortality RR was [PENDING-WONDER] in Mississippi and [PENDING-WONDER] in the US excluding Mississippi; the ratio was [PENDING-WONDER] (95% CI, [PENDING-WONDER]), and [PENDING-WONDER] against the whole US. Mississippi had a lower Black than White incidence (9.5 vs 15.6 per 100,000; RR, 0.61; 95% CI, 0.55–0.67); the Mississippi/US ratio of incidence RRs was 0.99 (0.90–1.09). Late-stage share was higher in Black than White residents (73.1% vs 64.8% of all cases, including unstaged; ratio, 1.13; 1.06–1.20), while the late-stage incidence rate was lower (RR, 0.69; 0.62–0.77). [PENDING-WONDER: neighboring-state mortality comparisons with Holm, if they fit.]

**Conclusions:** [PENDING-WONDER: conclusion based on the 2019–2023 mortality results.] These ecological data cannot explain the pattern. Incidence uses bridged race and mortality single race, and unstaged cases by race are not public.

## Counts

Measured by `scripts/c03_count_abstract.py` on this file:

```
title words: 14
chars, 4 sections, without labels: 1636
chars, 4 sections, with labels: 1681
words incl. title and labels: 246
```

## Titles (15 words or fewer)

| Title | Words | Note |
|---|---|---|
| Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States | 14 | current title |
| Black-White Mortality Disparity in Oral Cavity and Pharynx Cancer: Mississippi Compared With the United States | 15 | alternative |
| Mississippi's Black-White Pattern of Oral Cavity and Pharynx Cancer Mortality Differs From the National Pattern | 15 | alternative; directional claim, use only if the 2019-2023 result supports it |
| Oral Cavity and Pharynx Cancer Mortality, Incidence, and Stage in Mississippi vs the United States | 15 | alternative; covers all three content areas |

## Numbers and sources

| Number(s) | Definition | Source (paths relative to papers/02-oral-pharynx-cancer-disparities/conference/) |
|---|---|---|
| [PENDING-WONDER] | 2019–2023 Black/White mortality RRs and ratios of RRs | processed/wonder_mortality_2019_2023.csv (after c04 runs on the WONDER exports) |
| 9.5; 15.6 | MS incidence per 100,000, Black NH vs White NH, 2019–2023 (SCP) | processed/conference_results.csv line 2–3 |
| 0.61; 0.55–0.67 | MS incidence RR, Black/White, approximate CI | processed/conference_results.csv line 4 |
| 0.99; 0.90–1.09 | MS/US ratio of incidence RRs | processed/conference_results.csv line 38 |
| 73.1; 64.8 | MS late-stage share, % of all cases including unstaged (SCP) | processed/conference_results.csv line 11–12 |
| 1.13; 1.06–1.20 | Ratio of late-stage shares | processed/conference_results.csv line 13 |
| 0.69; 0.62–0.77 | MS late-stage incidence RR (6.9 vs 10.0 per 100,000) | processed/conference_results.csv line 7 |
| 2019–2023; 100,000; 95; 4 | Periods, rate unit, CI level, number of neighboring states | SCP footnotes; WONDER query parameters |
