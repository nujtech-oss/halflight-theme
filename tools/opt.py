import math,random,itertools,json
from chk import *  # reuse
def ok2rgb(L,C,h):
  a=C*math.cos(math.radians(h));b=C*math.sin(math.radians(h))
  l_=L+0.3963377774*a+0.2158037573*b;m_=L-0.1055613458*a-0.0638541728*b;s_=L-0.0894841775*a-1.2914855480*b
  l,m,s=l_**3,m_**3,s_**3
  r=4.0767416621*l-3.3077115913*m+0.2309699292*s;g=-1.2684380046*l+2.6097574011*m-0.3413193965*s;bb=-0.0041960863*l-0.7034186147*m+1.7076127010*s
  out=[]
  for c in (r,g,bb):
    if c<-1e-4 or c>1+1e-4:return None
    c=min(1,max(0,c));out.append(round(255*(12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055)))
  return '#%02x%02x%02x'%tuple(out)
FIX=[]
def score(toks):
  labs={m:[lab(sim(v,m)) for v in toks] for m in (None,'deut','prot','trit')}
  s=1e9
  for m,ls in labs.items():
    w=1.0 if m else 0.6
    for a,b in itertools.combinations(ls,2):s=min(s,de(a,b)/w)
  return s
def run(bg,anch,crmin,crmax,cmax,seed=1,tol=28,it=60000,cmin=.05):
  random.seed(seed);best=None
  for _ in range(it):
    toks=[]
    for h in anch:
      for _t in range(30):
        c=ok2rgb(random.uniform(.3,.95),random.uniform(cmin,cmax),h+random.uniform(-tol,tol))
        if c and crmin<=cr(c,bg)<=crmax:break
      else:c=None
      if not c:break
      toks.append(c)
    if len(toks)<len(anch):continue
    s=score(toks+FIX)
    if not best or s>best[0]:best=(s,toks)
  return best
if __name__=='__main__':
  import sys
  cfg=json.loads(sys.argv[1]);FIX[:]=cfg.get('fix',[])
  print(run(cfg['bg'],cfg['h'],cfg['lo'],cfg['hi'],cfg['cmax'],tol=cfg.get("tol",28),cmin=cfg.get("cmin",.05)))
