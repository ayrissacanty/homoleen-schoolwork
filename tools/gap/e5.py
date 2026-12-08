# E5. Argument and research bridge (grades 6-12). 8 weeks x 3 sessions = 24 lessons.
# Taught alongside SS4 (inquiry and argument); weeks 2-3 and 5-6 share sources with SS4 when both run.
MODULE = {
    "id": "E5",
    "subject": "ela",
    "grades": "6-12",
    "band": 3,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 50,
    "weekPlan": [
        "Claims: arguable, specific and defensible; fact versus opinion versus claim",
        "Evidence: types of evidence, choosing the strongest, quoting and paraphrasing",
        "Reasoning: explaining how evidence supports the claim (claim, evidence, reasoning)",
        "Counterclaims and rebuttals; logical fallacies to avoid",
        "Research questions and finding sources",
        "Evaluating sources for credibility and bias; taking notes without plagiarizing",
        "Citing sources (MLA in-text and works cited) and integrating quotes",
        "Drafting, revising and presenting the argumentative research essay",
    ],
    "preCheck": [
        {
            "q": "Which is an arguable claim?",
            "c": [
                "Schools should start later to improve student sleep.",
                "School starts at 8 a.m.",
                "Sleep is a biological need.",
            ],
            "a": 0,
            "lesson": "gap-e5-w1s1",
        },
        {
            "q": "Which is the strongest evidence that a later start helps students?",
            "c": [
                "A study showing grades rose after a district started later",
                "My friend is always tired",
                "Many people like sleeping in",
            ],
            "a": 0,
            "lesson": "gap-e5-w2s1",
        },
        {
            "q": "After a quote, the writer should",
            "c": [
                "explain how it supports the claim",
                "start a new topic",
                "add another quote right away",
            ],
            "a": 0,
            "lesson": "gap-e5-w3s1",
        },
        {
            "q": "A counterclaim is",
            "c": ["an opposing argument", "your main claim", "a source list"],
            "a": 0,
            "lesson": "gap-e5-w4s1",
        },
        {
            "q": "Which source is most credible for health facts?",
            "c": [
                "A government health agency site",
                "An anonymous blog",
                "A product ad",
            ],
            "a": 0,
            "lesson": "gap-e5-w6s1",
        },
        {
            "q": "Copying a sentence without quotation marks or citation is",
            "c": ["plagiarism", "paraphrasing", "summarizing"],
            "a": 0,
            "lesson": "gap-e5-w6s3",
        },
        {
            "q": "An MLA in-text citation usually gives",
            "c": [
                "the author's last name and page",
                "the full web address",
                "the publisher's phone",
            ],
            "a": 0,
            "lesson": "gap-e5-w7s1",
        },
    ],
    "preCheckRule": "Give the seven items, then a 20-minute response: 'Should homework be limited? Use the two short articles provided.' A learner who misses an item starts at its lesson; a learner who gets them all and writes a supported claim skips to week 5.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "A claim must be",
                "c": ["arguable", "a fact everyone agrees on", "a question"],
                "a": 0,
            },
            {
                "q": "'Video games are the best hobby' is mainly",
                "c": ["an opinion", "a fact", "evidence"],
                "a": 0,
            },
            {
                "q": "Statistics are",
                "c": ["numerical evidence", "opinions", "counterclaims"],
                "a": 0,
            },
            {
                "q": "Paraphrasing means",
                "c": [
                    "putting a source's idea in your own words and citing it",
                    "copying exactly",
                    "giving your opinion",
                ],
                "a": 0,
            },
            {
                "q": "Reasoning",
                "c": [
                    "explains why the evidence proves the claim",
                    "repeats the evidence",
                    "lists sources",
                ],
                "a": 0,
            },
            {
                "q": "A rebuttal",
                "c": [
                    "answers a counterclaim",
                    "agrees with the opposing side",
                    "ends the essay",
                ],
                "a": 0,
            },
            {
                "q": "'Everyone is doing it, so you should too' is a",
                "c": ["bandwagon fallacy", "strong reason", "statistic"],
                "a": 0,
            },
            {
                "q": "'My opponent is ugly, so his plan is bad' is",
                "c": ["an ad hominem attack", "a fair rebuttal", "a statistic"],
                "a": 0,
            },
            {
                "q": "A good research question is",
                "c": [
                    "open and focused",
                    "answered with yes or no",
                    "about everything",
                ],
                "a": 0,
            },
            {
                "q": "Which search term is most focused?",
                "c": ["school start times teen sleep study", "sleep", "school"],
                "a": 0,
            },
            {
                "q": "Lateral reading means",
                "c": [
                    "checking what other sites say about a source",
                    "reading sideways",
                    "reading only the first paragraph",
                ],
                "a": 0,
            },
            {
                "q": "A source funded by a company selling the product may have",
                "c": ["bias", "no purpose", "more credibility"],
                "a": 0,
            },
            {
                "q": "In MLA, the list of sources at the end is the",
                "c": ["Works Cited", "Glossary", "Index"],
                "a": 0,
            },
            {
                "q": "Which integrates a quote best?",
                "c": [
                    'As Dr. Lee notes, "teens need nine hours" (Lee 4).',
                    '"Teens need nine hours." That\'s true.',
                    'Teens. "Nine hours."',
                ],
                "a": 0,
            },
            {
                "q": "In an argumentative essay, the thesis usually appears",
                "c": [
                    "at the end of the introduction",
                    "only in the conclusion",
                    "in the Works Cited",
                ],
                "a": 0,
            },
        ],
    },
}

L = []


def les(
    w,
    s,
    std,
    title,
    blurb,
    intro,
    points,
    examples,
    practice,
    wrap,
    homework,
    glossary,
    whys,
    try_q,
    try_a,
    ifline,
    quiz,
):
    L.append(
        {
            "w": w,
            "s": s,
            "std": std,
            "title": title,
            "blurb": blurb,
            "intro": intro,
            "points": points,
            "examples": examples,
            "practice": practice,
            "wrap": wrap,
            "homework": homework,
            "glossary": glossary,
            "whys": whys,
            "try_q": try_q,
            "try_a": try_a,
            "ifline": ifline,
            "quiz": quiz,
        }
    )


les(
    1,
    1,
    ["W.6.1a", "W.7.1a"],
    "What makes a claim",
    "Arguable, specific, defensible.",
    "'Dogs are mammals.' Can anyone argue with that? Then it's not a claim.",
    [
        "A claim is a position someone could reasonably disagree with",
        "It's specific: who, what, should or should not",
        "It can be backed with evidence",
        "Facts and pure preferences aren't claims",
    ],
    [
        "Fact: School starts at 8. Claim: School should start at 9.",
        "Preference: Pizza is tasty. Claim: Schools should offer more plant-based lunches.",
        "Too vague: Phones are bad. Specific: Phones should be locked away during class.",
    ],
    "Sort twelve statements into fact, preference and claim; sharpen three vague claims.",
    "If no one could disagree, it's not a claim.",
    "Write two claims about a rule at home or school.",
    {
        "claim": "an arguable position",
        "arguable": "able to be reasonably disputed",
        "position": "the side you take",
    },
    ["Every argument starts with a claim.", "Clear claims make the whole essay clear."],
    "Turn into a claim: 'Some kids play sports.'",
    "For example: 'Every student should play at least one team sport.'",
    "If you kept it as a fact, add 'should' and a specific position.",
    [
        (
            "Which is a claim?",
            [
                "Cities should add bike lanes.",
                "Bikes have two wheels.",
                "I like bikes.",
            ],
            0,
        ),
        ("A claim must be", ["arguable", "obvious", "a question"], 0),
        (
            "Which is more specific?",
            [
                "Students should get 30 minutes of recess.",
                "Recess is important.",
                "Recess.",
            ],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["W.6.1a", "RI.6.8"],
    "Fact, opinion and claim",
    "Know what you're reading.",
    "An ad says 'Our shoes are the best.' Fact, opinion or claim?",
    [
        "A fact can be proven true or false",
        "An opinion is a personal belief or feeling",
        "A claim is an opinion you argue with evidence",
        "Strong writing uses facts to support claims",
    ],
    [
        "Fact: The shoe weighs 200 grams.",
        "Opinion: These shoes are ugly.",
        "Claim with support: These shoes are best for runners because they weigh 30% less.",
    ],
    "Highlight facts and opinions in an opinion article.",
    "Facts prove; opinions argue.",
    "Find two facts and two opinions in an ad.",
    {
        "fact": "something provable",
        "opinion": "a belief or feeling",
        "support": "evidence that backs a claim",
    },
    ["Readers must separate fact from spin.", "Writers must back claims with facts."],
    "'The Nile is about 6,650 km long.' Fact or opinion?",
    "Fact",
    "If you said opinion, it can be checked with a map or encyclopedia.",
    [
        ("'Summer is the best season' is", ["an opinion", "a fact"], 0),
        ("A claim is supported by", ["evidence", "feelings only", "nothing"], 0),
        (
            "Which can be proven?",
            ["The game ended 3-1.", "The game was boring.", "The team should win."],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["W.7.1a", "W.9-10.1a"],
    "Writing a thesis",
    "Claim plus reasons in one sentence.",
    "Let's turn a claim into a roadmap for the whole essay.",
    [
        "A thesis states the claim and previews the reasons",
        "Formula: claim because reason, reason and reason",
        "It goes at the end of the introduction",
        "Each reason becomes a body paragraph",
    ],
    [
        "Schools should start at 9 because teens need more sleep, attendance improves and fewer students drive drowsy.",
        "Too thin: Schools should start later.",
        "Reasons should be different, not repeats.",
    ],
    "Write theses for three claims and map each reason to a paragraph.",
    "Claim plus reasons equals a roadmap.",
    "Write a thesis for one of your claims from session 1.",
    {
        "thesis": "the main claim of an essay",
        "reason": "why the claim is true",
        "roadmap": "a preview of the essay's parts",
    },
    ["The thesis organizes everything.", "Graders look for it first."],
    "Add reasons: 'Students should have a longer lunch.'",
    "For example: '...because they need time to eat, rest, and socialize.'",
    "If your reasons repeat each other, choose distinct ones.",
    [
        (
            "A thesis usually goes",
            [
                "at the end of the introduction",
                "in the conclusion only",
                "in the title",
            ],
            0,
        ),
        (
            "Each reason in the thesis becomes",
            ["a body paragraph", "a citation", "a title"],
            0,
        ),
        (
            "Which is a full thesis?",
            [
                "Phones should be banned in class because they distract, hurt grades and encourage cheating.",
                "Phones are common.",
                "Phones?",
            ],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["W.6.1b", "RI.7.8"],
    "Types of evidence",
    "Facts, statistics, examples, expert quotes.",
    "What would convince you more: 'lots of people' or '72% of teens'?",
    [
        "Statistics: numbers from studies or surveys",
        "Facts: verifiable information",
        "Examples: specific cases",
        "Expert testimony: quotes from qualified people",
    ],
    [
        "Statistic: teens who slept 8+ hours scored 10% higher.",
        "Expert: a sleep doctor says teens' clocks shift later.",
        "Example: one district's attendance rose after a later start.",
    ],
    "Label evidence types in an article and rank them by strength.",
    "Specific, credible evidence wins.",
    "Find one statistic and one expert quote on a topic you care about.",
    {
        "evidence": "information that supports a claim",
        "statistic": "a number from data",
        "expert testimony": "words from a qualified person",
    },
    [
        "Evidence is what makes an argument believable.",
        "Different evidence persuades different readers.",
    ],
    "Stronger: 'Many kids are tired' or 'A survey of 2,000 students found 60% sleep under 7 hours'?",
    "The survey",
    "If you chose 'many kids', it's vague and can't be checked.",
    [
        (
            "A quote from a doctor is",
            ["expert testimony", "a statistic", "an opinion only"],
            0,
        ),
        (
            "Which is a statistic?",
            ["45% of voters agreed", "Voters were happy", "I voted"],
            0,
        ),
        (
            "The strongest evidence is",
            ["specific and credible", "vague and popular", "personal feelings"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["W.7.1b", "W.8.1b"],
    "Choosing relevant evidence",
    "Does it actually prove the claim?",
    "This fact is true. But does it help our argument?",
    [
        "Relevant: directly connected to the claim",
        "Sufficient: enough to be convincing",
        "Current: recent enough to matter",
        "Drop true but off-point facts",
    ],
    [
        "Claim: later start helps teens. Relevant: sleep study. Not relevant: the history of school bells.",
        "One example isn't sufficient; three sources are better.",
        "A 1970 study may be outdated.",
    ],
    "Evaluate eight pieces of evidence for one claim: relevant, sufficient, current.",
    "True isn't enough; it must prove the point.",
    "Gather three relevant pieces of evidence for your thesis.",
    {"relevant": "connected to the point", "sufficient": "enough", "current": "recent"},
    [
        "Irrelevant evidence weakens arguments.",
        "Graders check that evidence fits the claim.",
    ],
    "Claim: libraries should open on weekends. Is 'Libraries have many books' relevant?",
    "Not very; it doesn't show why weekend hours matter",
    "If you said yes, ask how the fact proves the need for weekend hours.",
    [
        (
            "Relevant evidence",
            ["connects directly to the claim", "is always a quote", "is long"],
            0,
        ),
        ("One example alone may not be", ["sufficient", "true", "a fact"], 0),
        (
            "For technology topics, prefer evidence that is",
            ["current", "very old", "anonymous"],
            0,
        ),
    ],
)

les(
    2,
    3,
    ["W.6.8", "W.8.8"],
    "Quoting and paraphrasing",
    "Use sources honestly.",
    "Should you copy the source's words or say it yourself?",
    [
        "Quote: exact words in quotation marks, for powerful or precise wording",
        "Paraphrase: the idea in your own words and structure",
        "Both need a citation",
        "Change more than a few words when paraphrasing",
    ],
    [
        'Quote: "Teens\' internal clocks shift two hours later" (Ruiz 12).',
        "Paraphrase: Ruiz explains that teenagers naturally fall asleep and wake up later (12).",
        "Bad paraphrase: swapping a few words but keeping the sentence.",
    ],
    "Paraphrase four passages and choose one line worth quoting.",
    "Quote the gold; paraphrase the rest; cite both.",
    "Paraphrase one paragraph from an article you found.",
    {
        "quote": "exact words from a source",
        "paraphrase": "a source's idea in your own words",
        "citation": "a note showing where information came from",
    },
    [
        "Honest use of sources avoids plagiarism.",
        "Mixing quotes and paraphrase reads smoothly.",
    ],
    "Paraphrase: 'Exercise boosts mood by releasing endorphins.'",
    "For example: 'Physical activity makes people feel happier because the body releases feel-good chemicals.'",
    "If you only swapped one word, rewrite the whole sentence in your own way.",
    [
        ("A paraphrase needs a citation.", ["True", "False"], 0),
        (
            "Quotation marks are used for",
            ["exact words", "your ideas", "paraphrases"],
            0,
        ),
        (
            "Quote when the wording is",
            ["powerful or precise", "boring", "long and wordy"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["W.7.1b", "W.8.1c"],
    "Claim, evidence, reasoning",
    "The CER paragraph.",
    "Evidence doesn't speak for itself. You have to explain it.",
    [
        "Claim: the point of the paragraph",
        "Evidence: the fact, quote or data",
        "Reasoning: why the evidence proves the claim",
        "Reasoning is often the longest part",
    ],
    [
        "Claim: Later starts improve attendance. Evidence: one district's absences dropped 15%. Reasoning: rested students are less likely to oversleep or get sick.",
        "Without reasoning, the reader must guess the link.",
        "Phrases: This shows... This matters because...",
    ],
    "Write CER paragraphs for two claims using provided evidence.",
    "Claim, evidence, then explain it.",
    "Write one CER paragraph for your thesis.",
    {
        "CER": "claim, evidence, reasoning",
        "reasoning": "explanation linking evidence to claim",
        "analysis": "breaking down what evidence means",
    },
    [
        "Reasoning is where your thinking shows.",
        "It's the most-missed part in student essays.",
    ],
    "Evidence: 'Students with recess scored 5% higher on afternoon tests.' Write reasoning for 'Recess should be daily'.",
    "For example: 'This shows that a break helps students focus, so daily recess would raise learning.'",
    "If you repeated the statistic, explain why it proves the claim.",
    [
        (
            "Reasoning",
            [
                "explains how evidence supports the claim",
                "repeats the evidence",
                "adds a new claim",
            ],
            0,
        ),
        (
            "CER stands for",
            [
                "claim, evidence, reasoning",
                "copy, edit, revise",
                "cite, explain, repeat",
            ],
            0,
        ),
        (
            "Which phrase starts reasoning?",
            ["This shows that", "In conclusion", "Once upon a time"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["W.8.1c", "W.9-10.1c"],
    "Linking evidence to reasons",
    "Make each link explicit.",
    "Two pieces of evidence: how do they work together?",
    [
        "Each body paragraph: one reason, two pieces of evidence",
        "Explain each piece",
        "Connect them: together they show...",
        "Use transitions: furthermore, in addition, similarly",
    ],
    [
        "Reason: better health. Evidence 1: fewer sick days. Evidence 2: lower injury rates.",
        "Together: rested students are healthier overall.",
        "Transition: 'Furthermore, ...'",
    ],
    "Build a full body paragraph with two pieces of evidence.",
    "Two pieces, each explained, then connected.",
    "Expand your CER paragraph to include a second piece of evidence.",
    {
        "body paragraph": "a paragraph developing one reason",
        "connect": "show how ideas relate",
        "furthermore": "in addition",
    },
    [
        "Multiple sources make arguments sturdier.",
        "Connecting evidence shows synthesis.",
    ],
    "Which transition adds a second piece of evidence?",
    "Furthermore (or In addition)",
    "If you used 'However', that signals a contrast, not more support.",
    [
        (
            "A body paragraph focuses on",
            ["one reason", "every reason", "the counterclaim only"],
            0,
        ),
        (
            "Synthesis means",
            [
                "combining sources to make a point",
                "copying a source",
                "ignoring sources",
            ],
            0,
        ),
        ("'Similarly' shows", ["a similar point", "a contrast", "an ending"], 0),
    ],
)

les(
    3,
    3,
    ["W.7.1d", "W.9-10.1d"],
    "Formal style and tone",
    "Sound credible.",
    "'Honestly, it's super dumb that school starts so early.' Would that persuade a school board?",
    [
        "Use formal, objective language",
        "Avoid slang, 'you', and 'I think' in academic essays",
        "Be respectful of the other side",
        "Precise words over emotional ones",
    ],
    [
        "Informal: 'That's crazy.' Formal: 'This is concerning.'",
        "Instead of 'I think schools should...', write 'Schools should...'",
        "Respectful: 'Some argue that...'",
    ],
    "Revise an informal paragraph into a formal one.",
    "Credible voice, respectful tone.",
    "Revise your paragraph for formal tone.",
    {
        "formal": "serious and polished",
        "tone": "the writer's attitude",
        "objective": "not based on feelings",
    },
    [
        "Tone affects whether readers trust you.",
        "Formal style is expected in high school writing.",
    ],
    "Make formal: 'Kids are way too tired, which is a huge deal.'",
    "For example: 'Many students are chronically tired, which is a serious problem.'",
    "If you kept 'way too' or 'huge deal', replace slang with precise words.",
    [
        ("Formal writing avoids", ["slang", "evidence", "transitions"], 0),
        ("'Some argue that...' is", ["respectful", "rude", "informal"], 0),
        (
            "Which is formal?",
            [
                "The policy is ineffective.",
                "The policy stinks.",
                "This policy is so lame.",
            ],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["W.7.1a", "W.8.1a"],
    "Counterclaims",
    "Show you know the other side.",
    "What would someone who disagrees say? Saying it first makes you stronger.",
    [
        "A counterclaim is a reasonable opposing view",
        "Present it fairly, not as a straw man",
        "Signal it: Some argue... Critics claim...",
        "Acknowledging it builds credibility",
    ],
    [
        "Some argue that later starts disrupt after-school jobs.",
        "Not fair: 'Some people are just lazy and want early starts.'",
        "Place it in its own paragraph or before the conclusion.",
    ],
    "Write fair counterclaims for three theses.",
    "State the other side fairly.",
    "Write a counterclaim for your thesis.",
    {
        "counterclaim": "an opposing argument",
        "straw man": "a weak, distorted version of the other side",
        "credibility": "trustworthiness",
    },
    ["Readers trust writers who are fair.", "Advanced essays require counterclaims."],
    "Thesis: Homework should be limited. Counterclaim?",
    "For example: 'Some argue homework builds discipline and practice.'",
    "If your counterclaim mocked the other side, rewrite it as their best argument.",
    [
        ("A counterclaim is", ["an opposing view", "your thesis", "a statistic"], 0),
        (
            "Which introduces a counterclaim?",
            ["Some argue that", "In conclusion", "First"],
            0,
        ),
        ("A straw man", ["distorts the other side", "is fair", "is evidence"], 0),
    ],
)

les(
    4,
    2,
    ["W.8.1a", "W.9-10.1b"],
    "Rebuttals",
    "Answer the other side with evidence.",
    "We stated the other side. Now let's answer it.",
    [
        "Concede what's true: while it's true that...",
        "Then respond with evidence or reasoning",
        "Show why your claim still holds",
        "Signals: however, nevertheless, even so",
    ],
    [
        "While some students work after school, a 9 a.m. start ends only one hour later; however, the health benefits outweigh this.",
        "Evidence in the rebuttal: districts adjusted job schedules.",
        "Don't ignore the counterclaim's strongest point.",
    ],
    "Write rebuttals for the counterclaims from last lesson.",
    "Concede, then counter.",
    "Write the rebuttal for your counterclaim.",
    {
        "rebuttal": "a response to a counterclaim",
        "concede": "admit something is true",
        "nevertheless": "even so",
    },
    ["A rebuttal turns a weakness into a strength.", "It shows complex thinking."],
    "Counterclaim: 'Later starts cost money for buses.' Write a rebuttal.",
    "For example: 'While bus changes cost money, districts saved on fewer absences and dropout costs.'",
    "If you just said 'That's wrong', give evidence or a reason.",
    [
        (
            "A rebuttal",
            ["answers the counterclaim", "agrees completely", "is the thesis"],
            0,
        ),
        (
            "'While it's true that...' is used to",
            ["concede a point", "end the essay", "cite a source"],
            0,
        ),
        ("Rebuttals need", ["evidence or reasoning", "insults", "nothing"], 0),
    ],
)

les(
    4,
    3,
    ["RI.8.8", "SL.8.3"],
    "Logical fallacies",
    "Errors that sink arguments.",
    "'If we allow phones, next we'll allow video games, then no one will learn!' Does that follow?",
    [
        "Ad hominem: attacking the person",
        "Bandwagon: everyone does it",
        "Slippery slope: one step leads to disaster",
        "Hasty generalization: too few examples",
    ],
    [
        "Ad hominem: 'She's too young to know.'",
        "Bandwagon: 'All schools are doing it.'",
        "Hasty generalization: 'My cousin hated it, so it's bad.'",
    ],
    "Spot fallacies in ten ad and speech clips; rewrite two fairly.",
    "Attack ideas with evidence, not people with insults.",
    "Find a fallacy in an ad or a comment section.",
    {
        "fallacy": "an error in reasoning",
        "ad hominem": "attacking the person",
        "bandwagon": "it's popular so it's right",
    },
    [
        "Spotting fallacies protects you from manipulation.",
        "Avoiding them keeps your argument strong.",
    ],
    "'Millions bought this phone, so it must be the best.' Fallacy?",
    "Bandwagon",
    "If you said slippery slope, nothing here predicts a chain of disasters; it's about popularity.",
    [
        (
            "'He failed math once, so his budget plan is wrong' is",
            ["ad hominem", "bandwagon", "strong logic"],
            0,
        ),
        (
            "Slippery slope claims",
            ["one step leads to disaster", "everyone agrees", "experts say so"],
            0,
        ),
        (
            "Judging from one example is",
            ["hasty generalization", "a statistic", "a rebuttal"],
            0,
        ),
    ],
)

les(
    5,
    1,
    ["W.7.7", "W.8.7"],
    "Research questions",
    "Ask something worth investigating.",
    "'What is sleep?' versus 'How do school start times affect teen health?' Which is better?",
    [
        "Good questions are open: how, why, to what extent",
        "Focused enough to answer in a few weeks",
        "Not answered by one fact",
        "Generate sub-questions to guide searching",
    ],
    [
        "Too broad: 'What about the ocean?'",
        "Too narrow: 'How deep is the Pacific?'",
        "Just right: 'How does plastic pollution affect ocean food chains?'",
    ],
    "Draft and refine three research questions; write sub-questions for one.",
    "Open, focused, researchable.",
    "Write a research question for the topic of your thesis.",
    {
        "research question": "the question an investigation answers",
        "sub-question": "a smaller question that helps answer the main one",
        "focused": "narrow enough to answer",
    },
    [
        "Good questions guide good research.",
        "They keep you from drowning in information.",
    ],
    "Improve: 'Are video games bad?'",
    "For example: 'How does daily gaming time affect middle schoolers' sleep?'",
    "If your version can still be answered yes or no, start with how or why.",
    [
        (
            "A good research question starts with",
            ["how or why", "is or are", "who only"],
            0,
        ),
        (
            "'What is the capital of France?' is",
            ["too narrow", "just right", "too broad"],
            0,
        ),
        (
            "Sub-questions help",
            ["guide searching", "end research", "replace the main question"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["W.7.8", "W.8.8"],
    "Search strategies",
    "Find the good stuff fast.",
    "Typing a whole question into a search bar isn't always best. Let's try keywords.",
    [
        "Use key terms, not full sentences",
        "Add specific words: study, data, 2024",
        "Use quotation marks for exact phrases",
        "Try library databases, not just open web search",
    ],
    [
        '"school start times" teen sleep study',
        "site:.gov sleep teens",
        "Library database: search by subject heading.",
    ],
    "Search challenge: find two credible sources for a research question in 15 minutes.",
    "Keywords, precise terms, better places.",
    "Find three sources for your research question and log them.",
    {
        "keyword": "an important search term",
        "database": "an organized collection of articles",
        "search operator": "a symbol that changes a search",
    },
    ["Smart searches save hours.", "Databases have more reliable sources."],
    "Turn into keywords: 'How does social media affect how teens feel about themselves?'",
    "For example: social media teen self-esteem study",
    "If you typed the whole sentence, pull out the key nouns.",
    [
        (
            "Quotation marks in a search find",
            ["an exact phrase", "pictures", "nothing"],
            0,
        ),
        (
            "Which search is most focused?",
            ["plastic pollution ocean food chain study", "ocean", "pollution bad"],
            0,
        ),
        (
            "Library databases often have",
            ["reviewed articles", "only ads", "no articles"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["W.8.8", "W.9-10.8"],
    "Primary and secondary sources",
    "First-hand or about it?",
    "A diary from 1863 and a textbook chapter about 1863. What's different?",
    [
        "Primary: first-hand: data, interviews, original documents",
        "Secondary: interprets or summarizes primary sources",
        "Both are useful",
        "Use primary sources for strong original evidence",
    ],
    [
        "Primary: a study's data, a speech, a photo.",
        "Secondary: a news article about the study.",
        "Best: cite the original study when you can.",
    ],
    "Sort fifteen sources into primary and secondary.",
    "First-hand or second-hand?",
    "Label each source in your log as primary or secondary.",
    {
        "primary source": "a first-hand record or original data",
        "secondary source": "a source that interprets others",
        "original": "first or source",
    },
    [
        "Knowing the difference judges reliability.",
        "Teachers often require a primary source.",
    ],
    "An interview with a scientist about her own experiment is",
    "Primary",
    "If you said secondary, she's reporting first-hand on her own work.",
    [
        ("A textbook is usually", ["secondary", "primary"], 0),
        ("A letter written by a soldier during a war is", ["primary", "secondary"], 0),
        ("A news story summarizing a study is", ["secondary", "primary"], 0),
    ],
)

les(
    6,
    1,
    ["RI.8.8", "W.8.8"],
    "Judging credibility",
    "Who made this and why?",
    "Two websites say opposite things. Which do we trust?",
    [
        "Author: qualified? named?",
        "Purpose: inform or sell?",
        "Date: current enough?",
        "Evidence: cites sources? matches others?",
    ],
    [
        "A university study: high credibility.",
        "A product company's blog on its own product: low.",
        "An undated, anonymous page: low.",
    ],
    "Rate six sources on author, purpose, date and evidence.",
    "Check who, why, when and what backs it.",
    "Rate each source in your log for credibility.",
    {
        "credibility": "how trustworthy a source is",
        "qualified": "having the right knowledge",
        "domain": "the ending of a web address",
    },
    ["Bad sources sink good arguments.", "Credibility checks are a life skill."],
    "A sports drink company's site says its drink improves grades. Credible?",
    "Low credibility: it sells the product",
    "If you trusted it, ask what the company gains if you believe it.",
    [
        (
            "Which suggests credibility?",
            ["named expert author", "no author", "lots of ads"],
            0,
        ),
        (
            "A current date matters most for",
            ["technology topics", "ancient history", "fairy tales"],
            0,
        ),
        (
            "A source that cites studies is",
            ["more credible", "less credible", "the same"],
            0,
        ),
    ],
)

les(
    6,
    2,
    ["RI.9-10.6", "SL.8.2"],
    "Bias and lateral reading",
    "Leave the page to check the page.",
    "This site looks professional. How do we find out who's behind it?",
    [
        "Bias: one-sided presentation",
        "Look for loaded words and missing sides",
        "Lateral reading: open new tabs and see what others say about the source",
        "Check the 'About' page and funding",
    ],
    [
        "Loaded: 'disastrous scheme' vs 'new plan'.",
        "Lateral read: search the group's name plus 'funding'.",
        "A balanced source mentions other views.",
    ],
    "Lateral-read three sites and report who runs them.",
    "Check the source from the outside.",
    "Lateral-read one of your sources.",
    {
        "bias": "a one-sided slant",
        "lateral reading": "checking other sites about a source",
        "loaded language": "words with strong feelings attached",
    },
    ["Professional design can hide bias.", "Fact-checkers read laterally."],
    "Which is loaded language: 'the plan' or 'the reckless plan'?",
    "the reckless plan",
    "If you picked 'the plan', that's neutral; 'reckless' adds a judgment.",
    [
        (
            "Lateral reading means",
            [
                "checking other sources about a site",
                "reading slowly",
                "reading only the page",
            ],
            0,
        ),
        ("Bias is", ["a one-sided slant", "a citation", "a fact"], 0),
        (
            "To find who funds a site, check",
            ["its About page and other sites", "the font", "the pictures"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["W.8.8", "W.9-10.8"],
    "Note-taking without plagiarism",
    "Notes in your words, source attached.",
    "Copying and pasting into notes is how accidental plagiarism starts.",
    [
        "Record the source for every note",
        "Write notes in short phrases, your words",
        "Use quotation marks for anything copied",
        "Mark which notes are quotes, paraphrases and your ideas",
    ],
    [
        "Note: Ruiz p.12: teens' clocks shift ~2 hrs later (paraphrase).",
        'Quote note: "chronically sleep-deprived" (Ruiz 14).',
        "My idea: link to attendance data.",
    ],
    "Take notes on two sources using a three-column note sheet.",
    "Source, note, type.",
    "Take notes on two of your sources.",
    {
        "plagiarism": "using others' words or ideas without credit",
        "note sheet": "an organized place for notes",
        "attribution": "giving credit",
    },
    ["Plagiarism has serious consequences.", "Good notes make drafting easy."],
    "You copy a sentence into notes. What must you add?",
    "Quotation marks and the source",
    "If you'd add nothing, you might later think it's your own words.",
    [
        (
            "Plagiarism is",
            [
                "using others' work without credit",
                "paraphrasing with citation",
                "quoting correctly",
            ],
            0,
        ),
        ("Every note should include", ["its source", "a drawing", "nothing extra"], 0),
        (
            "Notes are best written as",
            ["short phrases in your words", "full copied paragraphs", "blank"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["W.8.8", "L.8.3"],
    "MLA in-text citations",
    "Credit right in the sentence.",
    "How does a reader know which source a fact came from?",
    [
        "Put author's last name and page in parentheses: (Ruiz 12)",
        "No page online? Just the name: (Ruiz)",
        'No author? Use a short title: ("Sleep Facts")',
        "The period goes after the parentheses",
    ],
    [
        "Teens need nine hours of sleep (Ruiz 12).",
        "As Ruiz explains, teens' clocks shift later (12).",
        'Many districts changed start times ("School Start Times").',
    ],
    "Add in-text citations to a paragraph with five sourced facts.",
    "Name and page, period after.",
    "Add citations to your body paragraphs.",
    {
        "in-text citation": "a short source note in the sentence",
        "MLA": "a common citation style",
        "signal phrase": "words introducing a source, like 'According to'",
    },
    [
        "Citations let readers check your facts.",
        "They're required in high school and college.",
    ],
    "Cite: a fact from page 7 of a book by Maya Chen.",
    "(Chen 7)",
    "If you wrote (Maya Chen, page 7), MLA uses just the last name and number.",
    [
        (
            "MLA in-text citations include",
            ["author's last name and page", "the full URL", "the date only"],
            0,
        ),
        (
            "Where does the period go?",
            ["after the parentheses", "before the parentheses", "nowhere"],
            0,
        ),
        ("No author? Use", ["a short title", "nothing", "your name"], 0),
    ],
)

les(
    7,
    2,
    ["W.8.8", "W.9-10.8"],
    "Works Cited",
    "The full list at the end.",
    "Each in-text citation points to a full entry at the end.",
    [
        "Title the page Works Cited",
        "Alphabetize by author's last name",
        "Use a hanging indent",
        "Include author, title, container, date, location",
    ],
    [
        'Ruiz, Ana. "Teen Sleep and School." Health Today, 12 Mar. 2025, healthtoday.org/teen-sleep.',
        "Entries without authors alphabetize by title.",
        "Every in-text citation has a matching entry.",
    ],
    "Build a Works Cited for four sources from provided details.",
    "Every in-text citation needs a full entry.",
    "Write your Works Cited page.",
    {
        "Works Cited": "the list of sources in MLA",
        "hanging indent": "first line out, rest indented",
        "container": "the larger work a source is in",
    },
    ["Readers can find your sources.", "It shows academic honesty."],
    "How do you order Works Cited entries?",
    "Alphabetically by author's last name (or title)",
    "If you ordered by when you used them, MLA alphabetizes instead.",
    [
        ("Works Cited is", ["alphabetical", "in the order used", "random"], 0),
        (
            "A hanging indent",
            [
                "indents every line but the first",
                "indents only the first line",
                "is not used",
            ],
            0,
        ),
        (
            "Every in-text citation needs",
            ["a matching Works Cited entry", "a picture", "a footnote"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["W.8.1b", "W.9-10.1b"],
    "Integrating quotes",
    "Sandwich every quote.",
    "A quote dropped in alone is a 'floating quote'. Let's anchor it.",
    [
        "Introduce: signal phrase naming the source",
        "Quote: short and powerful",
        "Cite",
        "Explain: what it means and why it matters",
    ],
    [
        'According to sleep researcher Ana Ruiz, "teens are chronically sleep-deprived" (14). This shows that early starts cut into sleep teens need.',
        'Floating: "Teens are sleep-deprived." That\'s bad.',
        "Trim long quotes with an ellipsis (...).",
    ],
    "Fix five floating quotes using the quote sandwich.",
    "Introduce, quote, cite, explain.",
    "Sandwich every quote in your draft.",
    {
        "signal phrase": "words that introduce a quote",
        "floating quote": "a quote with no introduction",
        "ellipsis": "three dots showing words were left out",
    },
    ["Smooth integration reads professionally.", "It keeps your voice in charge."],
    "Fix: '\"Recess improves focus.\" So schools need recess.'",
    "For example: 'Education researcher Tom Park finds that \"recess improves focus\" (8), which means schools should protect it.'",
    "If the quote still starts the sentence alone, add who said it first.",
    [
        (
            "The quote sandwich ends with",
            ["explanation", "another quote", "nothing"],
            0,
        ),
        ("'According to Dr. Lee,' is a", ["signal phrase", "citation", "thesis"], 0),
        (
            "A floating quote",
            ["has no introduction", "is well integrated", "is a paraphrase"],
            0,
        ),
    ],
)

les(
    8,
    1,
    ["W.8.1", "W.9-10.1", "W.8.5"],
    "Drafting the argument essay",
    "Put the pieces together.",
    "Thesis, reasons, evidence, counterclaim, sources. Time to build.",
    [
        "Introduction: hook, background, thesis",
        "Body: one reason per paragraph with CER",
        "Counterclaim and rebuttal paragraph",
        "Conclusion: restate, why it matters, call to action",
    ],
    [
        "Hook: 'Imagine starting a math test after five hours of sleep.'",
        "Body 1: health; Body 2: attendance; Body 3: safety.",
        "Call to action: 'The board should vote for a 9 a.m. start.'",
    ],
    "Draft the full essay from notes and outline.",
    "Follow the outline; cite as you go.",
    "Finish your draft.",
    {
        "draft": "a first full version",
        "call to action": "asking readers to act",
        "outline": "an ordered plan",
    },
    ["Real argument writing follows this shape.", "Citing while drafting saves time."],
    "Where does the counterclaim paragraph usually go?",
    "After the body paragraphs, before the conclusion",
    "If you put it first, readers meet the other side before your argument; place it later.",
    [
        (
            "The thesis goes in",
            ["the introduction", "the Works Cited", "a footnote"],
            0,
        ),
        (
            "A call to action belongs in",
            ["the conclusion", "the introduction only", "the citations"],
            0,
        ),
        (
            "Each body paragraph develops",
            ["one reason", "every reason", "the counterclaim only"],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["W.8.5", "W.9-10.5"],
    "Revising for argument",
    "Stronger claims, tighter reasoning.",
    "Let's read each paragraph and ask: does it prove the thesis?",
    [
        "Check every paragraph supports the thesis",
        "Check each piece of evidence is explained",
        "Check citations match Works Cited",
        "Check tone is formal and fair",
    ],
    [
        "Cut a paragraph that drifts off-topic.",
        "Add reasoning after an unexplained statistic.",
        "Fix a citation with a missing page.",
    ],
    "Peer review with an argument checklist, then revise.",
    "Every paragraph proves the thesis.",
    "Make the revisions from your peer review.",
    {
        "peer review": "feedback from a classmate",
        "checklist": "a list of things to check",
        "revise": "improve ideas and structure",
    },
    ["Revision makes arguments persuasive.", "Feedback shows what readers miss."],
    "A paragraph lists two statistics with no explanation. What revision?",
    "Add reasoning after each",
    "If you'd add a third statistic, the paragraph needs explanation, not more numbers.",
    [
        (
            "Revising checks that paragraphs",
            ["support the thesis", "are all the same length", "have no evidence"],
            0,
        ),
        (
            "Unexplained evidence needs",
            ["reasoning", "deletion always", "a new thesis"],
            0,
        ),
        ("Citations should match", ["the Works Cited", "the title", "nothing"], 0),
    ],
)

les(
    8,
    3,
    ["SL.8.4", "SL.9-10.4"],
    "Presenting the argument",
    "Speak it clearly.",
    "Now share your argument in three minutes.",
    [
        "Open with your hook and thesis",
        "Give each reason with one strong piece of evidence",
        "Address the counterclaim briefly",
        "Close with the call to action; take questions",
    ],
    [
        "Eye contact and steady pace.",
        "A slide with one key statistic.",
        "Answer questions with evidence, not emotion.",
    ],
    "Present to the group; listeners score claim, evidence, reasoning and delivery.",
    "Clear claim, strong evidence, confident close.",
    "Rehearse your talk once for someone at home.",
    {
        "presentation": "a spoken explanation to an audience",
        "delivery": "how you speak",
        "Q and A": "questions and answers",
    },
    [
        "Arguments are spoken as often as written.",
        "This hands you back to English class ready for essays and debates.",
    ],
    "Someone challenges your evidence. Best response?",
    "Calmly explain the source and why it's credible",
    "If you'd say 'You're wrong', answer with evidence instead of emotion.",
    [
        (
            "A presentation should open with",
            ["a hook and thesis", "the Works Cited", "a joke only"],
            0,
        ),
        (
            "Good delivery includes",
            ["eye contact", "reading every word from notes", "mumbling"],
            0,
        ),
        ("Answer questions with", ["evidence", "insults", "silence"], 0),
    ],
)
