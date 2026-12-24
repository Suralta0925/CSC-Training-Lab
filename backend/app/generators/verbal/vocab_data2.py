"""More A1 data: affixes, roots, connotation, figurative language, Filipino vocabulary, context clues."""

# affix -> (meaning, example words). Examples contain the affix in the stated sense.
PREFIXES = {
    "un-": ("not", ["unhappy", "unfair", "unlock", "unclear", "unable"]), "re-": ("again", ["rewrite", "rebuild", "reread", "replay", "redo"]),
    "pre-": ("before", ["preview", "prepay", "preheat", "prehistoric", "preschool"]), "post-": ("after", ["postwar", "postpone", "postscript", "postgraduate"]),
    "mis-": ("wrongly", ["misspell", "misread", "misplace", "mislead", "misuse"]), "dis-": ("opposite of, apart", ["disagree", "dislike", "disobey", "disappear", "dishonest"]),
    "non-": ("not, without", ["nonsense", "nonstop", "nonfiction", "nonliving"]), "anti-": ("against", ["antiwar", "antibiotic", "antisocial", "antifreeze"]),
    "over-": ("too much", ["overwork", "overeat", "overcook", "overpay"]), "sub-": ("under, below", ["submarine", "subway", "subtitle", "substandard"]),
    "inter-": ("between", ["international", "interact", "intercity", "interchange"]), "trans-": ("across", ["transport", "transfer", "transatlantic", "transform"]),
    "super-": ("above, beyond", ["superhuman", "supermarket", "supersonic", "superstar"]), "semi-": ("half", ["semicircle", "semifinal", "semiannual"]),
    "bi-": ("two", ["bicycle", "bilingual", "biweekly", "binocular"]), "tri-": ("three", ["triangle", "tricycle", "triplet", "trilogy"]),
    "mono-": ("one", ["monolingual", "monorail", "monotone", "monologue"]), "multi-": ("many", ["multicolor", "multipurpose", "multimedia", "multilingual"]),
    "co-": ("together, with", ["cooperate", "coexist", "coauthor", "coworker"]), "ex-": ("former", ["ex-president", "ex-husband", "ex-champion"]),
    "fore-": ("before, in front", ["forecast", "foresee", "foreword", "forehead"]), "auto-": ("self", ["autograph", "automobile", "autobiography", "automatic"]),
    "micro-": ("very small", ["microscope", "microchip", "microwave", "microfilm"]), "de-": ("remove, reverse", ["defrost", "deactivate", "decode", "dehydrate"]),
    "under-": ("too little, below", ["underpay", "undercook", "underground", "underline"]), "mid-": ("middle", ["midnight", "midway", "midterm", "midyear"]),
}
SUFFIXES = {
    "-able": ("capable of being", ["readable", "washable", "breakable", "comfortable"]), "-less": ("without", ["careless", "hopeless", "homeless", "fearless"]),
    "-ful": ("full of", ["careful", "helpful", "joyful", "thankful"]), "-ness": ("state or quality of", ["kindness", "happiness", "darkness", "sadness"]),
    "-ment": ("act or result of", ["payment", "movement", "enjoyment", "agreement"]), "-er": ("one who", ["teacher", "singer", "worker", "driver"]),
    "-ist": ("one who practices", ["artist", "scientist", "pianist", "novelist"]), "-ology": ("study of", ["biology", "geology", "psychology", "zoology"]),
    "-ify": ("to make", ["simplify", "purify", "clarify", "beautify"]), "-tion": ("act or process of", ["creation", "decoration", "invention", "collection"]),
    "-hood": ("state or time of being", ["childhood", "neighborhood", "adulthood", "brotherhood"]), "-ship": ("state, skill or relationship", ["friendship", "leadership", "partnership", "citizenship"]),
    "-ous": ("full of, having", ["dangerous", "famous", "joyous", "poisonous"]), "-ly": ("in a certain manner", ["quickly", "slowly", "happily", "carefully"]),
    "-ward": ("in the direction of", ["homeward", "forward", "backward", "upward"]), "-ize": ("to make or become", ["modernize", "organize", "memorize", "legalize"]),
    "-less2": ("", []),
}
del SUFFIXES["-less2"]

# root -> (meaning, example words containing the root in that sense)
ROOTS = {
    "port": ("carry", ["transport", "export", "portable", "import", "porter"]), "dict": ("say, speak", ["dictate", "predict", "contradict", "dictionary", "verdict"]),
    "scrib": ("write", ["describe", "scribble", "subscribe", "prescribe", "inscribe"]), "spect": ("look, see", ["inspect", "spectator", "respect", "perspective", "spectacle"]),
    "aud": ("hear", ["audio", "audience", "auditorium", "audible", "audition"]), "bio": ("life", ["biology", "biography", "biodegradable", "antibiotic"]),
    "geo": ("earth", ["geology", "geography", "geometry", "geothermal"]), "graph": ("write, draw", ["autograph", "photograph", "paragraph", "telegraph", "graphic"]),
    "phon": ("sound", ["telephone", "microphone", "symphony", "phonics", "saxophone"]), "tele": ("far", ["telephone", "television", "telescope", "telegraph"]),
    "chron": ("time", ["chronological", "chronic", "synchronize", "chronicle"]), "aqua": ("water", ["aquarium", "aquatic", "aqueduct", "aquamarine"]),
    "cred": ("believe", ["credible", "incredible", "credit", "credentials", "credulous"]), "duc": ("lead", ["conduct", "educate", "introduce", "produce", "deduce"]),
    "ject": ("throw", ["reject", "inject", "project", "eject", "object"]), "rupt": ("break", ["interrupt", "erupt", "bankrupt", "corrupt", "rupture"]),
    "struct": ("build", ["construct", "structure", "destruction", "instruct", "obstruct"]), "tract": ("pull, drag", ["tractor", "attract", "extract", "subtract", "distract"]),
    "voc": ("call, voice", ["vocal", "advocate", "vocabulary", "vocation", "convocation"]), "vert": ("turn", ["convert", "reverse", "invert", "divert", "revert"]),
    "terr": ("land, earth", ["territory", "terrain", "terrace", "terrestrial", "subterranean"]), "therm": ("heat", ["thermometer", "thermal", "thermostat", "thermos"]),
    "photo": ("light", ["photograph", "photosynthesis", "photon", "photocopy"]), "psych": ("mind", ["psychology", "psychic", "psychiatrist", "psyche"]),
    "ped": ("foot", ["pedal", "pedestrian", "centipede", "pedicure"]), "mort": ("death", ["mortal", "mortuary", "immortal", "mortality"]),
    "jur": ("law, swear", ["jury", "jurist", "jurisdiction", "perjury"]), "lum": ("light, shine", ["illuminate", "luminous", "lumen", "luminary"]),
    "omni": ("all", ["omnipotent", "omnivore", "omnipresent", "omniscient"]), "sens": ("feel", ["sensitive", "sensation", "sensible", "sensory"]),
    "spir": ("breathe", ["inspire", "respiration", "expire", "spirit", "perspire"]), "temp": ("time, timing", ["temporary", "contemporary", "tempo", "temporal"]),
    "man": ("hand", ["manual", "manufacture", "manuscript", "manicure", "manipulate"]), "cap": ("take, seize", ["capture", "captive", "capable", "capacity"]),
    "fin": ("end", ["finish", "final", "finite", "infinite", "finale"]), "ben": ("good", ["benefit", "benevolent", "beneficial", "benefactor"]),
    "mal": ("bad", ["malfunction", "malnutrition", "malice", "malignant"]), "pop": ("people", ["popular", "population", "populate", "populace"]),
    "urb": ("city", ["urban", "suburb", "urbanize", "suburban"]), "hydr": ("water, moisture", ["hydrant", "hydrate", "hydroelectric", "dehydrate"]),
    "mit": ("send", ["transmit", "submit", "permit", "commit", "emit"]), "pel": ("drive, push", ["propel", "expel", "compel", "repel", "dispel"]),
    "flu": ("flow", ["fluid", "fluent", "influence", "fluctuate"]), "gen": ("birth, kind", ["generate", "generation", "genesis", "genetic"]),
    "vis": ("see", ["visible", "vision", "television", "revise", "visual"]), "fac": ("make, do", ["factory", "manufacture", "facility", "faculty"]),
}
# a few words contain a root's letters without the root's meaning; never used as distractors for that root
ROOT_LOOKALIKES = {"port": ["report", "support", "important", "sport", "airport", "opportunity", "portion", "deport"], "man": ["many", "woman", "human", "manner", "mango", "demand", "command", "remand"],
                   "cap": ["cap", "escape", "capital", "caption", "cape", "capsule"], "fin": ["find", "fine", "finger", "final", "fin"], "gen": ["general", "gentle", "gender", "genius", "gently"],
                   "pop": ["pope", "poppy", "popcorn"], "mit": ["mitten", "permit"], "vis": ["visit", "visa", "advise", "devise", "supervise"], "fac": ["face", "facet", "fact"],
                   "ped": ["speed", "stopped", "helped", "pedal"], "terr": ["terrible", "terrific", "terrier", "terror"], "bio": ["biopsy"], "mal": ["mall", "male", "malt", "malaria"],
                   "flu": ["flush", "flute", "flurry", "flunk"], "ben": ["bench", "bend", "benign"], "temp": ["tempt", "temple", "temper", "temptation", "attempt"], "mort": ["mortgage"],
                   "aud": ["audit", "audacity", "applaud", "fraud", "laud", "laudable"], "cred": [], "pel": ["pelican", "pellet", "pelvis", "compelling", "expel"], "dict": [],
                   "geo": [], "tele": ["intellect"], "photo": [], "lum": ["plum", "plumber", "slumber", "volume", "lumber"], "spir": [], "urb": ["disturb", "turbine", "suburb"],
                   "mon": [], "sens": ["sense", "nonsense"], "ject": [], "vert": ["advert", "advertise", "avert"], "jur": ["injure", "injury"]}

# (neutral, positive, negative): same basic meaning, different feeling
CONNOTE = [
    ("thin", "slender", "skinny"), ("old", "mature", "ancient"), ("cheap", "affordable", "stingy"), ("curious", "inquisitive", "nosy"), ("confident", "self-assured", "arrogant"),
    ("determined", "persistent", "stubborn"), ("quiet", "calm", "timid"), ("child", "youngster", "brat"), ("smell", "fragrance", "stench"), ("talkative", "friendly", "chatty"),
    ("small", "cozy", "cramped"), ("careful", "cautious", "paranoid"), ("slow", "relaxed", "sluggish"), ("proud", "dignified", "conceited"), ("plain", "simple", "dull"),
    ("laugh", "chuckle", "cackle"), ("walk", "stroll", "stagger"), ("look", "gaze", "stare"), ("carefree", "easygoing", "careless"), ("fat", "plump", "obese"),
]

# type -> sentences that clearly use only that device
FIGURES = {
    "simile": ["Her smile was as bright as the morning sun.", "The soldier fought like a lion.", "The baby slept like a log.", "He ran as fast as the wind.", "The classroom was as quiet as a library at midnight."],
    "metaphor": ["The city is a jungle of steel and glass.", "The world is a stage.", "Her voice was music to the audience.", "The classroom was a zoo before the teacher arrived.", "Life is a long road with many turns."],
    "personification": ["The wind sang a sad song through the empty hall.", "The old house watched silently as the storm arrived.", "The sun smiled on the farmers as they planted rice.", "The flowers danced in the gentle breeze.", "The clock crept slowly toward noon."],
    "hyperbole": ["I have told you a million times to close the door.", "This bag weighs a ton.", "I am so hungry that I could eat a horse.", "She waited forever for the bus.", "The line at the bank was a mile long."],
    "alliteration": ["Peter picked a peck of pickled peppers.", "The silly snake slid silently south.", "Brave Ben bought big blue balloons.", "She sells seashells by the seashore.", "Mary made moist muffins on Monday."],
    "onomatopoeia": ["The bees buzzed around the flowers.", "The thunder boomed and the dishes clattered.", "The bacon sizzled in the pan.", "The door slammed with a loud bang.", "Water dripped, plop, plop, into the pail."],
    "oxymoron": ["It was a bittersweet farewell.", "The room was filled with a deafening silence.", "He ordered jumbo shrimp for lunch.", "The party ended in controlled chaos.", "He is a wise fool."],
    "understatement": ["After the typhoon flattened the town, he called it a bit of wind.", "The marathon runner said the twenty-six miles were a little tiring.", "Losing everything in the flood was a minor inconvenience, she joked."],
}
FIG_DEF = {"simile": "compares two things using “like” or “as”", "metaphor": "says one thing is another without “like” or “as”", "personification": "gives human actions or feelings to a non-human thing",
           "hyperbole": "uses deliberate exaggeration", "alliteration": "repeats the same beginning sound in nearby words", "onomatopoeia": "uses words that imitate sounds",
           "oxymoron": "joins two contradictory words", "understatement": "deliberately makes something seem less important than it is"}

# Filipino word -> English meaning
FIL_WORDS = {
    "mabait": "kind", "matulungin": "helpful", "masipag": "hardworking", "matapat": "honest", "tamad": "lazy", "mahiyain": "shy", "malinis": "clean", "maganda": "beautiful",
    "mabilis": "fast", "mabagal": "slow", "malaki": "big", "maliit": "small", "mataas": "high", "mababa": "low", "malamig": "cold", "mainit": "hot", "masaya": "happy",
    "malungkot": "sad", "galit": "angry", "pagod": "tired", "gutom": "hungry", "uhaw": "thirsty", "bayan": "town", "mamamayan": "citizen", "tungkulin": "duty",
    "karapatan": "right", "batas": "law", "kapayapaan": "peace", "kalayaan": "freedom", "pagkakaisa": "unity", "paaralan": "school", "guro": "teacher", "aklat": "book",
    "kaibigan": "friend", "kapitbahay": "neighbor", "umaga": "morning", "gabi": "night", "tanghali": "noon", "mayaman": "rich", "matapang": "brave",
    "duwag": "coward", "tama": "correct", "mali": "wrong", "marumi": "dirty", "maaga": "early", "tahimik": "quiet", "maingay": "noisy", "matalino": "intelligent",
    "bata": "child", "matanda": "old person", "pamahalaan": "government", "ilog": "river", "bundok": "mountain", "dagat": "sea", "hangin": "wind", "ulan": "rain",
}
# word pairs (opposites) and (synonyms) in Filipino
FIL_OPPOSITES = [("mabilis", "mabagal"), ("mataas", "mababa"), ("malaki", "maliit"), ("masaya", "malungkot"), ("mayaman", "mahirap"), ("matapang", "duwag"), ("tama", "mali"),
                 ("malinis", "marumi"), ("maaga", "huli"), ("tahimik", "maingay"), ("mainit", "malamig"), ("masipag", "tamad"), ("umaga", "gabi"), ("bata", "matanda")]
FIL_SYNONYMS = [("maganda", "marikit"), ("masaya", "maligaya"), ("tahimik", "payapa"), ("matalino", "marunong"), ("mabilis", "matulin"), ("matapat", "tapat"), ("mahirap", "dukha"),
                ("matulungin", "matulungin"), ]
FIL_SYNONYMS.pop()
# sawikain (idioms): expression -> meaning (in Filipino)
SAWIKAIN = [
    ("balat-sibuyas", "madaling magtampo o mapikon"), ("butas ang bulsa", "walang pera"), ("ilaw ng tahanan", "ina"), ("haligi ng tahanan", "ama"), ("kapit-tuko", "mahigpit ang kapit"),
    ("bukas-palad", "mapagbigay"), ("makapal ang mukha", "walang hiya"), ("itaga sa bato", "tiyak at maaasahan"), ("nagbibilang ng poste", "walang trabaho"),
    ("pusong bato", "walang awa"), ("tulog-mantika", "mahimbing matulog"), ("ahas", "taksil o traidor"), ("bahag ang buntot", "duwag"), ("anak-pawis", "mahirap o manggagawa"),
    ("matalas ang ulo", "matalino"), ("mababaw ang luha", "madaling umiyak"), ("kusang-palo", "kusa o walang utos"),
]

# words for context-clue items: (word, meaning, example-clue sentence, inference-clue sentence)
CLUES = [
    ("frugal", "careful about spending money", "Maria is frugal; she brings baon, reuses bags, and never buys things she does not need.", "Because Maria is frugal, she saves a part of every allowance and spends only on necessities."),
    ("meticulous", "very careful about small details", "The clerk was meticulous, checking every date, name, and figure on each form twice.", "The meticulous accountant never made a mistake because she verified every small detail."),
    ("reluctant", "unwilling", "Ben was reluctant to speak, so he looked at the floor and only nodded when asked.", "He was reluctant to join the debate, so the coach had to persuade him for an hour."),
    ("abundant", "plentiful", "Fruit was abundant in the market: mangoes, bananas, and papayas filled every stall.", "After the rainy season, water was abundant, and the dam was full to the top."),
    ("scarce", "hard to find, in short supply", "Clean water was scarce in the village; families walked miles and lined up for a single pail.", "Because jobs were scarce, hundreds of applicants lined up for ten openings."),
    ("generous", "willing to give freely", "Mrs. Reyes is generous; she donates food, clothes, and money to the poor every month.", "The generous donor gave half of her salary to the scholarship fund."),
    ("tedious", "long and boring", "The work was tedious, such as copying hundreds of names by hand into a notebook.", "Filing the old records was tedious, and the staff yawned through the whole afternoon."),
    ("ambiguous", "having more than one possible meaning", "The sign was ambiguous; “Visitors may not park here” could mean no parking at all or no parking for visitors only.", "Because the directions were ambiguous, the two drivers understood them in different ways."),
    ("candid", "honest and direct", "The manager was candid, saying plainly that the project had failed and who was responsible.", "I prefer a candid friend who tells me the truth even when it is uncomfortable."),
    ("diligent", "hardworking and careful", "The diligent student reviews her notes daily, finishes every assignment, and asks questions.", "Because he is diligent, he finished the report early and checked it twice."),
    ("hostile", "unfriendly and aggressive", "The crowd was hostile, shouting at the speaker and throwing paper at the stage.", "The hostile neighbor refused to greet anyone and glared at every visitor."),
    ("obsolete", "no longer used because newer things replaced it", "Typewriters are now obsolete, replaced by computers and printers.", "The old software became obsolete, so the office switched to a newer system."),
    ("vivid", "clear and strongly felt", "Her description was vivid: we could see the red roofs, smell the bread, and hear the church bells.", "The writer's vivid details made the scene feel real to every reader."),
    ("prudent", "wise and careful about the future", "It is prudent to save part of your salary, to buy insurance, and to avoid risky loans.", "The prudent investor kept some savings for emergencies."),
    ("tranquil", "calm and peaceful", "The lake was tranquil; no wind stirred the water and no sound broke the silence.", "After the noisy city, the tranquil village was a relief."),
    ("eloquent", "able to speak clearly and effectively", "The eloquent speaker moved the audience with clear words, strong images, and perfect timing.", "Her eloquent speech persuaded the council to approve the project."),
    ("fragile", "easily broken", "The glass vase is fragile; a small bump, a light drop, or a firm squeeze can break it.", "Handle the fragile package with care because it breaks easily."),
    ("humble", "not proud, modest", "He is humble; though he won the award, he thanked his teachers and refused to boast.", "The humble champion credited his team for the victory."),
    ("persistent", "continuing despite difficulty", "She was persistent; she failed the exam twice but kept studying and took it again.", "The persistent salesman kept calling until the customer finally agreed."),
    ("vague", "not clear or definite", "His answer was vague, such as “maybe sometime later” without a date, a place, or a reason.", "Because the instructions were vague, no one knew what to do."),
    ("novice", "a beginner", "As a novice, he needed help with the basics, such as turning on the machine.", "The novice driver kept stalling the car because he had just started learning."),
    ("lethargic", "lacking energy, sluggish", "After the heavy lunch, he felt lethargic and could barely keep his eyes open.", "The lethargic dog lay in the corner all day and did not even lift its head."),
    ("concise", "short but complete", "Her report was concise, covering the whole project in one clear page.", "He gave a concise answer that said everything in a few words."),
    ("lenient", "not strict", "The teacher was lenient, such as allowing extra days for late papers and not scolding anyone.", "The lenient judge gave only a light punishment."),
    ("enormous", "very large", "The enormous ship was longer than three football fields and taller than a building.", "An enormous crowd filled the plaza, with thousands of people squeezed together."),
]
