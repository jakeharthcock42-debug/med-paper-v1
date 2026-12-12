"""US mortality for oral cavity and pharynx cancer from USCS national age-specific counts (BYAGE.TXT).
Run from conference/. Downloads the USCS ASCII zip (same file and SHA-256 as phase1/scripts/02_extract_uscs.py) if needed,
copies the needed BYAGE rows unchanged to raw/uscs_byage_oral_us.csv, and writes processed/us_age_adjusted.csv.

Method: age-adjusted rate = sum_i w_i d_i / p_i over 19 age groups, w = 2000 US standard million
(https://seer.cancer.gov/stdpopulations/stdpop.19ages.html, retrieved 2026-12-12), the USCS method.
Suppressed age cells ('~', counts under 16) are NOT imputed or back-calculated from totals. Each suppressed cell is bounded
at 0 and at 15 deaths, giving a lower and an upper bound for the rate. CIs: gamma (Fay-Feuer) with the Tiwari et al. 2006
modification, computed for each bound.
Outputs: US 2020-2024 (validation against the published USCS rate) and US 2019-2023 (summed single years; same years as incidence)."""
import os,hashlib,zipfile,urllib.request,csv,io
import numpy as np, pandas as pd
from scipy.stats import chi2
Z='/tmp/USCS-1999-2023-ASCII.zip'; URL='https://www.cdc.gov/cancer/uscs/USCS-1999-2023-ASCII.zip'
SHA='291765c997e59cddc7bc9bdd5852ea18f52696a58e2c212f5eb6b72c680b6df7'
if not os.path.exists(Z): urllib.request.urlretrieve(URL,Z)
assert hashlib.sha256(open(Z,'rb').read()).hexdigest()==SHA
STD={'<1':13818,'1-4':55317,'5-9':72533,'10-14':73032,'15-19':72169,'20-24':66478,'25-29':64529,'30-34':71044,'35-39':80762,'40-44':81851,
     '45-49':72118,'50-54':62716,'55-59':48454,'60-64':38793,'65-69':34264,'70-74':31773,'75-79':26999,'80-84':17842,'85+':15508}
assert sum(STD.values())==1_000_000
RACES={'Non-Hispanic Black','Non-Hispanic White','Black, Non-Hispanic','White, Non-Hispanic'}
YEARS={'2019','2020','2021','2022','2023','2024','2019-2023','2020-2024'}
with zipfile.ZipFile(Z) as z, z.open('BYAGE.TXT') as f, open('raw/uscs_byage_oral_us.csv','w',newline='') as g:
    rd=csv.DictReader(io.TextIOWrapper(f,encoding='latin-1'),delimiter='|'); w=csv.DictWriter(g,fieldnames=rd.fieldnames,lineterminator='\n'); w.writeheader()
    for r in rd:
        r={k:(v.strip() if v else v) for k,v in r.items()}
        if r['SITE']=='Oral Cavity and Pharynx' and r['SEX']=='Male and Female' and r['RACE'] in RACES and r['YEAR'] in YEARS: w.writerow(r)
a=pd.read_csv('raw/uscs_byage_oral_us.csv',dtype=str)
def aarate(rows,cap):
    """rows: DataFrame of age rows (possibly several years); returns rate, lo, hi, n_suppressed, deaths_known"""
    d=rows.copy(); d['sup']=d.COUNT.eq('~'); d['cnt']=np.where(d.sup,cap,pd.to_numeric(d.COUNT,errors='coerce')); d['pop']=d.POPULATION.astype(float)
    g=d.groupby('AGE').agg(cnt=('cnt','sum'),pop=('pop','sum'),sup=('sup','sum'))
    wi=np.array([STD[k] for k in g.index])/1e6/g['pop'].to_numpy()
    y=float((wi*g.cnt).sum()); v=float((wi**2*g.cnt).sum()); wm=wi.max()
    lo=v/(2*y)*chi2.ppf(0.025,2*y*y/v) if y>0 else 0.0
    hi=(v+wm**2)/(2*(y+wm))*chi2.ppf(0.975,2*(y+wm)**2/(v+wm**2))
    return y*1e5,lo*1e5,hi*1e5,int(g.sup.sum()),int(d.loc[~d.sup,'cnt'].sum())
out=[]
for ev,rmap,periods in [('Mortality',{'Black NH':'Black, Non-Hispanic','White NH':'White, Non-Hispanic'},{'2020-2024':['2020-2024'],'2019-2023':['2019','2020','2021','2022','2023']}),
                        ('Incidence',{'Black NH':'Non-Hispanic Black','White NH':'Non-Hispanic White'},{'2019-2023':['2019-2023']})]:
    for lab,rc in rmap.items():
        for per,yrs in periods.items():
            rows=a[(a.EVENT_TYPE==ev)&(a.RACE==rc)&(a.YEAR.isin(yrs))]
            assert len(rows)==19*len(yrs),(ev,rc,per,len(rows))
            for cap in [0,15]:
                y,lo,hi,ns,dk=aarate(rows,cap)
                out.append(dict(event=ev,race=lab,period=per,suppressed_cells_set_to=cap,rate=y,ci_lo=lo,ci_hi=hi,n_suppressed_cells=ns,deaths_in_unsuppressed_cells=dk))
o=pd.DataFrame(out); o.round(4).to_csv('processed/us_age_adjusted.csv',index=False); print(o.round(3).to_string())
