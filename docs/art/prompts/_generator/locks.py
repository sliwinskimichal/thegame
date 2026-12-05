# Fixed character descriptions ("LOCK") pasted verbatim into every prompt of that character.
# Names never appear inside prompts (generators like to letter them onto the image).

LOCK = {}

LOCK['gostomir'] = (
    "a very old dwarf king, 321 years old, the last one who remembers the mountain; slightly stooped but proud. "
    "FACE: deep wrinkles, large bulbous nose with a reddish tip, bushy snow-white eyebrows; his LEFT eye is blind - milky white "
    "with a pale vertical scar through the brow and cheek (on the far side in a right-facing profile, visible in 3/4 and front views); "
    "his right eye is small, sharp and grey-blue; a warm, tired, witty look. "
    "BEARD: long snow-white beard reaching the belt, split into three thick braids, each bound with three dark-iron rings; "
    "full white moustache. "
    "HEADGEAR: a battered dark-iron royal miner's helmet: riveted dome with a short neck guard, a thin tarnished-gilt crown band with "
    "six small six-petal rosettes around the rim, a crimson (#A8303A) and white horsehair plume on top, and a small brass miner's "
    "oil lamp fixed on the top-front of the dome. "
    "CLOTHES: a long heavy travelling coat (old Polish zupan cut) of faded oxblood-brown wool (#5A2E2A) reaching the knees, dark brown "
    "fur collar, folk embroidery of dull red and ochre six-petal rosettes on collar and cuffs, a row of brass toggle buttons, patched "
    "at the elbows; wide dark leather belt with a large brass six-petal-rosette buckle; dark grey wool trousers; heavy worn brown "
    "leather boots with iron toe caps. "
    "REGALIA: the Hammer of Memory - a short-hafted war hammer, dark oak haft wrapped in leather, rectangular dark-iron head with a "
    "round socket on its side holding a palm-sized grey stone disc with a spiral groove filled with faintly glowing pale-blue (#6FF0FF) threads."
)

LOCK['dzierzko'] = (
    "a pledged (indentured) miner and former shield captain, 74 years old (young for a dwarf); the broadest shoulders of anyone, "
    "stooped forward, heavy square jaw, broken nose, a burn scar on the right cheek, tired grey eyes, short-cropped dark hair grey at "
    "the temples. BEARD: short dark-brown beard cut square at chest height with one thin braid on the side. "
    "CLOTHES: plain undyed grey canvas work tunic (#6E6A62) with many patches and no colour accent at all, rope belt with an iron ring, "
    "leather knee pads, dark trousers, scuffed boots; a small grey lead debt tag on a cord around his neck; a battered leather miner's "
    "helmet with a pine-splinter holder instead of a lamp. "
    "GEAR: a tall rectangular wooden tower shield (half his width, almost his height) carried on his back, iron-rimmed, with one large "
    "rust-red (#8A4A2A) burnt mark shaped like the figure eight (the only mark allowed in the image); a pickaxe strapped across it like a weapon."
)

LOCK['ludmir'] = (
    "a merchant-banker dwarf, 140 years old, lean for a dwarf and leaning slightly back with calm confidence; high forehead, "
    "combed-back grey-streaked chestnut hair, thin lips, small round wire spectacles, shrewd but kind eyes. "
    "BEARD: neat grey-streaked chestnut beard trimmed into a tidy spade shape, one brass bead at the tip. "
    "CLOTHES: long bottle-green wool coat (#344A40) reaching the shins with many small pockets holding tiny brass scales and weights, "
    "brass buttons, a brass plaque badge shaped like a balance scale on the chest, black felt flat cap, black polished boots; "
    "a brass signet ring. GEAR: a walking cane with a heavy dull-grey lead knob."
)

LOCK['cichoslaw'] = (
    "a quiet brother of the Choir of the Deep (stone-singer monks), about 150 years old, gaunt for a dwarf, calm attentive face, "
    "bald crown with a ring of short grey hair, deep-set eyes. BEARD: long thin grey beard tucked into the belt. "
    "CLOTHES: ankle-length grey wool robe with a wide white collar, hem embroidered with pale grey-blue concentric wave rings, "
    "simple rope belt; a bronze tuning fork hanging on a cord at the belt; a small slate writing tablet; soft felt boots; hood down."
)

LOCK['swietoslawa'] = (
    "the old king's granddaughter, a dwarf woman of 96, with the straightest posture in the colony; sharp, cool, intelligent face, "
    "high cheekbones, no beard, dark chestnut hair in two tight braids coiled around the head under a thin silver substitute diadem "
    "with one small six-petal rosette. CLOTHES: floor-length cherry-wine cloak (#6A3436) with embroidered rosettes along its edge, "
    "fastened with a silver clasp; fitted dark grey-blue kaftan with a row of small silver buttons; soft dark leather boots. "
    "GEAR: a slim dagger in a silver-tipped sheath at the belt (no axe)."
)

LOCK['wolf'] = (
    "a lean mountain wolf of the foothills: shoulder height about two thirds of a dwarf, long legs, deep chest, narrow waist; "
    "grey-brown winter coat with a darker saddle and pale belly, ruff of thick fur on the neck, amber eyes, old scars on the muzzle, "
    "bushy tail; hungry rather than evil."
)

# ---------------------------------------------------------------- role outfits (shared descriptions)
ROLE = {
    'hajer': dict(
        pl='hajer (górnik)',
        m=dict(torso="ochre-brown wool work tunic (#7E6446) with stand-up collar, brass buttons, a narrow band of red-and-ochre rosette embroidery on the collar, wide dark-brown leather belt (#5E4432) with iron buckle",
               lf="tunic skirt front, ochre-brown wool, frayed hem", lb="tunic skirt back with a stiff dark leather miner's rump-guard flap (tylnik) hanging over it",
               up="ochre-brown wool sleeve, patched", fore="ochre-brown sleeve with embroidered cuff", legs="dark grey wool trousers, dusty", boot="heavy brown leather miner's boot",
               extra=["stiff leather rump-guard flap (tylnik) alone, hanging from a strap"]),
        f=dict(torso="ochre-brown wool work dress bodice (#7E6446), fitted, brass buttons, red-and-ochre rosette embroidery on the collar, wide dark-brown leather belt",
               lf="knee-length ochre-brown skirt front, frayed hem", lb="skirt back with the stiff leather rump-guard flap (tylnik) over it",
               up="ochre-brown sleeve, patched", fore="ochre-brown sleeve with embroidered cuff", legs="dark grey wool leggings", boot="heavy brown leather miner's boot",
               extra=["stiff leather rump-guard flap (tylnik) alone", "a blue-and-white folk-patterned headscarf knot (worn under the helmet), alone"]),
    ),
    'ciesla': dict(
        pl='cieśla / budowniczy',
        m=dict(torso="rust-brown wool shirt under a dark leather waistcoat with many small pockets holding wooden wedges, wide belt with a hammer loop",
               lf="short rust-brown tunic skirt front", lb="short tunic skirt back", up="rolled-up rust-brown sleeve", fore="bare forearm with rolled sleeve edge and leather wrist guard",
               legs="brown canvas trousers with knee patches", boot="brown leather boot with laces", extra=["a wooden beam resting on a shoulder pad (shoulder pad alone)"]),
        f=dict(torso="rust-brown wool blouse under a dark leather waistcoat with wedge pockets, wide belt with a hammer loop",
               lf="knee-length brown canvas skirt front, tucked up on one side", lb="skirt back", up="rolled-up sleeve", fore="bare forearm with rolled sleeve and leather wrist guard",
               legs="brown canvas leggings with knee patches", boot="brown laced boot", extra=["leather shoulder pad for carrying beams, alone"]),
    ),
    'kamieniarz': dict(
        pl='kamieniarz',
        m=dict(torso="pale grey linen smock dusted white with stone powder from below, leather belt with a chisel roll", lf="smock front, stone dust", lb="smock back",
               up="pale grey sleeve, dusty", fore="sleeve with leather cuff", legs="grey trousers, white dust on the shins", boot="worn grey-brown boot covered in stone dust",
               extra=["leather chisel roll with wedges, alone (hangs from the belt)"]),
        f=dict(torso="pale grey linen smock-dress, fitted at the waist, dusted with stone powder, leather belt with a chisel roll", lf="skirt front, dusty", lb="skirt back, dusty",
               up="pale grey sleeve", fore="sleeve with leather cuff", legs="grey leggings, dusty", boot="dusty grey-brown boot", extra=["leather chisel roll, alone"]),
    ),
    'kowal': dict(
        pl='hutnik / kowal',
        m=dict(torso="sooty dark-red wool shirt with rolled sleeves under a thick knee-length leather apron (#4A3626) with scorch marks, belt with tongs loop",
               lf="long leather apron front reaching the knees, scorched", lb="short shirt tail at the back", up="sooty dark-red sleeve, rolled up",
               fore="bare muscular forearm with soot, thick leather gauntlet cuff", legs="dark trousers with burn holes", boot="heavy boot with iron-capped toe and leather spats",
               extra=[]),
        f=dict(torso="sooty dark-red wool shirt with rolled sleeves, hair tied back, thick knee-length scorched leather apron", lf="long leather apron front, scorched",
               lb="short skirt back", up="rolled sooty sleeve", fore="bare forearm with soot and leather gauntlet cuff", legs="dark leggings with burn holes",
               boot="heavy iron-capped boot with spats", extra=[]),
    ),
    'tragarz': dict(
        pl='tragarz',
        m=dict(torso="short undyed brown wool jacket with a padded yoke on the shoulders, rope belt", lf="short jacket skirt front", lb="short jacket skirt back",
               up="brown sleeve with padded shoulder", fore="brown sleeve with rope-wrapped wrist", legs="sturdy brown trousers", boot="sturdy boot with wrapped shin bands",
               extra=["porter's carrying frame (nosidło) alone: wooden A-frame 0.5 m wide and 0.7 m tall with shoulder straps, seen from the side"]),
        f=dict(torso="short undyed brown wool jacket with padded shoulder yoke, rope belt", lf="knee-length skirt front", lb="skirt back", up="brown sleeve with padded shoulder",
               fore="sleeve with rope-wrapped wrist", legs="sturdy leggings", boot="sturdy boot with shin wraps", extra=["porter's carrying frame (nosidło) alone, side view"]),
    ),
    'kucharz': dict(
        pl='kucharz / piwowar / rolnik',
        m=dict(torso="oatmeal linen shirt (#8A8270) under a long undyed linen apron with food stains, rolled sleeves", lf="long linen apron front to the shins", lb="short tunic back",
               up="oatmeal rolled sleeve", fore="bare forearm with rolled sleeve", legs="brown trousers", boot="soft brown boot", extra=[]),
        f=dict(torso="oatmeal linen blouse with embroidered rosette collar under a long linen apron, rolled sleeves", lf="long linen apron front over a wool skirt",
               lb="wool skirt back", up="oatmeal rolled sleeve", fore="bare forearm with rolled sleeve", legs="brown leggings", boot="soft brown boot", extra=[]),
    ),
    'wartownik': dict(
        pl='wartownik',
        m=dict(torso="quilted padded gambeson (#5C5448) with vertical stitching, leather belt with a sword frog, small round bronze plaque on the chest",
               lf="quilted gambeson skirt front", lb="quilted gambeson skirt back", up="quilted sleeve", fore="quilted sleeve with leather bracer",
               legs="dark wool trousers with leather knee guards", boot="tall leather boot", extra=[]),
        f=dict(torso="quilted padded gambeson, fitted, with vertical stitching, leather belt", lf="quilted skirt front", lb="quilted skirt back", up="quilted sleeve",
               fore="quilted sleeve with leather bracer", legs="dark leggings with knee guards", boot="tall leather boot", extra=[]),
    ),
    'uczony': dict(
        pl='uczony (kronikarz)',
        m=dict(torso="long dark-blue-grey kaftan (#3E4656) with ink stains, many small buttons, a belt with an ink-pot and a quill case", lf="long kaftan front to the shins",
               lb="long kaftan back", up="kaftan sleeve with ink stains", fore="kaftan sleeve with wide cuff", legs="grey trousers", boot="soft felt boot",
               extra=["small round spectacles alone (side view)"]),
        f=dict(torso="long dark-blue-grey kaftan-dress with ink stains, small buttons, belt with ink-pot and quill case", lf="long kaftan front", lb="long kaftan back",
               up="kaftan sleeve", fore="sleeve with wide cuff", legs="grey leggings", boot="soft felt boot", extra=["small round spectacles alone"]),
    ),
    'zastawny': dict(
        pl='zastawny (Ósma Szychta)',
        m=dict(torso="plain undyed grey canvas tunic (#6E6A62), patched, no colour accent, rope belt, a small grey lead debt tag on a cord at the neck",
               lf="ragged grey tunic skirt front", lb="ragged grey tunic skirt back", up="grey canvas sleeve, torn", fore="grey sleeve with frayed edge",
               legs="dark patched trousers", boot="worn-out boot with a split sole bound by cord", extra=["grey lead debt tag on a cord, alone"]),
        f=dict(torso="plain undyed grey canvas tunic-dress, patched, rope belt, grey lead debt tag on a cord", lf="ragged grey skirt front", lb="ragged grey skirt back",
               up="grey canvas sleeve, torn", fore="grey sleeve with frayed edge", legs="dark patched leggings", boot="worn-out boot bound with cord",
               extra=["grey lead debt tag on a cord, alone"]),
    ),
}
