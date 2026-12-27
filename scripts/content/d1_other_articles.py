"""D1 questions, part 5: the "Other constitutional articles" leaves (Articles IV to XVIII).

Every fact is taken from the text of the 1987 Constitution and cross-checked against a second
reading of the published text (see docs/CONTENT-SOURCES.md). Section numbers are cited at the
level that was confirmed; where only the Article was confirmed the reference names the Article.
"""


def add(Q):
    L = "Article IV: Citizenship"
    Q(
        L,
        1,
        "Under the 1987 Constitution, a person whose father or mother is a Filipino citizen is:",
        "a citizen of the Philippines",
        ["a citizen only after naturalization", "an alien resident", "a citizen only if born in the Philippines"],
        "Art. IV, Sec. 1(2)",
    )
    Q(
        L,
        1,
        "Which of these is a class of Filipino citizens under Section 1?",
        "Those who are naturalized in accordance with law",
        [
            "Those who have lived in the country for one year",
            "Those who own land in the Philippines",
            "Those who hold a Philippine passport only",
        ],
        "Art. IV, Sec. 1(4)",
    )
    Q(
        L,
        2,
        "Those born before January 17, 1973 of Filipino mothers become citizens by electing Philippine citizenship:",
        "upon reaching the age of majority",
        ["at birth, without any act", "upon marriage", "upon turning sixty"],
        "Art. IV, Sec. 1(3)",
    )
    Q(
        L,
        2,
        "Citizens who elect Philippine citizenship under Section 1(3) are considered:",
        "natural-born citizens",
        ["naturalized citizens", "citizens by marriage", "provisional citizens"],
        "Art. IV, Sec. 2",
    )
    Q(
        L,
        2,
        "A Filipino citizen who marries an alien:",
        "retains Philippine citizenship unless by act or omission deemed to have renounced it",
        [
            "automatically loses Philippine citizenship",
            "must reapply for citizenship",
            "becomes a dual citizen by right",
        ],
        "Art. IV, Sec. 4",
    )
    Q(
        L,
        2,
        "How may Philippine citizenship be lost or reacquired?",
        "In the manner provided by law",
        ["By presidential proclamation", "By a vote of the Senate", "By a decision of the Civil Service Commission"],
        "Art. IV, Sec. 3",
    )
    Q(
        L,
        3,
        "The Constitution declares dual allegiance of citizens to be:",
        "inimical to the national interest",
        ["a protected right", "allowed after the age of majority", "a matter left to the courts"],
        "Art. IV, Sec. 5",
    )
    Q(
        L,
        3,
        "Which persons are citizens of the Philippines under Section 1(1)?",
        "Those who were citizens at the time of the adoption of the Constitution",
        ["Only those born after 1987", "Only those who hold a voter's ID", "Only residents of Luzon"],
        "Art. IV, Sec. 1(1)",
    )

    L = "Article V: Suffrage"
    Q(
        L,
        1,
        "A Filipino citizen may vote if he or she is at least:",
        "eighteen years of age",
        ["twenty-one years of age", "sixteen years of age", "twenty-five years of age"],
        "Art. V, Sec. 1",
    )
    Q(
        L,
        2,
        "To vote, a qualified citizen must have resided in the Philippines for at least:",
        "one year",
        ["six months", "two years", "five years"],
        "Art. V, Sec. 1",
    )
    Q(
        L,
        2,
        "To vote, a qualified citizen must have resided in the place where he or she will vote for at least:",
        "six months immediately preceding the election",
        ["one year", "three months", "two years"],
        "Art. V, Sec. 1",
    )
    Q(
        L,
        2,
        "Which requirement may NOT be imposed on the exercise of suffrage?",
        "A literacy or property requirement",
        ["Citizenship", "A minimum age", "A residence period"],
        "Art. V, Sec. 1",
    )
    Q(
        L,
        1,
        "The Constitution requires Congress to protect the secrecy and sanctity of the:",
        "ballot",
        ["voter list", "campaign fund", "precinct"],
        "Art. V, Sec. 2",
    )
    Q(
        L,
        2,
        "Under Article V, Congress must provide a system of absentee voting for:",
        "qualified Filipinos abroad",
        ["government employees only", "members of Congress", "persons under detention"],
        "Art. V, Sec. 2",
    )
    Q(
        L,
        3,
        "Article V directs Congress to design a system that lets disabled and illiterate voters vote:",
        "without the assistance of other persons",
        ["only with the help of a relative", "only by proxy", "only on a separate day"],
        "Art. V, Sec. 2",
    )
    Q(
        L,
        3,
        "Who is qualified to vote under Article V, Section 1?",
        "All citizens not otherwise disqualified by law who meet the age and residence requirements",
        ["Only property owners", "Only high school graduates", "Only members of political parties"],
        "Art. V, Sec. 1",
    )

    L = "Article VI: Legislative Department"
    Q(
        L,
        1,
        "Legislative power is vested in the:",
        "Congress, consisting of a Senate and a House of Representatives",
        ["Senate alone", "President and Cabinet", "Supreme Court and Congress jointly"],
        "Art. VI, Sec. 1",
    )
    Q(
        L,
        1,
        "How many Senators compose the Senate?",
        "Twenty-four",
        ["Twelve", "Thirty-six", "Two hundred fifty"],
        "Art. VI, Sec. 2",
    )
    Q(
        L,
        2,
        "The term of office of a Senator is:",
        "six years",
        ["three years", "four years", "five years"],
        "Art. VI, Sec. 4",
    )
    Q(
        L,
        2,
        "A Senator may serve for no more than how many consecutive terms?",
        "Two",
        ["One", "Three", "Four"],
        "Art. VI, Sec. 4",
    )
    Q(
        L,
        2,
        "A Member of the House of Representatives may serve for no more than how many consecutive terms?",
        "Three",
        ["Two", "Four", "One"],
        "Art. VI, Sec. 7",
    )
    Q(
        L,
        3,
        "Bills of which kind must originate exclusively in the House of Representatives?",
        "Appropriation, revenue or tariff bills",
        ["Bills on foreign treaties", "Bills on the judiciary", "Bills on the civil service"],
        "Art. VI, Sec. 24",
    )
    Q(
        L,
        3,
        "A bill passed by Congress that the President neither signs nor vetoes becomes law after how many days from receipt?",
        "Thirty",
        ["Ten", "Fifteen", "Sixty"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        3,
        "A presidential veto may be overridden by a vote of:",
        "two-thirds of all the Members of each House",
        [
            "a majority of all the Members of the Senate only",
            "three-fourths of all the Members of the House",
            "a majority of those present",
        ],
        "Art. VI, Sec. 27(1)",
    )

    L = "Article VII: Executive Department"
    Q(
        L,
        1,
        "The term of office of the President is:",
        "six years, without reelection",
        ["four years, renewable once", "six years, renewable once", "five years"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "To be President, a person must be at least how old on the day of the election?",
        "Forty",
        ["Thirty-five", "Thirty", "Forty-five"],
        "Art. VII, Sec. 2",
    )
    Q(
        L,
        2,
        "The term of the President begins at noon of:",
        "June 30 following the election",
        ["January 1 following the election", "the second Monday of May", "July 1 following the election"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "The Vice President may serve for no more than how many successive terms?",
        "Two",
        ["One", "Three", "No limit"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "Treaties or international agreements need the concurrence of at least what part of all the Members of the Senate?",
        "Two-thirds",
        ["A majority", "Three-fourths", "One-third"],
        "Art. VII, Sec. 21",
    )
    Q(
        L,
        3,
        "A proclamation of martial law or suspension of the privilege of the writ of habeas corpus may not exceed:",
        "sixty days",
        ["thirty days", "ninety days", "one year"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "Within what period after proclaiming martial law or suspending the writ must the President submit a report to Congress?",
        "Forty-eight hours",
        ["Twenty-four hours", "Seven days", "Thirty days"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "Within how many days after the opening of every regular session must the President submit the budget to Congress?",
        "Thirty",
        ["Ten", "Sixty", "Ninety"],
        "Art. VII, Sec. 22",
    )

    L = "Article VIII: Judicial Department"
    Q(
        L,
        1,
        "Judicial power is vested in one Supreme Court and in:",
        "such lower courts as may be established by law",
        ["the Court of Appeals only", "the Department of Justice", "the Ombudsman"],
        "Art. VIII, Sec. 1",
    )
    Q(
        L,
        2,
        "The Supreme Court is composed of a Chief Justice and how many Associate Justices?",
        "Fourteen",
        ["Ten", "Twelve", "Twenty"],
        "Art. VIII, Sec. 4(1)",
    )
    Q(
        L,
        2,
        "Members of the Supreme Court hold office until they reach the age of:",
        "seventy",
        ["sixty-five", "sixty", "seventy-five"],
        "Art. VIII, Sec. 11",
    )
    Q(
        L,
        2,
        "A Member of the Supreme Court must be at least how old?",
        "Forty",
        ["Thirty-five", "Thirty", "Forty-five"],
        "Art. VIII, Sec. 7(1)",
    )
    Q(
        L,
        2,
        "Appointments to the Judiciary are made by the President from a list of at least how many nominees prepared by the Judicial and Bar Council?",
        "Three",
        ["Two", "Five", "Seven"],
        "Art. VIII, Sec. 9",
    )
    Q(
        L,
        3,
        "Do appointments to the Judiciary need confirmation by the Commission on Appointments?",
        "No",
        ["Yes, always", "Yes, for the Chief Justice only", "Yes, for lower courts only"],
        "Art. VIII, Sec. 9",
    )
    Q(
        L,
        3,
        "The Supreme Court must decide a case within how many months from submission for decision?",
        "Twenty-four",
        ["Twelve", "Three", "Thirty-six"],
        "Art. VIII, Sec. 15(1)",
    )
    Q(
        L,
        3,
        "Who is the ex officio Chairman of the Judicial and Bar Council?",
        "The Chief Justice",
        ["The Secretary of Justice", "The Senate President", "The Ombudsman"],
        "Art. VIII, Sec. 8(1)",
    )

    L = "Article IX: Constitutional Commissions"
    Q(
        L,
        1,
        "The Civil Service Commission is composed of a Chairman and how many Commissioners?",
        "Two",
        ["Four", "Six", "Three"],
        "Art. IX-B, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "The Commission on Elections is composed of a Chairman and how many Commissioners?",
        "Six",
        ["Two", "Four", "Eight"],
        "Art. IX-C, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "The Commission on Audit is composed of a Chairman and how many Commissioners?",
        "Two",
        ["Six", "Four", "Three"],
        "Art. IX-D, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "The Chairman of the Civil Service Commission must be at least how old at the time of appointment?",
        "Thirty-five",
        ["Thirty", "Forty", "Twenty-five"],
        "Art. IX-B, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "The term of office of the Chairman of the Civil Service Commission is:",
        "seven years, without reappointment",
        ["six years, renewable once", "five years, renewable", "three years"],
        "Art. IX-B, Sec. 1(2)",
    )
    Q(
        L,
        3,
        "Constitutional Commissioners are appointed by the President with the consent of the:",
        "Commission on Appointments",
        ["Senate President", "Supreme Court", "Judicial and Bar Council"],
        "Art. IX-B, Sec. 1(2); Art. IX-C, Sec. 1(2); Art. IX-D, Sec. 1(2)",
    )
    Q(
        L,
        3,
        "Decisions of a Constitutional Commission may be brought to the Supreme Court on certiorari within:",
        "thirty days from receipt of a copy",
        ["ten days from the decision", "sixty days", "one year"],
        "Art. IX-A, Sec. 7",
    )
    Q(
        L,
        3,
        "Under Article IX-B, appointments in the civil service are made according to:",
        "merit and fitness, determined as far as practicable by competitive examination",
        ["recommendation of the head of office", "seniority alone", "political affiliation"],
        "Art. IX-B, Sec. 2",
    )

    L = "Article X: Local Government"
    Q(
        L,
        1,
        "The territorial and political subdivisions of the Philippines are the provinces, cities, municipalities and:",
        "barangays",
        ["districts", "regions", "villages"],
        "Art. X, Sec. 1",
    )
    Q(
        L,
        2,
        "The Constitution provides for autonomous regions in Muslim Mindanao and in the:",
        "Cordilleras",
        ["Visayas", "Ilocos", "Bicol"],
        "Art. X, Sec. 1",
    )
    Q(
        L,
        2,
        "Who exercises general supervision over local governments?",
        "The President",
        ["The Senate", "The Supreme Court", "The Governor"],
        "Art. X, Sec. 4",
    )
    Q(
        L,
        2,
        "Local governments are entitled to a just share, determined by law, in:",
        "the national taxes, automatically released to them",
        ["all private donations", "the salaries of national officials", "customs duties only"],
        "Art. X, Sec. 6",
    )
    Q(
        L,
        2,
        "The term of office of elective local officials, except barangay officials, is:",
        "three years",
        ["two years", "four years", "six years"],
        "Art. X, Sec. 8",
    )
    Q(
        L,
        2,
        "Elective local officials, except barangay officials, may not serve for more than how many consecutive terms?",
        "Three",
        ["Two", "Four", "One"],
        "Art. X, Sec. 8",
    )
    Q(
        L,
        3,
        "A province, city, municipality or barangay may be created or abolished only in accordance with the Local Government Code criteria and with approval by a majority of the votes cast in a:",
        "plebiscite in the political units directly affected",
        ["referendum of the whole country", "resolution of the Senate", "presidential proclamation"],
        "Art. X, Sec. 10",
    )
    Q(
        L,
        3,
        "Cities that are highly urbanized, as determined by law, are:",
        "independent of the province",
        ["component cities of the province", "supervised by the Governor", "part of the autonomous region by default"],
        "Art. X, Sec. 12",
    )

    L = "Article XI: Accountability of Public Officers"
    Q(
        L,
        1,
        "Article XI declares that a public office is a:",
        "public trust",
        ["private privilege", "personal property", "political reward"],
        "Art. XI, Sec. 1",
    )
    Q(
        L,
        2,
        "Which body has the exclusive power to initiate all cases of impeachment?",
        "The House of Representatives",
        ["The Senate", "The Supreme Court", "The Ombudsman"],
        "Art. XI, Sec. 3(1)",
    )
    Q(
        L,
        2,
        "Which body has the sole power to try and decide all cases of impeachment?",
        "The Senate",
        ["The House of Representatives", "The Supreme Court", "The Sandiganbayan"],
        "Art. XI, Sec. 3(6)",
    )
    Q(
        L,
        3,
        "A conviction in an impeachment trial needs the concurrence of at least what part of all the Members of the Senate?",
        "Two-thirds",
        ["A majority", "Three-fourths", "One-third"],
        "Art. XI, Sec. 3(6)",
    )
    Q(
        L,
        3,
        "When the President is on trial for impeachment, who presides?",
        "The Chief Justice of the Supreme Court",
        ["The Senate President", "The Vice President", "The Speaker"],
        "Art. XI, Sec. 3(6)",
    )
    Q(
        L,
        2,
        "Judgment in cases of impeachment extends no further than:",
        "removal from office and disqualification to hold any office",
        ["a prison term", "a fine", "forfeiture of all property"],
        "Art. XI, Sec. 3(7)",
    )
    Q(
        L,
        3,
        "To be appointed Ombudsman, a person must be at least how old at the time of appointment?",
        "Forty",
        ["Thirty-five", "Thirty", "Forty-five"],
        "Art. XI, Sec. 8",
    )
    Q(
        L,
        3,
        "The right of the State to recover properties unlawfully acquired by public officials is:",
        "not barred by prescription, laches or estoppel",
        ["barred after ten years", "barred after the official's death", "subject to a five-year limit"],
        "Art. XI, Sec. 15",
    )

    L = "Article XII: National Economy and Patrimony"
    Q(
        L,
        1,
        "Under the regalian doctrine, all lands of the public domain, waters, minerals and other natural resources are owned by the:",
        "State",
        ["municipalities", "private landowners", "Congress members"],
        "Art. XII, Sec. 2",
    )
    Q(
        L,
        2,
        "Public utility franchises may be granted only to citizens or corporations at least what share of whose capital is owned by Filipinos?",
        "Sixty percent",
        ["Forty percent", "Fifty-one percent", "One hundred percent"],
        "Art. XII, Sec. 11",
    )
    Q(
        L,
        3,
        "A franchise for a public utility may not be granted for a longer period than:",
        "fifty years",
        ["twenty-five years", "ninety-nine years", "seventy-five years"],
        "Art. XII, Sec. 11",
    )
    Q(
        L,
        2,
        "A franchise for a public utility may not be:",
        "exclusive in character",
        ["granted by Congress", "limited in time", "subject to amendment"],
        "Art. XII, Sec. 11",
    )
    Q(
        L,
        2,
        "Private lands may be transferred or conveyed only to individuals, corporations or associations:",
        "qualified to acquire or hold lands of the public domain",
        [
            "of any nationality, with Senate approval",
            "that are members of cooperatives",
            "that have paid taxes for ten years",
        ],
        "Art. XII, Sec. 7",
    )
    Q(
        L,
        3,
        "How many hectares of alienable public land may a citizen acquire by purchase?",
        "Twelve hectares",
        ["Five hectares", "Twenty-five hectares", "One thousand hectares"],
        "Art. XII, Sec. 3",
    )
    Q(
        L,
        3,
        "A corporation may lease alienable lands of the public domain up to how many hectares?",
        "One thousand",
        ["Five hundred", "One hundred", "Twelve"],
        "Art. XII, Sec. 3",
    )
    Q(
        L,
        2,
        "Congress is required to establish an independent central:",
        "monetary authority",
        ["planning board", "trade commission", "land registry"],
        "Art. XII, Sec. 20",
    )

    L = "Article XIII: Social Justice and Human Rights"
    Q(
        L,
        1,
        "Article XIII directs Congress to give the highest priority to measures that protect and enhance the right of all people to human dignity and to:",
        "reduce social, economic and political inequalities",
        ["raise export earnings", "expand the armed forces", "build more highways"],
        "Art. XIII, Sec. 1",
    )
    Q(
        L,
        2,
        "Which office is created by Article XIII as an independent body for human rights?",
        "The Commission on Human Rights",
        ["The Ombudsman", "The Commission on Elections", "The Judicial and Bar Council"],
        "Art. XIII, Sec. 17(1)",
    )
    Q(
        L,
        2,
        "The Commission on Human Rights is composed of a Chairman and how many Members?",
        "Four",
        ["Two", "Six", "Eight"],
        "Art. XIII, Sec. 17(2)",
    )
    Q(
        L,
        2,
        "A majority of the Members of the Commission on Human Rights must be members of the:",
        "Bar",
        ["Senate", "Armed Forces", "Civil Service"],
        "Art. XIII, Sec. 17(2)",
    )
    Q(
        L,
        3,
        "The term of office of the Members of the Commission on Human Rights is provided by:",
        "law",
        ["the Constitution, at seven years", "the President", "the Supreme Court"],
        "Art. XIII, Sec. 17(2)",
    )
    Q(
        L,
        2,
        "Article XIII requires the State to afford full protection to:",
        "labor, local and overseas, organized and unorganized",
        ["employers only", "foreign investors only", "government employees only"],
        "Art. XIII, Sec. 3",
    )
    Q(
        L,
        1,
        "The agrarian reform program under Article XIII is founded on the right of landless farmers and regular farmworkers to:",
        "own directly or collectively the lands they till",
        [
            "lease large estates from corporations",
            "buy farmland from foreign owners",
            "sell public land to municipalities",
        ],
        "Art. XIII, Sec. 4",
    )
    Q(
        L,
        3,
        "The Commission on Human Rights investigates, on its own or on complaint, violations involving:",
        "civil and political rights",
        ["tax assessments only", "contracts between private parties", "elections only"],
        "Art. XIII, Sec. 18(1)",
    )

    L = "Article XIV: Education, Science, Technology, Arts, Culture and Sports"
    Q(
        L,
        1,
        "The Constitution protects the right of all citizens to quality education at:",
        "all levels",
        ["the elementary level only", "the college level only", "the secondary level only"],
        "Art. XIV, Sec. 1",
    )
    Q(
        L,
        2,
        "Which level of education is compulsory for all children of school age?",
        "Elementary",
        ["Kindergarten", "College", "Senior high school"],
        "Art. XIV, Sec. 2(2)",
    )
    Q(
        L,
        2,
        "The official languages of the Philippines are Filipino and, until otherwise provided by law:",
        "English",
        ["Spanish", "Arabic", "Cebuano"],
        "Art. XIV, Sec. 7",
    )
    Q(
        L,
        3,
        "Spanish and Arabic are to be promoted on:",
        "a voluntary and optional basis",
        ["a compulsory basis", "a regional basis only", "an official basis"],
        "Art. XIV, Sec. 7",
    )
    Q(
        L,
        2,
        "The Constitution requires all educational institutions to include the study of the Constitution in their:",
        "curricula",
        ["entrance exams", "tuition schedules", "sports programs"],
        "Art. XIV, Sec. 3(1)",
    )
    Q(
        L,
        3,
        "The State must assign the highest budgetary priority to:",
        "education",
        ["defense", "public works", "debt service"],
        "Art. XIV, Sec. 5(5)",
    )
    Q(
        L,
        2,
        "The State recognizes, respects and protects the rights of indigenous cultural communities to:",
        "preserve and develop their cultures, traditions and institutions",
        ["give up their ancestral practices", "form independent states", "pay no national taxes"],
        "Art. XIV, Sec. 17",
    )
    Q(
        L,
        1,
        "The State shall promote physical education and encourage:",
        "sports programs and amateur sports",
        ["professional gambling", "military training for all", "foreign leagues only"],
        "Art. XIV, Sec. 19(1)",
    )

    L = "Article XV: The Family"
    Q(
        L,
        1,
        "The State recognizes the Filipino family as the foundation of the:",
        "nation",
        ["economy", "government", "church"],
        "Art. XV, Sec. 1",
    )
    Q(
        L,
        2,
        "Which institution does Article XV call inviolable and the foundation of the family?",
        "Marriage",
        ["The church", "The barangay", "The school"],
        "Art. XV, Sec. 2",
    )
    Q(
        L,
        2,
        "Who has the duty to care for its elderly members, with the State assisting through just programs of social security?",
        "The family",
        ["The barangay", "The employer", "The church"],
        "Art. XV, Sec. 4",
    )
    Q(
        L,
        2,
        "Article XV provides that the right of children to assistance includes:",
        "proper care and nutrition and special protection from neglect and abuse",
        [
            "free tuition at private schools",
            "exemption from compulsory schooling",
            "a guaranteed allowance from employers",
        ],
        "Art. XV, Sec. 3(2)",
    )
    Q(
        L,
        3,
        "The State defends the right of spouses to found a family in accordance with their religious convictions and the demands of:",
        "responsible parenthood",
        ["state planning", "church policy", "economic growth"],
        "Art. XV, Sec. 3(1)",
    )
    Q(
        L,
        3,
        "Under Article XV, Section 1, the State shall strengthen the solidarity of the family and actively promote its:",
        "total development",
        ["political influence", "commercial growth", "religious practice"],
        "Art. XV, Sec. 1",
    )
    Q(
        L,
        1,
        "Article XV is titled:",
        "The Family",
        ["Social Justice", "General Provisions", "Local Government"],
        "Art. XV",
    )
    Q(
        L,
        3,
        "Article XV protects the right of families or family associations to participate in:",
        "the planning and implementation of policies and programs that affect them",
        ["the selection of judges", "the printing of currency", "the drafting of treaties"],
        "Art. XV, Sec. 3(4)",
    )

    L = "Article XVI: General Provisions"
    Q(
        L,
        1,
        "The flag of the Philippines is red, white and blue, with a sun and how many stars?",
        "Three",
        ["One", "Five", "Eight"],
        "Art. XVI, Sec. 1",
    )
    Q(
        L,
        2,
        "The State may not be sued without its:",
        "consent",
        ["knowledge", "budget", "approval by the Senate"],
        "Art. XVI, Sec. 3",
    )
    Q(
        L,
        2,
        "The State shall establish and maintain one police force, which shall be:",
        "national in scope and civilian in character",
        ["military in character", "regional in scope", "under the Armed Forces"],
        "Art. XVI, Sec. 6",
    )
    Q(
        L,
        2,
        "Who may own and manage mass media?",
        "Citizens of the Philippines, or corporations wholly owned and managed by such citizens",
        ["Any corporation with majority Filipino ownership", "Foreign nationals with a license", "Only the government"],
        "Art. XVI, Sec. 11(1)",
    )
    Q(
        L,
        3,
        "Only Filipino citizens or corporations at least what share of whose capital is owned by such citizens may engage in the advertising industry?",
        "Seventy percent",
        ["Sixty percent", "Forty percent", "Ninety percent"],
        "Art. XVI, Sec. 11(2)",
    )
    Q(
        L,
        3,
        "Adopting a new name for the country takes effect only upon ratification by the people in a:",
        "national referendum",
        ["national census", "joint session of Congress", "presidential decree"],
        "Art. XVI, Sec. 2",
    )
    Q(
        L,
        3,
        "The tour of duty of the Chief of Staff of the Armed Forces shall not exceed:",
        "three years",
        ["one year", "five years", "six years"],
        "Art. XVI, Sec. 5(7)",
    )
    Q(
        L,
        2,
        "The armed forces are insulated from:",
        "partisan politics",
        ["civilian oversight", "the budget process", "the courts"],
        "Art. XVI, Sec. 5(3)",
    )

    L = "Article XVII: Amendments or Revisions"
    Q(
        L,
        1,
        "Congress may propose amendments upon a vote of at least what part of all its Members?",
        "Three-fourths",
        ["A majority", "Two-thirds", "One-half"],
        "Art. XVII, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "Besides Congress acting as a constituent assembly, amendments or revisions may be proposed by a:",
        "constitutional convention",
        ["presidential commission", "Supreme Court resolution", "Cabinet meeting"],
        "Art. XVII, Sec. 1(2)",
    )
    Q(
        L,
        2,
        "Under a people's initiative, every legislative district must be represented by at least what share of the registered voters in it?",
        "Three percent",
        ["Twelve percent", "One percent", "Ten percent"],
        "Art. XVII, Sec. 2",
    )
    Q(
        L,
        3,
        "A people's initiative may be used to propose:",
        "amendments only, not revisions",
        ["revisions only", "both amendments and revisions", "neither"],
        "Art. XVII, Sec. 2",
    )
    Q(
        L,
        3,
        "An amendment through a people's initiative may not be authorized oftener than once every:",
        "five years",
        ["two years", "three years", "ten years"],
        "Art. XVII, Sec. 2",
    )
    Q(
        L,
        2,
        "Proposed amendments become effective when ratified by:",
        "a majority of the votes cast in a plebiscite",
        ["two-thirds of Congress", "the President", "the Supreme Court"],
        "Art. XVII, Sec. 4",
    )
    Q(
        L,
        3,
        "The plebiscite on a proposal made by Congress is held not earlier than sixty days nor later than how many days after approval of the proposal?",
        "Ninety",
        ["Thirty", "One hundred twenty", "One hundred eighty"],
        "Art. XVII, Sec. 4",
    )
    Q(
        L,
        3,
        "To call a constitutional convention, Congress needs a vote of at least what part of all its Members?",
        "Two-thirds",
        ["A majority", "Three-fourths", "Nine-tenths"],
        "Art. XVII, Sec. 3",
    )

    L = "Article XVIII: Transitory Provisions"
    Q(
        L,
        2,
        "Under the transitory provisions, the first elections of Members of Congress were held on the second Monday of May of:",
        "1987",
        ["1986", "1988", "1992"],
        "Art. XVIII, Sec. 1",
    )
    Q(
        L,
        3,
        "The term of the incumbent President and Vice President elected in 1986 was extended to noon of:",
        "June 30, 1992",
        ["June 30, 1987", "June 30, 1990", "December 30, 1991"],
        "Art. XVIII, Sec. 5",
    )
    Q(
        L,
        2,
        "Existing laws, decrees and orders not inconsistent with the Constitution remain operative until:",
        "amended, repealed or revoked",
        ["the next election", "the Supreme Court decides otherwise", "one year after ratification"],
        "Art. XVIII, Sec. 3",
    )
    Q(
        L,
        3,
        "After the expiration of the military bases agreement in 1991, foreign military bases may be allowed only under a treaty:",
        "duly concurred in by the Senate",
        ["signed by the President alone", "approved by the Armed Forces", "ratified by the Supreme Court"],
        "Art. XVIII, Sec. 25",
    )
    Q(
        L,
        2,
        "The 1987 Constitution took effect upon ratification by a majority of the votes cast in a:",
        "plebiscite",
        ["session of Congress", "presidential proclamation", "military council"],
        "Art. XVIII, Sec. 27",
    )
    Q(
        L,
        2,
        "Of the Senators elected in 1992, the first twelve obtaining the highest number of votes served six years. The remaining twelve served:",
        "three years",
        ["one year", "four years", "two years"],
        "Art. XVIII, Sec. 2",
    )
    Q(
        L,
        3,
        "Under the transitory provisions, the Constitution supersedes:",
        "all previous Constitutions",
        ["only the 1973 Constitution", "no earlier law", "only the Freedom Constitution"],
        "Art. XVIII, Sec. 27",
    )
    Q(
        L,
        1,
        "Article XVIII of the Constitution is titled:",
        "Transitory Provisions",
        ["Amendments or Revisions", "General Provisions", "The Family"],
        "Art. XVIII",
    )
