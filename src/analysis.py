"""python analysis.py <stockholm dir> <chongqing dir>"""
import sys,json,numpy as np
from scipy.stats import rankdata
from load import *
rng=np.random.default_rng(0)
def rho(a,b): return np.corrcoef(rankdata(a),rankdata(b))[0,1]
def speed(t): return (1/t[:,1]).mean()
def slow(e,sel=lambda t:t,f=speed): r=f(sel(e['t_ok'])); return 100*(r-f(sel(e['t_bad'])))/r
def boot(fn,n,B=10000): 
    v=np.array([fn(rng.integers(0,n,n)) for _ in range(B)]); return np.nanpercentile(v,[2.5,97.5]).round(3).tolist()
def partial(a,b,C):
    X=np.column_stack([np.ones(len(a))]+[rankdata(c) for c in C]); f=lambda y:(lambda y:y-X@np.linalg.lstsq(X,y,rcond=None)[0])(rankdata(y)); return np.corrcoef(f(a),f(b))[0,1]
def run(P):
    P=[e for e in P if 't_ok' in e and 't_bad' in e and min(len(e['t_ok']),len(e['t_bad']))>=20 and np.isfinite(e['feel_ok']+e['feel_bad'])]; n=len(P)
    feel=np.array([e['feel_bad']-e['feel_ok'] for e in P]); s=np.array([slow(e) for e in P])
    mn=np.array([slow(e,lambda t:t[t[:,0]<=60]) for e in P]); rest=np.array([slow(e,lambda t:t[t[:,0]>60]) for e in P])
    odd=np.array([slow(e,lambda t:t[::2]) for e in P]); ev=np.array([slow(e,lambda t:t[1::2]) for e in P]); h=np.corrcoef(odd,ev)[0,1]
    s10=np.array([slow(e,f=lambda t:np.sort(1/t[:,1])[:max(1,len(t)//10)].mean()) for e in P]); lap=np.array([(e['t_bad'][:,1]>.5).mean()-(e['t_ok'][:,1]>.5).mean() for e in P])
    fst=np.array([e['first_bad']-e['first_ok'] for e in P]); k=np.isfinite(fst); order=np.array([e['bad_first'] for e in P])*1.; old=np.array([e['old'] for e in P])*1.
    top=s>=np.quantile(s,2/3); un=feel[top]<=np.median(feel)
    o=dict(n=n,young=int((old==0).sum()),feel=dict(mean=feel.mean(),up=int((feel>0).sum()),same=int((feel==0).sum())),
      slowing=dict(mean=s.mean(),ci=boot(lambda i:s[i].mean(),n),median=np.median(s),slower=int((s>0).sum()),max=s.max(),ms_ok=np.median([1000*np.median(e['t_ok'][:,1]) for e in P])),
      H2=dict(r=rho(feel,s),ci=boot(lambda i:rho(feel[i],s[i]),n)),
      feel_vs_rest=dict(r=rho(feel,rest),ci=boot(lambda i:rho(feel[i],rest[i]),n)),minute_vs_rest=dict(r=rho(mn,rest),ci=boot(lambda i:rho(mn[i],rest[i]),n)),
      H3=dict(diff=rho(mn,rest)-rho(feel,rest),ci=boot(lambda i:rho(mn[i],rest[i])-rho(feel[i],rest[i]),n)),
      reliability=2*h/(1+h),partial=partial(feel,s,[order,old] if old.any() else [order]),first_rating=rho(fst[k],s[k]),slowest10=rho(feel,s10),lapses=rho(feel,lap),
      minute_partial=partial(mn,rest,[order,old] if old.any() else [order]),
      young_r=rho(feel[old==0],s[old==0]),old_r=rho(feel[old==1],s[old==1]) if old.any() else None,
      unaware=dict(of=int(top.sum()),n=int(un.sum())),trials_first_minute=float(np.mean([(e['t_bad'][:,0]<=60).sum() for e in P])))
    o['people']=[dict(f=round(float(a),2),s=round(float(b),1),m=round(float(c),1),r=round(float(d),1),old=int(e['old']),okms=round(1000/speed(e['t_ok'])),badms=round(1000/speed(e['t_bad']))) for a,b,c,d,e in zip(feel,s,mn,rest,P)]
    return o
if __name__=='__main__':
    R=dict(stockholm=run(stockholm(sys.argv[1])),chongqing=run(chongqing(sys.argv[2])))
    json.dump(R,open('../out/results.json','w'),indent=1,default=float)
    for k,v in R.items(): print(k,json.dumps({a:b for a,b in v.items() if a!='people'},default=lambda x:round(float(x),3),indent=0).replace('\n',' '))
