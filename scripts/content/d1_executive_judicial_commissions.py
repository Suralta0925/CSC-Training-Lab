"""D1 questions, part 2: Article VII Executive Department, Article VIII Judicial Department, Article IX Constitutional Commissions.
Every line cites the provision of the 1987 Constitution it rests on. Source: the Constitution's text, cross-checked against constituteproject.org."""


def add(Q):
    # ------------------------------------------------------------- Executive Branch
    L = "President and Vice President"
    Q(
        L,
        1,
        "Executive power is vested in the:",
        "President",
        ["Vice President", "Cabinet", "Senate"],
        "Art. VII, Sec. 1",
    )
    Q(
        L,
        1,
        "The term of the President and the Vice President is:",
        "six years",
        ["four years", "five years", "eight years"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "Regarding reelection, the Constitution says the President:",
        "shall not be eligible for any reelection",
        ["may serve two consecutive terms", "may be reelected once after a break", "may be reelected by Congress"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "The Vice President may serve for not more than ___ successive terms.",
        "two",
        ["one", "three", "four"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        2,
        "The term of the President and Vice President begins at noon on:",
        "June 30 following the election",
        ["January 1", "July 1", "May 1"],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        3,
        "If the offices of both the President and the Vice President are vacant, who acts as President?",
        "The Senate President",
        ["The Chief Justice", "The Secretary of Defense", "The Speaker, ahead of the Senate President"],
        "Art. VII, Sec. 8",
    )
    Q(
        L,
        3,
        "Which body is the sole judge of all contests relating to the election, returns, and qualifications of the President and Vice President?",
        "The Supreme Court sitting en banc",
        ["The Commission on Elections", "The Senate Electoral Tribunal", "The Court of Appeals"],
        "Art. VII, Sec. 4",
    )

    L = "Qualifications and terms of office"
    Q(
        L,
        1,
        "The President must be at least ___ years old on the day of the election.",
        "40",
        ["35", "45", "50"],
        "Art. VII, Sec. 2",
    )
    Q(
        L,
        1,
        "The President must have been a resident of the Philippines for at least ___ years immediately before the election.",
        "ten",
        ["five", "seven", "twelve"],
        "Art. VII, Sec. 2",
    )
    Q(
        L,
        2,
        "Which is a required qualification of the President?",
        "Natural-born citizen",
        ["Member of the Bar", "College graduate", "Born in Manila"],
        "Art. VII, Sec. 2",
    )
    Q(
        L,
        2,
        "The qualifications of the Vice President are:",
        "the same as those of the President",
        ["lower in age than the President", "those of a Senator", "those of the Speaker"],
        "Art. VII, Sec. 3",
    )
    Q(
        L,
        3,
        "A person who has succeeded as President and served more than four years is:",
        "not qualified for election to the same office at any time",
        [
            "allowed one more term",
            "allowed after six years out of office",
            "allowed with a two-thirds vote of Congress",
        ],
        "Art. VII, Sec. 4",
    )
    Q(
        L,
        3,
        "The salary of the President:",
        "shall not be decreased during the tenure",
        ["is set by the Commission on Audit", "may be reduced by Congress each year", "is fixed in the Constitution"],
        "Art. VII, Sec. 6",
    )
    Q(
        L,
        3,
        "During their tenure, the President, Vice President, and Cabinet members may not:",
        "practice any other profession or participate in any business",
        ["attend Congress sessions", "travel abroad", "issue executive orders"],
        "Art. VII, Sec. 13",
    )

    L = "Powers of the President"
    Q(
        L,
        1,
        "The President exercises control over all:",
        "executive departments, bureaus, and offices",
        ["local government councils", "courts of law", "Constitutional Commissions"],
        "Art. VII, Sec. 17",
    )
    Q(
        L,
        1,
        "The President shall ensure that the laws are:",
        "faithfully executed",
        ["amended", "interpreted", "repealed"],
        "Art. VII, Sec. 17",
    )
    Q(
        L,
        2,
        "The President submits the national budget to Congress within ___ days from the opening of each regular session.",
        "30",
        ["10", "60", "90"],
        "Art. VII, Sec. 22",
    )
    Q(
        L,
        2,
        "No foreign loan may be contracted without the prior concurrence of the:",
        "Monetary Board",
        ["Commission on Audit", "Senate President", "Secretary of Finance alone"],
        "Art. VII, Sec. 20",
    )
    Q(
        L,
        2,
        "Over local governments the President exercises:",
        "general supervision",
        ["control", "ownership", "direct administration"],
        "Art. X, Sec. 4",
    )
    Q(
        L,
        3,
        "A treaty entered into by the President is valid only with the concurrence of:",
        "at least two-thirds of all the Members of the Senate",
        ["a majority of the House", "two-thirds of both Houses voting jointly", "the Supreme Court"],
        "Art. VII, Sec. 21",
    )
    Q(
        L,
        3,
        "The President shall address Congress at the opening of:",
        "its regular session",
        ["every legislative day", "the fiscal year only", "each impeachment trial"],
        "Art. VII, Sec. 23",
    )

    L = "Executive departments"
    Q(
        L,
        1,
        "Heads of executive departments are appointed by the President with the consent of the:",
        "Commission on Appointments",
        ["Senate President", "Supreme Court", "Civil Service Commission"],
        "Art. VII, Sec. 16",
    )
    Q(
        L,
        2,
        "The President may appoint the Vice President as a Member of the Cabinet. Such appointment requires:",
        "no confirmation",
        ["confirmation by the Senate", "approval of the Supreme Court", "a vote of the House"],
        "Art. VII, Sec. 3",
    )
    Q(
        L,
        2,
        "Members of the Cabinet may not, during their tenure:",
        "hold any other office or employment unless the Constitution allows it",
        ["issue department orders", "attend Cabinet meetings", "propose department budgets"],
        "Art. VII, Sec. 13",
    )
    Q(
        L,
        3,
        "Which relatives of the President may NOT be appointed Secretary during his tenure?",
        "Relatives by consanguinity or affinity within the fourth civil degree",
        ["Relatives within the sixth civil degree", "Only the spouse", "Only his children"],
        "Art. VII, Sec. 13",
    )
    Q(
        L,
        3,
        "The Cabinet members, their deputies, and assistants may not be financially interested in:",
        "any contract with, or franchise granted by, the Government",
        ["any private savings account", "the stock market", "a family business with no government dealings"],
        "Art. VII, Sec. 13",
    )

    L = "Appointment powers"
    Q(
        L,
        1,
        "Which appointment of the President requires confirmation by the Commission on Appointments?",
        "A Secretary of a department",
        ["A Supreme Court Justice", "The Ombudsman", "A judge of a lower court"],
        "Art. VII, Sec. 16",
    )
    Q(L, 2, "The Commission on Appointments has how many members?", "24", ["12", "15", "25"], "Art. VI, Sec. 18")
    Q(
        L,
        2,
        "The Chairman of the Commission on Appointments is the:",
        "Senate President, ex officio",
        ["Speaker", "Chief Justice", "Secretary of Justice"],
        "Art. VI, Sec. 18",
    )
    Q(
        L,
        3,
        "How long before the next presidential election does the ban on presidential appointments begin?",
        "Two months",
        ["One month", "Six months", "One year"],
        "Art. VII, Sec. 15",
    )
    Q(
        L,
        3,
        "An appointment by an Acting President remains effective unless revoked by the elected President within ___ days from assumption of office.",
        "ninety",
        ["thirty", "sixty", "one hundred twenty"],
        "Art. VII, Sec. 14",
    )
    Q(
        L,
        3,
        "An appointment made while Congress is in recess is effective only until:",
        "disapproved by the Commission on Appointments or until the next adjournment of Congress",
        ["the end of the fiscal year", "the President's term ends", "the Senate President objects"],
        "Art. VII, Sec. 16",
    )
    Q(
        L,
        3,
        "The Commission on Appointments acts on nominations within ___ session days from their submission.",
        "thirty",
        ["ten", "sixty", "ninety"],
        "Art. VI, Sec. 18",
    )

    L = "Veto powers"
    Q(
        L,
        1,
        "A bill vetoed by the President is returned, with objections, to the House:",
        "where it originated",
        ["of the President's choice", "that passed it last", "that is in session"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        2,
        "In appropriation, revenue, or tariff bills, the President may veto:",
        "any particular item or items without affecting the others",
        ["only the whole bill", "only the title", "nothing, because those bills cannot be vetoed"],
        "Art. VI, Sec. 27(2)",
    )
    Q(
        L,
        2,
        "To override a veto, a bill must be passed again by:",
        "two-thirds of all the Members of each House",
        ["a majority of each House", "two-thirds of the Senate only", "three-fourths of the House only"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        3,
        "The President must communicate a veto within ___ days from receipt of the bill.",
        "30",
        ["15", "45", "60"],
        "Art. VI, Sec. 27(1)",
    )
    Q(
        L,
        3,
        "When the President vetoes a bill, the House of origin enters the objections at large in its Journal and proceeds to:",
        "reconsider it",
        ["adjourn", "refer it to the Supreme Court", "withdraw it"],
        "Art. VI, Sec. 27(1)",
    )

    L = "Commander-in-Chief powers"
    Q(
        L,
        1,
        "The President is the Commander-in-Chief of:",
        "all armed forces of the Philippines",
        ["the Philippine National Police only", "the Navy only", "the Senate"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        2,
        "In case of invasion or rebellion, the President may suspend the privilege of the writ of habeas corpus for a period not exceeding:",
        "sixty days",
        ["thirty days", "ninety days", "one year"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        2,
        "After proclaiming martial law, the President must submit a report in person or in writing to Congress within:",
        "forty-eight hours",
        ["twenty-four hours", "seven days", "thirty days"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        2,
        "Martial law may be declared only in case of:",
        "invasion or rebellion, when public safety requires it",
        ["a typhoon", "a labor strike", "a budget deadlock"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "Congress may revoke a martial law proclamation by a vote of:",
        "a majority of all its Members, voting jointly",
        ["two-thirds of both Houses voting separately", "a majority of the Senate only", "three-fourths of the House"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "The Supreme Court must decide a petition on the sufficiency of the factual basis of martial law within:",
        "thirty days from the filing",
        ["ten days", "sixty days", "ninety days"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "Who may file a petition in the Supreme Court to review the factual basis of martial law?",
        "Any citizen",
        ["Only a Senator", "Only the Solicitor General", "Only the Ombudsman"],
        "Art. VII, Sec. 18",
    )

    L = "Pardoning powers"
    Q(
        L,
        1,
        "The President may grant reprieves, commutations, and pardons after conviction by:",
        "final judgment",
        ["the trial court", "the Ombudsman", "any prosecutor"],
        "Art. VII, Sec. 19",
    )
    Q(
        L,
        2,
        "The pardoning power does NOT cover cases of:",
        "impeachment",
        ["murder", "estafa", "treason"],
        "Art. VII, Sec. 19",
    )
    Q(
        L,
        2,
        "Amnesty requires the concurrence of:",
        "a majority of all the Members of Congress",
        ["two-thirds of the Senate", "the Supreme Court", "the Commission on Elections"],
        "Art. VII, Sec. 19",
    )
    Q(
        L,
        3,
        "No pardon for a violation of election laws may be granted without the favorable recommendation of the:",
        "Commission on Elections",
        ["Commission on Audit", "Civil Service Commission", "Ombudsman"],
        "Art. IX-C, Sec. 5",
    )
    Q(
        L,
        3,
        "The President may remit fines and forfeitures:",
        "after conviction by final judgment",
        ["before any charge", "only with Senate approval", "only in election cases"],
        "Art. VII, Sec. 19",
    )

    # ------------------------------------------------------------- Judicial Branch
    L = "Supreme Court"
    Q(
        L,
        1,
        "The Supreme Court is composed of a Chief Justice and how many Associate Justices?",
        "Fourteen",
        ["Twelve", "Ten", "Twenty"],
        "Art. VIII, Sec. 4(1)",
    )
    Q(
        L,
        2,
        "The Supreme Court may sit en banc or in divisions of:",
        "three, five, or seven Members",
        ["two, four, or six Members", "five or ten Members", "seven or nine Members"],
        "Art. VIII, Sec. 4(1)",
    )
    Q(
        L,
        2,
        "A vacancy in the Supreme Court shall be filled within ___ days from its occurrence.",
        "ninety",
        ["thirty", "sixty", "one hundred twenty"],
        "Art. VIII, Sec. 4(1)",
    )
    Q(
        L,
        2,
        "The Supreme Court has administrative supervision over:",
        "all courts and their personnel",
        ["only the Court of Appeals", "the Ombudsman", "the Department of Justice"],
        "Art. VIII, Sec. 6",
    )
    Q(
        L,
        3,
        "Which is within the Supreme Court's rule-making power?",
        "Admission to the practice of law",
        ["Defining taxes", "Declaring war", "Appointing Cabinet members"],
        "Art. VIII, Sec. 5(5)",
    )
    Q(
        L,
        3,
        "The Supreme Court has original jurisdiction over petitions for:",
        "certiorari, prohibition, mandamus, quo warranto, and habeas corpus",
        ["divorce and annulment", "tax assessments", "land registration"],
        "Art. VIII, Sec. 5(1)",
    )
    Q(
        L,
        3,
        "Cases involving the constitutionality of a law are decided with the concurrence of:",
        "a majority of the Members who actually took part in the deliberations and voted",
        ["two-thirds of all Members", "all fifteen Members", "the Chief Justice alone"],
        "Art. VIII, Sec. 4(2)",
    )

    L = "Lower courts"
    Q(
        L,
        1,
        "Which body has the power to define, prescribe, and apportion the jurisdiction of the various courts?",
        "Congress",
        ["The President", "The Department of Justice", "The Supreme Court alone"],
        "Art. VIII, Sec. 2",
    )
    Q(
        L,
        2,
        "Lower collegiate courts must decide cases within ___ months from submission.",
        "twelve",
        ["three", "twenty-four", "thirty-six"],
        "Art. VIII, Sec. 15(1)",
    )
    Q(
        L,
        2,
        "Other lower courts must decide cases within ___ months from submission.",
        "three",
        ["six", "twelve", "twenty-four"],
        "Art. VIII, Sec. 15(1)",
    )
    Q(
        L,
        3,
        "To be appointed judge of a lower court, a person must be a citizen of the Philippines and:",
        "a member of the Philippine Bar",
        ["at least fifty years old", "a former Justice", "a resident of Manila"],
        "Art. VIII, Sec. 7(2)",
    )
    Q(
        L,
        3,
        "The Judicial and Bar Council submits to the President a list of at least ___ nominees for every vacancy.",
        "three",
        ["two", "five", "ten"],
        "Art. VIII, Sec. 9",
    )
    Q(
        L,
        3,
        "Which body may discipline judges of lower courts or order their dismissal?",
        "The Supreme Court en banc",
        ["The Ombudsman", "The Court of Appeals", "The Department of Justice"],
        "Art. VIII, Sec. 11",
    )

    L = "Judicial power"
    Q(
        L,
        2,
        "Judicial power includes the duty of the courts to settle actual controversies involving rights that are:",
        "legally demandable and enforceable",
        ["politically popular", "approved by Congress", "proposed by the President"],
        "Art. VIII, Sec. 1",
    )
    Q(
        L,
        2,
        "Judicial power includes determining whether any branch committed grave abuse of discretion amounting to:",
        "lack or excess of jurisdiction",
        ["simple negligence", "political disagreement", "an unwise policy"],
        "Art. VIII, Sec. 1",
    )
    Q(
        L,
        2,
        "The Supreme Court must decide cases within ___ months from submission.",
        "twenty-four",
        ["six", "twelve", "thirty-six"],
        "Art. VIII, Sec. 15(1)",
    )
    Q(
        L,
        3,
        "Congress may not deprive the Supreme Court of its jurisdiction over:",
        "cases enumerated in Section 5, Article VIII",
        ["tax cases", "election protests", "labor disputes"],
        "Art. VIII, Sec. 2",
    )
    Q(
        L,
        3,
        "A case is deemed submitted for decision upon the filing of:",
        "the last pleading, brief, or memorandum required by the Rules or the court",
        ["the first complaint", "the answer", "the motion to dismiss"],
        "Art. VIII, Sec. 15(2)",
    )
    Q(
        L,
        3,
        "No decision shall be rendered by any court without clearly and distinctly stating:",
        "the facts and the law on which it is based",
        ["the names of the lawyers", "the penalty only", "the opinion of the media"],
        "Art. VIII, Sec. 14",
    )

    L = "Judicial review"
    Q(
        L,
        1,
        "The power of courts to determine whether an act of government conforms to the Constitution is called:",
        "judicial review",
        ["legislative inquiry", "executive clemency", "administrative supervision"],
        "Art. VIII, Sec. 1 and Sec. 5(2)",
    )
    Q(
        L,
        2,
        "Cases involving the constitutionality of a treaty, international or executive agreement, or law are heard by the Supreme Court:",
        "en banc",
        ["in a division of three", "by the Chief Justice alone", "by the Court of Appeals first"],
        "Art. VIII, Sec. 4(2)",
    )
    Q(
        L,
        3,
        "A petition to review the sufficiency of the factual basis of martial law may be filed in the Supreme Court by:",
        "any citizen",
        ["only a Senator", "only the Solicitor General", "only the President"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "The Supreme Court may review, revise, reverse, modify, or affirm on appeal or certiorari final judgments of lower courts in cases questioning the constitutionality of a:",
        "treaty, law, or ordinance",
        ["private contract", "church rule", "school policy"],
        "Art. VIII, Sec. 5(2)",
    )
    Q(
        L,
        3,
        "Judicial review of the constitutionality of a law is exercised by:",
        "the courts",
        ["the Senate", "the President", "the Ombudsman"],
        "Art. VIII, Sec. 1",
    )

    L = "Qualifications of justices"
    Q(
        L,
        1,
        "A Member of the Supreme Court must be a:",
        "natural-born citizen of the Philippines",
        ["naturalized citizen", "dual citizen", "citizen of any ASEAN state"],
        "Art. VIII, Sec. 7(1)",
    )
    Q(
        L,
        1,
        "A Member of the Supreme Court must be at least ___ years old.",
        "forty",
        ["thirty-five", "forty-five", "fifty"],
        "Art. VIII, Sec. 7(1)",
    )
    Q(
        L,
        2,
        "A Supreme Court Justice must have been, for at least ___ years, a judge of a lower court or engaged in the practice of law in the Philippines.",
        "fifteen",
        ["five", "ten", "twenty"],
        "Art. VIII, Sec. 7(1)",
    )
    Q(
        L,
        2,
        "A Member of the Judiciary must be a person of proven competence, integrity, probity, and:",
        "independence",
        ["wealth", "popularity", "party loyalty"],
        "Art. VIII, Sec. 7(3)",
    )
    Q(
        L,
        2,
        "Justices and judges hold office during good behavior until they reach the age of:",
        "seventy",
        ["sixty-five", "sixty", "seventy-five"],
        "Art. VIII, Sec. 11",
    )
    Q(
        L,
        3,
        "The appointment of a Supreme Court Justice:",
        "needs no confirmation",
        ["needs Senate confirmation", "needs Commission on Appointments confirmation", "needs House approval"],
        "Art. VIII, Sec. 9",
    )

    L = "Independence of the judiciary"
    Q(
        L,
        1,
        "The salaries of Justices and judges shall not be decreased during their:",
        "continuance in office",
        ["first year", "vacation", "training"],
        "Art. VIII, Sec. 10",
    )
    Q(
        L,
        1,
        "The Judiciary enjoys:",
        "fiscal autonomy",
        ["no budget", "a budget set by the President", "a budget set by the Cabinet"],
        "Art. VIII, Sec. 3",
    )
    Q(
        L,
        2,
        "Judges hold office during good behavior until age seventy, which gives them:",
        "security of tenure",
        ["term limits", "immunity from all suits", "automatic promotion"],
        "Art. VIII, Sec. 11",
    )
    Q(
        L,
        2,
        "The Judicial and Bar Council is under the supervision of the:",
        "Supreme Court",
        ["Office of the President", "Congress", "Department of Justice"],
        "Art. VIII, Sec. 8(1)",
    )
    Q(
        L,
        3,
        "Members of the Judiciary may NOT be designated to any agency performing:",
        "quasi-judicial or administrative functions",
        ["judicial functions", "teaching duties", "ceremonial duties"],
        "Art. VIII, Sec. 12",
    )
    Q(
        L,
        3,
        "Appropriations for the Judiciary may not be reduced by the legislature below the amount appropriated for the:",
        "previous year",
        ["next decade", "average of three years", "President's proposal"],
        "Art. VIII, Sec. 3",
    )

    L = "Constitutional interpretation"
    Q(
        L,
        1,
        "Who has the final authority to interpret the Constitution?",
        "The Supreme Court",
        ["The President", "Congress", "The Ombudsman"],
        "Art. VIII, Sec. 1 and Sec. 5(2)",
        "It is the final arbiter of constitutional questions.",
    )
    Q(
        L,
        2,
        "The rule that the words of the Constitution should be given their ordinary meaning is called:",
        "verba legis",
        ["stare decisis", "obiter dictum", "ratio decidendi"],
        "Settled rules of constitutional construction",
    )
    Q(
        L,
        2,
        "A constitutional provision that can be given effect without further legislation is called:",
        "self-executing",
        ["advisory", "obsolete", "transitory"],
        "Settled rules of constitutional construction",
    )
    Q(
        L,
        3,
        "Which maxim means that the Constitution should be interpreted as a whole so that its provisions work together?",
        "Ut magis valeat quam pereat",
        ["Res ipsa loquitur", "Pacta sunt servanda", "Ex post facto"],
        "Settled rules of constitutional construction",
    )

    # ------------------------------------------------------------- Constitutional Commissions
    L = "Civil Service Commission (CSC)"
    Q(
        L,
        1,
        "The Civil Service Commission is composed of a Chairman and how many Commissioners?",
        "Two",
        ["Four", "Six", "Eight"],
        "Art. IX-B, Sec. 1(1)",
    )
    Q(
        L,
        1,
        "The Civil Service Commission is the central ___ agency of the Government.",
        "personnel",
        ["budget", "audit", "election"],
        "Art. IX-B, Sec. 3",
    )
    Q(
        L,
        2,
        "A Civil Service Commissioner must be at least ___ years old at the time of appointment.",
        "35",
        ["30", "40", "45"],
        "Art. IX-B, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "No officer or employee of the civil service shall be removed or suspended except:",
        "for cause provided by law",
        ["by the President's order", "by a vote of the barangay", "by the Chairman alone"],
        "Art. IX-B, Sec. 2(3)",
    )
    Q(
        L,
        2,
        "Civil service appointments shall be made according to:",
        "merit and fitness",
        ["seniority", "political loyalty", "age"],
        "Art. IX-B, Sec. 2(2)",
    )
    Q(
        L,
        3,
        "Which positions are exempt from the competitive examination requirement?",
        "Policy-determining, primarily confidential, or highly technical positions",
        ["Clerical positions", "Teaching positions", "Entry-level positions"],
        "Art. IX-B, Sec. 2(2)",
    )
    Q(
        L,
        3,
        "Civil service officers and employees may NOT engage in:",
        "electioneering or partisan political campaigns",
        ["union membership", "voting", "education"],
        "Art. IX-B, Sec. 2(4)",
    )
    Q(
        L,
        3,
        "The civil service embraces all branches, subdivisions, instrumentalities, and agencies of the Government, including government-owned or controlled corporations with:",
        "original charters",
        ["private owners", "foreign partners", "no employees"],
        "Art. IX-B, Sec. 2(1)",
    )

    L = "Commission on Elections (COMELEC)"
    Q(
        L,
        1,
        "The COMELEC is composed of a Chairman and how many Commissioners?",
        "Six",
        ["Two", "Four", "Eight"],
        "Art. IX-C, Sec. 1(1)",
    )
    Q(
        L,
        1,
        "COMELEC enforces and administers all laws relative to the conduct of:",
        "an election, plebiscite, initiative, referendum, and recall",
        ["only presidential elections", "court proceedings", "tax collection"],
        "Art. IX-C, Sec. 2(1)",
    )
    Q(
        L,
        2,
        "COMELEC members must be at least ___ years old at the time of appointment and holders of a college degree.",
        "35",
        ["30", "40", "45"],
        "Art. IX-C, Sec. 1(1)",
    )
    Q(
        L,
        2,
        "A majority of COMELEC members, including the Chairman, must be members of the Philippine Bar for at least:",
        "ten years",
        ["five years", "fifteen years", "twenty years"],
        "Art. IX-C, Sec. 1(1)",
    )
    Q(
        L,
        3,
        "Religious denominations and sects shall NOT be:",
        "registered as political parties",
        ["allowed to vote", "taxed", "allowed to hold worship"],
        "Art. IX-C, Sec. 2(5)",
    )
    Q(
        L,
        3,
        "COMELEC has exclusive original jurisdiction over election contests involving elective:",
        "regional, provincial, and city officials",
        ["barangay officials only", "Senators", "the President"],
        "Art. IX-C, Sec. 2(2)",
    )
    Q(
        L,
        3,
        "COMELEC may deputize law enforcement agencies, with the concurrence of the President, for the purpose of ensuring:",
        "free, orderly, honest, peaceful, and credible elections",
        ["lower taxes", "faster court cases", "party discipline"],
        "Art. IX-C, Sec. 2(4)",
    )

    L = "Commission on Audit (COA)"
    Q(
        L,
        1,
        "The Commission on Audit is composed of a Chairman and how many Commissioners?",
        "Two",
        ["Four", "Six", "Eight"],
        "Art. IX-D, Sec. 1(1)",
    )
    Q(
        L,
        1,
        "COA examines, audits, and settles all accounts pertaining to the:",
        "revenue, receipts, and expenditures of the Government",
        ["private banks", "church funds", "personal savings"],
        "Art. IX-D, Sec. 2(1)",
    )
    Q(
        L,
        2,
        "COA members must be Certified Public Accountants with not less than ___ years of auditing experience, or members of the Bar with ten years of practice.",
        "ten",
        ["three", "five", "fifteen"],
        "Art. IX-D, Sec. 1(1)",
    )
    Q(
        L,
        3,
        "At no time shall all Members of the COA belong to:",
        "the same profession",
        ["the same province", "the same political party", "the same age group"],
        "Art. IX-D, Sec. 1(1)",
    )
    Q(
        L,
        3,
        "COA shall submit its annual report to the President and the:",
        "Congress",
        ["Supreme Court", "Ombudsman", "Civil Service Commission"],
        "Art. IX-D, Sec. 4",
    )
    Q(
        L,
        3,
        "COA has exclusive authority to define the scope of its audit and to promulgate:",
        "accounting and auditing rules and regulations",
        ["new criminal penalties", "tax rates", "court procedures"],
        "Art. IX-D, Sec. 2(2)",
    )

    L = "Powers and responsibilities"
    Q(
        L,
        1,
        "Each Constitutional Commission shall decide a case within ___ days from its submission for decision.",
        "sixty",
        ["thirty", "ninety", "one hundred twenty"],
        "Art. IX-A, Sec. 7",
    )
    Q(
        L,
        2,
        "A Constitutional Commission decides cases by:",
        "a majority vote of all its Members",
        ["a vote of the Chairman alone", "two-thirds of its Members", "the President's order"],
        "Art. IX-A, Sec. 7",
    )
    Q(
        L,
        3,
        "A decision of a Constitutional Commission may be brought to the Supreme Court on certiorari within ___ days from receipt of the decision.",
        "thirty",
        ["ten", "fifteen", "sixty"],
        "Art. IX-A, Sec. 7",
    )
    Q(
        L,
        3,
        "The rules of procedure of a Commission shall not diminish, increase, or modify:",
        "substantive rights",
        ["the budget", "the number of Commissioners", "the length of terms"],
        "Art. IX-A, Sec. 6",
    )
    Q(
        L,
        3,
        "The Constitutional Commissions appoint their officials and employees in accordance with:",
        "law",
        ["the President's list", "party preference", "the Chairman's choice only"],
        "Art. IX-A, Sec. 4",
    )

    L = "Independence of constitutional commissions"
    Q(
        L,
        1,
        "The Constitutional Commissions are:",
        "independent",
        ["under the President", "under Congress", "under the Supreme Court"],
        "Art. IX-A, Sec. 1",
    )
    Q(
        L,
        1,
        "The Constitutional Commissions enjoy:",
        "fiscal autonomy",
        ["no budget", "a budget approved by the President alone", "a budget set by local governments"],
        "Art. IX-A, Sec. 5",
    )
    Q(
        L,
        2,
        "The salary of a Chairman or Commissioner shall not be:",
        "decreased during the tenure",
        ["fixed by the Chairman", "paid in cash only", "exempt from audit"],
        "Art. IX-A, Sec. 3",
    )
    Q(
        L,
        2,
        "The term of office of a Commissioner is seven years, without:",
        "reappointment",
        ["salary", "benefits", "oath"],
        "Art. IX-B, Sec. 1(2)",
    )
    Q(
        L,
        3,
        "The Chairman and Commissioners may be removed only by:",
        "impeachment",
        ["the President's order", "a vote of Congress", "the Supreme Court's decision alone"],
        "Art. IX-A, Sec. 2",
    )
    Q(
        L,
        3,
        "The Chairman and Commissioners are appointed by the President with the consent of the:",
        "Commission on Appointments",
        ["Senate President", "Supreme Court", "Ombudsman"],
        "Art. IX-B, Sec. 1(2)",
    )
