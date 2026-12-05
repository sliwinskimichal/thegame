#!/usr/bin/env python3
"""Slice the owner's character card into cut-out parts for the "illustrated cut-out" prototype (W1, dwarf team).

Owner decision 2026-11-29 (docs/team/DECISIONS.md): tournament of two pipelines — procedural 3D vs cut-out parts
from the owner's own card on the papercut cards of d04, animated by the W2 skeleton. The source images live ONLY
in .reference/owner-art/ (git-ignored). Everything this script writes (atlas, manifest, previews) goes to
.reference/owner-art/derived/ (git-ignored) and a /tmp copy — NEVER into the repository.

Usage:
  python3 scripts/art-slice.py [parts.json] [--out DIR] [--copy DIR]
    parts.json  default scripts/art-parts-gornik.json (polygons in source pixels, joints, holes)
    --out       default .reference/owner-art/derived/gornik
    --copy      default /tmp/underhearth-dwarf/art/gornik

Pipeline per part: polygon (supersampled soft edge) ∩ figure mask (paper and guide lines removed by a flood fill
of light pixels from the part's box border) -> straight alpha with a soft 1 px edge -> holes (areas another part
covers in the drawing) filled by diffusion inpainting -> mirrored so the model faces +X -> packed in an atlas with
colour bleed. Hinges = joints measured on the drawing (contract exception for the art variant, approved by the
lead) plus referenceJoints(A) for comparison. Writes atlas.png, manifest.json, overlay.png, assembled.png,
exploded.png.
"""
import json
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, '.reference', 'owner-art')

BONES = ['ROOT', 'PELVIS', 'SPINE', 'CHEST', 'HEAD', 'BEARD', 'BEARD2', 'ARM_R', 'FORE_R', 'HAND_R', 'ARM_L', 'FORE_L',
         'HAND_L', 'THIGH_R', 'SHIN_R', 'FOOT_R', 'THIGH_L', 'SHIN_L', 'FOOT_L', 'TOOL_R', 'TOOL_L', 'BACK', 'LOAD',
         'APRON_F', 'APRON_B', 'LANTERN']  # same order as BONE in src/render/anim/types.ts

PRESET_A = dict(heads=3.4, headH=0.36, hatH=0.07, shoulderW=0.62, chestR=0.29, bellyR=0.25, beardLen=0.32,
                beardW=0.34, handS=0.13, legH=0.3, armLen=0.42, stanceW=0.58)  # PROPORTIONS_A (direction.ts)


def reference_joints(p):
    """Python mirror of referenceJoints() in src/render/characters/direction.ts (model units)."""
    j = {}
    crown = p['heads'] * p['headH']
    chin = crown - p['headH']
    shoulder = chin - 0.025
    hip = p['legH']
    belt = hip + 0.2 * (p['legH'] / 0.3)
    ankle = 0.08 * (p['legH'] / 0.3)
    leg = hip - ankle
    thigh = leg * 0.52
    arm_r = 0.065
    sz = p['shoulderW'] / 2 - arm_r
    upper = (p['armLen'] - p['handS']) * 0.52
    fore = (p['armLen'] - p['handS']) * 0.48
    hz = p['chestR'] * 0.38
    j['ROOT'] = (0, 0, 0)
    j['PELVIS'] = (0, hip, 0)
    j['SPINE'] = (0, belt, 0)
    j['CHEST'] = (0, shoulder - 0.04, 0)
    j['HEAD'] = (0.02, chin, 0)
    j['BEARD'] = (0.02 + p['headH'] * 0.22, chin - 0.01, 0)
    j['BEARD2'] = (0.04 + p['headH'] * 0.22, chin - p['beardLen'] * 0.5, 0)
    for arm, fo, hand, tool, s in (('ARM_R', 'FORE_R', 'HAND_R', 'TOOL_R', 1), ('ARM_L', 'FORE_L', 'HAND_L', 'TOOL_L', -1)):
        j[arm] = (0, shoulder, s * sz)
        j[fo] = (0, shoulder - upper, s * sz)
        j[hand] = (0, shoulder - upper - fore, s * sz)
        j[tool] = (0, shoulder - upper - fore - p['handS'] * 0.45, s * sz)
    for th, sh, ft, s in (('THIGH_R', 'SHIN_R', 'FOOT_R', 1), ('THIGH_L', 'SHIN_L', 'FOOT_L', -1)):
        j[th] = (0, hip, s * hz)
        j[sh] = (0, hip - thigh, s * hz)
        j[ft] = (0, ankle, s * hz)
    j['BACK'] = (-p['chestR'] * 0.7, shoulder - 0.06, 0)
    j['LOAD'] = (p['chestR'] + 0.12, belt + 0.12, 0)
    j['APRON_F'] = (p['bellyR'], belt - 0.01, 0)
    j['APRON_B'] = (-p['bellyR'], belt - 0.01, 0)
    j['LANTERN'] = (0.06, belt - 0.03, p['bellyR'] * 0.95 + 0.02)
    return [list(map(float, j[b])) for b in BONES]


# ------------------------------------------------------------------------------------------------ colour and masks
def lab_lc(rgb):
    """CIE L* and C* of an sRGB uint8 array (..., 3)."""
    c = rgb.astype(np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    x = (lin @ np.array([0.4124564, 0.3575761, 0.1804375])) / 0.95047
    y = lin @ np.array([0.2126729, 0.7151522, 0.072175])
    z = (lin @ np.array([0.0193339, 0.119192, 0.9503041])) / 1.08883
    f = lambda t: np.where(t > 216 / 24389, np.cbrt(t), (24389 / 27 * t + 16) / 116)
    fx, fy, fz = f(x), f(y), f(z)
    L = 116 * fy - 16
    a = 500 * (fx - fy)
    b = 200 * (fy - fz)
    return L, np.hypot(a, b)


def rgb_to_lab(rgb):
    c = rgb.astype(np.float64) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    x = (lin @ np.array([0.4124564, 0.3575761, 0.1804375])) / 0.95047
    y = lin @ np.array([0.2126729, 0.7151522, 0.072175])
    z = (lin @ np.array([0.0193339, 0.119192, 0.9503041])) / 1.08883
    f = lambda t: np.where(t > 216 / 24389, np.cbrt(t), (24389 / 27 * t + 16) / 116)
    fx, fy, fz = f(x), f(y), f(z)
    return np.dstack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)])


def lab_to_rgb(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    fy = (L + 16) / 116
    fx = fy + a / 500
    fz = fy - b / 200
    inv = lambda t: np.where(t ** 3 > 216 / 24389, t ** 3, (116 * t - 16) / (24389 / 27))
    x, y, z = inv(fx) * 0.95047, inv(fy), inv(fz) * 1.08883
    r = 3.2404542 * x - 1.5371385 * y - 0.4985314 * z
    g = -0.969266 * x + 1.8760108 * y + 0.041556 * z
    bb = 0.0556434 * x - 0.2040259 * y + 1.0572252 * z
    lin = np.clip(np.dstack([r, g, bb]), 0, 1)
    srgb = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - 0.055)
    return (srgb * 255 + 0.5).clip(0, 255).astype(np.uint8)


def darken_l(rgba, dl):
    out = rgba.copy()
    lab = rgb_to_lab(rgba[..., :3])
    lab[..., 0] = np.maximum(0, lab[..., 0] - dl)
    out[..., :3] = lab_to_rgb(lab)
    return out


def erode(mask, px):
    m = mask.copy()
    for _ in range(px):
        e = m.copy()
        e[1:, :] &= m[:-1, :]
        e[:-1, :] &= m[1:, :]
        e[:, 1:] &= m[:, :-1]
        e[:, :-1] &= m[:, 1:]
        m = e
    return m


def dilate(mask, px):
    m = mask.copy()
    for _ in range(px):
        d = m.copy()
        d[1:, :] |= m[:-1, :]
        d[:-1, :] |= m[1:, :]
        d[:, 1:] |= m[:, :-1]
        d[:, :-1] |= m[:, 1:]
        m = d
    return m


EDGES = {'erodePx': 1, 'decontaminatePx': 2, 'bleedPx': 4, 'alpha': 'premultiplied', 'inkRGB': [34, 26, 20], 'legacy': False}


def background(rgb):
    """Paper and guide lines connected to the border of the crop (flood fill of light pixels)."""
    L, C = lab_lc(rgb)
    r, g, b = (rgb[..., k].astype(np.int32) for k in range(3))
    paper = (L > 66) & (C < 34)
    red_line = (r - g > 35) & (r - b > 35) & (L > 40)
    grey_line = (L > 52) & (C < 14)
    cand = paper | red_line | grey_line
    bg = np.zeros_like(cand)
    bg[0, :] = cand[0, :]
    bg[-1, :] = cand[-1, :]
    bg[:, 0] = cand[:, 0]
    bg[:, -1] = cand[:, -1]
    while True:
        grow = bg.copy()
        grow[1:, :] |= bg[:-1, :]
        grow[:-1, :] |= bg[1:, :]
        grow[:, 1:] |= bg[:, :-1]
        grow[:, :-1] |= bg[:, 1:]
        grow &= cand
        if (grow == bg).all():
            return bg
        bg = grow


def poly_mask(polys, x0, y0, w, h, ss=4):
    """Soft polygon coverage in a box (supersampled)."""
    im = Image.new('L', (w * ss, h * ss), 0)
    d = ImageDraw.Draw(im)
    for poly in polys:
        d.polygon([((x - x0) * ss, (y - y0) * ss) for x, y in poly], fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), dtype=np.float64) / 255.0


def inpaint(rgb, known, hole, iters=400):
    """Diffusion inpainting: hole pixels take the mean of their filled 4-neighbours until stable."""
    out = rgb.astype(np.float64).copy()
    filled = known & ~hole
    out[~filled] = 0
    for _ in range(iters):
        acc = np.zeros_like(out)
        cnt = np.zeros(out.shape[:2])
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh_f = np.roll(np.roll(filled, dy, 0), dx, 1)
            sh_c = np.roll(np.roll(out, dy, 0), dx, 1)
            acc += sh_c * sh_f[..., None]
            cnt += sh_f
        new = hole & ~filled & (cnt > 0)
        if not new.any():
            break
        out[new] = acc[new] / cnt[new][:, None]
        filled = filled | new
    return out.clip(0, 255).astype(np.uint8), filled


def bleed(rgba, passes=6):
    """Fill RGB of transparent pixels from opaque neighbours (no dark fringes when filtering)."""
    rgb = rgba[..., :3].astype(np.float64)
    a = rgba[..., 3] > 8
    for _ in range(passes):
        acc = np.zeros_like(rgb)
        cnt = np.zeros(a.shape)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            acc += np.roll(np.roll(rgb * a[..., None], dy, 0), dx, 1)
            cnt += np.roll(np.roll(a, dy, 0), dx, 1)
        new = ~a & (cnt > 0)
        rgb[new] = acc[new] / cnt[new][:, None]
        a = a | new
    out = rgba.copy()
    out[..., :3] = rgb.clip(0, 255).astype(np.uint8)
    return out


def add_outline(rgba, px):
    """Draw a px-wide ink ring around the alpha shape (limbs over the torso read as separate drawn shapes)."""
    a = rgba[..., 3] > 127
    pad = px + 1
    img = np.zeros((rgba.shape[0] + 2 * pad, rgba.shape[1] + 2 * pad, 4), np.uint8)
    img[pad:-pad, pad:-pad] = rgba
    a = np.pad(a, pad)
    ring = dilate(a, px) & ~a
    soft = np.asarray(Image.fromarray((dilate(a, px) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5)))
    ink = EDGES['inkRGB']
    for k in range(3):
        ch = img[..., k]
        ch[ring] = ink[k]
    img[..., 3] = np.maximum(img[..., 3], np.where(ring, soft, 0)).astype(np.uint8)
    return img, pad


# ------------------------------------------------------------------------------------------------ slicing
def cut(card, poly, holes=(), margin=3, flip=True):
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    x0, y0 = int(math.floor(min(xs))) - margin, int(math.floor(min(ys))) - margin
    x1, y1 = int(math.ceil(max(xs))) + margin, int(math.ceil(max(ys))) + margin
    w, h = x1 - x0, y1 - y0
    rgb = card[y0:y1, x0:x1, :3].copy()
    fig = ~background(rgb)
    pm = poly_mask([poly], x0, y0, w, h)
    hm = poly_mask(holes, x0, y0, w, h) > 0.5 if holes else np.zeros((h, w), bool)
    hm &= pm > 0.5
    if EDGES['legacy']:
        core = fig
    else:
        # 1) erode the figure mask: the outermost px of the drawing mix ink with paper (the white rim)
        core = erode(fig, EDGES['erodePx'])
        # 2) decontaminate: a rim pixel takes the colour of the DARKEST figure pixel within r px — the drawn ink line
        #    next to the edge (never the lighter cloth or metal further in, never the paper outside)
        r = EDGES['decontaminatePx']
        band = core & ~erode(core, r)
        if band.any():
            L = rgb_to_lab(rgb)[..., 0]
            L = np.where(core, L, 1e9)
            best_l = np.full(L.shape, 1e9)
            best = rgb.copy()
            for dy in range(-r, r + 1):
                for dx in range(-r, r + 1):
                    if dx * dx + dy * dy > r * r:
                        continue
                    sl = np.roll(np.roll(L, dy, 0), dx, 1)
                    sc = np.roll(np.roll(rgb, dy, 0), dx, 1)
                    take = sl < best_l
                    best_l = np.where(take, sl, best_l)
                    best = np.where(take[..., None], sc, best)
            rgb = np.where(band[..., None], best, rgb).astype(np.uint8)
    soft = np.asarray(Image.fromarray((core * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5 if not EDGES['legacy'] else 0.6)), dtype=np.float64) / 255.0
    alpha = pm * np.where(hm, 1.0, soft)
    inpainted = 0
    if hm.any():
        rgb, _ = inpaint(rgb, (core & (pm > 0.5)), hm)
        inpainted = int(hm.sum())
    rgba = np.dstack([rgb, (alpha * 255).clip(0, 255).astype(np.uint8)])
    if flip:
        rgba = rgba[:, ::-1]
    return rgba, (x0, y0, x1, y1), inpainted


def edge_check(pieces, upp, dwarf_px, ref_height=1.294):
    """Rest-pose composite at a dwarf height of dwarf_px: cards minified (box filter ~ mip level), alpha-tested at 0.5,
    rgb used as stored (like the stand's shader), over a dark cave background. Counts bright pixels (L* > 85) in the
    2 px band inside the silhouette edge."""
    ppu = dwarf_px / ref_height
    k = upp * ppu
    cw, ch = int(1.4 * ppu) + 8, int(1.75 * ppu) + 8
    rgb = np.zeros((ch, cw, 3), np.float64)
    rgb[:] = (52, 46, 40)
    sil = np.zeros((ch, cw), bool)
    ox, oy = cw * 0.55, ch - 0.05 * ppu
    for q in sorted(pieces, key=lambda r: (r['layer'], r['order'])):
        if q.get('alt'):
            continue
        im = Image.fromarray(q['img'], 'RGBA')
        kk = k * q['scale'] / upp
        w, h = max(1, round(im.width * kk)), max(1, round(im.height * kk))
        a = np.asarray(im.resize((w, h), Image.BOX), dtype=np.float64)
        px = int(round(ox + q['anchor'][0] * ppu))
        py = int(round(oy - q['anchor'][1] * ppu))
        x0, y0 = max(0, px), max(0, py)
        x1, y1 = min(cw, px + w), min(ch, py + h)
        if x1 <= x0 or y1 <= y0:
            continue
        sub = a[y0 - py:y1 - py, x0 - px:x1 - px]
        m = sub[..., 3] >= 127.5
        region = rgb[y0:y1, x0:x1]
        region[m] = sub[..., :3][m]
        sil[y0:y1, x0:x1] |= m
    band = sil & ~erode(sil, 2)
    ring = sil & ~erode(sil, 1)
    lab = rgb_to_lab(rgb.clip(0, 255).astype(np.uint8))
    L = lab[..., 0]
    C = np.hypot(lab[..., 1], lab[..., 2])
    bright = int((band & (L > 85)).sum())
    paper = int((band & (L > 65) & (C < 22)).sum())  # light unsaturated pixels in the 2 px band (also helmet metal)
    rim = int((ring & (L > 50)).sum())  # outermost 1 px ring lighter than the ink: the owner's "white outline"
    Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).save(f'/tmp/underhearth-dwarf/art/edge_{dwarf_px}{"_legacy" if EDGES["legacy"] else ""}.png') if os.path.isdir('/tmp/underhearth-dwarf/art') else None
    return {'bandPx': int(band.sum()), 'brightPx': bright, 'brightShare': round(bright / max(1, int(band.sum())), 4), 'paperRimPx': paper, 'ringPx': int(ring.sum()), 'lightRingPx': rim, 'lightRingShare': round(rim / max(1, int(ring.sum())), 4)}


def main():
    args = sys.argv[1:]
    parts_path = os.path.join(ROOT, 'scripts', 'art-parts-gornik.json')
    out = os.path.join(ART, 'derived', 'gornik')
    copy = '/tmp/underhearth-dwarf/art/gornik'
    i = 0
    while i < len(args):
        if args[i] == '--out':
            out = args[i + 1]
            i += 2
        elif args[i] == '--copy':
            copy = args[i + 1]
            i += 2
        elif args[i] == '--legacy-edges':
            EDGES['legacy'] = True
            i += 1
        else:
            parts_path = args[i]
            i += 1
    spec = json.load(open(parts_path))
    for k, v in spec.get('edges', {}).items():
        if k in EDGES and not EDGES['legacy']:
            EDGES[k] = v
    card_img = Image.open(os.path.join(ART, spec['source'])).convert('RGB')
    card = np.asarray(card_img)
    gy, ty, rx = spec['groundY'], spec['helmetTopY'], spec['rootX']
    upp = spec['heightModel'] / (gy - ty)  # model units per source pixel (figure scale)
    os.makedirs(out, exist_ok=True)

    def model_xy(x, y):  # source px -> rest model space (mirrored: the drawing faces -x)
        return [(rx - x) * upp, (gy - y) * upp]

    joints_drawn = []
    for b in BONES:
        x, y, z = spec['joints'][b]
        X, Y = model_xy(x, y)
        joints_drawn.append([round(X, 5), round(Y, 5), float(z)])

    pieces = []  # dicts with image + metadata
    by_name = {}
    notes = []
    for p in spec['parts']:
        if p.get('source') == 'pickDetail':
            pd = spec['pickDetail']
            img, box, _ = cut(card, pd['poly'], flip=False)
            ys = [q[1] for q in pd['poly']]
            factor = pd['lengthAtFigureScalePx'] / (max(ys) - min(ys))
            im = Image.fromarray(img, 'RGBA')
            im = im.resize((round(im.width * factor), round(im.height * factor)), Image.LANCZOS)
            img = np.asarray(im)
            gx, gyy = pd['gripSrc']
            pivot = [(gx - box[0]) * factor, (gyy - box[1]) * factor]
            tool_origin = joints_drawn[BONES.index(p['bone'])]
            anchor = [tool_origin[0] - pivot[0] * upp, tool_origin[1] + pivot[1] * upp]
            u = upp * factor
            tool = {
                'kind': 'pick',
                'length': round((max(ys) - min(ys)) * u, 4),
                'head': round((gyy - pd['headSrc'][1]) * u, 4),
                'gripL': round(0.34 * (gyy - pd['headSrc'][1]) * u, 4),
                'strike': [round((pd['strikeSrc'][0] - gx) * u, 4), round((gyy - pd['strikeSrc'][1]) * u, 4), 0],
            }
            # the image is already resampled to the figure scale: one atlas px = upp model units
            piece = dict(name=p['name'], bone=p['bone'], layer=p['layer'], order=p['order'], img=img, pivot=pivot,
                         anchor=anchor, scale=upp, ident=p.get('ident'), tool=tool,
                         note=f'from KILOF (DETAL), upscaled x{factor:.2f} to the PRZOD pick length')
            notes.append(piece['note'])
        elif p.get('source') == 'gripFront':
            gf = spec['gripFront']
            src = np.asarray(Image.open(os.path.join(ART, gf['file'])).convert('RGB'))
            img, box, _ = cut(src, gf['poly'])
            fx, fy = gf['fistSrc']
            fist_px = [box[2] - fx, fy - box[1]]  # mirrored image
            tool = joints_drawn[BONES.index('TOOL_R')]
            hand = joints_drawn[BONES.index(p['bone'])]
            anchor = [tool[0] - fist_px[0] * upp, tool[1] + fist_px[1] * upp]
            pivot = [(hand[0] - anchor[0]) / upp, (anchor[1] - hand[1]) / upp]
            piece = dict(name=p['name'], bone=p['bone'], layer=p['layer'], order=p['order'], img=img, pivot=pivot,
                         anchor=anchor, scale=upp, note=p.get('note'))
            notes.append(f"{p['name']}: {p.get('note')}")
        elif 'compose' in p:
            continue
        elif 'copyOf' in p:
            continue
        else:
            img, box, inp = cut(card, p['poly'], p.get('holes', ()))
            jx, jy, _ = spec['joints'][p['bone']]
            pivot = [box[2] - jx, jy - box[1]]  # mirrored image: u runs toward -x of the source
            anchor = model_xy(box[2], box[1])
            piece = dict(name=p['name'], bone=p['bone'], layer=p['layer'], order=p['order'], img=img, pivot=pivot,
                         anchor=anchor, scale=upp, ident=p.get('ident'), flow=p.get('flow'), ink=p.get('ink'),
                         inpaintedPx=inp, alt=p.get('alt'))
            if inp:
                notes.append(f"{p['name']}: {inp} px inpainted (covered by another part in the drawing)")
        pieces.append(piece)
        by_name[piece['name']] = piece
    # thigh composed from the drawing: the skirt hem strip over the top of the shin (hidden in the drawing)
    for p in spec['parts']:
        if 'compose' not in p:
            continue
        c = p['compose']
        tw, th = c['size']

        def strip(rect):
            x0, y0, x1, y1 = rect
            im, _, _ = cut(card, [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], margin=0)
            return Image.fromarray(im, 'RGBA')

        top = strip(c['top']['src'])
        bot = strip(c['bottom']['src'])
        ht = round(th * 0.45)
        hb = th - ht + c['overlap']
        canvas = Image.new('RGBA', (tw, th + c['overlap']), (0, 0, 0, 0))
        canvas.alpha_composite(bot.resize((tw, hb), Image.LANCZOS), (0, th + c['overlap'] - hb))
        canvas.alpha_composite(top.resize((tw, ht + c['overlap']), Image.LANCZOS), (0, 0))
        jx, jy, _ = spec['joints'][p['bone']]
        hip = joints_drawn[BONES.index(p['bone'])]
        # the image's top edge sits 6 px above the hip joint, centred on it
        anchor = [hip[0] - (tw / 2) * upp, hip[1] + 6 * upp]
        pivot = [tw / 2, 6]
        piece = dict(name=p['name'], bone=p['bone'], layer=p['layer'], order=p['order'], img=np.asarray(canvas), pivot=pivot,
                     anchor=anchor, scale=upp, synthetic=p['synthetic'])
        notes.append(f"{p['name']}: {p['synthetic']}")
        pieces.append(piece)
        by_name[piece['name']] = piece
    # legacy synthetic thighs (old json): the shin stretched under the skirt
    for p in spec['parts']:
        if 'copyOf' not in p:
            continue
        src = by_name[p['copyOf']]
        x0, y0, x1, y1 = p['placeSrc']
        im = Image.fromarray(src['img'], 'RGBA').resize((x1 - x0, y1 - y0), Image.LANCZOS)
        jx, jy = p['pivotSrc']
        piece = dict(name=p['name'], bone=p['bone'], layer=p['layer'], order=p['order'], img=np.asarray(im),
                     pivot=[x1 - jx, jy - y0], anchor=model_xy(x1, y0), scale=upp, synthetic=p['synthetic'])
        notes.append(f"{p['name']}: synthetic ({p['synthetic']})")
        pieces.append(piece)
        by_name[piece['name']] = piece
    # ink outline around the limb cards (they cross the torso in most poses)
    for p in spec['parts']:
        q = by_name.get(p['name'])
        if q is None or not p.get('outlinePx'):
            continue
        img, pad = add_outline(q['img'], p['outlinePx'])
        q['img'] = img
        q['pivot'] = [q['pivot'][0] + pad, q['pivot'][1] + pad]
        q['anchor'] = [q['anchor'][0] - pad * q['scale'], q['anchor'][1] + pad * q['scale']]
    # far limbs: copies on the left bones, layer -1, darker by darkenL in CIE L*
    far = spec['far']
    for near, name in far['map'].items():
        src = by_name[near]
        img = darken_l(src['img'], far['darkenL']) if 'darkenL' in far else src['img'].copy()
        if 'darkenL' not in far:
            img[..., :3] = (img[..., :3].astype(np.float64) * far['darken']).astype(np.uint8)
        dx = -far['shiftSrc'][0] * upp
        piece = dict(name=name, bone=far['bones'][near], layer=-1, order=src['order'], img=img, pivot=src['pivot'],
                     anchor=[src['anchor'][0] + dx, src['anchor'][1]], scale=src['scale'], copyOf=near)
        pieces.append(piece)
    notes.append(f"far arm and leg: copies of the near ones darkened by {far.get('darkenL', 'x' + str(far.get('darken')))} L* (layer -1)")

    # ---------------------------------------------------------------- atlas (shelf packing, 4 px padding, colour bleed)
    pad = 4
    W = 512
    order = sorted(pieces, key=lambda q: -q['img'].shape[0])
    x = y = shelf = 0
    for q in order:
        h, w = q['img'].shape[:2]
        if x + w + pad > W:
            x = 0
            y += shelf + pad
            shelf = 0
        q['rect'] = [x + pad, y + pad, w, h]
        x += w + pad
        shelf = max(shelf, h + pad)
    H = 1 << math.ceil(math.log2(y + shelf + pad))
    atlas = np.zeros((H, W, 4), np.uint8)
    for q in pieces:
        x0, y0, w, h = q['rect']
        atlas[y0:y0 + h, x0:x0 + w] = q['img']
    atlas = bleed(atlas, EDGES['bleedPx'] if not EDGES['legacy'] else 6)
    if not EDGES['legacy'] and EDGES['alpha'] == 'premultiplied':
        a = atlas[..., 3:4].astype(np.float64) / 255.0
        rgb = atlas[..., :3].astype(np.float64)
        # premultiply where there is coverage; the bled edge colour stays under alpha 0 (alpha-tested sampling, mipmaps)
        atlas[..., :3] = np.where(a > 0, rgb * a, rgb).clip(0, 255).astype(np.uint8)
    Image.fromarray(atlas, 'RGBA').save(os.path.join(out, 'atlas.png'))

    # ---------------------------------------------------------------- manifest
    lamp = model_xy(*spec['lampFlame'])
    manifest = {
        'format': 'underhearth-art-cutout/1',
        'comment': 'Derived from the owner\'s local card (git-ignored). Never commit this file or the atlas.',
        'source': {'file': spec['source'], 'view': spec['view'], 'mirrored': True},
        'atlas': {'file': 'atlas.png', 'width': W, 'height': H,
                  'alpha': 'straight' if EDGES['legacy'] else EDGES['alpha'],
                  'colourBleed': True, 'bleedPx': EDGES['bleedPx'],
                  'edges': {k: v for k, v in EDGES.items() if k != 'inkRGB'}},
        'units': {'modelPerPx': upp, 'heightModel': spec['heightModel'], 'note': 'model units per source px of the figure (contract v2 model units)'},
        'bones': BONES,
        'rest': {'drawn': joints_drawn, 'reference': [[round(v, 5) for v in jj] for jj in reference_joints(PRESET_A)],
                 'note': 'drawn = joints measured on the drawing (art variant exception); reference = referenceJoints(A)'},
        'lamp': {'bone': 'HEAD', 'offset': [round(lamp[0], 4), round(lamp[1], 4), 0], 'radius': 2},
        'layers': {'-1': 'far side (z -0.25)', '0': 'body', '1': 'near side (z +0.25)'},
        'parts': [],
        'notes': notes,
    }
    for q in sorted(pieces, key=lambda r: (r['layer'], r['order'])):
        h, w = q['img'].shape[:2]
        s = q['scale']
        entry = {
            'name': q['name'],
            'bone': q['bone'],
            'boneId': BONES.index(q['bone']),
            'layer': q['layer'],
            'order': q['order'],
            'rect': q['rect'],
            'pivotPx': [round(q['pivot'][0], 2), round(q['pivot'][1], 2)],
            'anchorModel': [round(q['anchor'][0], 5), round(q['anchor'][1], 5)],
            'sizeModel': [round(w * s, 5), round(h * s, 5)],
            'modelPerPx': s,
        }
        for k in ('ident', 'flow', 'ink', 'tool', 'synthetic', 'copyOf', 'inpaintedPx', 'note', 'alt'):
            if q.get(k) is not None:
                entry[k] = q[k]
        manifest['parts'].append(entry)
    json.dump(manifest, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)

    # ---------------------------------------------------------------- previews: overlay, assembled rest pose, exploded
    ov = card_img.crop((420, 120, 670, 560)).convert('RGB')
    d = ImageDraw.Draw(ov)
    for p in spec['parts']:
        if 'poly' in p:
            d.polygon([(xx - 420, yy - 120) for xx, yy in p['poly']], outline=(255, 0, 80))
    for b in BONES:
        xx, yy, _ = spec['joints'][b]
        d.ellipse([xx - 420 - 2, yy - 120 - 2, xx - 420 + 2, yy - 120 + 2], fill=(0, 90, 255))
    ov.resize((ov.width * 2, ov.height * 2), Image.NEAREST).save(os.path.join(out, 'overlay.png'))
    ppu = 1 / upp
    cw, ch = int(1.4 * ppu), int(1.75 * ppu)
    canvas = Image.new('RGBA', (cw, ch), (236, 230, 218, 255))
    ox, oy = cw * 0.55, ch - 0.05 * ppu
    for q in sorted(pieces, key=lambda r: (r['layer'], r['order'])):
        if q.get('alt'):
            continue
        im = Image.fromarray(q['img'], 'RGBA')
        k = q['scale'] / upp
        if abs(k - 1) > 1e-6:
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        px = ox + q['anchor'][0] * ppu
        py = oy - q['anchor'][1] * ppu
        canvas.alpha_composite(im, (int(round(px)), int(round(py))))
    canvas.save(os.path.join(out, 'assembled.png'))
    ex = Image.new('RGBA', (W, H), (236, 230, 218, 255))
    ex.alpha_composite(Image.fromarray(atlas, 'RGBA'))
    ex.save(os.path.join(out, 'exploded.png'))
    manifest['edgeCheck'] = {str(px): edge_check(pieces, upp, px) for px in (218, 95)}
    json.dump(manifest, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
    if copy:
        os.makedirs(copy, exist_ok=True)
        for f in ('atlas.png', 'manifest.json', 'overlay.png', 'assembled.png', 'exploded.png'):
            shutil.copy(os.path.join(out, f), os.path.join(copy, f))
    print(json.dumps({'out': out, 'copy': copy, 'parts': len(pieces), 'atlas': [W, H], 'modelPerPx': upp, 'edgeCheck': manifest['edgeCheck'], 'notes': notes}, indent=1))


if __name__ == '__main__':
    main()
