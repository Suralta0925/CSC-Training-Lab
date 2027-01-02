"""D1 1987 Constitution and government structure fact tables. Rows follow resources/lessons/d1a_government_branches.json and d1b_rights_articles_local.json."""

from .model import ClassPool, Row, TermPool

FP, LB, EB, JB = "Fundamental principles/", "Legislative Branch/", "Executive Branch/", "Judicial Branch/"
CC, BR, OA, GS = (
    "Constitutional Commissions/",
    "Bill of Rights/",
    "Other constitutional articles/",
    "Government structure/",
)


def R(leaf: str, answer: str, clue: str) -> Row:
    return Row("D1/" + leaf, answer, clue)


ARTICLES = TermPool(
    "articles",
    "Article of the 1987 Constitution",
    (
        R(FP + "National territory", "Article I", "covers the national territory"),
        R(
            FP + "Nature of the Philippine State",
            "Article II",
            "contains the Declaration of Principles and State Policies",
        ),
        R(BR + "Due process", "Article III", "contains the Bill of Rights"),
        R(OA + "Article IV: Citizenship", "Article IV", "covers citizenship"),
        R(OA + "Article V: Suffrage", "Article V", "covers suffrage, the right to vote"),
        R(OA + "Article VI: Legislative Department", "Article VI", "covers the Legislative Department"),
        R(OA + "Article VII: Executive Department", "Article VII", "covers the Executive Department"),
        R(OA + "Article VIII: Judicial Department", "Article VIII", "covers the Judicial Department"),
        R(OA + "Article IX: Constitutional Commissions", "Article IX", "covers the Constitutional Commissions"),
        R(OA + "Article X: Local Government", "Article X", "covers local government"),
        R(
            OA + "Article XI: Accountability of Public Officers",
            "Article XI",
            "covers the accountability of public officers",
        ),
        R(
            OA + "Article XII: National Economy and Patrimony",
            "Article XII",
            "covers the national economy and patrimony",
        ),
        R(
            OA + "Article XIII: Social Justice and Human Rights",
            "Article XIII",
            "covers social justice and human rights",
        ),
        R(
            OA + "Article XIV: Education, Science, Technology, Arts, Culture and Sports",
            "Article XIV",
            "covers education, science, technology, arts, culture and sports",
        ),
        R(OA + "Article XV: The Family", "Article XV", "covers the family"),
        R(OA + "Article XVI: General Provisions", "Article XVI", "contains the general provisions"),
        R(
            OA + "Article XVII: Amendments or Revisions",
            "Article XVII",
            "covers amendments or revisions of the Constitution",
        ),
        R(OA + "Article XVIII: Transitory Provisions", "Article XVIII", "contains the transitory provisions"),
    ),
    "Articles of the 1987 Constitution",
    "Learn the order: I territory, II principles, III rights, IV citizenship, V suffrage, VI to VIII the three branches, IX commissions, X local government, XI accountability.",
)

SECTIONS = TermPool(
    "bill-of-rights-sections",
    "section of Article III (Bill of Rights)",
    (
        R(
            BR + "Due process",
            "Section 1",
            "guarantees that no person is deprived of life, liberty or property without due process of law",
        ),
        R(BR + "Equal protection", "Section 1", "guarantees that no person is denied the equal protection of the laws"),
        R(
            BR + "Protection against unreasonable searches and seizures",
            "Section 2",
            "protects against unreasonable searches and seizures",
        ),
        R(BR + "Right to privacy", "Section 3", "protects the privacy of communication and correspondence"),
        R(
            BR + "Freedom of speech and expression",
            "Section 4",
            "bars laws that abridge freedom of speech or of expression",
        ),
        R(BR + "Freedom of the press", "Section 4", "bars laws that abridge freedom of the press"),
        R(
            BR + "Right to peaceful assembly",
            "Section 4",
            "protects the right of the people to assemble peaceably and petition the government",
        ),
        R(
            BR + "Freedom of religion",
            "Section 5",
            "guarantees free exercise of religion without discrimination or preference",
        ),
        R(BR + "Right to information", "Section 7", "recognizes the right to information on matters of public concern"),
        R(
            BR + "Rights of persons under investigation",
            "Section 12",
            "gives a person under investigation the right to remain silent and to have competent and independent counsel",
        ),
        R(
            BR + "Right to counsel",
            "Section 12",
            "gives a person under custodial investigation the right to counsel, preferably of their own choice",
        ),
        R(
            BR + "Rights of the accused",
            "Section 14",
            "gives the accused the right to be heard, to be informed of the accusation and to a speedy, impartial and public trial",
        ),
        R(BR + "Writ of habeas corpus", "Section 15", "protects the privilege of the writ of habeas corpus"),
        R(
            BR + "Right against self-incrimination",
            "Section 17",
            "says no person shall be compelled to be a witness against himself",
        ),
        R(
            BR + "Protection against cruel and unusual punishment",
            "Section 19",
            "bars excessive fines and cruel, degrading or inhuman punishment",
        ),
        R(BR + "Double jeopardy", "Section 21", "bars being put twice in jeopardy of punishment for the same offense"),
    ),
    "Sections of the Bill of Rights",
    "Anchor a few: 1 due process and equal protection, 2 searches, 3 privacy, 4 speech, press and assembly, 5 religion, 12 investigation, 17 self-incrimination, 21 double jeopardy.",
)

FIGURES = TermPool(
    "constitution-figures",
    "figure",
    (
        R(
            EB + "Qualifications and terms of office",
            "Six years",
            "is the term of the President, who may not be re-elected",
        ),
        R(
            LB + "Qualifications of senators and representatives",
            "Three years",
            "is the term of a member of the House of Representatives",
        ),
        R(LB + "Senate", "24", "is the number of senators"),
        R(
            JB + "Supreme Court",
            "15",
            "is the number of members of the Supreme Court, the Chief Justice and 14 Associate Justices",
        ),
        R(
            CC + "Independence of constitutional commissions",
            "Seven years",
            "is the term of the chairman and commissioners of a Constitutional Commission, without reappointment",
        ),
        R(
            EB + "Qualifications and terms of office",
            "40 years old",
            "is the minimum age of the President on the day of the election",
        ),
        R(
            LB + "Qualifications of senators and representatives",
            "35 years old",
            "is the minimum age of a senator on the day of the election",
        ),
        R(
            LB + "Qualifications of senators and representatives",
            "25 years old",
            "is the minimum age of a member of the House of Representatives",
        ),
        R(
            JB + "Qualifications of justices",
            "70 years old",
            "is the retirement age of members of the Supreme Court and judges of lower courts",
        ),
        R(EB + "Veto powers", "30 days", "is the time the President has to act on a bill passed by Congress"),
        R(
            EB + "Veto powers",
            "Two-thirds of all Members of each House",
            "is the vote needed to override a presidential veto",
        ),
        R(
            LB + "Impeachment powers",
            "Two-thirds of all Members of the Senate",
            "is the vote needed to convict an impeached official",
        ),
        R(
            EB + "Commander-in-Chief powers",
            "60 days",
            "is the longest that martial law or the suspension of the writ of habeas corpus may last at first",
        ),
    ),
    "Numbers in the Constitution",
    "Pair each number with its office: 6 years President, 3 years House, 24 senators, 15 justices, 7 years commissioners.",
)

BODIES = TermPool(
    "d1-bodies",
    "body or office",
    (
        R(
            LB + "Congress of the Philippines",
            "Congress",
            "is the lawmaking body made up of the Senate and the House of Representatives",
        ),
        R(
            LB + "Impeachment powers",
            "House of Representatives",
            "has the exclusive power to initiate impeachment cases",
        ),
        R(LB + "Impeachment powers", "Senate", "has the sole power to try and decide impeachment cases"),
        R(
            JB + "Supreme Court",
            "Supreme Court",
            "is the highest court and is made up of a Chief Justice and 14 Associate Justices",
        ),
        R(
            EB + "Appointment powers",
            "Commission on Appointments",
            "confirms appointments such as heads of executive departments, ambassadors and senior military officers",
        ),
        R(
            JB + "Independence of the judiciary",
            "Judicial and Bar Council",
            "recommends nominees for appointment to the judiciary",
        ),
        R(
            EB + "President and Vice President",
            "President",
            "is the head of state and government and the Commander-in-Chief of the armed forces",
        ),
        R(
            CC + "Civil Service Commission (CSC)",
            "Civil Service Commission",
            "is the central personnel agency of the government",
        ),
        R(
            CC + "Commission on Elections (COMELEC)",
            "Commission on Elections",
            "enforces and administers the laws relating to elections",
        ),
        R(
            CC + "Commission on Audit (COA)",
            "Commission on Audit",
            "examines and audits the use of government funds and property",
        ),
    ),
    "Who does what in government",
    "Match the body to its job: Congress makes laws, the President executes, the courts interpret.",
)

CHECKS = TermPool(
    "checks-and-balances",
    "check or principle",
    (
        R(
            GS + "Checks and balances",
            "Separation of powers",
            "divides government power among the legislative, executive and judicial branches",
        ),
        R(EB + "Veto powers", "Veto", "lets the President reject a bill passed by Congress"),
        R(JB + "Judicial review", "Judicial review", "lets the courts declare a law or act unconstitutional"),
        R(
            LB + "Impeachment powers",
            "Impeachment",
            "lets Congress remove the President, Vice President, justices, commissioners and the Ombudsman for impeachable offenses",
        ),
        R(LB + "Legislative powers", "Power of the purse", "belongs to Congress, which approves the national budget"),
        R(
            EB + "Pardoning powers",
            "Pardon",
            "is the President's power, after final conviction, to excuse a penalty, except in cases of impeachment",
        ),
        R(
            EB + "Commander-in-Chief powers",
            "Calling out the armed forces",
            "is the President's power to prevent or suppress lawless violence, invasion or rebellion",
        ),
        R(
            FP + "Civilian supremacy over the military",
            "Civilian supremacy",
            "means the armed forces are at all times under the authority of elected civilian officials",
        ),
        R(
            FP + "Sovereignty of the people",
            "Sovereignty of the people",
            "means ultimate authority resides in the people, and all government authority emanates from them",
        ),
        R(
            FP + "Republican and democratic principles",
            "Republicanism",
            "means the Philippines is a democratic and republican State with officials chosen by the people",
        ),
        R(
            FP + "Separation of Church and State",
            "Separation of Church and State",
            "keeps religious institutions and the State independent of each other; the Constitution calls this separation inviolable",
        ),
        R(
            FP + "Public accountability",
            "Public trust",
            "is what a public office is, and officials must answer to the people",
        ),
        R(
            JB + "Judicial power",
            "Judicial power",
            "is the duty of courts to settle actual controversies and to decide grave abuse of discretion by any branch",
        ),
    ),
    "Principles and checks and balances",
    "Each branch has a check on the others: veto, judicial review, impeachment, the budget.",
)

LOCAL = TermPool(
    "local-government",
    "local government term",
    (
        R(GS + "Barangays", "Barangay", "is the basic political unit of government"),
        R(GS + "Local chief executives", "Punong barangay", "is the local chief executive of a barangay"),
        R(GS + "Local chief executives", "Mayor", "is the local chief executive of a city or municipality"),
        R(GS + "Provinces", "Governor", "is the local chief executive of a province"),
        R(GS + "Local legislative councils", "Sangguniang Bayan", "is the legislative council of a municipality"),
        R(GS + "Cities", "Sangguniang Panlungsod", "is the legislative council of a city"),
        R(GS + "Provinces", "Sangguniang Panlalawigan", "is the legislative council of a province"),
        R(GS + "Barangays", "Sangguniang Barangay", "is the legislative council of a barangay"),
        R(
            GS + "Decentralization",
            "Decentralization",
            "means transferring powers and responsibilities from the national government to local governments",
        ),
        R(
            GS + "Local autonomy",
            "Local autonomy",
            "means local governments govern themselves within the limits of the law",
        ),
        R(
            GS + "Local government units",
            "Local Government Code of 1991",
            "is RA 7160, the law that put decentralization into practice",
        ),
    ),
    "Local government",
    "Each level has an executive and a council: barangay, municipality, city, province.",
)

TERM_POOLS = (ARTICLES, SECTIONS, FIGURES, BODIES, CHECKS, LOCAL)
CLASS_POOLS: tuple[ClassPool, ...] = ()
