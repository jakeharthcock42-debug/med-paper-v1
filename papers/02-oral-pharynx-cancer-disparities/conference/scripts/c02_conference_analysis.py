"""Conference-abstract analysis for Paper 02 (run from conference/).
Comparison hierarchy (revised on 2026-12-12 AFTER the preliminary Phase 1 results were reviewed; not pre-specified):
  Primary: Mississippi vs US, ratio of Black/White (non-Hispanic) mortality rate ratios, 2020-2024 (SCP).
  Secondary family A: Mississippi vs AL, AR, LA, TN, same mortality ratio; Holm correction across 4 tests.
  Secondary family B (secondary outcomes, MS vs US): incidence RR, late-stage incidence RR, late-stage share ratio; Holm across 3 tests.
  The earlier Phase 1 Bonferroni analysis (20 tests) is reported alongside.
Inputs (line numbers are recorded in the output): ../phase1/processed/scp_state_us_rows.csv, ../phase1/raw/uscs/byarea_oral_states.csv,
../phase1/raw/uscs/bysite_oral_subsites_us.csv, ../phase1/processed/ws2_ms_vs_comparators.csv, processed/us_age_adjusted.csv (script c01).
CIs: log-normal approximation from rounded published CIs (approximate), except crude rate ratios (exact counts, Poisson log-scale SE).
Output: processed/conference_results.csv (one row per reported number, with input file:line) and reports/c02_output.md."""
import numpy as np, pandas as pd
from scipy.stats import norm
Z=1.959964
P='../phase1/'
def withlines(path,**kw):
    d=pd.read_csv(path,**kw); d['_line']=np.arange(2,len(d)+2); d['_file']=path.replace('../','papers/02-oral-pharynx-cancer-disparities/'); return d
scp=withlines(P+'processed/scp_state_us_rows.csv',dtype={'fips':str})
ua=withlines(P+'raw/uscs/byarea_oral_states.csv',dtype=str); us_=withlines(P+'raw/uscs/bysite_oral_subsites_us.csv',dtype=str)
old=withlines(P+'processed/ws2_ms_vs_comparators.csv')
c01=withlines('processed/us_age_adjusted.csv')
def src(*rows): return '; '.join(f"{r._file}:{r._line}" for r in rows)
def g(st,meas,race,us=False):
    d=scp[(scp.state==st)&(scp.measure==meas)&(scp.race==race)]
    return d[d.fips.eq('00000')].iloc[0] if us else d[~d.fips.eq('00000')].iloc[0]
lse=lambda r:(np.log(r.ci_hi)-np.log(r.ci_lo))/(2*Z)
def rr(B,W): v=B.rate/W.rate; s=np.sqrt(lse(B)**2+lse(W)**2); return v,s
def ci(v,s): return np.exp(np.log(v)-Z*s),np.exp(np.log(v)+Z*s)
R=[]
def add(i,q,v,lo=np.nan,hi=np.nan,p=np.nan,trace='',note=''): R.append(dict(id=i,quantity=q,value=v,ci_lo=lo,ci_hi=hi,p=p,inputs=trace,note=note))
# Within-Mississippi estimates
for meas,lab in [('inc','Incidence'),('late','Late-stage incidence'),('mort','Mortality')]:
    B,W=g('MS',meas,'Black NH'),g('MS',meas,'White NH')
    add(f'MS_{meas}_B',f'MS {lab} rate, Black NH, per 100,000 ({B.period})',B.rate,B.ci_lo,B.ci_hi,trace=src(B))
    add(f'MS_{meas}_W',f'MS {lab} rate, White NH, per 100,000 ({W.period})',W.rate,W.ci_lo,W.ci_hi,trace=src(W))
    v,s=rr(B,W); add(f'MS_{meas}_RR',f'MS {lab} rate ratio, Black/White',v,*ci(v,s),trace=src(B,W),note='approximate CI')
BL,WL=g('MS','late','Black NH'),g('MS','late','White NH')
pb,pw=BL.pct_late/100,WL.pct_late/100; xb,xw=BL.avg_annual_count*5,WL.avg_annual_count*5; s=np.sqrt((1-pb)/xb+(1-pw)/xw)
add('MS_lateshare_B','MS late-stage share, Black NH, % of all cases incl. unstaged',BL.pct_late,trace=src(BL))
add('MS_lateshare_W','MS late-stage share, White NH, % of all cases incl. unstaged',WL.pct_late,trace=src(WL))
add('MS_lateshare_ratio','MS ratio of late-stage shares, Black/White',pb/pw,*ci(pb/pw,s),trace=src(BL,WL),note='log-scale CI; counts = average annual x 5')
# Primary: MS vs US mortality ratio of RRs (SCP)
def ror(meas,comp):
    B,W=g('MS',meas,'Black NH'),g('MS',meas,'White NH')
    if comp=='US': CB,CW=g('MS',meas,'Black NH',True),g('MS',meas,'White NH',True)
    else: CB,CW=g(comp,meas,'Black NH'),g(comp,meas,'White NH')
    a,sa=rr(B,W); b,sb=rr(CB,CW); v=a/b; s=np.sqrt(sa**2+sb**2); p=2*norm.sf(abs(np.log(v)/s))
    return v,s,p,b,(B,W,CB,CW)
v,s,p,b,rows=ror('mort','US')
add('US_mort_B','US mortality rate, Black NH (2020-2024)',rows[2].rate,rows[2].ci_lo,rows[2].ci_hi,trace=src(rows[2]))
add('US_mort_W','US mortality rate, White NH (2020-2024)',rows[3].rate,rows[3].ci_lo,rows[3].ci_hi,trace=src(rows[3]))
bb,sbb=rr(rows[2],rows[3]); add('US_mort_RR','US mortality rate ratio, Black/White',bb,*ci(bb,sbb),trace=src(rows[2],rows[3]),note='approximate CI')
add('PRIMARY_ROR','PRIMARY: MS/US ratio of Black/White mortality RRs (SCP 2020-2024)',v,*ci(v,s),p=p,trace=src(*rows),note='approximate CI; MS is part of US (covariance ignored, conservative)')
# Rounding sensitivity (each published rate is rounded to 0.1)
MSB,MSW,USB,USW=[r.rate for r in rows]
lo_=(MSB-.05)/(MSW+.05)/((USB+.05)/(USW-.05)); hi_=(MSB+.05)/(MSW-.05)/((USB-.05)/(USW+.05))
add('ROR_round_min','Rounding sensitivity: smallest MS/US ratio consistent with rounding of the 4 rates',lo_,trace=src(*rows))
add('ROR_round_max','Rounding sensitivity: largest MS/US ratio consistent with rounding of the 4 rates',hi_,trace=src(*rows))
# US unrounded (USCS age-specific, c01) 2020-2024 bounds
cb=c01[(c01.event=='Mortality')&(c01.period=='2020-2024')]
ub=cb[cb.race=='Black NH'].set_index('suppressed_cells_set_to'); uw=cb[cb.race=='White NH'].set_index('suppressed_cells_set_to')
usrr_lo=ub.loc[0,'rate']/uw.loc[15,'rate']; usrr_hi=ub.loc[15,'rate']/uw.loc[0,'rate']
add('US_mort_RR_unrounded_lo','US Black/White mortality RR from USCS age-specific counts, lower bound (suppressed cells 0 vs 15)',usrr_lo,trace=src(ub.loc[0],uw.loc[15]))
add('US_mort_RR_unrounded_hi','US Black/White mortality RR from USCS age-specific counts, upper bound',usrr_hi,trace=src(ub.loc[15],uw.loc[0]))
add('ROR_round_min_usexact','Rounding sensitivity with unrounded US: smallest MS/US ratio',(MSB-.05)/(MSW+.05)/usrr_hi,trace=src(rows[0],rows[1],ub.loc[15],uw.loc[0]))
add('ROR_round_max_usexact','Rounding sensitivity with unrounded US: largest MS/US ratio',(MSB+.05)/(MSW-.05)/usrr_lo,trace=src(rows[0],rows[1],ub.loc[0],uw.loc[15]))
# USCS (19 age groups) version of the primary
def U(area,race,ev,yr):
    d=ua if area!='US' else us_[us_.SITE=='Oral Cavity and Pharynx']
    d=d[(d.SEX=='Male and Female')&(d.RACE==race)&(d.EVENT_TYPE==ev)&(d.YEAR==yr)]
    if area!='US': d=d[d.AREA==area]
    return d.iloc[0]
def uls(x): return (np.log(float(x.AGE_ADJUSTED_CI_UPPER))-np.log(float(x.AGE_ADJUSTED_CI_LOWER)))/(2*Z)
mb,mw,ub2,uw2=U('Mississippi','Black, Non-Hispanic','Mortality','2020-2024'),U('Mississippi','White, Non-Hispanic','Mortality','2020-2024'),U('US','Black, Non-Hispanic','Mortality','2020-2024'),U('US','White, Non-Hispanic','Mortality','2020-2024')
a=float(mb.AGE_ADJUSTED_RATE)/float(mw.AGE_ADJUSTED_RATE); b2=float(ub2.AGE_ADJUSTED_RATE)/float(uw2.AGE_ADJUSTED_RATE); s2=np.sqrt(uls(mb)**2+uls(mw)**2+uls(ub2)**2+uls(uw2)**2)
add('PRIMARY_ROR_USCS','Sensitivity: MS/US ratio of mortality RRs with USCS rates (19 age groups)',a/b2,*ci(a/b2,s2),p=2*norm.sf(abs(np.log(a/b2)/s2)),trace=src(mb,mw,ub2,uw2),note='approximate CI')
# US excluding MS: crude rates only (exact counts and populations; age-specific MS data are not public)
def crude(d,p): return d/p*1e5
dB,pB,dW,pW=[float(x) for x in (ub2.COUNT,ub2.POPULATION,uw2.COUNT,uw2.POPULATION)]
mdB,mpB,mdW,mpW=[float(x) for x in (mb.COUNT,mb.POPULATION,mw.COUNT,mw.POPULATION)]
for lab,(b_d,b_p,w_d,w_p) in {'US':(dB,pB,dW,pW),'USexMS':(dB-mdB,pB-mpB,dW-mdW,pW-mpW),'MS':(mdB,mpB,mdW,mpW)}.items():
    v=crude(b_d,b_p)/crude(w_d,w_p); s=np.sqrt(1/b_d+1/w_d)
    add(f'crudeRR_{lab}',f'Crude Black/White mortality RR 2020-2024, {lab} (not age-adjusted)',v,*ci(v,s),trace=src(mb,mw,ub2,uw2) if lab!='MS' else src(mb,mw),note='exact counts; Poisson CI')
cm=[r for r in R if r['id']=='crudeRR_MS'][0]; cx=[r for r in R if r['id']=='crudeRR_USexMS'][0]; cu=[r for r in R if r['id']=='crudeRR_US'][0]
s=np.sqrt(1/mdB+1/mdW+1/(dB-mdB)+1/(dW-mdW)); v=cm['value']/cx['value']
add('crudeROR_USexMS','Crude MS/(US excluding MS) ratio of mortality RRs (not age-adjusted)',v,*ci(v,s),p=2*norm.sf(abs(np.log(v)/s)),trace=src(mb,mw,ub2,uw2),note='independent populations')
v2=cm['value']/cu['value']; add('crudeROR_US','Crude MS/US ratio of mortality RRs (not age-adjusted), for comparison',v2,trace=src(mb,mw,ub2,uw2))
# Secondary family A: states, mortality, Holm
def holm(ps):
    ps=np.asarray(ps); o=np.argsort(ps); m=len(ps); adj=np.empty(m); run=0
    for k,i in enumerate(o): run=max(run,min(1,(m-k)*ps[i])); adj[i]=run
    return adj
fam=[]
for st in ['AL','AR','LA','TN']:
    v,s,p,b,rw=ror('mort',st); fam.append((st,v,s,p,b,rw))
adj=holm([f[3] for f in fam])
for (st,v,s,p,b,rw),pa in zip(fam,adj):
    add(f'{st}_mort_RR',f'{st} mortality rate ratio, Black/White (2020-2024)',b,*ci(b,np.sqrt(lse(rw[2])**2+lse(rw[3])**2)),trace=src(rw[2],rw[3]),note='approximate CI')
    o=old[(old.measure=='Mortality')&(old.comparator==st)].iloc[0]
    add(f'ROR_{st}',f'Secondary A: MS/{st} ratio of mortality RRs',v,*ci(v,s),p=p,trace=src(*rw),note=f'Holm-adjusted p (4 tests) = {pa:.4f}; earlier Bonferroni (20 tests) p = {min(1,20*o.p):.4f} ({o._file}:{o._line})')
# Secondary family B: secondary outcomes MS vs US, Holm
famB=[]
for meas,lab in [('inc','incidence RR'),('late','late-stage incidence RR')]:
    v,s,p,b,rw=ror(meas,'US'); famB.append((meas,lab,v,s,p,rw))
U_BL,U_WL=g('MS','late','Black NH',True),g('MS','late','White NH',True)
qb,qw=U_BL.pct_late/100,U_WL.pct_late/100; s_us=np.sqrt((1-qb)/(U_BL.avg_annual_count*5)+(1-qw)/(U_WL.avg_annual_count*5))
v=(pb/pw)/(qb/qw); s=np.sqrt(np.sqrt((1-pb)/xb+(1-pw)/xw)**2+s_us**2); famB.append(('share','late-stage share ratio',v,s,2*norm.sf(abs(np.log(v)/s)),(BL,WL,U_BL,U_WL)))
adjB=holm([f[4] for f in famB])
for (meas,lab,v,s,p,rw),pa in zip(famB,adjB):
    mm={'inc':'Incidence','late':'Late-stage incidence','share':'Late-stage share (%)'}[meas]; o=old[(old.measure==mm)&(old.comparator=='US')].iloc[0]
    add(f'RORB_{meas}',f'Secondary B: MS/US ratio of Black/White {lab}',v,*ci(v,s),p=p,trace=src(*rw),note=f'Holm-adjusted p (3 tests) = {pa:.4f}; earlier Bonferroni (20 tests) p = {min(1,20*o.p):.4f} ({o._file}:{o._line})')
o=old[(old.measure=='Mortality')&(old.comparator=='US')].iloc[0]
add('PRIMARY_bonf20','Earlier Phase 1 Bonferroni-adjusted p for MS vs US mortality (20 tests)',min(1,20*o.p),trace=f'{o._file}:{o._line}')
# COVID-19 2020 sensitivity: single-year incidence RRs (no averaging across years)
for yr in ['2019','2020','2021','2022','2023']:
    b_,w_=U('Mississippi','Non-Hispanic Black','Incidence',yr),U('Mississippi','Non-Hispanic White','Incidence',yr)
    v=float(b_.AGE_ADJUSTED_RATE)/float(w_.AGE_ADJUSTED_RATE); s=np.sqrt(uls(b_)**2+uls(w_)**2)
    add(f'MS_incRR_{yr}',f'MS single-year incidence RR Black/White, {yr} (USCS)',v,*ci(v,s),trace=src(b_,w_),note=f'rates {b_.AGE_ADJUSTED_RATE} vs {w_.AGE_ADJUSTED_RATE}; counts {b_.COUNT} vs {w_.COUNT}')
    b_,w_=U('US','Non-Hispanic Black','Incidence',yr),U('US','Non-Hispanic White','Incidence',yr)
    add(f'US_incRR_{yr}',f'US single-year incidence RR Black/White, {yr} (USCS)',float(b_.AGE_ADJUSTED_RATE)/float(w_.AGE_ADJUSTED_RATE),trace=src(b_,w_),note=f'rates {b_.AGE_ADJUSTED_RATE} vs {w_.AGE_ADJUSTED_RATE}')
for yr in ['2019','2020','2021','2022','2023','2024']:
    b_,w_=U('Mississippi','Black, Non-Hispanic','Mortality',yr),U('Mississippi','White, Non-Hispanic','Mortality',yr)
    ub_,uw_=U('US','Black, Non-Hispanic','Mortality',yr),U('US','White, Non-Hispanic','Mortality',yr)
    m=float(b_.AGE_ADJUSTED_RATE)/float(w_.AGE_ADJUSTED_RATE); u=float(ub_.AGE_ADJUSTED_RATE)/float(uw_.AGE_ADJUSTED_RATE)
    add(f'ROR_single_{yr}',f'Single-year MS/US ratio of mortality RRs, {yr} (USCS)',m/u,trace=src(b_,w_,ub_,uw_),note=f'MS RR {m:.2f} (deaths {b_.COUNT} vs {w_.COUNT}); US RR {u:.2f}')
D=pd.DataFrame(R); D.to_csv('processed/conference_results.csv',index=False,float_format='%.4f')
L=['# c02 output (generated by scripts/c02_conference_analysis.py)\n','Line numbers refer to `processed/conference_results.csv` (header = line 1).\n','| Line | id | Quantity | Value | 95% CI | p | Note |','|---|---|---|---|---|---|---|']
for i,r in D.iterrows():
    c='' if pd.isna(r.ci_lo) else f'{r.ci_lo:.2f}-{r.ci_hi:.2f}'; pp='' if pd.isna(r.p) else f'{r.p:.4f}'
    L.append(f"| {i+2} | {r.id} | {r.quantity} | {r.value:.3f} | {c} | {pp} | {r.note} |")
open('reports/c02_output.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
