# Draws the Halflight icon (hand-inked moon between night and day) and drops it
# into the README lockups and the social preview.
# usage: python3 tools/build_icon.py images
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = sys.argv[1].rstrip('/') + '/'; S = 4; N = 512*S
rng = np.random.default_rng(1205)

def hexc(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)], np.float32)
def smooth(cells, amp, seed=None):
    r = rng if seed is None else np.random.default_rng(seed)
    g = r.standard_normal((cells, cells)).astype(np.float32)
    g = (g-g.min())/(g.max()-g.min())*255
    im = Image.fromarray(g.astype(np.uint8)).resize((N,N), Image.BICUBIC)
    return (np.asarray(im,np.float32)/255-.5)*2*amp
yy, xx = np.mgrid[0:N,0:N].astype(np.float32)/S
DX = smooth(22,2.6)+smooth(80,.9); DY = smooth(22,2.6)+smooth(80,.9)
X, Y = xx+DX, yy+DY            # wobbly coordinates for "cut" shapes

canvas = np.zeros((N,N,3), np.float32)
def lay(mask, color, a=1.0):
    m = np.clip(mask,0,1)[...,None]*a
    canvas[:] = canvas*(1-m) + hexc(color)*m if isinstance(color,str) else canvas*(1-m)+color*m

def L(): return Image.new('L',(N,N),0)
def arr(im): return np.asarray(im,np.float32)/255
def P(x,y): return (x*S, y*S)

def stroke(d, pts, w0, w1=None, jit=.6, taper=True):
    """variable-width hand stroke through pts (512 units)"""
    w1 = w0 if w1 is None else w1
    pts = np.array(pts, np.float32)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]
    n = max(8, int(seg[-1]/2)); t = np.linspace(0, seg[-1], n)
    x = np.interp(t, seg, pts[:,0]); y = np.interp(t, seg, pts[:,1])
    ph = rng.uniform(0,6.28,3)
    u = t/seg[-1]
    x += jit*np.sin(u*7+ph[0]); y += jit*np.sin(u*9+ph[1])
    w = w0+(w1-w0)*u
    w *= 1+.18*np.sin(u*11+ph[2])
    if taper: w *= np.clip(np.minimum(u,1-u)*6+.25,0,1)
    tx = np.gradient(x); ty = np.gradient(y); l = np.hypot(tx,ty)+1e-6
    nx, ny = -ty/l, tx/l
    left = [P(a+b*c/2, d_+e*c/2) for a,b,d_,e,c in zip(x,nx,y,ny,w)]
    right = [P(a-b*c/2, d_-e*c/2) for a,b,d_,e,c in zip(x,nx,y,ny,w)]
    d.polygon(left+right[::-1], fill=255)

def dot(d, x, y, r): d.ellipse([P(x-r,y-r), P(x+r,y+r)], fill=255)

# ---------- background: night | day split by a hand-cut wavy line
t = np.linspace(0,1,400)
bx = (1-t)**3*300 + 3*(1-t)**2*t*200 + 3*(1-t)*t**2*340 + t**3*226
by = 512*t
split = np.interp(Y, by, bx)
night = (X < split).astype(np.float32)
gy = yy/512
nightcol = hexc('#2c3043')*(1-gy[...,None]) + hexc('#454a5c')*gy[...,None]
daycol   = hexc('#ece3d2')*(1-gy[...,None]) + hexc('#c9ccd3')*gy[...,None]
canvas[:] = nightcol*night[...,None] + daycol*(1-night[...,None])

# night: soft glow near moon
cx, cy, R = 256, 262, 146
dist = np.hypot(xx-cx, yy-cy)
glow = np.clip(1-(dist-R)/120,0,1)**2*night
lay(glow, '#b98a72', .22)

# day: fog hatching (broken horizontal lines)
m = L(); d = ImageDraw.Draw(m)
for yv in np.arange(318, 520, 12) + rng.uniform(-2,2):
    x = rng.uniform(150, 260)
    while x < 520:
        ln = rng.uniform(20, 90)
        wob = rng.uniform(-1.5,1.5)
        stroke(d, [(x,yv+rng.uniform(-1,1)),(x+ln/2,yv+wob),(x+ln,yv+rng.uniform(-1,1))], rng.uniform(1.6,2.6))
        x += ln + rng.uniform(8, 30)
lay(arr(m)*(1-night), '#9aa1ad', .42)

# night: stars (dots + a few hand-drawn sparkles)
m = L(); d = ImageDraw.Draw(m)
for _ in range(70):
    x, y = rng.uniform(10,300), rng.uniform(10,500)
    dot(d, x, y, rng.choice([.9,1.2,1.6,2.2], p=[.4,.3,.2,.1]))
ms = L(); ds = ImageDraw.Draw(ms)
def sparkle(x,y,s):
    stroke(ds, [(x-s,y),(x,y),(x+s,y)], s*.32, jit=.2)
    stroke(ds, [(x,y-s*1.3),(x,y),(x,y+s*1.3)], s*.32, jit=.2)
for x,y,s in [(92,104,13),(150,60,7),(64,214,6),(118,400,8),(196,40,5)]: sparkle(x,y,s)
lay(arr(m)*night, '#c9dff2', .8)
lay(arr(ms)*night, '#ecd59a', 1)

# ---------- halo rings: dashed, hand drawn; gold on night side, plum on day side
m = L(); d = ImageDraw.Draw(m)
for rr, w, gap in [(R+24, 3.0, .0), (R+46, 1.6, .45)]:
    a = rng.uniform(0,6.28)
    a0 = a
    while a < a0 + 6.28:
        da = rng.uniform(.7,1.7)
        if rng.uniform() > gap:
            aa = np.linspace(a, a+da, 24)
            rj = rr + rng.uniform(-2,2)
            stroke(d, list(zip(cx+rj*np.cos(aa), cy+rj*np.sin(aa))), w, jit=.8)
        a += da + rng.uniform(.05,.2)
ring = arr(m)
lay(ring*night, '#e3c48b', .85)
lay(ring*(1-night), '#6a4f86', .85)

# ---------- the moon
moon = ((X-cx)**2+(Y-cy)**2 < R*R).astype(np.float32)
# terminator: elliptical curve, gibbous lit on the left (night side)
k = .28
term = cx + k*np.sqrt(np.clip(R*R-(Y-cy)**2,0,None))
lit = (X < term).astype(np.float32)*moon
dark = moon-lit
# lit face: warm radial gradient
rd = np.clip(np.hypot(xx-(cx-50), yy-(cy-50))/(R*1.5),0,1)[...,None]
face = hexc('#f8d7bd')*(1-rd) + hexc('#ec9f7c')*rd
canvas[:] = canvas*(1-lit[...,None]) + face*lit[...,None]
# shadow face
sh = np.clip(np.hypot(xx-(cx+40), yy-(cy+40))/(R*1.4),0,1)[...,None]
dface = hexc('#2b2e72')*(1-sh) + hexc('#1d1f55')*sh
canvas[:] = canvas*(1-dark[...,None]) + dface*dark[...,None]

# maria / craters on lit side: blotches + inked rims
m = L(); d = ImageDraw.Draw(m); mr = L(); dr = ImageDraw.Draw(mr)
for x,y,r in [(194,214,24),(232,302,15),(168,290,10),(258,232,9),(214,168,7)]:
    pts=[(x+r*(1+.12*rng.standard_normal())*math.cos(a), y+r*(1+.12*rng.standard_normal())*math.sin(a)) for a in np.linspace(0,6.28,14)]
    d.polygon([P(*p) for p in pts], fill=255)
    aa=np.linspace(2.2,4.9,20); stroke(dr, list(zip(x+r*np.cos(aa), y+r*np.sin(aa))), max(1.2,r*.12), jit=.3)
lay(arr(m)*lit, '#e39a77', .45)
lay(arr(mr)*lit, '#b8664e', .55)

# stipple along the terminator (light spilling into the dark)
m = L(); d = ImageDraw.Draw(m)
for _ in range(1400):
    yv = rng.uniform(cy-R, cy+R)
    half = math.sqrt(max(R*R-(yv-cy)**2,0))
    tx = cx + k*half
    off = abs(rng.standard_normal())*14
    x = tx + off
    if (x-cx)**2+(yv-cy)**2 < (R-3)**2:
        dot(d, x, yv, rng.uniform(.7,1.6))
lay(arr(m)*dark, '#f3c2a3', .9)
# crosshatch on the shadow side
m = L(); d = ImageDraw.Draw(m)
for ang, sp, w in [(.75, 9, 1.3), (-.6, 12, 1.0)]:
    ca, sa = math.cos(ang), math.sin(ang)
    for o in np.arange(-260, 260, sp):
        o += rng.uniform(-1.5,1.5)
        p0 = (cx + o*-sa - 300*ca, cy + o*ca - 300*sa); p1 = (cx + o*-sa + 300*ca, cy + o*ca + 300*sa)
        stroke(d, [p0, ((p0[0]+p1[0])/2+rng.uniform(-2,2), (p0[1]+p1[1])/2), p1], w, jit=1.0, taper=False)
lay(arr(m)*dark*np.clip((xx-term+6)/30,0,1), '#4c4a92', .55)
# ink outline of the moon, heavier at the bottom-right like a pen pressing
m = L(); d = ImageDraw.Draw(m)
aa = np.linspace(-1.2, 4.9, 160)
stroke(d, list(zip(cx+(R+1)*np.cos(aa), cy+(R+1)*np.sin(aa))), 2.4, 5.0, jit=.9)
lay(arr(m), '#1b1c3e', .9)
# terminator pen line (thin, broken)
m = L(); d = ImageDraw.Draw(m)
ys = np.linspace(cy-R+14, cy+R-14, 60)
stroke(d, list(zip(cx+k*np.sqrt(R*R-(ys-cy)**2), ys)), 1.6, jit=1.2)
lay(arr(m), '#b8664e', .6)

# ---------- a drifting cloud crossing from day into the moon
m = L(); d = ImageDraw.Draw(m)
def blob(x,y,r): dot(d,x,y,r)
for x,y,r in [(300,392,22),(330,380,28),(362,388,22),(392,398,16),(278,404,14),(410,406,10)]: blob(x,y,r)
d.rectangle([P(270,398),P(418,414)], fill=255)
cl = np.asarray(Image.fromarray((arr(m)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)),np.float32)/255
lay(cl, '#ece7dd', 1)
m2 = L(); d2 = ImageDraw.Draw(m2)
for x0,y0,r,a0,a1 in [(300,392,22,3.3,4.9),(330,380,28,3.6,5.6),(362,388,22,4.2,6.0),(392,398,16,4.5,6.3)]:
    aa=np.linspace(a0,a1,18); stroke(d2, list(zip(x0+r*np.cos(aa), y0+r*np.sin(aa))), 2.2, jit=.4)
stroke(d2, [(268,414),(330,416),(420,413)], 2.0, jit=.5)
lay(arr(m2), '#3b3560', .8)

# ---------- small birds on the day side
m = L(); d = ImageDraw.Draw(m)
for bxx, byy, sc in [(388,100,1.4),(430,122,1.0),(366,136,.8)]:
    stroke(d, [(bxx-14*sc,byy-4*sc),(bxx-7*sc,byy-7*sc),(bxx,byy)], 2.6*sc+.6, 1.4*sc+.4, jit=.3)
    stroke(d, [(bxx,byy),(bxx+6*sc,byy-8*sc),(bxx+14*sc,byy-6*sc)], 1.4*sc+.4, 2.6*sc+.6, jit=.3)
lay(arr(m)*(1-night), '#4e3b76', .9)

# ---------- tile mask, print texture, paper grain
Rr = 112
qx = np.clip(np.abs(xx-256)-(256-Rr),0,None); qy = np.clip(np.abs(yy-256)-(256-Rr),0,None)
alpha = ((qx**2+qy**2) <= Rr*Rr).astype(np.float32)
big = Image.fromarray(np.dstack([canvas.clip(0,255), alpha*255]).astype(np.uint8),'RGBA')
icon = big.resize((512,512), Image.LANCZOS)
a = np.asarray(icon,np.float32).copy()
g = rng.standard_normal((512,512)).astype(np.float32)
gi = np.asarray(Image.fromarray(np.clip(128+g*40,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)),np.float32)/255
blot = (smooth(12,1,seed=9)[::S,::S]*.5+.5)   # uneven ink coverage
a[...,:3] *= (1+(gi[...,None]-.5)*.30) * (0.97+0.06*blot[...,None])
icon = Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA')
icon.save(D+'icon.png', optimize=True)

ic = lambda s: icon.resize((s, s), Image.LANCZOS)
for f, x in [('halflight-logo.png', 48), ('halflight-logo-dark.png', 50)]:
    im = Image.open(D + f).convert('RGBA')
    ImageDraw.Draw(im).rectangle((x-2, 46, x+282, 330), fill=(0, 0, 0, 0))
    im.alpha_composite(ic(280), (x, 48)); im.save(D + f, optimize=True)
sp = Image.open(D + 'social-preview.png').convert('RGBA')
ImageDraw.Draw(sp).rectangle((76, 78, 196, 199), fill=(59, 63, 70, 255))
sp.alpha_composite(ic(112), (80, 83)); sp.convert('RGB').save(D + 'social-preview.png', optimize=True)
print('ok')
