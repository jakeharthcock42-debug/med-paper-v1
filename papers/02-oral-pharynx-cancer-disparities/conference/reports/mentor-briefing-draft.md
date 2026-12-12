# DRAFT: Faculty mentor briefing, Paper 02 conference abstract

**For Jake only. Draft, not sent.** Fill [PENDING] fields. Contact no one from this file.

To: [PENDING: faculty mentor name]
From: Jake Harthcock
Date: [PENDING]
Submission deadline: **December 16, 2026, 10:59 PM CT** (internal target December 15, 2026). [PENDING: confirm the deadline with the mentor]

## Research question
Nationally, Black Americans die of oral cavity and pharynx cancer less often than White Americans. Does Mississippi show the same Black/White mortality pattern, or a different one? Incidence and stage at diagnosis are secondary outcomes.

## Design
Ecological analysis of public, aggregate data for Black and White non-Hispanic residents. Mortality: CDC WONDER, age-adjusted to the 2000 US standard, 2019–2023 (WONDER exports checked against an independent second pull). Incidence and stage: State Cancer Profiles, 2019–2023. The primary outcome is the ratio of Mississippi's Black/White mortality rate ratio to that of the US excluding Mississippi. Comparisons with Alabama, Arkansas, Louisiana and Tennessee are secondary, with Holm correction. This hierarchy was set after the preliminary results were reviewed; it was not pre-specified.

## Validated findings
Source files: W = `processed/wonder_mortality_2019_2023.csv`, C = `processed/conference_results.csv`. Full table: `reports/wonder_update_2026-12-12.md`.

| Finding | Estimate (95% CI) | Line |
|---|---|---|
| Mississippi mortality per 100,000, Black vs White, 2019–2023 | 3.82 vs 3.41 | W 2–3 |
| Mississippi Black/White mortality RR | 1.12 (0.95–1.32) | W 4 |
| US excluding Mississippi, Black vs White | 2.40 vs 2.90 | W 20–21 |
| US excluding Mississippi Black/White mortality RR | 0.83 (0.80–0.85) | W 22 |
| **Primary: Mississippi / US-excluding-Mississippi ratio of mortality RRs** | **1.35 (1.14–1.60); P<.001; Bonferroni-20 P=.009** | W 23 |
| Sensitivity: Mississippi / whole-US ratio of mortality RRs | 1.34 (1.13–1.59) | W 25 |
| Alabama (RR 0.70): ratio of RRs | 1.60 (1.27–2.03); Holm P<.001 | W 7, 27 |
| Tennessee (RR 0.78): ratio of RRs | 1.44 (1.13–1.84); Holm P=.009; Bonferroni-20 P=.06 | W 16, 30 |
| Louisiana (RR 1.00): ratio of RRs | 1.12 (0.90–1.40); Holm P=.64 | W 13, 29 |
| Arkansas (RR 1.02): ratio of RRs | 1.10 (0.82–1.48); Holm P=.64 | W 10, 28 |
| Mississippi incidence per 100,000, Black vs White | 9.5 vs 15.6; RR 0.61 (0.55–0.67) | C 2–4 |
| Mississippi / US ratio of incidence RRs | 0.99 (0.90–1.09) | C 38 |
| Late-stage share, Black vs White (% of all cases, including unstaged) | 73.1% vs 64.8%; ratio 1.13 (1.06–1.20) | C 11–13 |
| Late-stage incidence RR, Black vs White (6.9 vs 10.0 per 100,000) | 0.69 (0.62–0.77) | C 5–7 |

Mississippi's Black/White mortality RR is not significantly different from 1 on its own (1.12; the CI includes 1); the finding is that it differs from the national RR (0.83). The result holds with either correction for the primary comparison; Tennessee is significant by Holm but not by Bonferroni-20.

## Clinical significance (modest)
Mississippi's Black/White mortality pattern differs from the national one (Black residents are not at lower mortality risk than White residents, unlike elsewhere in the US), even though its incidence pattern (lower in Black residents) matches the national one. Black Mississippians are also more often diagnosed at a late stage (as a share of cases), although their late-stage incidence rate is lower. These are population-level patterns. They cannot show why the difference exists, but they may justify further study of stage, treatment and access with registry data.

## Limitations
- Ecological data; no individual-level information; no causal conclusions.
- Incidence uses bridged race and mortality uses single race; the two are not strictly comparable. Mortality and incidence now cover the same years (2019–2023).
- The 2020 drop in cancer diagnoses during COVID-19 may slightly lower the 2019–2023 incidence RR in Mississippi (single-year RR 0.54 in 2020).
- CIs for ratios are approximate (log-normal from exported standard errors).
- Unstaged cases by race are not publicly available.
- The comparison hierarchy was revised after preliminary results were reviewed.

## Decisions requested from the mentor
- [PENDING: mentor approval of the abstract and title]
- [PENDING: authorship and senior author]
- [PENDING: whether a Human Research Office determination is needed (draft request: `../hro-determination-request-v3-draft.md`)]
