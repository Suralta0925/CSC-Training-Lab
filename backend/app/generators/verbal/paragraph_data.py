"""A5 paragraph organization data and A2/A4 sentence-structure data."""

# topic: (topic sentence, four supporting details, concluding sentence, two off-topic sentences)
TOPICS = [
    (
        "Reading every day brings many benefits to students.",
        [
            "It improves vocabulary by exposing readers to new words.",
            "It strengthens concentration because the reader must follow a long train of thought.",
            "It develops imagination through stories about faraway places.",
            "It also improves writing, since readers learn how good sentences are built.",
        ],
        "Clearly, a daily habit of reading helps students grow in knowledge and skill.",
        ["The school canteen sells rice meals at a low price.", "Basketball is a popular sport in many towns."],
    ),
    (
        "Recycling helps protect the environment.",
        [
            "It reduces the amount of garbage that ends up in landfills.",
            "It saves raw materials such as wood, metal, and water.",
            "It lowers the energy needed to make new products.",
            "It keeps plastic out of rivers and seas.",
        ],
        "By recycling, every household can help keep the planet clean.",
        ["My cousin plays the guitar in a band.", "Jeepneys are a common form of public transport."],
    ),
    (
        "Regular exercise keeps the body healthy.",
        [
            "It strengthens the heart and improves blood circulation.",
            "It helps a person keep a healthy weight.",
            "It builds strong muscles and bones.",
            "It also reduces stress and improves sleep.",
        ],
        "For these reasons, a little exercise each day is a wise investment in one's health.",
        ["Many people enjoy watching movies on weekends.", "The price of gasoline changes every week."],
    ),
    (
        "Punctuality is an important quality of a public servant.",
        [
            "Arriving on time shows respect for the people being served.",
            "It allows an office to open its services on schedule.",
            "It sets a good example for co-workers.",
            "It prevents delays in the processing of documents.",
        ],
        "Therefore, a public servant who is on time earns the trust of the community.",
        ["The office building has a new coat of yellow paint.", "Many tourists visit the island every summer."],
    ),
    (
        "Families should prepare before a typhoon arrives.",
        [
            "They should store enough drinking water and canned food.",
            "They should charge phones and flashlights ahead of time.",
            "They should keep important documents in a waterproof bag.",
            "They should know the location of the nearest evacuation center.",
        ],
        "With careful preparation, families can stay safe when a typhoon strikes.",
        ["Pandesal is a popular breakfast bread.", "The town festival will be held next month."],
    ),
    (
        "Saving money is a habit that pays off in the long run.",
        [
            "Savings can cover emergencies such as illness or the loss of a job.",
            "Savings can help pay for a child's education.",
            "Savings allow a family to buy a home without heavy debt.",
            "Savings give a family a feeling of security.",
        ],
        "Thus, setting aside even a small amount each month is a wise decision.",
        ["Coconut trees grow along the coast.", "The train station is closed on holidays."],
    ),
    (
        "Voting is a responsibility of every citizen.",
        [
            "It lets citizens choose the leaders who will make decisions for them.",
            "It shows that the people hold the power in a democracy.",
            "It encourages leaders to listen to the needs of the people.",
            "It helps protect the right to speak up about public affairs.",
        ],
        "Every eligible citizen should therefore take part in elections.",
        ["The weather was hot during the holiday.", "Basketball games are shown on television every night."],
    ),
    (
        "Teamwork makes it easier to finish difficult tasks.",
        [
            "Work is divided, so each person has less to do.",
            "Members share ideas, which leads to better solutions.",
            "Members can cover for one another when someone is absent.",
            "Working together builds trust among co-workers.",
        ],
        "In short, a united team can achieve more than one person working alone.",
        ["The new bridge is made of steel.", "Lunch is served at noon in the cafeteria."],
    ),
    (
        "Good time management helps students succeed.",
        [
            "A schedule makes sure that every subject gets enough study time.",
            "Planning ahead prevents last-minute cramming before exams.",
            "Setting priorities lets students finish the most important tasks first.",
            "Free time can be planned so that students still rest and relax.",
        ],
        "Students who manage their time well are less stressed and perform better.",
        ["Many rivers in the country flow to the sea.", "My uncle repairs motorcycles in his shop."],
    ),
    (
        "A public library is a valuable resource for a community.",
        [
            "It lends books to people who cannot afford to buy them.",
            "It offers a quiet place for study and research.",
            "It holds programs that encourage children to read.",
            "It provides free access to computers and the internet.",
        ],
        "A community with a good library is a community that values learning.",
        ["Fireworks are popular on New Year's Eve.", "The bakery on the corner opens before sunrise."],
    ),
    (
        "Honesty is the foundation of public trust.",
        [
            "Honest officials use public funds only for their intended purpose.",
            "Truthful reports let leaders make correct decisions.",
            "People follow rules more willingly when they believe that officials are fair.",
            "A reputation for honesty takes years to build but can be lost in a day.",
        ],
        "Without honesty, no government can win the confidence of its people.",
        ["The harvest season starts in October.", "Her new phone has a large screen."],
    ),
    (
        "Getting enough sleep is essential for good health.",
        [
            "Sleep gives the body time to repair itself.",
            "It helps the brain store what a person has learned during the day.",
            "Well-rested people can concentrate better at work and in school.",
            "Lack of sleep weakens the body's defense against illness.",
        ],
        "Enough sleep each night is therefore as important as good food and exercise.",
        ["A large crowd gathered at the town plaza.", "The teacher's desk is near the window."],
    ),
]

# chains whose order is forced by cues: sentences in the correct order
CHRONO = [
    [
        "First, fill out the application form completely.",
        "Second, submit the form together with a valid ID and a photo.",
        "Third, pay the fee at the cashier and keep the receipt.",
        "Finally, return on the release date to claim the card.",
    ],
    [
        "First, wash the rice two or three times in clean water.",
        "Next, add water to the pot, about one finger above the rice.",
        "Then cover the pot and let it boil over medium heat.",
        "After the water dries up, lower the flame and let the rice steam for ten minutes.",
        "Finally, fluff the rice with a spoon before serving.",
    ],
    [
        "First, loosen the soil with a small shovel.",
        "Next, make small holes and drop one seed in each.",
        "Then cover the seeds lightly and water them.",
        "Finally, place the pot where it receives morning sunlight.",
    ],
    [
        "At six in the morning, Liza wakes up and prepares breakfast.",
        "At seven, she leaves home and takes a jeepney to school.",
        "At noon, she eats lunch with her classmates in the canteen.",
        "In the afternoon, she attends her last two classes.",
        "At night, she reviews her notes before going to sleep.",
    ],
    [
        "First, the female butterfly lays tiny eggs on a leaf.",
        "Next, a caterpillar hatches and eats leaves.",
        "Then the caterpillar forms a chrysalis around itself.",
        "Finally, an adult butterfly comes out and flies away.",
    ],
    [
        "First, park the car on flat ground and turn on the hazard lights.",
        "Second, loosen the nuts on the flat wheel.",
        "Third, lift the car with a jack and remove the wheel.",
        "Fourth, mount the spare tire and tighten the nuts.",
        "Finally, lower the car and put away the tools.",
    ],
    [
        "First, write the date and the address of the receiver.",
        "Then write a greeting such as “Dear Sir.”",
        "Next, write the body that explains the purpose of the letter.",
        "After the body, write a polite closing.",
        "Last, sign your name below the closing.",
    ],
]
CAUSE_CHAINS = [
    [
        "A typhoon hit the province on Monday.",
        "Strong winds knocked down many trees.",
        "The fallen trees blocked the main roads.",
        "Because the roads were blocked, relief trucks arrived late.",
    ],
    [
        "The factory dumped waste into the river.",
        "The polluted water killed many of the fish.",
        "With fewer fish to catch, the fishermen lost their income.",
        "As a result, many fishing families moved to the city to look for work.",
    ],
    [
        "The city allowed more cars on its streets.",
        "More cars meant heavier traffic on every road.",
        "The heavy traffic made workers late for their jobs.",
        "Consequently, many offices began to start work at a later hour.",
    ],
    [
        "Rain did not fall for three months.",
        "The dry spell dried up the farmers' fields.",
        "The dry fields produced very little rice.",
        "Because there was little rice, its price rose in the market.",
    ],
]
IMPORTANCE = [
    [
        "There are several reasons to protect the forests.",
        "The least important reason is that forests provide shade for hikers.",
        "A more important reason is that forests supply wood and other materials.",
        "The most important reason is that forests produce the oxygen that all of us breathe.",
    ],
    [
        "A good employee has several qualities.",
        "The first and least important quality is a neat appearance.",
        "More important than neatness is the ability to finish work on time.",
        "Most important of all is honesty in everything the employee does.",
    ],
    [
        "Students choose a school for many reasons.",
        "A minor reason is that the campus is attractive.",
        "A stronger reason is that the school is close to home.",
        "The strongest reason is that the school offers excellent teachers.",
    ],
]
PROBLEM_CHAINS = [
    [
        "Many students arrive late to class because of heavy morning traffic.",
        "This problem causes them to miss the start of each lesson.",
        "One solution is for students to leave home thirty minutes earlier.",
        "If they do, they will arrive before the first bell rings.",
    ],
    [
        "The town's garbage piles up along the street because collection happens only once a week.",
        "The growing piles attract flies and give off a bad smell.",
        "A solution is for the town to collect the garbage every three days.",
        "With more frequent collection, the street will stay clean.",
    ],
    [
        "Many households waste electricity by leaving lights and fans on all day.",
        "As a result, their monthly bills are high.",
        "One answer to this problem is to switch off appliances that are not in use.",
        "This simple habit can lower the bill by a large amount.",
    ],
]
SPATIAL = [
    [
        "The living room is at the front of the house, just inside the door.",
        "To the right of the living room is a small dining area.",
        "Behind the dining area is the kitchen, and above it is the bedroom.",
    ],
    [
        "Standing at the top of the hill, you can see the whole village below.",
        "To the east, a river winds toward the sea.",
        "To the west, green rice fields stretch to the mountains.",
        "Directly beneath you, the church and the plaza sit at the center of the town.",
    ],
    [
        "The desk sits in the middle of the room.",
        "On top of the desk are a lamp, a computer, and a stack of papers.",
        "Beside the desk is a tall shelf crowded with books.",
        "Under the window, a small sofa faces the door.",
    ],
    [
        "The market is arranged in sections.",
        "Near the entrance are the fruit and vegetable stalls.",
        "In the middle section, vendors sell fish and meat.",
        "At the back, behind the fish stalls, small shops sell clothes and shoes.",
    ],
]
COMPARE = [
    [
        "Cats and dogs are both popular pets.",
        "Both need food, water, and regular visits to the doctor.",
        "However, dogs need daily walks, while cats can stay indoors.",
        "Unlike cats, dogs learn to follow many commands.",
    ],
    [
        "Riding the bus and riding the train are two ways to reach the city.",
        "Both cost less than driving a private car.",
        "On the other hand, the train is faster, while the bus reaches more neighborhoods.",
        "The train is rarely stuck in traffic, but the bus often is.",
    ],
    [
        "Summer and the rainy season are very different.",
        "Summer is hot and dry, whereas the rainy season is cool and wet.",
        "Similarly, both seasons affect how farmers plan their work.",
        "In contrast to summer, the rainy season brings floods to some areas.",
    ],
]
PATTERN_NAMES = {
    "chronological": "Chronological (time) order",
    "spatial": "Spatial order",
    "importance": "Order of importance",
    "cause": "Cause and effect",
    "compare": "Compare and contrast",
    "problem": "Problem and solution",
}
PATTERN_DATA = {
    "chronological": CHRONO,
    "spatial": SPATIAL,
    "importance": IMPORTANCE,
    "cause": CAUSE_CHAINS,
    "compare": COMPARE,
    "problem": PROBLEM_CHAINS,
}
ORDERABLE = ("chronological", "importance", "cause", "problem")

# (first sentence, second sentence, relationship)
RELATIONS = {
    "Cause and effect": [
        ("The river overflowed after days of rain.", "Hundreds of families were forced to leave their homes."),
        ("Maria studied every night for a month.", "She passed the board exam with a high score."),
        ("The printer ran out of ink.", "The staff could not print the reports."),
        ("Prices of vegetables rose sharply.", "Many families bought less food at the market."),
    ],
    "Contrast": [
        ("Ben prefers to work alone.", "His sister enjoys working in a team."),
        ("The first test was easy.", "The second test was very difficult."),
        ("Some employees take the bus.", "Others drive to work every day."),
        ("The old building was dark and crowded.", "The new office is bright and spacious."),
    ],
    "Addition": [
        ("The library offers free internet access.", "It also provides quiet study rooms."),
        ("The course teaches basic accounting.", "It also covers budgeting and taxes."),
        ("The clinic is open on weekdays.", "In addition, it holds a free checkup on Saturdays."),
        ("Rice is the main food in the country.", "Corn is also eaten in many provinces."),
    ],
    "Example": [
        ("Many fruits are rich in vitamin C.", "Oranges and guavas are good examples."),
        ("Some animals are active only at night.", "Bats and owls are two such animals."),
        ("Public servants must show good character.", "For instance, they must be honest in handling funds."),
        ("Several provinces are famous for their festivals.", "One is Aklan, home of the Ati-Atihan."),
    ],
    "Time sequence": [
        ("The clerk opened the office at eight.", "Afterwards, he sorted the morning mail."),
        ("The students entered the hall.", "Then the principal began her speech."),
        ("First, mix the flour and the eggs.", "After that, pour the batter into the pan."),
        ("The meeting ended at noon.", "Later, the staff went to lunch."),
    ],
    "Condition": [
        ("You must submit the form before Friday.", "Otherwise, your application will not be processed."),
        ("The weather may turn bad tomorrow.", "If it does, the outing will be postponed."),
        ("Applicants must bring a valid ID.", "Without it, they will not be allowed inside."),
        ("Water the plants daily.", "If you do not, they will wither in the heat."),
    ],
}

# (sentence, phrase, type)
PHRASES = [
    ("The files are on the supervisor's desk.", "on the supervisor's desk", "prepositional phrase"),
    ("She walked into the crowded office.", "into the crowded office", "prepositional phrase"),
    ("The meeting after lunch was short.", "after lunch", "prepositional phrase"),
    ("We waited for the bus.", "for the bus", "prepositional phrase"),
    ("He lives near the market.", "near the market", "prepositional phrase"),
    ("She wants to finish the report today.", "to finish the report today", "infinitive phrase"),
    ("They came to inspect the building.", "to inspect the building", "infinitive phrase"),
    ("He decided to resign from his post.", "to resign from his post", "infinitive phrase"),
    ("To pass the exam requires daily study.", "To pass the exam", "infinitive phrase"),
    ("I called to ask about my application.", "to ask about my application", "infinitive phrase"),
    ("Reading novels is her favorite hobby.", "Reading novels", "gerund phrase"),
    ("She enjoys singing in the choir.", "singing in the choir", "gerund phrase"),
    ("Filing the documents took two hours.", "Filing the documents", "gerund phrase"),
    ("He avoided answering the question.", "answering the question", "gerund phrase"),
    ("Writing clearly is a useful skill.", "Writing clearly", "gerund phrase"),
    ("The clerk, tired from the long day, went home.", "tired from the long day", "participial phrase"),
    ("Walking down the hall, Ana met the director.", "Walking down the hall", "participial phrase"),
    ("The report written by the intern was excellent.", "written by the intern", "participial phrase"),
    ("Holding the folder tightly, he entered the room.", "Holding the folder tightly", "participial phrase"),
    ("The man standing near the door is my uncle.", "standing near the door", "participial phrase"),
    ("Mr. Cruz, the new director, spoke first.", "the new director", "appositive phrase"),
    ("Manila, the capital of the Philippines, is crowded.", "the capital of the Philippines", "appositive phrase"),
    ("My sister Ana, a nurse, works nights.", "a nurse", "appositive phrase"),
    ("The author, a retired teacher, signed copies.", "a retired teacher", "appositive phrase"),
    ("Rizal, our national hero, was a doctor.", "our national hero", "appositive phrase"),
]
PHRASE_DEF = {
    "prepositional phrase": "begins with a preposition and ends with its object",
    "infinitive phrase": "begins with “to” plus a verb",
    "gerund phrase": "an -ing verb form that works as a noun, with its modifiers",
    "participial phrase": "a verb form (-ing or -ed) that works as an adjective, with its modifiers",
    "appositive phrase": "a noun phrase that renames the noun beside it",
}

# (subject, past verb, object) for arranging sentence components
SVO = [
    ("The new employees", "completed", "the orientation program"),
    ("The supervisor", "approved", "the leave request"),
    ("The clerk", "filed", "the monthly reports"),
    ("Our team", "submitted", "the project proposal"),
    ("The committee", "reviewed", "the annual budget"),
    ("Ms. Reyes", "signed", "the contract"),
    ("The students", "answered", "the difficult questions"),
    ("The mayor", "opened", "the new library"),
    ("The engineer", "repaired", "the broken pump"),
    ("The nurse", "checked", "the patient's chart"),
]
