# 06 — Medicare Audiology and ENT Services by County

**Working title**: Medicare Audiology and ENT Services by County
**Status**: **Not started** (scaffolded 2026-12-03 at Jake's request; Jake made this the active paper). Provisional analysis plan written 2026-12-03 (below); no data pulled, no abstract written, no numbers recorded.
**Abstract limit (project standard, Jake 2026-11-27): ≤500 words including section labels.**
**Data**: Public only (CMS public file; Mississippi county gradients already in Paper 01). No UMMC Explorer data.
**Companion to**: [`../01-hearing-loss-disparities/`](../01-hearing-loss-disparities/README.md). Paper 01 stays open on its ICD-10-CM wording question.

## Aim
Map CMS public-file Medicare audiology and ENT utilization counts by Mississippi county against the racial and rural gradients from Paper 01 (county percent Black, rural share, and hearing-disability prevalence; see [`../01-hearing-loss-disparities/county-analysis.md`](../01-hearing-loss-disparities/county-analysis.md)).

## Analysis plan (provisional, written 2026-12-03; revise after the CMS file check)

Only what the aim and data-sources entry 4m state is fixed here. Everything else is [PENDING] until the file is in hand. No number below has been pulled.

- **Question**: Do Mississippi counties with a higher percent Black population, a higher rural share, or higher hearing-disability prevalence have lower Medicare audiology and ENT utilization? This is an ecological, county-level comparison, not a patient-level one.
- **Unit of analysis**: Mississippi county (82 counties). County assignment of utilization counts [PENDING]: the CMS file may report provider ZIP or state only; if county is not reported, the plan changes (entry 4m).
- **Outcome measures [PENDING]**: counts of Medicare audiology and ENT services, and the number of beneficiaries and providers, by county, if the file reports them. Denominator [PENDING]: Medicare beneficiaries per county, or county population; the source is not chosen. Whether a CMS geographic-variation file is a better county-level source is open (entry 4m).
- **Race and geography covariates (from Paper 01, already public and recorded in `../01-hearing-loss-disparities/county-analysis.md`)**: county percent Black (ACS 5-year 2020–2024 and County Health Rankings 2023), percent rural (County Health Rankings, 2020 Census), and hearing-disability prevalence (CDC PLACES 2025 release, BRFSS 2023). Whether the CMS file reports patient race [PENDING]; if it does not, race enters only as county percent Black, and the paper makes no claim about individual patients.
- **Other covariates [PENDING]**: any of poverty, percent aged 65 or older, primary care supply and uninsured share, chosen after the outcome is defined. Paper 01 already holds these county variables.
- **Statistics [PENDING]**: not chosen. Paper 01 used Spearman correlation and OLS with robust standard errors across 82 counties; whether to reuse that is a decision for Jake.
- **Suppression**: no cell under 11 is reported or tabulated. How CMS suppresses small counts is [PENDING] (entry 4m); suppressed counties are handled as missing and listed, not imputed.
- **Limits to state [PENDING until the file is read]**: Medicare fee-for-service coverage only, services billed by audiology and ENT providers only, and ecological inference.

## Next actions
1. [ ] Locate and download the CMS Medicare Physician & Other Practitioners public file for audiology and ENT (see [`../../data-sources.md`](../../data-sources.md), entry 4m). Record the release year.
2. [ ] Confirm Mississippi county-level granularity (whether the file reports county, ZIP, or only provider and state, and how small counts are suppressed). Mark the answer here; do not assume it.
3. [x] Provisional analysis plan written 2026-12-03 (above). Revise it once items 1 and 2 are answered; Jake to review.
4. [ ] Background section of `draft-v1.md`: not started. Waiting on Jake's go-ahead; any number in it needs a cited source or [PENDING].

## Files
- `draft-v1.md` — empty placeholder (no prose yet)

## Numbers and sources

| Number | Where it appears (draft file + section) | Source |
|---|---|---|
