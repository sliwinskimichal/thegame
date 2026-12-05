# Prompt catalogue generator: shared style blocks, templates and the entry model.
# Output: docs/art/prompts/KATALOG.md + G*-*.md (Polish docs, English prompts).

BG = {
    'm': ('solid flat magenta', '#FF00FF'),
    'g': ('solid flat pure green', '#00FF00'),
}

STYLE = (
    "STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. "
    "Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines "
    "for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; "
    "earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic "
    "mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). "
    "Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.\n"
    "REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design "
    "exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text."
)

DWARF = (
    "DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; "
    "short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) "
    "and big heavy boots; large expressive nose; heavy brows."
)

TECH_END = ("High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, "
            "no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.")


def rules_parts(bg='m'):
    n, h = BG[bg]
    return (
        "SHEET RULES (2D cut-out animation part sheet, puppet rig parts):\n"
        f"- Background: {n} {h} filling the whole image, perfectly flat (no paper, no texture, no vignette, no shadow, no glow on it).\n"
        "- NO white borders, NO paper-doll tabs, NO sticker outline, NO cut lines, NO drop shadows.\n"
        "- Every part drawn SEPARATELY with generous empty background between parts; parts never touch or overlap.\n"
        "- SIDE VIEW (profile) facing RIGHT unless a part says otherwise; all parts at the SAME SCALE as each other and as the attached reference.\n"
        "- Each part COMPLETE, including areas normally hidden behind other parts (under the beard, under the arm, under the belt, behind the shield).\n"
        "- Joint ends extend past the joint with a ROUNDED OVERLAP CAP (about 10% of the part length) so the part can rotate without gaps; "
        "upper arm and forearm are ALWAYS separate parts with a rounded cap at the elbow; thigh and shin separate with a rounded cap at the knee.\n"
        "- Flat, even, neutral lighting: no cast shadows, no rim light, no coloured light; shading only with black ink lines and slight inner tone.\n"
        "- Flames and glowing things are drawn as solid shapes without halo or glow (the game adds the glow).\n"
        f"- {TECH_END}"
    )


def rules_identity(bg='m'):
    n, h = BG[bg]
    return (
        "SHEET RULES (character identity sheet, the master reference for all later sheets):\n"
        f"- Background: {n} {h}, perfectly flat; no paper, no white borders, no tabs.\n"
        "- Show the SAME character four times, side by side with generous space, no overlaps: (1) full body SIDE VIEW facing RIGHT, "
        "standing relaxed, arms slightly away from the body; (2) full body FRONT view; (3) full body BACK view; (4) head-and-shoulders "
        "bust in 3/4 view turned to the right. Figures 1-3 at exactly the same scale, feet on one invisible ground line.\n"
        "- Flat, even, neutral lighting: no cast shadows, no rim light, no glow on the background.\n"
        f"- {TECH_END}"
    )


def rules_icons(n, cols, rows, bg='m'):
    nm, h = BG[bg]
    return (
        "SHEET RULES (inventory icons):\n"
        f"- Exactly {n} separate objects arranged in a {cols} x {rows} grid of equal invisible square cells (no frames, no cell borders, no dividing lines); "
        "each object centred in its own cell, filling about 75% of the cell, with clear empty margin around it.\n"
        f"- Background: {nm} {h}, perfectly flat.\n"
        "- Every object in a clear readable view (3/4 view from slightly above; long tools and weapons placed diagonally, handle lower-left, head upper-right); "
        "chunky readable silhouette that still reads at 64 px; one dominant colour per object; thick closed ink outline.\n"
        "- Soft painted shading inside the ink, light from the upper left; no cast shadow and no glow on the background.\n"
        "- Order of the objects: left to right, top to bottom, exactly as listed.\n"
        f"- {TECH_END}"
    )


def rules_portrait(n, cols, rows, bg='m'):
    nm, h = BG[bg]
    return (
        "SHEET RULES (dialogue portraits):\n"
        f"- {n} head-and-shoulders portraits of the SAME character in a {cols} x {rows} grid, all the same size and framing "
        "(from the top of the headgear to mid-chest), 3/4 view turned to the RIGHT, eye level, generous space between them.\n"
        "- Only the facial expression and a slight head tilt change; clothing, headgear, hair, beard, scars and colours stay IDENTICAL.\n"
        f"- Background: {nm} {h}, perfectly flat; no frames, no borders, no vignette.\n"
        "- Gentle illustrated light from the upper left, soft warm lamp tone on the face; no rim light, no glow on the background.\n"
        f"- {TECH_END}"
    )


def rules_building(bg='m'):
    nm, h = BG[bg]
    return (
        "SHEET RULES (building / prop elevation for a 2.5D side-view colony):\n"
        "- Orthographic FRONT ELEVATION as seen in a cut-away cross-section of a mountain colony (no perspective, no isometric view), "
        "standing on one flat invisible ground line; the object fills most of the image width.\n"
        f"- Background: {nm} {h}, perfectly flat (no rock wall behind it, no floor, no paper).\n"
        "- Moving or animated pieces (fire, smoke puffs, wheels, levers, doors, bellows, steam) drawn AGAIN SEPARATELY on the right side "
        "of the sheet so they can be animated; flames as solid shapes without glow.\n"
        "- Scale hint: a dwarf is 1.3 m tall; 1 tile = 1 m.\n"
        "- Flat, even lighting, no cast shadows on the background.\n"
        f"- {TECH_END}"
    )


def rules_ui(n, cols, rows, bg='m'):
    nm, h = BG[bg]
    return (
        "SHEET RULES (game interface symbols):\n"
        f"- Exactly {n} separate symbols in a {cols} x {rows} grid of equal invisible square cells, each centred, filling about 70% of the cell.\n"
        f"- Background: {nm} {h}, perfectly flat.\n"
        "- Each symbol: a simple, bold, instantly readable pictogram drawn in the same hand-inked style (thick closed ink outline, "
        "two or three flat muted colours, one warm accent), front view, readable at 32 px; no tiny details.\n"
        f"- {TECH_END}"
    )


def rules_scene(ratio='16:9'):
    return (
        "SHEET RULES (full illustration):\n"
        f"- A finished illustration, aspect ratio {ratio}, painted to the edges (no magenta background here).\n"
        "- Composition readable as a cross-section side view of the mountain where it fits; warm lamp light against cold dark rock, "
        "deep values (slightly darker than a typical storybook), strong silhouettes.\n"
        f"- {TECH_END}"
    )


def numbered(parts):
    return "\n".join(f"{i}. {p}" for i, p in enumerate(parts, 1))


class Entry:
    def __init__(self, id, title, fmt, n, prio, prompt, attach=None, notes=None, decision=False, ref=False):
        self.id, self.title, self.fmt, self.n, self.prio = id, title, fmt, n, prio
        self.prompt, self.attach, self.notes = prompt, attach, notes
        self.decision, self.ref = decision, ref
        self.file = None
        self.section = None


def part_sheet(subject, parts, bg='m', dwarf=True, extra=None):
    out = [STYLE]
    if dwarf:
        out.append(DWARF)
    out.append("SUBJECT: " + subject)
    if extra:
        out.append(extra)
    out.append(rules_parts(bg))
    out.append("PARTS (each drawn separately):\n" + numbered(parts))
    return "\n\n".join(out)


def identity_sheet(subject, bg='m', dwarf=True, extra=None):
    out = [STYLE]
    if dwarf:
        out.append(DWARF)
    out.append("SUBJECT: " + subject)
    if extra:
        out.append(extra)
    out.append(rules_identity(bg))
    return "\n\n".join(out)


def grid_for(n):
    table = {4: (2, 2), 6: (3, 2), 8: (4, 2), 9: (3, 3), 10: (5, 2), 12: (4, 3)}
    return table[n]


def icon_sheet(items, bg='m', note=None):
    n = len(items)
    cols, rows = grid_for(n)
    out = [STYLE, rules_icons(n, cols, rows, bg)]
    if note:
        out.append(note)
    out.append("OBJECTS (in this order):\n" + numbered(items))
    return "\n\n".join(out)


def portrait_sheet(subject, expressions, bg='m', dwarf=True):
    n = len(expressions)
    cols, rows = grid_for(n)
    out = [STYLE]
    if dwarf:
        out.append(DWARF)
    out.append("SUBJECT: " + subject)
    out.append(rules_portrait(n, cols, rows, bg))
    out.append("EXPRESSIONS (left to right, top to bottom):\n" + numbered(expressions))
    return "\n\n".join(out)


def building_sheet(subject, pieces=None, bg='m'):
    out = [STYLE, "SUBJECT: " + subject, rules_building(bg)]
    if pieces:
        out.append("SEPARATE ANIMATION PIECES (drawn on the right side):\n" + numbered(pieces))
    return "\n\n".join(out)


def ui_sheet(symbols, bg='m', note=None):
    n = len(symbols)
    cols, rows = grid_for(n)
    out = [STYLE, rules_ui(n, cols, rows, bg)]
    if note:
        out.append(note)
    out.append("SYMBOLS (in this order):\n" + numbered(symbols))
    return "\n\n".join(out)


def scene(subject, ratio='16:9'):
    return "\n\n".join([STYLE, "SUBJECT: " + subject, rules_scene(ratio)])


# ---------------------------------------------------------------- standard dwarf part lists
def body_a(head, headgear, beard, torso, lower_f, lower_b, sleeve_up, sleeve_fore, extra=()):
    parts = [
        f"head in profile WITHOUT beard and WITHOUT headgear: {head}; whole skull and ear visible, rounded neck cap at the bottom",
        f"headgear alone, profile, with its inner back edge visible so it fits on part 1: {headgear}",
    ]
    if beard:
        parts.append(f"beard alone with moustache, complete (also the part normally pressed against the chest): {beard}")
    parts += [
        f"torso WITHOUT head, WITHOUT beard and WITHOUT arms, full chest visible, rounded neck stub and rounded shoulder sockets: {torso}",
        "hips / seat of the trousers just below the belt, rounded top cap",
        f"front flap of the lower garment alone, hanging straight down: {lower_f}",
        f"back flap of the lower garment alone, hanging straight down: {lower_b}",
        f"upper arm (near side) with sleeve, rounded caps at shoulder and elbow: {sleeve_up}",
        f"forearm (near side) with sleeve and cuff, rounded cap at the elbow, rounded wrist end: {sleeve_fore}",
    ]
    return parts + list(extra)


def body_b(hands, legs, boot, extra=()):
    parts = [
        f"hand open, side view, fingers slightly spread, rounded wrist cap: {hands}",
        f"hand gripping a round handle: closed fist seen from the side with an EMPTY round hole through it for a tool shaft: {hands}",
        f"hand relaxed, loosely closed: {hands}",
        f"thigh with trousers, rounded caps at hip and knee: {legs}",
        f"shin with trousers and boot top, rounded cap at the knee: {legs}",
        f"boot alone, profile facing right: {boot}",
    ]
    return parts + list(extra)


def outfit_parts(torso, lower_f, lower_b, sleeve_up, sleeve_fore, legs, boot, extra=()):
    return [
        f"torso WITHOUT head and WITHOUT arms, full chest visible, rounded neck stub and rounded shoulder sockets: {torso}",
        "hips / seat of the trousers just below the belt, rounded top cap",
        f"front flap of the lower garment alone, hanging straight: {lower_f}",
        f"back flap of the lower garment alone, hanging straight: {lower_b}",
        f"upper arm (near side), rounded caps at shoulder and elbow: {sleeve_up}",
        f"forearm (near side) with cuff, rounded cap at the elbow, rounded wrist end (no hand): {sleeve_fore}",
        f"thigh, rounded caps at hip and knee: {legs}",
        f"shin with boot top, rounded cap at the knee: {legs}",
        f"boot alone, profile facing right: {boot}",
    ] + list(extra)


# ---------------------------------------------------------------- creatures
def quad_parts(head, jaw, neck, rear, tail, fl_up, fl_low, hl_up, hl_low, extra=()):
    return [
        f"head with upper jaw and ears, mouth closed line, rounded neck cap: {head}",
        f"lower jaw alone (so the mouth can open), rounded hinge cap: {jaw}",
        f"front body: neck, chest and shoulders without legs, rounded caps: {neck}",
        f"rear body: belly, hips and haunches without legs, rounded cap where it overlaps the front body: {rear}",
        f"tail alone, rounded root cap: {tail}",
        f"front leg upper part (near side), rounded caps at shoulder and elbow: {fl_up}",
        f"front leg lower part with paw (near side), rounded cap at the elbow: {fl_low}",
        f"hind leg thigh (near side), rounded caps at hip and hock: {hl_up}",
        f"hind leg lower part with paw (near side), rounded cap at the hock: {hl_low}",
    ] + list(extra)


def creature_identity(subject, poses, bg='m'):
    nm, h = BG[bg]
    return "\n\n".join([
        STYLE,
        "SUBJECT: " + subject,
        "SHEET RULES (creature reference sheet, the master reference for its part sheet):\n"
        f"- Background: {nm} {h}, perfectly flat; no paper, no tabs, no borders.\n"
        "- The SAME creature shown in these poses, side by side, all SIDE VIEW facing RIGHT unless stated, same scale, a small "
        "standing dwarf silhouette (1.3 m, plain dark ink fill) at the far left for scale, generous space, no overlaps:\n"
        + numbered(poses) + "\n"
        "- Flat, even lighting; no cast shadows, no glow on the background.\n"
        f"- {TECH_END}",
    ])
