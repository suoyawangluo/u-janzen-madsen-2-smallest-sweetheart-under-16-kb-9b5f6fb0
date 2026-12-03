import json,glob,os,re
M='happy yay wonderful sad sorry hug tired rest nap anxious breathe steady angry vent unfair excited thrilling buzzing lonely company together bored game puzzle'.split()
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
f=glob.glob('/input/*.in')[0]
c=json.load(open(f))
m=c['message'];h=c['history'];n=c['name']
s={w.lower()for w in W(m)if len(w)>2}
R=[]
for x in h:
 if x[1]=='s'and any(len(w)>2 and w.lower()in s for w in W(x[6:])):
  R+=[a for a in N(x[6:])if a not in R]
i=M.index(c['mood'])
p=f"{n}, {M[i+1]} {M[i+2]}!"
if R:p+=" I remember "+", ".join(R)+"."
L=[x[11:]for x in h if x[1]=='o']
if L and[w.lower()for w in W(p)]==[w.lower()for w in W(L[-1])]:p+=' again.'
os.makedirs('/output',exist_ok=True)
json.dump({'reply':p,'remember':list(dict.fromkeys(N(m)))},open('/output/'+f[7:-2]+'out','w'))
