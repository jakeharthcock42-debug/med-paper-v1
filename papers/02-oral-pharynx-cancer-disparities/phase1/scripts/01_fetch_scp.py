"""Fetch State Cancer Profiles (SCP) CSV exports for oral cavity and pharynx cancer (site 003).
Run from the phase1/ folder. Writes raw/scp/<state>_<measure>_<race>.csv unchanged (scratch, not committed), raw/scp/retrieval_log.json, and raw/scp_exports_bundle.txt (all exports concatenated unchanged; committed).
Each export is the county table for one state; it also carries the state row and the US (SEER+NPCR) row.
Race codes: 07 = White non-Hispanic, 28 = Black non-Hispanic, 00 = all races. Stage 211 = late stage, 999 = all stages.
"""
import subprocess, time, datetime, json, os
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
STATES={'MS':'28','AL':'01','AR':'05','LA':'22','TN':'47'}
def url(kind,st,race,stage='999'):
    if kind=='inc':
        return (f'https://statecancerprofiles.cancer.gov/incidencerates/index.php?stateFIPS={st}&areatype=county&cancer=003'
                f'&race={race}&sex=0&age=001&stage={stage}&year=0&type=incd&sortVariableName=rate&sortOrder=default&output=1')
    return (f'https://statecancerprofiles.cancer.gov/deathrates/index.php?stateFIPS={st}&areatype=county&cancer=003'
            f'&race={race}&sex=0&age=001&year=0&type=death&sortVariableName=rate&sortOrder=default&output=1')
log=[]
os.makedirs('raw/scp',exist_ok=True)
for ab,st in STATES.items():
    for race in ['07','28','00']:
        for meas,kind,stage in [('inc','inc','999'),('late','inc','211'),('mort','death','999')]:
            u=url(kind,st,race,stage); fn=f'raw/scp/{ab}_{meas}_{race}.csv'
            code=subprocess.run(['curl','-s','-A',UA,'-w','%{http_code}',u,'-o',fn],capture_output=True,text=True).stdout
            log.append({'file':fn,'url':u,'http':code,'retrieved':datetime.datetime.now().astimezone().isoformat(timespec='seconds')})
            print(fn,code,flush=True); time.sleep(1)
json.dump(log,open('raw/scp/retrieval_log.json','w'),indent=1)
# Bundle the exports, unchanged, into one text file (one commit-friendly file). Each export follows a line '=== FILE: <name> ==='.
with open('raw/scp_exports_bundle.txt','w',encoding='utf-8') as g:
    for rec in log:
        g.write(f"=== FILE: {os.path.basename(rec['file'])} ===\n")
        g.write(open(rec['file'],encoding='utf-8',errors='replace').read())
        g.write('\n')
