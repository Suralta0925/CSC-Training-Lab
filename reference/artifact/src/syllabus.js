// Static syllabus. "#" topic, "+" group, other lines are leaf subtopics.
const S = (id, name, desc, text) => {
  const topics = [];
  let t, g;
  for (const raw of text.trim().split('\n')) {
    const l = raw.trim(); if (!l) continue;
    if (l[0] === '#') { const [code, nm] = l.slice(1).split('='); t = { code, name: nm, groups: [], leaves: [] }; g = null; topics.push(t); }
    else if (l[0] === '+') { g = { name: l.slice(1), leaves: [] }; t.groups.push(g); }
    else {
      if (!g) { g = { name: '', leaves: [] }; t.groups.push(g); }
      for (const n of l.split(';')) {
        const key = t.code + '/' + (g.name ? g.name + '/' : '') + n.trim();
        const leaf = { key, name: n.trim(), group: g.name, topic: t.code, topicName: t.name, subject: id };
        g.leaves.push(leaf); t.leaves.push(leaf);
      }
    }
  }
  return { id, name, desc, topics, leaves: topics.flatMap(x => x.leaves) };
};
export const SUBJECTS = [
S('A','Verbal Ability','English and Filipino vocabulary, grammar, sentence construction, language comprehension, and understanding written information.',`
#A1=Vocabulary and Word Meaning
Synonyms;Antonyms;Homonyms;Homophones
+Context clues
Definition clues;Synonym clues;Antonym clues;Example clues;Inference clues
+Word knowledge
Denotation and connotation;Idiomatic expressions;Commonly confused words;Prefixes and suffixes;Root words;Figurative language;Filipino vocabulary and word meanings
#A2=Sentence Completion
Contextual vocabulary;Subject-verb agreement;Verb tense consistency;Pronoun agreement;Prepositions;Articles;Conjunctions;Transitional words;Parallel structure;Logical sentence relationships
#A3=Error Recognition
Subject-verb agreement errors;Pronoun reference errors;Incorrect verb tenses;Incorrect preposition usage;Incorrect article usage;Faulty parallelism;Misplaced modifiers;Dangling modifiers;Double negatives;Redundancy;Incorrect word forms;Sentence fragments;Run-on sentences;Punctuation;Capitalization
#A4=Sentence Structure
Subject and predicate;Simple sentences;Compound sentences;Complex sentences;Compound-complex sentences;Independent clauses;Dependent clauses;Phrase identification;Active and passive voice;Direct and indirect speech;Parallel sentence construction;Sentence transformation;Logical arrangement of sentence components
#A5=Paragraph Organization
Topic sentences;Supporting details;Concluding sentences;Chronological organization;Spatial organization;Order of importance;Cause-and-effect organization;Compare-and-contrast organization;Problem-and-solution organization;Identifying irrelevant sentences;Sentence sequencing;Paragraph coherence and cohesion
#A6=Reading Comprehension
Main idea identification;Supporting details;Explicit information;Implied information;Making inferences;Drawing conclusions;Author's purpose;Author's tone and attitude;Fact versus opinion;Cause and effect;Contextual vocabulary;Identifying the best title;Evaluating arguments;English reading comprehension;Filipino reading comprehension
`),
S('B','Numerical Ability','Mathematical knowledge, arithmetic fluency, number patterns, and problem solving.',`
#B1=Basic Arithmetic Operations
+Fundamental operations
Addition;Subtraction;Multiplication;Division;Order of operations (PEMDAS)
+Number systems
Natural numbers;Whole numbers;Integers;Rational numbers;Irrational numbers;Real numbers
+Fractions
Proper fractions;Improper fractions;Mixed numbers;Simplifying fractions;Equivalent fractions;Comparing fractions;Addition and subtraction of fractions;Multiplication and division of fractions;Converting fractions to decimals
+Decimals
Decimal place values;Decimal operations;Rounding;Decimal-to-fraction conversion;Comparing decimal values
+Percentages
Percentage, base, and rate;Percentage increase and decrease;Percentage change;Discounts;Markup and markdown;Commission;Tax calculations;Simple interest
+Ratio and proportion
Simplifying ratios;Equivalent ratios;Direct proportion;Inverse proportion;Sharing quantities proportionally;Unit rates
+Other arithmetic concepts
Factors and multiples;Prime and composite numbers;Divisibility rules;Greatest common divisor (GCD);Least common multiple (LCM);Exponents;Square roots;Signed-number operations
#B2=Number Sequences
Arithmetic sequences;Geometric sequences;Increasing patterns;Decreasing patterns;Alternating sequences;Missing-number problems;Difference patterns;Second-difference patterns;Multiplication and division patterns;Combined operations;Square and cube number patterns;Fibonacci-type sequences
#B3=Mathematical Word Problems
+Age problems
Present ages;Past ages;Future ages;Age relationships
+Distance, rate, and time
Distance calculations;Speed calculations;Travel time;Meeting problems;Catching-up problems
+Work problems
Individual work rates;Combined work rates;Time required to complete a task
+Financial problems
Buying and selling;Profit and loss;Discounts;Simple interest;Budget allocation
+Quantity problems
Ratio distribution;Mixtures;Average quantities;Unit conversion
+Basic algebra applications
Translating words into equations;One-variable equations;Consecutive integers;Number relationships;Basic inequalities
`),
S('C','Analytical Ability','Logical reasoning, abstract thinking, interpretation, and examining information before reaching conclusions.',`
#C1=Word Analogy
Synonym relationships;Antonym relationships;Part-to-whole relationships;Whole-to-part relationships;Object-to-function relationships;Cause-and-effect relationships;Tool-to-user relationships;Category-to-example relationships;Degree and intensity relationships;Worker-to-workplace relationships;Object-to-characteristic relationships;Sequence and order relationships
#C2=Symbolic Logic
+Propositions
Statements and non-statements;True and false propositions;Simple propositions;Compound propositions
+Logical connectives
AND (conjunction);OR (disjunction);NOT (negation);IF-THEN (conditional);IF AND ONLY IF (biconditional)
+Truth tables
Negation;Conjunction;Disjunction;Conditional statements;Biconditional statements
+Logical equivalences
De Morgan's laws;Double negation;Conditional equivalence;Contrapositive;Converse and inverse
+Argument validity
Valid and invalid arguments;Premises and conclusions;Modus ponens;Modus tollens;Syllogisms;Logical fallacies
#C3=Abstract Reasoning
Shape sequences;Pattern recognition;Missing figures;Figure classification;Figure analogy;Rotations;Reflections;Symmetry;Spatial relationships;Visual transformations;Number and symbol patterns;Odd-one-out problems
#C4=Identifying Assumptions
Explicit versus implicit statements;Unstated assumptions;Necessary assumptions;Sufficient assumptions;Evaluating arguments;Distinguishing evidence from assumptions;Identifying unsupported claims;Recognizing hidden premises
#C5=Drawing Conclusions
Deductive reasoning;Inductive reasoning;Inference;Logical deductions;Syllogistic reasoning;Conditional reasoning;Cause-and-effect conclusions;Identifying conclusions supported by evidence;Identifying conclusions that cannot be established
#C6=Data Interpretation
+Tables
Reading tabular information;Comparing values;Highest and lowest values;Calculating differences;Calculating percentages
+Graphs
Bar graphs;Line graphs;Pie charts;Histograms;Pictographs
+Statistical interpretation
Mean;Median;Mode;Range;Percentage distribution;Trends and patterns;Comparing datasets
+Applied interpretation
Growth and decline;Year-to-year comparisons;Ratios from datasets;Misleading interpretations;Drawing conclusions from multiple data sources
`),
S('D','General Information','Philippine Constitution, public service ethics (RA 6713), peace and human rights, and environmental management and protection.',`
#D1=Philippine Constitution
+Fundamental principles
Nature of the Philippine State;Sovereignty of the people;Republican and democratic principles;Civilian supremacy over the military;Separation of Church and State;National territory;Public accountability
+Legislative Branch
Congress of the Philippines;Senate;House of Representatives;Qualifications of senators and representatives;Legislative powers;Lawmaking process;Impeachment powers;Congressional investigations
+Executive Branch
President and Vice President;Qualifications and terms of office;Powers of the President;Executive departments;Appointment powers;Veto powers;Commander-in-Chief powers;Pardoning powers
+Judicial Branch
Supreme Court;Lower courts;Judicial power;Judicial review;Qualifications of justices;Independence of the judiciary;Constitutional interpretation
+Constitutional Commissions
Civil Service Commission (CSC);Commission on Elections (COMELEC);Commission on Audit (COA);Powers and responsibilities;Independence of constitutional commissions
+Bill of Rights
Due process;Equal protection;Freedom of speech and expression;Freedom of religion;Freedom of the press;Right to privacy;Protection against unreasonable searches and seizures;Right against self-incrimination;Right to information;Right to peaceful assembly;Right to counsel;Rights of persons under investigation;Rights of the accused;Double jeopardy;Protection against cruel and unusual punishment;Writ of habeas corpus
+Other constitutional articles
Article IV: Citizenship;Article V: Suffrage;Article VI: Legislative Department;Article VII: Executive Department;Article VIII: Judicial Department;Article IX: Constitutional Commissions;Article X: Local Government;Article XI: Accountability of Public Officers;Article XII: National Economy and Patrimony;Article XIII: Social Justice and Human Rights;Article XIV: Education, Science, Technology, Arts, Culture and Sports;Article XV: The Family;Article XVI: General Provisions;Article XVII: Amendments or Revisions;Article XVIII: Transitory Provisions
+Government structure
National government;Local government units;Provinces;Cities;Municipalities;Barangays;Local chief executives;Local legislative councils;Checks and balances;Decentralization;Local autonomy
#D2=Code of Conduct and Ethical Standards (RA 6713)
+Fundamental duties
Commitment to public interest;Professionalism;Justness and sincerity;Political neutrality;Responsiveness to the public;Nationalism and patriotism;Commitment to democracy;Simple living
+Ethical standards
Honesty;Integrity;Accountability;Fairness;Respect for citizens;Avoidance of conflicts of interest
+Prohibited acts and transactions
Conflict of financial and material interests;Prohibited financial transactions;Solicitation or acceptance of gifts;Misuse of confidential information;Restrictions on outside employment;Improper disclosure of information
+SALN
Purpose of SALN;Declaration of assets;Declaration of liabilities;Business interests;Financial connections;Filing requirements and deadlines;Public accessibility
+Other provisions
Disclosure of personal interests;Divestment;Review and compliance procedures;Administrative sanctions;Accountability of public officials
+Related public service concepts
Transparency;Accountability;Anti-corruption;Good governance;Public trust;Citizen-centered service
#D3=Peace and Human Rights
+Fundamental human rights
Definition of human rights;Universal human rights;Civil rights;Political rights;Economic rights;Social rights;Cultural rights;Collective rights
+International frameworks
Universal Declaration of Human Rights (UDHR);International Covenant on Civil and Political Rights (ICCPR);International Covenant on Economic, Social and Cultural Rights (ICESCR);Convention on the Rights of the Child (CRC);Convention on the Elimination of All Forms of Discrimination Against Women (CEDAW);Convention on the Rights of Persons with Disabilities (CRPD)
+Human rights in the Philippines
Commission on Human Rights (CHR);Constitutional protection of human rights;Rights of children;Rights of women;Rights of indigenous peoples;Rights of persons with disabilities;Rights of workers;Rights of vulnerable sectors
+Peace and conflict concepts
Definition of peace;Positive and negative peace;Conflict resolution;Conflict prevention;Mediation;Negotiation;Reconciliation;Peacebuilding;Dialogue and diplomacy
+Peace and security issues
Armed conflict;Insurgency;Terrorism;Internal displacement;Social inequality;Religious and cultural discrimination;Indigenous peoples' rights;Bangsamoro peace process;Transitional justice;Community-based peacebuilding
+Violations and protections
Torture;Enforced disappearance;Extrajudicial killing;Human trafficking;Discrimination;Child abuse;Gender-based violence;Protection of civilians;Access to justice
#D4=Environmental Management and Protection
+Environmental fundamentals
Ecosystems;Biodiversity;Natural resources;Renewable and nonrenewable resources;Ecological balance;Climate systems;Environmental sustainability
+Environmental problems
Climate change;Global warming;Air pollution;Water pollution;Soil contamination;Deforestation;Illegal logging;Habitat destruction;Loss of biodiversity;Ozone layer depletion;Ocean pollution
+Waste management
Waste segregation;Biodegradable waste;Non-biodegradable waste;Recyclable materials;Hazardous waste;Composting;Waste reduction;Reuse and recycling;Proper waste disposal
+Philippine environmental laws
RA 9003: Ecological Solid Waste Management Act;RA 8749: Philippine Clean Air Act;RA 9275: Philippine Clean Water Act;RA 6969: Toxic Substances and Hazardous and Nuclear Wastes Control Act;RA 9147: Wildlife Resources Conservation and Protection Act;RA 9729: Climate Change Act;RA 10121: Philippine Disaster Risk Reduction and Management Act;RA 11038: Expanded National Integrated Protected Areas System Act
+Protection practices
Sustainable development;Forest conservation;Marine conservation;Watershed protection;Renewable energy;Energy efficiency;Water conservation;Environmental impact assessment;Community environmental programs
+Disaster risk reduction
Disaster preparedness;Disaster prevention;Disaster mitigation;Disaster response;Disaster rehabilitation and recovery;Earthquake safety;Flood management;Typhoon preparedness;Landslide prevention;Early warning systems
`)];
export const LEAVES = SUBJECTS.flatMap(s => s.leaves);
export const LEAF = Object.fromEntries(LEAVES.map(l => [l.key, l]));
