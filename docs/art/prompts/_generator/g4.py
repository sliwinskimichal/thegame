# G4 - deep biomes (Zatopione, Krysztalowe, Pas Magmy, Prastare, Serce), bosses of the depths, Rarog.
from common import *
from bld import B
from g2 import creature

ASH = ("an Ash-folk dwarf of the magma belt: ash-grey skin (#8A8580), eyes glowing like embers (#FF7A2A), hair thinned or burned away by heat, heat-proof leather and "
       "obsidian ornaments, soot, sweat-stained wraps, a stocky dwarf body hardened by heat; their dome city is made of cooled lava")
RAROG = ("an ancient fire older than light that does not shine: a towering figure about twenty times the height of a dwarf, made of BLACK FLAME with a thin "
         "purple-crimson rim (#7A1A3A to #C0304A), the air around it rippling; inside the flames shows a skeleton of solidified black gold with fused ancient stone "
         "shackles and broken chains on its wrists, neck and ribs; instead of wings, tall sheets of ash rising upward; ash drifts UP, never down; no weapon in its hands - "
         "its weapon is hunger for light; its eyes are two holes of deeper darkness")
WARDEN = ("the last stone-hewn guardian (a living-stone servant of an ancient singing civilisation): about 3 m tall (more than twice a dwarf), body of black slate "
          "without seams, perfect hexagonal and ring-shaped carved surfaces, veins of glowing pale blue glimmerite (#6FF0FF), a FACE WITHOUT FEATURES (smooth oval), "
          "crumbling edges and cracks with falling grit, moss of ages on its shoulders, a monumental ring-shaped key held at its chest; tired, lonely, unbending")


def build():
    E = {}
    # ------------------------------------------------------------ peoples and named NPCs
    P = [
        Entry('G4-F01', 'Popielni ♂ (górnik żarytu) — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: a male " + ASH + "; this one is an emberite miner with a heat hood thrown back and a short obsidian pick."),
              attach="G3-T26 (Żarko — wzorzec ludu) + wzorzec stylu"),
        Entry('G4-F02', 'Popielni ♂ — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): a male " + ASH,
                         body_a("ash-grey face with ember eyes, patchy burned scalp", "heat hood of thick leather with a mica visor (thrown back)", "short singed beard",
                                "scarred torso with a heat-proof leather vest", "leather wrap front", "leather wrap back", "bare ash-grey upper arm", "forearm with leather wrap") +
                         body_b("ash-grey hand", "heat-wrapped trousers", "heavy wrapped boot", extra=["short obsidian pick"])),
              attach="G4-F01"),
        Entry('G4-F03', 'Popielni ♀ — karta tożsamości i części', 'karta części', 1, 'P2',
              part_sheet("CHARACTER: a female " + ASH + "; no beard, hair cropped to stubble with one ember-bead braid; same scale as the attached male.",
                         body_a("ash-grey face with ember eyes, stubble hair", "heat hood with mica visor", None, "heat-proof leather bodice with obsidian beads", "wrap skirt front",
                                "wrap skirt back", "bare upper arm", "forearm with wrap", extra=["ember-bead braid alone"]) +
                         body_b("ash-grey hand", "heat-wrapped leggings", "wrapped boot")),
              attach="G4-F01 + G4-F02"),
        Entry('G4-F04', 'Popielni — głowy (6) i kapłan Żaru', 'karta części (głowy + strój)', 1, 'P2',
              part_sheet("Six DIFFERENT Ash-folk heads (" + ASH + ") in profile, plus the outfit of a priest of the Ember who feeds the sleeping fire.",
                         ["old bald man with ember eyes and soot tattoos", "young rebel with a burned ear", "woman with obsidian earrings", "child-like round face (young adult)",
                          "scarred old woman", "man with a heat-cracked lip", "priest robe torso: black and ember-red layered robe with a black-flame emblem (black flame with a red rim), no arms",
                          "priest robe front", "priest robe back", "priest's tall black headdress with ember-glass beads"]), attach="G4-F01"),
        Entry('G4-F05', 'Matka Popielica — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: the matriarch of the Ash-folk, " + ASH + "; very old, tall for her people, completely bald, ember eyes clouded with age, face painted with soot lines, "
                             "heavy robe of black and ember-red layers, a crown of black obsidian shards, a staff topped with a cage holding a glowing ember stone"),
              attach="G4-F04"),
        Entry('G4-F06', 'Matka Popielica — karta części i portrety', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): the Ash-folk matriarch.",
                         ["head without crown, bald with soot lines", "obsidian-shard crown alone", "robe torso without arms", "robe front", "robe back", "wide sleeve upper",
                          "wide sleeve lower", "old ash-grey hand open", "hand gripping a staff (empty hole)", "staff with a caged ember stone", "ember stone glow shape alone"]),
              attach="G4-F05"),
        Entry('G4-F07', 'Matka Popielica — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): the Ash-folk matriarch.", ["regal calm (default)", "zealous", "wrath", "doubt"]), attach="G4-F05"),
        Entry('G4-F08', 'Popiela — karta tożsamości', 'karta tożsamości', 1, 'P1',
              identity_sheet("CHARACTER: a young Ash-folk woman scout, " + ASH + "; lithe, short cropped hair, a hooded grey scout cloak to hide in the upper tunnels, saw-blade scars "
                             "on her hands, a dagger sheath of black leather with an obsidian chape, a coil of rope, a hard guilty look"),
              attach="G3-T26 (Żarko, jej brat) + G4-F01", notes="Misja lojalnościowa Żarka „Siostra z Popiołu” (QDD-L9) — to ona podcięła stemple."),
        Entry('G4-F09', 'Popiela — karta części', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): the young Ash-folk scout woman.",
                         body_a("ash-grey face, ember eyes, cropped hair", "grey scout hood", None, "fitted leather jerkin under a grey cloak", "cloak front", "cloak back",
                                "sleeve", "sleeve with leather bracer") + body_b("scarred ash-grey hand", "dark leggings", "soft wrapped boot",
                                extra=["dagger sheath with obsidian chape", "small hand saw"])),
              attach="G4-F08"),
        Entry('G4-F10', 'Popiela — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): the young Ash-folk scout woman.", ["guarded (default)", "defiant", "guilt and tears", "fury"]),
              attach="G4-F08"),
        Entry('G4-F11', 'Poseł księcia Nadrzecza (człowiek) — karta tożsamości', 'karta tożsamości', 1, 'P2',
              identity_sheet("CHARACTER: a HUMAN envoy of the river-plain duchy (about 1.8 m, much taller than dwarves; a small dwarf silhouette at the far left for scale): "
                             "lean, clean-shaven, long dark hair, a tall fur hat, a long embroidered blue-and-gold kontusz coat with a sash, a curved sabre, a rolled decree "
                             "with a heavy seal (no letters), polished riding boots", dwarf=False),
              attach="wzorzec stylu", notes="Akt III: kryzys dyplomatyczny o trybut."),
        Entry('G4-F12', 'Poseł Nadrzecza — karta części i portrety', 'karta części', 1, 'P2',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): the human envoy.",
                         body_a("lean clean-shaven human face", "tall fur hat", None, "embroidered kontusz coat body with a sash", "coat front", "coat back", "sleeve", "slit sleeve cuff") +
                         body_b("gloved human hand", "dark trousers", "riding boot", extra=["curved sabre in scabbard", "rolled decree with a seal"]), dwarf=False),
              attach="G4-F11"),
        Entry('G4-F13', 'Ciszomir — echo głosu w pieczęci (portret widmowy)', 'portrety (4)', 1, 'P2',
              portrait_sheet("CHARACTER: the spectral echo of an old master singer woven into a stone seal: a dwarf elder in the grey robe of the stone-singers' choir, long grey beard, "
                             "drawn as pale blue-turquoise (#6FF0FF) translucent lines over darkness, ring-shaped sound waves around the mouth.",
                             ["singing (default)", "looking at his pupil with love", "grief", "release, fading into rings of light"]),
              attach="G2-F12 + G3-T21 (Drahomira)", notes="Misja „Ściana Popielnych” (QDD-L8)."),
    ]
    E['G4-ludy'] = P

    # ------------------------------------------------------------ creatures of the depths
    S = []
    k = 1
    for title, lock, poses, parts, prio, bg in [
        ('Węgorz głębinowy', "a deep eel of the sunken lake, long as four dwarves, slick black-green skin with a pale belly, small glowing lure on the chin, needle teeth",
         ["swimming (S-curve)", "striking with mouth open", "dead, floating"],
         ["head with upper jaw", "lower jaw with needle teeth", "body segment (draw three of decreasing thickness)", "tail fin segment", "chin lure glow shape alone", "dorsal fin strip alone"], 'P1', 'm'),
        ('Topielec', "a drowned one of the sunken depths: a bloated grey-green humanoid corpse-thing tangled in kelp, pale glowing eyes, barnacles and pearls stuck to the skin, long arms",
         ["standing in water to the knees", "lurching forward with grasping hands", "rising from water", "collapsed"],
         ["head with kelp hair", "lower jaw", "torso with kelp and barnacles", "kelp skirt front", "kelp skirt back", "long upper arm", "long forearm", "webbed hand open",
          "webbed hand grasping", "thigh", "shin with webbed foot"], 'P1', 'm'),
        ('Krab skalny', "a rock crab of the sunken shores, as wide as a dwarf, dark slate-blue shell with barnacles, one big crushing claw and one small one, stalked eyes",
         ["walking sideways", "raising the big claw", "dead on its back"],
         ["shell body with eye stalks", "big claw upper", "big claw pincer (open)", "big claw pincer (closed)", "small claw", "single walking leg (near side)"], 'P2', 'm'),
        ('Golem kryształowy', "a crystal golem of the crystal depths: a hulking body of grey crystalline schist with clusters of pale cyan crystals (#7AE4FF) growing from the shoulders and back, glowing crystal heart in the chest, no face, slow and heavy",
         ["standing", "walking", "smashing down with both fists", "shattered"],
         ["head block with crystal crest", "chest with crystal heart", "hips block", "upper arm block", "forearm block with crystal fist", "thigh block", "shin block with flat foot",
          "crystal cluster alone (three sizes)", "crystal heart glow shape alone"], 'P1', 'm'),
        ('Mroźna ćma', "a frost moth of the crystal depths, wingspan of a dwarf, pale powdery white-blue wings with frost patterns, feathery antennae, it sheds glittering cold dust",
         ["wings up", "wings down", "hovering front view"],
         ["body with head and antennae", "near forewing", "near hindwing", "far wings (darker)", "frost dust puff shapes"], 'P2', 'm'),
        ('Troll jaskiniowy', "a cave troll of the crystal depths, twice the height of a dwarf, hunched, thick grey-blue warty hide with frost on the shoulders, long arms, tiny eyes, tusks, a broken stalactite club",
         ["standing hunched", "walking", "swinging the club", "dead"],
         ["head with tusks and tiny eyes", "lower jaw", "hunched torso with frosty shoulders", "loincloth front", "loincloth back", "long upper arm", "long forearm",
          "huge hand open", "huge hand gripping (empty hole)", "thick thigh", "shin with big foot", "stalactite club"], 'P1', 'm'),
        ('Salamandra', "a salamander of the magma belt, long as two dwarves, black skin with glowing orange cracks (#FF8A3A) like cooling lava, frilled neck, it leaves smouldering tracks",
         ["walking", "spitting fire", "basking in lava", "dead and cooled grey"],
         quad_parts("salamander head with frill", "lower jaw", "front body", "rear body", "long tail in two segments", "front upper leg", "front lower leg with splayed toes",
                    "hind thigh", "hind lower leg", extra=["fire spit shape alone"]), 'P1', 'm'),
        ('Ognisty chochlik', "a fire imp of the magma belt, knee-high to a dwarf, a skinny charcoal-black body with a burning head of flame, ember eyes, quick and mischievous, comes in swarms",
         ["standing", "running", "throwing a spark", "puff of smoke (dying)"],
         ["charcoal body", "flame head (solid shape)", "thin arm upper", "thin arm lower with claw", "thin leg upper", "thin leg lower", "spark ball alone", "smoke puff alone"], 'P2', 'm'),
        ('Robak magmowy', "a magma worm of the magma belt: a segmented armoured worm as thick as a dwarf and many tiles long, obsidian-black plates with glowing lava seams, a round mouth of rings of teeth",
         ["bursting from rock", "lunging", "retreating into lava"],
         ["head with round toothed mouth closed", "mouth open alone", "body segment (draw three of decreasing size)", "tail end", "lava drip shapes"], 'P1', 'm'),
        ('Upiór', "a wraith of the ancient deep: a tall thin translucent figure of grey-blue mist with a torn hood, long clawed fingers, a faint face of a long-dead miner, trailing wisps",
         ["floating", "reaching with claws", "screaming", "dissolving"],
         ["hooded head with faint face", "torso of mist", "trailing lower wisp", "arm upper", "arm lower with clawed hand", "wisp shapes alone (three)"], 'P1', 'g'),
        ('Prastary konstrukt', "an ancient construct of the singing civilisation: a hexagonal black slate body on three jointed legs, a single round lens of pale blue light, carved concentric rings, no screws or seams",
         ["standing", "walking", "firing a pulse from the lens", "collapsed"],
         ["hexagonal body with lens", "lens glow shape alone", "leg upper (draw one)", "leg lower with pad", "rotating ring ornament alone", "pulse ring shape"], 'P1', 'm'),
        ('Cieniostwór', "a shadow stalker of the ancient deep: a lean four-legged predator made of solid darkness with an inky-violet sheen, only its white bone mask of a face and claws are solid, it melts into shadow",
         ["stalking", "pouncing", "melting into shadow"],
         quad_parts("white bone mask head", "lower jaw", "dark front body", "dark rear body", "smoky tail", "front upper leg", "front lower leg with white claws", "hind thigh",
                    "hind lower leg"), 'P1', 'g'),
    ]:
        es, k = creature('G4-S', k, title, lock, poses, parts, prio, bg=bg)
        S += es
    E['G4-stworzenia'] = S

    # ------------------------------------------------------------ bosses of the depths
    BB = []
    k = 1
    for title, lock, poses, parts, bg, notes in [
        ('Lewiatan Jeziora', "the lake leviathan of the sunken depths: a colossal eel-serpent filling the underground sea, armoured head like a capsized boat with barnacles, pale glowing lures along its jaw, "
         "dark green-black scales with nacre gleam", ["head and neck rising from the water", "full body S-curve underwater", "attacking a raft"],
         ["armoured head with upper jaw", "lower jaw", "neck segment", "body segment (draw two)", "tail fin", "jaw lure glow shapes", "water splash shapes"], 'm', None),
        ('Kryształowy Kolos', "the crystal colossus of the crystal depths: a giant golem four dwarves tall, built of grey schist slabs and towering pale cyan crystal spires (#7AE4FF), a cold blue heart-crystal in its chest",
         ["standing", "raising both arms", "stomping, crystals cracking"],
         ["head with crystal crown", "chest with heart-crystal", "hips", "upper arm", "forearm with crystal fist", "thigh", "shin with foot", "crystal spire alone (three sizes)", "falling crystal shards"], 'm', None),
        ('Pradawny Robak Magmowy', "the ancient magma wyrm of the magma belt: a colossal armoured worm-dragon, obsidian plates with lava seams, a crown of horn-like vents spewing fire, mouth of rings of teeth",
         ["bursting from a lava lake", "rearing with vents blazing", "diving"],
         ["head with vent crown, mouth closed", "mouth open alone", "neck segment", "body segment (draw two)", "tail", "vent fire shape", "lava splash shapes"], 'm', None),
        ('Odźwierny (Strażnik Ruin, ostatni Ociosany)', WARDEN, ["standing at the gate holding the ring key", "kneeling, crumbling", "striking with a fist", "singing: rings of sound from its chest"],
         ["featureless head", "torso with glimmerite veins", "hips", "upper arm", "forearm", "hand open", "hand fist", "thigh", "shin with foot", "ring-shaped key", "falling grit and cracks pieces"], 'm',
         "Ten sam byt co boss `ruin_guardian` (biblia: Strażnik Ruin = Odźwierny). Może zostać sojusznikiem finału."),
    ]:
        es, k = creature('G4-B', k, title, lock, poses, parts, 'P1', bg=bg, notes=notes)
        BB += es
    BB.append(Entry(f"G4-B{k:02d}", 'Odźwierny — portrety (4)', 'portrety (4)', 1, 'P1',
                    portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + WARDEN + " Its featureless face shows mood only through tilt, cracks and the brightness of its glimmerite veins.",
                                   ["stern guard (veins dim)", "accusing (veins bright)", "grief (head bowed, grit falling)", "peace (veins soft, a crack through the face)"], dwarf=False),
                    attach=f"G4-B{k - 2:02d}"))
    E['G4-bossowie'] = BB

    # ------------------------------------------------------------ Rarog
    E['G4-rarog'] = [
        Entry('G4-R01', 'Raróg — karta wzorcowa (skala vs krasnolud)', 'karta wzorcowa', 1, 'P0',
              creature_identity("CREATURE: " + RAROG, ["standing at full height (side view facing right)", "front view, arms spread, ash-sheets raised", "crouching to reach into a tunnel, hand reaching"], bg='g'),
              attach="wzorzec stylu", notes="Tło zielone (czarny płomień z purpurową obwódką). Oryginalny demon cienia i ognia — bez cech z Tolkiena (zakaz nazw i detali)."),
        Entry('G4-R02', 'Raróg — karta części A (głowa, tułów, kajdany)', 'karta części', 1, 'P0',
              part_sheet("CREATURE (exactly as in the attached reference sheet): " + RAROG,
                         ["head of black flame with eye holes, skull of black gold visible inside", "neck with fused stone shackle", "chest with black-gold ribcage and shackles",
                          "lower body dissolving into rising flame", "broken chain hanging (draw two lengths)", "skeleton of black gold alone (torso) for an X-ray effect layer"],
                         bg='g', dwarf=False), attach="G4-R01"),
        Entry('G4-R03', 'Raróg — karta części B (ramiona, dłonie, płachty popiołu)', 'karta części', 1, 'P0',
              part_sheet("CREATURE (exactly as in the attached reference sheet): " + RAROG,
                         ["upper arm of black flame with shackle", "forearm of black flame", "hand open, fingers of flame", "hand closing, grasping", "ash sheet wing, raised (near)",
                          "ash sheet wing, half lowered", "ash sheet wing, far side (darker)"], bg='g', dwarf=False), attach="G4-R01 + G4-R02"),
        Entry('G4-R04', 'Czarny płomień — elementy efektu', 'karta części (efekt)', 1, 'P1',
              part_sheet("SEPARATE EFFECT PIECES of BLACK FLAME (fire that devours light): flame tongues drawn in negative - solid black with a thin purple-crimson rim, rising ash flakes, a guttering torch being put out.",
                         ["small black flame tongue (three frame shapes)", "large black flame tongue (three frame shapes)", "black flame licking out of a rock crack",
                          "rising ash flake (three shapes)", "a normal torch flame shrinking (three stages)", "heat-ripple ring shape"], bg='g', dwarf=False),
              attach="G4-R01", notes="Do decyzji z vfx-artist: kształty z karty albo efekt w shaderze."),
        Entry('G4-R05', 'Raróg — trzy fazy walki (ilustracja kluczowa)', 'ilustracja', 1, 'P2',
              scene("Three panels side by side in one image, a cross-section of the Heart of the Mountain (crimson heart-stone #723F40, ember #FF2A3A): (1) HUNGER - the black-flame giant "
                    "inhales the light of lamps and glowing ores while tiny dwarves cover their lamps and gnome mirrors flash; (2) ASH - a storm of ash rising upward, singers in a ring "
                    "holding back the storm with rings of song; (3) HEART - the giant leaning over the ancient anvil-machine at the heart, the party at the gate. " + RAROG),
              notes="Referencja dla walki KM5 i ekran ładowania finału."),
    ]

    # ------------------------------------------------------------ equipment parts tiers 4-7
    E['G4-ekwipunek'] = [
        Entry('G4-E01', 'Nakrycia głowy 3 (nurek, mróz, żar, adamant, kryształowy filtr)', 'karta części (nakrycia)', 1, 'P1',
              part_sheet("SIX separate dwarf HEADGEAR pieces for deep biomes, profile facing right, sized to fit the attached heads.",
                         ["diving helmet: big round brass-and-copper sphere with a round glass porthole, air hose fitting, bolted collar",
                          "the diving helmet porthole glass alone (for a reflection layer)", "fur hood with frost-crusted rim and snow goggles",
                          "heat hood of thick leather with a mica visor plate", "adamant helmet: dark blue-grey steel with gold-inlaid rosettes and a crest",
                          "crystal filter mask: leather mask with a pale cyan crystal filter disc"]), attach="G1-P05 + G1-P10"),
        Entry('G4-E02', 'Zbroja płytowa — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands): dwarven plate armour of nickel steel, broad plates with rosette-embossed edges over mail.",
                         outfit_parts("breastplate with rosette edges over mail", "plate tasset front", "plate tasset back", "pauldron and upper arm plate", "vambrace", "cuisse", "greave",
                                      "armoured sabaton")), attach="G1-P05 + G2-E04"),
        Entry('G4-E03', 'Zbroja adamantowa — strój', 'karta części (strój)', 1, 'P2',
              part_sheet("OUTFIT ONLY (no head, no hands): adamant armour, dark blue-grey steel with gold-inlaid rune bands and runes glowing faint turquoise (#6FF0FF).",
                         outfit_parts("adamant breastplate with gold rune bands", "tasset front", "tasset back", "pauldron", "vambrace", "cuisse", "greave", "sabaton")), attach="G4-E02"),
        Entry('G4-E04', 'Strój ze skóry węgorza (nurek) — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands): eelskin diving suit, slick black-green eel leather with brass fittings, weighted belt, air hose to the back.",
                         outfit_parts("eelskin suit torso with brass collar ring and weighted belt", "suit front", "suit back with air tank strap", "eelskin sleeve", "sleeve with brass cuff",
                                      "eelskin leg", "weighted diving boot", extra=["small brass air tank alone", "air hose alone"])), attach="G4-E01"),
        Entry('G4-E05', 'Ocieplany kubrak i pancerz z rdzeniem mrozu — stroje', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands): two cold-weather outfits on one sheet: (A) padded coat of quilted wool and fur; (B) frost-core armour: plates with a glowing pale cyan core (#7AE4FF) on the chest.",
                         ["A: padded coat torso with fur collar", "A: coat front", "A: coat back", "A: padded sleeve upper", "A: padded sleeve lower with fur cuff",
                          "B: frost-core breastplate with cyan core", "B: tasset front", "B: pauldron", "B: vambrace"]), attach="G1-P05 + G4-E01"),
        Entry('G4-E06', 'Szata z łuski salamandry — strój', 'karta części (strój)', 1, 'P1',
              part_sheet("OUTFIT ONLY (no head, no hands): salamander-scale robe, overlapping black scales with orange glowing edges, heat-proof, with leather wraps.",
                         outfit_parts("scale robe torso", "long scale robe front", "long scale robe back", "scale sleeve upper", "scale sleeve lower", "wrapped leg", "heat-proof boot")),
              attach="G1-P05 + G4-E01"),
        Entry('G4-E07', 'Narzędzia i światła poziomów 4–7', 'karta części (narzędzia)', 1, 'P1',
              part_sheet("Held TOOLS and LAMPS, horizontal, handle left, side view, same scale as the attached dwarf; glows as solid shapes.",
                         ["cobalt pickaxe (deep blue metal)", "ember pickaxe (dark bronze with glowing orange edge)", "adamant pickaxe (dark blue-grey with gold inlay)",
                          "glimmering pickaxe (silver-blue metal with pale glowing veins)", "silk-line fishing rod", "crystal seeker: a brass frame holding a pointing crystal",
                          "crystal lamp: brass cage with a cyan crystal", "glimmer lamp: slender silver lamp with a pale blue glowing core", "crystal glow shape alone", "glimmer glow shape alone"],
                         dwarf=False), attach="G2-E01"),
        Entry('G4-E08', 'Broń poziomów 4–7', 'karta części (broń)', 1, 'P1',
              part_sheet("WEAPONS and SHIELDS, side view, horizontal, handle left; same scale as the attached dwarf.",
                         ["repeating crossbow with a top magazine", "cobalt war axe", "adamant war axe with gold inlay", "ember maul: heavy hammer with a glowing orange core",
                          "runic hammer with turquoise rune bands", "obsidian spear with a black glassy head (long)", "fire bolt with a burning tip (flame separate)", "fire bomb: clay sphere with a fuse",
                          "rune shield FACE view: dark steel with turquoise runes", "rune shield EDGE-ON"], dwarf=False), attach="G2-E02"),
        Entry('G4-E09', 'Plecy i ozdoby: nosidło parowe, płaszcz run, amulety', 'karta części', 1, 'P2',
              part_sheet("BACK ITEMS and NECK ORNAMENTS, side view, same scale as the attached dwarf.",
                         ["steam harness: a backpack boiler with a small chimney, pressure valve and brass pipes to the shoulders", "steam puff alone", "rune cloak hanging from the shoulders, dark with turquoise runes along the edge",
                          "rune cloak back panel", "pearl brooch (worn on the chest)", "sapphire amulet on a chain", "amethyst talisman on a cord", "ruby amulet on a chain", "glimmer amulet on a chain"],
                         bg='g'), attach="G1-E04", notes="Tło zielone: ametyst."),
    ]

    E['G4-ikony'] = icons()
    E['G4-decyzja'] = decisions()
    return E


ICON_IDS = {}


def icons():
    sheets = [
        ('G4-I01', 'Surowce głębin 1/2 (sól, kruszce, klejnoty)', 'P1', 'g', [
            ('salt', "rock salt: a pinkish-white translucent salt block"), ('nickel_ore', "nickel ore: dark rock dusted with fine silvery-green flakes"),
            ('gold_ore', "gold ore: quartz rock with bright gold nuggets"), ('cobalt_ore', "cobalt ore: grey rock with tufts of deep blue needle crystals"),
            ('amethyst', "amethyst: a violet crystal brush (druse) in a geode half"), ('sapphire', "sapphire: a deep blue hexagonal crystal"),
            ('frost_crystal', "frost crystal: pale cyan jagged crystal shards with frost"), ('ruby', "ruby: a deep red hexagonal crystal on pale marble"),
            ('obsidian', "obsidian: a black glassy chunk with conchoidal fractures")]),
        ('G4-I02', 'Surowce głębin 2/2 i dropy Zatopionych', 'P1', 'm', [
            ('emberite_ore', "emberite ore: black rock with glowing orange bands"), ('adamantite_ore', "adamantite ore: dark rock with blue-grey perfect cubes"),
            ('glimmerite_ore', "glimmerite ore: dark stone dusted with glittering pale blue flakes"), ('runestone', "runestone: a dark slate slab with a glowing turquoise carved rune"),
            ('cave_fish', "cave fish: a pale blind fish"), ('eel_skin', "eel skin: a rolled slick black-green hide"),
            ('pearl', "pearl: a large lustrous pearl in an open shell"), ('kelp', "cave kelp: a bundle of dark green kelp ribbons")]),
        ('G4-I03', 'Dropy Kryształowych, Magmy i Prastarych', 'P1', 'm', [
            ('golem_shard', "golem shard: a broken schist slab with a cyan crystal"), ('crystal_heart', "crystal heart: a glowing pale cyan crystal core"),
            ('troll_hide', "troll hide: a thick warty grey-blue hide"), ('troll_fat', "troll fat: a clay pot of greasy white fat"),
            ('frost_moth_dust', "frost moth dust: a small pouch spilling glittering pale blue dust"), ('salamander_scale', "salamander scale: black scales with glowing orange edges"),
            ('fire_gland', "fire gland: a pulsing orange gland in a metal dish"), ('magma_core', "magma core: a sphere of cooled black rock cracked to show molten orange inside"),
            ('ectoplasm', "ectoplasm: a stoppered jar of pale blue-grey mist")]),
        ('G4-I04', 'Dropy prastare i trofea bossów głębin', 'P1', 'g', [
            ('ancient_cog', "ancient cog: a hexagonal black slate gear with concentric rings"), ('rune_dust', "rune dust: a small heap of glowing turquoise powder"),
            ('relic', "relic: a small carved stone figure of a featureless guardian"), ('leviathan_scale', "trophy: a huge nacre-gleaming dark green scale"),
            ('colossus_core', "trophy: a big cold blue heart-crystal in a schist cradle"), ('wyrm_heart', "trophy: a heavy obsidian-plated heart with lava seams"),
            ('guardian_sigil', "trophy: a ring-shaped slate seal with a glowing pale-blue groove"), ('eater_shard', "trophy: a shard of black gold wrapped in a thin black flame with a purple-crimson rim")]),
        ('G4-I05', 'Materiały poziomu 4', 'P1', 'm', [
            ('fish_oil', "fish oil: a stoppered bottle of amber oil"), ('nickel_bar', "nickel bar: a silvery-yellowish ingot"), ('nickel_steel', "nickel steel bar: a satin steel ingot"),
            ('gold_bar', "gold bar: a gleaming gold ingot with a rosette stamp"), ('gasket', "gasket: a black rubbery ring"), ('pressure_valve', "pressure valve: a brass valve with a wheel and gauge (no numbers)"),
            ('piston', "piston: a steel piston with a rod"), ('hydraulic_treatise', "hydraulic treatise: a book with a brass pipe emblem")]),
        ('G4-I06', 'Materiały poziomu 5', 'P1', 'g', [
            ('cobalt_bar', "cobalt bar: a deep blue-grey ingot"), ('cobalt_steel', "cobalt steel bar: a dark blue-sheened ingot"), ('lens', "lens: a polished round glass lens in a brass ring"),
            ('tempered_glass', "tempered glass: a thick greenish pane with bevelled edges"), ('cut_amethyst', "cut amethyst: a faceted violet gem"), ('cut_sapphire', "cut sapphire: a faceted deep blue gem"),
            ('frost_core', "frost core: a glowing pale cyan crystal in a brass cage"), ('insulated_padding', "insulated padding: a rolled quilted fur-and-wool mat"),
            ('crystal_tablet', "crystal tablet: a thin crystal slab with etched lines")]),
        ('G4-I07', 'Materiały poziomu 6 i Klucz Serca', 'P1', 'm', [
            ('cut_ruby', "cut ruby: a faceted deep red gem"), ('emberbronze_bar', "emberbronze bar: a dark bronze ingot with a glowing orange edge"),
            ('obsidian_edge', "obsidian edge: a knapped black glass blade"), ('fire_essence', "fire essence: a sealed vial with a swirling orange flame"),
            ('scale_leather', "scale leather: a rolled leather of black salamander scales"), ('heat_exchanger', "heat exchanger: a block of finned copper pipes"),
            ('ember_codex', "ember codex: a book bound in scorched leather with an ember emblem"), ('heart_key', "Key of the Heart: a monumental ring-shaped slate key with glowing pale-blue grooves")]),
        ('G4-I08', 'Materiały poziomu 7 i Wielki Krążek', 'P1', 'm', [
            ('adamant_bar', "adamant bar: a dark blue-grey ingot with a gold inlaid line"), ('glimmersteel_bar', "glimmersteel bar: a silver-blue ingot with glowing veins"),
            ('rune_ink', "rune ink: a bottle of glowing turquoise ink"), ('rune_tablet', "rune tablet: a slate tablet with a glowing turquoise rune"),
            ('ether_essence', "ether essence: a vial of pale floating motes"), ('clockwork', "clockwork: a cluster of tiny brass gears and springs"),
            ('rune_tome', "rune tome: a heavy tome with a slate cover and turquoise runes"),
            (None, "the Great Memory Disc: a large stone disc with a spiral groove of glowing pale-blue threads, framed in ancient slate rings")]),
        ('G4-I09', 'Przedmioty poziomu 4', 'P1', 'm', [
            ('fishing_rod', "silk-line fishing rod"), ('steam_harness', "steam harness: backpack boiler with pipes"), ('repeating_crossbow', "repeating crossbow with a top magazine"),
            ('plate_armor', "plate armour breastplate with rosette edges"), ('eelskin_suit', "eelskin diving suit"), ('diving_helmet', "brass diving helmet with a round porthole"),
            ('fish_pie', "fish pie in a clay dish"), ('pearl_brooch', "pearl brooch in silver")]),
        ('G4-I10', 'Przedmioty poziomu 5', 'P1', 'g', [
            ('cobalt_pick', "cobalt pickaxe"), ('crystal_seeker', "crystal seeker: brass frame with a pointing crystal"), ('crystal_lamp', "crystal lamp: brass cage with a cyan crystal"),
            ('cobalt_axe', "cobalt war axe"), ('crystal_filter_mask', "crystal filter mask"), ('padded_coat', "padded coat with fur collar"),
            ('frostcore_armor', "frost-core armour with a cyan core"), ('feast_platter', "dwarven feast platter: roast, bread, cheese and a tankard"),
            ('warming_draught', "warming draught: a steaming orange potion in a round flask"), ('sapphire_amulet', "sapphire amulet"), ('amethyst_talisman', "amethyst talisman on a cord"),
            (None, "a memory disc of the ancients: black slate disc with concentric rings and a glowing pale-blue spiral")]),
        ('G4-I11', 'Przedmioty poziomu 6', 'P1', 'm', [
            ('ember_pick', "ember pickaxe with glowing edge"), ('ember_maul', "ember maul with glowing core"), ('obsidian_spear', "obsidian spear"),
            ('fire_bolts', "three fire bolts with burning tips"), ('scale_robe', "salamander-scale robe"), ('fire_ward_potion', "fire ward potion: a flask of cool blue liquid with a flame emblem"),
            ('fire_bomb', "fire bomb: clay sphere with a lit fuse"), ('ruby_amulet', "ruby amulet")]),
        ('G4-I12', 'Przedmioty poziomu 7', 'P1', 'm', [
            ('adamant_pick', "adamant pickaxe"), ('glimmer_pick', "glimmering pickaxe with pale glowing veins"), ('glimmer_lamp', "glimmer lamp"),
            ('adamant_axe', "adamant war axe"), ('runic_hammer', "runic hammer with turquoise bands"), ('rune_shield', "rune shield"),
            ('adamant_helm', "adamant helmet with a crest"), ('adamant_armor', "adamant armour"), ('rune_cloak', "rune cloak"), ('glimmer_amulet', "glimmer amulet")]),
    ]
    out = []
    for sid, title, prio, bg, items in sheets:
        ICON_IDS[sid] = [i for i, _ in items]
        out.append(Entry(sid, title, f'arkusz ikon ({len(items)})', 1, prio, icon_sheet([d for _, d in items], bg=bg),
                         attach="zaakceptowany G1-I01 + arkusz tego samego typu z G2",
                         notes=("Tło zielone (fiolet / purpura w arkuszu)." if bg == 'g' else None)))
    return out


def decisions():
    D = []
    k = 1
    for bid, lv in B.items():
        pl, size, desc, *pieces = lv[2]
        D.append(Entry(f"G4-D{k:02d}", f"{pl} ({bid} L3)", 'budowla (do decyzji)', 1, 'P3',
                       building_sheet(f"BUILDING: {desc}; about {size} tiles", pieces[0] if pieces else None), decision=True))
        k += 1
    D += [
        Entry(f"G4-D{k:02d}", 'Infrastruktura głębin (poziomy 4–7)', 'rekwizyty (do decyzji)', 1, 'P3',
              building_sheet("SEPARATE INFRASTRUCTURE PIECES, each drawn separately: steam heater with pipes; chain conveyor section; blade trap (blades in and out); "
                             "crystal lamp post; frost-core cooler; obsidian wall section; obsidian pillar; lava channel section; lava gate (open and closed); cooling pipe; "
                             "fire trap nozzle; ember lamp fed by a lava pipe; glimmer beacon on a slate pillar; rune ward stone",
                             ["steam puffs", "fire trap jet", "crystal and glimmer glow shapes", "rune glow"]), decision=True),
    ]
    k += 1
    places = [
        ('Gardziel — pionowa rozpadlina z czerwonym pulsem', "the Gullet: a vertical rift through the whole mountain, tall narrow slice, faint red pulse at the bottom, old ledges and ropes"),
        ('Słupy Akordów', "the Chord Pillars: monumental seamless black-slate pillars in the rift, concentric rings carved on them, pale blue pulsing light like sound"),
        ('Pierwsza Pieczęć', "the First Seal: a round hexagon-patterned slate door across the rift, a sung lock of concentric rings, gnome drill marks on its edge"),
        ('Zatopione Archiwum', "the Sunken Archive: half-flooded hall of slate shelves holding memory discs, pale blue light under water"),
        ('Kopuła Popielnych', "the Ash-folk dome: a city inside a dome of cooled black lava, ember-lit windows, emberite mine below, chained workers"),
        ('Brama Popiołu', "the Ash Gate: a collapsed tunnel mouth sealed by song long ago, ring patterns frozen in the rubble, faint voices as rings of light"),
        ('Kuźnia Przemiany i popielne posągi', "the Forge of Transformation in the ancient deep: a ring-shaped stone forge, ash statues of the ancients standing around, frozen mid-gesture"),
        ('Brama Serca i Kowadło Serca', "the Heart Gate guarded by a featureless stone giant, and beyond it the Heart Anvil: an immense anvil-shaped siphon machine above a crimson glowing abyss"),
    ]
    for t, s in places:
        D.append(Entry(f"G4-D{k:02d}", f"Lokacja fabularna: {t}", 'lokacja (do decyzji)', 1, 'P2',
                       scene("Cross-section set piece for a 2.5D side-view mountain colony game: " + s + ". Tiny dwarves for scale, warm lamps against cold rock, ink outlines."),
                       decision=True, notes="Koncept dla level-art i engine-graphics; jako obraz w grze tylko po decyzji."))
        k += 1
    for t, s in [
        ('Zatopione Głębie', "black-green wet mudstone (#3C4648), an underground sea with a raft and a pump station, pale fish lights, cold teal ambient (#2C5662)"),
        ('Kryształowe Głębie', "cold lavender crystalline schist (#6B5B73) with pale cyan crystals (#7AE4FF), frost, a warm heater pool (#FF9A50) as the only safe spot"),
        ('Pas Magmy', "black rock and lava rivers, obsidian bridges, the hot environment reversed: a cyan frost-core cooler (#7AE4FF) as safety, red ambient (#6E2E1E)"),
        ('Prastare Głębiny', "plum-dark ancient stone (#614E4B) and pale blue-grey ancient walls (#7D859F), turquoise runes (#6FF0FF), ash statues, dread"),
        ('Serce Góry', "crimson heart-stone (#723F40), ember glow (#FF2A3A), a black flame in the depth that swallows light"),
    ]:
        D.append(Entry(f"G4-K{k:02d}", f"Klucz nastroju: {t} (referencja)", 'ilustracja-referencja', 1, 'P2',
                       scene("Concept colour key of a dwarf colony cross-section in the " + t + " biome: " + s + "; tiny dwarves and warm lamp pools; ink outlines on rock edges; slightly dark."),
                       ref=True))
        k += 1
    return D
