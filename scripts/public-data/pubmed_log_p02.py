"""Paper 02 novelty check: PubMed title searches with date, query and hit count (2026-12-12 reproduction).
Run: python3 scripts/public-data/pubmed_log_p02.py > papers/02-oral-pharynx-cancer-disparities/results/p02_pubmed_search_log.md
"""
import requests,datetime
Q=[
 ('A1','Mississippi[ti] AND (oral[ti] OR pharynx[ti] OR pharyngeal[ti] OR oropharyngeal[ti] OR "head and neck"[ti] OR "oral cavity"[ti]) AND (cancer[ti] OR carcinoma[ti] OR neoplasm*[ti])'),
 ('A2','Mississippi[ti] AND (race[ti] OR racial[ti] OR disparit*[ti] OR Black[ti] OR "African American"[ti]) AND (oral[ti] OR pharynx[ti] OR pharyngeal[ti] OR oropharyngeal[ti] OR "head and neck"[ti] OR "oral cavity"[ti])'),
 ('A3','Mississippi[ti] AND (oral[ti] OR pharyn*[ti] OR "head and neck"[ti]) AND (stage[ti] OR incidence[ti] OR mortality[ti] OR survival[ti])'),
 ('B1','Mississippi[ti] AND (breast[ti] OR colorectal[ti] OR colon[ti]) AND (cancer[ti] OR carcinoma[ti]) AND (race[ti] OR racial[ti] OR disparit*[ti] OR Black[ti])'),
 ('B2','Mississippi[ti] AND (county[ti] OR counties[ti]) AND (cancer[ti]) AND (screening[ti] OR stage[ti] OR "primary care"[ti] OR dentist*[ti])'),
 ('B3','Mississippi[ti] AND (cancer[ti]) AND (screening[ti] OR stage[ti]) AND (Delta[ti] OR rural[ti])'),
]
print(f"# Paper 02 PubMed title-search log\n\nRun on {datetime.date.today().isoformat()} with NCBI E-utilities (esearch/esummary), `db=pubmed`, field tags as written. This reproduces the 2026-11-27 title searches described in the Introduction; the original query strings were not saved, so these are a documented re-run, not a copy.\n")
for k,q in Q:
    r=requests.get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',params={'db':'pubmed','term':q,'retmode':'json','retmax':30,'sort':'pub_date'}).json()['esearchresult']
    ids=r['idlist']; print(f"## {k}: {r['count']} hits\n\nQuery: `{q}`\n")
    if ids:
        d=requests.get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi',params={'db':'pubmed','id':','.join(ids),'retmode':'json'}).json()['result']
        for i in ids:
            x=d[i]; print(f"- PMID {i} ({x['pubdate'][:4]}) {x['source']}: {x['title']}")
    print()
