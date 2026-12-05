# G5 - the rest and decorations: Great Works, narrative rooms, full UI, story illustrations, endings, release art.
from common import *


def build():
    E = {}
    # ------------------------------------------------------------ Great Works and narrative rooms (code or image?)
    GW = [
        ('Posąg Przodka', "the Statue of the Forefather: a colossal dwarf ancestor carved out of the living rock wall, three storeys tall, holding a hammer and a lamp, scaffolding at its feet"),
        ('Wielka Brama', "the Great Gate: a monumental fortified gate in the mountainside with ribbed stone arches, 'wolf teeth' cornice, bronze doors with six-petal rosettes, portcullis"),
        ('Sala Tysiąca Kufli', "the Hall of a Thousand Tankards: a vast vaulted feast hall with long tables, walls of hanging tankards, salt-crystal chandeliers, a giant barrel"),
        ('Most nad Otchłanią', "the Bridge over the Abyss: a single great stone arch over a bottomless chasm, chains and lamp posts along it, red glow far below"),
        ('Archiwum Wieków', "the Archive of Ages: a tall gallery of memory-disc niches spiralling around a reading pedestal of light"),
        ('Kryształowa Kopuła', "the Crystal Dome: a dome of fitted pale cyan crystal panes over a garden deep underground, light refracting into beams"),
        ('Gwiezdna Kuźnia', "the Star Forge: an immense forge where ancient singing-stone rings meet dwarven iron, a glimmerite anvil, sparks like stars"),
        ('Latarnia Głębin', "the Beacon of the Deep: a tall tower-lighthouse of slate and brass in the deepest cavern, a glimmer lamp whose beam cuts the dark"),
    ]
    B = []
    k = 1
    for t, s in GW:
        B.append(Entry(f"G5-D{k:02d}", f"Wielkie Dzieło: {t}", 'budowla (do decyzji)', 1, 'P3',
                       building_sheet("GREAT WORK (late-game monument): " + s + "; shown in 3 construction stages side by side (foundations, half-built with scaffolding, finished)",
                                      ["scaffolding pieces", "light / fire / glow shapes of the finished work"]), decision=True, notes="Po grze (40–120 h)."))
        k += 1
    for t, s in [
        ('Krążnica (sala Krążków Królewskich)', "the Hall of Discs: a solemn hall with rows of round niches in the rock, each holding a stone memory disc, a central pedestal where a disc projects a glowing memory"),
        ('Sala Tronowa', "the Throne Hall of the old kingdom, reclaimed: a stone throne under a carved six-petal rosette, broken banners, a black-gold crown in a niche (whispering)"),
        ('Pracownia Wynalazków (gnomy)', "the gnomes' Invention Workshop: glass-and-copper chaos of tubes, coils, lenses, a test bench with scorch marks, a prototype on a stand"),
        ('Ściana Szychty', "the Wall of the Shift: a timber-and-stone memorial wall in a mine gallery with carved name boards (draw marks only, no letters), extinguished helmet lamps hung below"),
        ('Kapliczka Skarbnika i kaplica solna', "a miners' shrine: a niche carved in rock salt with a small figure of a mine spirit holding a lamp and a key, candles, salt chandelier"),
        ('Osadnik na odpadach huty', "a settling pond below a smelter: stepped stone basins with sludge, a wooden sluice, clearer water flowing to a stream"),
        ('Święto Lampy — dekoracje', "decorations for the miners' Feast of the Lamp: strings of small lamps, woven banners with lamps and keys, garlands of fir, a festive table"),
    ]:
        B.append(Entry(f"G5-D{k:02d}", t, 'lokacja / rekwizyt (do decyzji)', 1, 'P3', building_sheet("ROOM OR PROP: " + s), decision=True))
        k += 1
    E['G5-budowle'] = B

    # ------------------------------------------------------------ interface (code or image?)
    U = []
    k = 1
    sheets = [
        ('Herby frakcji i ludów', ["Crown: a crimson shield with a six-petal rosette under a small crown", "Scales Brotherhood: a brass balance scale on green",
                                   "Choir of the Deep (Guardians): concentric white wave rings on grey", "Root-folk: intertwined roots with an amber drop on moss green",
                                   "Inventors' Convent (gnomes): a lens and a cog on verdigris", "Ash-folk: a black flame with a red rim on ash grey",
                                   "River-plain duchy: a blue river and a golden ear of grain", "Underdeep goblins: a pair of huge eyes in darkness"]),
        ('Mierniki fabularne', ["Awakening: a black flame rising from a red crack", "Mountain Bill (debt): a sealed document with a balance", "Authority: a hammer under a rosette",
                                "Trust: two hands clasped", "Loyalty: a hand on the heart with a shield", "Greed: a black-gold crown with grasping fingers",
                                "Wildness (druid): a dwarf face half turning into a bear", "Dread: a trembling eye in the dark"]),
        ('Zagrożenia biomów 1/2', ["night predators: wolf eyes in the dark", "raids: a goblin spear", "darkness: an extinguished lamp", "cave-ins: falling rocks",
                                   "hard rock: a chipped pick on granite", "flooding: rising water in a tunnel", "spores: a puff of spores", "poison: a dripping fang"]),
        ('Zagrożenia biomów 2/2', ["deep water: a diving helmet under waves", "cold: a snowflake on crystal", "heat: a thermometer-like flame", "lava: a lava drop",
                                   "fumes: a green vapour cloud", "dread: a cracked mask", "constructs: a hexagonal lens eye", "the awakening fire: a black flame"]),
        ('Kategorie budowli i stany badań', ["core: a hearth", "living: a bed", "food: a tankard and bread", "production: an anvil", "research: an open book",
                                             "logistics: a mine cart", "power: a water wheel", "defense: a shield on a tower", "research node hidden: a sealed slate tile",
                                             "research node discovered: a lit tile", "research node done: a tile with a rosette", "key resource locked: a padlock on an ore"]),
        ('Statusy postaci', ["poisoned", "freezing", "burning", "soaked", "bleeding", "stunned", "buried under rock", "drunk and happy", "inspired by song",
                             "exhausted", "starving", "in darkness"]),
        ('Role finału i zakończenia', ["Seal Singer: rings of song over a seal", "Shaft Guide: a lantern in a shaft", "Second Squad Leader: a banner", "Line at the Gate: shields in a row",
                                       "Survivors' Escort: a family led by a lamp", "ending Lullaby: a sleeping flame in rings", "ending Extinguishing: a cold anvil", "ending Crown of Fire: a burning black crown"]),
        ('Herby biomów', ["Foothills: pine on a hill", "Limestone Ledges: layered cream rock", "Granite Roots: salmon granite with roots", "Fungal Grottos: a glowing mushroom",
                          "Sunken Deep: waves over a cave", "Crystal Depths: a cyan crystal", "Magma Belt: a lava drop", "Ancient Deep: a hexagonal rune", "Heart of the Mountain: a crimson heart-stone"]),
        ('Znaki mapy mierniczego', ["hearth", "storehouse", "quarters", "workshop", "smelter", "pump", "lift", "danger", "boss lair", "memory disc", "unexplored hatch", "ore vein"]),
        ('Bóstwa Panteonu i rodzaje Krążków', ["Swarg the Smith: a hammer over a six-petal rosette", "the Mine Spirit: a miner's lamp and a key", "Wet Mother: roots with an amber drop",
                                               "Mara: a white crystal", "Father of Embers: a black flame with a red rim", "royal memory disc (crown on a disc)",
                                               "ancients' disc (rings on slate)", "guardians' disc (wave rings)", "Ash-folk disc (ember)", "personal disc (a small lamp)"]),
        ('Kursory i wskaźniki', ["pointer: a small iron pick", "dig cursor", "build cursor", "no-entry cursor", "selection ring", "waypoint flag"]),
    ]
    for t, sy in sheets:
        U.append(Entry(f"G5-U{k:02d}", f"UI: {t}", 'UI (do decyzji)', 1, 'P3', ui_sheet(sy), decision=True))
        k += 1
    E['G5-ui'] = U

    # ------------------------------------------------------------ story illustrations and release art
    I = []
    k = 1
    scenes = [
        ('Ilustracja główna (key art)', 'P2', "the old one-eyed dwarf king with a crowned miner's helmet and a war hammer leading a small party of dwarves and a gnome into the glowing cross-section of a mountain; above them the surface at dusk, below them warm lit halls, deeper still cold crystal, lava and a black flame with a crimson rim waiting at the bottom; strong silhouettes, room for a title at the top (no letters)", '16:9'),
        ('Tło menu głównego', 'P2', "a quiet cross-section of the dwarf colony at night: the hearth hall glowing warm in the middle, ladders and lamps, the dark mountain mass around it, a faint red pulse in the deep rift; calm, inviting, empty space on the left for menu buttons (no letters)", '16:9'),
        ('Ekran ładowania: Akt I „Powrót”', 'P3', "the expedition wagon arriving at the foot of the mountain at dawn, the old king looking up at the mountain he left as a boy", '16:9'),
        ('Ekran ładowania: Akt II „Pieczęć”', 'P3', "a round hexagon-patterned stone seal in a vertical rift, dwarves, singers and gnomes with a drill arguing before it", '16:9'),
        ('Ekran ładowania: Akt III „Pamięć”', 'P3', "a raft with lamps on an underground sea above a flooded archive of glowing memory discs", '16:9'),
        ('Ekran ładowania: Akt IV „Popiół”', 'P3', "a dome of cooled black lava with ember-lit windows, ash-grey dwarves in chains looking up", '16:9'),
        ('Ekran ładowania: Akt V „Serce”', 'P3', "the party at the Heart Gate, a featureless stone giant stepping aside, crimson glow and a black flame beyond", '16:9'),
        ('Wizja Krążka: Noc Czarnego Płomienia', 'P2', "a memory as a glowing vision: a boys' choir of young dwarves singing in a tunnel while a black flame with a crimson rim climbs a rift below; the highest voice belongs to a 9-year-old boy; tunnels collapse in rings of song, sealing people below", '16:9'),
        ('Wizja Krążka: Wielkie Zgaśnięcie', 'P2', "a memory as a glowing vision: an ancient civilisation of seamless black-slate towers and singing pillars, every light going out in one night as a black flame rises", '16:9'),
        ('Wizja Krążka: Pierwszy Wybór', 'P2', "a memory as a glowing vision: tall featureless living-stone guardians kneeling in a ring forge and rising as the first dwarves of flesh, while one stone guardian stays standing apart", '16:9'),
        ('Wizja Krążka: budowa maszyny-góry', 'P3', "a memory as a glowing vision: the ancients carving the mountain into a machine: a heat chimney rift, a huge anvil siphon, chord pillars humming", '16:9'),
        ('Wizja Krążka: katastrofa Szkłodołu', 'P3', "a memory as a glowing vision: a glass-and-copper gnome city poisoned by silvery mercury fog after a spark engine explodes, a young gnome woman with five-lens goggles fleeing with notes", '16:9'),
        ('Wizja Krążka: wygnanie', 'P3', "a memory as a glowing vision: dwarf refugees leaving the mountain in winter onto a river plain, merchants with scales handing out bread for signed pledges", '16:9'),
        ('Wizja Krążka: Krążek Gostomira — spowiedź', 'P2', "a memory as a glowing vision: the old king, much younger, kneeling at a collapsed tunnel mouth, singing with tears, knowing people are trapped behind", '16:9'),
        ('Zakończenie „Kołysanka”', 'P2', "epilogue: the black flame sleeping inside rings of song in the heart of the mountain, a singer's voice woven into the seal as a light thread, the colony above at peace", '16:9'),
        ('Zakończenie „Zgaszenie”', 'P2', "epilogue: the heart of the mountain cooling to grey, the black flame gone, freed Ash-folk walking up into daylight, magma turbines going still", '16:9'),
        ('Zakończenie „Korona Żaru”', 'P2', "epilogue: a ruler on the throne wearing a black-gold crown wrapped in black flame, the hall rich and darkening, companions walking away", '16:9'),
        ('Plansza epilogu: los towarzysza (szablon)', 'P3', "epilogue card composition: a single dwarf companion portrait-scene in a vertical panel with a decorative wooden frame, a scene of their later life behind them; leave the lower third empty for text (no letters)", '3:4'),
        ('Ikona aplikacji (Windows, macOS, Android)', 'P2', "a square app icon: a brass miner's lamp with a warm flame in front of a dark mountain cross-section, bold silhouette, readable at 48 px, no letters", '1:1'),
        ('Baner instalatora i strony demo', 'P3', "a wide banner: a row of dwarves with lamps walking into a mountain tunnel, warm light inside, cold dusk outside, empty space on the right for the title (no letters)", '21:9'),
    ]
    for t, prio, s, ratio in scenes:
        I.append(Entry(f"G5-I{k:02d}", t, 'ilustracja', 1, prio, scene(s, ratio),
                       attach="wybrane karty tożsamości postaci, które występują w scenie (G1/G3/G4)",
                       notes=("Wizje Krążków to obrazy odtwarzane w Krążnicy i w terenie; pozostałe ~40 Krążków zostaje przy dźwięku i ogólnym efekcie świetlnym (do decyzji)." if 'Krążka' in t else None)))
        k += 1
    E['G5-ilustracje'] = I
    return E
