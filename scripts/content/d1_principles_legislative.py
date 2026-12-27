"""D1 questions, part 1: Article II principles, Article I territory, Article VI Legislative Department, and the impeachment and amendment rules.
Every line cites the provision of the 1987 Constitution it rests on. Source: the Constitution's text, cross-checked against constituteproject.org."""


def add(Q):
    # ------------------------------------------------------------- Fundamental principles
    L = "Nature of the Philippine State"
    Q(
        L,
        1,
        "Under Article II, Section 1 of the 1987 Constitution, the Philippines is:",
        "a democratic and republican State",
        ["a federal and parliamentary State", "a unitary socialist State", "a constitutional monarchy"],
        "Art. II, Sec. 1",
    )
    Q(
        L,
        1,
        "The Philippines renounces ___ as an instrument of national policy.",
        "war",
        ["foreign trade", "military alliances", "diplomatic relations"],
        "Art. II, Sec. 2",
    )
    Q(
        L,
        2,
        "The Constitution adopts the generally accepted principles of international law as part of the:",
        "law of the land",
        ["supreme law of the land", "Constitution itself", "executive policy of the President"],
        "Art. II, Sec. 2",
    )
    Q(
        L,
        2,
        "Which policy on nuclear weapons does the Constitution state?",
        "Freedom from nuclear weapons in the national territory, consistent with the national interest",
        [
            "Nuclear weapons are allowed for national defense",
            "Nuclear weapons are allowed only in wartime",
            "The matter is left to the President alone",
        ],
        "Art. II, Sec. 8",
    )
    Q(
        L,
        2,
        "In its relations with other states, the paramount consideration is national sovereignty, territorial integrity, national interest, and the right to:",
        "self-determination",
        ["economic growth", "regional leadership", "free trade"],
        "Art. II, Sec. 7",
    )
    Q(
        L,
        3,
        "Which Article of the 1987 Constitution contains the Declaration of Principles and State Policies?",
        "Article II",
        ["Article I", "Article III", "Article XI"],
        "Art. II",
    )

    L = "Sovereignty of the people"
    Q(
        L,
        1,
        "Sovereignty resides in the people, and all government authority emanates from:",
        "them",
        ["Congress", "the President", "the Supreme Court"],
        "Art. II, Sec. 1",
    )
    Q(
        L,
        1,
        "Which two powers does the Constitution reserve to the people in lawmaking?",
        "Initiative and referendum",
        ["Veto and pardon", "Impeachment and censure", "Certiorari and mandamus"],
        "Art. VI, Sec. 1",
    )
    Q(
        L,
        2,
        "Congress may propose amendments to the Constitution upon a vote of:",
        "three-fourths of all its Members",
        ["two-thirds of all its Members", "a majority of all its Members", "three-fourths of the Members present"],
        "Art. XVII, Sec. 1",
    )
    Q(
        L,
        2,
        "Amendments are valid when ratified by:",
        "a majority of the votes cast in a plebiscite",
        [
            "two-thirds of all registered voters",
            "a majority of all Members of Congress",
            "a decision of the Supreme Court",
        ],
        "Art. XVII, Sec. 4",
    )
    Q(
        L,
        3,
        "A people's initiative to amend the Constitution needs a petition of at least what share of registered voters?",
        "12 percent",
        ["10 percent", "15 percent", "20 percent"],
        "Art. XVII, Sec. 2",
    )
    Q(
        L,
        3,
        "In a people's initiative to amend the Constitution, every legislative district must be represented by at least what share of its registered voters?",
        "3 percent",
        ["1 percent", "5 percent", "10 percent"],
        "Art. XVII, Sec. 2",
    )
    Q(
        L,
        3,
        "The plebiscite on a proposed amendment is held not earlier than 60 days nor later than ___ days after approval of the amendment.",
        "90",
        ["30", "120", "180"],
        "Art. XVII, Sec. 4",
    )

    L = "Republican and democratic principles"
    Q(
        L,
        1,
        "Executive power is vested in the:",
        "President",
        ["Prime Minister", "Cabinet", "Congress"],
        "Art. VII, Sec. 1",
    )
    Q(
        L,
        1,
        "Legislative power is vested in:",
        "the Congress, consisting of a Senate and a House of Representatives",
        ["the Senate alone", "the President and the Cabinet", "the Congress and the Supreme Court"],
        "Art. VI, Sec. 1",
    )
    Q(
        L,
        1,
        "Judicial power is vested in:",
        "one Supreme Court and such lower courts as may be established by law",
        [
            "the Supreme Court and the Court of Appeals only",
            "the Department of Justice",
            "the President and Congress jointly",
        ],
        "Art. VIII, Sec. 1",
    )
    Q(
        L,
        2,
        "Which principle holds that each branch of government exercises its own powers and not those of another?",
        "Separation of powers",
        ["Judicial review", "Delegation of powers", "Doctrine of necessary implication"],
        "Arts. VI, VII and VIII",
        "The Constitution assigns legislative, executive and judicial power to three different branches.",
    )
    Q(
        L,
        2,
        "In a republican State, public officials derive their authority from, and are accountable to:",
        "the people",
        ["a ruling family", "the armed forces", "a single political party"],
        "Art. II, Sec. 1; Art. XI, Sec. 1",
    )
    Q(
        L,
        3,
        "Which Article of the Constitution provides for the right of suffrage?",
        "Article V",
        ["Article III", "Article IV", "Article VI"],
        "Art. V",
    )

    L = "Civilian supremacy over the military"
    Q(
        L,
        1,
        "Civilian authority is, at all times, ___ over the military.",
        "supreme",
        ["equal", "subordinate", "independent"],
        "Art. II, Sec. 3",
    )
    Q(
        L,
        1,
        "The Armed Forces of the Philippines is the ___ of the people and the State.",
        "protector",
        ["regulator", "legislator", "employer"],
        "Art. II, Sec. 3",
    )
    Q(
        L,
        1,
        "Who is the Commander-in-Chief of all armed forces of the Philippines?",
        "The President",
        ["The AFP Chief of Staff", "The Secretary of National Defense", "The Senate President"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        2,
        "The prime duty of the Government is to:",
        "serve and protect the people",
        ["promote economic growth", "maintain the armed forces", "collect taxes"],
        "Art. II, Sec. 4",
    )
    Q(
        L,
        2,
        "The Constitution says the armed forces shall be insulated from:",
        "partisan politics",
        ["civil courts", "local governments", "the Civil Service Commission"],
        "Art. XVI, Sec. 5(3)",
    )
    Q(
        L,
        3,
        "Members of the armed forces must take an oath or affirmation to uphold and defend the:",
        "Constitution",
        ["President", "Commander-in-Chief", "Congress"],
        "Art. XVI, Sec. 5(1)",
    )
    Q(
        L,
        3,
        "Which statement about a state of martial law is TRUE?",
        "The Constitution is not suspended and the civil courts continue to function",
        [
            "The Constitution is suspended",
            "Military courts take jurisdiction over all civilians",
            "The writ of habeas corpus is automatically suspended",
        ],
        "Art. VII, Sec. 18",
    )

    L = "Separation of Church and State"
    Q(
        L,
        1,
        "The separation of Church and State shall be:",
        "inviolable",
        ["flexible", "relative", "optional"],
        "Art. II, Sec. 6",
    )
    Q(
        L,
        2,
        "No law shall be made respecting an establishment of religion, or prohibiting the ___ thereof.",
        "free exercise",
        ["public display", "teaching", "taxation"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        2,
        "No religious test shall be required for the exercise of:",
        "civil or political rights",
        ["tax obligations", "court proceedings", "military service"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        2,
        "Religious profession and worship are allowed:",
        "without discrimination or preference",
        ["only for recognized religions", "only in places of worship", "only if registered with the State"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        3,
        "Public money may be paid to a priest only when he is assigned to:",
        "the armed forces, a penal institution, or a government orphanage or leprosarium",
        ["a public school", "a government hospital", "a barangay hall"],
        "Art. VI, Sec. 29(2)",
    )
    Q(
        L,
        3,
        "Which property is exempt from taxation under the Constitution?",
        "Lands and buildings actually, directly, and exclusively used for religious, charitable, or educational purposes",
        [
            "Any land owned by a religious group",
            "Commercial buildings rented out by a church",
            "The personal salaries of priests",
        ],
        "Art. VI, Sec. 28(3)",
    )

    L = "National territory"
    Q(
        L,
        1,
        "Which Article of the 1987 Constitution defines the national territory?",
        "Article I",
        ["Article II", "Article III", "Article X"],
        "Art. I",
    )
    Q(
        L,
        2,
        "The national territory comprises the Philippine archipelago and all other territories over which the Philippines has:",
        "sovereignty or jurisdiction",
        ["ownership or lease", "claims or treaty rights", "trade or military access"],
        "Art. I",
    )
    Q(
        L,
        2,
        "The waters around, between, and connecting the islands of the archipelago form part of the Philippines':",
        "internal waters",
        ["international waters", "contiguous zone", "high seas"],
        "Art. I",
    )
    Q(
        L,
        2,
        "The national territory includes its terrestrial, fluvial, and ___ domains.",
        "aerial",
        ["cultural", "economic", "political"],
        "Art. I",
    )
    Q(
        L,
        3,
        "The nation's marine wealth in its archipelagic waters, territorial sea, and exclusive economic zone is reserved exclusively to:",
        "Filipino citizens",
        ["foreign investors", "the United Nations", "ASEAN member states"],
        "Art. XII, Sec. 2",
    )

    L = "Public accountability"
    Q(
        L,
        1,
        "A public office is a:",
        "public trust",
        ["private right", "personal privilege", "political reward"],
        "Art. XI, Sec. 1",
    )
    Q(
        L,
        1,
        "Public officers and employees must at all times be accountable to the:",
        "people",
        ["President", "political party leaders", "their superiors only"],
        "Art. XI, Sec. 1",
    )
    Q(
        L,
        2,
        "Public officers must serve with responsibility, integrity, loyalty, and efficiency, and lead ___ lives.",
        "modest",
        ["luxurious", "private", "secluded"],
        "Art. XI, Sec. 1",
    )
    Q(
        L,
        2,
        "A public officer must submit a declaration of assets, liabilities, and net worth:",
        "upon assumption of office and as often as required by law",
        ["only on retirement", "only when charged with a crime", "only if elected"],
        "Art. XI, Sec. 17",
    )
    Q(
        L,
        3,
        "The State's right to recover properties unlawfully acquired by public officials shall not be barred by:",
        "prescription, laches, or estoppel",
        ["a presidential pardon", "a change of administration", "a Senate resolution"],
        "Art. XI, Sec. 15",
    )
    Q(
        L,
        3,
        "The independent Office of the Ombudsman is also known as the:",
        "Tanodbayan",
        ["Katiwala", "Lupong Tagapamayapa", "Kalihim"],
        "Art. XI, Sec. 5",
    )

    # ------------------------------------------------------------- Legislative Branch
    L = "Congress of the Philippines"
    Q(
        L,
        1,
        "The Congress of the Philippines consists of:",
        "a Senate and a House of Representatives",
        ["a Senate and a Cabinet", "a House and a Supreme Court", "a Senate alone"],
        "Art. VI, Sec. 1",
    )
    Q(
        L,
        2,
        "Congress convenes once every year on the:",
        "fourth Monday of July",
        ["first Monday of July", "third Monday of August", "fourth Monday of June"],
        "Art. VI, Sec. 15",
    )
    Q(
        L,
        2,
        "A quorum to do business in each House is:",
        "a majority of its Members",
        ["two-thirds of its Members", "one-third of its Members", "three-fourths of its Members"],
        "Art. VI, Sec. 16(2)",
    )
    Q(
        L,
        2,
        "Who may call a special session of Congress at any time?",
        "The President",
        ["The Senate President", "The Chief Justice", "The Speaker"],
        "Art. VI, Sec. 15",
    )
    Q(
        L,
        3,
        "Neither House may adjourn for more than ___ days without the consent of the other.",
        "three",
        ["one", "seven", "thirty"],
        "Art. VI, Sec. 16(5)",
    )
    Q(
        L,
        3,
        "A petition for initiative on a statute needs at least what share of registered voters, with at least 3 percent in every legislative district?",
        "10 percent",
        ["5 percent", "12 percent", "20 percent"],
        "Art. VI, Sec. 32",
    )

    L = "Senate"
    Q(L, 1, "The Senate is composed of how many Senators?", "24", ["12", "100", "250"], "Art. VI, Sec. 2")
    Q(
        L,
        1,
        "Senators are elected by:",
        "the qualified voters of the Philippines at large",
        ["legislative districts", "regional councils", "the House of Representatives"],
        "Art. VI, Sec. 2",
    )
    Q(
        L,
        2,
        "The term of office of a Senator is:",
        "six years",
        ["three years", "four years", "nine years"],
        "Art. VI, Sec. 4",
    )
    Q(
        L,
        2,
        "A Senator may not serve for more than ___ consecutive terms.",
        "two",
        ["one", "three", "four"],
        "Art. VI, Sec. 4",
    )
    Q(
        L,
        2,
        "The Senate President is elected by:",
        "a majority vote of all its Members",
        ["two-thirds of its Members", "appointment by the President", "a plurality of the Members present"],
        "Art. VI, Sec. 16(1)",
    )
    Q(
        L,
        3,
        "Conviction in an impeachment trial requires the concurrence of:",
        "two-thirds of all the Members of the Senate",
        ["a majority of all Senators", "three-fourths of all Senators", "a majority of the Senators present"],
        "Art. XI, Sec. 3(6)-(7)",
    )
    Q(
        L,
        3,
        "A treaty or international agreement is valid and effective only with the concurrence of:",
        "at least two-thirds of all the Members of the Senate",
        ["a majority of both Houses", "the Supreme Court", "the Commission on Appointments"],
        "Art. VII, Sec. 21",
    )

    L = "House of Representatives"
    Q(
        L,
        1,
        "The House of Representatives shall have not more than ___ Members, unless otherwise fixed by law.",
        "250",
        ["200", "300", "150"],
        "Art. VI, Sec. 5(1)",
    )
    Q(
        L,
        2,
        "Party-list representatives shall constitute what share of the total number of representatives?",
        "20 percent",
        ["10 percent", "25 percent", "30 percent"],
        "Art. VI, Sec. 5(2)",
    )
    Q(
        L,
        2,
        "The term of office of a Member of the House of Representatives is:",
        "three years",
        ["two years", "four years", "six years"],
        "Art. VI, Sec. 7",
    )
    Q(
        L,
        2,
        "A Member of the House may not serve for more than ___ consecutive terms.",
        "three",
        ["two", "four", "five"],
        "Art. VI, Sec. 7",
    )
    Q(
        L,
        2,
        "The Speaker of the House is elected by:",
        "a majority vote of all its Members",
        ["two-thirds of its Members", "the President", "the Senate"],
        "Art. VI, Sec. 16(1)",
    )
    Q(
        L,
        3,
        "Which kind of bill must originate exclusively in the House of Representatives?",
        "An appropriation bill",
        ["A bill on national defense", "A bill on foreign relations", "A bill on education"],
        "Art. VI, Sec. 24",
    )
    Q(
        L,
        3,
        "Which body has the exclusive power to initiate all cases of impeachment?",
        "The House of Representatives",
        ["The Senate", "The Supreme Court", "The Ombudsman"],
        "Art. XI, Sec. 3(1)",
    )

    L = "Qualifications of senators and representatives"
    Q(
        L,
        1,
        "A Senator must be at least ___ years old on the day of the election.",
        "35",
        ["25", "30", "40"],
        "Art. VI, Sec. 3",
    )
    Q(
        L,
        1,
        "A district Member of the House must be at least ___ years old on the day of the election.",
        "25",
        ["21", "30", "35"],
        "Art. VI, Sec. 6",
    )
    Q(
        L,
        2,
        "A Senator must have resided in the Philippines for not less than ___ years immediately preceding the election.",
        "two",
        ["one", "five", "ten"],
        "Art. VI, Sec. 3",
    )
    Q(
        L,
        2,
        "A district representative must have resided in the district for not less than ___ immediately preceding the election.",
        "one year",
        ["six months", "two years", "ten years"],
        "Art. VI, Sec. 6",
    )
    Q(
        L,
        2,
        "Which requirement applies to BOTH Senators and Members of the House?",
        "Natural-born citizenship",
        ["A college degree", "Membership in the Bar", "Prior government service"],
        "Art. VI, Secs. 3 and 6",
    )
    Q(
        L,
        3,
        "Who is exempt from the requirement of being a registered voter in, and resident of, a district?",
        "Party-list representatives",
        ["Senators", "The Speaker", "Representatives of lone districts"],
        "Art. VI, Sec. 6",
    )

    L = "Legislative powers"
    Q(
        L,
        2,
        "A declaration of the existence of a state of war requires a vote of:",
        "two-thirds of both Houses in joint session, voting separately",
        ["a majority of the Senate", "the President alone", "a majority of both Houses voting jointly"],
        "Art. VI, Sec. 23(1)",
    )
    Q(
        L,
        2,
        "No money shall be paid out of the Treasury except in pursuance of:",
        "an appropriation made by law",
        ["an executive order", "a Senate resolution", "a Commission on Audit order"],
        "Art. VI, Sec. 29(1)",
    )
    Q(
        L,
        2,
        "The rule of taxation shall be:",
        "uniform and equitable",
        ["fixed and flat", "regressive and uniform", "local and progressive"],
        "Art. VI, Sec. 28(1)",
    )
    Q(
        L,
        2,
        "Congress may not increase the appropriations recommended by:",
        "the President",
        ["the Commission on Audit", "the Supreme Court", "local governments"],
        "Art. VI, Sec. 25(1)",
    )
    Q(
        L,
        3,
        "A law granting a tax exemption requires the concurrence of:",
        "a majority of all the Members of Congress",
        ["two-thirds of all Members of Congress", "the President alone", "the Commission on Audit"],
        "Art. VI, Sec. 28(4)",
    )
    Q(
        L,
        3,
        "Which may Congress NOT do?",
        "Grant titles of royalty or nobility",
        ["Declare a state of war", "Grant tax exemptions", "Define the jurisdiction of lower courts"],
        "Art. VI, Sec. 31",
    )
    Q(
        L,
        3,
        "Emergency powers granted by Congress to the President in time of war cease:",
        "upon the next adjournment of Congress, unless sooner withdrawn by resolution",
        ["after one year", "after the President's term", "only when the Supreme Court says so"],
        "Art. VI, Sec. 23(2)",
    )

    L = "Lawmaking process"
    Q(
        L,
        1,
        "Every bill passed by Congress shall embrace only one subject, which shall be:",
        "expressed in the title",
        ["decided by the Speaker", "approved by the Senate President", "limited to taxation"],
        "Art. VI, Sec. 26(1)",
    )
    Q(
        L,
        1,
        "No bill shall become a law unless it has passed three readings on:",
        "separate days",
        ["the same day", "consecutive hours", "the same week only"],
        "Art. VI, Sec. 26(2)",
    )
    Q(
        L,
        2,
        "Printed copies of a bill in its final form must be distributed to the Members ___ days before its passage.",
        "three",
        ["one", "five", "seven"],
        "Art. VI, Sec. 26(2)",
    )
    Q(
        L,
        2,
        "The President has how many days after receipt to act on a bill before it becomes law without a signature?",
        "30",
        ["10", "15", "60"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        2,
        "A presidential veto may be overridden by:",
        "two-thirds of all the Members of each House",
        [
            "a majority of all Members of each House",
            "three-fourths of all Members of each House",
            "two-thirds of the Members present",
        ],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        2,
        "If the President does not act on a bill within 30 days after receipt, the bill:",
        "becomes a law as if the President had signed it",
        ["is deemed vetoed", "returns to the Senate", "must be filed again"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        3,
        "Upon the last reading of a bill:",
        "no amendment is allowed and the vote is taken immediately",
        [
            "amendments may still be made by the Speaker",
            "the bill returns to committee",
            "the President must be consulted",
        ],
        "Art. VI, Sec. 26(2)",
    )

    L = "Impeachment powers"
    Q(
        L,
        1,
        "The power to initiate all cases of impeachment belongs exclusively to the:",
        "House of Representatives",
        ["Senate", "Supreme Court", "Ombudsman"],
        "Art. XI, Sec. 3(1)",
    )
    Q(
        L,
        1,
        "The sole power to try and decide all cases of impeachment belongs to the:",
        "Senate",
        ["House of Representatives", "Supreme Court", "Sandiganbayan"],
        "Art. XI, Sec. 3(6)",
    )
    Q(
        L,
        2,
        "Conviction in an impeachment trial requires the vote of:",
        "two-thirds of all the Members of the Senate",
        ["a majority of all Senators", "three-fourths of all Senators", "two-thirds of the House"],
        "Art. XI, Sec. 3(7)",
    )
    Q(
        L,
        2,
        "Articles of Impeachment are deemed filed when a complaint or resolution is signed by at least what share of all Members of the House?",
        "one-third",
        ["one-fourth", "one-half", "two-thirds"],
        "Art. XI, Sec. 3(4)",
    )
    Q(
        L,
        2,
        "No impeachment proceedings may be initiated against the same official more than once within a period of:",
        "one year",
        ["six months", "two years", "five years"],
        "Art. XI, Sec. 3(5)",
    )
    Q(
        L,
        3,
        "Which official may be removed by impeachment?",
        "The Ombudsman",
        ["A Senator", "A Cabinet Secretary", "A governor"],
        "Art. XI, Sec. 2",
    )
    Q(
        L,
        3,
        "Judgment in impeachment cases extends only to:",
        "removal from office and disqualification from holding any public office",
        ["imprisonment", "payment of a fine", "forfeiture of all property"],
        "Art. XI, Sec. 3(7)",
    )
    Q(
        L,
        3,
        "Which is a ground for impeachment?",
        "Betrayal of public trust",
        ["Failure to win reelection", "Disagreement with Congress", "Low public approval"],
        "Art. XI, Sec. 2",
    )

    L = "Congressional investigations"
    Q(
        L,
        1,
        "Congress may conduct inquiries:",
        "in aid of legislation",
        ["to punish critics", "to replace the courts", "for entertainment only"],
        "Art. VI, Sec. 21",
    )
    Q(
        L,
        2,
        "Congressional inquiries are conducted in accordance with:",
        "duly published rules of procedure",
        ["the President's approval", "executive session only", "the Chairman's discretion"],
        "Art. VI, Sec. 21",
    )
    Q(
        L,
        2,
        "The rights of persons appearing in, or affected by, legislative inquiries shall be:",
        "respected",
        ["suspended", "waived", "limited by the committee"],
        "Art. VI, Sec. 21",
    )
    Q(
        L,
        3,
        "Written questions for a department head appearing before Congress must be submitted to the Senate President or the Speaker at least ___ days before the scheduled appearance.",
        "three",
        ["one", "five", "ten"],
        "Art. VI, Sec. 22",
    )
    Q(
        L,
        3,
        "A department head's appearance before Congress may be held in executive session when the President states in writing that:",
        "the security of the State or the public interest so requires",
        ["the Cabinet is absent", "the press is present", "the budget is late"],
        "Art. VI, Sec. 22",
    )
    Q(
        L,
        3,
        "Who audits the books of accounts of Congress?",
        "The Commission on Audit",
        ["The Senate President", "The Ombudsman", "The Department of Budget and Management"],
        "Art. VI, Sec. 20",
    )
