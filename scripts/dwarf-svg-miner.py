#!/usr/bin/env python3
""""Drawing by code" column of the dwarf pipeline tournament (team lead, F3-1): one pose of the miner as SVG written
entirely by code (paths, seeded strokes, SVG filters) — the quality ceiling of hand-coded vector art, shown next to the
procedural 3D finalist and the illustrated cut-out made from the owner's character sheet.

Usage: python3 scripts/dwarf-svg-miner.py <out.svg> [seed]
Style (owner's detail-level brief, docs/team/dwarf-team/BRIEFS-R2.md R2.1): thick uneven ink outline of varying width,
inner ink lines on every part boundary, flat colour in two tones with soft mottling, hatching in the shade tone, beard
and plume as bundles of ink strokes along the hair, face with ink eye, brow and a big nose. Profile facing right.
"""
import math
import random
import sys

INK = '#201812'
C = {
    'metal': ('#7d776c', '#57524b'), 'tunic': ('#77705a', '#555040'), 'beard': ('#64492f', '#45321f'),
    'skin': ('#c99677', '#9c6c55'), 'nose': ('#c9765d', '#a0573f'), 'wood': ('#7c5835', '#5a3e25'),
    'iron': ('#5a5652', '#3c3936'), 'leather': ('#5f4433', '#43301f'), 'boot': ('#4d3c2d', '#36291e'),
    'shield': ('#6c3c25', '#4c2817'), 'brass': ('#93783f', '#6a5328'), 'glove': ('#6a5a48', '#4c4032'),
    'trouser': ('#4a4036', '#352d25'),
}

rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
defs, body = [], []
clip_id = [0]


def shape(d, key, w=4.0, shade=None, hatch=0.0, ink=INK):
    """Filled part with a shade region (clipped), optional hatching and an ink outline of width w."""
    base, dark = C[key]
    clip_id[0] += 1
    cid = f'c{clip_id[0]}'
    defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    body.append(f'<path d="{d}" fill="{base}" filter="url(#mottle)"/>')
    if shade:
        body.append(f'<g clip-path="url(#{cid})"><path d="{shade}" fill="{dark}" filter="url(#mottle)"/>')
        if hatch > 0:
            lines = []
            for k in range(-40, 60):
                x = k * 6.0
                lines.append(f'M{x} 0 L{x + 260} 520')
            body.append(f'<g clip-path="url(#{cid}s)"><path d="{" ".join(lines)}" stroke="{ink}" stroke-width="{hatch}" opacity="0.55"/></g>')
            defs.append(f'<clipPath id="{cid}s"><path d="{shade}"/></clipPath>')
        body.append('</g>')
    body.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round" filter="url(#wobble)"/>')


def line(d, w=1.6, ink=INK, op=1.0):
    body.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" opacity="{op}" filter="url(#wobble)"/>')


def strokes(x0, y0, x1, y1, n, length, angle, curl, w, color, spread=1.0):
    """Bundle of hair strokes: start points in a box, direction angle (deg, 90 = down), slight curl."""
    out = []
    for _ in range(n):
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        a = math.radians(angle + rng.uniform(-12, 12) * spread)
        L = length * rng.uniform(0.6, 1.2)
        cx = x + math.cos(a) * L * 0.5 + curl * rng.uniform(-1, 1)
        cy = y + math.sin(a) * L * 0.5
        ex = x + math.cos(a) * L + curl * rng.uniform(-1.5, 1.5)
        ey = y + math.sin(a) * L
        out.append(f'M{x:.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}')
    body.append(f'<path d="{" ".join(out)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" filter="url(#wobble)"/>')


def rivets(pts, r=2.6):
    for x, y in pts:
        body.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8f897e" stroke="{INK}" stroke-width="1.4"/>')


# ------------------------------------------------------------------ back to front
# back shield ("tylnik") hung on the back
shape('M118 232 C60 240 46 330 62 392 C78 452 150 452 166 392 C178 330 170 240 118 232 Z', 'shield', 4.5,
      shade='M60 240 L118 240 L118 460 L40 460 Z', hatch=1.0)
line('M86 250 L80 440 M116 236 L116 448 M146 248 L150 436', 1.4, op=0.8)  # planks
shape('M68 330 C100 322 140 322 172 330 L172 346 C140 338 100 338 66 346 Z', 'iron', 2.2)
shape('M108 240 L126 240 L128 446 L106 446 Z', 'iron', 2.2)
rivets([(78, 338), (160, 338), (117, 262), (117, 420)])

# far leg and boot (behind)
shape('M176 430 L202 430 L204 462 L178 462 Z', 'trouser', 3, shade='M176 430 L190 430 L190 462 L176 462 Z')
shape('M170 458 C168 447 206 446 210 456 L226 470 C240 478 244 492 238 500 L166 500 C160 488 164 470 170 458 Z', 'boot', 4,
      shade='M160 486 L246 486 L246 504 L160 504 Z', hatch=0.9)

# tunic (body) with a torn hem
tunic = ('M152 252 C128 300 126 378 136 440 L148 430 L158 446 L170 432 L182 448 L196 434 L208 450 L222 436 L234 448 '
         'L246 434 L258 446 L266 430 C274 378 270 300 252 256 C232 238 172 238 152 252 Z')
shape(tunic, 'tunic', 4.5, shade='M120 240 L178 240 C170 300 168 380 176 460 L120 460 Z', hatch=1.0)
line('M168 300 C166 340 168 380 172 420 M240 300 C246 330 248 370 244 410', 1.3, op=0.7)  # folds
line('M150 262 L162 274 L156 286 M246 268 L236 282', 1.2)  # seams / tear marks
shape('M196 352 L222 350 L224 374 L198 376 Z', 'leather', 1.8)  # patch
line('M199 356 L220 354 M199 371 L221 369', 0.9, op=0.8)  # patch stitches

# near leg and boot
shape('M212 430 L242 430 L244 462 L214 462 Z', 'trouser', 3, shade='M212 430 L224 430 L224 462 L212 462 Z')
boot = 'M206 457 C204 444 246 443 251 455 L270 470 C287 478 292 493 284 501 L202 501 C196 490 199 470 206 457 Z'
shape(boot, 'boot', 4.5, shade='M196 487 L296 487 L296 505 L196 505 Z', hatch=0.9)
line('M214 466 L250 464 M252 470 L262 476', 1.3)  # boot cuff and toe seam
rivets([(220, 496), (236, 496), (252, 496), (268, 496)], 1.8)

# belt with buckle and pouch
shape('M134 390 C170 400 232 400 268 390 L268 410 C232 420 170 420 134 410 Z', 'leather', 3.5)
shape('M248 392 L264 390 L264 412 L248 414 Z', 'brass', 2)
shape('M150 404 C148 420 152 436 166 436 C180 436 182 418 178 404 Z', 'leather', 2.5, shade='M140 420 L190 420 L190 440 L140 440 Z')

# head behind the beard: ear and skull under the helmet
shape('M206 206 C200 230 206 262 232 270 L280 266 C296 250 298 226 290 206 Z', 'skin', 3.5,
      shade='M196 200 L232 200 L232 280 L196 280 Z')
shape('M214 228 C204 226 202 246 214 250 C220 246 222 234 214 228 Z', 'skin', 2.5)  # ear
line('M212 234 C208 238 209 244 214 246', 1.1)

# face: eye with a heavy lid, brow, wrinkles, the big nose
body.append('<path d="M262 226 C268 220 280 220 284 228 C278 233 268 233 262 226 Z" fill="#efe6d4" stroke="#201812" stroke-width="2"/>')
body.append('<circle cx="275" cy="227" r="2.6" fill="#201812"/>')
line('M258 224 C268 214 282 214 290 222', 3.2)  # heavy lid
strokes(254, 208, 288, 214, 14, 10, 200, 2, 1.6, INK)  # brow hairs
line('M248 236 C252 240 256 240 260 238 M286 238 C290 244 290 250 288 254', 1.1, op=0.8)  # crow's feet, nasolabial
shape('M282 232 C306 226 318 248 306 262 C298 270 282 266 278 256 C274 248 276 238 282 232 Z', 'nose', 3.5,
      shade='M270 250 L320 250 L320 272 L270 272 Z')
line('M292 262 C296 264 300 263 302 260', 1.2)  # nostril

# beard: a mass with a ragged bottom, then bundles of strokes along the hair
beard = ('M232 246 C214 262 206 300 212 336 C216 362 226 384 238 392 L244 380 L250 396 L258 382 L266 398 L272 382 '
         'L280 392 C292 372 300 340 300 306 C300 284 296 266 290 258 C282 268 262 270 248 262 C242 258 236 252 232 246 Z')
shape(beard, 'beard', 4.2, shade='M200 240 L240 240 C236 300 238 350 250 400 L200 400 Z')
strokes(224, 262, 296, 300, 60, 46, 92, 5, 1.3, '#2c2016')
strokes(222, 300, 292, 350, 55, 40, 95, 6, 1.3, '#2c2016')
strokes(236, 270, 290, 330, 26, 34, 90, 4, 1.0, '#8a6a4a')  # highlight hairs
# moustache over the beard
shape('M262 262 C276 256 300 258 306 270 C298 282 280 280 270 276 C262 282 248 284 240 276 C246 268 254 264 262 262 Z',
      'beard', 3, shade='M236 270 L310 270 L310 290 L236 290 Z')
strokes(250, 264, 300, 272, 16, 12, 160, 2, 1.1, '#2c2016')

# helmet: dome, rim band with rivets, crown band, plume and the lamp on top
dome = 'M182 206 C178 150 238 128 270 134 C300 140 316 172 312 206 Z'
shape(dome, 'metal', 4.8, shade='M170 120 L222 120 C210 160 210 190 214 214 L170 214 Z', hatch=1.0)
shape('M176 200 C220 194 280 194 318 200 L318 216 C280 210 220 210 176 216 Z', 'metal', 3.5,
      shade='M170 208 L330 208 L330 220 L170 220 Z')
shape('M238 134 C240 160 242 182 244 200 L256 200 C254 180 252 158 250 134 Z', 'metal', 2.4)
rivets([(186, 208), (204, 206), (222, 205), (262, 205), (282, 206), (300, 207), (314, 208), (246, 148), (247, 170), (248, 188)])
line('M210 170 C216 160 224 152 234 146 M286 168 C292 176 296 186 298 196', 1.2, op=0.7)  # dents / wear
# plume ("kitka") at the back of the crown: a tied tuft of strokes
shape('M206 156 C200 150 200 142 208 140 L216 150 Z', 'leather', 2)
strokes(196, 132, 210, 148, 34, 46, 228, 9, 1.8, '#3d2c1e', spread=1.6)
strokes(198, 132, 210, 146, 14, 40, 232, 8, 1.2, '#7a5a3a', spread=1.4)
# lamp: brass base, cage, glass glow, flame, ring
shape('M246 116 L266 116 L268 132 L244 132 Z', 'brass', 2.6)
body.append('<rect x="247" y="84" width="18" height="32" rx="3" fill="#ffd98a" opacity="0.85"/>')
body.append('<path d="M256 112 C248 104 252 96 256 88 C260 96 264 104 256 112 Z" fill="#ff9a2a" stroke="#6a2a0e" stroke-width="1.2"/>')
body.append('<path d="M256 110 C253 105 254 100 256 96 C258 100 259 105 256 110 Z" fill="#fff0b0"/>')
shape('M244 80 L268 80 L268 86 L244 86 Z', 'brass', 2.2)
line('M246 86 L246 116 M256 86 L256 116 M266 86 L266 116', 1.6)
body.append(f'<circle cx="256" cy="72" r="7" fill="none" stroke="{INK}" stroke-width="3"/>')

# near arm (torn sleeve), glove on the pick handle
shape('M226 268 C246 266 262 288 270 314 L306 318 L306 344 L262 348 C248 332 234 306 222 286 Z', 'tunic', 3.6,
      shade='M216 300 L262 300 L262 350 L216 350 Z', hatch=0.9)
line('M296 318 L300 328 L294 336 L300 344', 1.3)  # torn cuff
line('M246 300 C252 310 256 320 258 330', 1.1, op=0.7)  # sleeve fold
# pick: handle (wood with grain) and the curved iron head
shape('M344 188 L355 188 L334 498 L322 498 Z', 'wood', 3.2, shade='M344 188 L348 188 L327 498 L322 498 Z')
line('M348 220 L345 270 M343 312 L340 352 M337 392 L335 432 M333 462 L332 486', 0.9, '#3a2614')  # grain
shape('M268 196 C300 166 360 164 404 194 C366 184 328 186 284 206 Z', 'iron', 3.6, shade='M262 192 L410 192 L410 210 L262 210 Z')
line('M282 200 C322 182 368 182 400 192', 1.2, '#a9a49c')  # bright edge of the blade
shape('M340 176 L360 176 L358 198 L340 198 Z', 'iron', 2.6)  # eye of the head with a wedge
line('M346 180 L350 194', 1.4)
glove = 'M312 316 C300 318 296 338 304 348 C314 358 338 354 344 342 C348 330 340 316 328 312 Z'
shape(glove, 'glove', 4, shade='M290 340 L350 340 L350 362 L290 362 Z')
line('M312 328 L342 324 M312 338 L342 334', 1.3)  # fingers over the handle

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 60 390 450" width="390" height="450">
<defs>
<filter id="wobble" x="-5%" y="-5%" width="110%" height="110%">
  <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/>
  <feDisplacementMap in="SourceGraphic" scale="2.2"/>
</filter>
<filter id="mottle" x="0" y="0" width="100%" height="100%">
  <!-- soft painterly mottling: a dark noise layer (alpha 0..~0.14) kept inside the shape, luminance only -->
  <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="3" seed="9" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.55 -0.16" result="d"/>
  <feComposite in="d" in2="SourceGraphic" operator="in" result="dm"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dm"/></feMerge>
</filter>
{"".join(defs)}
</defs>
{chr(10).join(body)}
</svg>'''
open(sys.argv[1], 'w').write(svg)
print(sys.argv[1], len(svg), 'bytes')
