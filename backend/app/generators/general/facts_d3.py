"""D3 Human rights and peace fact tables. Rows follow resources/lessons/d3_human_rights_peace.json."""

from .model import ClassPool, Row, TermPool

FH, IF, HP = "Fundamental human rights/", "International frameworks/", "Human rights in the Philippines/"
PC, PS, VP = "Peace and conflict concepts/", "Peace and security issues/", "Violations and protections/"


def R(leaf: str, answer: str, clue: str) -> Row:
    return Row("D3/" + leaf, answer, clue)


RIGHT_KINDS = TermPool(
    "right-kinds",
    "kind of rights",
    (
        R(FH + "Definition of human rights", "Human rights", "are the rights every person has simply by being human"),
        R(
            FH + "Universal human rights",
            "Universal human rights",
            "belong to every person everywhere, whatever their nationality, sex or status",
        ),
        R(
            FH + "Civil rights",
            "Civil rights",
            "protect individual freedom, such as life, liberty and equality before the law",
        ),
        R(
            FH + "Political rights",
            "Political rights",
            "let people take part in government, such as voting and running for office",
        ),
        R(FH + "Economic rights", "Economic rights", "cover work, fair wages and safe working conditions"),
        R(FH + "Social rights", "Social rights", "cover health care, social security and housing"),
        R(FH + "Cultural rights", "Cultural rights", "protect a people's language, traditions and cultural life"),
        R(
            FH + "Collective rights",
            "Collective rights",
            "belong to groups or peoples, such as the right to self-determination and to a healthy environment",
        ),
    ),
    "Kinds of human rights",
    "Think of who holds the right and what it protects: freedom (civil), participation (political), livelihood (economic), welfare (social), identity (cultural), groups (collective).",
)

INSTRUMENTS = TermPool(
    "instruments",
    "treaty or law",
    (
        R(
            IF + "Universal Declaration of Human Rights (UDHR)",
            "UDHR",
            "is the Universal Declaration of Human Rights, adopted by the UN General Assembly in 1948",
        ),
        R(
            IF + "International Covenant on Civil and Political Rights (ICCPR)",
            "ICCPR",
            "is the International Covenant on Civil and Political Rights",
        ),
        R(
            IF + "International Covenant on Economic, Social and Cultural Rights (ICESCR)",
            "ICESCR",
            "is the International Covenant on Economic, Social and Cultural Rights",
        ),
        R(
            IF + "Convention on the Rights of the Child (CRC)",
            "CRC",
            "is the Convention on the Rights of the Child, adopted in 1989",
        ),
        R(
            IF + "Convention on the Elimination of All Forms of Discrimination Against Women (CEDAW)",
            "CEDAW",
            "is the 1979 Convention on the Elimination of All Forms of Discrimination Against Women",
        ),
        R(
            IF + "Convention on the Rights of Persons with Disabilities (CRPD)",
            "CRPD",
            "is the Convention on the Rights of Persons with Disabilities, adopted in 2006",
        ),
        R(VP + "Torture", "UN Convention against Torture", "is the 1984 treaty that bans torture"),
        R(
            VP + "Protection of civilians",
            "Geneva Conventions",
            "are the 1949 treaties that protect civilians, the wounded and prisoners in armed conflict",
        ),
        R(
            HP + "Rights of children",
            "RA 7610",
            "is the Special Protection of Children Against Abuse, Exploitation and Discrimination Act",
        ),
        R(HP + "Rights of women", "RA 9710", "is the Magna Carta of Women"),
        R(VP + "Gender-based violence", "RA 9262", "is the Anti-Violence Against Women and Their Children Act of 2004"),
        R(HP + "Rights of indigenous peoples", "RA 8371", "is the Indigenous Peoples' Rights Act of 1997"),
        R(HP + "Rights of persons with disabilities", "RA 7277", "is the Magna Carta for Disabled Persons"),
        R(
            HP + "Rights of workers",
            "Labor Code of the Philippines",
            "is Presidential Decree 442, the basic law on employment and workers' rights",
        ),
        R(HP + "Rights of vulnerable sectors", "RA 9994", "is the Expanded Senior Citizens Act of 2010"),
        R(VP + "Human trafficking", "RA 9208", "is the Anti-Trafficking in Persons Act of 2003"),
        R(VP + "Torture", "RA 9745", "is the Anti-Torture Act of 2009"),
        R(VP + "Enforced disappearance", "RA 10353", "is the Anti-Enforced or Involuntary Disappearance Act of 2012"),
        R(PS + "Terrorism", "RA 11479", "is the Anti-Terrorism Act of 2020"),
        R(
            VP + "Protection of civilians",
            "RA 9851",
            "is the Philippine Act on Crimes Against International Humanitarian Law, Genocide and Other Crimes Against Humanity",
        ),
        R(
            PS + "Bangsamoro peace process",
            "RA 11054",
            "is the Organic Law for the Bangsamoro Autonomous Region in Muslim Mindanao",
        ),
        R(
            HP + "Commission on Human Rights (CHR)",
            "Commission on Human Rights",
            "is the independent constitutional body created by the 1987 Constitution to investigate human rights violations",
        ),
        R(
            HP + "Constitutional protection of human rights",
            "Article III",
            "is the Bill of Rights of the 1987 Constitution",
        ),
    ),
    "Human rights treaties and Philippine laws",
    "Pair each law number with its subject: 7610 children, 9710 women, 9262 violence against women, 8371 indigenous peoples, 7277 disability, 9208 trafficking, 9745 torture, 10353 disappearance.",
)

CONCEPTS = TermPool(
    "peace-concepts",
    "term",
    (
        R(
            PC + "Definition of peace",
            "Peace",
            "is a condition of safety, justice and harmony in which people can live without fear of violence",
        ),
        R(PC + "Positive and negative peace", "Negative peace", "is the absence of violence or war"),
        R(
            PC + "Positive and negative peace",
            "Positive peace",
            "is the presence of justice, equality and cooperation, not only the absence of war",
        ),
        R(
            PC + "Conflict resolution",
            "Conflict resolution",
            "is ending a dispute by addressing the needs of all sides",
        ),
        R(PC + "Conflict prevention", "Conflict prevention", "means acting early so that disputes do not turn violent"),
        R(
            PC + "Mediation",
            "Mediation",
            "is when a neutral third party helps the sides reach an agreement but does not impose a decision",
        ),
        R(PC + "Negotiation", "Negotiation", "is direct talks between the sides to reach an agreement"),
        R(PC + "Reconciliation", "Reconciliation", "is rebuilding relationships and trust after a conflict"),
        R(PC + "Peacebuilding", "Peacebuilding", "means addressing the root causes of conflict to build lasting peace"),
        R(
            PC + "Dialogue and diplomacy",
            "Dialogue",
            "is open, respectful conversation to understand each other's views",
        ),
        R(
            PC + "Dialogue and diplomacy",
            "Diplomacy",
            "is the peaceful management of relations between states through talks",
        ),
        R(PS + "Armed conflict", "Armed conflict", "is organized fighting between armed groups or forces"),
        R(PS + "Insurgency", "Insurgency", "is an organized armed rebellion against a government"),
        R(PS + "Terrorism", "Terrorism", "is the use of violence or threats to spread fear for political aims"),
        R(
            PS + "Internal displacement",
            "Internal displacement",
            "is when people are forced to flee their homes but stay within their own country",
        ),
        R(
            PS + "Social inequality",
            "Social inequality",
            "is unequal access to resources and opportunities among groups in a society",
        ),
        R(
            PS + "Religious and cultural discrimination",
            "Religious and cultural discrimination",
            "is unfair treatment of people because of their faith or culture",
        ),
        R(
            PS + "Bangsamoro peace process",
            "Comprehensive Agreement on the Bangsamoro",
            "is the 2014 peace agreement between the national government and the MILF",
        ),
        R(
            PS + "Bangsamoro peace process",
            "BARMM",
            "is the Bangsamoro Autonomous Region in Muslim Mindanao, which replaced the ARMM",
        ),
        R(
            PS + "Transitional justice",
            "Transitional justice",
            "is how a society deals with past abuses through truth-telling, accountability, reparations and reform",
        ),
        R(
            PS + "Community-based peacebuilding",
            "Community-based peacebuilding",
            "is peace work led by local people and groups in their own communities",
        ),
        R(
            VP + "Torture",
            "Torture",
            "is intentionally inflicting severe physical or mental pain, for example to get a confession, by or with the consent of a public official",
        ),
        R(
            VP + "Enforced disappearance",
            "Enforced disappearance",
            "is the arrest or detention of a person by the State or its agents followed by a refusal to say where the person is",
        ),
        R(
            VP + "Extrajudicial killing",
            "Extrajudicial killing",
            "is a killing carried out without any lawful court process, by state agents or with their acquiescence",
        ),
        R(
            VP + "Human trafficking",
            "Human trafficking",
            "is recruiting or moving people by force, fraud or coercion in order to exploit them",
        ),
        R(
            VP + "Discrimination",
            "Discrimination",
            "is unfair treatment of people because of their sex, religion, ethnicity or another characteristic",
        ),
        R(
            VP + "Child abuse",
            "Child abuse",
            "is maltreatment of a child, including physical, sexual or emotional harm and neglect",
        ),
        R(
            VP + "Gender-based violence",
            "Gender-based violence",
            "is violence directed at a person because of their gender, most often against women and girls",
        ),
        R(
            VP + "Protection of civilians",
            "Protection of civilians",
            "is the duty of parties to an armed conflict to spare people who are not fighting",
        ),
        R(
            VP + "Access to justice",
            "Access to justice",
            "is the ability of people to seek and obtain a fair remedy through courts or other bodies",
        ),
    ),
    "Peace, conflict and human rights terms",
    "Learn each term as a plain one-line meaning, then test yourself both ways.",
)

TERM_POOLS = (RIGHT_KINDS, INSTRUMENTS, CONCEPTS)
CLASS_POOLS: tuple[ClassPool, ...] = ()
