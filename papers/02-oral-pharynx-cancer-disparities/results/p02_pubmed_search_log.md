# Paper 02 PubMed title-search log

Run on 2026-12-12 with NCBI E-utilities (esearch/esummary), `db=pubmed`, field tags as written. This reproduces the 2026-11-27 title searches described in the Introduction; the original query strings were not saved, so these are a documented re-run, not a copy.

## A1: 1 hits

Query: `Mississippi[ti] AND (oral[ti] OR pharynx[ti] OR pharyngeal[ti] OR oropharyngeal[ti] OR "head and neck"[ti] OR "oral cavity"[ti]) AND (cancer[ti] OR carcinoma[ti] OR neoplasm*[ti])`

- PMID 291773 (1978) Miss Dent Assoc J: Oral squamous cell carcinoma in Mississippi.

## A2: 0 hits

Query: `Mississippi[ti] AND (race[ti] OR racial[ti] OR disparit*[ti] OR Black[ti] OR "African American"[ti]) AND (oral[ti] OR pharynx[ti] OR pharyngeal[ti] OR oropharyngeal[ti] OR "head and neck"[ti] OR "oral cavity"[ti])`


## A3: 0 hits

Query: `Mississippi[ti] AND (oral[ti] OR pharyn*[ti] OR "head and neck"[ti]) AND (stage[ti] OR incidence[ti] OR mortality[ti] OR survival[ti])`


## B1: 7 hits

Query: `Mississippi[ti] AND (breast[ti] OR colorectal[ti] OR colon[ti]) AND (cancer[ti] OR carcinoma[ti]) AND (race[ti] OR racial[ti] OR disparit*[ti] OR Black[ti])`

- PMID 39857974 (2025) Cancers (Basel): Racial and Geographic Disparities in Colorectal Cancer Incidence and Associated County-Level Risk Factors in Mississippi, 2003-2020: An Ecological Study.
- PMID 33600304 (2021) Prev Chronic Dis: Racial Residential Segregation and Colorectal Cancer Mortality in the Mississippi Delta Region.
- PMID 30972520 (2019) Cancer Causes Control: Disparities in breast cancer subtypes among women in the lower Mississippi Delta Region states.
- PMID 26578349 (2016) J Community Health: Addressing Breast Cancer Health Disparities in the Mississippi Delta Through an Innovative Partnership for Education, Detection, and Screening.
- PMID 27209809 (2016) J Miss State Med Assoc: The Impact of Preventive Screening Resource Distribution On Geographic and Population-Based Disparities in Colorectal Cancer in Mississippi.
- PMID 26351100 (2015) BMC Res Notes: The impact of preventive screening resource distribution on geographic and population-based disparities in colorectal cancer in Mississippi.
- PMID 25084189 (2014) South Med J: Breast cancer in Mississippi: impact of race and residential geographical setting on cancer at initial diagnosis.

## B2: 0 hits

Query: `Mississippi[ti] AND (county[ti] OR counties[ti]) AND (cancer[ti]) AND (screening[ti] OR stage[ti] OR "primary care"[ti] OR dentist*[ti])`


## B3: 11 hits

Query: `Mississippi[ti] AND (cancer[ti]) AND (screening[ti] OR stage[ti]) AND (Delta[ti] OR rural[ti])`

- PMID 39157675 (2024) JTO Clin Res Rep: Outcomes of Resected Lung Cancer Diagnosed Through Screening and Incidental Pulmonary Nodule Programs in a Mississippi Delta Cohort.
- PMID 37984678 (2024) J Thorac Oncol: Incidentally Detected Lung Cancer in Persons Too Young or Too Old for Lung Cancer Screening in a Mississippi Delta Cohort.
- PMID 36848089 (2023) JAMA Netw Open: Evaluation of Lung Cancer Risk Among Persons Undergoing Screening or Guideline-Concordant Monitoring of Lung Nodules in the Mississippi Delta.
- PMID 35258994 (2022) J Clin Oncol: Lung Cancer Diagnosed Through Screening, Lung Nodule, and Neither Program: A Prospective Observational Study of the Detecting Early Lung Cancer (DELUGE) in the Mississippi Delta Cohort.
- PMID 33771846 (2021) Cancer Epidemiol Biomarkers Prev: Cost-Effectiveness of Offering Cervical Cancer Screening with HPV Self-Sampling among African-American Women in the Mississippi Delta.
- PMID 30401612 (2019) Womens Health Issues: Perceived Susceptibility to Cervical Cancer among African American Women in the Mississippi Delta: Does Adherence to Screening Matter?
- PMID 26578349 (2016) J Community Health: Addressing Breast Cancer Health Disparities in the Mississippi Delta Through an Innovative Partnership for Education, Detection, and Screening.
- PMID 23377716 (2013) J Health Care Poor Underserved: Cervical cancer screening preferences among African American women in the Mississippi Delta.
- PMID 21497619 (2011) Prev Med: Comparative community outreach to increase cervical cancer screening in the Mississippi Delta.
- PMID 15990915 (2005) Oncol Nurs Forum: Teaching breast cancer screening to African American women in the Arkansas Mississippi river delta.
- PMID 15453176 (2004) J Health Care Poor Underserved: Breast and cervical cancer screening among Mississippi Delta women.

## Reading of the results (2026-12-12)

- A1 to A3 (oral cavity and pharynx, Mississippi): one hit, PMID 291773, "Oral squamous cell carcinoma in Mississippi" (Weir and Horton, Miss Dent Assoc J, 1978). PubMed shows no abstract, so it was not assessed beyond the title; nothing in the title suggests a race-stratified incidence, stage, and mortality analysis. No hits for the race-specific or incidence/stage/mortality title searches.
- B1 (breast or colorectal cancer with race, Mississippi): seven hits. These include the papers already cited in the draft (Kruse-Diehr 2021; Zahnd 2019) and one not yet cited: PMID 39857974, "Racial and Geographic Disparities in Colorectal Cancer Incidence and Associated County-Level Risk Factors in Mississippi, 2003-2020: An Ecological Study" (Sarkar and colleagues, Cancers (Basel), 2025). It is a county-level ecological study of Black and White colorectal incidence from the Mississippi Cancer Registry, so Part B colorectal novelty is lower than the Introduction states. It does not examine screening, clinician supply, or late-stage share. Jake to decide whether to cite it.
- B2 (county screening, stage, primary care or dentist supply and cancer, Mississippi): 0 hits, which supports the Introduction's statement that no analysis combines county screening, clinician supply, and late-stage share.
- B3 (Delta or rural screening and stage): 11 hits, mostly lung and cervical screening studies.
- Limits: title-field searches only, one database, no hand search or grey literature. The 2026-11-27 query strings were not saved, so counts from that date cannot be compared.
