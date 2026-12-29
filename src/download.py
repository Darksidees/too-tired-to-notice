"""Fetch only the small behaviour files from OpenNeuro's public bucket. Usage: download.py <folder>"""
import sys,os
from urllib.request import urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
B='https://s3.amazonaws.com/openneuro.org/'
def get(j):
    try: d=urlopen(B+j[0]).read()
    except HTTPError: return
    os.makedirs(os.path.dirname(j[1]),exist_ok=True); open(j[1],'wb').write(d)
o=sys.argv[1]; jobs=[]
get(('ds000201/participants.tsv',f'{o}/sb/participants.tsv')); get(('ds004902/participants.tsv',f'{o}/cq/participants.tsv'))
for l in open(f'{o}/sb/participants.tsv',encoding='utf-8-sig').read().splitlines()[1:]:
    i=l.split('\t')[0]; jobs.append((f'ds000201/{i}/{i}_sessions.tsv',f'{o}/sb/f/{i}_sessions.tsv'))
    jobs+=[(f'ds000201/{i}/ses-{s}/beh/{i}_ses-{s}_task-PVT_events.tsv',f'{o}/sb/f/{i}_ses-{s}_task-PVT_events.tsv') for s in(1,2)]
for n in range(1,72):
    i=f'sub-{n:02d}'; jobs+=[(f'ds004902/{i}/ses-{s}/beh/{i}_ses-{s}_task-pvt_beh.tsv',f'{o}/cq/beh/{i}_ses-{s}.tsv') for s in(1,2)]
with ThreadPoolExecutor(16) as p: list(p.map(get,jobs))
