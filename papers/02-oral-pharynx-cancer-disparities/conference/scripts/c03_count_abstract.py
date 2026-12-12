"""Count characters (spaces included) and words in a conference abstract file. Run from conference/:
python3 scripts/c03_count_abstract.py reports/<file>.md
Reads the '## Abstract' section, whose lines are '**Label:** text' for Title, Introduction, Methods, Results, Conclusions.
Reports: title words; characters of the four section texts without labels; characters with labels counted as 'Label: ' prefixes;
total words including title and labels."""
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
m=re.search(r'^## Abstract\s*$(.*?)(?=^## |\Z)',t,re.M|re.S); a=m.group(1)
d=dict(re.findall(r'^\*\*(Title|Introduction|Methods|Results|Conclusions):\*\*\s*(.*)$',a,re.M))
body=['Introduction','Methods','Results','Conclusions']; assert all(k in d for k in ['Title']+body)
no=sum(len(d[k]) for k in body); wl=sum(len(f'{k}: {d[k]}') for k in body)
words=sum(len(f'{k}: {v}'.split()) for k,v in d.items())
print(f"title words: {len(d['Title'].split())}\nchars, 4 sections, without labels: {no}\nchars, 4 sections, with labels: {wl}\nwords incl. title and labels: {words}")
