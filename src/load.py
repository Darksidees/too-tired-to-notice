import csv,glob,os,numpy as np
def rows(f): 
    s=open(f,encoding='utf-8-sig',newline='').read().replace('\r\n','\n').replace('\r\t','\t')   # Stockholm files have a stray \r after the onset
    return list(csv.DictReader(s.splitlines(),delimiter='\t'))
def num(x):
    try: return float(str(x).replace(',','.'))
    except ValueError: return np.nan
def stockholm(d):
    o=[]
    for p in rows(f'{d}/participants.tsv'):
        i=p['participant_id']; bad=int(p['Sl_cond']); S={r['session_id']:r for r in rows(f'{d}/f/{i}_sessions.tsv')}; e=dict(id=i,old=p['AgeGroup']=='Old',bad_first=bad==1)
        for name,s in (('bad',bad),('ok',3-bad)):
            f=f'{d}/f/{i}_ses-{s}_task-PVT_events.tsv'
            if os.path.exists(f):
                t=np.array([(num(r['onset']),num(r['response_time'])) for r in rows(f)]); t=t[np.isfinite(t).all(1)&(t[:,1]>=.1)]; e['t_'+name]=t
            r=S.get(f'ses-{s}',{}); q=[num(r.get(f'preMRI_KSS_Q{k}_rating')) for k in range(6)]
            e['feel_'+name]=np.nanmean(q) if np.isfinite(q).any() else np.nan; e['first_'+name]=q[0]
        o.append(e)
    return o
def chongqing(d):
    o=[]
    for p in rows(f'{d}/participants.tsv'):
        i=p['participant_id']; e=dict(id=i,old=False,bad_first=p['SessionOrder']=='SD->NS')
        for name,s,c in (('ok',1,'NS'),('bad',2,'SD')):
            f=f'{d}/beh/{i}_ses-{s}.tsv'; e['feel_'+name]=e['first_'+name]=num(p['SSS_'+c])
            if os.path.exists(f):
                t=[num(list(r.values())[1]) for r in rows(f)]; t=np.array([x/1000 for x in t if np.isfinite(x) and x>=100]); e['t_'+name]=np.stack([np.arange(len(t))/max(1,len(t))*300,t],1)
        o.append(e)
    return o
