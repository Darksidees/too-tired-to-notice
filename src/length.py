"""Exploratory, added after the main results: how long does the check need to be? Judged on the last two minutes, never seen by the check."""
import json,sys
from analysis import *
def lengths(P,end=300,test=180):
    P=[e for e in P if 't_ok' in e and 't_bad' in e and min(len(e['t_ok']),len(e['t_bad']))>=20 and np.isfinite(e['feel_ok']+e['feel_bad'])]; n=len(P); feel=np.array([e['feel_bad']-e['feel_ok'] for e in P])
    y=np.array([slow(e,lambda t:t[t[:,0]>test]) for e in P]); o={'n':n,'feeling':[rho(feel,y),*boot(lambda i:rho(feel[i],y[i]),n,4000)]}
    for L in (30,60,90,120,150,180):
        x=np.array([slow(e,lambda t:t[t[:,0]<=L]) for e in P]); o[L]=[rho(x,y),*boot(lambda i:rho(x[i],y[i]),n,4000),'minus feeling',rho(x,y)-rho(feel,y),*boot(lambda i:rho(x[i],y[i])-rho(feel[i],y[i]),n,4000)]
    return o
if __name__=='__main__':
    o=dict(stockholm=lengths(stockholm(sys.argv[1])),chongqing=lengths(chongqing(sys.argv[2]))); json.dump(o,open('../out/length.json','w'),indent=1,default=float)
    for k,v in o.items():
        print(k); [print(' ',a,[round(float(x),2) if not isinstance(x,str) else x for x in b] if isinstance(b,list) else b) for a,b in v.items()]
    p=json.load(open('../out/results.json'))['stockholm']['people']; f=np.array([q['f'] for q in p]);s=np.array([q['s'] for q in p])
    print('felt sleepier & slower/not',((f>0)&(s>0)).sum(),((f>0)&(s<=0)).sum(),'not sleepier & slower/not',((f<=0)&(s>0)).sum(),((f<=0)&(s<=0)).sum()); print('slowed >5%',(s>5).sum(),'>10%',(s>10).sum(),'faster>5%',(s<-5).sum(), 'range',s.min(),s.max(),'feel range',f.min(),f.max())
    old=np.array([q['old'] for q in p]); print('young slower',(s[old==0]>0).sum(),(old==0).sum(),'mean',s[old==0].mean(),'old',s[old==1].mean()); a=np.array([q['okms'] for q in p]); print('rested ms pctl',np.percentile(a,[5,25,50,75,95]))
