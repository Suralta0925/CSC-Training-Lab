"""D4 Environment and disaster risk reduction fact tables. Every row matches a statement in resources/lessons/d4_environment_disaster.json."""

from .model import ClassPool, Item, Row, TermPool

EF, EP, WM = "Environmental fundamentals/", "Environmental problems/", "Waste management/"
PL, PP, DR = "Philippine environmental laws/", "Protection practices/", "Disaster risk reduction/"
L9003 = PL + "RA 9003: Ecological Solid Waste Management Act"
L8749 = PL + "RA 8749: Philippine Clean Air Act"
L9275 = PL + "RA 9275: Philippine Clean Water Act"
L6969 = PL + "RA 6969: Toxic Substances and Hazardous and Nuclear Wastes Control Act"
L9147 = PL + "RA 9147: Wildlife Resources Conservation and Protection Act"
L9729 = PL + "RA 9729: Climate Change Act"
L10121 = PL + "RA 10121: Philippine Disaster Risk Reduction and Management Act"
L11038 = PL + "RA 11038: Expanded National Integrated Protected Areas System Act"


def R(leaf: str, answer: str, clue: str) -> Row:
    return Row("D4/" + leaf, answer, clue)


def I(leaf: str, item: str, cls: str, why: str) -> Item:  # noqa: E743
    return Item("D4/" + leaf, item, cls, why)


LAW_NAMES = TermPool(
    "law-names",
    "Republic Act",
    (
        R(L9003, "RA 9003", "is the Ecological Solid Waste Management Act"),
        R(L8749, "RA 8749", "is the Philippine Clean Air Act"),
        R(L9275, "RA 9275", "is the Philippine Clean Water Act"),
        R(L6969, "RA 6969", "is the Toxic Substances and Hazardous and Nuclear Wastes Control Act"),
        R(L9147, "RA 9147", "is the Wildlife Resources Conservation and Protection Act"),
        R(L9729, "RA 9729", "is the Climate Change Act"),
        R(L10121, "RA 10121", "is the Philippine Disaster Risk Reduction and Management Act"),
        R(L11038, "RA 11038", "is the Expanded National Integrated Protected Areas System (E-NIPAS) Act"),
    ),
    "Philippine environmental laws",
    "Tie each number to one subject: 9003 solid waste, 8749 air, 9275 water, 6969 chemicals, 9147 wildlife, 9729 climate, 10121 disasters, 11038 protected areas.",
)

LAW_RULES = TermPool(
    "law-rules",
    "Republic Act",
    (
        R(L9003, "RA 9003", "requires a Materials Recovery Facility in every barangay or cluster of barangays"),
        R(L8749, "RA 8749", "bans the burning of municipal, biomedical and hazardous waste"),
        R(
            L9275,
            "RA 9275",
            "protects water bodies through wastewater discharge permits and water quality management areas",
        ),
        R(L6969, "RA 6969", "prohibits the entry of hazardous and nuclear wastes into the country"),
        R(L9147, "RA 9147", "regulates the collection, hunting and trade of wild plants and animals"),
        R(L9729, "RA 9729", "created the Climate Change Commission, chaired by the President"),
        R(L10121, "RA 10121", "replaced the National Disaster Coordinating Council with the NDRRMC"),
        R(L11038, "RA 11038", "puts each protected area under a Protected Area Management Board"),
    ),
    "Philippine environmental laws",
    "Link each law to its signature rule before you try to remember the year.",
)

AGENCIES = TermPool(
    "agencies",
    "body",
    (
        R(
            PL + "RA 10121: Philippine Disaster Risk Reduction and Management Act",
            "NDRRMC",
            "is the national council for disaster risk reduction and management, chaired by the Secretary of National Defense",
        ),
        R(DR + "Typhoon preparedness", "PAGASA", "issues tropical cyclone wind signals and rainfall warnings"),
        R(DR + "Earthquake safety", "PHIVOLCS", "monitors earthquakes, volcanoes and tsunamis"),
        R(DR + "Landslide prevention", "MGB", "produces landslide and flood hazard maps for the country"),
        R(DR + "Early warning systems", "DOST", "is the department that oversees PAGASA and PHIVOLCS"),
        R(L9003, "NSWMC", "is the National Solid Waste Management Commission, chaired by the DENR Secretary"),
        R(
            L9729,
            "Climate Change Commission",
            "is chaired by the President and attached to the Office of the President",
        ),
        R(L11038, "PAMB", "is the Protected Area Management Board that manages a protected area"),
    ),
    "Who does what",
    "Match the body to its hazard or subject: weather to PAGASA, quakes and volcanoes to PHIVOLCS, geologic hazards to MGB.",
)

PHASES = TermPool(
    "phases",
    "phase of disaster risk reduction",
    (
        R(
            DR + "Disaster prevention",
            "Prevention",
            "aims to avoid the hazard's adverse impact altogether, such as not building in a floodplain",
        ),
        R(
            DR + "Disaster mitigation",
            "Mitigation",
            "lessens the impact of a hazard, such as building dikes or earthquake-resistant buildings",
        ),
        R(
            DR + "Disaster preparedness",
            "Preparedness",
            "covers plans, drills, evacuation routes and go-bags before the event",
        ),
        R(DR + "Disaster preparedness", "Preparedness", "includes holding an earthquake drill in school"),
        R(
            DR + "Disaster response",
            "Response",
            "covers search and rescue, first aid and relief goods during and right after a disaster",
        ),
        R(
            DR + "Disaster rehabilitation and recovery",
            "Rehabilitation and recovery",
            "restores homes, services and livelihoods after a disaster",
        ),
    ),
    "Phases of disaster risk reduction",
    "Ask when the action happens (before, during, after) and whether it avoids, lessens, prepares for, handles or rebuilds.",
)

PROBLEMS = TermPool(
    "problems",
    "environmental problem",
    (
        R(
            EP + "Air pollution",
            "Air pollution",
            "comes mainly from vehicle exhaust, factory smoke and the burning of waste",
        ),
        R(
            EP + "Water pollution",
            "Water pollution",
            "affects rivers, lakes and groundwater through untreated sewage, garbage and chemical runoff",
        ),
        R(
            EP + "Soil contamination",
            "Soil contamination",
            "results from pesticides, mining waste and heavy metals in the ground",
        ),
        R(
            EP + "Ocean pollution",
            "Ocean pollution",
            "harms marine life in the sea through plastic waste, microplastics and oil spills",
        ),
        R(
            EP + "Ozone layer depletion",
            "Ozone layer depletion",
            "is caused by chemicals such as chlorofluorocarbons (CFCs)",
        ),
        R(
            EP + "Deforestation",
            "Deforestation",
            "is the permanent clearing of forests for farms, mining, roads and settlements",
        ),
    ),
    "Kinds of pollution and their causes",
    "Name the medium that is contaminated, then match its usual source.",
)

TERMS = TermPool(
    "terms",
    "term",
    (
        R(
            EF + "Climate systems",
            "Habagat",
            "is the southwest monsoon that brings rain to the Philippines from about May to October",
        ),
        R(
            EF + "Climate systems",
            "Amihan",
            "is the northeast monsoon that brings cooler, drier air from about November to April",
        ),
        R(EF + "Climate systems", "El Niño", "is a climate pattern that brings drier than normal conditions"),
        R(EF + "Climate systems", "La Niña", "is a climate pattern that brings wetter than normal conditions"),
        R(EP + "Climate change", "Mitigation", "means reducing greenhouse gas emissions"),
        R(EP + "Climate change", "Adaptation", "means adjusting to actual or expected effects of climate change"),
        R(
            EP + "Global warming",
            "Greenhouse effect",
            "is the natural trapping of heat in the atmosphere by gases such as carbon dioxide and methane",
        ),
        R(
            EP + "Global warming",
            "Global warming",
            "is the rise in the Earth's average surface temperature, mainly from human-added greenhouse gases",
        ),
        R(EF + "Ecosystems", "Producer", "is an organism that makes its own food from sunlight, as plants do"),
        R(
            EF + "Ecosystems",
            "Decomposer",
            "is an organism that breaks down dead matter and returns nutrients to the soil",
        ),
        R(EF + "Ecosystems", "Consumer", "is an organism that gets its energy by eating other organisms"),
        R(EF + "Biodiversity", "Genetic diversity", "is the variety within a single species"),
        R(EF + "Biodiversity", "Species diversity", "is the number of different species in an area"),
        R(EF + "Biodiversity", "Ecosystem diversity", "is the variety of habitats such as forests, wetlands and reefs"),
        R(
            EF + "Ecological balance",
            "Ecological balance",
            "is the stable proportion between organisms and their environment",
        ),
        R(
            EP + "Loss of biodiversity",
            "Endangered species",
            "is a species at high risk of extinction, such as the Philippine eagle",
        ),
        R(EP + "Illegal logging", "PD 705", "is the Revised Forestry Code of the Philippines"),
        R(EP + "Illegal logging", "EO 23", "declared a moratorium on cutting timber in natural and residual forests"),
        R(PP + "Forest conservation", "EO 26", "started the National Greening Program"),
        R(EP + "Deforestation", "Kaingin", "is slash-and-burn farming that can destroy forests"),
        R(
            PP + "Sustainable development",
            "Sustainable development",
            "means meeting present needs without compromising the needs of future generations",
        ),
        R(PP + "Watershed protection", "Watershed", "is the land area that drains rain into a river, lake or the sea"),
        R(
            PP + "Marine conservation",
            "Marine protected area",
            "is a sea area where activities are limited so marine life can recover",
        ),
        R(
            PP + "Environmental impact assessment",
            "Environmental Compliance Certificate",
            "is issued by the DENR before certain projects may start",
        ),
        R(
            PP + "Energy efficiency",
            "Energy efficiency",
            "means using less energy to do the same work, as LED bulbs do",
        ),
        R(
            PP + "Water conservation",
            "Water conservation",
            "means saving water by fixing leaks and collecting rainwater",
        ),
        R(PP + "Renewable energy", "RA 9513", "is the Renewable Energy Act of 2008"),
        R(WM + "Composting", "Composting", "is the controlled decomposition of organic waste into a soil conditioner"),
        R(WM + "Waste reduction", "Waste reduction", "means producing less waste in the first place"),
        R(WM + "Reuse and recycling", "Reuse", "means using an item again for the same or another purpose"),
        R(WM + "Reuse and recycling", "Recycling", "means turning waste materials into new products"),
        R(
            WM + "Proper waste disposal",
            "Sanitary landfill",
            "is a disposal site with liners and systems to collect leachate and gas",
        ),
        R(
            WM + "Proper waste disposal",
            "Materials Recovery Facility",
            "is a barangay-level site where waste is sorted and organic waste is composted",
        ),
        R(
            WM + "Proper waste disposal",
            "Open dump",
            "is an uncontrolled disposal site, and RA 9003 allows no new ones",
        ),
    ),
    "Key terms",
    "Learn a term with its plain-language meaning, then test yourself both ways.",
)

WASTE = ClassPool(
    "waste-kinds",
    {
        "Biodegradable waste": "biodegradable waste",
        "Hazardous waste": "hazardous waste",
        "Recyclable material": "a recyclable material",
        "Residual waste": "residual waste (neither compostable nor recyclable)",
    },
    (
        I(
            WM + "Biodegradable waste",
            "a banana peel",
            "Biodegradable waste",
            "it is plant food waste that rots naturally.",
        ),
        I(
            WM + "Biodegradable waste",
            "a dried leaf",
            "Biodegradable waste",
            "it decays naturally and can be composted.",
        ),
        I(WM + "Biodegradable waste", "a fish bone", "Biodegradable waste", "it is organic and decomposes."),
        I(
            WM + "Hazardous waste",
            "a used battery",
            "Hazardous waste",
            "it contains toxic metals and needs separate, safe disposal.",
        ),
        I(WM + "Hazardous waste", "a used fluorescent lamp", "Hazardous waste", "it contains mercury."),
        I(WM + "Hazardous waste", "used motor oil", "Hazardous waste", "it is a harmful chemical waste."),
        I(
            WM + "Recyclable materials",
            "a clean cardboard box",
            "Recyclable material",
            "clean paper and cardboard can be made into new products.",
        ),
        I(
            WM + "Recyclable materials",
            "an aluminum can",
            "Recyclable material",
            "metal cans can be melted and reused.",
        ),
        I(
            WM + "Recyclable materials",
            "a clean glass bottle",
            "Recyclable material",
            "glass bottles can be processed into new glass.",
        ),
        I(
            WM + "Non-biodegradable waste",
            "a candy wrapper",
            "Residual waste",
            "it does not rot and is not accepted for recycling.",
        ),
        I(
            WM + "Non-biodegradable waste",
            "a cigarette butt",
            "Residual waste",
            "it does not break down quickly and cannot be recycled.",
        ),
        I(
            WM + "Non-biodegradable waste",
            "a disposable diaper",
            "Residual waste",
            "it does not compost and cannot be recycled.",
        ),
        I(
            WM + "Waste segregation",
            "a used battery",
            "Hazardous waste",
            "it must go in its own container, never with ordinary garbage.",
        ),
    ),
    "Under RA 9003 segregation, which kind of waste is {item}?",
    "Which of these is {phrase}?",
    "Waste segregation and kinds of waste",
    "Ask whether it rots, whether it is harmful, and whether it can become a new product.",
)

RESOURCES = ClassPool(
    "resources",
    {"Renewable": "a renewable resource", "Nonrenewable": "a nonrenewable resource"},
    (
        I(
            EF + "Renewable and nonrenewable resources",
            "sunlight",
            "Renewable",
            "it is replenished naturally all the time.",
        ),
        I(
            EF + "Renewable and nonrenewable resources",
            "wind",
            "Renewable",
            "it is replenished naturally all the time.",
        ),
        I(
            PP + "Renewable energy",
            "geothermal heat",
            "Renewable",
            "it comes from the Earth's heat, which is continually replenished.",
        ),
        I(
            PP + "Renewable energy",
            "flowing water used for hydropower",
            "Renewable",
            "rain refills rivers again and again.",
        ),
        I(EF + "Natural resources", "coal", "Nonrenewable", "it took millions of years to form."),
        I(
            EF + "Renewable and nonrenewable resources",
            "oil",
            "Nonrenewable",
            "it is a fossil fuel that cannot be replaced in a human lifetime.",
        ),
        I(
            EF + "Natural resources",
            "natural gas",
            "Nonrenewable",
            "it is a fossil fuel that cannot be replaced in a human lifetime.",
        ),
        I(
            EF + "Renewable and nonrenewable resources",
            "metal ore",
            "Nonrenewable",
            "it exists in limited amounts and takes millions of years to form.",
        ),
    ),
    "Which of these is a renewable resource?",
    "Which of these is {phrase}?",
    "Renewable and nonrenewable resources",
    "Ask: can nature replace it within a human lifetime?",
)

ACTIONS = TermPool(
    "hazard-actions",
    "action",
    (
        R(
            DR + "Earthquake safety",
            "Drop, cover and hold on",
            "is recommended when an earthquake strikes while you are indoors",
        ),
        R(DR + "Flood management", "Moving to higher ground", "is advised when a flood warning is issued"),
        R(DR + "Flood management", "Keeping drainage canals clear", "helps reduce street flooding"),
        R(
            DR + "Typhoon preparedness",
            "Preparing a go-bag with water, food, a flashlight, a radio and first aid",
            "is part of typhoon preparedness",
        ),
        R(DR + "Landslide prevention", "Keeping slopes covered with trees", "helps prevent landslides"),
        R(
            DR + "Early warning systems",
            "Communicating the warning to the people at risk",
            "is one of the four parts of an early warning system",
        ),
    ),
    "Hazard safety",
    "Match the action to its hazard: earthquake, flood, typhoon or landslide.",
)

TERM_POOLS = (LAW_NAMES, LAW_RULES, AGENCIES, PHASES, PROBLEMS, TERMS, ACTIONS)
CLASS_POOLS = (WASTE, RESOURCES)
