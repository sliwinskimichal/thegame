# G1 - vertical slice M4 / tutorial (Podgorze + Wapienne Progi, ~60 min with king Gostomir).
from common import *
from locks import LOCK, ROLE

LOCK.update({
    'bogna': ("a young free-miner woman dwarf, about 70 years old, sturdy and broad, round open face with freckles and a snub nose, eager brave eyes, no beard; "
              "auburn hair in one thick braid with a bronze ring; free miner's ochre-brown wool work dress (#7E6446) with red-and-ochre rosette embroidery on the collar, "
              "wide dark leather belt, stiff leather rump-guard flap (tylnik) at the back, leather gloves, heavy brown boots; leather miner's dome helmet with a brass lamp "
              "and an ochre (#C8902E) horsehair plume; a copper pickaxe"),
    'radosz': ("a pledged debt-labourer of the Eighth Shift, a male dwarf about 60 years old, lean for a dwarf, hollow cheeks, watchful dark eyes, stubborn mouth, "
               "short black beard with one thin braid; undyed grey canvas tunic (#6E6A62), patched, no colour accent, rope belt, a small grey lead debt tag on a cord; "
               "a battered leather helmet with a pine-splinter holder instead of a lamp; worn boots bound with cord; a wooden shovel with an iron edge"),
    'wszebor': ("a novice of the choir of stone-singers, a very young male dwarf about 50 years old, shy and attentive, wide listening eyes, big ears, soft light-brown "
                "beard just starting to grow (short fuzz); grey novice robe reaching the knees with a thin white cord instead of the brothers' white collar, grey "
                "trousers, felt boots; a small bronze tuning fork on a cord"),
    'warzyk': ("an old brewer and cook of the expedition, about 268 years old, born in exile, round as a barrel, bald, an enormous grey-white moustache and a short forked "
               "beard, red nose, kind laughing eyes; oatmeal linen shirt (#8A8270) with rolled sleeves under a stained leather apron, a big wooden ladle at the belt, "
               "a small keg on a shoulder strap, a soft cook's cap flopping to one side"),
})

STYLE_REF = "wzorzec stylu `.reference/owner-art/karta-czesci-m.jpg` (lub ♀: `karta-czesci-k.jpg`)."


def role_cards(prefix, start):
    out = []
    i = start
    prio = {('hajer', 'm'): 'P0', ('hajer', 'f'): 'P0', ('zastawny', 'm'): 'P0'}
    for key, r in ROLE.items():
        for g in ('m', 'f'):
            d = r[g]
            who = 'a male dwarf' if g == 'm' else 'a female dwarf (no beard)'
            subj = (f"OUTFIT ONLY (no head, no hands) for {who} working as: {ROLE_EN[key]}. "
                    "The outfit fits the standard dwarf body of the attached sheets (same shoulder width, torso size and leg length). "
                    "Worn, dusty, mended; colours as described.")
            parts = outfit_parts(d['torso'], d['lf'], d['lb'], d['up'], d['fore'], d['legs'], d['boot'], d['extra'])
            sym = '♂' if g == 'm' else '♀'
            out.append(Entry(
                f"{prefix}{i:02d}", f"Strój: {r['pl']} {sym}", 'karta części (strój)', 1, prio.get((key, g), 'P1'),
                part_sheet(subj, parts),
                attach=("wybrana karta G1-P05 (głowy ♂) i G1-P09 (dłonie) jako wzór skali + " if g == 'm' else
                        "wybrana karta G1-P07 (głowy ♀) i G1-P09 (dłonie) jako wzór skali + ") + "karta tego samego stroju drugiej płci, jeśli już jest",
                notes="Strój zakładany na wspólne ciało: głowa z G1-P05/P07, dłonie z G1-P09, nakrycie głowy z G1-P10. "
                      "Ta sama rola ♂/♀ ma ten sam kolor i krój, różni się spódnicą i stanikiem."))
            i += 1
    return out, i


ROLE_EN = {
    'hajer': 'free miner (hewer)', 'ciesla': 'carpenter and builder', 'kamieniarz': 'stonemason', 'kowal': 'smelter and blacksmith',
    'tragarz': 'porter (hauler)', 'kucharz': 'cook, brewer and farmer', 'wartownik': 'watchman (guard)', 'uczony': 'chronicler-scholar',
    'zastawny': 'pledged debt-labourer of the lowest estate (no colour accent at all)',
}


MOVED_TO_G3 = []


def build():
    E = {}
    MOVED_TO_G3.clear()

    # ------------------------------------------------------------ Gostomir
    g = LOCK['gostomir']
    E['G1-postacie'] = [
        Entry('G1-P01', 'Gostomir — karta tożsamości (wzorzec dla wszystkich jego kart)', 'karta tożsamości', 1, 'P0',
              identity_sheet("CHARACTER: " + g + " In the side and front views he holds the hammer in his right hand, head down, resting on the ground."),
              attach=STYLE_REF,
              notes="Najpierw ta karta. Wygeneruj 3–4 wersje, wybierz jedną i zapisz jako `.reference/owner-art/G1/G1-P01.jpg` — "
                    "od tej chwili dołączaj ją do KAŻDEJ karty Gostomira (części, twarze, portrety, ilustracje)."),
        Entry('G1-P02', 'Gostomir — karta części A (głowa, hełm, broda, tułów, płaszcz, rękaw)', 'karta części', 1, 'P0',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + g,
                         body_a("very old wrinkled face, bulbous red-tipped nose, white bushy brows, short white hair at the nape and temples",
                                "the battered dark-iron royal miner's helmet with gilt rosette crown band, crimson-and-white plume and small brass oil lamp on top (lamp without flame)",
                                "snow-white beard in three iron-ringed braids reaching the belt, white moustache",
                                "oxblood-brown wool zupan coat body with fur collar, rosette embroidery, brass toggles, wide belt with brass rosette buckle",
                                "coat skirt front, oxblood-brown wool to the knees", "coat skirt back, oxblood-brown wool to the knees, with a rear vent",
                                "oxblood-brown coat sleeve, patched at the elbow", "coat sleeve with embroidered rosette cuff",
                                extra=["the three beard braids again, alone, as one hanging piece (lower half of the beard) with a rounded top cap",
                                       "the helmet plume alone", "the lamp flame alone, small teardrop flame"])),
              attach="G1-P01 (wybrana karta tożsamości) + wzorzec stylu",
              notes="Hełm osobno, bo spada w zawale; dolna połowa brody osobno (dwie kości brody w rigu: BEARD, BEARD2)."),
        Entry('G1-P03', 'Gostomir — karta części B (dłonie, nogi, Młot Pamięci)', 'karta części', 1, 'P0',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + g,
                         body_b("old knobbly bare hand with a heavy iron signet ring, age spots", "dark grey wool trouser leg", "heavy worn brown boot with iron toe cap",
                                extra=["hand pointing forward with the index finger (giving an order)",
                                       "hand raised with open palm facing forward (gesture while singing the stone song)",
                                       "the Hammer of Memory alone, lying horizontally, haft to the left, head to the right, stone disc in its socket",
                                       "the same hammer BROKEN after the cave-in: iron head cracked, socket empty, haft splintered",
                                       "the stone memory disc alone, front view (round, spiral groove with pale-blue threads)"])),
              attach="G1-P01 + G1-P02", notes="Dłonie gołe (król nie nosi rękawic). Pęknięty młot i krążek — do sceny zawału i ikon."),
        Entry('G1-P04', 'Gostomir — warianty głowy (śpiew, rozkaz, ból, śmierć)', 'karta części (twarze)', 1, 'P0',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + g +
                         " Six alternative HEADS for animation, all the same size and the same profile angle as the head on the attached part sheet, "
                         "WITHOUT helmet and WITHOUT beard (the beard and helmet are separate parts).",
                         ["head, neutral (same as on the part sheet)",
                          "head singing a deep lullaby: mouth open wide and round, eyes half closed, brows lifted",
                          "head shouting an order: mouth open, brows down, forehead tense",
                          "head laughing: eyes squeezed, cheeks up",
                          "head in pain, straining: eyes shut tight, teeth clenched",
                          "head at peace after death: eyes closed, face relaxed"]),
              attach="G1-P01 + G1-P02", notes="Kołysanka i zawał wymagają otwartych ust i zamkniętych oczu; reszta do szczeknięć (barks)."),
    ]

    # ------------------------------------------------------------ shared crowd parts
    E['G1-postacie'] += [
        Entry('G1-P05', 'Głowy krasnoludów ♂ — 8 twarzy do tłumu', 'karta części (głowy)', 1, 'P0',
              part_sheet("Eight DIFFERENT male dwarf heads for a modular crowd, all the same size and profile angle, WITHOUT beards and WITHOUT headgear "
                         "(short hair that fits under a helmet), varied ages 60-250 and varied noses, brows and ears; skin tones from pale ruddy to weathered brown.",
                         ["young dwarf, round snub nose, thick dark brows", "middle-aged, hooked nose, deep frown lines", "old, long drooping nose, bald with grey fringe",
                          "stocky, broken flat nose, cauliflower ear", "lean, sharp nose, narrow eyes, red hair", "jolly, bulbous red nose, full cheeks, ginger stubble",
                          "scarred cheek, missing piece of ear, black hair", "very old, wrinkled, white hair fringe, kind eyes"]),
              attach=STYLE_REF, notes="Każda głowa ma pasować do każdej brody z G1-P06 i każdego nakrycia z G1-P10."),
        Entry('G1-P06', 'Brody ♂ — 8 kształtów', 'karta części (brody)', 1, 'P0',
              part_sheet("Eight separate DWARF BEARDS (with moustache) for a modular crowd, profile facing right, each complete, the same scale as the attached heads, "
                         "each with a rounded top edge that tucks under the chin and lip.",
                         ["broad wedge beard, dark brown, to mid-chest", "forked beard in two points, ginger", "long braided beard with two bronze guild rings, grey-brown",
                          "short square-cut beard, black", "long white beard to the belt", "bushy wild beard, auburn, with stone dust",
                          "beard tucked into the belt, salt-and-pepper", "short young beard with one thin braid, blond"]),
              attach="G1-P05 (wybrana karta) + wzorzec stylu",
              notes="Do tłumu dolna połowa brody jest docinana przez zespół (druga kość brody); jeśli ruch wyjdzie sztywny — dodatkowa karta połówek."),
        Entry('G1-P07', 'Głowy krasnoludek ♀ — 8 twarzy do tłumu', 'karta części (głowy)', 1, 'P0',
              part_sheet("Eight DIFFERENT female dwarf heads (no beards) for a modular crowd, all the same size and profile angle, WITHOUT headgear, "
                         "hair tightly tied or pinned flat so a helmet fits (braids are separate parts), varied ages and noses, strong dwarf features.",
                         ["young, round nose, freckles, auburn hair", "middle-aged, strong hooked nose, dark hair", "old, long nose, grey hair in a bun",
                          "stern, square jaw, black hair", "cheerful, ruddy cheeks, blond hair", "scar across the nose, brown hair",
                          "very old, deep wrinkles, white hair", "sharp-featured, narrow eyes, chestnut hair"]),
              attach="`.reference/owner-art/karta-czesci-k.jpg` (wzorzec stylu ♀)"),
        Entry('G1-P08', 'Warkocze i fryzury ♀ — 8 części', 'karta części (włosy)', 1, 'P1',
              part_sheet("Eight separate HAIR PIECES for female dwarves, profile facing right, same scale as the attached heads, each with a rounded cap where it joins the head.",
                         ["one thick braid hanging down the back", "two braids hanging forward over the shoulder (one piece)", "braids coiled into a crown (worn on top of the head)",
                          "long braid bound with red wool ribbons", "short ponytail tied with leather", "braid with small bronze rings",
                          "loose wavy hair escaping from under a headscarf", "very long white braid of an old woman"]),
              attach="G1-P07 (wybrana karta)", notes="Warkocze to osobne kości wtórnego ruchu (jak broda)."),
        Entry('G1-P09', 'Dłonie i obuwie wspólne (gołe, w rękawicach, buty)', 'karta części', 1, 'P0',
              part_sheet("Shared HANDS and BOOTS for the modular dwarf crowd, side view facing right, the same scale as the attached sheets; oversized dwarf hands.",
                         ["bare hand open, ruddy skin", "bare hand gripping a round handle: fist with an EMPTY round hole for a shaft, ruddy skin", "bare hand relaxed, ruddy skin",
                          "bare hand open, weathered brown skin", "bare hand gripping a handle with an empty hole, brown skin", "bare hand relaxed, brown skin",
                          "leather work glove open", "leather work glove gripping a handle with an empty hole", "leather work glove relaxed",
                          "heavy brown miner's boot", "soft felt boot", "boot with shin wrappings"]),
              attach="G1-P05 + karta stroju hajera (G1-P12), jeśli już jest"),
        Entry('G1-P10', 'Nakrycia głowy ról (9 sylwetek)', 'karta części (nakrycia)', 1, 'P0',
              part_sheet("NINE separate dwarf HEADGEAR pieces, profile facing right, sized to fit the attached heads, each showing its inner back edge; "
                         "the role is read from the headgear silhouette, so shapes must differ strongly.",
                         ["miner's helmet: hardened dark leather dome with a short brim and riveted iron bands, small brass oil lamp on the top-front (no flame)",
                          "carpenter's hood with a long pointed tip thrown back",
                          "stonemason's headscarf tied at the back with two sticking-out knot ends like little horns",
                          "smith's cap with a leather neck guard and a round mica eye-shield pushed up on the forehead",
                          "porter's simple rolled cloth headband",
                          "cook's soft round cap flopping to one side",
                          "watchman's conical iron helmet with a nose guard",
                          "scholar's small round spectacles (worn on a bare head)",
                          "miner's helmet variant without a lamp, with a pine-splinter holder on the front"]),
              attach="G1-P05 (wybrana karta) + `.reference/owner-art/gornik-karta-a.jpg` (wzór hełmu-kopuły)",
              notes="Z karty właściciela: kitka na hełmie hajera to osobna część (G1-P11), żeby zmieniać jej kolor wg stanu społecznego."),
        Entry('G1-P11', 'Akcenty stanu i światła na głowie', 'karta części', 1, 'P1',
              part_sheet("Small separate STATUS ACCENTS and HEAD LIGHTS for the modular dwarf crowd, same scale as the attached helmets.",
                         ["helmet plume (horsehair tuft) in ochre #C8902E (free miner)", "the same plume in white #E6E0D2 (guild master)", "the same plume in crimson #A8303A (crown)",
                          "small brass badge shaped like a balance scale (merchant guild)", "wide white collar piece (choir of stone-singers)",
                          "small grey lead debt tag on a cord (pledged labourer)", "brass helmet oil lamp alone (no flame)", "teardrop lamp flame alone",
                          "burning pine splinter in an iron holder (flame drawn as a separate small shape next to it)"]),
              attach="G1-P10 (wybrana karta)"),
    ]
    roles, _ = role_cards('G1-P', 12)
    E['G1-postacie'] += roles   # G1-P12 .. G1-P29
    E['G1-postacie'].append(Entry('G1-P30', 'Pancerz skórzany (skórznia + kaptur) jako strój', 'karta części (strój)', 1, 'P2',
        part_sheet("OUTFIT ONLY (no head, no hands): the craftable leather armour set worn over the dwarf body: leather jerkin, leather hood, leather gloves and boots. "
                   "Fits the standard dwarf body of the attached sheets.",
                   outfit_parts("sleeveless brown leather jerkin laced at the side over a wool shirt", "jerkin skirt front, leather strips", "jerkin skirt back, leather strips",
                                "wool shirt sleeve with a leather shoulder cap", "wool sleeve with leather bracer", "brown wool trousers", "brown leather boot",
                                extra=["brown leather hood with a short shoulder cape, profile, alone", "leather work glove gripping a handle (empty hole)"])),
        attach="G1-P05 + G1-P09", notes="Przedmioty `leather_hood`, `leather_jerkin`, `leather_boots`, `leather_gloves` jako części ubioru."))

    # ------------------------------------------------------------ witnesses of the cave-in
    d, l, c, s = LOCK['dzierzko'], LOCK['ludmir'], LOCK['cichoslaw'], LOCK['swietoslawa']
    E['G1-swiadkowie'] = [
        Entry('G1-W01', 'Dzierżko Tarczownik — karta tożsamości', 'karta tożsamości', 1, 'P0', identity_sheet("CHARACTER: " + d),
              attach=STYLE_REF, notes="Świadek zawału, rekrutacja w Akcie I. Wybraną kartę dołączaj do wszystkich jego kart (także w G3)."),
        Entry('G1-W02', 'Dzierżko — karta części A', 'karta części', 1, 'P0',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + d,
                         body_a("heavy square jaw, broken nose, burn scar on the right cheek, short dark hair grey at the temples",
                                "battered leather miner's helmet with a pine-splinter holder on the front (no flame)", "short square-cut dark-brown beard with one thin side braid",
                                "patched grey canvas tunic, rope belt with iron ring, lead debt tag on a cord", "ragged grey tunic skirt front", "ragged grey tunic skirt back",
                                "grey canvas sleeve, patched", "grey sleeve with frayed cuff",
                                extra=["the tall rectangular wooden tower shield alone, flat face view, iron rim, rust-red burnt figure-eight mark",
                                       "the same shield seen edge-on from the side (thin profile with straps)"])),
              attach="G1-W01"),
        Entry('G1-W03', 'Dzierżko — karta części B', 'karta części', 1, 'P0',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + d,
                         body_b("huge scarred bare hand", "dark patched trousers with leather knee pad", "scuffed boot",
                                extra=["his pickaxe alone, horizontal, haft left, head right, haft wrapped with cord like a weapon",
                                       "leather strap harness that holds the shield on his back, alone"])),
              attach="G1-W01 + G1-W02"),
        Entry('G1-W04', 'Ludmir Kruszec — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + l), attach=STYLE_REF,
              notes="Świadek zawału (faktor Wagi)."),
        Entry('G1-W05', 'Ludmir — karta części A', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + l,
                         body_a("high forehead, combed-back grey-streaked chestnut hair, thin lips", "black felt flat cap", "neat spade-shaped beard with one brass bead",
                                "bottle-green coat body with brass buttons, balance-scale badge, small pockets with brass weights", "long coat front to the shins", "long coat back to the shins",
                                "bottle-green sleeve", "sleeve with brass-buttoned cuff", extra=["small round wire spectacles alone (side view)"])),
              attach="G1-W04"),
        Entry('G1-W06', 'Ludmir — karta części B', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + l,
                         body_b("well-kept bare hand with a brass signet ring", "dark trousers", "black polished boot",
                                extra=["walking cane with a heavy dull-grey lead knob, alone, vertical",
                                       "small brass pocket scale with two pans, alone", "a ledger book bound in green leather, closed, alone"])),
              attach="G1-W04 + G1-W05"),
        Entry('G1-W07', 'Brat Cichosław (Strażnik) — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + c), attach=STYLE_REF,
              notes="Świadek zawału; jego szata to wzór stroju Chóru Głębi dla G2."),
        Entry('G1-W08', 'Cichosław — karta części (jedna karta)', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + c,
                         ["head in profile WITHOUT beard: bald crown with a ring of short grey hair, gaunt face, rounded neck cap",
                          "long thin grey beard alone", "torso of the grey robe with wide white collar, WITHOUT arms, rope belt",
                          "long robe skirt front to the ankles, wave-ring embroidery on the hem", "long robe skirt back to the ankles",
                          "wide robe sleeve upper part, rounded caps", "wide robe sleeve lower part with cuff, rounded cap",
                          "bare hand open", "bare hand holding a round handle (empty hole)", "soft felt boot",
                          "bronze tuning fork on a cord, alone", "small slate writing tablet with a stylus, alone"]),
              attach="G1-W07", notes="Szata do kostek zasłania nogi — wystarczą buty; uda/łydki zespół zrobi z G1-P28."),
        Entry('G1-W09', 'Świętosława Gostomirówna — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + s),
              attach="`.reference/owner-art/karta-czesci-k.jpg` (wzorzec stylu ♀)",
              notes="Warunkowo: jeśli narracja (F2-8) potwierdzi wnuczkę w samouczku („relacje z załogą i wnuczką” w decyzji 2026-11-28). Inaczej przesunąć do G3."),
        Entry('G1-W10', 'Świętosława — karta części A', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + s,
                         body_a("sharp cool face, high cheekbones, dark chestnut hair pinned flat", "thin silver diadem with one six-petal rosette", None,
                                "fitted dark grey-blue kaftan with small silver buttons", "kaftan skirt front", "kaftan skirt back", "grey-blue sleeve", "sleeve with silver-buttoned cuff",
                                extra=["the two chestnut braids coiled around the head, alone",
                                       "the floor-length cherry-wine cloak alone, side view, hanging from the shoulders, rosette embroidery on the edge",
                                       "the same cloak, back panel only, hanging straight"]), dwarf=True),
              attach="G1-W09"),
        Entry('G1-W11', 'Świętosława — karta części B', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + s,
                         body_b("slender bare hand with a silver ring", "dark leggings", "soft dark leather boot",
                                extra=["slim dagger in a silver-tipped sheath, alone", "the same dagger drawn, alone", "silver cloak clasp with a rosette, alone"])),
              attach="G1-W09 + G1-W10"),
    ]

    # ------------------------------------------------------------ tutorial crew: lamp-apprentice candidates (successor) and the brewer
    U = []
    k = 1
    for key, title, A, Bp, ex1, ex2, ref in [
        ('bogna', 'Bogna Hajerówna (kandydatka na Ucznia Lampy)',
         ("round freckled face, snub nose, auburn hair pinned flat", "leather miner's dome helmet with brass lamp and ochre plume (no flame)", None,
          "ochre-brown work dress bodice with rosette embroidery and wide belt", "knee-length skirt front", "skirt back with the leather rump-guard flap", "ochre sleeve",
          "sleeve with embroidered cuff", ["thick auburn braid with a bronze ring, alone"]),
         ("leather work glove", "dark grey leggings", "heavy brown miner's boot", ["copper pickaxe, horizontal", "the old king's ornate brass hand lantern with rosette cut-outs (no flame)"]),
         ["eager (default)", "laughing", "fear", "grief"], ["determination", "doubt", "anger", "first command: unsure but brave"], "`karta-czesci-k.jpg` + G1-P13"),
        ('radosz', 'Radosz z Ósmej (kandydat na Ucznia Lampy)',
         ("lean face, hollow cheeks, watchful dark eyes", "battered leather helmet with a pine-splinter holder", "short black beard with one thin braid",
          "patched grey canvas tunic, rope belt, lead debt tag", "ragged tunic front", "ragged tunic back", "grey sleeve", "frayed cuff", []),
         ("scarred bare hand", "dark patched trousers", "worn boot bound with cord", ["wooden shovel with an iron edge, horizontal",
          "the old king's ornate brass hand lantern with rosette cut-outs (no flame)"]),
         ["guarded (default)", "rare smile", "anger at the guild", "grief"], ["determination", "suspicion", "shame", "first command: unsure but brave"], "G1-P28 + G1-W01"),
        ('wszebor', 'Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy)',
         ("young shy face, wide listening eyes, big ears", "no headgear: draw a thin white novice cord tied around the head instead", "soft light-brown beard fuzz",
          "grey knee-length novice robe body with a thin white cord", "robe front to the knees", "robe back", "grey sleeve", "grey sleeve with plain cuff", []),
         ("young bare hand", "grey trousers", "felt boot", ["small bronze tuning fork on a cord", "hand cupped behind the ear (listening gesture)",
          "the old king's ornate brass hand lantern with rosette cut-outs (no flame)"]),
         ["shy (default)", "listening with eyes closed", "awe", "fear"], ["determination", "grief", "doubt", "first command: unsure but brave"], "G1-W07 + G1-W08"),
    ]:
        lock = LOCK[key]
        h, hg, beard, torso, lf, lb, up, fore, extra = A
        hands, legs, boot, extraB = Bp
        tid = f"G1-U{k:02d}"
        U += [
            Entry(tid, f"{title} — karta tożsamości", 'karta tożsamości', 1, 'P0', identity_sheet("CHARACTER: " + lock), attach=f"wzorzec stylu + {ref}",
                  notes="Następca króla i persona gracza po samouczku (propozycja quest-designera, `docs/narrative/quests/samouczek-gostomir.md` §4; imiona robocze do akceptacji lead-narrative). Gracz wybiera jednego z trzech — potrzebni wszyscy."),
            Entry(f"G1-U{k + 1:02d}", f"{title} — karta części A", 'karta części', 1, 'P0',
                  part_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, body_a(h, hg, beard, torso, lf, lb, up, fore, extra)), attach=tid),
            Entry(f"G1-U{k + 2:02d}", f"{title} — karta części B", 'karta części', 1, 'P0',
                  part_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, body_b(hands, legs, boot, extraB)), attach=f"{tid} + G1-U{k + 1:02d}"),
            Entry(f"G1-U{k + 3:02d}", f"{title} — portrety 1/2", 'portrety (4)', 1, 'P0',
                  portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, ex1), attach=tid),
            Entry(f"G1-U{k + 4:02d}", f"{title} — portrety 2/2", 'portrety (4)', 1, 'P1',
                  portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + lock, ex2), attach=f"{tid} + G1-U{k + 3:02d}",
                  notes="Jako Namiestnik postać mówi przez całą grę — drugi zestaw min jest potrzebny najpóźniej w Akcie I."),
        ]
        k += 5
    wz = LOCK['warzyk']
    U += [
        Entry(f"G1-U{k:02d}", 'Stary Warzyk (piwowar i kucharz wyprawy) — karta tożsamości', 'karta tożsamości', 1, 'P1', identity_sheet("CHARACTER: " + wz),
              attach="wzorzec stylu + G1-P22 (strój kucharza)", notes="Najstarszy przyjaciel króla, komizm samouczka."),
        Entry(f"G1-U{k + 1:02d}", 'Warzyk — karta części (jedna karta)', 'karta części', 1, 'P1',
              part_sheet("CHARACTER (exactly as in the attached identity sheet): " + wz,
                         ["head in profile WITHOUT beard and WITHOUT cap: bald, red nose, kind eyes, rounded neck cap", "soft cook's cap alone", "huge moustache and short forked beard alone",
                          "barrel torso in linen shirt with stained leather apron bib, no arms", "apron front to the shins", "short shirt tail back", "rolled linen sleeve upper",
                          "bare forearm with rolled sleeve", "bare hand open", "bare hand gripping (empty hole)", "thigh", "shin", "soft boot", "big wooden ladle", "small keg on a strap"]),
              attach=f"G1-U{k:02d}"),
        Entry(f"G1-U{k + 2:02d}", 'Warzyk — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + wz, ["jolly (default)", "belly laugh", "mock outrage", "quiet grief"]), attach=f"G1-U{k:02d}"),
    ]
    E['G1-zaloga'] = U

    # ------------------------------------------------------------ portraits
    E['G1-portrety'] = [
        Entry('G1-R01', 'Gostomir — portrety 1/2 (spokój, ciepło, śmiech, zmęczenie)', 'portrety (4)', 1, 'P0',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + g,
                             ["calm, attentive, the default dialogue face", "warm half-smile, telling a joke", "laughing out loud, eyes squeezed", "tired, heavy eyelids, looking down"]),
              attach="G1-P01", notes="Gracz gra Gostomirem — te portrety są w każdej jego kwestii samouczka."),
        Entry('G1-R02', 'Gostomir — portrety 2/2 (troska, rozkaz, wina, pożegnanie)', 'portrety (4)', 1, 'P0',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + g,
                             ["worried, listening to the rock, brows knitted", "commanding, shouting an order", "hidden guilt, looking away, jaw tight",
                              "dying farewell: dust on the face, a faint gentle smile, eyes half closed"]),
              attach="G1-P01 + G1-R01"),
        Entry('G1-R03', 'Dzierżko — portrety 1/2', 'portrety (4)', 1, 'P0',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + d,
                             ["closed, watchful, the default face", "alarm: reading cracks in the ceiling", "grief, jaw clenched", "rare quiet smile"]),
              attach="G1-W01"),
        Entry('G1-R04', 'Ludmir — portrety 1/2', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + l,
                             ["polite and calculating, the default face", "adjusting spectacles, sceptical", "shocked", "sympathetic, quiet"]), attach="G1-W04"),
        Entry('G1-R05', 'Cichosław — portrety (4)', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + c,
                             ["serene, the default face", "listening with eyes closed", "grave warning", "sorrow"]), attach="G1-W07"),
        Entry('G1-R06', 'Świętosława — portrety 1/2', 'portrety (4)', 1, 'P1',
              portrait_sheet("CHARACTER (exactly as in the attached identity sheet): " + s,
                             ["cool and composed, the default face", "faint ironic smile", "cold anger", "hidden grief"]), attach="G1-W09"),
        Entry('G1-R07', 'Załoga — 4 anonimowe portrety do szczeknięć', 'portrety (4)', 1, 'P2',
              portrait_sheet("FOUR DIFFERENT anonymous colony dwarves (this sheet breaks the same-character rule on purpose): use heads from the attached crowd sheets, "
                             "each wearing its role headgear and outfit.",
                             ["male free miner with the leather lamp helmet and ochre plume, broad wedge beard, cheerful",
                              "female free miner with the lamp helmet over a blue headscarf, braid over the shoulder, determined",
                              "old male pledged labourer in grey canvas with a debt tag, tired", "young female pledged labourer in grey canvas, wary"]),
              attach="G1-P05, G1-P07, G1-P10, G1-P12, G1-P13", notes="Ostrzeżenie w szablonie portretu (ta sama postać) jest tu celowo złamane."),
    ]

    # ------------------------------------------------------------ equipment (held / back / load)
    E['G1-ekwipunek'] = [
        Entry('G1-E01', 'Narzędzia robocze 1 (kilofy, siekiery, młoty, dłuto, szczypce)', 'karta części (narzędzia)', 1, 'P0',
              part_sheet("Held TOOLS for dwarves, each lying HORIZONTALLY with the handle to the left and the working head to the right, side view, "
                         "the same scale as the attached dwarf (a pickaxe haft is about 0.75 m, roughly the dwarf's shoulder height). Worn, used, hand-made.",
                         ["primitive pickaxe: knapped grey flint head lashed to a wooden haft with rawhide", "copper pickaxe: orange copper head, ash-wood haft",
                          "bronze pickaxe: golden-brown bronze head, iron wedge, leather-wrapped grip", "small stone hatchet: ground stone head lashed to a short haft",
                          "bronze hatchet with a bearded blade (carpenter)", "builder's mallet with a squat bronze head and a long haft",
                          "stonemason's square hammer", "stonemason's iron chisel", "smith's long iron tongs", "smith's cross-peen hammer"], dwarf=False),
              attach="wybrana karta hajera G1-P12 (skala) + `.reference/owner-art/gornik-karta-a.jpg` (kilof)",
              notes="Narzędzia trzymane przez kość TOOL_R; otwór w dłoni z G1-P09 obejmuje trzonek."),
        Entry('G1-E02', 'Narzędzia robocze 2 (kuchnia, pole, nauka, poszukiwanie)', 'karta części (narzędzia)', 1, 'P1',
              part_sheet("Held TOOLS for dwarves, lying HORIZONTALLY, handle left, working end right, side view, the same scale as the attached dwarf.",
                         ["big wooden ladle", "iron sickle with a wooden handle", "small wooden bucket with iron hoops and a rope handle (side view)",
                          "rolled survey map tied with a red cord", "goose quill pen", "forked copper dowsing rod with a leather-wrapped grip",
                          "coiled rope with an iron grappling hook", "carpenter's frame saw", "wooden shovel with an iron-shod edge", "set of three wooden wedges tied together"], dwarf=False),
              attach="G1-E01 (wybrana karta)"),
        Entry('G1-E03', 'Broń i tarcze startowe', 'karta części (broń)', 1, 'P1',
              part_sheet("Starting WEAPONS and SHIELDS for dwarves, side view, weapons lying HORIZONTALLY with the handle to the left; same scale as the attached dwarf.",
                         ["copper war axe with a crescent blade", "bronze war axe with a bearded blade and rosette engraving",
                          "hunting spear with a leaf-shaped copper head and a crossbar (long: about 1.4 m, longer than the dwarf is tall)",
                          "wooden crossbow, side view, string drawn", "one crossbow bolt with a bronze tip and grey fletching",
                          "round wooden shield FACE view: painted dull red folk roses, iron boss and rim", "the same round shield seen EDGE-ON from the side with the arm straps",
                          "round shield worn on the back: face view, slightly smaller, with back straps"], dwarf=False),
              attach="G1-E01 + `.reference/owner-art/karta-czesci-m.jpg` (tarcza z różami)"),
        Entry('G1-E04', 'Plecy i ładunki (tylnik, plecak, nosidło, niesione towary)', 'karta części (plecy/ładunek)', 1, 'P0',
              part_sheet("BACK ITEMS and CARRIED LOADS for dwarves (bones BACK and LOAD), side view facing right, the same scale as the attached dwarf.",
                         ["brown leather backpack with buckled flap and a rolled blanket", "porter's wooden A-frame (0.5 m wide, 0.7 m tall) EMPTY",
                          "the same porter's frame loaded with a wicker basket full of ore lumps", "a square-hewn oak beam about 2 m long (carried on a shoulder)",
                          "two pine planks tied together", "a full grain sack", "a cut grey stone block", "a wooden bucket of water",
                          "a small wooden crate with rope handles", "a bundle of firewood tied with rope"], dwarf=False),
              attach="wybrana karta stroju tragarza G1-P20 (skala)"),
        Entry('G1-E05', 'Światła noszone i stawiane (kaganek, latarnia, pochodnia, łuczywo)', 'karta części (światła)', 1, 'P0',
              part_sheet("Hand-held and helmet LIGHTS, side view, same scale as the attached dwarf; EVERY flame drawn as a separate solid shape next to its lamp, no glow.",
                         ["small brass miner's oil lamp (tallow lantern), no flame", "its small teardrop flame alone",
                          "sturdy iron pitch lantern with soot-blackened glass panes and a carrying ring, no flame", "its flame alone",
                          "wooden torch wrapped in pitch-soaked cloth, unlit", "large torch flame alone", "bundle of burning pine splinters (unlit) in an iron holder",
                          "small flickering splinter flame alone",
                          "the old king's ornate brass hand lantern with six-petal rosette cut-outs and a carrying ring, no flame (carried by his apprentice)", "its warm flame alone"], dwarf=False),
              attach="G1-E01", notes="Barwy płomieni z biblii sztuki: kaganek #FFC878, pochodnia #FFB45A."),
    ]

    # ------------------------------------------------------------ creatures
    w = LOCK['wolf']
    E['G1-stworzenia'] = [
        Entry('G1-S01', 'Wilk — karta wzorcowa (pozy i skala)', 'karta tożsamości stworzenia', 1, 'P0',
              creature_identity("CREATURE: " + w, ["standing alert", "running at full gallop", "lunging bite, mouth open", "crouching, snarling, hackles up", "lying dead on its side"]),
              attach=STYLE_REF, notes="Noc i wilki (beat 8 samouczka). Wybraną kartę dołączaj do G1-S02 i S03."),
        Entry('G1-S02', 'Wilk — karta części', 'karta części stworzenia', 1, 'P0',
              part_sheet("CREATURE (exactly as in the attached reference sheet): " + w,
                         quad_parts("long wolf head, amber eye, pricked ears, scarred muzzle", "lower jaw with fangs", "neck with thick ruff, chest and shoulders",
                                    "lean belly, hips and haunches", "bushy tail", "front upper leg", "front lower leg with paw", "hind thigh", "hind lower leg with paw",
                                    extra=["head variant snarling: lips raised, teeth bared, ears flat (with the upper jaw only)", "far-side ear alone"]), dwarf=False),
              attach="G1-S01", notes="Nogi strony dalekiej zespół robi z bliskich (przyciemnienie), jak u krasnoludów."),
        Entry('G1-S03', 'Wilk — warianty sierści watahy', 'karta części stworzenia', 1, 'P2',
              part_sheet("CREATURE (same wolf as the attached reference) - COLOUR VARIANTS of the main parts for a varied pack.",
                         ["front body in dark grey-black coat", "rear body in dark grey-black coat", "head in dark grey-black coat", "tail in dark grey-black coat",
                          "front body in pale grey coat", "rear body in pale grey coat", "head in pale grey coat with a torn ear", "tail in pale grey coat"], dwarf=False),
              attach="G1-S01 + G1-S02"),
    ]

    # ------------------------------------------------------------ icons
    E['G1-ikony'] = icon_entries_g1()

    # Swietoslawa is not in the tutorial (only her letter): her cards move to G3 (needed from KM1, Act I).
    ren = {'G1-W09': 'G3-S01', 'G1-W10': 'G3-S02', 'G1-W11': 'G3-S03', 'G1-R06': 'G3-S04'}
    for f in ('G1-swiadkowie', 'G1-portrety'):
        keep = []
        for e in E[f]:
            if e.id in ren:
                e.id = ren[e.id]
                for a, b in ren.items():
                    e.attach = (e.attach or '').replace(a, b)
                e.prio = 'P0'
                e.notes = "Nie występuje w samouczku (tylko list króla). Potrzebna od KM1 „Wola Króla” w Akcie I — generuj na początku G3."
                MOVED_TO_G3.append(e)
            else:
                keep.append(e)
        E[f] = keep

    # ------------------------------------------------------------ to decide: code or image
    E['G1-decyzja'] = decision_g1()
    return E


def icon_entries_g1():
    sheets = [
        ('G1-I01', 'Surowce wydobywane Podgórza i Progów', 'P0', [
            "stone: a rough grey-brown fieldstone chunk with chipped facets", "clay: a lump of wet reddish-brown clay with finger marks",
            "sand: a small heap of pale ochre sand with a few pebbles",
            "copper ore: dark grey rock with green verdigris crust and branching native-copper dendrites like tiny ferns",
            "coal: a black coal lump in flat layered bands with cleavage steps and a grey metallic glint",
            "tin ore: grey-brown rock with tufts of dark needle-like crystals", "limestone: a cream-ochre limestone block with tiny fossil shells",
            "saltpeter: a matt white crumbly crust on a grey stone flake (no sparkle)", "cave moss: a thick clump of damp dark-green moss with pale tips"]),
        ('G1-I02', 'Dropy Podgórza i Progów (las, zwierzyna, jaskinia)', 'P0', [
            "wood: two split pine logs tied together, bark and resin beads", "resin: a golden-amber resin lump with a drip and a scrap of bark",
            "plant fibre: a twisted bundle of pale fibres tied in a knot", "berries: a handful of dark blue bilberries on a leaf",
            "barley: a sheaf of barley ears bound with straw", "raw meat: a raw red haunch with a white bone end",
            "raw hide: a folded animal hide, grey-brown fur side and pale flesh side", "bone: a large pale bone, slightly cracked",
            "fang: a curved yellowish-white wolf fang with a dark root", "feather: a long grey-and-white bird feather",
            "guano: a small cloth sack of dark guano fertiliser, a little spilling", "bat membrane: a folded leathery dark-brown bat wing with thin bones"]),
        ('G1-I03', 'Materiały 1/3 (drewno, kamień, skóra, pismo)', 'P0', [
            "plank: two neatly sawn pale pine planks stacked", "beam: a thick square-hewn oak beam with axe marks", "rope: a coiled hemp rope",
            "charcoal: a few black charcoal sticks still showing wood grain", "brick: two stacked fired red-orange clay bricks",
            "stone block: a cleanly cut grey stone block with chisel marks", "leather: a rolled tan leather hide tied with a thong",
            "parchment: a curled sheet of cream parchment, blank"]),
        ('G1-I04', 'Materiały 2/3 (tkanina, kruszce, kuchnia)', 'P0', [
            "ink: a small clay ink pot with black ink and a quill", "linen cloth: a folded bolt of undyed linen",
            "copper bar: a trapezoid copper ingot, warm orange metal with a stamped six-petal rosette",
            "barley flour: a small linen sack dusted white", "malt: a wooden scoop of golden sprouted grains", "pitch: a small bucket of black sticky pitch with a stick",
            "miner notes: a grimy stack of notes tied with string and a pencil stub, sketches of rock layers (no letters)",
            "bone glue: a small clay pot of amber glue with a brush"]),
        ('G1-I05', 'Materiały 3/3 (brąz i budowa)', 'P0', [
            "tin bar: a pale silvery-grey ingot with a soft dull sheen", "bronze bar: a golden-brown ingot with a rosette stamp",
            "quicklime: a small wooden tub of white powdery lumps", "mortar: a trowel on a small heap of grey mortar", "nails: a handful of square iron nails",
            "copper wire: a coil of thin copper wire", "fertiliser: a small sack of dark crumbly earth with a green sprout",
            "surveyor charts: a rolled mine cross-section map tied with a red cord, ink lines only (no letters)"]),
        ('G1-I06', 'Przedmioty: narzędzia i światła', 'P0', [
            "flint pickaxe with rawhide lashing", "copper pickaxe", "bronze pickaxe with leather-wrapped grip", "small stone hatchet", "bronze hatchet with a bearded blade",
            "bronze builder's mallet", "forked copper dowsing rod", "coiled rope with an iron grappling hook", "brown leather backpack with a rolled blanket",
            "small brass miner's oil lamp with a tiny flame", "iron pitch lantern with soot-blackened panes and a bright flame", "wooden torch with flame (build menu: torch)"]),
        ('G1-I07', 'Przedmioty: broń i ubiór', 'P0', [
            "copper war axe with a crescent blade", "bronze war axe with rosette engraving", "hunting spear with a copper leaf blade", "wooden crossbow",
            "three crossbow bolts with bronze tips", "round wooden shield with painted red folk roses and iron boss", "bronze dome helmet with nose guard",
            "brown leather hood with a short cape", "sleeveless brown leather jerkin with lacing", "a pair of brown leather boots", "a pair of thick leather work gloves",
            "a bundle of pine splinters tied with bark (poor man's light)"]),
        ('G1-I08', 'Przedmioty: jedzenie, napoje, opatrunki', 'P0', [
            "travel ration: a cloth bundle with hard bread, cheese and dried meat", "round dark barley loaf with a cross cut", "roasted haunch on a wooden plate",
            "wooden tankard of foaming ale with iron hoops", "clay bottle of dark berry mead with a wax seal", "rolled linen bandage with a pin",
            "small corked vial of red healing draught with a herb sprig", "wooden bowl of sour rye soup with a slice of bread (the evening meal at the hearth)"]),
        ('G1-I09', 'Przedmioty fabularne samouczka', 'P0', [
            "royal war hammer with a round grey stone disc set in its iron head (spiral groove with faint pale-blue threads)",
            "palm-sized grey stone memory disc, front view, spiral groove filled with glowing pale-blue threads",
            "the same disc cracked into six shards lying together", "a single shard of the disc with a piece of the spiral",
            "heavy folded parchment with a large red wax seal showing a balance scale and a crown (no letters)",
            "short section of a timber pit prop with a perfectly straight saw cut and a pinch of grey ash in the cut",
            "thick leather-bound chronicle with brass corners", "battered dark-iron royal miner's helmet with crown band and crimson plume, lying on its side",
            "folded letter sealed with crimson wax stamped with a six-petal rosette (no letters visible)"]),
    ]
    out = []
    for sid, title, prio, items in sheets:
        bg = 'm'
        out.append(Entry(sid, title, f'arkusz ikon ({len(items)})', 1, prio, icon_sheet(items, bg),
                         attach="wzorzec stylu + pierwszy zaakceptowany arkusz ikon (od G1-I02 wzwyż: dołączaj G1-I01, żeby trzymać skalę i światło)"))
    out[0].notes = "Pierwszy arkusz ustala styl ikon: wielkość obiektu w komórce, kierunek światła, grubość konturu. Zaakceptuj go zanim wygenerujesz resztę."
    return out


def decision_g1():
    D = []
    bld = [
        ('G1-D01', 'Ognisko obozowe (Palenisko L1)', "a campfire hearth for a newly arrived dwarf expedition, 3 x 2 tiles: ring of rough stones, crossed logs, an iron cooking tripod with a pot, "
         "two split-log benches and a stack of firewood", ["three flame shapes of different heights", "two smoke puffs", "pot lid"]),
        ('G1-D02', 'Skład skrzyń (Magazyn L1)', "a crate store, 3 x 2 tiles: stacked wooden crates, sacks, barrels and ore baskets under a simple plank shelf, a wooden tally board", None),
        ('G1-D03', 'Legowiska (Kwatery L1)', "bedrolls for four dwarves, 3 x 1 tiles: straw mattresses on pine boughs, wool blankets, a lamp hook and boots by each bed", None),
        ('G1-D04', 'Kozioł stolarski (Stolarnia L1)', "a carpenter's sawhorse station, 2 x 1 tiles: sawhorse with a half-sawn log, frame saw, wood shavings, tool rack", ["saw blade", "falling sawdust puff"]),
        ('G1-D05', 'Poletko (Farma L1)', "a small barley field on the foothill surface, 4 x 1 tiles: furrows, young and ripe barley, a scarecrow made of an old dwarf coat", ["barley swaying (two frames)"]),
        ('G1-D06', 'Kącik kronikarza (Sala Wiedzy L1)', "a chronicler's nook, 2 x 2 tiles: slanted writing desk, candle, rock samples in labelled niches (no letters), scrolls, a stool", ["candle flame"]),
        ('G1-D07', 'Palenisko kuchenne (Kuchnia L1)', "a cooking fire kitchen, 2 x 2 tiles: stone fire pit with a spit, hanging pots, a chopping block, onions and herbs on strings", ["flames", "steam puff"]),
        ('G1-D08', 'Kadź (Browar L1)', "a mash tun brewery, 2 x 2 tiles: a large wooden vat with iron hoops, a ladder step, a stirring paddle, small barrels", ["bubbles and foam on top", "steam puff"]),
        ('G1-D09', 'Piec glinany (Piec L1)', "a clay kiln, 2 x 2 tiles: domed clay kiln with a fire mouth, chimney, stacked bricks and charcoal", ["flames in the mouth", "smoke puffs"]),
        ('G1-D10', 'Dymarka (Huta L1)', "a bloomery smelter, 2 x 2 tiles: tall clay shaft furnace with a leather foot bellows, tapping hole, sand channel and ingot moulds, slag heap",
         ["bellows open and pressed", "glowing molten copper stream", "smoke and sparks"]),
    ]
    for bid, title, subj, pieces in bld:
        D.append(Entry(bid, title, 'budowla (do decyzji)', 1, 'P2', building_sheet("BUILDING: " + subj, pieces), decision=True,
                       notes="Dziś budowle robi kod (geometria + shadery). Prompt służy jako koncept albo — po decyzji — jako źródło grafiki."))
    D += [
        Entry('G1-D11', 'Infrastruktura startowa (drabina, pomost, pochodnia, drzwi, stemple)', 'rekwizyty (do decyzji)', 1, 'P2',
              building_sheet("SEPARATE INFRASTRUCTURE PIECES, each drawn separately with space between them: wooden ladder 1 x 3 tiles; plank platform 3 tiles long on brackets; "
                             "wall torch in an iron bracket (unlit); plank door with iron hinges in a timber frame, closed; the same door open; new timber pit prop with a cap board; "
                             "old rotten pit prop, cracked and mossy; timber prop cut straight through with a saw (sabotage)", ["torch flame"]), decision=True),
        Entry('G1-D12', 'Wóz wyprawy (przyjazd, beat 1)', 'rekwizyt (do decyzji)', 1, 'P1',
              building_sheet("PROP: the expedition wagon of the returning dwarves: heavy four-wheeled wooden cart with an arched canvas cover, loaded with crates, barrels and "
                             "tools, a crown-and-rosette pennant on a pole (no letters)", ["each wheel alone (for rotation)", "the canvas cover alone", "four loose crates and a barrel"]),
              decision=True),
        Entry('G1-D13', 'Rekwizyty izb (gęste wnętrza)', 'rekwizyty (do decyzji)', 1, 'P2',
              building_sheet("SEPARATE INTERIOR PROPS for cosy dwarf rooms, each drawn separately: barrel, stack of crates, sacks, wall shelf with jars, tool rack with picks, "
                             "trestle table with tankards, bench, stool, hanging lamp, wall rug with rosettes, bucket, coal scuttle"), decision=True),
        Entry('G1-D14', 'Nisza chóru i grób króla (Sala Pierwszego Progu)', 'rekwizyt (do decyzji)', 1, 'P1',
              building_sheet("PROP: an ancient choir niche carved into limestone, arched, with carved six-petal rosettes and worn steps; drawn twice side by side: "
                             "(1) empty and dusty, (2) closed as the old king's stone grave with his battered helmet and the broken hammer laid in front, candles"),
              decision=True, notes="Stały punkt grodu po zawale (składanie odłamków Krążka, rocznica „Król przemawia”)."),
        Entry('G1-D15', 'HUD: mierniki postaci i grodu', 'UI (do decyzji)', 1, 'P1',
              ui_sheet(["health: a red heart with a rosette", "hunger: a loaf of bread", "rest: a bedroll with a moon", "mood: a tankard", "light: a miner's lamp flame",
                        "warmth: a hearth fire", "roof stress: a cracked ceiling beam", "danger at night: a wolf head", "population: a dwarf head with a helmet",
                        "storage: a crate", "research: an open book with a gear", "debt: a balance scale"]), decision=True),
        Entry('G1-D16', 'UI: rozkazy gracza i Pieśni króla', 'UI (do decyzji)', 1, 'P1',
              ui_sheet(["dig: a pickaxe", "build: a mallet over a plank", "haul: a carried basket", "cancel: a crossed-out pick", "priority: an upward chevron on a rosette",
                        "support: a timber prop under a beam", "deconstruct: a hammer breaking a plank", "rally / defend: a shield with an axe",
                        "song of listening: concentric rings with an ear", "song of warning: rings with a crack", "lullaby song: rings holding a falling rock",
                        "memory disc playback: a spiral disc"]), decision=True, notes="Pieśni (Nasłuch, Ostrzeżenie, Kołysanka) to moce gracza-króla w samouczku."),
        Entry('G1-D17', 'UI: ramki i panele', 'UI (do decyzji)', 1, 'P2',
              building_sheet("SEPARATE INTERFACE FRAME PIECES in the same hand-inked style (dark oak and oxidised iron with brass corner rosettes): dialogue panel frame (wide, empty centre), "
                             "portrait frame (square, empty centre), tooltip frame (small), button in three states (normal, hover with warm brass glow, pressed), "
                             "progress bar frame with an empty groove, a corner ornament alone, a divider line alone"), decision=True,
              notes="Środek ramek pusty (magenta) — wypełnia go UI; ramki tnie się na 9 części (9-slice)."),
        Entry('G1-D18', 'Tło powierzchni: równina Nadrzecza i góra Kuźnica', 'tło (do decyzji)', 1, 'P2',
              scene("Wide panorama for the surface background behind a 2.5D colony cross-section, in three SEPARATE horizontal layers stacked vertically in the image with "
                    "space between them: (1) far: a solitary mountain with a crater at the top that breathes a little steam, pale sky at dusk; "
                    "(2) middle: river plain with fields and distant villages; (3) near: foothill pine and birch forest edge. Each layer on flat magenta #FF00FF "
                    "around its silhouette so it can be cut out for parallax.", ratio='16:9'),
              decision=True, notes="Dziś niebo i krajobraz robi kod (`sky.ts`)."),
        Entry('G1-K01', 'Klucz nastroju: Podgórze i Wapienne Progi (referencja, nie do gry)', 'ilustracja-referencja', 1, 'P2',
              scene("Concept colour key of a dwarf colony cross-section: grassy foothill surface with pine forest on top, warm brown soil, then cream-ochre limestone ledges and "
                    "grey slate below; a few small rooms dug into the rock with warm lamp light (#FFB45A), a ladder shaft, a campfire at the entrance; cool blue-grey shadows "
                    "(#5A6472); tiny dwarves for scale. Slightly darker than a storybook, strong ink outlines on the rock edges."), ref=True,
              notes="Dla engine-graphics i level-art: kolory z ART-BIBLE §4.2; nie trafia do gry."),
    ]
    return D


# Resource ids covered by each G1 icon sheet (coverage check in gen.py; None = narrative / build-menu icon).
ICON_IDS = {
    'G1-I01': ['stone', 'clay', 'sand', 'copper_ore', 'coal', 'tin_ore', 'limestone', 'saltpeter', 'moss'],
    'G1-I02': ['wood', 'resin', 'fiber', 'berries', 'grain', 'raw_meat', 'hide', 'bone', 'fang', 'feather', 'guano', 'bat_wing'],
    'G1-I03': ['plank', 'beam', 'rope', 'charcoal', 'brick', 'stone_block', 'leather', 'parchment'],
    'G1-I04': ['ink', 'cloth', 'copper_bar', 'flour', 'malt', 'pitch', 'miner_notes', 'glue'],
    'G1-I05': ['tin_bar', 'bronze_bar', 'quicklime', 'mortar', 'nails', 'copper_wire', 'fertilizer', 'surveyor_charts'],
    'G1-I06': ['flint_pick', 'copper_pick', 'bronze_pick', 'stone_axe', 'bronze_hatchet', 'bronze_mallet', 'copper_rod', 'climbing_rope',
               'leather_pack', 'hand_lantern', 'oil_lantern', None],
    'G1-I07': ['copper_axe', 'bronze_axe', 'hunting_spear', 'wooden_crossbow', 'bolts', 'wooden_shield', 'bronze_helm', 'leather_hood',
               'leather_jerkin', 'leather_boots', 'leather_gloves', None],
    'G1-I08': ['ration', 'bread', 'roast', 'ale', 'berry_mead', 'bandage', 'healing_draught', None],
    'G1-I09': [None] * 9,
}
