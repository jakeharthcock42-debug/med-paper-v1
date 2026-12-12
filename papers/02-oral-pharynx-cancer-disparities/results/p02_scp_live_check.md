# SCP live re-check, 2026-12-12

Fetched 2026-12-12 from State Cancer Profiles CSV exports (`output=1`, county table for Mississippi, which includes the Mississippi and US rows) for the 19 oral cavity and pharynx, breast, and colorectal datasets that supply the abstract's SCP figures: race-specific oral cavity and pharynx incidence, late stage, and mortality; breast incidence (Black and White non-Hispanic) and mortality; colorectal incidence (Black and White non-Hispanic) and mortality. Mississippi and US rows were compared with `data/public/scp_all_long.csv` (rate, 95% CI limits, average annual count, % late stage). Periods: incidence and stage 2019-2023, mortality 2020-2024.

**Result:** 38 Mississippi and US rows compared; **0 differences**.

County counts with a published rate, live vs repo: oral_inc_all 54, oral_late_all 34, oral_mort_all 11, oral_inc_whiteNH 35, oral_inc_blackNH 10 (all equal to the repo counts: 54, 34, 11, 35, 10).

Not compared: county-level rate values (only the number of published counties was checked), cervical cancer, breast and colorectal all-race incidence and late stage, and male-only rates. Those remain from the 2026-11-26 pull.
