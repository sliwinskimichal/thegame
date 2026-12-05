# G3 - companions and party (M6).
from common import *
from locks import LOCK

LOCK.update({
    'wilga': ("a Root-folk druid woman, 110 years old, TALL and slim for a dwarf (about 1.55 m, 3.8 heads tall, narrow shoulders), sun-tanned weathered skin, calm watchful "
              "green-brown eyes, freckles, no beard; long hair in many braids woven with thin roots and amber beads (#E0A030); clothes of moss-green wool (#4E5636) and "
              "soft bark-brown leather, a wooden amulet of intertwined roots with an amber drop; BAREFOOT with pale soles; a staff of pale wood topped with a forked deer "
              "antler, about 1.7 m, rising above her head"),
    'bolko': ("a small narrow-shouldered dwarf, 88 years old, the slimmest in the colony (about 1.2 m, shoulders clearly narrower than other dwarves), quick clever eyes, "
              "crooked grin, sharp nose, short scruffy ginger-brown beard; a felt cap pushed askew over one ear; patched grey wool jacket and trousers; the only bright "
              "accent: a long RED wool scarf (#B0302A); a leather document satchel worn across the body stuffed with papers and a lead seal stamp; a roll of lockpicks; soft quiet boots"),
    'mirosz': ("a massive, gentle dwarf scribe, 91 years old, the broadest and roundest build in the party (very wide shoulders), soft rounded shapes, kind short-sighted eyes, "
               "ink-stained fingers, bald head, long brown beard tied into a neat knot; a faded grey robe of the stone-singers' choir with a lighter patch of cloth on the chest "
               "where an embroidered badge was torn off; deep blue ink stains (#2A3A6A); belt with a pen case; two hatchets crossed on his back - one with a quill-shaped carving "
               "on the haft, one with an inkpot-shaped pommel"),
    'iskra': ("a gnome inventor woman, 62 years old, about 0.95 m tall (a gnome, not a dwarf: thin limbs, long many-jointed fingers, big ears), wiry and quick, frizzy "
              "copper-red hair tied up with wire, sharp freckled nose; goggles with FIVE swing-out round lenses on brass arms forming rings above her forehead; patched "
              "verdigris-green coat (#3E6A62) with burn holes; thick scorched leather gloves over burned hands; a backpack of copper tubes holding a glass globe of violet liquid"),
    'drahomira': ("a high priestess-singer of the stone-singers' choir, 180 years old, a dwarf woman about 1.45 m with a COLUMN-like silhouette (no barrel shape), strong "
                  "severe face, cropped short grey hair, no beard; a long ash-grey robe falling straight to the floor with salt-white embroidered concentric wave rings and a "
                  "white collar; a belt with five bronze tuning forks of different sizes"),
    'zarko': ("an Ash-folk dwarf from the magma depths, 52 years old, about 1.4 m, muscular; ash-grey skin (#8A8580); eyes glowing like embers (#FF7A2A); patchy hair burned "
              "away on the scalp, short singed black beard; BARE TORSO covered in old burn and mining scars; heavy leather trousers with heat-proof wraps and soot; the broken "
              "open iron collar of a mine slave still around his neck; a war hammer with a black glassy obsidian head bound to a dark iron haft"),
    'magda': ("an old blind woman (a dwarf), about 200 years old, small and bent, milky white eyes, sharp listening face, a grey braid wrapped around her head, many layered "
              "shawls of faded patterned wool, rings on many fingers, a big ring of dozens of keys at the belt, a tapping walking stick"),
    'bor': ("an old druid trapped in bear form: a huge grizzled brown bear, moss growing on its back, thin roots tangled in the fur, amber beads still braided into a tuft "
            "on its neck, a notch in one ear, wise sad eyes"),
})

CORE = {'wilga': 'G2-F03 (wzorzec Korzennych)', 'bolko': None, 'mirosz': 'G2-F12 (szata Chóru)', 'iskra': 'G2-F16 (wzorzec gnomów)',
        'drahomira': 'G2-F12 (szata Chóru)', 'zarko': None}
NAMES = {'wilga': 'Wilga z Kręgu Korzeni', 'bolko': 'Bolko Ćwik', 'mirosz': 'Mirosz zwany Kaligrafem', 'iskra': 'Iskra Zębatka',
         'drahomira': 'Drahomira z Chóru Głębi', 'zarko': 'Żarko z Popielnych'}
BG = {'iskra': 'g', 'zarko': 'm'}

A_PARTS = {
    'wilga': ("weathered freckled face, hair pinned flat", "woven bark headband with a small amber drop", None, "moss-green wool tunic with leather lacing and the root amulet",
              "long moss-green skirt front with leather fringe", "long skirt back", "moss-green sleeve", "sleeve with leather wrap",
              ["her braids with roots and amber, alone (one hanging piece)"]),
    'bolko': ("quick clever narrow face, sharp nose, crooked grin", "felt cap worn askew", "short scruffy ginger-brown beard", "patched grey wool jacket with the red scarf wound at the neck",
              "short jacket front", "short jacket back", "grey sleeve", "grey sleeve with frayed cuff", ["the long red scarf end flying, alone", "document satchel across the body, alone"]),
    'mirosz': ("round gentle bald head, kind short-sighted eyes", "no headgear: draw a small grey skullcap instead", "long brown beard tied in a neat knot",
               "faded grey robe body with the torn-badge patch and ink stains, belt with pen case", "long robe front", "long robe back", "wide grey sleeve", "wide sleeve with inky cuff",
               ["the two crossed hatchets on a back harness, alone"]),
    'iskra': ("sharp freckled gnome face, big ears", "goggles with five swing-out lenses on brass arms", None, "patched verdigris-green coat body with burn holes and tool loops",
              "coat front", "coat back", "thin sleeve", "scorched cuff", ["frizzy copper-red hair tied with wire, alone", "backpack of copper tubes with a violet-liquid glass globe, alone"]),
    'drahomira': ("strong severe face, cropped short grey hair", "white collar piece", None, "ash-grey robe body with white collar, belt with five tuning forks",
                  "long straight robe front to the floor with wave-ring embroidery", "long robe back to the floor", "wide sleeve upper", "wide sleeve lower with embroidered cuff",
                  ["the five tuning forks on their belt, alone"]),
    'zarko': ("ash-grey face with ember-glowing eyes, burned patchy scalp", "no headgear: draw the broken iron slave collar instead (open ring)", "short singed black beard",
              "BARE scarred muscular torso with ash-grey skin, wide leather belt", "leather apron-like front flap with heat wraps", "back flap", "bare scarred upper arm",
              "bare forearm with a leather wrist wrap", ["ember-glow eye shape alone (for the glow layer)"]),
}
B_PARTS = {
    'wilga': ("tanned bare hand with root rings", "bark-brown leather leggings", "BARE FOOT with pale sole and an ankle wrap",
              ["antler-topped staff alone, vertical", "hand raised casting (fingers spread, amber dust)"]),
    'bolko': ("nimble bare hand", "patched grey trousers", "soft quiet boot", ["lead seal stamp alone", "roll of lockpicks alone", "forged document with a red seal (no letters)"]),
    'mirosz': ("huge soft ink-stained hand", "grey trousers under the robe", "soft felt boot", ["hatchet with a quill-shaped carving, horizontal", "hatchet with an inkpot-shaped pommel, horizontal",
               "open book held in one hand"]),
    'iskra': ("thick scorched leather glove (long many-jointed fingers)", "striped leggings", "pointed soft boot",
              ["brass hand mirror on an arm (light reflector)", "lens device: three stacked lenses in a brass frame", "small spark-thrower"]),
    'drahomira': ("long-fingered bare hand", "grey leggings under the robe", "soft felt boot", ["single large tuning fork, vertical", "hand raised open (singing gesture)"]),
    'zarko': ("huge scarred ash-grey hand", "heavy leather trousers with heat wraps", "heavy heat-proof boot with wrappings",
              ["obsidian-headed war hammer, horizontal", "iron chain fragment hanging from the collar"]),
}
EXPR = {
    'wilga': (["calm, watchful (default)", "warm smile", "anger, teeth bared", "sorrow"], ["surprise", "distrust, narrowed eyes", "determination", "mid-transformation: amber eyes, leaves in the hair"]),
    'bolko': (["cheeky grin (default)", "wink", "anger", "sadness"], ["surprise", "suspicion", "determination", "panic"]),
    'mirosz': (["gentle (default)", "warm laugh", "battle rage", "grief"], ["surprise", "doubt", "determination", "reading closely, squinting"]),
    'iskra': (["curious (default)", "excited grin", "anger", "guilt"], ["shock", "scepticism", "determination", "soot-faced after an explosion"]),
    'drahomira': (["severe calm (default)", "rare soft smile", "cold anger", "fear she hides"], ["surprise", "suspicion", "determination", "singing, mouth open, eyes closed"]),
    'zarko': (["defiant (default)", "bitter smile", "fury with blazing eyes", "grief"], ["awe at the open sky", "suspicion", "determination", "pain"]),
}


def build():
    import g1
    E = {}
    D = list(g1.MOVED_TO_G3)
    k = 1
    for key in ['wilga', 'bolko', 'mirosz', 'iskra', 'drahomira', 'zarko']:
        lock, name, bg = LOCK[key], NAMES[key], BG.get(key, 'm')
        dwarf = key not in ('iskra', 'wilga')
        base = "wzorzec stylu" + (f" + {CORE[key]}" if CORE[key] else "") + (" + karta Żarka jest wzorcem dla Popielnych z G4" if key == 'zarko' else "")
        h, hg, beard, torso, lf, lb, up, fore, extra = A_PARTS[key]
        hands, legs, boot, extraB = B_PARTS[key]
        idn = f"G3-T{k:02d}"
        D.append(Entry(idn, f"{name} — karta tożsamości", 'karta tożsamości', 1, 'P0', identity_sheet("CHARACTER: " + lock, bg=bg, dwarf=dwarf), attach=base,
                       notes=("Tło zielone: fioletowy płyn w bańce (biblia: akcent Iskry)." if bg == 'g' else None)))
        D.append(Entry(f"G3-T{k + 1:02d}", f"{name} — karta części A", 'karta części', 1, 'P0',
                       part_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, body_a(h, hg, beard, torso, lf, lb, up, fore, extra), bg=bg, dwarf=dwarf),
                       attach=idn))
        D.append(Entry(f"G3-T{k + 2:02d}", f"{name} — karta części B", 'karta części', 1, 'P0',
                       part_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, body_b(hands, legs, boot, extraB), bg=bg, dwarf=dwarf),
                       attach=f"{idn} + G3-T{k + 1:02d}"))
        e1, e2 = EXPR[key]
        D.append(Entry(f"G3-T{k + 3:02d}", f"{name} — portrety 1/2", 'portrety (4)', 1, 'P0', portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, e1, bg=bg, dwarf=dwarf),
                       attach=idn))
        D.append(Entry(f"G3-T{k + 4:02d}", f"{name} — portrety 2/2", 'portrety (4)', 1, 'P1', portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, e2, bg=bg, dwarf=dwarf),
                       attach=f"{idn} + G3-T{k + 3:02d}"))
        k += 5
    # second portrait sheets for the companions started in G1
    for key, wid, name, ex in [('dzierzko', 'G1-W01', 'Dzierżko Tarczownik', ["surprise", "distrust", "determination: shield raised", "shame, looking down"]),
                               ('ludmir', 'G1-W04', 'Ludmir Kruszec', ["warm laugh", "anger held back", "determination", "guilt"]),
                               ('swietoslawa', 'G3-S01', 'Świętosława Gostomirówna', ["surprise", "suspicion", "determination", "temptation: eyes on a black-gold crown, faint greed"])]:
        D.append(Entry(f"G3-T{k:02d}", f"{name} — portrety 2/2", 'portrety (4)', 1, 'P1',
                       portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + LOCK[key], ex), attach=f"{wid} + portrety 1/2 ({'G3-S04' if key == 'swietoslawa' else 'z G1'})"))
        k += 1
    E['G3-druzyna'] = D

    # ------------------------------------------------------------ Wilga's druid forms (she transforms herself; no taming)
    W = []
    forms = [
        ('Niedźwiedź', "Wilga transformed into a big brown BEAR (a druid's own body, not a tamed animal): moss-green tint in the fur of the back, amber beads braided in a tuft at her neck, "
         "root-braid patterns in the fur, green-brown eyes like hers", ["standing on four legs", "rearing up roaring", "smashing a barricade with a paw swipe", "knocked down"],
         quad_parts("bear head with amber-beaded tuft", "lower jaw", "massive front body", "rear body", "short tail", "front upper leg", "front lower leg with claws", "hind thigh", "hind lower leg with paw")),
        ('Kret', "Wilga transformed into a large MOLE as big as a dwarf: dark velvet fur with a moss-green sheen, amber bead tuft, pink digging claws",
         ["walking", "digging into soil, earth flying", "surfacing"],
         quad_parts("mole head with pink nose and amber tuft", "lower jaw", "front body with big shoulders", "rear body", "short tail", "front upper leg", "huge digging claw",
                    "hind thigh", "hind lower leg", extra=["flying earth clumps alone"])),
        ('Nietoperz', "Wilga transformed into a large BAT (wingspan of two dwarves): brown fur with moss-green sheen, amber bead tuft, root-pattern veins in the wings",
         ["flying wings up", "flying wings down", "hanging", "echolocation call with mouth open"],
         ["body with head, no wings", "near wing spread", "near wing half folded", "near wing folded", "head calling, mouth open", "echolocation ring shapes"]),
        ('Salamandra', "Wilga transformed into a fire SALAMANDER as long as two dwarves: dark green-black skin with glowing amber spots and veins (#E0A030), root-like ridge on the back, her green-brown eyes",
         ["walking", "crossing cooled lava", "rearing with mouth open"],
         quad_parts("salamander head", "lower jaw", "front body", "rear body", "long tail in two segments", "front upper leg", "front lower leg with splayed toes", "hind thigh", "hind lower leg")),
    ]
    k = 1
    for t, lock, poses, parts in forms:
        W.append(Entry(f"G3-W{k:02d}", f"Wilga: forma — {t} (karta wzorcowa)", 'karta wzorcowa stworzenia', 1, 'P1', creature_identity("CREATURE: " + lock, poses),
                       attach="G3-T01 (Wilga) — ślady jej wyglądu muszą zostać w zwierzęciu (bursztyn, korzenie, oczy)",
                       notes="Druidzi nie oswajają zwierząt — sami się w nie przemieniają (biblia §7.3); zakaz oswajania nie dotyczy."))
        W.append(Entry(f"G3-W{k + 1:02d}", f"Wilga: forma — {t} (karta części)", 'karta części stworzenia', 1, 'P1',
                       part_sheet("CREATURE (exactly as in the attached reference sheet): " + lock, parts, dwarf=False), attach=f"G3-W{k:02d}"))
        k += 2
    W.append(Entry(f"G3-W{k:02d}", 'Przemiana druidzka — elementy efektu', 'karta części (efekt)', 1, 'P2',
                   part_sheet("SEPARATE EFFECT PIECES for a druid transformation (a body breaking into leaves and pebbles and re-forming as an animal): drawn as solid inked shapes.",
                              ["single oak leaf (three sizes)", "single small pebble (three sizes)", "amber spark", "curling root strand", "cluster of whirling leaves", "puff of bark dust"],
                              dwarf=False), attach="G3-T01", notes="Do decyzji vfx: efekt może zrobić kod; karta daje mu kształty."))
    E['G3-formy'] = W

    # ------------------------------------------------------------ secondary NPCs of loyalty missions
    N = [
        Entry('G3-N01', 'Ślepa Magda — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + LOCK['magda']), attach="wzorzec stylu",
              notes="Misja lojalnościowa Bolka „Ślepa Magda” (QDD-L5)."),
        Entry('G3-N02', 'Ślepa Magda — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + LOCK['magda'],
                         ["head without the braid, milky eyes, rounded neck cap", "grey braid wrapped around the head, alone", "layered shawls torso, no arms", "long skirt front",
                          "long skirt back", "upper arm in shawl", "forearm in shawl", "bony hand with rings, open", "bony hand gripping a stick (empty hole)", "walking stick", "ring of keys", "soft boot"]),
              attach="G3-N01"),
        Entry('G3-N03', 'Ślepa Magda — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + LOCK['magda'], ["listening (default)", "sly smile", "grief", "fear"]), attach="G3-N01"),
        Entry('G3-N04', 'Stary Bór w formie niedźwiedzia — karta wzorcowa', 'karta wzorcowa stworzenia', 1, 'P1',
              creature_identity("CREATURE: " + LOCK['bor'], ["standing guard", "rearing up", "lying wounded", "calm, head lowered to a dwarf"]), attach="G3-W01 (niedźwiedź Wilgi — ta sama rodzina form)",
              notes="Misja lojalnościowa Wilgi „Zdziczenie” (QDD-L2). Części: podmiana barw na karcie G3-W02."),
        Entry('G3-N05', 'Stary Bór — karta części', 'karta części stworzenia', 1, 'P1',
              part_sheet("CREATURE (exactly as in the attached reference sheet): " + LOCK['bor'],
                         quad_parts("old bear head with notched ear and amber tuft", "lower jaw", "front body with moss on the back", "rear body with moss", "short tail",
                                    "front upper leg", "front lower leg with claws", "hind thigh", "hind lower leg"), dwarf=False), attach="G3-N04"),
        Entry('G3-N06', 'Stary Bór jako druid (portret z pamięci, Krążek)', 'portrety (4)', 1, 'P2',
              portrait_sheet("CHARACTER: a very old Root-folk druid (tall, slim, sun-weathered, long white hair and beard woven with roots, amber beads, antler-bead earrings, moss-green cloak) - "
                             "the man the attached bear once was.", ["wise and calm", "teaching, half smile", "stern", "fading into leaves at the edges"], dwarf=False),
              attach="G2-F05 + G3-N04"),
    ]
    E['G3-npc'] = N
    return E
