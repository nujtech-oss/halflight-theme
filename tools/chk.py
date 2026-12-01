import itertools,math,sys,json
def h2r(h):h=h.lstrip('#');return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def lin(c):return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def L(h):r,g,b=map(lin,h2r(h));return .2126*r+.7152*g+.0722*b
def cr(a,b):x,y=sorted([L(a),L(b)]);return (y+.05)/(x+.05)
M={'deut':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
   'prot':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
   'trit':[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def lab(rgbl):
  r,g,b=rgbl;X=(.4124*r+.3576*g+.1805*b)/.95047;Y=.2126*r+.7152*g+.0722*b;Z=(.0193*r+.1192*g+.9505*b)/1.08883
  f=lambda t:t**(1/3) if t>0.008856 else 7.787*t+16/116
  return (116*f(Y)-16,500*(f(X)-f(Y)),200*(f(Y)-f(Z)))
def sim(h,m):
  c=[lin(x) for x in h2r(h)]
  if m is None:return c
  return [max(0,min(1,sum(M[m][i][j]*c[j] for j in range(3)))) for i in range(3)]
def de(a,b):return math.dist(a,b)
def chroma(h):l,a,b=lab(sim(h,None));return math.hypot(a,b)
if __name__=="__main__":
 P=json.load(open(sys.argv[1]))
 for name,p in P.items():
   bg=p['bg'];print(f"\n== {name} bg {bg} L*={lab(sim(bg,None))[0]:.0f}")
   for k,v in p['tok'].items():print(f"  {k:5}{v} cr {cr(v,bg):5.2f} C* {chroma(v):4.0f}")
   syn={k:v for k,v in p['tok'].items() if k in ('text','kw','fn','str','num','ty','prop')}
   for m in (None,'deut','prot','trit'):
     pairs=sorted(((de(lab(sim(a,m)),lab(sim(b,m))),ka,kb) for (ka,a),(kb,b) in itertools.combinations(syn.items(),2)))
     print(f"  {m or 'normal':6} min dE {pairs[0][0]:5.1f} {pairs[0][1]}-{pairs[0][2]} | next {pairs[1][0]:5.1f} {pairs[1][1]}-{pairs[1][2]}")
 