"""D2 Code of Conduct (RA 6713) fact tables. Every row matches a statement in resources/lessons/d2_code_of_conduct.json."""

from .model import ClassPool, Row, TermPool

FD, ES, PA = "Fundamental duties/", "Ethical standards/", "Prohibited acts and transactions/"
SA, OP, RC = "SALN/", "Other provisions/", "Related public service concepts/"


def R(leaf: str, answer: str, clue: str) -> Row:
    return Row("D2/" + leaf, answer, clue)


NORMS = TermPool(
    "norms",
    "norm of conduct",
    (
        R(
            FD + "Commitment to public interest",
            "Commitment to public interest",
            "means putting the public interest above personal interest",
        ),
        R(
            FD + "Professionalism",
            "Professionalism",
            "means performing duties with the highest degree of excellence, intelligence and skill",
        ),
        R(
            FD + "Justness and sincerity",
            "Justness and sincerity",
            "means acting fairly and sincerely and not discriminating against anyone, especially the poor and underprivileged",
        ),
        R(
            FD + "Political neutrality",
            "Political neutrality",
            "means serving everyone without unfair discrimination, regardless of party affiliation or preference",
        ),
        R(
            FD + "Responsiveness to the public",
            "Responsiveness to the public",
            "means giving prompt, courteous and adequate service and avoiding red tape",
        ),
        R(
            FD + "Nationalism and patriotism",
            "Nationalism and patriotism",
            "means being loyal to the Republic and the Filipino people and promoting locally produced goods, resources and technology",
        ),
        R(
            FD + "Commitment to democracy",
            "Commitment to democracy",
            "means upholding the democratic way of life, the Constitution and the supremacy of civilian authority over the military",
        ),
        R(
            FD + "Simple living",
            "Simple living",
            "means leading a modest life appropriate to one's position and income and avoiding extravagance",
        ),
    ),
    "The eight norms of conduct (RA 6713, Sec. 4)",
    "Learn the eight norms as pairs: name and one plain phrase.",
)

SECTIONS = TermPool(
    "sections",
    "section of RA 6713",
    (
        R(
            FD + "Commitment to public interest",
            "Section 4",
            "sets out the norms of conduct of public officials and employees",
        ),
        R(
            FD + "Responsiveness to the public",
            "Section 5",
            "lists duties such as acting promptly on letters and requests",
        ),
        R(
            PA + "Conflict of financial and material interests",
            "Section 7",
            "bars having a financial or material interest in a transaction that needs the approval of one's office",
        ),
        R(
            PA + "Restrictions on outside employment",
            "Section 7",
            "restricts outside employment and the private practice of a profession",
        ),
        R(
            PA + "Misuse of confidential information",
            "Section 7",
            "bars using confidential information obtained in office for private gain",
        ),
        R(
            PA + "Improper disclosure of information",
            "Section 7",
            "bars divulging confidential information to people who are not allowed to have it",
        ),
        R(
            PA + "Solicitation or acceptance of gifts",
            "Section 7",
            "bars soliciting or accepting gifts or anything of monetary value in connection with official transactions",
        ),
        R(SA + "Declaration of assets", "Section 8", "requires a sworn statement of assets, liabilities and net worth"),
        R(
            SA + "Business interests",
            "Section 8",
            "requires disclosure of business interests and financial connections",
        ),
        R(
            SA + "Filing requirements and deadlines",
            "Section 8",
            "requires a first SALN within 30 days after assuming office and a new one every year",
        ),
        R(
            SA + "Public accessibility",
            "Section 8",
            "makes filed statements available for inspection at reasonable hours",
        ),
        R(
            OP + "Disclosure of personal interests",
            "Section 8",
            "requires officials to identify and disclose their relatives in government",
        ),
        R(
            OP + "Divestment",
            "Section 9",
            "requires an official with a conflict of interest to resign from the private business or divest shareholdings",
        ),
        R(
            OP + "Review and compliance procedures",
            "Section 10",
            "has congressional committees review whether SALNs are filed on time, complete and in proper form",
        ),
        R(
            OP + "Administrative sanctions",
            "Section 11",
            "provides penalties such as a fine, suspension or removal from office after due notice and hearing",
        ),
    ),
    "Where things are in RA 6713",
    "Remember the order: 4 norms, 5 duties, 7 prohibitions, 8 SALN, 9 divestment, 10 review, 11 penalties.",
)

FIGURES = TermPool(
    "figures",
    "figure",
    (
        R(
            OP + "Divestment",
            "30 days",
            "is the time after assuming office within which an official must resign from a conflicting private business",
        ),
        R(
            OP + "Divestment",
            "60 days",
            "is the time after assuming office within which an official must divest conflicting shareholdings",
        ),
        R(
            SA + "Declaration of assets",
            "Under 18 years old",
            "is the age of the unmarried children living in the household whose assets are included in the official's SALN",
        ),
        R(
            PA + "Restrictions on outside employment",
            "One year",
            "is the period after leaving office for which the prohibitions on public officials generally continue",
        ),
    ),
    "Numbers in RA 6713",
    "Divestment: resign within 30 days, divest shares within 60 days.",
)

ETHICS = TermPool(
    "ethics",
    "value or concept",
    (
        R(ES + "Honesty", "Honesty", "is telling the truth and using public resources honestly"),
        R(ES + "Integrity", "Integrity", "is acting on sound principles even when nobody is watching"),
        R(ES + "Accountability", "Accountability", "is answering to the people for your acts"),
        R(ES + "Fairness", "Fairness", "is treating people equally, without favorites"),
        R(ES + "Respect for citizens", "Respect for citizens", "is courteous and dignified service"),
        R(
            ES + "Avoidance of conflicts of interest",
            "Conflict of interest",
            "arises when a personal interest could influence, or seem to influence, official duty",
        ),
        R(RC + "Transparency", "Transparency", "means making decisions and records open to the public"),
        R(RC + "Public trust", "Public trust", "means that public power is held on behalf of the people"),
        R(
            RC + "Good governance",
            "Good governance",
            "means managing public affairs openly, fairly and effectively for the people",
        ),
        R(
            RC + "Citizen-centered service",
            "Citizen-centered service",
            "puts the needs and convenience of citizens first",
        ),
        R(
            RC + "Anti-corruption",
            "Anti-corruption",
            "means preventing and punishing the abuse of public office for private gain",
        ),
    ),
    "Ethical values and public service concepts",
    "Tie each value to one everyday example.",
)

BODIES = TermPool(
    "laws-bodies",
    "law or body",
    (
        R(
            OP + "Accountability of public officials",
            "RA 6713",
            "is the Code of Conduct and Ethical Standards for Public Officials and Employees",
        ),
        R(RC + "Anti-corruption", "RA 3019", "is the Anti-Graft and Corrupt Practices Act"),
        R(RC + "Anti-corruption", "Ombudsman", "investigates and prosecutes graft and corruption by public officials"),
        R(RC + "Good governance", "Civil Service Commission", "is the central personnel agency of the government"),
        R(RC + "Accountability", "Commission on Audit", "audits the use of government funds"),
        R(RC + "Citizen-centered service", "RA 9485", "is the Anti-Red Tape Act of 2007"),
    ),
    "Laws and bodies for public service",
    "Pair each with its job: RA 3019 graft, RA 9485 red tape, Ombudsman prosecutes, COA audits.",
)

TERM_POOLS = (NORMS, SECTIONS, FIGURES, ETHICS, BODIES)
CLASS_POOLS: tuple[ClassPool, ...] = ()
