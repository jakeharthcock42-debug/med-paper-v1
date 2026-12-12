"""Download the CDC/NCI U.S. Cancer Statistics (USCS) 1999-2023 ASCII data tables and keep the rows Paper 02 uses.
Source page: https://www.cdc.gov/united-states-cancer-statistics/dataviz/data-tables.html
Zip: https://www.cdc.gov/cancer/uscs/USCS-1999-2023-ASCII.zip (Nov 2025 submission; released June 2026).
The zip (36 MB) is not committed; its SHA-256 is checked so the extract is reproducible.
Writes raw/uscs/byarea_oral_states.csv (rows copied unchanged from BYAREA.TXT: Oral Cavity and Pharynx, 5 states, years 2019-2024 and the 5-year periods)
and raw/uscs/bysite_oral_subsites_us.csv (rows copied unchanged from BYSITE.TXT: US, oral cavity and pharynx subsites).
Run from phase1/. Needs ~550 MB scratch space in /tmp.
"""
import subprocess, zipfile, hashlib, os, io, csv
URL='https://www.cdc.gov/cancer/uscs/USCS-1999-2023-ASCII.zip'
SHA='291765c997e59cddc7bc9bdd5852ea18f52696a58e2c212f5eb6b72c680b6df7'
Z='/tmp/USCS-1999-2023-ASCII.zip'
if not os.path.exists(Z):
    subprocess.run(['curl','-sL','-o',Z,URL],check=True)
h=hashlib.sha256(open(Z,'rb').read()).hexdigest()
assert h==SHA, f'zip changed: {h}'
STATES={'Mississippi','Alabama','Louisiana','Arkansas','Tennessee'}
YEARS={'2019','2020','2021','2022','2023','2024','2019-2023','2020-2024'}
SUB={'Oral Cavity and Pharynx','Lip','Tongue','Salivary Gland','Floor of Mouth','Gum and Other Mouth','Nasopharynx','Tonsil','Oropharynx','Hypopharynx','Other Oral Cavity and Pharynx'}
os.makedirs('raw/uscs',exist_ok=True)
with zipfile.ZipFile(Z) as z:
    for name,out,keep in [('BYAREA.TXT','raw/uscs/byarea_oral_states.csv',lambda r: r['SITE']=='Oral Cavity and Pharynx' and r['AREA'] in STATES and r['YEAR'] in YEARS),
                          ('BYSITE.TXT','raw/uscs/bysite_oral_subsites_us.csv',lambda r: r['SITE'] in SUB and r['YEAR'] in YEARS)]:
        with z.open(name) as f, open(out,'w',newline='') as g:
            rd=csv.DictReader(io.TextIOWrapper(f,encoding='latin-1'),delimiter='|')
            w=csv.DictWriter(g,fieldnames=rd.fieldnames,lineterminator='\n'); w.writeheader(); n=0
            for r in rd:
                if keep(r): w.writerow(r); n+=1
        print(out,n)
