export default String.raw`
@C2/Propositions/Statements and non-statements|A proposition is a sentence that is either true or false.
1|Which is a proposition?|Manila is in Luzon.|Close the door.~A command has no truth value.|What time is it?~A question has no truth value.|What a view!~An exclamation has no truth value.|It can be judged true or false.
2|Which is NOT a proposition?|Please sign here.|Five is greater than ten.~False, but still a proposition.|Water boils.~Has a truth value.|The Senate has 24 members.~Has a truth value.|A request cannot be true or false.
3|"x + 3 = 7" with x unspecified is:|an open sentence, not yet a proposition|a true proposition~Truth depends on x.|a false proposition~Truth depends on x.|a command~It is an equation form.|Its truth value is undetermined until x is given.
@C2/Propositions/True and false propositions|Judge truth from facts; every proposition has exactly one truth value.
1|Which proposition is false?|7 is an even number.|3 + 4 = 7~True.|A triangle has three sides.~True.|10 is divisible by 5.~True.|7 is odd.
2|If "p" is false, then "not p" is:|true|false~Negation flips the value.|neither~Classical logic has two values.|unknown~It is determined.|Negation reverses truth.
3|"All prime numbers are odd" is:|false, because 2 is prime and even|true~2 is a counterexample.|not a proposition~It has a truth value.|true for large numbers only~A universal claim fails with one counterexample.|One counterexample disproves "all".
@C2/Propositions/Simple propositions|A simple proposition contains no connective.
1|Which is simple?|The sky is blue.|The sky is blue and the grass is green.~Contains "and".|If it rains, we stay.~Conditional.|It is not Monday.~Contains a negation.|One assertion, no connective.
2|How many simple propositions are in "Ana sings and Ben dances"?|two|one~Two separate assertions.|three~The conjunction is not a proposition.|none~Both parts are propositions.|"Ana sings" and "Ben dances".
3|Which is simple despite containing "and"?|Ana and Bea are cousins.|Ana is tall and Bea is short.~Two assertions.|Ana sings and dances.~Equivalent to two assertions.|Ana left and Bea stayed.~Two assertions.|The "and" joins two names in one relation.
@C2/Propositions/Compound propositions|Compound propositions are built from simpler ones with connectives.
1|Which is compound?|I will walk or I will ride.|I will walk.~Simple.|The road is long.~Simple.|Ben is a clerk.~Simple.|Joined by "or".
2|The main connective of "(p ∧ q) → r" is:|conditional|conjunction~It is inside the parentheses.|disjunction~Absent.|negation~Absent.|The arrow joins the whole.
3|Which symbolizes "If it is not raining, then we walk and we save money" (r: raining, w: walk, s: save)?|¬r → (w ∧ s)|¬(r → w) ∧ s~Negation and grouping are wrong.|r → (w ∧ s)~Negation missing.|¬r ∧ (w → s)~Wrong main connective.|The negated antecedent implies a conjunction.
@C2/Logical equivalences/De Morgan's laws|Negating AND gives OR of negations, and the reverse.
1|¬(p ∧ q) is equivalent to:|¬p ∨ ¬q|¬p ∧ ¬q~The connective must change.|p ∨ q~Parts are not negated.|¬p → q~Not De Morgan.|Negate each and switch the connective.
2|The negation of "She is rich or famous" is:|She is not rich and not famous.|She is not rich or not famous.~"Or" must become "and".|She is rich and famous.~Not a negation.|If she is rich, she is not famous.~Different claim.|¬(r∨f) = ¬r∧¬f.
3|¬(¬p ∨ q) is equivalent to:|p ∧ ¬q|¬p ∧ q~Both parts wrong.|p ∨ ¬q~Connective not switched.|¬p ∧ ¬q~Double negation not applied.|Negate ¬p to p, q to ¬q, and use ∧.
@C2/Logical equivalences/Double negation|¬¬p is equivalent to p.
1|¬¬p is equivalent to:|p|¬p~One negation remains only if odd.|true~Depends on p.|false~Depends on p.|Two negations cancel.
2|"It is not true that he is not here" means:|He is here.|He is not here.~Only one negation was removed.|He may be here.~It is definite.|He was never here.~Unrelated.|Negations cancel.
3|¬¬¬q is equivalent to:|¬q|q~Three is odd.|¬¬q~That equals q.|true~Depends on q.|Cancel pairs; one negation remains.
@C2/Logical equivalences/Conditional equivalence|p → q is equivalent to ¬p ∨ q.
1|p → q is equivalent to:|¬p ∨ q|p ∧ q~Stronger than the conditional.|p ∨ ¬q~Equivalent to q → p.|¬p ∧ q~Stronger.|False only when p true and q false.
2|The negation of p → q is:|p ∧ ¬q|¬p → ¬q~That is the inverse.|¬p ∧ q~Wrong case.|¬p ∨ q~That is the conditional itself.|The one case that falsifies it.
3|"Either you do not pay late or you are fined" means:|If you pay late, you are fined.|If you are fined, you paid late.~Converse.|If you do not pay late, you are not fined.~Inverse.|You pay late and are fined.~Asserts more.|¬p∨q equals p→q.
@C2/Logical equivalences/Contrapositive|The contrapositive ¬q → ¬p is always equivalent to p → q.
1|Contrapositive of "If it rains, the ground is wet":|If the ground is not wet, it did not rain.|If the ground is wet, it rained.~Converse.|If it does not rain, the ground is dry.~Inverse.|It rains and the ground is dry.~Negation.|Swap and negate.
2|Contrapositive of ¬p → q:|¬q → p|q → ¬p~That is the converse.|p → ¬q~That is the inverse.|¬q → ¬p~Failed to negate ¬p.|Negate q and ¬p, then swap.
3|Which is equivalent to "Only registered voters may vote"?|If one may vote, one is a registered voter.|If one is registered, one may vote.~Converse.|If one may not vote, one is unregistered.~Inverse form.|All unregistered persons may vote.~Contradicts.|"Only A may B" means B → A.
@C2/Logical equivalences/Converse and inverse|Converse swaps; inverse negates. Neither is equivalent to the original.
1|Converse of p → q:|q → p|¬p → ¬q~Inverse.|¬q → ¬p~Contrapositive.|p ∧ q~Not a conditional.|Parts swapped.
2|Inverse of p → q:|¬p → ¬q|q → p~Converse.|¬q → ¬p~Contrapositive.|p → ¬q~Only one negated.|Both negated, order kept.
3|The converse of p → q is logically equivalent to its:|inverse|original~Not in general.|contrapositive~Equivalent to the original instead.|negation~No.|The inverse is the converse's contrapositive.
@C2/Argument validity/Valid and invalid arguments|Valid means the conclusion cannot be false if the premises are true.
1|"All A are B. x is A. So x is B." This is:|valid|invalid~The conclusion is forced.|inductive only~It is deductive.|circular~The conclusion is not a premise.|Membership carries over.
2|A valid argument with a false premise:|may have a true or false conclusion|must have a false conclusion~Not necessary.|is impossible~Validity concerns form.|must have a true conclusion~Not guaranteed.|Validity only guarantees truth preservation.
3|"If p then q. q. Therefore p." is:|invalid (affirming the consequent)|valid by modus ponens~Ponens affirms p.|valid by modus tollens~Tollens denies q.|a tautology~No.|q could be true for another reason.
@C2/Argument validity/Premises and conclusions|Words like "since" mark premises; "therefore" marks conclusions.
1|In "Since the office is closed, we cannot file today," the conclusion is:|we cannot file today|the office is closed~That is the premise.|since~An indicator.|today~Not a statement.|It is what the reason supports.
2|Which usually introduces a conclusion?|therefore|because~Premise marker.|given that~Premise marker.|for~Premise marker.|It signals an inference.
3|"Taxes fund roads. So paying them matters, for roads serve everyone." The main conclusion is:|paying taxes matters|taxes fund roads~Premise.|roads serve everyone~Premise.|everyone pays~Not stated.|Both other claims support it.
@C2/Argument validity/Modus ponens|p → q, p, therefore q.
1|If it is Sunday, the office is closed. It is Sunday. So:|the office is closed|it is not Sunday~Contradicts a premise.|the office is open~Contradicts the conclusion.|nothing follows~It does.|Affirming the antecedent.
2|Which has the modus ponens form?|p → q; p; ∴ q|p → q; q; ∴ p~Fallacy.|p → q; ¬q; ∴ ¬p~Modus tollens.|p ∨ q; ¬p; ∴ q~Disjunctive syllogism.|Antecedent affirmed.
3|Premises: ¬r → s, and ¬r. Conclude:|s|r~Contradicts.|¬s~Contradicts.|¬r → ¬s~Not implied.|The antecedent ¬r holds.
@C2/Argument validity/Modus tollens|p → q, not q, therefore not p.
1|If he passed, his name is listed. It is not listed. So:|he did not pass|he passed~Contradicts.|the list is wrong~Premises do not say.|nothing follows~It does.|Denying the consequent.
2|Which is modus tollens?|p → q; ¬q; ∴ ¬p|p → q; ¬p; ∴ ¬q~Denying the antecedent.|p → q; p; ∴ q~Ponens.|p → q; q; ∴ p~Fallacy.|Consequent denied.
3|Premises: p → ¬q, and q. Conclude:|¬p|p~Would give ¬q.|¬q~Contradicts q.|nothing~Tollens applies.|q denies ¬q.
@C2/Argument validity/Syllogisms|The middle term must link the other two.
1|All clerks are employees. All employees have IDs. So:|all clerks have IDs|all with IDs are clerks~Reverses.|some clerks lack IDs~Contradicts.|no employee is a clerk~Contradicts.|Chain of inclusion.
2|No reptiles are mammals. All snakes are reptiles. So:|no snakes are mammals|some snakes are mammals~Contradicts.|all non-snakes are mammals~Unsupported.|all reptiles are snakes~Reverses.|Snakes are inside a class excluded from mammals.
3|All roses are flowers. Some flowers fade quickly. So:|no definite conclusion links roses to fading quickly|some roses fade quickly~The fading flowers may not be roses.|all roses fade quickly~Unsupported.|no roses fade quickly~Unsupported.|The middle term is not distributed.
@C2/Argument validity/Logical fallacies|Ask whether the reason bears on the claim or merely distracts.
1|"Don't trust his budget; he dresses badly." This is:|ad hominem|straw man~No position is distorted.|false dilemma~No two options.|slippery slope~No chain.|It attacks the person.
2|"Either we cut all funds or the agency collapses." This is:|false dilemma|appeal to authority~No authority.|circular reasoning~No repetition.|hasty generalization~No sample.|Other options exist.
3|"I wore red and passed, so red made me pass." This is:|false cause (post hoc)|equivocation~No shifting meaning.|red herring~Not a diversion.|appeal to pity~No pity.|Sequence is not causation.
@C4/Explicit versus implicit statements|Explicit is said; implicit is meant without being said.
1|"Please lower your voice; people are reading." Which is implicit?|Noise disturbs readers.|People are reading.~Stated.|Lower your voice.~Stated.|The listener should be quiet in a lower voice.~Restates the request.|The link between noise and reading is unstated.
2|"Our office, unlike others, releases results on time." Implicit claim:|At least some other offices release late.|Our office releases on time.~Stated.|All offices are late.~Too strong.|Results are accurate.~Not suggested.|"Unlike others" implies it.
3|"Even Marco passed." This implies:|Marco was not expected to pass.|Marco passed.~Explicit.|Only Marco passed.~"Even" suggests others too.|Marco failed before.~Not required.|"Even" signals surprise.
@C4/Unstated assumptions|An assumption is what must be taken for granted for the reason to reach the claim.
1|"Take an umbrella; the sky is dark." Assumption:|A dark sky suggests rain.|The sky is dark.~Stated premise.|Umbrellas are cheap.~Irrelevant.|It rained yesterday.~Not needed.|It links reason to advice.
2|"Hire her; she has ten years of experience." Assumption:|Experience is relevant to doing the job well.|She has ten years of experience.~Stated.|She is the oldest applicant.~Not needed.|Others have no experience.~Too strong.|Without relevance, the reason fails.
3|"Sales rose after the ad, so the ad worked." Assumption:|Nothing else adequately explains the rise.|Sales rose.~Stated.|The ad was expensive.~Irrelevant.|Ads always work.~Stronger than needed.|A causal claim excludes rival causes.
@C4/Necessary assumptions|Negation test: if denying it wrecks the argument, it is necessary.
1|"The online form will cut queues because applicants can file from home." Necessary:|Many applicants can access the internet.|All applicants own computers.~Phones or others would also work.|Queues are the only problem.~Not required.|The form is colorful.~Irrelevant.|If few have access, queues stay.
2|"Raising the library fine will reduce late returns." Necessary:|Borrowers care about the size of the fine.|Every borrower is poor.~Not required.|Fines fund new books.~Irrelevant to lateness.|Late returns never happened before.~Contradicts.|If indifferent, the fine changes nothing.
3|"This medicine must be safe: no complaints have been filed." Necessary:|Harm would likely have led to complaints.|Complaints are always false.~Would not help.|The medicine is popular abroad.~Irrelevant.|All medicines are safe.~Far stronger.|Otherwise silence shows nothing.
@C4/Sufficient assumptions|A sufficient assumption, once added, guarantees the conclusion.
1|"Rex is a dog. Therefore Rex is loyal." Sufficient:|All dogs are loyal.|Some dogs are loyal.~Rex might not be one.|All loyal animals are dogs.~Converse.|Rex likes people.~Does not guarantee.|It makes the argument valid.
2|"Liza filed late. So she will pay a penalty." Sufficient:|Every late filer pays a penalty.|Only late filers pay penalties.~This is the converse.|Most late filers pay.~Not a guarantee.|Penalties exist.~Too weak.|Universal rule closes the gap.
3|"The bridge is not inspected, so it must be closed." Sufficient:|Any uninspected bridge must be closed.|Closed bridges are uninspected.~Converse.|Inspections are useful.~Too weak.|This bridge is old.~No rule.|Guarantees the "must".
@C4/Evaluating arguments|A strong argument is relevant, important and directly tied to the question.
1|Should offices accept digital payments? Strongest argument:|Yes; it reduces cash handling and waiting time.|Yes; phones are shiny.~Irrelevant.|No; some people like coins.~Trivial.|Yes; everything new is good.~Sweeping claim.|Direct, significant effect.
2|Should flexitime be adopted? Which is weak?|No, because my neighbor dislikes the idea.|No, if counters would be unstaffed at peak hours.~Relevant.|Yes, if it eases commuting without cutting service.~Relevant.|Yes, trials show output held steady.~Relevant evidence.|One unrelated opinion carries no weight.
3|Which most weakens "A new road will end traffic"?|New capacity often attracts more vehicles.|Roads are made of asphalt.~Irrelevant.|The mayor supports it.~Not about effect.|Construction creates jobs.~Different benefit.|It attacks the causal link.
@C4/Distinguishing evidence from assumptions|Evidence is offered and checkable; assumptions are silently relied on.
1|"Attendance rose 20% after the schedule change, so staff prefer it." The evidence is:|attendance rose 20%|staff prefer it~Conclusion.|attendance reflects preference~Assumption.|the schedule is fair~Not stated.|It is the observed figure.
2|In the same argument, an assumption is:|the rise was not caused by something else|attendance rose~Evidence.|staff prefer the schedule~Conclusion.|there was a change~Stated fact.|Needed but unstated.
3|Which would turn the assumption "residents want the park" into evidence?|a representative survey showing support|saying it more firmly~Repetition is not evidence.|the planner's belief~Opinion.|a park's attractiveness elsewhere~Different residents.|It provides checkable data.
@C4/Identifying unsupported claims|A claim is unsupported when no reason or data backs it.
1|Which is unsupported?|This is obviously the best brand.|It lasted twice as long in tests.~Gives data.|It costs less per use, per the receipts.~Gives data.|Its warranty is two years.~Verifiable fact.|"Obviously" replaces a reason.
2|"Crime fell 5% by police records; clearly citizens are now happier." The unsupported part is:|citizens are now happier|crime fell 5%~Backed by records.|police keep records~Implied by source.|there is a 5% figure~Same evidence.|No happiness data is given.
3|"Studies say it works." Why is this weak?|The studies are not identified or described.|Studies are never useful.~False.|It is too short.~Length is not the issue.|It uses the word works.~Not the problem.|Unnamed support cannot be checked.
@C4/Recognizing hidden premises|Find the missing "if reason, then conclusion" link.
1|"Socrates is human, so he is mortal." Hidden premise:|All humans are mortal.|All mortals are human.~Converse.|Socrates is wise.~Irrelevant.|Some humans are mortal.~Too weak.|Closes the gap.
2|"The law passed, so it is just." Hidden premise:|Whatever is passed into law is just.|Some laws are unjust.~Would undermine.|The law is long.~Irrelevant.|Just things are laws.~Converse.|Equates legality with justice.
3|"She is quiet, so she cannot lead a team." Hidden premise:|Quiet people cannot lead.|Leaders are quiet.~Opposite.|Teams are noisy.~Not enough.|She has led before.~Contradicts.|The argument depends on this questionable rule.
@C5/Deductive reasoning|Deduction yields what must be true.
1|All permits expire in a year. This is a permit. So:|it expires in a year|it has expired~No date given.|it never expires~Contradicts.|it may not be a permit~Contradicts.|General to specific.
2|Mia is taller than Ben. Ben is taller than Carl. So:|Mia is taller than Carl|Carl is taller than Mia~Reverses.|Ben is the tallest~Mia is taller.|nothing follows~Height order is transitive.|Transitivity.
3|Exactly one of Ana, Bo or Cy has the key. Ana does not. Bo does not. So:|Cy has the key|Ana has the key~Contradicts.|no one has it~Contradicts.|Bo may have it~Excluded.|Elimination.
@C5/Inductive reasoning|Induction gives probable, not certain, conclusions.
1|The jeepney has been late the last ten Mondays. Most reasonable:|It will probably be late next Monday.|It will certainly be late forever.~Overclaims.|It is never late on Mondays.~Contradicts.|Mondays do not exist for it.~Nonsense.|A pattern supports probability.
2|Which strengthens a generalization most?|a larger and varied sample|a louder statement~Not evidence.|one vivid story~Tiny sample.|a sample of friends only~Biased.|Representativeness matters.
3|50 swans seen were white. Which finding refutes "all swans are white"?|one black swan|another white swan~Supports.|a white duck~Irrelevant.|fewer swans next year~Irrelevant.|A single counterexample.
@C5/Inference|Take the smallest step the facts support.
1|The floor is wet and a mop leans on the wall. Likely:|someone recently mopped|it rained indoors~Unlikely.|the mop is new~No clue.|nobody works there~Contradicts activity.|Best explanation.
2|"Applications close when slots are filled." Applying late may mean:|no slot remains|slots increase~Not stated.|fees vanish~Not stated.|the exam is cancelled~Not stated.|Follows from the closing rule.
3|Only members may borrow. Jun borrowed a book (rules were followed). So:|Jun is a member|all members borrowed~Not implied.|Jun is not a member~Contradicts.|non-members may borrow~Contradicts.|Borrowing requires membership.
@C5/Logical deductions|Apply each clue and eliminate.
1|A is left of B; B is left of C. Who is in the middle?|B|A~Leftmost.|C~Rightmost.|cannot tell~Order is fixed.|A, B, C.
2|P finished before Q. R finished after Q. Who was last?|R|P~First.|Q~Middle.|cannot tell~Order is determined.|P, Q, R.
3|Four seats in a row: Dan is at an end, Eva sits beside Dan, Fe is not beside Eva. Where is Gil?|beside Eva, between Eva and Fe|at the same end as Dan~Occupied.|beside Dan only~Eva is there.|at the far end~Fe must be there.|Order is Dan, Eva, Gil, Fe.
@C5/Syllogistic reasoning|Draw circles for the classes.
1|All A are B. All B are C. Therefore:|all A are C|all C are A~Converse.|no A is C~Contradicts.|some A are not B~Contradicts.|Nested classes.
2|Some nurses are runners. All runners are early risers. So:|some nurses are early risers|all nurses are early risers~Only some are runners.|no nurses are early risers~Contradicts.|all early risers are nurses~Unsupported.|The overlap carries over.
3|No X is Y. Some Z are X. So:|some Z are not Y|no Z is Y~Other Z might be Y.|all Z are X~Unsupported.|some Y are X~Contradicts.|The Z that are X cannot be Y.
@C5/Conditional reasoning|Only affirming the antecedent or denying the consequent is valid.
1|If you have an ID, you may enter. Rae has an ID. So:|Rae may enter|Rae may not enter~Contradicts.|only Rae may enter~Not implied.|nothing follows~It does.|Modus ponens.
2|If the alarm works, it beeps. It did beep. So:|nothing certain about whether it works properly|it works~Affirming the consequent.|it is broken~Not implied.|it never beeps~Contradicts.|Beeping could have other causes under this rule.
3|If A then B. If B then C. Not C. So:|not A|A~Would imply C.|B~Would imply C.|nothing follows~Chain the contrapositives.|¬C → ¬B → ¬A.
@C5/Cause-and-effect conclusions|Correlation alone does not establish cause.
1|Plants with water grew; identical plants without it wilted. Best conclusion:|water affected growth|pots affect color~Not tested.|wilting causes drought~Reversed.|nothing can be concluded~Controlled difference.|One factor differed.
2|Towns with more firefighters have more fires. Best conclusion:|a third factor such as town size may explain both|firefighters cause fires~Correlation only.|fires reduce firefighters~Opposite of data.|firefighting is useless~Unsupported.|Larger towns have more of both.
3|Which best supports that training caused fewer errors?|errors fell in trained units but not in similar untrained ones|errors fell somewhere~No comparison.|trainees liked lunch~Irrelevant.|training was long~Duration is not effect.|A comparison group rules out other causes.
@C5/Identifying conclusions supported by evidence|Match the scope: some, most, all.
1|8 of 10 surveyed staff prefer email. Supported:|most surveyed staff prefer email|all staff prefer email~Overgeneralizes.|nobody likes calls~Not measured.|email is faster~Preference is not speed.|Stays within the sample.
2|Sales: Jan 100, Feb 120, Mar 150. Supported:|sales rose each month shown|sales will rise in April~Prediction.|the ad caused the rise~No cause data.|sales doubled~150 is not double.|Directly observed.
3|A clinic saw fewer flu cases after a vaccine drive. Best-supported wording:|the drive may have contributed to the drop|the drive definitely eliminated flu~Too strong.|flu rose~Contradicts.|vaccines are the only factor~Unsupported.|Cautious claim fits the evidence.
@C5/Identifying conclusions that cannot be established|If the premises allow it to be false, it is not established.
1|Some employees are graduates. Which cannot be established?|All employees are graduates.|At least one employee is a graduate.~Follows.|Some graduates are employees.~Follows.|Not all of nothing: there are employees.~The premise refers to existing employees.|"Some" never gives "all".
2|The report is longer than the memo. Which cannot be established?|The report is better written.|The memo is shorter.~Follows.|They differ in length.~Follows.|The report is not shorter than the memo.~Follows.|Length says nothing about quality.
3|All who passed studied. Which cannot be established?|All who studied passed.|Anyone who did not study did not pass.~Contrapositive.|No passer failed to study.~Same claim.|If Jo passed, Jo studied.~Instance.|It is the converse.
`;
