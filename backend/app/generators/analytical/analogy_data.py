"""Hand-written word tables for C1 verbal analogies.

Rules the tests enforce:
- inside one table no word appears twice (so a distractor taken from another pair is never also a right answer);
- chains and scales contain each word once, and no word is shared between two chains of the same leaf.

Each pair is (first word, second word) and reads left to right in the relationship named by the leaf.
Chains and scales are listed in their natural order (earliest first, weakest first).
"""

SYNONYMS = [
    ("happy", "glad"), ("quick", "rapid"), ("begin", "commence"), ("end", "conclude"),
    ("smart", "intelligent"), ("brave", "fearless"), ("buy", "purchase"), ("tired", "weary"),
    ("rich", "wealthy"), ("angry", "mad"), ("error", "mistake"), ("silent", "quiet"),
    ("huge", "enormous"), ("shut", "close"), ("assist", "help"), ("choose", "select"),
    ("answer", "reply"), ("afraid", "scared"), ("small", "little"), ("rubbish", "garbage"),
    ("trip", "journey"), ("vacant", "empty"), ("ancient", "old"), ("fix", "repair"),
    ("talk", "speak"), ("leave", "depart"), ("beautiful", "gorgeous"), ("honest", "truthful"),
]

ANTONYMS = [
    ("hot", "cold"), ("day", "night"), ("open", "closed"), ("rich", "poor"), ("love", "hate"),
    ("success", "failure"), ("brave", "cowardly"), ("young", "old"),
    ("early", "late"), ("strong", "weak"), ("wet", "dry"), ("full", "empty"), ("fast", "slow"),
    ("true", "false"), ("friend", "enemy"), ("accept", "reject"),     ("arrive", "depart"), ("generous", "stingy"), ("public", "private"), ("increase", "decrease"),
    ("forget", "remember"), ("thick", "thin"), ("ascend", "descend"), ("construct", "destroy"),
    ("loud", "faint"), ("clean", "filthy"),
]

# (part, whole). Every part and every whole is unique, and no part belongs to two of the wholes.
PARTS = [
    ("finger", "hand"), ("toe", "foot"), ("page", "book"), ("petal", "flower"), ("pedal", "bicycle"),
    ("key", "keyboard"), ("blade", "knife"), ("sleeve", "shirt"), ("room", "house"),
    ("screen", "television"), ("cockpit", "aircraft"), ("lid", "jar"), ("verse", "poem"),
    ("scene", "play"), ("bristle", "brush"), ("drawer", "cabinet"), ("string", "guitar"),
    ("sail", "boat"), ("nostril", "nose"), ("wing", "bird"), ("fin", "fish"), ("branch", "tree"),
    
]

FUNCTIONS = [
    ("pen", "write"), ("knife", "cut"), ("broom", "sweep"), ("oven", "bake"), ("key", "unlock"),
    ("needle", "sew"), ("scale", "weigh"), ("ruler", "measure"), ("shovel", "dig"),
    ("lamp", "illuminate"), ("fan", "cool"), ("kettle", "boil"), ("comb", "untangle"),
    ("pump", "inflate"), ("compass", "navigate"), ("microscope", "magnify"), ("brake", "stop"),
    ("filter", "strain"), ("magnet", "attract"), ("mirror", "reflect"), ("dictionary", "define"),
    ("soap", "wash"), ("umbrella", "shelter"), ("eraser", "erase"),
]

CAUSES = [
    ("fire", "smoke"), ("rain", "flood"), ("practice", "improvement"), ("exercise", "fitness"),
    ("virus", "infection"), ("earthquake", "tsunami"), ("recklessness", "accident"), ("drought", "famine"),
    ("insult", "anger"), ("kindness", "gratitude"), ("moisture", "mold"), ("lightning", "thunder"),
    ("cold", "shivering"), ("sleeplessness", "fatigue"), ("pollution", "smog"),
    ("overexposure", "sunburn"), ("saving", "wealth"), ("erosion", "landslide"),
]

TOOL_USERS = [
    ("scalpel", "surgeon"), ("hammer", "carpenter"), ("gavel", "judge"), ("telescope", "astronomer"),
    ("baton", "conductor"), ("ladle", "chef"), ("chalk", "teacher"), ("plow", "farmer"),
    ("net", "fisherman"), ("wrench", "mechanic"), ("brush", "painter"), ("loom", "weaver"),
    ("needle", "tailor"), ("camera", "photographer"), ("hose", "firefighter"), ("anvil", "blacksmith"),
    ("razor", "barber"), ("pickaxe", "miner"), ("whistle", "referee"),
]

WORKPLACES = [
    ("teacher", "school"), ("surgeon", "operating room"), ("chef", "kitchen"), ("judge", "courtroom"),
    ("pilot", "cockpit"), ("farmer", "field"), ("librarian", "library"), ("actor", "stage"),
    ("barber", "barbershop"), ("mechanic", "garage"), ("baker", "bakery"), ("scientist", "laboratory"),
    ("sailor", "ship"), ("miner", "mine"), ("priest", "church"), ("painter", "studio"),
    ("cashier", "checkout"), ("pharmacist", "drugstore"), ("referee", "arena"),
]

CHARACTERISTICS = [
    ("ice", "cold"), ("sugar", "sweet"), ("lemon", "sour"), ("fire", "hot"), ("feather", "light"),
    ("rock", "hard"), ("sandpaper", "rough"), ("glue", "sticky"), ("glass", "fragile"),
    ("needle", "sharp"), ("pillow", "soft"), ("blood", "red"), ("soot", "black"), ("grass", "green"),
    ("ant", "tiny"), ("cheetah", "fast"), ("turtle", "slow"), ("rubber", "elastic"),
    ("oil", "greasy"), ("pepper", "spicy"), ("elephant", "huge"), 
]

CATEGORIES = [
    ("fruit", "mango"), ("vehicle", "jeepney"), ("bird", "eagle"), ("tree", "narra"),
    ("language", "Tagalog"), ("fish", "bangus"), ("metal", "iron"), ("color", "blue"),
    ("instrument", "guitar"), ("vegetable", "carrot"), ("mammal", "whale"), ("sport", "basketball"),
    ("continent", "Asia"), ("flower", "sampaguita"), ("planet", "Mars"), ("gem", "ruby"),
    ("grain", "rice"), ("furniture", "table"), ("clothing", "jacket"), ("beverage", "coffee"),
    ("shape", "triangle"), ("reptile", "crocodile"), ("island group", "Visayas"), ("dessert", "halo-halo"),
]

# Ordered chains for "Sequence and order". Each word appears in exactly one chain.
CHAINS = {
    "days of the week": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "months of the year": ["January", "February", "March", "April", "May", "June", "July", "August",
                           "September", "October", "November", "December"],
    "life stages": ["infant", "toddler", "child", "teenager", "adult", "senior"],
    "military ranks": ["private", "corporal", "sergeant", "lieutenant", "captain", "major", "colonel", "general"],
    "units of time": ["minute", "hour", "day", "week", "month", "year", "decade", "century"],
    "counting numbers": ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"],
    "planets from the Sun": ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"],
    "colors of the rainbow": ["red", "orange", "yellow", "green", "blue", "indigo", "violet"],
    "units of length": ["millimeter", "centimeter", "meter", "kilometer"],
    "parts of the day": ["dawn", "morning", "noon", "afternoon", "evening", "midnight"],
    "levels of schooling": ["kindergarten", "elementary", "high school", "college", "graduate school"],
    "growth of a plant": ["seed", "seedling", "sapling", "mature tree"],
    "levels of government": ["barangay", "municipality", "province", "region", "nation"],
}

# Scales for "Degree and intensity", weakest first. Each word appears once.
SCALES = {
    "heat": ["warm", "hot", "scorching"],
    "cold": ["cool", "cold", "freezing"],
    "joy": ["pleased", "happy", "ecstatic"],
    "looking": ["glance", "look", "stare"],
    "rainfall": ["drizzle", "rain", "downpour"],
    "wind": ["breeze", "wind", "gale", "hurricane"],
    "tiredness": ["sleepy", "tired", "exhausted"],
    "dislike": ["dislike", "hate", "loathe"],
    "affection": ["like", "love", "adore"],
    "laughter": ["chuckle", "laugh", "roar"],
    "eating": ["nibble", "eat", "devour"],
    "moving": ["walk", "jog", "sprint"],
    "speaking": ["whisper", "talk", "shout", "scream"],
    "size": ["small", "large", "enormous", "colossal"],
    "wetness": ["damp", "wet", "soaked"],
    "fear": ["worry", "fear", "terror"],
    "anger": ["annoyed", "angry", "furious"],
    "quality": ["good", "great", "superb"],
    "hunger": ["peckish", "hungry", "starving"],
    "light": ["dim", "bright", "dazzling"],
}
