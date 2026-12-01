# SCRIPT: EFFECT_SIZES
# Mean over images of the longest m-bubble, Singer minus random, in units of the mean gap v/k,
# with its standard error; grouped by characteristic. Reads sweep.jsonl and q4096_bubble.json.
import json,math
rows=[json.loads(l) for l in open('sweep.jsonl') if l.startswith('{"q"')]+[json.loads(open('q4096_bubble.json').read())]
rows.sort(key=lambda r:r['q'])
print('q     p  m  M       d0(se)          d2       d4      (d = (mean_S - mean_R)/(v/k))')
allp=[];char2=[]
for r in rows:
  q,v,k,M=r['q'],r['v'],r['k'],r['nimg']; S,R=r['singer'],r['rand']; u=v/k
  if q<16: continue
  d=[(S['Lmean'][m]-R['Lmean'][m])/u for m in (0,2,4)]
  se=math.sqrt((S['Lsd'][0]**2+R['Lsd'][0]**2)/M)/u
  (char2 if r['p']==2 else allp).append(d[0])
  if r['p'] in (2,3,5,7,11,13) or q>=1000 or q%50==1:
    print('%-5d %-2d %-2d %-7d %+.3f(%.3f)   %+.3f   %+.3f'%(q,r['p'],r['m'],M,d[0],se,d[1],d[2]))
import statistics as st
print('mean d0 char 2: %.3f (n=%d); other: %.3f (n=%d)'%(st.mean(char2),len(char2),st.mean(allp),len(allp)))
