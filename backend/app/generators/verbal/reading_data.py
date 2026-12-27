"""A6 reading passages. Every question is written against its passage; wrong options are written to be clearly wrong or unsupported.

Passage fields:
  title, text, main + main_wrong (3), details [(question, answer, wrongs(3))], infer [(statement, wrongs(3))], cause (question, answer, wrongs) or None,
  vocab (word, meaning, wrongs(3)), purpose, tone (label, wrongs(3)), facts / opinions (sentences copied exactly from the text), claim (statement, supporting sentence).
"""

PURPOSES = ["to inform", "to persuade", "to entertain", "to describe", "to instruct"]

PASSAGES = [
    dict(
        title="The Value of Reading",
        text="Reading is the best habit a student can build. A single book can carry a reader to distant countries, ancient times, and the minds of great thinkers. "
        "Students who read often learn new words without trying, and their writing improves as well. Libraries make this habit easy because they lend books for free. "
        "Yet many young people spend hours on games and videos and rarely open a book. Parents and teachers should encourage children to read for at least twenty minutes every day.",
        main="Reading is a valuable habit that adults should encourage in young people.",
        main_wrong=[
            "Libraries lend books to students for free.",
            "Games and videos are harmful to children.",
            "Writing is more important than reading.",
        ],
        details=[
            (
                "According to the passage, how do libraries help students?",
                "They lend books for free.",
                [
                    "They sell books at a low price.",
                    "They teach students how to write.",
                    "They offer games and videos.",
                ],
            ),
            (
                "What happens to students who read often?",
                "They learn new words and write better.",
                ["They spend less time on games.", "They finish school earlier.", "They travel to distant countries."],
            ),
        ],
        infer=[
            (
                "The writer believes many young people do not read enough.",
                [
                    "The writer believes libraries should charge a small fee.",
                    "The writer believes games and videos should be banned.",
                    "The writer believes reading is easy for everyone.",
                ],
            ),
            (
                "A child will probably read more if adults set aside daily reading time.",
                [
                    "Children dislike reading because books are expensive.",
                    "Libraries are closed for most of the day.",
                    "Only older students can benefit from reading.",
                ],
            ),
        ],
        cause=(
            "Why do students who read often learn new words?",
            "Because books expose them to many words.",
            [
                "Because teachers test them every day.",
                "Because libraries lend books for free.",
                "Because they spend hours on games.",
            ],
        ),
        vocab=("distant", "far away", ["recent", "famous", "dangerous"]),
        purpose="to persuade",
        tone=("enthusiastic", ["bored", "angry", "mocking"]),
        facts=["Libraries make this habit easy because they lend books for free."],
        opinions=[
            "Reading is the best habit a student can build.",
            "Parents and teachers should encourage children to read for at least twenty minutes every day.",
        ],
        claim=(
            "Reading improves a student's language skills.",
            "Students who read often learn new words without trying, and their writing improves as well.",
        ),
    ),
    dict(
        title="Preparing for Typhoons",
        text="The Philippines is struck by about twenty tropical cyclones each year, so preparation is part of daily life. Strong winds can tear roofs from houses and uproot trees. "
        "Heavy rain is often more dangerous than wind, because rivers rise quickly and flood the nearby towns. Local governments therefore warn residents early and open evacuation centers. "
        "Families keep a bag of food, water, and documents ready, and they listen to weather bulletins on the radio. When people prepare in advance, fewer lives are lost.",
        main="Early preparation helps people stay safe during typhoons.",
        main_wrong=[
            "Wind is more dangerous than rain during a typhoon.",
            "The Philippines has too many rivers.",
            "Local governments open evacuation centers in every town.",
        ],
        details=[
            (
                "According to the passage, what is often more dangerous than wind?",
                "Heavy rain",
                ["Falling trees", "Flying roofs", "Evacuation centers"],
            ),
            (
                "What do families keep ready?",
                "A bag of food, water, and documents",
                ["A boat and a rope", "A list of weather forecasters", "A map of every river"],
            ),
        ],
        infer=[
            (
                "Weather bulletins help families decide when to act.",
                [
                    "Evacuation centers are never needed.",
                    "Typhoons rarely reach the Philippines.",
                    "Radios are more useful than local governments.",
                ],
            ),
            (
                "Early warnings from local governments give residents time to leave unsafe areas.",
                [
                    "Warnings cause residents to ignore typhoons.",
                    "Floods do not affect towns near rivers.",
                    "Preparation is useful only after a typhoon hits.",
                ],
            ),
        ],
        cause=(
            "Why is heavy rain often more dangerous than wind?",
            "Because rivers rise quickly and flood nearby towns.",
            [
                "Because rain tears roofs from houses.",
                "Because rain uproots trees.",
                "Because rain closes the evacuation centers.",
            ],
        ),
        vocab=("uproot", "pull out of the ground", ["plant firmly", "water often", "cut into pieces"]),
        purpose="to inform",
        tone=("serious and informative", ["humorous", "sarcastic", "carefree"]),
        facts=[
            "The Philippines is struck by about twenty tropical cyclones each year, so preparation is part of daily life.",
            "Local governments therefore warn residents early and open evacuation centers.",
            "Families keep a bag of food, water, and documents ready, and they listen to weather bulletins on the radio.",
        ],
        opinions=[
            "Heavy rain is often more dangerous than wind, because rivers rise quickly and flood the nearby towns."
        ],
        claim=(
            "Governments in the Philippines act before typhoons arrive.",
            "Local governments therefore warn residents early and open evacuation centers.",
        ),
    ),
    dict(
        title="The Many Uses of Bamboo",
        text="Bamboo is a grass, not a tree, and it is one of the fastest growing plants in the world. Some kinds can grow almost a meter in a single day. "
        "Its hollow stems are light but very strong, so builders use them for houses, bridges, and scaffolding. Farmers make fences and baskets from bamboo, and cooks use its young shoots in soups. "
        "Because it grows back quickly after cutting, bamboo is a renewable resource. It is truly a remarkable plant.",
        main="Bamboo grows fast and has many useful purposes.",
        main_wrong=[
            "Bamboo is a kind of tree found only in the Philippines.",
            "Bamboo shoots are used only in soups.",
            "Builders prefer bamboo to steel.",
        ],
        details=[
            ("What kind of plant is bamboo?", "A grass", ["A tree", "A vine", "A shrub"]),
            (
                "What do cooks use from the bamboo plant?",
                "Its young shoots",
                ["Its hollow stems", "Its roots", "Its flowers"],
            ),
        ],
        infer=[
            (
                "Bamboo can be harvested again and again without destroying the plant.",
                [
                    "Bamboo takes many years to regrow after cutting.",
                    "Bamboo is too weak to be used in buildings.",
                    "Bamboo can be grown only in dry places.",
                ],
            ),
            (
                "A bamboo house could be built quickly because the material is easy to find and renew.",
                [
                    "Bamboo is useful only for baskets.",
                    "Bamboo grows slowly in the Philippines.",
                    "Bamboo is heavier than wood.",
                ],
            ),
        ],
        cause=(
            "Why is bamboo called a renewable resource?",
            "Because it grows back quickly after cutting.",
            ["Because it is a grass, not a tree.", "Because its stems are hollow.", "Because cooks use its shoots."],
        ),
        vocab=(
            "scaffolding",
            "a temporary frame that supports workers on a building",
            ["a type of cooking pot", "a kind of fence", "a hard type of soil"],
        ),
        purpose="to inform",
        tone=("admiring", ["bitter", "frightened", "indifferent"]),
        facts=[
            "Bamboo is a grass, not a tree, and it is one of the fastest growing plants in the world.",
            "Its hollow stems are light but very strong, so builders use them for houses, bridges, and scaffolding.",
            "Farmers make fences and baskets from bamboo, and cooks use its young shoots in soups.",
        ],
        opinions=["It is truly a remarkable plant."],
        claim=(
            "Bamboo is strong enough for construction.",
            "Its hollow stems are light but very strong, so builders use them for houses, bridges, and scaffolding.",
        ),
    ),
    dict(
        title="Lola Rosa's Saturdays",
        text="Every Saturday, Lola Rosa woke before the rooster and tied her old basket to her arm. By the time the sun was up, she was already bargaining at the market, her voice rising and falling like a song. "
        "Nobody ever won against her. The fish vendor would sigh, the vegetable seller would laugh, and Lola Rosa would walk away with the freshest goods at the lowest price. "
        "On the way home, she always bought a bag of warm pandesal for her grandchildren, who waited at the gate with wide smiles.",
        main="Lola Rosa enjoys her Saturday trips to the market, where she bargains well and cares for her grandchildren.",
        main_wrong=[
            "The market vendors dislike Lola Rosa.",
            "Pandesal is the best bread in the market.",
            "Lola Rosa lives far from the market.",
        ],
        details=[
            (
                "What does Lola Rosa buy for her grandchildren?",
                "Warm pandesal",
                ["Fresh fish", "Fruit from the vendor", "A new basket"],
            ),
            (
                "When does Lola Rosa wake up on Saturdays?",
                "Before the rooster crows",
                ["After the sun rises", "At noon", "When the market closes"],
            ),
        ],
        infer=[
            (
                "Lola Rosa is skilled at bargaining and the vendors know it.",
                [
                    "Lola Rosa dislikes shopping at the market.",
                    "The vendors are afraid of Lola Rosa.",
                    "Lola Rosa never buys fresh goods.",
                ],
            ),
            (
                "Lola Rosa loves her grandchildren.",
                [
                    "Lola Rosa is angry with her grandchildren.",
                    "Lola Rosa has no grandchildren at home.",
                    "Lola Rosa dislikes bread.",
                ],
            ),
        ],
        cause=(
            "Why did the fish vendor sigh?",
            "Because Lola Rosa bargained so well that he lost the argument.",
            [
                "Because he had no fish to sell.",
                "Because the market was closing.",
                "Because Lola Rosa refused to buy anything.",
            ],
        ),
        vocab=(
            "bargaining",
            "arguing over a price",
            ["selling in large amounts", "carrying heavy loads", "counting money"],
        ),
        purpose="to entertain",
        tone=("warm and affectionate", ["angry", "gloomy", "formal"]),
        facts=[
            "Every Saturday, Lola Rosa woke before the rooster and tied her old basket to her arm.",
            "On the way home, she always bought a bag of warm pandesal for her grandchildren, who waited at the gate with wide smiles.",
        ],
        opinions=["Nobody ever won against her."],
        claim=(
            "Lola Rosa is a clever shopper.",
            "Lola Rosa would walk away with the freshest goods at the lowest price.",
        ),
    ),
    dict(
        title="Plastic in Our Seas",
        text="Every year, millions of tons of plastic find their way into the world's oceans. Sea turtles mistake plastic bags for jellyfish, and seabirds feed bits of plastic to their chicks. "
        "Plastic does not rot; it breaks into tiny pieces that remain in the water for hundreds of years. Single-use bags and bottles are the worst offenders, and they are the easiest to replace. "
        "If every household used cloth bags and refillable bottles, a large amount of this waste would never reach the sea. We must change our habits now before the damage becomes permanent.",
        main="People should reduce single-use plastic because it harms sea life and lasts for centuries.",
        main_wrong=[
            "Sea turtles are the animals most affected by plastic.",
            "Plastic bags are cheaper than cloth bags.",
            "The oceans are too large to be damaged by plastic.",
        ],
        details=[
            (
                "Why do sea turtles eat plastic bags?",
                "They mistake the bags for jellyfish.",
                ["They are hungry for plastic.", "They are fed by seabirds.", "They live inside the bags."],
            ),
            (
                "Which items does the writer call the worst offenders?",
                "Single-use bags and bottles",
                ["Cloth bags and refillable bottles", "Fishing nets and boats", "Tiny pieces of rock"],
            ),
        ],
        infer=[
            (
                "The writer believes ordinary households can help solve the problem.",
                [
                    "The writer believes only governments can solve the problem.",
                    "The writer believes plastic is harmless to the sea.",
                    "The writer believes the damage has already been repaired.",
                ],
            ),
            (
                "Plastic thrown away today will still be in the sea long after the people who threw it away are gone.",
                [
                    "Plastic dissolves in sea water within a month.",
                    "Plastic is eaten by fish and disappears.",
                    "Plastic breaks down quickly into harmless dust.",
                ],
            ),
        ],
        cause=(
            "Why does plastic remain in the sea for hundreds of years?",
            "Because it does not rot but only breaks into tiny pieces.",
            [
                "Because turtles do not eat it.",
                "Because households use cloth bags.",
                "Because it floats on top of the water.",
            ],
        ),
        vocab=(
            "permanent",
            "lasting for a very long time",
            ["easy to repair", "slightly harmful", "recently discovered"],
        ),
        purpose="to persuade",
        tone=("concerned and urgent", ["amused", "calm and indifferent", "hopeless"]),
        facts=[
            "Every year, millions of tons of plastic find their way into the world's oceans.",
            "Sea turtles mistake plastic bags for jellyfish, and seabirds feed bits of plastic to their chicks.",
        ],
        opinions=[
            "We must change our habits now before the damage becomes permanent.",
            "Single-use bags and bottles are the worst offenders, and they are the easiest to replace.",
        ],
        claim=(
            "Plastic is a danger to sea animals.",
            "Sea turtles mistake plastic bags for jellyfish, and seabirds feed bits of plastic to their chicks.",
        ),
    ),
    dict(
        title="Jose Rizal",
        text="Jose Rizal was born on June 19, 1861, in Calamba, Laguna. He studied medicine in Manila and later in Spain, where he also learned several languages. "
        "In 1887, while in Europe, he published his novel Noli Me Tangere, which exposed the abuses of colonial rule. His second novel, El Filibusterismo, followed in 1891. "
        "Rizal returned to the Philippines and was arrested, and he was executed in Bagumbayan on December 30, 1896. Filipinos honor him today as a national hero.",
        main="Jose Rizal was a doctor and writer whose novels exposed colonial abuses and who is honored as a national hero.",
        main_wrong=[
            "Jose Rizal studied only in Manila.",
            "Noli Me Tangere was Rizal's last book.",
            "Rizal was executed in Calamba, Laguna.",
        ],
        details=[
            ("Where was Jose Rizal born?", "Calamba, Laguna", ["Manila", "Bagumbayan", "Spain"]),
            (
                "Which novel did Rizal publish in 1887?",
                "Noli Me Tangere",
                ["El Filibusterismo", "Mi Ultimo Adios", "The Reign of Greed"],
            ),
        ],
        infer=[
            (
                "Rizal's writings were considered dangerous by the colonial government.",
                [
                    "Rizal's writings were praised by the colonial government.",
                    "Rizal wrote only about medicine.",
                    "Rizal never returned to the Philippines.",
                ],
            ),
            (
                "Rizal was a person of many talents.",
                [
                    "Rizal was interested only in farming.",
                    "Rizal could speak only one language.",
                    "Rizal avoided studying abroad.",
                ],
            ),
        ],
        cause=(
            "Why was Noli Me Tangere important?",
            "Because it exposed the abuses of colonial rule.",
            [
                "Because it was written in Manila.",
                "Because it was Rizal's first language.",
                "Because it was published in Calamba.",
            ],
        ),
        vocab=("exposed", "made known something hidden", ["covered up", "praised highly", "sold quickly"]),
        purpose="to inform",
        tone=("respectful and factual", ["mocking", "fearful", "bored"]),
        facts=[
            "Jose Rizal was born on June 19, 1861, in Calamba, Laguna.",
            "In 1887, while in Europe, he published his novel Noli Me Tangere, which exposed the abuses of colonial rule.",
            "Rizal returned to the Philippines and was arrested, and he was executed in Bagumbayan on December 30, 1896.",
        ],
        opinions=["Filipinos honor him today as a national hero."],
        claim=(
            "Rizal was highly educated.",
            "He studied medicine in Manila and later in Spain, where he also learned several languages.",
        ),
    ),
    dict(
        title="Solar Power for Island Homes",
        text="On many small islands, homes are far from the main power lines, and fuel for generators must be brought by boat. The fuel is expensive, and the noise and smoke disturb the neighbors. "
        "In recent years, some villages have installed solar panels on their roofs. A panel collects sunlight during the day and stores the energy in a battery for use at night. "
        "Families with solar power spend far less on fuel, and their children can study after dark with clean light. Solar power gives these communities hope for a brighter future.",
        main="Solar panels give island communities a cheaper and cleaner source of electricity.",
        main_wrong=[
            "Fuel for generators is easy to find on small islands.",
            "Solar panels work only during the night.",
            "Island children dislike studying after dark.",
        ],
        details=[
            ("How is fuel brought to the islands?", "By boat", ["By truck", "By power lines", "By airplane"]),
            (
                "When do solar panels collect energy?",
                "During the day",
                ["During the night", "Only during storms", "Only in the evening"],
            ),
        ],
        infer=[
            (
                "Villages without solar power depend heavily on costly fuel.",
                [
                    "Villages without solar power have no electricity at all.",
                    "Solar panels need more fuel than generators.",
                    "Generators are quieter than solar panels.",
                ],
            ),
            (
                "Solar power can improve children's schooling.",
                [
                    "Solar power makes children sleep early.",
                    "Solar power forces schools to close.",
                    "Children cannot read with clean light.",
                ],
            ),
        ],
        cause=(
            "Why do families with solar power spend less on fuel?",
            "Because the panels supply electricity from sunlight.",
            [
                "Because the fuel is brought by boat.",
                "Because the batteries are expensive.",
                "Because the generators are louder.",
            ],
        ),
        vocab=("disturb", "to bother or interrupt", ["to protect", "to feed", "to measure"]),
        purpose="to inform",
        tone=("hopeful", ["fearful", "hostile", "uncertain"]),
        facts=[
            "On many small islands, homes are far from the main power lines, and fuel for generators must be brought by boat.",
            "A panel collects sunlight during the day and stores the energy in a battery for use at night.",
        ],
        opinions=["Solar power gives these communities hope for a brighter future."],
        claim=(
            "Solar power saves island families money.",
            "Families with solar power spend far less on fuel, and their children can study after dark with clean light.",
        ),
    ),
    dict(
        title="The Stubborn Rooster",
        text="Mang Ador's rooster believed that the sun rose only because he crowed. Every morning at four o'clock, he climbed onto the fence and screamed until the whole barrio woke up. "
        "One day Mang Ador decided to test him and covered the rooster's head with a basket. The rooster stayed silent, yet the sun rose exactly as before. "
        "The rooster stared at the sky for a long time, then marched off, his feathers ruffled. The next day he crowed even louder, just to be safe.",
        main="A proud rooster learns that the sun rises without him but refuses to change his habit.",
        main_wrong=[
            "Mang Ador wanted to sell his rooster.",
            "Roosters cannot crow when covered by a basket.",
            "The barrio is dark in the morning.",
        ],
        details=[
            (
                "What did Mang Ador do to test the rooster?",
                "He covered its head with a basket.",
                ["He moved it to a new fence.", "He fed it extra grain.", "He woke it at midnight."],
            ),
            ("At what time did the rooster crow every morning?", "Four o'clock", ["Six o'clock", "Noon", "Midnight"]),
        ],
        infer=[
            (
                "The rooster did not really learn his lesson.",
                [
                    "The rooster stopped crowing forever.",
                    "The rooster understood that the sun controlled him.",
                    "The rooster became friends with Mang Ador.",
                ],
            ),
            (
                "The rooster's belief about the sun was mistaken.",
                [
                    "The sun rises only when roosters crow.",
                    "The basket stopped the sun from rising.",
                    "Mang Ador controls the sun.",
                ],
            ),
        ],
        cause=(
            "Why did the sun still rise when the rooster was silent?",
            "Because the sun does not depend on the rooster's crowing.",
            ["Because the basket was heavy.", "Because Mang Ador crowed instead.", "Because the barrio was awake."],
        ),
        vocab=("ruffled", "messy and disturbed", ["freshly washed", "very colorful", "carefully brushed"]),
        purpose="to entertain",
        tone=("humorous", ["grim", "scientific", "sorrowful"]),
        facts=[
            "Every morning at four o'clock, he climbed onto the fence and screamed until the whole barrio woke up.",
            "The rooster stayed silent, yet the sun rose exactly as before.",
        ],
        opinions=["Mang Ador's rooster believed that the sun rose only because he crowed."],
        claim=("The rooster is very proud.", "Mang Ador's rooster believed that the sun rose only because he crowed."),
    ),
    dict(
        title="Why Volunteer?",
        text="Volunteers give their time without pay, and they receive more than they expect. A student who joins a tree-planting drive learns teamwork and sees the result of her effort grow. "
        "A retired nurse who teaches first aid to villagers uses her skills in a new way. Communities benefit too, because volunteers fill needs that budgets cannot cover. "
        "Anyone can volunteer, whether for an hour or for a year. Choose a cause you care about and sign up this month.",
        main="Volunteering benefits both the volunteer and the community, and everyone should try it.",
        main_wrong=[
            "Only retired people can volunteer.",
            "Volunteers are paid by the community.",
            "Tree-planting is the best way to volunteer.",
        ],
        details=[
            ("What does the retired nurse teach?", "First aid", ["Tree planting", "Teamwork", "Fundraising"]),
            (
                "What does the student learn by joining a tree-planting drive?",
                "Teamwork",
                ["First aid", "Budgeting", "Cooking"],
            ),
        ],
        infer=[
            (
                "Volunteer work helps with needs that public funds may not reach.",
                [
                    "Volunteers receive a large salary.",
                    "Communities no longer need budgets.",
                    "Volunteering takes a full year.",
                ],
            ),
            (
                "The writer hopes readers will start volunteering soon.",
                [
                    "The writer believes volunteering is a waste of time.",
                    "The writer thinks volunteers should be paid more.",
                    "The writer wants readers to wait a year before volunteering.",
                ],
            ),
        ],
        cause=(
            "Why do communities benefit from volunteers?",
            "Because volunteers fill needs that budgets cannot cover.",
            [
                "Because volunteers are paid well.",
                "Because volunteers teach first aid only.",
                "Because volunteering lasts a year.",
            ],
        ),
        vocab=(
            "cause",
            "a goal or movement that people support",
            ["a reason for an accident", "a kind of tool", "a payment"],
        ),
        purpose="to persuade",
        tone=("encouraging", ["discouraging", "scornful", "neutral and cold"]),
        facts=[
            "A student who joins a tree-planting drive learns teamwork and sees the result of her effort grow.",
            "A retired nurse who teaches first aid to villagers uses her skills in a new way.",
        ],
        opinions=[
            "Volunteers give their time without pay, and they receive more than they expect.",
            "Choose a cause you care about and sign up this month.",
        ],
        claim=(
            "Volunteering lets people use and develop their skills.",
            "A retired nurse who teaches first aid to villagers uses her skills in a new way.",
        ),
    ),
]

# Filipino passages: (title, text, main (+wrongs), detail, cause, inference)
FIL = [
    dict(
        title="Ang Pagbabasa",
        text="Mahalaga ang pagbabasa sa buhay ng bawat mag-aaral. Sa pamamagitan nito, nadaragdagan ang kaalaman at lumalawak ang bokabularyo. Nakatutulong din ito upang maging mahusay sa pagsulat. Kaya't dapat maglaan ng oras araw-araw ang bawat isa upang magbasa.",
        main="Mahalaga ang pagbabasa para sa mga mag-aaral.",
        main_wrong=[
            "Mahirap magsulat nang maayos.",
            "Dapat manood ng telebisyon araw-araw.",
            "Marami nang aklat sa aklatan.",
        ],
        detail=(
            "Ano ang nadaragdagan sa pamamagitan ng pagbabasa?",
            "Kaalaman at bokabularyo",
            ["Pera at ari-arian", "Oras at lakas", "Kaibigan at kamag-anak"],
        ),
        cause=(
            "Bakit dapat maglaan ng oras araw-araw sa pagbabasa?",
            "Dahil nakatutulong ito sa kaalaman at pagsulat.",
            ["Dahil walang ibang gawain ang mag-aaral.", "Dahil libre ang telebisyon.", "Dahil mahal ang mga aklat."],
        ),
        infer=(
            "Mas magiging mahusay sa pagsulat ang taong palabasa.",
            [
                "Hindi nakatutulong ang pagbabasa sa pagsulat.",
                "Ang pagsulat ay para lamang sa guro.",
                "Hindi na kailangang mag-aral ang palabasa.",
            ],
        ),
    ),
    dict(
        title="Ang Bayanihan",
        text="Ang bayanihan ay isang kaugaliang Pilipino na nagpapakita ng pagtutulungan. Noong unang panahon, kapag may lilipat ng bahay, nagtutulong-tulong ang mga kapitbahay at binubuhat ang bahay na kubo. Ang may-ari ay naghahanda ng pagkain bilang pasasalamat. Hanggang ngayon, makikita pa rin ang bayanihan tuwing may kalamidad.",
        main="Ang bayanihan ay kaugaliang nagpapakita ng pagtutulungan ng mga Pilipino.",
        main_wrong=[
            "Ang mga kubo ay mabigat at mahal.",
            "Ang pagkain ang pinakamahalaga sa bayanihan.",
            "Tapos na ang bayanihan sa kasalukuyan.",
        ],
        detail=(
            "Ano ang ginagawa ng may-ari ng bahay bilang pasasalamat?",
            "Naghahanda siya ng pagkain.",
            ["Nagbibigay siya ng pera.", "Nagtatayo siya ng bagong kubo.", "Nagpapaalis siya ng mga kapitbahay."],
        ),
        cause=(
            "Bakit naghahanda ng pagkain ang may-ari ng bahay?",
            "Bilang pasasalamat sa mga tumulong.",
            ["Dahil gutom siya.", "Dahil may kasal.", "Dahil magtatayo siya ng tindahan."],
        ),
        infer=(
            "Mahalaga sa mga Pilipino ang pagtutulungan.",
            [
                "Mas gusto ng mga Pilipino na magtrabaho nang mag-isa.",
                "Hindi nagtutulungan ang magkapitbahay.",
                "Walang kalamidad sa Pilipinas.",
            ],
        ),
    ),
    dict(
        title="Ang Pangangalaga sa Kalikasan",
        text="Dapat nating pangalagaan ang kalikasan. Kapag pinutol ang mga puno nang walang tigil, nagkakaroon ng pagbaha at pagguho ng lupa. Dahil dito, maraming pamilya ang nawawalan ng tirahan. Magtanim tayo ng puno at itapon nang wasto ang basura upang mapanatiling malinis ang ating kapaligiran.",
        main="Dapat pangalagaan ang kalikasan upang maiwasan ang kapahamakan.",
        main_wrong=[
            "Masarap magtanim ng gulay.",
            "Walang pakinabang ang mga puno.",
            "Marami nang pamilyang may sariling tirahan.",
        ],
        detail=(
            "Ano ang nangyayari kapag walang tigil ang pagputol ng puno?",
            "Nagkakaroon ng pagbaha at pagguho ng lupa.",
            ["Dumarami ang isda sa ilog.", "Lumalamig ang panahon.", "Dumarami ang mga bulaklak."],
        ),
        cause=(
            "Bakit nawawalan ng tirahan ang maraming pamilya?",
            "Dahil sa pagbaha at pagguho ng lupa.",
            [
                "Dahil sa pagtatanim ng puno.",
                "Dahil sa wastong pagtatapon ng basura.",
                "Dahil sa paglipat ng mga kapitbahay.",
            ],
        ),
        infer=(
            "Makatutulong ang pagtatanim ng puno sa kaligtasan ng mga tao.",
            [
                "Walang kinalaman ang puno sa baha.",
                "Mas ligtas ang lugar kapag pinutol ang lahat ng puno.",
                "Hindi na kailangang itapon ang basura.",
            ],
        ),
    ),
    dict(
        title="Si Aling Nena",
        text="Tuwing umaga, maaga pa lamang ay gising na si Aling Nena. Nagluluto siya ng sinangag at tuyo para sa kanyang mga anak. Pagkatapos, naglalakad siya papunta sa palengke upang magtinda ng gulay. Bagaman pagod, lagi siyang nakangiti dahil sa pangarap niyang makapagtapos ng pag-aaral ang kanyang mga anak.",
        main="Masipag si Aling Nena dahil sa pangarap niya para sa kanyang mga anak.",
        main_wrong=[
            "Mahilig kumain ng tuyo ang mga anak ni Aling Nena.",
            "Malayo ang palengke sa kanilang bahay.",
            "Nagtatrabaho si Aling Nena sa paaralan.",
        ],
        detail=("Ano ang itinitinda ni Aling Nena sa palengke?", "Gulay", ["Isda", "Prutas", "Damit"]),
        cause=(
            "Bakit laging nakangiti si Aling Nena?",
            "Dahil sa pangarap niyang makapagtapos ang kanyang mga anak.",
            ["Dahil mayaman na siya.", "Dahil walang trabaho si Aling Nena.", "Dahil malapit lamang ang palengke."],
        ),
        infer=(
            "Masipag at mapagmahal si Aling Nena.",
            ["Tamad si Aling Nena.", "Galit si Aling Nena sa kanyang mga anak.", "Mayaman si Aling Nena."],
        ),
    ),
]
