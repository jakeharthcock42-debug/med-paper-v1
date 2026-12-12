"""Task 4 check: is unknown or unstaged stage by race publicly downloadable for Mississippi?
Records the stage and year options offered by the State Cancer Profiles (SCP) query forms, and the column list of each
USCS public ASCII table. Run from conference/. Output: raw/public_stage_options.json. No registry or SEER application was started."""
import subprocess,re,html,json,datetime,zipfile,io,os
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
U={'scp_incidence_form':'https://statecancerprofiles.cancer.gov/incidencerates/index.php?stateFIPS=28&areatype=county&cancer=003&race=28&sex=0&age=001&stage=999&year=0&type=incd&sortVariableName=rate&sortOrder=default',
   'scp_death_form':'https://statecancerprofiles.cancer.gov/deathrates/index.php?stateFIPS=28&areatype=county&cancer=003&race=28&sex=0&age=001&year=0&type=death&sortVariableName=rate&sortOrder=default'}
out={'run':datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'forms':{},'uscs_columns':{}}
for k,u in U.items():
    t=subprocess.run(['curl','-s','-A',UA,u],capture_output=True,text=True).stdout
    sel={}
    for name in ['stage','year']:
        m=re.search(r'<select[^>]*(?:name|id)="'+name+r'"[^>]*>(.*?)</select>',t,re.S|re.I)
        sel[name]=[(a,html.unescape(re.sub('<[^>]+>','',b)).strip()) for a,b in re.findall(r'<option[^>]*value="([^"]*)"[^>]*>(.*?)</option>',m.group(1),re.S)] if m else None
    out['forms'][k]={'url':u,'options':sel}
Z='/tmp/USCS-1999-2023-ASCII.zip'
if os.path.exists(Z):
    with zipfile.ZipFile(Z) as z:
        for n in z.namelist():
            if n.endswith('.TXT'):
                with z.open(n) as f: out['uscs_columns'][n]=io.TextIOWrapper(f,encoding='latin-1').readline().strip().split('|')
json.dump(out,open('raw/public_stage_options.json','w'),indent=1); print(json.dumps(out,indent=1))
