# Workstream 3: subsite and HPV-associated feasibility

Script: `../scripts/06_subsite_ws3.py`; national table `ws3_subsite_output.md`.

## Answer
Race x subsite x Mississippi residency **is not available in any public download used here.** A Mississippi subsite analysis of incidence and stage was therefore not done. No numbers were estimated.

| Source | Mississippi by race | Subsites | Stage | HPV-associated | Access |
|---|---|---|---|---|---|
| State Cancer Profiles | Yes | No (oral cavity and pharynx combined only) | Late stage share | No | Public download (used) |
| USCS ASCII tables (BYAREA) | Yes | No (state rows only for oral cavity and pharynx combined) | No | No | Public download (used) |
| USCS ASCII tables (BYSITE) | National only | Yes (10 subsites) | No | No | Public download (used for national context) |
| CDC WONDER, U.S. Cancer Statistics | Yes (state x race) | Likely (site recode lists oral subsites; not verified in this pass) | Not verified in this pass | Not verified | Public web form; not scriptable here; small cells suppressed (<16). Not attempted |
| NAACCR CiNA Explorer | Yes (state x race/ethnicity, U.S. registries) | Yes (standard SEER site recode sites) | No (stage distribution only for breast, cervix, colorectal, lung, prostate) | Yes, an "HPV Associated Sites" group | Public interactive tool; needs a browser. Not attempted |
| NPCR and SEER US Cancer Statistics Public Use Database (SEER*Stat) | Yes | Yes (site and histology codes) | Yes (Summary Stage) | Can be built from site + histology codes | Free, but requires an application and signed data use agreement |
| Mississippi Cancer Registry case-level data | Yes | Yes | Yes | Anatomic definition; p16 status where recorded | Data request and IRB approval |

## HPV-associated site vs confirmed HPV status
- **HPV-associated anatomical site** (CDC/NAACCR definition): primary site codes for the base of tongue, tonsil, oropharynx and related sites, restricted to squamous histologies 8050–8086 and 8120–8131, microscopically confirmed. It is a site-and-histology classification. It does not tell whether a given tumor contains HPV. Source: https://apps.naaccr.org/explorer/cancer-sites.html (accessed 2026-12-12).
- **Confirmed tumor HPV status** requires a tumor test (p16 immunohistochemistry or HPV DNA/RNA). Registries record p16 status for oropharyngeal cancers as a site-specific data item from 2018 diagnoses onward, but it exists only in case-level registry data and is not in any public table used here.
- National data show why the distinction matters: the share of oropharyngeal tumors that are HPV-positive differs by race (literature in `ws6_literature_gap.md`).

## National context (USCS, 2019–2023 incidence; not Mississippi)
Black non-Hispanic incidence was lower than White for tongue (0.40, 0.39–0.42), tonsil (0.54, 0.52–0.56) and gum and other mouth (0.67), and higher for nasopharynx (1.50, 1.27–1.77); hypopharynx rates were at or below 1.0 per 100,000, too coarse for a one-decimal ratio. Tonsil and oropharynx made up 27.2% of Black and 28.0% of White cases. Full table: `ws3_subsite_output.md`. These national figures cannot stand in for Mississippi.

## Access needed to do this in Mississippi
1. CiNA Explorer (browser): Mississippi, HPV Associated Sites and individual subsites, by race; incidence only, no stage. Fastest option.
2. SEER*Stat with the NPCR/SEER public use database (DUA): state x race x subsite x Summary Stage, with the HPV-associated definition built from site and histology. Expect suppression of small cells.
3. Mississippi Cancer Registry request (with IRB): adds p16 status.
