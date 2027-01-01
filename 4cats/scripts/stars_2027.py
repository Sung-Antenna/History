# Side story 22: drone-show "2027" out of stars, plus removal of the duplicate Zouitina.
# usage: python3 stars_2027.py <in.mp4> <out.mp4> <workdir>
import sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageStat

src, out, work = sys.argv[1:4]
W, H, FPS = 756, 1344, 24
T_START, T_FORM = 7.08, 8.9      # stars leave their places / last one arrives
T_PATCH = 10.4                   # from here, cover the duplicate cat with the clean plate
random.seed(2027)

# digits as polylines in a 0..1 x 0..1 box
def arc(cx, cy, rx, ry, a0, a1, n=20):
    return [(cx + rx*math.cos(math.radians(a0+(a1-a0)*i/n)), cy + ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
TWO  = arc(.5, .24, .5, .24, 180, 385) + [(0, 1), (1, 1)]
ZERO = arc(.5, .5, .5, .5, 0, 360, 40)
SEVEN = [(0, 0), (1, 0), (.3, 1)]

def resample(pts, step):
    L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.dist(a, b))
    n = max(2, round(L[-1]/step)); res = []; j = 0
    for i in range(n+1):
        d = L[-1]*i/n
        while j < len(pts)-2 and L[j+1] < d: j += 1
        f = (d-L[j])/max(L[j+1]-L[j], 1e-6)
        res.append((pts[j][0]+(pts[j+1][0]-pts[j][0])*f, pts[j][1]+(pts[j+1][1]-pts[j][1])*f))
    return res

# two layouts: big and centred first, then it steps left to make room for the robot's "!"
def layout(x0, y0, dw, dh, gap):
    return [(x0 + k*(dw+gap), y0, dw, dh) for k in range(4)]
CENTER = layout(139, 435, 100, 235, 26)
LEFT = layout(30, 405, 62, 235, 17)
T_MOVE0, T_MOVE1 = 9.95, 10.5

stars = []
for k, glyph in enumerate([TWO, ZERO, TWO, SEVEN]):
    x0, y0, dw, dh = CENTER[k]
    unit = resample([(x*dw, y*dh) for x, y in glyph], 22)
    lx, ly, lw, lh = LEFT[k]
    for ux, uy in unit:
        t0 = T_START + random.random()*0.7
        stars.append(dict(t=(x0+ux, y0+uy), l=(lx+ux/dw*lw, ly+uy/dh*lh),
                          s=(random.uniform(0, W), random.uniform(20, 760)),
                          t0=t0, t1=min(T_FORM, t0 + random.uniform(0.9, 1.4)), ph=random.random()*6.28))

def ease(x): x = min(max(x, 0), 1); return x*x*(3-2*x)

def sprite(r, color):
    S = int(r*10); im = Image.new('RGB', (S, S)); d = ImageDraw.Draw(im); c = S/2
    d.ellipse([c-r*2, c-r*2, c+r*2, c+r*2], fill=tuple(int(v*.6) for v in color))
    im = im.filter(ImageFilter.GaussianBlur(r*1.2)); d = ImageDraw.Draw(im)
    d.ellipse([c-r, c-r, c+r, c+r], fill=color)
    return im.filter(ImageFilter.GaussianBlur(0.8))
GLOW = sprite(5.0, (255, 226, 150))

def overlay(t):
    lay = Image.new('RGB', (W, H))
    for st in stars:
        if t < st['t0']: continue
        p = ease((t-st['t0'])/(st['t1']-st['t0']))
        x = st['s'][0] + (st['t'][0]-st['s'][0])*p
        y = st['s'][1] + (st['t'][1]-st['s'][1])*p
        q = ease((t-T_MOVE0)/(T_MOVE1-T_MOVE0))
        x += (st['l'][0]-st['t'][0])*q
        y += (st['l'][1]-st['t'][1])*q
        a = min(1, (t-st['t0'])/0.3) * (0.86 + 0.14*math.sin(t*7 + st['ph']))
        flash = max(0, 1 - abs(t-T_FORM-0.15)/0.3)       # all light up when complete
        k = (0.6 + 0.4*p) * (1 + 0.25*flash)
        g = GLOW.resize((max(1, int(GLOW.width*k)),)*2).point(lambda v: int(min(255, v*a)))
        box = (int(x-g.width/2), int(y-g.height/2))
        tmp = Image.new('RGB', (W, H)); tmp.paste(g, box)
        lay = ImageChops.lighter(lay, tmp)
    return lay

def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W*H*3)
        if len(b) < W*H*3: break
        yield Image.frombytes('RGB', (W, H), b)

# clean plate for the lower-left area (lantern, no duplicate), taken from the locked shot at 8.0s
for i, f in enumerate(frames(src)):
    if i == int(8.0*FPS): plate = f
mask = Image.new('L', (W, H), 0)
ImageDraw.Draw(mask).rounded_rectangle([50, 1025, 244, 1258], radius=45, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(12))

# match the plate's brightness to the current frame (fireworks change the light): gain per channel from a ring around the patch
ring = Image.new('L', (W, H), 0)
ImageDraw.Draw(ring).rectangle([10, 985, 246, 1305], fill=255)
ImageDraw.Draw(ring).rectangle([38, 1012, 246, 1272], fill=0)
def matched(f):
    a = ImageStat.Stat(f, ring).mean; b = ImageStat.Stat(plate, ring).mean
    return Image.merge('RGB', [c.point(lambda v, g=a[i]/b[i]: min(255, int(v*g+.5))) for i, c in enumerate(plate.split())])

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out],
                       stdin=subprocess.PIPE)
for i, f in enumerate(frames(src)):
    t = i/FPS
    if t >= T_PATCH: f = Image.composite(matched(f), f, mask)
    if t >= T_START:
        lay = overlay(t)
        # soft dark halo so the digits stay readable in front of the fireworks
        halo = lay.convert('L').filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(150, int(v*2.6*ease((t-10.4)/0.6))))
        f = Image.composite(Image.new('RGB', (W, H), (6, 14, 44)), f, halo)
        f = ImageChops.screen(f, lay)
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
