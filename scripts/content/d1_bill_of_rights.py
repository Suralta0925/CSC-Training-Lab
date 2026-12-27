"""D1 questions, part 4: Article III Bill of Rights, with related provisions of Articles II, V, VI, VII, IX-B, XI, XIII and XVI.
Every line cites the provision of the 1987 Constitution it rests on; lines marked Doctrine rest on settled jurisprudence or statute, not on constitutional text."""


def add(Q):
    L = "Due process"
    Q(
        L,
        1,
        "No person shall be deprived of life, liberty, or ___ without due process of law.",
        "property",
        ["reputation", "employment", "education"],
        "Art. III, Sec. 1",
    )
    Q(
        L,
        1,
        "Which Article of the 1987 Constitution is the Bill of Rights?",
        "Article III",
        ["Article II", "Article IV", "Article VI"],
        "Art. III",
    )
    Q(
        L,
        2,
        "Procedural due process requires, at the least:",
        "notice and an opportunity to be heard",
        ["a jury trial", "a public vote", "approval by the President"],
        "Doctrine on Art. III, Sec. 1",
    )
    Q(
        L,
        2,
        "Private property shall not be taken for public use without:",
        "just compensation",
        ["a presidential decree", "a plebiscite", "the owner's relatives' consent"],
        "Art. III, Sec. 9",
    )
    Q(
        L,
        2,
        "No law impairing the obligation of ___ shall be passed.",
        "contracts",
        ["treaties", "taxes", "elections"],
        "Art. III, Sec. 10",
    )
    Q(
        L,
        2,
        "All persons have the right to a speedy disposition of their cases before:",
        "all judicial, quasi-judicial, or administrative bodies",
        ["trial courts only", "the Supreme Court only", "criminal courts only"],
        "Art. III, Sec. 16",
    )
    Q(
        L,
        3,
        "No person shall be held to answer for a criminal offense without:",
        "due process of law",
        ["a public hearing in Manila", "the President's approval", "a written apology"],
        "Art. III, Sec. 14(1)",
    )
    Q(
        L,
        3,
        "Substantive due process asks whether a law is:",
        "fair and reasonable in itself",
        ["announced in the news", "approved by a majority of citizens", "signed on a weekday"],
        "Doctrine on Art. III, Sec. 1",
    )

    L = "Equal protection"
    Q(
        L,
        1,
        "No person shall be denied the equal protection of the:",
        "laws",
        ["courts", "elections", "taxes"],
        "Art. III, Sec. 1",
    )
    Q(
        L,
        1,
        "The Bill of Rights guarantees equal protection of the laws to any:",
        "person",
        ["voter", "government employee", "landowner"],
        "Art. III, Sec. 1",
    )
    Q(
        L,
        2,
        "Equal protection requires that all persons or things similarly situated be treated:",
        "alike, both in privileges conferred and liabilities imposed",
        ["differently according to wealth", "according to age only", "by the President's discretion"],
        "Doctrine on Art. III, Sec. 1",
    )
    Q(
        L,
        2,
        "The State shall ensure the fundamental equality before the law of:",
        "women and men",
        ["the rich and the poor only", "citizens and foreigners", "employers and employees"],
        "Art. II, Sec. 14",
    )
    Q(
        L,
        2,
        "Free access to the courts and to adequate legal assistance shall not be denied to any person by reason of:",
        "poverty",
        ["age", "residence", "occupation"],
        "Art. III, Sec. 11",
    )
    Q(
        L,
        3,
        "No literacy, property, or other substantive requirement shall be imposed on the exercise of:",
        "suffrage",
        ["freedom of speech", "property ownership", "holding a business permit"],
        "Art. V, Sec. 1",
    )
    Q(
        L,
        3,
        "Congress shall give the highest priority to measures that reduce social, economic, and political:",
        "inequalities",
        ["taxes", "elections", "boundaries"],
        "Art. XIII, Sec. 1",
    )
    Q(
        L,
        3,
        "No person shall be detained solely by reason of his:",
        "political beliefs and aspirations",
        ["age", "profession", "place of birth"],
        "Art. III, Sec. 18(1)",
    )

    L = "Freedom of speech and expression"
    Q(
        L,
        1,
        "No law shall be passed ___ the freedom of speech.",
        "abridging",
        ["recognizing", "taxing", "encouraging"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        2,
        "A restriction on speech imposed before it is made is called:",
        "prior restraint",
        ["subsequent punishment", "libel", "sedition"],
        "Doctrine on Art. III, Sec. 4",
    )
    Q(
        L,
        2,
        "Section 4 of the Bill of Rights also protects the right of the people to:",
        "petition the government for redress of grievances",
        ["bear arms", "refuse to pay taxes", "ignore court orders"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        2,
        "The right to form unions, associations, or societies for purposes not contrary to law:",
        "shall not be abridged",
        ["is reserved to government employees", "needs a presidential permit", "is limited to citizens over 40"],
        "Art. III, Sec. 8",
    )
    Q(
        L,
        2,
        "The test that allows speech to be restricted when it creates a substantive evil that the State has a right to prevent is the:",
        "clear and present danger test",
        ["rational basis test", "strict scrutiny test", "best evidence rule"],
        "Doctrine on Art. III, Sec. 4",
    )
    Q(
        L,
        3,
        "No Member of Congress shall be questioned or held liable in any other place for any:",
        "speech or debate in Congress or in any committee",
        ["act outside the Session Hall", "public statement to the press", "private conversation"],
        "Art. VI, Sec. 11",
    )
    Q(
        L,
        3,
        "Which kind of expression is NOT protected by the guarantee of free speech?",
        "Obscenity",
        ["Political criticism", "Religious opinion", "Satire about public officials"],
        "Doctrine on Art. III, Sec. 4",
    )

    L = "Freedom of religion"
    Q(
        L,
        1,
        "Congress may not make a law respecting an establishment of:",
        "religion",
        ["education", "labor", "commerce"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        1,
        "Which of these is guaranteed by Section 5 of the Bill of Rights?",
        "The free exercise and enjoyment of religious profession and worship",
        [
            "An official State religion",
            "Tax exemption for every religious group",
            "Religious instruction in every school",
        ],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        2,
        "What may NOT be required for the exercise of civil or political rights?",
        "A religious test",
        ["A voter registration", "A residence requirement", "An age requirement"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        2,
        "Which clause stops the government from favoring one religion over others?",
        "The non-establishment clause",
        ["The due process clause", "The equal protection clause", "The eminent domain clause"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        2,
        "Which of the following is NOT allowed by Section 5 of the Bill of Rights?",
        "A law requiring a religious test for voting",
        ["Worship without discrimination", "Free exercise of belief", "Religious profession"],
        "Art. III, Sec. 5",
    )
    Q(
        L,
        3,
        "Under settled doctrine, freedom to believe is absolute, while freedom to act on one's belief:",
        "is subject to regulation for the protection of society",
        ["is also absolute", "is limited to Catholics", "belongs only to registered churches"],
        "Doctrine on Art. III, Sec. 5",
    )
    Q(
        L,
        3,
        "Educational institutions established by religious groups and mission boards are exempt from the rule that educational institutions be:",
        "owned solely by Filipino citizens or by corporations at least 60 percent Filipino-owned",
        ["registered with the Civil Service Commission", "free of tuition", "built by the Government"],
        "Art. XIV, Sec. 4(2)",
    )

    L = "Freedom of the press"
    Q(
        L,
        1,
        "No law shall be passed abridging the freedom of speech, of expression, or of the:",
        "press",
        ["market", "court", "church"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        2,
        "Ownership and management of mass media are limited to citizens of the Philippines or to corporations:",
        "wholly owned and managed by such citizens",
        ["at least 40 percent Filipino-owned", "owned by the Government", "registered abroad"],
        "Art. XVI, Sec. 11(1)",
    )
    Q(
        L,
        2,
        "The State recognizes the vital role of ___ in nation-building.",
        "communication and information",
        ["tourism", "sports", "banking"],
        "Art. II, Sec. 24",
    )
    Q(
        L,
        2,
        "Freedom of the press is protected together with the right of the people to:",
        "peaceably assemble and petition the government for redress of grievances",
        ["bear arms", "hold public office", "set tax rates"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        3,
        "Foreign ownership in the advertising industry may not exceed what share of its capital?",
        "30 percent",
        ["40 percent", "49 percent", "60 percent"],
        "Art. XVI, Sec. 11(2)",
    )
    Q(
        L,
        3,
        "The advertising industry is impressed with:",
        "public interest",
        ["private interest", "foreign interest", "party interest"],
        "Art. XVI, Sec. 11(2)",
    )
    Q(
        L,
        3,
        "A requirement that a newspaper obtain government approval before publishing is a form of:",
        "prior restraint, which bears a heavy presumption of invalidity",
        ["a lawful tax", "a mere business permit", "a protected exercise of press freedom"],
        "Doctrine on Art. III, Sec. 4",
    )

    L = "Right to privacy"
    Q(
        L,
        1,
        "The privacy of communication and correspondence shall be:",
        "inviolable",
        ["limited", "optional", "conditional"],
        "Art. III, Sec. 3(1)",
    )
    Q(
        L,
        1,
        "Which of these is protected by the Bill of Rights as private?",
        "Communication and correspondence",
        ["Public records of government contracts", "Court proceedings", "Votes cast in Congress"],
        "Art. III, Sec. 3(1)",
    )
    Q(
        L,
        2,
        "Privacy of communication may be intruded upon only upon:",
        "lawful order of the court, or when public safety or order requires, as prescribed by law",
        ["order of the barangay", "request of a private person", "a police officer's suspicion"],
        "Art. III, Sec. 3(1)",
    )
    Q(
        L,
        2,
        "Evidence obtained in violation of the privacy of communication is:",
        "inadmissible for any purpose in any proceeding",
        ["admissible if it is true", "admissible in civil cases only", "admissible with the judge's warning"],
        "Art. III, Sec. 3(2)",
    )
    Q(
        L,
        2,
        "The people have the right to be secure in their persons, houses, papers, and:",
        "effects",
        ["lands", "businesses", "titles"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        3,
        "The liberty of abode and of changing the same may be impaired only upon:",
        "lawful order of the court",
        ["order of the mayor", "request of the barangay", "order of the police chief"],
        "Art. III, Sec. 6",
    )
    Q(
        L,
        3,
        "The right to travel may be impaired in the interest of national security, public safety, or:",
        "public health, as provided by law",
        ["tourism", "public taste", "the budget"],
        "Art. III, Sec. 6",
    )

    L = "Protection against unreasonable searches and seizures"
    Q(
        L,
        1,
        "The right of the people to be secure against ___ searches and seizures shall be inviolable.",
        "unreasonable",
        ["all", "night", "private"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        1,
        "No search warrant or warrant of arrest shall issue except upon:",
        "probable cause",
        ["a policeman's request", "a witness's rumor", "a prosecutor's guess"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        2,
        "Probable cause for a warrant is determined personally by:",
        "the judge",
        ["the prosecutor", "the police", "the Secretary of Justice"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        2,
        "Before issuing a warrant, the judge examines the complainant and witnesses:",
        "under oath or affirmation",
        ["in public", "without a record", "by telephone only"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        2,
        "A search warrant must particularly describe the place to be searched and:",
        "the persons or things to be seized",
        ["the police who will search", "the lawyer of the owner", "the reason for the complaint only"],
        "Art. III, Sec. 2",
    )
    Q(
        L,
        2,
        "Evidence obtained in violation of the right against unreasonable searches is:",
        "inadmissible for any purpose in any proceeding",
        [
            "admissible if it proves guilt",
            "admissible if the police acted in good faith",
            "admissible in civil cases only",
        ],
        "Art. III, Sec. 3(2)",
    )
    Q(
        L,
        3,
        "Which is a recognized exception to the warrant requirement?",
        "A search incidental to a lawful arrest",
        [
            "A search based only on an anonymous tip",
            "A search because the suspect refused to answer questions",
            "A search ordered by a barangay captain",
        ],
        "Doctrine on Art. III, Sec. 2; Rule 126, Rules of Court",
    )

    L = "Right against self-incrimination"
    Q(
        L,
        1,
        "No person shall be compelled to be a witness against:",
        "himself",
        ["his family", "his employer", "the State"],
        "Art. III, Sec. 17",
    )
    Q(
        L,
        2,
        "Which right is violated when torture is used to force a confession?",
        "The right against self-incrimination",
        ["The right to travel", "The right to information", "The right to suffrage"],
        "Art. III, Secs. 12(2) and 17",
    )
    Q(
        L,
        2,
        "A confession obtained in violation of the rights of a person under investigation is:",
        "inadmissible in evidence against him",
        ["admissible if it is written", "admissible if signed", "admissible if the police were many"],
        "Art. III, Sec. 12(3)",
    )
    Q(
        L,
        2,
        "Which Section of the Bill of Rights declares that no person shall be compelled to be a witness against himself?",
        "Section 17",
        ["Section 2", "Section 12", "Section 14"],
        "Art. III, Sec. 17",
    )
    Q(
        L,
        3,
        "The right against self-incrimination does NOT protect an accused from:",
        "giving fingerprints or being photographed",
        ["being tortured", "being forced to testify", "being forced to sign a confession"],
        "Doctrine on Art. III, Sec. 17",
    )
    Q(
        L,
        3,
        "A witness who is not the accused may refuse to answer:",
        "a specific question that would incriminate him",
        ["any question at all", "questions about his name", "questions from the judge only"],
        "Doctrine on Art. III, Sec. 17",
    )
    Q(
        L,
        3,
        "The right to remain silent may be waived only:",
        "in writing and in the presence of counsel",
        ["orally before the police", "by the arresting officer", "by the person's relatives"],
        "Art. III, Sec. 12(1)",
    )

    L = "Right to information"
    Q(
        L,
        1,
        "The right of the people to information on matters of ___ concern shall be recognized.",
        "public",
        ["private", "family", "business"],
        "Art. III, Sec. 7",
    )
    Q(
        L,
        2,
        "Access to official records and to documents on official acts, transactions, or decisions is afforded to the:",
        "citizen",
        ["foreign resident", "journalist only", "government employee only"],
        "Art. III, Sec. 7",
    )
    Q(
        L,
        2,
        "The right to information is subject to:",
        "limitations provided by law",
        ["the discretion of any clerk", "the President's mood", "a fee set by the press"],
        "Art. III, Sec. 7",
    )
    Q(
        L,
        2,
        "Access covers government research data used as the basis for:",
        "policy development",
        ["private research", "election campaigns", "religious teaching"],
        "Art. III, Sec. 7",
    )
    Q(
        L,
        3,
        "Subject to reasonable conditions prescribed by law, the State adopts a policy of full ___ of all its transactions involving public interest.",
        "public disclosure",
        ["secrecy", "privatization", "auditing only"],
        "Art. II, Sec. 28",
    )
    Q(
        L,
        3,
        "Members of Congress must, upon assumption of office, make a full disclosure of their:",
        "financial and business interests",
        ["family relations", "religious beliefs", "travel plans"],
        "Art. VI, Sec. 12",
    )
    Q(
        L,
        3,
        "Declarations of assets, liabilities, and net worth of the President and other top officials are:",
        "disclosed to the public in the manner provided by law",
        ["kept secret forever", "disclosed only to the Ombudsman", "disclosed only to relatives"],
        "Art. XI, Sec. 17",
    )

    L = "Right to peaceful assembly"
    Q(
        L,
        1,
        "The people have the right peaceably to assemble and petition the government for redress of:",
        "grievances",
        ["taxes", "debts", "elections"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        1,
        "The right of assembly is guaranteed together with the right to ___ the government.",
        "petition",
        ["tax", "elect", "audit"],
        "Art. III, Sec. 4",
    )
    Q(
        L,
        2,
        "The right to form unions, associations, or societies covers people employed in:",
        "both the public and private sectors",
        ["the private sector only", "the public sector only", "foreign companies only"],
        "Art. III, Sec. 8",
    )
    Q(
        L,
        2,
        "The right to self-organization of government employees:",
        "shall not be denied",
        ["is limited to the military", "requires a presidential permit", "is limited to teachers"],
        "Art. IX-B, Sec. 2(5)",
    )
    Q(
        L,
        3,
        "Under Batas Pambansa 880 (Public Assembly Act of 1985), authorities should observe:",
        "maximum tolerance",
        ["maximum penalty", "minimum notice", "automatic dispersal"],
        "Doctrine on Art. III, Sec. 4",
    )
    Q(
        L,
        3,
        "The Constitution guarantees workers the right to self-organization, collective bargaining, and peaceful concerted activities, including the right to strike:",
        "in accordance with law",
        ["without any limits", "only in private companies", "only with the President's consent"],
        "Art. XIII, Sec. 3",
    )
    Q(
        L,
        3,
        "The right to peaceable assembly is:",
        "a right of the people, not a privilege granted by the State",
        ["a privilege of registered groups", "limited to election periods", "limited to Manila"],
        "Art. III, Sec. 4",
    )

    L = "Right to counsel"
    Q(
        L,
        1,
        "A person under investigation has the right to competent and independent counsel preferably of his own:",
        "choice",
        ["relatives", "community", "department"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        1,
        "If a person under investigation cannot afford counsel, he must be:",
        "provided with one",
        ["released", "allowed to go without any", "told to find a volunteer"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        2,
        "Counsel for a person under investigation must be competent and:",
        "independent",
        ["famous", "a relative", "a government prosecutor"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        2,
        "An accused has the right to be heard by himself and:",
        "counsel",
        ["his relatives", "a priest", "his employer"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        2,
        "Poverty may not bar a person's access to:",
        "the courts and adequate legal assistance",
        ["a government job", "a driver's license", "a business loan"],
        "Art. III, Sec. 11",
    )
    Q(
        L,
        3,
        "The right to counsel under Section 12 attaches when a person is:",
        "under investigation for the commission of an offense",
        ["on trial in court", "appealing a conviction", "filing a civil case"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        3,
        "A person under custodial investigation who waives counsel must do so:",
        "in writing and in the presence of counsel",
        ["orally", "through a relative", "after one hour of silence"],
        "Art. III, Sec. 12(1)",
    )

    L = "Rights of persons under investigation"
    Q(
        L,
        1,
        "A person under investigation must be informed of the right to remain silent and the right to:",
        "competent and independent counsel",
        ["a public trial", "bail", "a free pardon"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        2,
        "Which form of detention is prohibited?",
        "Secret, solitary, or incommunicado detention",
        ["Detention by court order", "Detention after a lawful arrest", "Detention with the right to counsel"],
        "Art. III, Sec. 12(2)",
    )
    Q(
        L,
        2,
        "A confession obtained from a person under investigation without the required safeguards is:",
        "inadmissible in evidence against him",
        ["admissible if it is true", "admissible after a week", "admissible in civil cases only"],
        "Art. III, Sec. 12(3)",
    )
    Q(
        L,
        2,
        "A waiver of the rights of a person under investigation is valid only if made:",
        "in writing and in the presence of counsel",
        ["orally before the police", "through the arresting officer", "after a night in custody"],
        "Art. III, Sec. 12(1)",
    )
    Q(
        L,
        2,
        "Which Section of the Bill of Rights contains the rights of persons under investigation?",
        "Section 12",
        ["Section 2", "Section 14", "Section 17"],
        "Art. III, Sec. 12",
    )
    Q(
        L,
        3,
        "The law shall provide penal and civil sanctions for violations of these rights, and compensation and rehabilitation for:",
        "victims of torture or similar practices, and their families",
        ["police officers only", "witnesses only", "lawyers"],
        "Art. III, Sec. 12(4)",
    )
    Q(
        L,
        3,
        "Physical, psychological, or degrading punishment of any prisoner or detainee shall be:",
        "dealt with by law",
        ["allowed in serious cases", "left to prison wardens", "approved by the mayor"],
        "Art. III, Sec. 19(2)",
    )

    L = "Rights of the accused"
    Q(
        L,
        1,
        "The accused is presumed ___ until the contrary is proved.",
        "innocent",
        ["guilty", "dangerous", "indebted"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        1,
        "The accused has the right to a speedy, impartial, and ___ trial.",
        "public",
        ["private", "secret", "jury"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        2,
        "The accused has the right to meet the witnesses against him:",
        "face to face",
        ["in writing only", "through the police", "after the trial"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        2,
        "The accused has the right to compulsory process to secure the attendance of witnesses and the production of:",
        "evidence in his behalf",
        ["jury members", "court funds", "police reports"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        2,
        "The accused has the right to be informed of the nature and cause of the:",
        "accusation against him",
        ["trial schedule", "judge's salary", "prosecutor's name only"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        2,
        "Before conviction, all persons are bailable except those charged with offenses punishable by:",
        "reclusion perpetua when evidence of guilt is strong",
        ["any imprisonment", "fines", "arresto mayor"],
        "Art. III, Sec. 13",
    )
    Q(
        L,
        3,
        "After arraignment, trial may proceed in the absence of the accused provided he has been duly notified and his failure to appear is:",
        "unjustifiable",
        ["voluntary but justified", "caused by illness", "reported to the police"],
        "Art. III, Sec. 14(2)",
    )
    Q(
        L,
        3,
        "Excessive bail:",
        "shall not be required",
        ["is allowed for heinous crimes", "is fixed by the police", "is waived by the accused"],
        "Art. III, Sec. 13",
    )

    L = "Double jeopardy"
    Q(
        L,
        1,
        "No person shall be twice put in jeopardy of punishment for the same:",
        "offense",
        ["witness", "judge", "court"],
        "Art. III, Sec. 21",
    )
    Q(
        L,
        2,
        "If an act is punished by a law and an ordinance, conviction or acquittal under either:",
        "bars another prosecution for the same act",
        ["has no effect on the other", "allows a new trial", "allows an appeal by the prosecution"],
        "Art. III, Sec. 21",
    )
    Q(
        L,
        2,
        "Section 21 protects a person from being twice put in jeopardy of:",
        "punishment",
        ["investigation", "arrest", "suspicion"],
        "Art. III, Sec. 21",
    )
    Q(
        L,
        2,
        "Which right protects an acquitted accused from being tried again for the same offense?",
        "The right against double jeopardy",
        ["The right to bail", "The right to information", "The right to privacy"],
        "Art. III, Sec. 21",
    )
    Q(
        L,
        3,
        "Jeopardy attaches only after the accused has been:",
        "arraigned and has entered a valid plea",
        ["investigated by the police", "charged in a complaint", "released on bail"],
        "Doctrine on Art. III, Sec. 21",
    )
    Q(
        L,
        3,
        "A judgment of acquittal in a criminal case is generally:",
        "final and cannot be appealed by the prosecution",
        ["subject to appeal by the prosecution", "valid for one year only", "reviewable by the Ombudsman"],
        "Doctrine on Art. III, Sec. 21",
    )
    Q(
        L,
        3,
        "Double jeopardy is a protection against repeated ___ prosecution for the same offense.",
        "criminal",
        ["civil", "administrative", "tax"],
        "Art. III, Sec. 21",
    )

    L = "Protection against cruel and unusual punishment"
    Q(
        L,
        1,
        "Excessive ___ shall not be imposed, nor cruel, degrading, or inhuman punishment inflicted.",
        "fines",
        ["taxes", "bail", "benefits"],
        "Art. III, Sec. 19(1)",
    )
    Q(
        L,
        1,
        "Cruel, degrading, or ___ punishment shall not be inflicted.",
        "inhuman",
        ["public", "swift", "lawful"],
        "Art. III, Sec. 19(1)",
    )
    Q(
        L,
        2,
        "The death penalty may be imposed only if Congress provides for it for:",
        "compelling reasons involving heinous crimes",
        ["any crime", "political crimes", "tax crimes"],
        "Art. III, Sec. 19(1)",
        "Note: Republic Act 9346 (2006) prohibits the imposition of the death penalty today.",
    )
    Q(
        L,
        2,
        "Any death penalty already imposed when the Constitution took effect was reduced to:",
        "reclusion perpetua",
        ["life with parole", "a fine", "arresto mayor"],
        "Art. III, Sec. 19(1)",
    )
    Q(
        L,
        2,
        "The use of substandard or inadequate penal facilities under subhuman conditions shall be:",
        "dealt with by law",
        ["allowed in emergencies", "left to the wardens", "approved by the mayor"],
        "Art. III, Sec. 19(2)",
    )
    Q(
        L,
        3,
        "No person shall be imprisoned for debt or non-payment of a:",
        "poll tax",
        ["fine", "bond", "contract of sale"],
        "Art. III, Sec. 20",
    )
    Q(
        L,
        3,
        "No ex post facto law or bill of ___ shall be enacted.",
        "attainder",
        ["rights", "credit", "lading"],
        "Art. III, Sec. 22",
    )

    L = "Writ of habeas corpus"
    Q(
        L,
        1,
        "The privilege of the writ of habeas corpus shall not be suspended except in cases of invasion or:",
        "rebellion",
        ["strike", "typhoon", "election"],
        "Art. III, Sec. 15",
    )
    Q(
        L,
        1,
        "The writ of habeas corpus is used to:",
        "challenge the legality of a person's detention",
        ["collect a debt", "recover property", "register land"],
        "Doctrine on Art. III, Sec. 15",
    )
    Q(
        L,
        2,
        "The privilege of the writ may be suspended only when:",
        "public safety requires it",
        ["the President is absent", "Congress is in recess", "a court so advises"],
        "Art. III, Sec. 15",
    )
    Q(
        L,
        2,
        "Suspension of the privilege of the writ does not impair the right to:",
        "bail",
        ["travel abroad", "hold office", "vote"],
        "Art. III, Sec. 13",
    )
    Q(
        L,
        3,
        "During the suspension of the privilege, a person arrested must be judicially charged within:",
        "three days",
        ["twenty-four hours", "seven days", "thirty days"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "Who may suspend the privilege of the writ of habeas corpus?",
        "The President, as Commander-in-Chief",
        ["Congress alone", "The Supreme Court", "The Secretary of Justice"],
        "Art. VII, Sec. 18",
    )
    Q(
        L,
        3,
        "A suspension of the privilege applies only to persons judicially charged for rebellion or offenses:",
        "inherent in, or directly connected with, the invasion",
        ["of any kind", "against property", "against the State only"],
        "Art. VII, Sec. 18",
    )
