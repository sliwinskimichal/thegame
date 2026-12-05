# G2 - Acts I-II and their biomes (Podgorze, Wapienne Progi rest; Granitowe Korzenie, Grzybowe Groty).
from common import *
from bld import B, L1_TUTORIAL

REF = "wzorzec stylu (`karta-czesci-m.jpg`) + zaakceptowana karta hajera G1-P12 (skala krasnoluda)"

KORZ = ("a Root-folk dwarf of the mountain slopes: TALLER and SLIMMER than ordinary dwarves (about 1.5 m, 3.8 heads tall, narrower shoulders, longer legs), "
        "sun-weathered tanned skin, hair with braided thin roots and amber beads, clothes of moss-green and bark-brown wool and leather (#4E5636, #6A5038), "
        "bone and amber ornaments, soft moccasin boots or barefoot; outdoor hunters and herbalists, wary of machines")
GNOME = ("a gnome inventor exiled from a glass-and-copper city: about 0.95 m tall (much smaller than a dwarf, 3 heads tall), thin limbs, long fingers with many "
         "joints, big ears, sharp nose, multi-lens brass goggles, patched coat of verdigris-green and copper-brown (#3E6A62, #8A5A3A) with many tool loops, "
         "copper rivets and small glass vials of green liquid, singed sleeves; nimble, curious, accident-prone; NOT a dwarf - no barrel body")
GOBLIN = ("an Underdeep goblin: small (about 0.9 m), wiry, hunched, grey-green skin (#6A7A5A), huge pale light-sensitive eyes squinting, long pointed ears, "
          "ragged hide and sackcloth wraps, scavenged dwarf tools tied with cord, a frightened-desperate look (they flee upward from a waking fire, they are not evil)")


def creature(prefix, n, title, lock, poses, parts, prio='P1', bg='m', notes=None, extra_cards=()):
    out = [Entry(f"{prefix}{n:02d}", f"{title} — karta wzorcowa", 'karta wzorcowa stworzenia', 1, prio, creature_identity("CREATURE: " + lock, poses, bg),
                 attach="wzorzec stylu + G1-S01 (wilk) jako wzór stylu stworzeń", notes=notes),
           Entry(f"{prefix}{n + 1:02d}", f"{title} — karta części", 'karta części stworzenia', 1, prio,
                 part_sheet("CREATURE (exactly as in the attached reference sheet): " + lock, parts, bg=bg, dwarf=False), attach=f"{prefix}{n:02d}")]
    k = n + 2
    for t, subj, pts in extra_cards:
        out.append(Entry(f"{prefix}{k:02d}", f"{title} — {t}", 'karta części stworzenia', 1, prio,
                         part_sheet("CREATURE (exactly as in the attached reference sheet): " + lock + " " + subj, pts, bg=bg, dwarf=False),
                         attach=f"{prefix}{n:02d} + {prefix}{n + 1:02d}"))
        k += 1
    return out, k


def build():
    E = {}
    # ------------------------------------------------------------ peoples and factions (crowd)
    F = []
    F += [
        Entry('G2-F01', 'Korzenni ♂ (myśliwy) — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: a male " + KORZ + "; this one is a hunter with a short bow and a fur mantle, short beard braided with roots.", dwarf=False),
              attach=REF, notes="Inne proporcje niż Głębinowi (wyżsi, smuklejsi) — osobny wzorzec skali dla całego ludu."),
        Entry('G2-F02', 'Korzenni ♂ — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): a male " + KORZ + ", hunter.",
                         body_a("weathered narrow face, amber-beaded hair with roots", "fur hood with ears of a lynx", "short beard braided with thin roots",
                                "moss-green wool tunic with leather lacing and a bone-toggle belt", "tunic front flap with fringe", "tunic back flap", "moss-green sleeve",
                                "leather bracer over the sleeve") + body_b("tanned bare hand", "bark-brown leather leggings", "soft moccasin boot",
                                extra=["short recurve bow alone", "arrow quiver alone"]), dwarf=False),
              attach="G2-F01"),
        Entry('G2-F03', 'Korzenni ♀ (zielarka) — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: a female " + KORZ + "; this one is a herbalist with a satchel of herbs and a sickle, no beard, long braids with roots and amber.", dwarf=False),
              attach=REF),
        Entry('G2-F04', 'Korzenni ♀ — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): a female " + KORZ + ", herbalist.",
                         body_a("weathered face, freckles, hair pinned flat", "woven bark-and-leaf headband", None, "moss-green bodice with bone toggles and amber pendant",
                                "long bark-brown skirt front", "long skirt back", "moss-green sleeve", "sleeve with leather cuff",
                                extra=["two long braids with roots and amber beads, alone"]) + body_b("tanned bare hand", "leather leggings", "bare foot with an ankle wrap",
                                extra=["herb satchel alone"]), dwarf=False),
              attach="G2-F03"),
        Entry('G2-F05', 'Korzenni — głowy (6) i druid w tłumie', 'karta części (głowy + strój)', 1, 'P2',
              part_sheet("Six DIFFERENT Root-folk heads (" + KORZ + ") in profile without headgear, plus one druid outfit set.",
                         ["old druid head, long white hair woven with roots, antler-bead earrings", "young hunter, shaved sides, amber braid", "woman with face paint of green lines",
                          "grim hunter with a scar", "old herbalist woman with a root crown", "youth with freckles and tangled hair",
                          "druid robe torso of patched moss and bark cloth with a wooden amulet, no arms", "druid robe front flap", "druid robe back flap",
                          "druid staff with an antler fork at the top (taller than the wearer)"], dwarf=False),
              attach="G2-F01 + G2-F03"),
    ]
    F += [
        Entry('G2-F06', 'Bractwo Wagi: kupiec ♂ — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands) for a male dwarf merchant of the Scales Brotherhood: well-cut dark green and brown wool, brass buttons, "
                         "a small brass balance-scale badge, a purse and a ledger at the belt.",
                         outfit_parts("dark green wool doublet with brass buttons and a balance badge, belt with purse", "long coat front", "long coat back",
                                      "dark green sleeve", "sleeve with brass-buttoned cuff", "brown trousers", "polished black boot")), attach=REF),
        Entry('G2-F07', 'Bractwo Wagi: kupcowa ♀ — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands) for a female dwarf merchant of the Scales Brotherhood: fine dark green and brown wool, brass buttons, balance badge.",
                         outfit_parts("fitted dark green bodice with brass buttons and a balance badge", "long brown skirt front", "long brown skirt back",
                                      "dark green sleeve", "sleeve with lace-edged cuff", "dark leggings", "polished black boot")), attach="G2-F06"),
        Entry('G2-F08', 'Bractwo Wagi: najemnik / windykator ♂ — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands) for a male dwarf mercenary debt-collector hired by the merchant guild: brigandine of dark leather with brass rivets, "
                         "green guild sash, cudgel loop.",
                         outfit_parts("riveted dark leather brigandine with a green sash and a brass balance badge", "brigandine skirt front", "brigandine skirt back",
                                      "leather sleeve with a riveted shoulder plate", "leather bracer", "dark trousers", "hobnailed boot",
                                      extra=["iron-shod cudgel alone, horizontal", "manacles on a chain alone"])), attach=REF),
        Entry('G2-F09', 'Bractwo Wagi: najemniczka ♀ — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands) for a female dwarf mercenary of the merchant guild: riveted leather brigandine, green sash.",
                         outfit_parts("fitted riveted leather brigandine with green sash", "brigandine skirt front", "brigandine skirt back", "leather sleeve with shoulder plate",
                                      "leather bracer", "dark leggings", "hobnailed boot", extra=["short crossbow alone"])), attach="G2-F08"),
        Entry('G2-F10', 'Bractwo Wagi: sztygar (nadzorca) — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands) for a male dwarf mine overseer working for the merchant guild: black wool coat with brass buttons, a whistle on a chain, "
                         "a short whip coiled at the belt, a tally board.",
                         outfit_parts("black wool overseer's coat with brass buttons and a whistle on a chain", "coat front", "coat back", "black sleeve", "sleeve with brass cuff",
                                      "dark trousers", "tall black boot", extra=["tally board with notches alone", "coiled short whip alone"])), attach=REF),
        Entry('G2-F11', 'Nakrycia głowy 2 (Waga, pompiarz, hełmy poziomów 1–2, maska z filtrem)', 'karta części (nakrycia)', 1, 'P1',
              part_sheet("NINE separate dwarf HEADGEAR pieces, profile facing right, sized to fit the attached heads, each with its inner back edge visible.",
                         ["merchant's black felt hat with a narrow brim and a brass pin", "mercenary's iron kettle hat with a wide brim", "overseer's stiff black cap with a brass badge",
                          "pump-man's wide-brimmed oilcloth hat against dripping water", "bronze dome helmet with riveted bands and a nose guard",
                          "steel helmet with cheek guards and a neck guard", "filter mask: leather face mask with a round charcoal filter canister like a snout, straps (worn with a hood)",
                          "the same filter mask seen from the front", "fur hood with ear flaps"]), attach="G1-P05 + G1-P10"),
        Entry('G2-F12', 'Chór Głębi: śpiewak ♂ — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands) for a male stone-singer of the Choir of the Deep (same order as the attached brother): grey wool robe with a wide white collar "
                         "and grey-blue wave-ring embroidery, rope belt, bronze tuning fork.",
                         ["robe torso with white collar, no arms", "long robe front to the ankles", "long robe back to the ankles", "wide sleeve upper", "wide sleeve lower with cuff",
                          "soft felt boot", "bronze tuning fork on a cord", "small hand bell", "rolled hymn scroll"]), attach="G1-W07 + G1-W08"),
        Entry('G2-F13', 'Chór Głębi: śpiewaczka ♀ — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands) for a female stone-singer of the Choir of the Deep: grey wool robe with white collar and wave-ring embroidery.",
                         ["robe torso with white collar, fitted, no arms", "long robe front", "long robe back", "wide sleeve upper", "wide sleeve lower", "soft felt boot",
                          "white veil hanging from the back of the head, alone"]), attach="G2-F12"),
        Entry('G2-F14', 'Pompiarz ♂ — strój (Granitowe Korzenie)', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands) for a male dwarf pump-man working in flooded tunnels: oiled dark-yellow oilcloth cape over wool, tall waxed boots.",
                         outfit_parts("oilcloth cape over a wool tunic, belt with a big wrench", "cape front", "cape back", "oilcloth sleeve", "sleeve with a rubbered cuff",
                                      "waxed trousers", "tall waxed boot to the knee")), attach=REF),
        Entry('G2-F15', 'Pompiarka ♀ — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands) for a female dwarf pump-worker: oilcloth cape over wool, tall waxed boots.",
                         outfit_parts("oilcloth cape over a wool dress, wrench at the belt", "cape front", "cape back", "oilcloth sleeve", "rubbered cuff", "waxed leggings",
                                      "tall waxed boot")), attach="G2-F14"),
    ]
    F += [
        Entry('G2-F16', 'Gnomy: gnom ♂ — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: a male " + GNOME + "; a small standing dwarf silhouette (plain dark fill) at the far left for scale.", dwarf=False),
              attach=REF, notes="Osobny wzorzec skali dla gnomów (0,95 m)."),
        Entry('G2-F17', 'Gnomy: gnom ♂ — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): a male " + GNOME,
                         body_a("sharp nose, big ears, wispy sideburns", "multi-lens brass goggles on a leather strap pushed up on the forehead", None,
                                "verdigris-green patched coat body with tool loops and copper rivets", "coat front", "coat back", "thin sleeve", "singed cuff") +
                         body_b("long multi-jointed fingers in a thin leather glove", "narrow striped trousers", "pointed soft boot", extra=["long thin hand with fingers spread (all joints visible)"]),
                         dwarf=False), attach="G2-F16"),
        Entry('G2-F18', 'Gnomy: gnomka ♀ — karta tożsamości i części', 'karta części', 1, 'P2',
              part_sheet("CHARACTER: a female " + GNOME + ", hair in a frizzy bun with pencils stuck in it. Same scale as the attached male gnome.",
                         body_a("sharp nose, freckles, big ears", "brass goggles with two extra swing lenses", None, "fitted patched coat body with vials", "coat front",
                                "coat back", "thin sleeve", "singed cuff", extra=["frizzy hair bun with pencils"]) +
                         body_b("long multi-jointed gloved fingers", "striped leggings", "pointed soft boot"), dwarf=False),
              attach="G2-F16 + G2-F17"),
        Entry('G2-F19', 'Gnomy: głowy (8)', 'karta części (głowy)', 1, 'P2',
              part_sheet("Eight DIFFERENT gnome heads (" + GNOME + ") in profile without goggles, the same scale as the attached sheet.",
                         ["old gnome, bald with white tufts", "young gnome, spiky hair", "gnome woman with a long braid", "gnome with burn marks and a singed eyebrow",
                          "gnome with a monocle", "gnome woman with short curly hair", "gnome with a long thin moustache", "gnome child-like round face (adult)"], dwarf=False),
              attach="G2-F17"),
        Entry('G2-F20', 'Gnomy: narzędzia i plecaki', 'karta części (narzędzia)', 1, 'P2',
              part_sheet("Gnome INVENTOR TOOLS and BACKPACKS, side view, the same scale as the attached gnome.",
                         ["backpack of brass tubes and glass bulbs with green liquid", "adjustable wrench, horizontal", "spark-thrower: a brass pistol-like device with a copper coil",
                          "handheld magnifying lens on a brass arm", "measuring calipers", "small glass vial of glowing green liquid", "copper oil can with a long spout",
                          "rolled blueprint tied with string (lines only)"], dwarf=False), attach="G2-F17", notes="Fioletowe płyny celowo zastąpione zielonymi (tło magenta)."),
        Entry('G2-F21', 'Gobliny: rabuś — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: an " + GOBLIN + "; this one is a raider with a crude spear and a shield made of a cart board; a small dwarf silhouette for scale at the far left.",
                             dwarf=False), attach=REF, notes="Najazdy goblinów (od Aktu I). Gobliny uciekają przed Rarogiem — wygląd wystraszony, nie demoniczny."),
        Entry('G2-F22', 'Gobliny: rabuś — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): an " + GOBLIN + ", raider.",
                         ["head with huge eyes and long ears, rounded neck cap", "lower jaw alone with crooked teeth", "torso with hide wraps, no arms", "loincloth front", "loincloth back",
                          "thin upper arm", "thin forearm with cord wrapping", "clawed hand open", "clawed hand gripping (empty hole)", "thin thigh", "shin with wrapped foot",
                          "crude spear with a scrap-iron head", "shield made of a broken cart board", "sack of stolen ore"], dwarf=False), attach="G2-F21"),
        Entry('G2-F23', 'Gobliny: kopacz — karta części (wariant)', 'karta części', 1, 'P2',
              part_sheet("CHARACTER (same goblin species as the attached sheets): a goblin MINER variant: dirt-caked, a stolen dented dwarf helmet much too big, a stolen pickaxe, "
                         "a basket of coal on the back.",
                         ["head with oversized dented stolen dwarf helmet", "torso with sackcloth and a rope harness", "front loincloth", "back loincloth", "upper arm", "forearm",
                          "hand gripping (empty hole)", "thigh", "shin with wrapped foot", "stolen pickaxe", "basket of coal", "squinting head without helmet, hands-over-eyes variant"],
                         dwarf=False), attach="G2-F21 + G2-F22"),
    ]
    E['G2-frakcje'] = F

    # ------------------------------------------------------------ named NPC of Acts I-II
    GN = ("a mine overseer of the merchant guild, about 160 years old, heavy-set and well-fed, florid face, small cold eyes, oiled black beard cut into a sharp point "
          "with two silver rings, black overseer's coat with brass buttons, a silver whistle on a chain, rings on thick fingers, a short whip at the belt, polished boots")
    E['G2-npc'] = [
        Entry('G2-N01', 'Gniewko Zastaw (nadsztygar Wagi) — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + GN), attach=REF,
              notes="Antagonista rekrutacji Dzierżka (Akt I) i misji „Dług Ósmej”."),
        Entry('G2-N02', 'Gniewko — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + GN,
                         body_a("florid heavy face, small cold eyes", "stiff black overseer's cap with a brass badge", "oiled pointed black beard with two silver rings",
                                "black coat body with brass buttons, silver whistle on a chain", "coat front", "coat back", "black sleeve", "brass cuff") +
                         body_b("thick hand with rings", "dark trousers", "polished black boot", extra=["contract scroll with a red seal (no letters)"])),
              attach="G2-N01"),
        Entry('G2-N03', 'Gniewko — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + GN, ["smug, the default face", "false friendly smile", "fury", "fear when cornered"]),
              attach="G2-N01"),
    ]

    # ------------------------------------------------------------ creatures
    S = []
    k = 1
    for title, lock, poses, parts, prio, extra in [
        ('Dzik', "a wild boar of the foothill forest, about the height of a dwarf's chest, massive front, bristly dark brown-black coat with a grey ridge of hair, curved yellow tusks, small angry eyes",
         ["standing", "charging with head low", "goring upward", "lying dead"],
         quad_parts("heavy boar head with tusks and small ear", "lower jaw with tusks", "massive neck and shoulders with bristle ridge", "short rear body and hips",
                    "thin tail with tuft", "front upper leg", "front lower leg with hoof", "hind thigh", "hind lower leg with hoof"), 'P1', ()),
        ('Jeleń', "a red deer stag of the foothills, taller than a dwarf at the shoulder, reddish-brown summer coat, pale rump, large branching antlers, alert ears",
         ["standing alert", "leaping in flight", "grazing", "lying dead"],
         quad_parts("deer head with ears (antlers separate)", "lower jaw", "long neck, chest and shoulders", "rear body with pale rump", "short tail", "front upper leg",
                    "long front lower leg with hoof", "hind thigh", "long hind lower leg with hoof", extra=["antlers alone"]), 'P2', ()),
        ('Nietoperz jaskiniowy', "a cave bat of the limestone ledges, wingspan about the width of a dwarf's shoulders, dark brown fur, leathery dark wings with visible finger bones, big ears, tiny teeth",
         ["hanging upside down, wings folded", "flying, wings up", "flying, wings down", "diving with mouth open"],
         ["body with head and ears, no wings", "near wing fully spread", "near wing half folded", "near wing fully folded", "head variant with mouth open", "tiny clawed feet"], 'P1', ()),
        ('Szczur skalny', "a rock rat of the limestone ledges, the size of a small dog, grey-ochre fur matching the stone, long naked tail, big incisors",
         ["standing on all fours", "running", "standing up sniffing", "dead on its back"],
         quad_parts("rat head with incisors and round ear", "lower jaw with incisors", "front body", "rear body", "long naked tail in two segments", "front upper leg",
                    "front lower leg with paw", "hind thigh", "hind lower leg with long foot"), 'P2', ()),
        ('Pełzacz jaskiniowy', "a cave crawler of the granite roots: a centipede-like insect predator as long as two dwarves, glossy dark chitin plates (#3A3434) with rust-red edges, many legs, mandibles dripping green acid",
         ["crawling straight", "rearing up with mandibles open", "curled dead"],
         ["head with antennae and mandibles closed", "mandibles open (alone)", "body segment with two legs (draw 3 identical segments)", "tail segment with stinger-like spike",
          "single leg alone (near side)", "acid drip shape alone"], 'P1', ()),
        ('Olbrzymi kret', "a giant mole of the granite roots, as big as a bear lying down, velvety dark grey fur, huge pink spade-like digging claws, tiny eyes, pink star nose",
         ["walking", "digging with front claws", "rearing to strike", "dead"],
         quad_parts("head with pink star nose and tiny eyes", "lower jaw", "front body with huge shoulders", "round rear body", "short tail", "front upper leg",
                    "front lower leg with huge pink spade claws", "hind thigh", "hind lower leg with paw"), 'P2', ()),
        ('Ślepiec', "a blind cave lizard of the granite roots, long as a dwarf and a half, pale grey-white skin with faint blue veins, no eyes, wide mouth with needle teeth, flat tail",
         ["clinging to a wall (side view)", "walking", "ambush lunge with mouth open", "dead"],
         quad_parts("eyeless lizard head", "lower jaw with needle teeth", "front body and shoulders", "rear body and hips", "long flat tail in two segments", "front upper leg",
                    "front lower leg with splayed toes", "hind thigh", "hind lower leg with splayed toes"), 'P2', ()),
        ('Olbrzymi pająk', "a giant cave spider of the fungal grottos, body as big as a dwarf, eight long jointed legs, dark brown-black hairy body with turquoise glowing spots (#45E6C0), many eyes, dripping fangs",
         ["standing", "rearing with fangs out", "dropping on a silk thread", "curled dead"],
         ["head-chest (cephalothorax) with eyes and fangs", "abdomen with turquoise spots", "fangs open (alone)", "near leg 1 upper", "near leg 1 lower",
          "near leg 2 upper", "near leg 2 lower", "silk thread and web strand alone"], 'P1', ()),
        ('Grzybnik', "a myconid of the fungal grottos: a walking mushroom-person as tall as a dwarf, pale stem body with root-like legs, a broad cap of rust-brown with turquoise glowing gills, no face except a dark slit",
         ["standing", "walking", "releasing a spore cloud", "collapsed dead"],
         ["cap alone", "stem body without cap and arms", "root-like arm upper", "root-like arm lower", "root-like leg upper", "root-like leg lower with root toes",
          "spore puff shapes (three sizes)"], 'P1', ()),
        ('Śluzowiec', "a cave slime of the fungal grottos: a translucent green-grey blob as big as a crouching dwarf, bits of bone and coins inside, a dark core",
         ["resting blob", "stretching forward", "splashing attack", "melted puddle (dead)"],
         ["slime body, resting", "slime body, stretched", "slime body, squashed", "core alone", "pseudopod alone", "splash droplets alone"], 'P2', ()),
    ]:
        es, k = creature('G2-S', k, title, lock, poses, parts, prio)
        S += es
    E['G2-stworzenia'] = S

    # ------------------------------------------------------------ bosses of Acts I-II
    BB = []
    k = 1
    for title, lock, poses, parts, extra, bg in [
        ('Wilczy Herszt (boss Podgórza)', "the alpha wolf of the foothills: half again as big as a normal wolf, near-black coat with a silver-grey mane, torn ear, one milky eye, an old broken arrow shaft in its shoulder, heavy jaw",
         ["standing over the pack", "howling", "lunging", "dead"],
         quad_parts("huge wolf head, one milky eye, torn ear", "heavy lower jaw", "front body with silver mane and arrow shaft", "rear body", "bushy tail", "front upper leg",
                    "front lower leg with paw", "hind thigh", "hind lower leg with paw", extra=["head variant howling, muzzle up"]), (), 'm'),
        ('Królowa Nietoperzy (boss Progów)', "the bat queen of the limestone ledges: a giant bat with a wingspan of four dwarves, pale sickly-grey fur, ragged membrane wings with holes, a crown-like ruff of bristles, she snuffs out uncovered lights with wingbeats",
         ["hanging upside down", "wings fully spread screeching", "swooping dive"],
         ["body with head and ruff, no wings", "near wing fully spread", "near wing half folded", "near wing folded", "head screeching, mouth wide", "clawed feet", "wing-gust swirl shape"], (), 'm'),
        ('Matka Pełzaczy (boss Korzeni)', "the brood mother of the granite roots: a giant cave crawler queen, long as five dwarves, swollen pale egg-sac abdomen, heavy chitin plates (#3A3434) with rust-red edges, huge acid-dripping mandibles",
         ["crawling", "rearing with mandibles open", "spawning small crawlers", "dead, curled"],
         ["armoured head with mandibles closed", "mandibles open alone", "armoured front segment with legs", "middle segment with legs", "swollen pale egg-sac abdomen",
          "single big leg alone", "egg cluster alone", "acid pool shape"], (), 'm'),
        ('Królowa Pajęczyn (boss Grot)', "the web queen of the fungal grottos: a giant spider three dwarves tall, black body with turquoise glowing runes-like spots (#45E6C0), silk hanging in drapes from her legs, a crown of eyes",
         ["standing in her web", "rearing to strike", "spitting web"],
         ["head-chest with crown of eyes and fangs", "huge abdomen with turquoise spots", "fangs open alone", "leg upper part (draw two)", "leg lower part (draw two)",
          "web drape alone", "web projectile shape", "egg sac alone"], (), 'm'),
    ]:
        es, k = creature('G2-B', k, title, lock, poses, parts, 'P1', bg=bg, notes="Boss strzegący biomu (Akty I–II); trofeum w arkuszu ikon G2-I02.")
        BB += es
    E['G2-bossowie'] = BB

    # ------------------------------------------------------------ equipment parts
    E['G2-ekwipunek'] = [
        Entry('G2-E01', 'Narzędzia poziomów 2–3', 'karta części (narzędzia)', 1, 'P1',
              part_sheet("Held TOOLS for dwarves, lying HORIZONTALLY, handle left, head right, side view, same scale as the attached dwarf.",
                         ["iron pickaxe: dark grey iron head, oak haft", "steel pickaxe: bright steel head with a forged edge, leather grip", "steel felling axe with a long haft",
                          "steel builder's mallet", "brass probe: a long brass rod with a listening cup and a dial (no numbers)", "pump crank handle", "big adjustable wrench",
                          "blasting charge: a bundle of powder cartridges in waxed paper with a fuse (unlit)", "the fuse spark alone"], dwarf=False),
              attach="G1-E01"),
        Entry('G2-E02', 'Broń poziomów 2–3', 'karta części (broń)', 1, 'P1',
              part_sheet("WEAPONS and SHIELDS for dwarves, side view, horizontal, handle left; same scale as the attached dwarf.",
                         ["steel war axe with a broad bearded blade", "iron warhammer with a square head and a back spike", "steel crossbow with a windlass, string drawn",
                          "piercing bolt with a narrow steel tip", "steel shield FACE view: round, riveted, with a rosette boss", "the same steel shield EDGE-ON with straps"], dwarf=False),
              attach="G1-E03"),
        Entry('G2-E03', 'Kamizela chitynowa — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands): chitin vest armour made of overlapping dark crawler-chitin plates (#3A3434, rust-red edges) laced onto leather, worn over wool; antipoison.",
                         outfit_parts("chitin-plate vest over a wool shirt", "chitin tasset front", "chitin tasset back", "wool sleeve with a chitin shoulder plate",
                                      "wool sleeve with a chitin bracer", "trousers", "boot")), attach="G1-P05 + G1-P09"),
        Entry('G2-E04', 'Kolczuga — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands): riveted iron chainmail hauberk to mid-thigh over a padded gambeson, leather belt.",
                         outfit_parts("chainmail hauberk with leather belt", "mail skirt front", "mail skirt back", "mail sleeve", "mail sleeve with leather cuff",
                                      "padded trousers", "hobnailed boot")), attach="G1-P05 + G1-P09"),
        Entry('G2-E05', 'Dodatki: buty okute, raki, rękawice kowalskie, plecak z ramą, futrzany płaszcz', 'karta części', 1, 'P2',
              part_sheet("WORN EQUIPMENT pieces for dwarves, side view facing right, same scale as the attached dwarf.",
                         ["hobnailed boot with iron studs", "steel crampons strapped on a boot", "smith's long leather gauntlet open", "smith's gauntlet gripping (empty hole)",
                          "smith's gauntlet relaxed", "framed pack: wooden frame backpack with a bedroll and a pot", "fur cloak hanging from the shoulders, side view",
                          "fur cloak back panel only"]), attach="G1-P09 + G1-E04"),
    ]

    # ------------------------------------------------------------ icons tiers 2-3 (+ trophies of Acts I-II)
    E['G2-ikony'] = icons()

    # ------------------------------------------------------------ decision rows
    E['G2-decyzja'] = decisions()
    return E


ICON_IDS = {}


def icons():
    sheets = [
        ('G2-I01', 'Surowce i dropy Korzeni i Grot 1/2', 'P1', [
            ('iron_ore', "iron ore: rust-red rock with grape-like kidney clusters of dark iron mineral"),
            ('lead_ore', "galena: grey rock with shiny lead-grey perfect cubes"),
            ('zinc_ore', "sphalerite: dark brown resinous nuggets in grey rock"),
            ('quartz', "quartz: a cluster of clear six-sided prisms"),
            ('silver_ore', "silver ore: dark rock with branching wire-like native silver dendrites"),
            ('sulfur', "sulfur: bright yellow crystalline crust on a dark vent stone"),
            ('chitin', "chitin: a curved dark glossy chitin plate with rust-red edge"),
            ('crawler_acid', "crawler acid: a stoppered clay flask with green acid eating its rim"),
            ('fur', "fur: a folded thick dark grey pelt")]),
        ('G2-I02', 'Dropy Grot 2/2 i trofea bossów Aktów I–II', 'P1', [
            ('mushroom', "edible mushroom: three pale-capped cave mushrooms"),
            ('mushroom_timber', "mushroom timber: a sawn slab of giant mushroom stem with fibrous rings"),
            ('glow_spores', "glow spores: a small glass jar of turquoise glowing spores"),
            ('spider_silk', "spider silk: a skein of shining white silk"),
            ('venom_sac', "venom sac: a sickly green translucent gland in a leaf wrapping"),
            ('slime', "slime: a wobbling green-grey blob in a wooden bowl"),
            ('alpha_pelt', "trophy: a huge near-black wolf pelt with a silver mane, displayed on a frame"),
            ('bat_queen_heart', "trophy: a pale shrivelled heart in a bronze reliquary with bat-wing ornament"),
            ('brood_carapace', "trophy: a massive armoured chitin head plate with rust-red edges"),
            ('queen_silk', "trophy: a coil of silk glowing faintly turquoise, tied with a black ribbon")]),
        ('G2-I03', 'Materiały poziomu 2 (1/2)', 'P1', [
            ('coke', "coke: grey porous lumps"), ('iron_bar', "iron bar: dark grey ingot"), ('steel_bar', "steel bar: bright bluish-grey ingot with a rosette stamp"),
            ('lead_bar', "lead bar: dull dark-grey soft ingot"), ('zinc_bar', "zinc bar: bluish-white crystalline-surfaced ingot"),
            ('brass_bar', "brass bar: yellow-gold ingot"), ('glass', "glass: a stack of greenish glass panes"), ('gear', "gear: an iron cog wheel"),
            ('pipe', "pipe: a short iron pipe section with flanges")]),
        ('G2-I04', 'Materiały poziomu 2 (2/2)', 'P1', [
            ('iron_plate', "iron plate: a riveted iron sheet"), ('chain', "chain: a coil of heavy iron chain"), ('rail', "rail: a short section of iron rail with spikes"),
            ('spring', "spring: a steel coil spring"), ('chitin_plate', "chitin plate: shaped chitin armour plates laced together"),
            ('filter', "charcoal filter: a round canister packed with charcoal, mesh face"), ('cured_fur', "cured fur: a soft brushed pelt rolled up"),
            ('engineer_plans', "engineer plans: rolled blueprints with a brass compass (lines only)")]),
        ('G2-I05', 'Materiały poziomu 3', 'P1', [
            ('fungal_board', "fungal board: pale boards cut from giant mushroom"), ('silk_cloth', "silk cloth: a folded bolt of white silk"),
            ('silk_rope', "silk rope: a coil of fine white rope"), ('blasting_powder', "blasting powder: a small keg with black powder spilling, a fuse"),
            ('venom_extract', "venom extract: a small vial of green venom with a red warning ribbon"), ('spore_paste', "spore paste: a clay pot of turquoise paste"),
            ('silver_bar', "silver bar: a bright silver ingot"), ('alchemy_codex', "alchemy codex: a thick book with a brass alembic emblem")]),
        ('G2-I06', 'Przedmioty poziomów 2–3: narzędzia i sprzęt', 'P1', [
            ('iron_pick', "iron pickaxe"), ('steel_pick', "steel pickaxe with leather grip"), ('steel_felling_axe', "steel felling axe with a long haft"),
            ('steel_mallet', "steel builder's mallet"), ('brass_probe', "brass probe with a listening cup and a dial (no numbers)"),
            ('steel_crampons', "pair of steel crampons with straps"), ('framed_pack', "framed backpack with a bedroll and a pot"),
            ('blasting_charge', "blasting charge: bundle of powder cartridges with a fuse"), ('fur_cloak', "fur cloak with a bronze clasp")]),
        ('G2-I07', 'Przedmioty poziomów 2–3: broń i pancerz', 'P1', [
            ('steel_axe', "steel war axe"), ('iron_warhammer', "iron warhammer with a back spike"), ('steel_crossbow', "steel crossbow with a windlass"),
            ('piercing_bolts', "three narrow steel-tipped bolts"), ('steel_shield', "round riveted steel shield with a rosette boss"),
            ('steel_helm', "steel helmet with cheek guards"), ('chitin_vest', "chitin-plate vest"), ('chainmail', "chainmail hauberk")]),
        ('G2-I08', 'Przedmioty poziomów 2–3: odzież, pierścień, jedzenie, mikstury', 'P1', [
            ('hobnailed_boots', "pair of hobnailed boots"), ('smith_gloves', "pair of long leather smith gauntlets"),
            ('filter_mask', "leather filter mask with a round charcoal canister"), ('silver_ring', "silver ring with a small engraved rosette"),
            ('mushroom_stew', "bowl of mushroom stew with a spoon"), ('dark_stout', "dark mushroom stout in a stone mug with tan foam"),
            ('antidote', "small green-glass antidote bottle with a leaf tag"), ('nightsight_tonic', "tall vial of faintly glowing turquoise tonic with an eye-shaped stopper")]),
    ]
    out = []
    for sid, title, prio, items in sheets:
        ICON_IDS[sid] = [i for i, _ in items]
        out.append(Entry(sid, title, f'arkusz ikon ({len(items)})', 1, prio, icon_sheet([d for _, d in items]),
                         attach="zaakceptowany G1-I01 (skala, światło, kontur) + ten sam typ arkusza z G1"))
    return out


def decisions():
    D = []
    k = 1
    for bid, lv in B.items():
        if bid not in L1_TUTORIAL and lv[0] is not None:
            pl, size, desc, *pieces = lv[0]
            D.append(Entry(f"G2-D{k:02d}", f"{pl} ({bid} L1)", 'budowla (do decyzji)', 1, 'P3',
                           building_sheet(f"BUILDING: {desc}; about {size} tiles", pieces[0] if pieces else None), decision=True))
            k += 1
    for bid, lv in B.items():
        pl, size, desc, *pieces = lv[1]
        D.append(Entry(f"G2-D{k:02d}", f"{pl} ({bid} L2)", 'budowla (do decyzji)', 1, 'P3',
                       building_sheet(f"BUILDING: {desc}; about {size} tiles", pieces[0] if pieces else None), decision=True))
        k += 1
    D += [
        Entry(f"G2-D{k:02d}", 'Infrastruktura poziomów 1–3 (1/2)', 'rekwizyty (do decyzji)', 1, 'P3',
              building_sheet("SEPARATE INFRASTRUCTURE PIECES, each drawn separately: wooden stairs (1 x 2 tiles); wooden chute down a shaft; iron brazier basket on a tripod (unlit); "
                             "stone pillar with a rosette capital; stone wall section of ashlar; spike trap in a floor tile (spikes down and up); woven banner with a six-petal rosette; "
                             "stone statue of a dwarf ancestor with a hammer", ["brazier coals and flame"]), decision=True),
        Entry(f"G2-D{k + 1:02d}", 'Infrastruktura poziomów 1–3 (2/2)', 'rekwizyty (do decyzji)', 1, 'P3',
              building_sheet("SEPARATE INFRASTRUCTURE PIECES, each drawn separately: riveted iron door in a stone frame (closed and open); round watertight bulkhead hatch with a wheel; "
                             "iron truss beam; tall oil lamp post (unlit); mine rail track straight and curved; iron pipeline with a valve; vent shaft with a fan; "
                             "spore lamp: glass bulb full of turquoise glowing spores on a stand; rope bridge 4 tiles long",
                             ["oil lamp flame", "vent fan blades", "spore glow shapes"]), decision=True),
        Entry(f"G2-K01", 'Klucz nastroju: Granitowe Korzenie i Grzybowe Groty (referencja)', 'ilustracja-referencja', 1, 'P2',
              scene("Concept colour key of a dwarf colony cross-section deep in the mountain: salmon-pink granite and blue-grey shale with a flooded tunnel and a hand pump (upper half), "
                    "then violet spore-shale grottos with giant mushrooms and turquoise glowing mycelium (#45E6C0) below; warm lamp pools (#FFAE5C) of a small outpost; "
                    "cool ambient (#4E5C78, #2E6A66); tiny dwarves for scale; ink outlines on rock edges."), ref=True),
    ]
    return D
