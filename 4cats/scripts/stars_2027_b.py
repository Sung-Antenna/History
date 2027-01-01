# Side story 22, second take: drone-show "2027" in the centre, and the robot's "!" moved to the right in post.
# usage: python3 stars_2027_b.py <in.mp4> <out.mp4> <workdir>
import sys, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageStat

src, out, work = sys.argv[1:4]
W, H, FPS = 768, 1344, 24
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

CENTER = [(90 + k*(90+22), 425, 90, 235) for k in range(4)]
DX = 215                      # how far right the robot and its line are moved
M0, M1 = 8.6, 9.7

stars = []
for k, glyph in enumerate([TWO, ZERO, TWO, SEVEN]):
    x0, y0, dw, dh = CENTER[k]
    unit = resample([(x*dw, y*dh) for x, y in glyph], 22)
    for ux, uy in unit:
        t0 = T_START + random.random()*0.7
        stars.append(dict(t=(x0+ux, y0+uy), s=(random.uniform(0, W), random.uniform(20, 760)),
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

# locked camera: the sky at 6.9s (before the robot takes off) is the clean plate
for i, f in enumerate(frames(src)):
    if i == int(6.9*FPS): plate = f

def row_fill(a, x0, y0, x1, y1):
    # per row, interpolate between the pixels just left and right of the box
    l = a[y0:y1, x0-8:x0].mean(axis=1); r = a[y0:y1, x1:x1+8].mean(axis=1)
    k = np.linspace(0, 1, x1-x0)[None, :, None]
    return l[:, None, :]*(1-k) + r[:, None, :]*k

def filled(mask):   # close holes inside the robot silhouette (its dark face matches the sky)
    m = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    big = Image.new('L', (m.width+2, m.height+2), 0); big.paste(m, (1, 1))
    ImageDraw.floodfill(big, (0, 0), 128)
    return big.crop((1, 1, m.width+1, m.height+1)).point(lambda v: 0 if v == 128 else 255)

def soft(x0, y0, x1, y1, r):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)[..., None]/255

P = np.asarray(plate).astype(np.float32)
for i, f in enumerate(frames(src)):
    if i == int(10.05*FPS): F10 = np.asarray(f).astype(np.float32)
LINE = np.clip(F10 - P - np.clip((F10-P)[650:760, 200:280].mean(axis=(0, 1)), 0, 60) - 6, 0, 255) * soft(325, 180, 450, 672, 12)

def move_right(f, t):
    dx = int(round(DX*ease((t-M0)/(M1-M0))))
    if dx == 0: return f
    if t < 10.1:    # robot still flying, no fireworks yet: the clean plate matches exactly
        area = Image.new('L', (W, H), 0); d = ImageDraw.Draw(area)
        d.rectangle([270, 60, 640, 870], fill=255); d.rectangle([640, 60, 735, 670], fill=255)
        r, g, b = ImageChops.difference(f, plate).split()
        m = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: max(0, min(255, (v-14)*7)))
        m = ImageChops.multiply(m.filter(ImageFilter.MaxFilter(5)), area).filter(ImageFilter.GaussianBlur(2))
        erased = Image.composite(plate, f, m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)))
        mv, mm = Image.new('RGB', (W, H)), Image.new('L', (W, H), 0)
        mv.paste(f, (dx, 0)); mm.paste(m, (dx, 0))
        return Image.composite(mv, erased, mm)
    # fireworks tint the whole sky, so rebuild it: clean plate + tint + fireworks + moved line + robot
    a = np.asarray(f).astype(np.float32)
    tint = np.clip((a-P)[650:760, 200:280].mean(axis=(0, 1)), 0, 60)
    sky = np.clip(P + tint, 0, 255)
    fire = np.clip(a - sky - 10, 0, 255) * (1 - soft(315, 150, 455, 690, 14) - soft(290, 672, 490, 900, 10)).clip(0, 1)
    base = np.clip(sky + fire, 0, 255)
    below = soft(-60, 745, W+60, H+60, 30)          # ground and friends come from the real frame
    below *= 1 - soft(290, 672, 490, 900, 10)       # ...except where the robot was
    out = base*(1-below) + a*below
    flick = 1 + 0.06*math.sin(t*23)
    x0, y0, x1, y1 = 300, 150, 475, 690
    out[y0:y1, x0+dx:x1+dx] += LINE[y0:y1, x0:x1]*flick
    x0, y0, x1, y1 = 285, 672, 490, 896
    src, bg = a[y0:y1, x0:x1], sky[y0:y1, x0:x1]
    diff = np.abs(src-bg).max(axis=2)
    sil = filled(Image.fromarray(((diff > 45)*255).astype(np.uint8))).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    al = np.asarray(sil).astype(np.float32)[..., None]/255
    w = soft(x0+4, y0+4, x1-4, y1-4, 12)[y0:y1, x0:x1]
    glow = np.clip(src-bg-8, 0, 255)*w
    al = al*w
    out[y0:y1, x0+dx:x1+dx] = np.clip(out[y0:y1, x0+dx:x1+dx]+glow, 0, 255)*(1-al) + src*al
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out],
                       stdin=subprocess.PIPE)
for i, f in enumerate(frames(src)):
    t = i/FPS
    f = move_right(f, t)
    if t >= T_START:
        lay = overlay(t)
        # soft dark halo so the digits stay readable in front of the fireworks
        halo = lay.convert('L').filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(150, int(v*2.6*ease((t-10.2)/0.6))))
        f = Image.composite(Image.new('RGB', (W, H), (6, 14, 44)), f, halo)
        f = ImageChops.screen(f, lay)
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
