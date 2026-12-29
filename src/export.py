import json,sys
from analysis import *
R=json.load(open('../out/results.json'));L=json.load(open('../out/length.json'))['stockholm']
P=[e for e in stockholm(sys.argv[1]) if 't_ok' in e and 't_bad' in e and np.isfinite(e['feel_ok']+e['feel_bad'])]
A=[dict(f=q['f'],s=q['s'],a=q['okms'],c=q['badms'],old=q['old'],f0=round(float(e['feel_ok']),1),f1=round(float(e['feel_bad']),1)) for q,e in zip(R['stockholm']['people'],P)]
assert len(P)==R['stockholm']['n'] and all(abs((a['f1']-a['f0'])-a['f'])<.11 for a in A)
A.sort(key=lambda a:(a['s'],a['f'])); B=sorted((dict(f=q['f'],s=q['s'],a=q['okms'],c=q['badms']) for q in R['chongqing']['people']),key=lambda a:a['s'])
json.dump(dict(a=A,b=B,len=[['How they felt',round(L['feeling'][0],2)]]+[[n,round(L[k][0],2)] for n,k in(('30 seconds','30'),('1 minute','60'),('2 minutes','120'),('3 minutes','180'))]),open('../out/page.json','w'),separators=(',',':'))
s=open('../web/src.html').read();open('../web/index.html','w').write(s.replace('/*DATA*/',open('../out/page.json').read()))
