# Draft v3: Hearing Loss and Tinnitus Reframe (abstract only)

**Last updated**: 2026-12-07  
**Status**: draft-v3, written after Jake's typed "go" (2026-12-07, 10:09 PM CT). It reframes the cohort to UMMC patients with unspecified hearing loss (ICD-10 H91.90–H91.93) or tinnitus (H93.11–H93.19) and leads with the crude race finding. **Waiting for Jake's review.** [`draft-v1.md`](draft-v1.md) and [`draft-v2.md`](draft-v2.md) are unchanged. This file holds the abstract only; the full paper is not rewritten.  
**Target**: Mississippi Health Disparities Conference (Dec 11, 2026; word limit not posted), so the project standard applies: four headings, ≤500 words including section labels. Jake, not an agent, submits.

> **Numbers rule**: every number below comes from a logged result in [`README.md`](README.md) (rows in "Numbers and sources"). UMMC cells under 11 are never written. All estimates are crude and unadjusted.

---

## Title
Racial Differences in Documented Audiology or Otolaryngology Contact Among Patients With Unspecified Hearing Loss or Tinnitus at a Mississippi Academic Medical Center: A Cross-Sectional Study

---

## Abstract (conference draft, 2026-12-07; four headings; 442 words including section labels)

**Background:** National studies report lower use of hearing rehabilitation among Black than White adults with hearing loss. How specialty contact differs by race among patients with unspecified hearing loss or tinnitus in Mississippi is not well described. The objective was to determine whether documented Audiology or Otolaryngology (ENT) contact at a Mississippi academic medical center differed by race, and to describe differences by sex and age.

**Methods:** This cross-sectional analysis used de-identified aggregate counts from the University of Mississippi Medical Center (UMMC) Research Data Warehouse, accessed through the Patient Cohort Explorer, for encounters from January 2013 through September 2026. Warehouse dates are shifted, so calendar dates are approximate. Patients with at least 1 diagnosis code for unspecified hearing loss (ICD-10 H91.90 to H91.93) or tinnitus (H93.11 to H93.19) were included, and each patient was counted once. The primary outcome was documented UMMC Audiology or ENT contact, defined as at least 1 encounter in either department specialty. This measures documented visits, not referral orders, and it does not show which came first. Race was the recorded first race, grouped as Black or African American, White or Caucasian, and all other races. We calculated crude proportions with Wilson 95% CIs, risk differences with Newcombe CIs, prevalence ratios (PRs) with log-method CIs, and Pearson chi-square tests for race and sex. Age bands were defined by age at encounter, were described without testing, and overlap. No estimate was adjusted.

**Results:** Among 32,652 patients, 23,593 (72.3%) had documented Audiology or ENT contact. Contact was more frequent among Black than White patients (9,702/12,547 [77.3%; 95% CI, 76.6–78.0] vs 12,449/18,218 [68.3%; 95% CI, 67.7–69.0]; difference, 9.0 percentage points; 95% CI, 8.0–10.0; PR, 1.13; 95% CI, 1.12–1.15; P < .001). Contact was also more frequent among female than male patients (12,483/16,582 [75.3%] vs 11,109/16,069 [69.1%]; PR, 1.09; 95% CI, 1.07–1.10). By age at encounter, contact was 6,799/8,325 [81.7%] at 0 to 17 years, 10,550/17,129 [61.6%] at 18 to 64 years, and 8,014/14,477 [55.4%] at 65 years or older. ENT contact occurred in 23,561 (72.2%) and Audiology contact in 1,716 (5.3%).

**Conclusions:** In this cross-sectional study, documented UMMC Audiology or ENT contact was higher among Black than White patients with unspecified hearing loss or tinnitus, higher among female than male patients, and lower in older age bands. These crude estimates were not adjusted for age, which may confound the race difference. ENT contact may include audiology services logged under Otolaryngology. Other limitations are a single institution with no data on care elsewhere, documented visits instead of referrals, overlapping age bands, and no analysis of payer, which is recorded per encounter. Further study with age adjustment and referral-order data is warranted.

---

## Numbers used in the abstract (not part of the abstract)

Each count in the abstract is listed here with its README source. Percentages and intervals are crude and unadjusted. Displayed ratios and differences are rounded from the logged values.

| Abstract value | Logged value and README row |
|---|---|
| 32,652 patients, January 2013 through September 2026 | R-P6, 8-code study cohort; encounter date range 1/1/2013 to 9/30/2026 |
| 23,593 (72.3%) with Audiology or ENT contact | R-P7, primary outcome |
| 9,702/12,547 (77.3%; 76.6–78.0) Black | R-B1; R-S1 Wilson CI |
| 12,449/18,218 (68.3%; 67.7–69.0) White | R-B1; R-S1 Wilson CI |
| Difference 9.0 pp (8.0–10.0) | R-S1, rounded from +8.99 (+7.99 to +9.98) |
| PR 1.13 (1.12–1.15), P < .001 | R-S1, rounded from 1.132 (1.116–1.147); chi² 297.98, p < 0.001 |
| 12,483/16,582 (75.3%) Female; 11,109/16,069 (69.1%) Male | R-B2; R-S1 |
| Female/Male PR 1.09 (1.07–1.10) | R-S1, rounded from 1.089 (1.074–1.104) |
| Age 0–17: 6,799/8,325 (81.7%); 18–64: 10,550/17,129 (61.6%); 65+: 8,014/14,477 (55.4%) | R-B3 (bands overlap; age at encounter) |
| ENT 23,561 (72.2%); Audiology 1,716 (5.3%) | R-P9 (ENT only); R-P8 (Audiology only) |

---

## Checks run (2026-12-07)

**Abstract-voice** (unslop rules, the AI-tell word scan, author-style.md, style models). Edits, old then new:
1. "Studies of hearing health care report lower use of hearing rehabilitation" then "National studies report lower use of hearing rehabilitation" (names the source type).
2. "Most contact was with ENT. A total of 23,561 (72.2%) had ENT contact, and 1,716 (5.3%) had Audiology contact." then "ENT contact occurred in 23,561 (72.2%) and Audiology contact in 1,716 (5.3%)." (cut a redundant sentence and a filler opener).
3. "Female than Male patients" then "female than male patients" (two places).
4. "which may confound the race difference because contact was lower in older age bands" then "which may confound the race difference" (the reason repeated the Results).
5. "payer data that were not analyzed because payer is recorded per encounter. Age-adjusted analysis and referral-order data warrant further investigation." then "no analysis of payer, which is recorded per encounter. Further study with age adjustment and referral-order data is warranted."
The AI-tell word scan found none of the flagged words. No numbers changed. The only dashes are en dashes inside confidence-interval ranges, the convention in the approved v2 abstract; the prose has no em dashes.

**Abstract-number-check** (`--readme README.md --min-cell 11`): 10 percent checks recomputed correctly, no cell under 11, every count of 100 or more appears in the body table above, and every number has a Numbers and sources row (3 display-rounded rows were added: risk difference 9.0 (8.0 to 10.0); PR 1.13 (1.12–1.15); sex PR 1.09 (1.07–1.10)). 0 failures. The count-in-body test passes because this file lists each count in the table above; it does not mean a full-text Results section exists.

**§9 checklist** (guides/abstract-writing-guide.md): see the report to Jake. Items that fail or need Jake: (1) the Mississippi Health Disparities word limit and rules are not posted, so the ≤500 project standard was used; (2) the full paper (draft-v1 and draft-v2) still describes the H90.3 cohort, so the abstract numbers do not yet appear in a paper; (3) no one has read the abstract aloud; (4) the AI-use disclosure is Jake's decision.

---

## Version history
- 2026-12-07: draft-v3 created after Jake's typed "go". Abstract only.
