import { mc } from './util.js';
export const W = {};
const add = (key, concept, tip, n, ...make) => { W[key] = { concept, tip, make, n }; };
const parse = t => t.trim().split('\n').filter(l => l.trim() && l[0] !== '#').map(l => l.trim().split('|'));
const tiers = (text) => { const t = [[], [], []]; let c = 0; for (const l of text.trim().split('\n')) { if (/^#\d/.test(l)) { c = +l[1] - 1; continue; } if (l.trim()) t[c].push(l.trim().split('|')); } return t; };
const take = (list, j) => list[j % list.length];
const others = (r, list, skip, n) => r.shuffle(list.filter(x => x !== skip)).slice(0, n);

// ---------- Synonyms: gloss|word,word,word (each cluster is a distinct meaning) ----------
const SYN = tiers(`
#1
very happy|joyful,cheerful,delighted
large in size|large,huge,enormous
very small|tiny,little,miniature
moving quickly|quick,swift,rapid
to begin|start,commence,initiate
to finish|finish,conclude,close
having a quick mind|clever,intelligent,bright
unafraid|courageous,fearless,bold
without energy|weary,exhausted,fatigued
very angry|furious,irate,enraged
not happy|unhappy,sorrowful,gloomy
to give a hand|assist,aid,support
to come to have|obtain,acquire,secure
to let be seen|display,exhibit,showcase
having great force|powerful,sturdy,robust
lacking strength|feeble,frail,fragile
having much money|wealthy,affluent,prosperous
having very little money|needy,impoverished,destitute
hard to do|difficult,tough,challenging
not hard|simple,effortless,straightforward
to look at carefully|observe,watch,view
to speak formally|state,declare,assert
to put a question|inquire,question,query
to say in return|reply,respond,retort
pleasing to see|beautiful,lovely,attractive
covered in dirt|filthy,grimy,soiled
free from dirt|spotless,pure,immaculate
making no sound|silent,hushed,noiseless
making much sound|noisy,deafening,boisterous
to bring into being|create,produce,construct
to split into pieces|shatter,smash,fracture
to put right|repair,mend,restore
to decide on one|select,pick,elect
to hold on to|retain,preserve,hold
to be in want of|require,demand,necessitate
#2
careful with money|thrifty,frugal,economical
showing kindness|benevolent,generous,compassionate
telling the truth|honest,candid,sincere
lasting a short time|temporary,brief,fleeting
lasting without end|eternal,everlasting,perpetual
cannot be done without|essential,vital,indispensable
more than enough|abundant,ample,copious
hard to find|scarce,uncommon,sparse
to keep from sight|conceal,cloak,mask
to come to an end|halt,cease,discontinue
to make bigger|expand,grow,enlarge
to make smaller|reduce,diminish,lessen
to speak well of|commend,applaud,laud
to speak badly of|criticize,condemn,censure
easy to see or understand|evident,apparent,plain
not easy to understand|vague,ambiguous,obscure
watchful about danger|cautious,wary,vigilant
lacking good sense|silly,absurd,unwise
from long ago|ancient,aged,antique
newly made|modern,recent,novel
to disagree in words|dispute,debate,quarrel
to share an opinion|concur,consent,assent
to say no to|decline,reject,deny
to give permission|permit,authorize,sanction
to not allow|prohibit,ban,bar
one in charge|chief,head,director
a chance of harm|peril,hazard,risk
to take part in a war|combat,battle,skirmish
free from disturbance|serene,tranquil,placid
whole|entire,whole,total
worried|nervous,uneasy,apprehensive
too proud|haughty,conceited,vain
unwilling to work|idle,indolent,slothful
working hard|diligent,industrious,assiduous
uneasy with others|timid,bashful,reserved
fond of talking|chatty,loquacious,garrulous
#3
causing damage|detrimental,injurious,damaging
giving an advantage|beneficial,advantageous,favorable
to do away with|abolish,eliminate,eradicate
to make worse|aggravate,exacerbate,worsen
to make less severe|alleviate,mitigate,ease
unwilling to change one's mind|obstinate,adamant,headstrong
likely to change suddenly|volatile,fickle,capricious
to pretend to be|feign,simulate,fake
to make less harsh|temper,moderate,soften
very careful about details|meticulous,painstaking,scrupulous
to look down on|scorn,disdain,despise
to doubt|question,distrust,suspect
to praise too much|flatter,adulate,fawn
to support a view|advocate,champion,endorse
to approach in secret|stealthy,furtive,covert
widely spread|pervasive,prevalent,widespread
too much|excessive,exorbitant,immoderate
without cause or purpose|arbitrary,random,haphazard
to make clear|clarify,elucidate,explain
lacking interest|apathetic,indifferent,listless
tending to speak briefly|terse,curt,laconic
tending to use too many words|verbose,wordy,prolix
a person who gives to others|philanthropist,benefactor,patron
to put an end to|quell,suppress,subdue
no longer in use|obsolete,outdated,archaic
open to being easily hurt|vulnerable,exposed,susceptible
a brief mention|allusion,reference,hint
to keep going despite difficulty|persevere,persist,endure
to get something by force|extort,wrest,extract
to make worse by neglect|deteriorate,decay,degenerate
a strong dislike|aversion,antipathy,repugnance
to be fully aware of|comprehend,grasp,fathom
a person who offends no one|inoffensive,harmless,innocuous
a serious flaw|defect,fault,blemish
being very accurate|precise,exact,correct
to agree to give up|concede,yield,relinquish
`);
const gloss = c => c[0], words = c => c[1].split(',');
const pos = c => (/^to /.test(c[0]) ? 'v' : /^(a |an |one |a person)/.test(c[0]) ? 'n' : 'a');
const uniq = (list, key = x => x.w) => { const s = new Set(); return list.filter(x => (s.has(key(x)) ? false : (s.add(key(x)), true))); };
const synQ = (r, d, k) => {
  const list = SYN[d - 1], c = take(list, Math.floor(k / 6)), ws = words(c), w = r.pick(ws), ans = r.pick(ws.filter(x => x !== w));
  const pool = SYN.flat().filter(x => x !== c && pos(x) === pos(c)), picks = r.shuffle(pool).slice(0, 3);
  const bad = picks.map(p => { const x = r.pick(words(p)); return [x, `“${x}” means ${gloss(p)}. That is not the meaning of “${w}” (${gloss(c)}).`]; });
  const stems = [`Choose the synonym of ${w.toUpperCase()}.`, `Which word is closest in meaning to ${w.toUpperCase()}?`, `Which word means almost the same as ${w.toUpperCase()}?`];
  return mc(r.pick(stems), ans, bad, `“${w}” and “${ans}” both mean ${gloss(c)}.`);
};
const synSentence = (r, d, k) => {
  const list = SYN[d - 1].filter(x => pos(x) === 'a'), c = take(list, Math.floor(k / 6)), ws = words(c), w = r.pick(ws), ans = r.pick(ws.filter(x => x !== w));
  const picks = r.shuffle(SYN.flat().filter(x => x !== c && pos(x) === 'a')).slice(0, 3);
  const bad = picks.map(p => { const x = r.pick(words(p)); return [x, `“${x}” means ${gloss(p)}, which does not match the underlined word.`]; });
  return mc(`In the sentence “The report was described as ${w.toUpperCase()},” which word can replace the capitalized word without changing the meaning?`, ans, bad, `“${w}” and “${ans}” both mean ${gloss(c)}.`);
};
add('A1/Synonyms', 'Synonyms', 'Match the meaning, not the spelling or the topic.', 216, synQ, synSentence);

// ---------- Antonyms: word|opposite|a synonym of word ----------
const ANT = tiers(`
#1
hot|cold|boiling
big|small|huge
fast|slow|quick
happy|sad|joyful
old|new|ancient
strong|weak|powerful
rich|poor|wealthy
early|late|premature
open|closed|unlocked
empty|full|vacant
clean|dirty|spotless
easy|difficult|simple
loud|quiet|noisy
brave|cowardly|fearless
lazy|diligent|idle
true|false|accurate
begin|end|start
arrive|depart|reach
accept|reject|receive
victory|defeat|triumph
love|hate|adore
friend|enemy|ally
rough|smooth|coarse
wide|narrow|broad
heavy|light|weighty
wet|dry|damp
#2
generous|stingy|charitable
humble|arrogant|modest
temporary|permanent|brief
expensive|cheap|costly
ascend|descend|climb
praise|criticize|compliment
flexible|rigid|pliable
mandatory|optional|compulsory
visible|invisible|apparent
guilty|innocent|culpable
include|exclude|contain
buy|sell|purchase
ordinary|extraordinary|common
harmony|discord|agreement
attract|repel|draw
conceal|reveal|hide
shallow|deep|superficial
sincere|deceitful|genuine
brilliant? placeholder|x|y
vague|precise|unclear
maximum|minimum|greatest
scarce|plentiful|rare
increase|decrease|grow
foolish|wise|silly
#3
benevolent|malevolent|kind
candid|evasive|frank
meticulous|careless|thorough
obsolete|current|outdated
hostile|friendly|antagonistic
verbose|concise|wordy
lenient|strict|permissive
prudent|reckless|cautious
reluctant|eager|hesitant
tranquil|turbulent|peaceful
novice|expert|beginner
indifferent|concerned|apathetic
gregarious|solitary|sociable
optimistic|pessimistic|hopeful
transparent|opaque|clear
ancient? placeholder|x|y
abundant|deficient|plentiful
artificial|natural|synthetic
voluntary|compulsory|willing
expand? placeholder|x|y
`);
for (const t of ANT) for (let i = t.length - 1; i >= 0; i--) if (/placeholder/.test(t[i][0])) t.splice(i, 1);
const ALLANT = ANT.flat();
const VERBS = new Set('begin,end,arrive,depart,accept,reject,love,hate,ascend,descend,praise,criticize,include,exclude,buy,sell,attract,repel,conceal,reveal,increase,decrease'.split(','));
const NOUNS = new Set('victory,defeat,friend,enemy,harmony,discord,novice,expert,maximum,minimum'.split(','));
const apos = w => (VERBS.has(w) ? 'v' : NOUNS.has(w) ? 'n' : 'a');
const antQ = (r, d, k) => {
  const [w, a, syn] = take(ANT[d - 1], Math.floor(k / 6));
  const rest = r.shuffle(ALLANT.filter(x => x[0] !== w && x[1] !== a && x[0] !== syn && x[1] !== syn && apos(x[0]) === apos(w))).slice(0, 2).map(x => r.pick([x[0], x[1]]));
  const bad = [[syn, `“${syn}” means the same as “${w}”. It is a synonym, not an antonym.`], ...rest.map(x => [x, `“${x}” is not the opposite of “${w}”.`])];
  return mc(r.pick([`Choose the antonym of ${w.toUpperCase()}.`, `Which word is opposite in meaning to ${w.toUpperCase()}?`]), a, bad, `“${w}” and “${a}” are opposites.`);
};
const antQ2 = (r, d, k) => {
  const [w, a, syn] = take(ANT[d - 1].filter(x => apos(x[0]) === 'a'), Math.floor(k / 6));
  const rest = r.shuffle(ALLANT.filter(x => x[0] !== w && x[1] !== a && x[0] !== syn && x[1] !== syn && apos(x[0]) === 'a')).slice(0, 2).map(x => r.pick([x[0], x[1]]));
  const bad = [[syn, `“${syn}” is a synonym of “${w}”, so the sentence would not be reversed.`], ...rest.map(x => [x, `“${x}” does not reverse the meaning of “${w}”.`])];
  return mc(`The memo called the plan ${w.toUpperCase()}. Which word would describe the opposite view of the plan?`, a, bad, `The opposite of “${w}” is “${a}”.`);
};
add('A1/Antonyms', 'Antonyms', 'Find the exact opposite, and beware of synonyms used as traps.', 156, antQ, antQ2);

// ---------- Homophones and confused words: head|word=meaning=sentence | ... ----------
const FAM = text => text.trim().split('\n').map(l => { const [head, ...f] = l.split('|'); return f.map(x => { const [w, m, s] = x.split('='); return { w, m, s }; }); });
const HOM = FAM(`
x|their=belonging to them=The staff left ___ umbrellas at the office.|there=in that place=Please put the folders over ___.|they're=they are=I think ___ arriving at noon.
x|to=toward=She went ___ the municipal hall.|too=also, or more than enough=The fee was ___ high for many applicants.|two=the number 2=We need ___ copies of the form.
x|your=belonging to you=Please show ___ identification.|you're=you are=I hope ___ ready for the exam.
x|its=belonging to it=The agency released ___ annual report.|it's=it is=I know ___ a long process.
x|whose=belonging to whom=___ signature is on this letter?|who's=who is=___ going to submit the report?
x|site=a location=The engineers inspected the construction ___.|sight=the ability to see=The ___ of the flooded road alarmed them.|cite=to quote as proof=You must ___ your sources.
x|principal=head of a school; main=The ___ of the school announced the schedule.|principle=a basic rule=Honesty is a guiding ___ of public service.
x|stationary=not moving=The truck remained ___ for an hour.|stationery=writing materials=The office ordered new ___.
x|piece=a part=She ate a ___ of cake.|peace=freedom from conflict=The two groups signed an agreement for ___.
x|weather=conditions of the atmosphere=The ___ was stormy.|whether=if=She asked ___ the office was open.
x|plain=simple=The instructions were ___ and clear.|plane=an aircraft=The ___ landed ahead of schedule.
x|hear=to listen=Can you ___ the announcement?|here=in this place=Please sign ___.
x|write=to put words on paper=Please ___ your name clearly.|right=correct=Your answer is ___.|rite=a ceremony=The ___ was observed every year.
x|new=not old=The office bought a ___ printer.|knew=past tense of know=She ___ the answer.
x|bare=uncovered=The walls were ___.|bear=to carry, or an animal=She could not ___ the delay.
x|board=a group of directors, or to get on=The ___ approved the budget.|bored=uninterested=The audience looked ___.
x|brake=a stopping device=He pressed the ___ pedal.|break=to separate into pieces=Please do not ___ the seal.
x|council=a governing body=The city ___ passed the ordinance.|counsel=advice=The lawyer gave sound ___.
x|course=a path or class=She enrolled in a short ___.|coarse=rough=The cloth felt ___.
x|dessert=a sweet dish=They served fruit for ___.|desert=a dry region=The ___ receives little rain.
x|fair=just=The ruling was ___ to everyone.|fare=a payment for transport=The bus ___ increased.
x|flour=ground grain=The baker bought sacks of ___.|flower=a bloom=She planted a ___.
x|hole=an opening=There is a ___ in the road.|whole=entire=She read the ___ report.
x|knot=a tied loop=He tied a ___ in the rope.|not=a word of negation=This is ___ allowed.
x|mail=letters=The ___ arrived late.|male=of the masculine sex=The ___ nurse took notes.
x|meat=animal flesh=The market sells fresh ___.|meet=to come together=We will ___ at nine.
x|sail=to travel by boat=The ferry will ___ at dawn.|sale=a discounted offer=The store has a ___ today.
x|steal=to take unlawfully=It is a crime to ___.|steel=a strong metal=The beams are made of ___.
x|wait=to stay until=Please ___ in line.|weight=how heavy something is=Check the ___ of the package.
x|vain=excessively proud=He was too ___ to admit error.|vein=a blood vessel=The nurse found a ___.
`);
const CONF = FAM(`
x|affect=to influence=The delay will ___ many applicants.|effect=a result=The ___ of the new rule was immediate.
x|accept=to receive=The clerk will ___ your application.|except=but not=Everyone ___ Ben attended.
x|advice=a recommendation (noun)=She followed her lawyer's ___.|advise=to recommend (verb)=I ___ you to verify the figures.
x|complement=to complete=The two plans ___ each other.|compliment=an expression of praise=She received a kind ___.
x|elicit=to draw out=The survey will ___ honest answers.|illicit=unlawful=The officer reported the ___ trade.
x|emigrate=to leave a country=Many workers ___ to find jobs abroad.|immigrate=to enter a country to live=They plan to ___ to Canada.
x|ensure=to make certain=Please ___ that the forms are signed.|insure=to protect with insurance=The company will ___ the building.
x|farther=a greater physical distance=The next office is ___ down the road.|further=additional; more=We need ___ information.
x|fewer=a smaller number of countable things=There are ___ applicants this year.|less=a smaller amount of uncountable things=There is ___ water in the dam.
x|lay=to put down (needs an object)=Please ___ the documents on the desk.|lie=to recline=I need to ___ down for a while.
x|loose=not tight=The screw came ___.|lose=to fail to keep=Do not ___ your receipt.
x|precede=to come before=The orientation will ___ the exam.|proceed=to continue=You may ___ to the next window.
x|quiet=making little noise=Please keep the room ___.|quite=very=It was ___ crowded.
x|raise=to lift (needs an object)=They will ___ the flag at eight.|rise=to go up (no object)=Prices continue to ___.
x|than=used in comparison=She is taller ___ her brother.|then=at that time, next=Finish the form, ___ submit it.
x|literal=exact meaning=The ___ meaning of the word is different.|literary=relating to literature=She wrote a ___ essay.
x|beside=next to=She sat ___ the window.|besides=in addition to=___ the fee, you must pay tax.
x|between=used for two=The fund is shared ___ the two offices.|among=used for three or more=The fund is shared ___ the five offices.
x|continual=repeated often=The ___ interruptions delayed the meeting.|continuous=without a break=The ___ noise lasted all night.
x|eminent=famous and respected=An ___ scientist spoke.|imminent=about to happen=The storm is ___.
x|incidence=how often something occurs=The ___ of flu rose.|incident=an event=The ___ was reported.
x|moral=concerned with right and wrong=It is a ___ duty.|morale=confidence of a group=Staff ___ improved.
x|personal=private=This is a ___ matter.|personnel=employees=The ___ office hires staff.
x|assure=to promise or reassure=I ___ you the file is safe.|ensure=to make certain=I will ___ the file is safe.
`);
const famQ = (list, noun) => (r, d, k) => {
  const f = take(list, Math.floor(k / 6)), t = r.pick(f), same = f.filter(x => x !== t);
  const pad = uniq(r.shuffle(list.filter(x => x !== f).flat().filter(x => x.w !== t.w && !f.some(y => y.w === x.w)))).slice(0, 3 - same.length);
  const bad = [...same.map(x => [x.w, `“${x.w}” means ${x.m}. It does not fit this sentence.`]), ...pad.map(x => [x.w, `“${x.w}” means ${x.m}, so it does not fit.`])];
  return mc(`Choose the word that correctly completes the sentence.\n${t.s}`, t.w, bad, `“${t.w}” means ${t.m}, which fits the sentence.`);
};
const famQ2 = (list) => (r, d, k) => {
  const f = take(list, Math.floor(k / 6)), t = r.pick(f), other = f.filter(x => x !== t);
  const pad = uniq(r.shuffle(list.flat().filter(x => !f.includes(x) && !f.some(y => y.w === x.w)))).slice(0, 3 - other.length);
  const opts = [...other, ...pad].slice(0, 3);
  return mc(`Which word means “${t.m}”?`, t.w, opts.map(x => [x.w, `“${x.w}” means ${x.m}.`]), `“${t.w}” means ${t.m}.`);
};
add('A1/Homophones', 'Homophones', 'Say the meaning in your own words before choosing the spelling.', 204, famQ(HOM), famQ2(HOM));
add('A1/Word knowledge/Commonly confused words', 'Commonly confused words', 'Learn each pair with one anchor sentence.', 156, famQ(CONF), famQ2(CONF));

// ---------- Idioms ----------
const IDI = tiers(`
#1
break the ice|to start a conversation in a tense setting
piece of cake|something very easy
under the weather|slightly ill
hit the books|to study hard
once in a blue moon|very rarely
spill the beans|to reveal a secret
cost an arm and a leg|to be very expensive
beat around the bush|to avoid the main point
call it a day|to stop working
let the cat out of the bag|to reveal a secret by mistake
burn the midnight oil|to work late into the night
a blessing in disguise|a good thing that seemed bad at first
add fuel to the fire|to make a bad situation worse
bite the bullet|to face something unpleasant bravely
cut corners|to do something carelessly to save time or money
#2
the ball is in your court|it is your turn to act
on the fence|undecided
go the extra mile|to make more effort than expected
hit the nail on the head|to describe exactly what is true
in the same boat|in the same difficult situation
kill two birds with one stone|to achieve two aims with one action
jump on the bandwagon|to join a popular trend
read between the lines|to find the hidden meaning
miss the boat|to lose an opportunity
pull someone's leg|to tease someone with a joke
sit on the fence|to avoid taking sides
the last straw|the final problem that makes a situation unbearable
throw in the towel|to give up
turn a blind eye|to ignore something deliberately
back to the drawing board|to start planning again after failure
#3
the elephant in the room|an obvious problem nobody wants to discuss
a double-edged sword|something with both good and bad effects
barking up the wrong tree|pursuing a mistaken course
burn bridges|to destroy relationships beyond repair
cross that bridge when we come to it|to deal with a problem only when it happens
face the music|to accept the consequences
a red herring|something that distracts from the real issue
a storm in a teacup|a big fuss over a small matter
steal someone's thunder|to take credit for another's idea or moment
the tip of the iceberg|a small visible part of a much larger problem
play devil's advocate|to argue the opposite side for the sake of argument
leave no stone unturned|to try every possible means
bury the hatchet|to end a quarrel
at the eleventh hour|at the last possible moment
swallow your pride|to accept humiliation to achieve something
a Pyrrhic victory|a win that costs too much
`);
const ALLID = IDI.flat();
const idiQ = (r, d, k) => { const [i, m] = take(IDI[d - 1], Math.floor(k / 6)), bad = others(r, ALLID, ALLID.find(x => x[0] === i), 3).map(x => [x[1], `That is the meaning of “${x[0]}”.`]); return mc(`What does the idiom “${i}” mean?`, m, bad, `“${i}” means ${m}.`); };
const idiQ2 = (r, d, k) => { const [i, m] = take(IDI[d - 1], Math.floor(k / 6)), bad = others(r, ALLID, ALLID.find(x => x[0] === i), 3).map(x => [x[0], `“${x[0]}” means ${x[1]}.`]); return mc(`Which idiom means “${m}”?`, i, bad, `“${i}” means ${m}.`); };
add('A1/Word knowledge/Idiomatic expressions', 'Idioms', 'Read the idiom as a whole phrase; the literal words mislead.', 90, idiQ, idiQ2);

// ---------- Word parts ----------
const PRE = parse(`
un-|not|unfair,unhappy,unable
re-|again|rewrite,rebuild,renew
pre-|before|preview,predict,prepaid
post-|after|postpone,postwar,postscript
mis-|wrongly|misread,misspell,misjudge
dis-|apart, away|disconnect,disperse,dismiss
anti-|against|antibody,anticlimax,antisocial
inter-|between|international,interact,interview
sub-|under|submarine,subway,subtitle
super-|above, beyond|superhuman,supervise,superstar
trans-|across|transport,transfer,translate
semi-|half|semicircle,semifinal,semiannual
multi-|many|multicolor,multitask,multimedia
bi-|two|bicycle,bilingual,biweekly
tri-|three|triangle,tricycle,trio
mono-|one|monologue,monotone,monopoly
ex-|out of|export,exclude,exit
co-|together|cooperate,coworker,coexist
fore-|in front|forecast,foresee,forehead
mal-|bad|malfunction,malnutrition,malpractice
`);
const SUF = parse(`
-ness|state or quality|kindness,happiness,darkness
-ful|full of|helpful,careful,beautiful
-less|without|hopeless,careless,homeless
-able|capable of being|readable,washable,movable
-er|one who does|teacher,writer,worker
-ist|a person who practices|artist,dentist,scientist
-ology|the study of|biology,geology,psychology
-ify|to make or become|simplify,purify,clarify
-ish|somewhat like|childish,reddish,foolish
-hood|a stage or condition of life|childhood,neighborhood,adulthood
-ward|in the direction of|homeward,forward,upward
-ion|an act or process|action,decision,creation
`);
const ROOT = parse(`
bio|life|biology,biography,antibiotic
geo|earth|geography,geology,geometry
hydro|water|hydrate,hydroelectric,dehydrate
chrono|time|chronology,synchronize,chronic
phon|sound|telephone,microphone,symphony
port|carry|transport,portable,export
dict|say|dictate,predict,verdict
spect|look at|inspect,spectator,respect
cred|believe|credible,incredible,credit
aud|hear|audience,audible,auditorium
struct|build|structure,construct,destruction
rupt|break|interrupt,erupt,bankrupt
ject|throw|reject,inject,project
tele|far|telephone,television,telescope
photo|light|photograph,photosynthesis,photon
therm|heat|thermometer,thermal,thermos
mort|death|mortal,mortuary,immortal
pop|people|population,popular,populace
anthrop|human|anthropology,philanthropy,misanthrope
ped|foot|pedal,pedestrian,centipede
man|hand|manual,manuscript,manicure
cap|head|captain,capital,decapitate
corp|body|corporation,corpse,corps
jur|law|jury,justice,jurisdiction
vert|turn|convert,reverse,invert
`);
const partQ = (list, label, nm) => [
  (r, d, k) => { const [p, m, ex] = take(list, Math.floor(k / (3 * nm))), bad = others(r, list, take(list, Math.floor(k / (3 * nm))), 3).map(x => [x[1], `“${x[0]}” means ${x[1]} (as in ${x[2].split(',')[0]}).`]); return mc(`What does the ${label} “${p}” mean?`, m, bad, `“${p}” means ${m}, as in ${ex.split(',').join(', ')}.`); },
  (r, d, k) => { const row = take(list, Math.floor(k / (3 * nm))), [p, m, ex] = row, w = r.pick(ex.split(',')), bad = others(r, list, row, 3).map(x => [x[0], `“${x[0]}” means ${x[1]}.`]); return mc(`The word “${w}” contains a ${label} that means “${m}”. Which is it?`, p, bad, `“${w}” contains “${p}”, which means ${m}.`); },
];
add('A1/Word knowledge/Prefixes and suffixes', 'Prefixes and suffixes', 'Split the word into parts: the prefix changes meaning, the suffix changes the word class.', 240, partQ(PRE, 'prefix', 4)[0], partQ(SUF, 'suffix', 4)[0], partQ(PRE, 'prefix', 4)[1], partQ(SUF, 'suffix', 4)[1]);
add('A1/Word knowledge/Root words', 'Root words', 'A shared root gives related words a shared core meaning.', 150, partQ(ROOT, 'root', 2)[0], partQ(ROOT, 'root', 2)[1]);

// ---------- Filipino vocabulary: salita|kasingkahulugan|kasalungat ----------
const FIL = parse(`
maganda|marikit|pangit
mabilis|matulin|mabagal
masaya|natutuwa|malungkot
matalino|marunong|mangmang
masipag|matiyaga|tamad
mahirap|dukha|mayaman
mabait|butihin|masama
matapang|magiting|duwag
tahimik|payapa|maingay
malawak|maluwang|makitid
mataas|matayog|mababa
liwanag|ilaw|dilim
simula|umpisa|wakas
malakas|matatag|mahina
masagana|sagana|kapos
magalang|may-galang|bastos
bago|sariwa|luma
malinis|walang-dumi|marumi
kaibigan|kasama|kaaway
tama|wasto|mali
`);
const filQ = [
  (r, d, k) => { const row = take(FIL, Math.floor(k / 6)), [w, s, a] = row, rest = others(r, FIL, row, 2).map(x => r.pick([x[1], x[2]])); return mc(`Ano ang kasingkahulugan ng “${w.toUpperCase()}”?`, s, [[a, `Ang “${a}” ay kasalungat ng “${w}”, hindi kasingkahulugan.`], ...rest.map(x => [x, `Hindi kasingkahulugan ng “${w}” ang “${x}”.`])], `Ang “${w}” at “${s}” ay magkasingkahulugan.`); },
  (r, d, k) => { const row = take(FIL, Math.floor(k / 6)), [w, s, a] = row, rest = others(r, FIL, row, 2).map(x => r.pick([x[1], x[2]])); return mc(`Ano ang kasalungat ng “${w.toUpperCase()}”?`, a, [[s, `Ang “${s}” ay kasingkahulugan ng “${w}”, hindi kasalungat.`], ...rest.map(x => [x, `Hindi kabaligtaran ng “${w}” ang “${x}”.`])], `Ang “${a}” ay kabaligtaran ng “${w}”.`); },
];
add('A1/Word knowledge/Filipino vocabulary and word meanings', 'Filipino vocabulary', 'Suriin kung magkapareho o magkasalungat ang kahulugan.', 120, ...filQ);
