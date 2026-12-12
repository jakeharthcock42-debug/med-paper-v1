"""Parse the raw SCP exports into tidy tables (no values changed; '*' and '3 or fewer' kept as missing with a flag).
Writes processed/scp_state_us_rows.csv (state and US rows) and processed/scp_county_rows.csv (Mississippi county rows).
Run from phase1/.
"""
import csv, glob, io, os, re
import pandas as pd
def num(x):
    x=(x or '').strip()
    try: return float(x)
    except ValueError: return None
rows=[]
bundle=open('raw/scp_exports_bundle.txt',encoding='utf-8').read()
parts=re.split(r'^=== FILE: (\S+) ===\n',bundle,flags=re.M)[1:]
for fn,txt in zip(parts[0::2],parts[1::2]):
    ab,meas,race=fn[:-4].split('_')
    lines=txt.splitlines()
    period=re.search(r'(\d{4}-\d{4})',txt).group(1)
    hi=[i for i,l in enumerate(lines) if (l.startswith('County,FIPS') or l.startswith('Parish,FIPS'))][0]
    end=hi+1
    while end<len(lines) and lines[end].strip(): end+=1
    df=pd.read_csv(io.StringIO('\n'.join(lines[hi:end])),dtype=str)
    cols=list(df.columns)
    ri=[i for i,c in enumerate(cols) if c.startswith('Age-Adjusted')][0]
    for _,r in df.iterrows():
        rec={'state':ab,'measure':meas,'race':{'07':'White NH','28':'Black NH','00':'All races'}[race],'period':period,
             'area':re.sub(r'\(\d\)','',r[cols[0]]).strip(),'fips':r[cols[1]].strip(),
             'rate':num(r[cols[ri]]),'ci_lo':num(r[cols[ri+1]]),'ci_hi':num(r[cols[ri+2]]),
             'avg_annual_count_raw':r['Average Annual Count'].strip(),'avg_annual_count':num(r['Average Annual Count']),
             'pct_late':num(r['Percent of Cases with Late Stage']) if 'Percent of Cases with Late Stage' in cols else None,
             'suppressed':str(r[cols[ri]]).strip().startswith('*'),'source_file':fn}
        rows.append(rec)
d=pd.DataFrame(rows)
st=d[d.fips.str.endswith('000')]
st.to_csv('processed/scp_state_us_rows.csv',index=False)
d[(~d.fips.str.endswith('000'))&(d.state=='MS')].to_csv('processed/scp_county_rows.csv',index=False)
print(len(st),len(d))
