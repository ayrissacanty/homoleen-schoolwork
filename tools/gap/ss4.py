# SS4. Inquiry and argument (grades 6-12). 8 weeks x 3 sessions = 24 lessons. Taught alongside E5.
MODULE = {
    "id": "SS4",
    "subject": "history",
    "grades": "6-12",
    "band": 3,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 50,
    "weekPlan": [
        "Compelling and supporting questions",
        "Gathering sources and sourcing them",
        "Credibility, bias and corroboration",
        "From evidence to a claim",
        "Reasoning, counterclaims and rebuttals",
        "Writing the argument (with E5)",
        "Presenting and critiquing arguments",
        "Taking informed action and the capstone inquiry",
    ],
    "preCheck": [
        {
            "q": "Which is a compelling question?",
            "c": [
                "Was Reconstruction a success?",
                "In what year did Reconstruction end?",
                "Who was president in 1865?",
            ],
            "a": 0,
            "lesson": "gap-ss4-w1s1",
        },
        {
            "q": "A primary source is",
            "c": [
                "created at the time by someone involved",
                "a textbook written much later",
                "an encyclopedia summary",
            ],
            "a": 0,
            "lesson": "gap-ss4-w2s2",
        },
        {
            "q": "Checking whether several sources agree is called",
            "c": ["corroboration", "summarizing", "paraphrasing"],
            "a": 0,
            "lesson": "gap-ss4-w3s3",
        },
        {
            "q": "A claim is",
            "c": [
                "an arguable statement you can support with evidence",
                "a fact everyone agrees on",
                "a question",
            ],
            "a": 0,
            "lesson": "gap-ss4-w4s1",
        },
        {
            "q": "Reasoning in an argument explains",
            "c": [
                "how the evidence supports the claim",
                "where the sources came from",
                "the title of the essay",
            ],
            "a": 0,
            "lesson": "gap-ss4-w4s3",
        },
        {
            "q": "A counterclaim is",
            "c": [
                "an opposing position you respond to",
                "your main claim repeated",
                "a citation",
            ],
            "a": 0,
            "lesson": "gap-ss4-w5s1",
        },
        {
            "q": "Citing a source means",
            "c": [
                "telling where the information came from",
                "copying it without credit",
                "summarizing it",
            ],
            "a": 0,
            "lesson": "gap-ss4-w6s2",
        },
    ],
    "preCheckRule": "Give all seven items. Review the weeks whose items were missed; teach weeks 6 and 8 to everyone alongside E5, since the capstone needs both. All right goes straight to the week 8 capstone.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Supporting questions help you",
                "c": [
                    "answer the compelling question piece by piece",
                    "avoid research",
                    "pick a title",
                ],
                "a": 0,
            },
            {
                "q": "Which is a secondary source?",
                "c": [
                    "a historian's book about the Civil War",
                    "a soldier's 1863 letter",
                    "a photo taken at Gettysburg",
                ],
                "a": 0,
            },
            {
                "q": "Sourcing a document means asking",
                "c": [
                    "who made it, when, why and for whom",
                    "how long it is",
                    "what color the paper is",
                ],
                "a": 0,
            },
            {
                "q": "A source written to persuade may be",
                "c": [
                    "biased toward one side",
                    "automatically false",
                    "always neutral",
                ],
                "a": 0,
            },
            {
                "q": "A credible website is more likely to",
                "c": [
                    "name an author and cite its evidence",
                    "have no date",
                    "hide who runs it",
                ],
                "a": 0,
            },
            {
                "q": "When two sources disagree, you should",
                "c": [
                    "look for a third source and weigh each one's reliability",
                    "pick the first you read",
                    "ignore both",
                ],
                "a": 0,
            },
            {
                "q": "Which is a strong claim?",
                "c": [
                    "The marsh protection law helped Beaufort more than it hurt local builders.",
                    "Beaufort has marshes.",
                    "Laws are interesting.",
                ],
                "a": 0,
            },
            {
                "q": "Evidence is",
                "c": [
                    "facts, quotes or data from sources",
                    "your opinion",
                    "the conclusion",
                ],
                "a": 0,
            },
            {
                "q": "A rebuttal",
                "c": [
                    "answers a counterclaim with reasoning and evidence",
                    "agrees with every objection",
                    "restates the title",
                ],
                "a": 0,
            },
            {
                "q": "Paraphrasing is",
                "c": [
                    "restating a source's idea in your own words, with credit",
                    "copying word for word without quotes",
                    "making up evidence",
                ],
                "a": 0,
            },
            {
                "q": "A conclusion in an argument should",
                "c": [
                    "restate the claim and why it matters",
                    "add brand-new evidence",
                    "change the claim",
                ],
                "a": 0,
            },
            {
                "q": "Critiquing an argument means",
                "c": [
                    "judging its claim, evidence and reasoning",
                    "attacking the speaker",
                    "agreeing politely",
                ],
                "a": 0,
            },
            {
                "q": "Taking informed action begins with",
                "c": [
                    "understanding the problem and the options",
                    "posting an opinion right away",
                    "waiting for others",
                ],
                "a": 0,
            },
            {
                "q": "Which shows audience awareness?",
                "c": [
                    "using a formal tone for a letter to a council member",
                    "using slang in a policy brief",
                    "leaving out the main point",
                ],
                "a": 0,
            },
            {
                "q": "The C3 Inquiry Arc ends with",
                "c": [
                    "communicating conclusions and taking informed action",
                    "memorizing dates",
                    "choosing a source",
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
    ["D1.1.6-8", "D1.2.6-8"],
    "What makes a question compelling",
    "Big questions worth arguing about.",
    "'When did the Civil War end?' has one answer. 'Was Reconstruction a success?' has many. Which is worth a week of work?",
    [
        "Compelling questions are open, important and arguable",
        "They can't be answered with a quick search",
        "They connect the past to people's lives",
        "Good ones make people want to know more",
    ],
    [
        "Compelling: Should the Lowcountry protect its marshes from development?",
        "Not compelling: How many acres of marsh are in Beaufort County?",
        "Compelling: Was the Constitution a democratic document?",
    ],
    "Sort ten questions into compelling and not; rewrite three to make them compelling.",
    "Open, important, arguable.",
    "Write one compelling question about your community.",
    {
        "compelling question": "a big, open question worth investigating",
        "inquiry": "a structured investigation",
        "arguable": "reasonable people can disagree",
    },
    [
        "Every inquiry starts with a good question.",
        "This is how historians and citizens think.",
    ],
    "Make 'What year did women win the vote?' compelling.",
    "For example: Why did it take so long for women to win the vote?",
    "If your question still has a one-word answer, ask why or how instead.",
    [
        (
            "Which is compelling?",
            [
                "Should voting be required?",
                "How old must voters be?",
                "When is Election Day?",
            ],
            0,
        ),
        (
            "A compelling question is",
            ["open and arguable", "answered in one word", "about trivia"],
            0,
        ),
        (
            "A compelling question should matter to",
            ["people's lives", "no one", "only historians"],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["D1.3.6-8", "D1.5.6-8"],
    "Supporting questions",
    "Breaking the big question down.",
    "A big question is like a house. Supporting questions are the rooms you walk through to understand it.",
    [
        "Supporting questions are smaller and answerable",
        "Each one helps answer the compelling question",
        "Mix who, what, when, where, why and how",
        "They point you to the sources you need",
    ],
    [
        "Compelling: Was Reconstruction a success?",
        "Supporting: What rights did freed people gain? What happened to those rights by 1877? Who held office?",
        "Each one needs different sources.",
    ],
    "Write three supporting questions for a class compelling question.",
    "Small questions build big answers.",
    "Write three supporting questions for your community question.",
    {
        "supporting question": "a smaller question that helps answer the compelling one",
        "scope": "how much a question covers",
        "factual": "about facts that can be checked",
    },
    ["It keeps research focused.", "It makes a big task doable."],
    "Write one supporting question for 'Should our town protect its marshes?'",
    "For example: What happens to wildlife when marshes are filled?",
    "If your supporting question is as big as the compelling one, narrow it down.",
    [
        (
            "Supporting questions are",
            [
                "smaller and answerable",
                "bigger than the compelling question",
                "unrelated",
            ],
            0,
        ),
        ("They help you find", ["the sources you need", "a title", "a rhyme"], 0),
        (
            "A good set mixes",
            [
                "who, what, when, why and how",
                "only yes/no questions",
                "one repeated question",
            ],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["D1.4.6-8", "D1.5.6-8"],
    "Planning the inquiry",
    "Map before you march.",
    "You have a question. Now what? Where will you look, and how will you know when you're done?",
    [
        "List what you already know and what you need",
        "Decide which kinds of sources each question needs",
        "Set a schedule and a note-taking system",
        "Plan for different points of view",
    ],
    [
        "Know: marshes protect from storms. Need: economic data, wildlife data, local opinions.",
        "Sources: county records, scientific reports, interviews, newspaper archives.",
        "Notes: one card per source.",
    ],
    "Build an inquiry plan chart for a class question.",
    "A plan saves time and catches gaps.",
    "Start your own inquiry plan.",
    {
        "inquiry plan": "a map of questions, sources and steps",
        "perspective": "a point of view",
        "note-taking system": "a consistent way to record sources",
    },
    ["Planning makes research efficient.", "It ensures balanced sources."],
    "Why should you plan to find more than one point of view?",
    "So your argument is fair and you can answer counterclaims",
    "If you said it makes the essay longer, the reason is fairness and strength.",
    [
        (
            "An inquiry plan lists",
            ["questions, sources and steps", "only the conclusion", "your grade"],
            0,
        ),
        (
            "You should seek",
            [
                "different points of view",
                "only sources that agree with you",
                "one source",
            ],
            0,
        ),
        (
            "Notes should record",
            ["where each idea came from", "nothing about sources", "only opinions"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["D3.1.6-8"],
    "Finding sources",
    "Where the evidence lives.",
    "Not every source is a web search away. Where else can you look?",
    [
        "Libraries, archives and museums",
        "Government and university websites",
        "Newspapers, including historic archives",
        "People: interviews and oral histories",
    ],
    [
        "Library of Congress digital collections.",
        "South Carolina Historical Society archives.",
        "An interview with a longtime Gullah Geechee resident.",
    ],
    "Scavenger hunt: find one source of each kind for a class question.",
    "Look wide, not just online.",
    "Find two sources of different kinds for your question.",
    {
        "archive": "a collection of historical records",
        "oral history": "recorded memories from people who lived it",
        "database": "an organized searchable collection",
    },
    [
        "Variety makes evidence stronger.",
        "Some voices only appear in archives or interviews.",
    ],
    "Name one source that isn't a website.",
    "For example: an interview, a museum exhibit, a library book",
    "If you named a website, think of a place or a person.",
    [
        (
            "An oral history is",
            ["recorded memories from people", "a novel", "a textbook"],
            0,
        ),
        ("Archives hold", ["historical records", "only fiction", "video games"], 0),
        (
            "Good research uses",
            ["many kinds of sources", "one search result", "only memory"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["D2.His.9.6-8", "D3.1.6-8"],
    "Primary and secondary sources",
    "Eyewitness or looking back.",
    "A letter from 1863 and a 2020 history book both talk about the Civil War. How are they different?",
    [
        "Primary: created at the time by participants or witnesses",
        "Secondary: written later, analyzing primary sources",
        "Both are useful in different ways",
        "Some sources can be either, depending on the question",
    ],
    [
        "Primary: Robert Smalls's speech to Congress.",
        "Secondary: a biography of Robert Smalls.",
        "A 1950s newspaper is primary for the 1950s, secondary for 1776.",
    ],
    "Sort twelve sources into primary and secondary and explain borderline cases.",
    "Close in time, or looking back.",
    "Label each source you found as primary or secondary.",
    {
        "primary source": "created at the time by someone involved",
        "secondary source": "created later to explain the past",
        "artifact": "an object from the past",
    },
    [
        "You need both to build a strong case.",
        "Historians are trained to tell them apart.",
    ],
    "Is a modern documentary about Jamestown primary or secondary?",
    "Secondary",
    "If you said primary, it was made centuries later.",
    [
        ("A diary from the period is", ["primary", "secondary", "neither"], 0),
        ("A textbook is usually", ["secondary", "primary", "an artifact"], 0),
        ("A photo taken at an event is", ["primary", "secondary", "fiction"], 0),
    ],
)

les(
    2,
    3,
    ["D3.1.6-8", "D2.His.10.6-8"],
    "Sourcing a document",
    "Who, when, why, for whom.",
    "Before you read what a source says, ask who made it. Why does that matter?",
    [
        "Author: who made it, and what did they know?",
        "Date and place: when and where?",
        "Purpose: why was it made?",
        "Audience: who was it for?",
    ],
    [
        "A plantation owner's letter about enslaved workers reflects his interests.",
        "A government report may present the government favorably.",
        "A protest flyer aims to persuade.",
    ],
    "Source three documents using a SOAP chart (Speaker, Occasion, Audience, Purpose).",
    "Know the maker before you trust the message.",
    "Source two documents from your inquiry.",
    {
        "sourcing": "examining where a source came from",
        "purpose": "why it was made",
        "audience": "who it was made for",
    },
    [
        "Sourcing reveals bias and limits.",
        "It's the first move of historical thinking.",
    ],
    "Why does a source's purpose matter?",
    "It shows what the author wanted readers to think, which may shape what's included",
    "If you said purpose doesn't matter, it can shape every word.",
    [
        (
            "SOAP stands for Speaker, Occasion, Audience and",
            ["Purpose", "Paper", "Place"],
            0,
        ),
        ("Sourcing comes", ["before reading closely", "after the essay", "never"], 0),
        (
            "A flyer's purpose is often to",
            ["persuade", "entertain only", "record weather"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["D3.2.6-8"],
    "Credibility",
    "Can I trust this?",
    "Two websites say opposite things. How do you decide which to believe?",
    [
        "Check the author's expertise",
        "Look for evidence and citations",
        "Check the date and the publisher",
        "Read laterally: see what other sites say about the source",
    ],
    [
        "A .gov report with data and authors.",
        "An anonymous blog with no sources.",
        "Lateral reading: searching the organization's name to see who funds it.",
    ],
    "Rate five sources on a credibility checklist and defend your ratings.",
    "Expertise, evidence, date, reputation.",
    "Rate the credibility of each source you've found.",
    {
        "credibility": "how trustworthy a source is",
        "lateral reading": "checking what other sources say about a source",
        "expertise": "special knowledge or training",
    },
    ["Bad sources make bad arguments.", "It protects you from misinformation."],
    "What is lateral reading?",
    "Leaving a site to check what other trusted sources say about it",
    "If you said reading the whole page carefully, that's vertical reading; lateral means checking elsewhere.",
    [
        (
            "A credible source usually",
            ["cites evidence", "hides its author", "has no date"],
            0,
        ),
        (
            "Lateral reading means",
            [
                "checking other sources about the source",
                "reading sideways",
                "skimming only titles",
            ],
            0,
        ),
        (
            "Which is most credible on marsh science?",
            ["a university research report", "an anonymous comment", "an ad"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["D3.2.6-8", "D2.His.6.6-8"],
    "Bias and perspective",
    "Every source stands somewhere.",
    "Is a biased source useless? Or can it still teach you something?",
    [
        "Bias: a leaning toward one side",
        "Perspective: where a person stands shapes what they see",
        "Biased sources still reveal what people believed",
        "Watch for loaded words and missing information",
    ],
    [
        "A Confederate newspaper and a Union newspaper on the same battle.",
        "Loaded words: 'heroic' vs 'reckless'.",
        "A developer's brochure leaving out flood risk.",
    ],
    "Compare two accounts of the same event and mark loaded words.",
    "Bias isn't trash; it's evidence of a viewpoint.",
    "Find one loaded word in a source you're using.",
    {
        "bias": "a one-sided leaning",
        "loaded language": "words chosen to stir feelings",
        "omission": "leaving something out",
    },
    [
        "Spotting bias makes you a sharp reader.",
        "Biased sources answer 'what did people think?'",
    ],
    "Can a biased source still be useful? How?",
    "Yes, it shows what that group believed or wanted others to believe",
    "If you said no, historians use biased sources all the time to understand viewpoints.",
    [
        (
            "Loaded language aims to",
            ["stir feelings", "stay neutral", "list facts only"],
            0,
        ),
        (
            "A biased source can show",
            ["what a group believed", "nothing at all", "only lies"],
            0,
        ),
        ("Leaving out key facts is", ["omission", "corroboration", "citation"], 0),
    ],
)

les(
    3,
    3,
    ["D3.2.9-12", "D2.His.12.6-8"],
    "Corroboration",
    "Do the sources agree?",
    "One witness says the bridge collapsed at noon. Another says at dusk. What do you do?",
    [
        "Corroborate: compare sources for agreement",
        "Agreement from independent sources builds confidence",
        "Disagreement means dig deeper",
        "Weigh each source's reliability",
    ],
    [
        "Three newspapers and a diary agree on a date.",
        "Two accounts disagree; one was written decades later.",
        "Census data checks a family story.",
    ],
    "Corroborate four documents on one event and write what you can be confident about.",
    "Many voices, checked against each other.",
    "Corroborate one key fact in your inquiry with two sources.",
    {
        "corroborate": "confirm with other sources",
        "independent": "not copied from each other",
        "reliability": "how dependable a source is",
    },
    [
        "It's how historians reach solid conclusions.",
        "It guards against one bad source.",
    ],
    "If two sources disagree, what's a good next step?",
    "Find a third source and compare how reliable each is",
    "If you said pick the one you like, weigh reliability instead.",
    [
        (
            "Corroboration means",
            ["comparing sources for agreement", "copying a source", "ignoring sources"],
            0,
        ),
        (
            "Independent sources",
            [
                "aren't copied from each other",
                "are always wrong",
                "are the same source",
            ],
            0,
        ),
        (
            "When sources disagree you should",
            ["dig deeper", "give up", "choose randomly"],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["D3.4.6-8"],
    "Writing a claim",
    "Take a stand.",
    "'Marshes are important' is true but weak. How do you make it a real claim?",
    [
        "A claim answers the compelling question",
        "It is arguable, specific and supportable",
        "It previews your reasons",
        "It isn't a fact everyone agrees on or a pure opinion",
    ],
    [
        "Weak: Reconstruction happened.",
        "Strong: Reconstruction succeeded in expanding rights but failed to protect them after 1877.",
        "Strong: Beaufort should limit marsh development because marshes protect homes from storm surge.",
    ],
    "Upgrade five weak claims into strong ones.",
    "Arguable, specific, supportable.",
    "Draft a claim for your inquiry.",
    {
        "claim": "an arguable statement answered with evidence",
        "thesis": "the main claim of an essay",
        "specific": "clear and precise",
    },
    [
        "The claim is the backbone of the argument.",
        "It's shared with E5's writing work.",
    ],
    "Make 'Voting is good' into a strong claim.",
    "For example: Lowering the voting age to 16 would increase lifelong voter turnout.",
    "If your claim is a fact no one disputes, add a position someone could argue against.",
    [
        (
            "A strong claim is",
            ["arguable and specific", "a widely accepted fact", "a question"],
            0,
        ),
        (
            "Which is a claim?",
            [
                "Schools should start later to improve student health.",
                "Schools have bells.",
                "Is school fun?",
            ],
            0,
        ),
        ("A claim answers", ["the compelling question", "the title", "nothing"], 0),
    ],
)

les(
    4,
    2,
    ["D3.3.6-8"],
    "Selecting evidence",
    "The right proof for the point.",
    "You have fifty notes. Which ones go in your argument?",
    [
        "Choose evidence that directly supports the claim",
        "Use the most credible sources",
        "Mix kinds: quotes, data, examples",
        "Quote, paraphrase or summarize appropriately",
    ],
    [
        "Data: storm damage was lower where marshes remained.",
        "Quote: a scientist explaining wave absorption.",
        "Example: a 2016 hurricane's effect on two neighborhoods.",
    ],
    "Rank evidence cards for relevance and strength.",
    "Relevant, credible, varied.",
    "Choose your three strongest pieces of evidence.",
    {
        "evidence": "facts, quotes or data from sources",
        "relevant": "connected to the point",
        "paraphrase": "restate in your own words",
    },
    ["Strong evidence persuades.", "Weak evidence sinks good claims."],
    "Why use different kinds of evidence?",
    "It makes the argument stronger and convinces different readers",
    "If you said it adds length, the goal is strength, not length.",
    [
        (
            "Good evidence is",
            ["relevant and credible", "random", "from one opinion"],
            0,
        ),
        (
            "Data, quotes and examples are",
            ["kinds of evidence", "kinds of claims", "conclusions"],
            0,
        ),
        (
            "Restating in your own words is",
            ["paraphrasing", "plagiarizing", "quoting"],
            0,
        ),
    ],
)

les(
    4,
    3,
    ["D3.4.6-8", "D4.1.6-8"],
    "Reasoning",
    "Connecting the dots.",
    "Evidence doesn't speak for itself. You have to explain why it proves your point.",
    [
        "Reasoning explains how evidence supports the claim",
        "Claim, evidence, reasoning (CER)",
        "Use connecting words: this shows, because, therefore",
        "Avoid jumping to conclusions",
    ],
    [
        "Claim: marshes protect homes.",
        "Evidence: less damage near marshes in 2016.",
        "Reasoning: marsh grasses slow waves, so less water reaches houses.",
    ],
    "Write CER paragraphs from evidence cards.",
    "Claim, evidence, then the why.",
    "Write one CER paragraph for your inquiry.",
    {
        "reasoning": "explanation linking evidence to claim",
        "CER": "claim, evidence, reasoning",
        "inference": "a conclusion drawn from evidence",
    },
    [
        "Reasoning is what makes evidence persuade.",
        "It's the heart of argument writing.",
    ],
    "What does reasoning add to evidence?",
    "It explains why the evidence proves the claim",
    "If you said it repeats the evidence, reasoning interprets it.",
    [
        (
            "CER stands for",
            [
                "claim, evidence, reasoning",
                "cite, explain, repeat",
                "conclude, edit, revise",
            ],
            0,
        ),
        (
            "Reasoning explains",
            ["how evidence supports the claim", "the source's title", "nothing new"],
            0,
        ),
        (
            "A connecting phrase is",
            ["this shows that", "the end", "once upon a time"],
            0,
        ),
    ],
)

les(
    5,
    1,
    ["D3.4.6-8"],
    "Counterclaims",
    "What would the other side say?",
    "The strongest arguments don't ignore the other side. They face it.",
    [
        "A counterclaim is a reasonable opposing view",
        "Present it fairly, not as a straw man",
        "Find counterclaims in your sources",
        "Addressing them makes you more convincing",
    ],
    [
        "Counterclaim: limiting development hurts jobs and housing.",
        "Straw man: 'opponents just hate nature.'",
        "Fair: builders worry about housing costs.",
    ],
    "Write the strongest counterclaim to three class claims.",
    "Face the best opposing view.",
    "Write the strongest counterclaim to your claim.",
    {
        "counterclaim": "an opposing position",
        "straw man": "a weak, distorted version of the other side",
        "concede": "admit a point",
    },
    ["It shows fairness and builds trust.", "Readers expect it in strong arguments."],
    "What's wrong with a straw man?",
    "It misrepresents the other side, so beating it proves nothing",
    "If you said nothing, readers notice unfair arguments.",
    [
        ("A counterclaim is", ["an opposing view", "your claim again", "a source"], 0),
        ("A straw man", ["distorts the other side", "is fair", "is evidence"], 0),
        (
            "Addressing counterclaims makes you",
            ["more convincing", "weaker", "off topic"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["D3.4.9-12", "D4.1.9-12"],
    "Rebuttals",
    "Answering back with evidence.",
    "You stated the counterclaim. Now how do you answer it without being rude?",
    [
        "Concede what's true",
        "Rebut with evidence and reasoning",
        "Use phrases: while it's true that..., however",
        "Return to your claim",
    ],
    [
        "While new housing is needed, building away from marshes protects both homes and jobs in fishing and tourism.",
        "Evidence: tourism revenue tied to marshes.",
        "Return: so protection serves the economy too.",
    ],
    "Write rebuttals to the counterclaims from the last lesson.",
    "Concede, rebut, return.",
    "Write a rebuttal to your counterclaim.",
    {
        "rebuttal": "a response that answers a counterclaim",
        "concession": "admitting a fair point",
        "transition": "a phrase that links ideas",
    },
    ["Rebuttals win readers over.", "They're required in strong argument writing."],
    "Give a transition that starts a rebuttal.",
    "For example: However, ... or While it is true that ..., the evidence shows ...",
    "If you started with 'You're wrong', try a respectful transition.",
    [
        ("A rebuttal uses", ["evidence and reasoning", "insults", "silence"], 0),
        (
            "A concession",
            ["admits a fair point", "rejects everything", "adds a new claim"],
            0,
        ),
        (
            "After rebutting you should",
            ["return to your claim", "change your claim", "end abruptly"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["D4.1.9-12", "D4.4.6-8"],
    "Reasoning errors",
    "Spot the shaky logic.",
    "'Everyone's doing it, so it must be right.' What's wrong with that?",
    [
        "Hasty generalization: too few examples",
        "Bandwagon: popularity isn't proof",
        "False cause: one thing after another isn't cause",
        "Either-or: ignoring other options",
    ],
    [
        "Hasty: one storm proves marshes always save homes.",
        "False cause: the law passed, then tourism rose, so the law caused it.",
        "Either-or: protect all marshes or build nothing.",
    ],
    "Identify fallacies in sample arguments and fix one.",
    "Good reasoning avoids shortcuts.",
    "Check your draft for one reasoning error.",
    {
        "fallacy": "an error in reasoning",
        "bandwagon": "believing because others do",
        "false cause": "assuming one event caused another",
    },
    [
        "It sharpens your argument and your judgment of others'.",
        "It protects you from manipulation.",
    ],
    "Name the fallacy: 'The new principal came and grades fell, so she caused it.'",
    "False cause",
    "If you said bandwagon, that's about popularity.",
    [
        (
            "Bandwagon means",
            [
                "it's popular, so it's right",
                "one example proves all",
                "two choices only",
            ],
            0,
        ),
        ("Either-or ignores", ["other options", "evidence", "sources"], 0),
        (
            "A hasty generalization uses",
            ["too few examples", "too many sources", "careful data"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["D4.1.6-8", "D4.2.6-8"],
    "Outlining the argument (with E5)",
    "Blueprint before building.",
    "You have a claim, evidence, a counterclaim and a rebuttal. How do they fit together?",
    [
        "Introduction: hook, context, claim",
        "Body paragraphs: one reason each, with CER",
        "Counterclaim and rebuttal paragraph",
        "Conclusion: restate and say why it matters",
    ],
    [
        "Hook: a 2016 hurricane image.",
        "Body 1: storm protection. Body 2: economy.",
        "Counterclaim: housing needs; rebuttal: build elsewhere.",
    ],
    "Outline an argument from a sample evidence set.",
    "Intro, reasons, counter, conclusion.",
    "Outline your argument.",
    {
        "outline": "a plan of an essay's parts",
        "hook": "an opening that grabs attention",
        "body paragraph": "a paragraph that develops one reason",
    },
    ["Outlining prevents rambling.", "It matches E5's structure."],
    "Where does the counterclaim usually go?",
    "In its own paragraph before the conclusion (or within body paragraphs)",
    "If you said in the introduction only, it usually needs room to be answered.",
    [
        (
            "The claim appears in the",
            ["introduction", "works cited only", "title only"],
            0,
        ),
        (
            "Each body paragraph develops",
            ["one reason", "all reasons", "no evidence"],
            0,
        ),
        ("A hook", ["grabs attention", "lists sources", "ends the essay"], 0),
    ],
)

les(
    6,
    2,
    ["D4.1.6-8", "D3.1.6-8"],
    "Citing sources",
    "Credit where it's due.",
    "Using someone's words or ideas without credit has a name. What is it, and how do you avoid it?",
    [
        "Plagiarism: using others' work as your own",
        "Cite quotes, paraphrases and data",
        "In-text citation and a works cited list",
        "Use a consistent style (like MLA)",
    ],
    [
        "In text: (National Park Service).",
        "Works cited entry: author, title, publisher, date, URL.",
        "Quote with quotation marks plus citation.",
    ],
    "Fix uncited paragraphs and build a works cited list.",
    "Credit every borrowed idea.",
    "Create a works cited list for your inquiry.",
    {
        "plagiarism": "using others' work without credit",
        "citation": "a note telling where information came from",
        "works cited": "a list of sources used",
    },
    [
        "Citations make your argument trustworthy.",
        "Plagiarism has serious consequences.",
    ],
    "Do you need to cite a paraphrase?",
    "Yes, the idea still came from the source",
    "If you said no because the words are yours, the idea isn't.",
    [
        (
            "Plagiarism is",
            [
                "using others' work without credit",
                "citing correctly",
                "paraphrasing with credit",
            ],
            0,
        ),
        ("You cite", ["quotes, paraphrases and data", "only quotes", "nothing"], 0),
        ("A works cited list goes", ["at the end", "in the title", "nowhere"], 0),
    ],
)

les(
    6,
    3,
    ["D4.2.9-12", "D4.3.6-8"],
    "Drafting and revising",
    "Write, then make it better.",
    "First drafts are supposed to be messy. Revision is where arguments get strong.",
    [
        "Draft from your outline",
        "Revise for claim, evidence and reasoning",
        "Check that every paragraph supports the claim",
        "Edit for clarity, grammar and citations",
    ],
    [
        "Revision question: does this evidence prove this reason?",
        "Cutting a paragraph that wanders off topic.",
        "Peer review with a CER checklist.",
    ],
    "Draft, then revise with a partner using a checklist.",
    "Draft fast, revise smart.",
    "Finish a full draft of your argument.",
    {
        "revise": "improve ideas and structure",
        "edit": "fix grammar and mechanics",
        "peer review": "feedback from classmates",
    },
    ["Revision separates good from great.", "It's the same process E5 teaches."],
    "What's the difference between revising and editing?",
    "Revising improves ideas and structure; editing fixes grammar and mechanics",
    "If you said they're the same, revision is about meaning first.",
    [
        ("Revising focuses on", ["ideas and structure", "commas only", "font"], 0),
        (
            "Editing fixes",
            ["grammar and mechanics", "the claim's meaning", "the research question"],
            0,
        ),
        ("Peer review gives", ["feedback", "grades only", "new topics"], 0),
    ],
)

les(
    7,
    1,
    ["D4.3.6-8", "D4.3.9-12"],
    "Presenting to an audience",
    "Speak it, show it.",
    "The same argument sounds different to a city council, a classmate and a newspaper reader. Why?",
    [
        "Know your audience and purpose",
        "Choose a format: speech, slides, letter, podcast, poster",
        "Lead with the claim and strongest evidence",
        "Practice eye contact, pace and clear visuals",
    ],
    [
        "Council: formal, brief, data-focused.",
        "Classmates: stories and visuals.",
        "Letter to the editor: under 250 words.",
    ],
    "Adapt one argument for two audiences.",
    "Fit the message to the listener.",
    "Plan how you'll present your argument.",
    {
        "audience": "who receives the message",
        "format": "the form a presentation takes",
        "tone": "the attitude of the language",
    },
    [
        "Real arguments reach real audiences.",
        "Communication is part of C3 Dimension 4.",
    ],
    "How would you change a speech for the county council?",
    "Make it formal, brief and focused on data and local impact",
    "If you added jokes and slang, match the formal setting.",
    [
        (
            "A council presentation should be",
            ["formal and focused", "slangy", "very long"],
            0,
        ),
        ("Tone should fit the", ["audience", "font", "weather"], 0),
        (
            "Lead with",
            ["the claim and strongest evidence", "an apology", "random facts"],
            0,
        ),
    ],
)

les(
    7,
    2,
    ["D4.4.6-8", "D4.5.6-8"],
    "Critiquing arguments",
    "Judge the reasoning, not the person.",
    "How do you disagree with someone's argument without attacking them?",
    [
        "Evaluate the claim: clear and arguable?",
        "Evaluate the evidence: credible and enough?",
        "Evaluate the reasoning: logical, no fallacies?",
        "Give specific, respectful feedback",
    ],
    [
        "'Your second reason needs a source.'",
        "'This data is from 1998; is there newer data?'",
        "Ad hominem: attacking the speaker, not the argument.",
    ],
    "Critique a published op-ed with a rubric.",
    "Claim, evidence, reasoning: judge all three.",
    "Critique one argument from a newspaper or speech.",
    {
        "critique": "careful judgment of strengths and weaknesses",
        "ad hominem": "attacking the person instead of the argument",
        "rubric": "a scoring guide",
    },
    ["Critique sharpens your own thinking.", "Civil disagreement is a citizen skill."],
    "Give one specific, respectful critique of a weak claim.",
    "For example: The claim is too broad; can you narrow it to Beaufort County?",
    "If your feedback is 'This is bad', make it specific and kind.",
    [
        ("Ad hominem attacks", ["the person", "the evidence", "the claim"], 0),
        ("Good feedback is", ["specific and respectful", "vague", "insulting"], 0),
        (
            "You critique",
            ["claim, evidence and reasoning", "only spelling", "the speaker's clothes"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["D4.4.9-12", "D2.Civ.10.9-12"],
    "Civil discourse",
    "Disagreeing well.",
    "Democracy needs people who disagree and still talk. How?",
    [
        "Listen to understand, not just to reply",
        "Use evidence, not volume",
        "Find common ground",
        "Accept that reasonable people disagree",
    ],
    [
        "Structured academic controversy: argue both sides, then find consensus.",
        "Sentence starter: 'I hear you saying..., and I think...'",
        "Common ground: both sides want safe homes.",
    ],
    "Hold a structured academic controversy on a class question.",
    "Listen, evidence, common ground.",
    "Practice civil discourse with a family member on a question.",
    {
        "civil discourse": "respectful discussion across disagreement",
        "consensus": "general agreement",
        "common ground": "shared interests or beliefs",
    },
    ["It's essential for democracy.", "It builds the skills E5 and SS4 aim for."],
    "Give a sentence starter for respectful disagreement.",
    "For example: I see your point about..., but the evidence suggests...",
    "If you said 'You're wrong', try acknowledging first.",
    [
        (
            "Civil discourse means",
            ["respectful discussion", "shouting", "avoiding topics"],
            0,
        ),
        (
            "Listening to understand means",
            [
                "hearing the other view fully",
                "planning your reply only",
                "interrupting",
            ],
            0,
        ),
        ("Common ground is", ["shared interests", "a playground", "a fallacy"], 0),
    ],
)

les(
    8,
    1,
    ["D4.6.6-8", "D4.7.6-8"],
    "From inquiry to action",
    "Knowing, then doing.",
    "You've studied a problem. Now what can you actually do about it?",
    [
        "Understand the problem's causes and who is affected",
        "Identify options: letters, petitions, service, meetings, voting",
        "Weigh each option's costs and benefits",
        "Choose actions that fit your role and power",
    ],
    [
        "Write to the county council about marsh rules.",
        "Join a marsh cleanup.",
        "Present findings at a public meeting.",
    ],
    "Compare three action options with a decision matrix.",
    "Informed action starts with understanding.",
    "List three possible actions for your inquiry topic.",
    {
        "informed action": "civic action based on research",
        "petition": "a formal request signed by many",
        "decision matrix": "a chart to compare options",
    },
    ["Inquiry should lead somewhere.", "It's C3 Dimension 4's final step."],
    "Why compare action options before choosing?",
    "To pick the one most likely to work and fit your role",
    "If you said the first idea is always best, weighing options helps.",
    [
        ("Informed action is based on", ["research", "rumors", "random choice"], 0),
        (
            "A petition is",
            ["a formal request signed by many", "a lawsuit", "a vote count"],
            0,
        ),
        (
            "A decision matrix helps you",
            ["compare options", "write citations", "find sources"],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["D4.8.6-8", "D4.8.9-12"],
    "Capstone inquiry: build it",
    "Putting the arc together.",
    "Time to run a full inquiry: question, sources, claim, argument and action.",
    [
        "Choose or refine your compelling question",
        "Gather and source at least four sources",
        "Write a CER argument with counterclaim and rebuttal",
        "Propose one informed action",
    ],
    [
        "Sample: Should Beaufort County expand protected marshland?",
        "Sources: county data, a scientist, a builder, a Gullah Geechee elder.",
        "Action: letter to council with evidence.",
    ],
    "Workshop the capstone with a checklist and conferences.",
    "Question to action, start to finish.",
    "Complete your capstone draft and action plan.",
    {
        "capstone": "a culminating project",
        "Inquiry Arc": "the C3 path from questions to action",
        "conference": "a one-on-one feedback meeting",
    },
    ["It proves you can do the whole arc.", "It's a portfolio piece."],
    "List the four parts the capstone needs.",
    "A compelling question, sourced evidence, an argument with counterclaim, and an informed action",
    "If you left out the action, the arc ends with doing.",
    [
        (
            "The capstone needs at least",
            ["four sources", "one source", "no sources"],
            0,
        ),
        ("It must include a", ["counterclaim and rebuttal", "poem", "map only"], 0),
        ("It ends with", ["an informed action", "a quiz", "a summary only"], 0),
    ],
)

les(
    8,
    3,
    ["D4.3.9-12", "D4.8.9-12"],
    "Capstone share and handing back",
    "Show what you can do.",
    "You started with a question. Now you have an argument and a plan. Share it.",
    [
        "Present your capstone to an audience",
        "Respond to questions with evidence",
        "Reflect: what did you learn about inquiry?",
        "Carry the arc into every social studies class",
    ],
    [
        "Gallery walk with peer feedback.",
        "Mock council hearing.",
        "Reflection: my sources changed my mind about...",
    ],
    "Present capstones and give structured feedback.",
    "Inquiry is a habit, not a single project.",
    "Write a reflection on how your thinking changed.",
    {
        "reflection": "thinking back on what you learned",
        "gallery walk": "viewing and responding to displayed work",
        "habit of mind": "a way of thinking you use automatically",
    },
    [
        "These skills power every social studies course.",
        "This hands you back ready for current grade social studies.",
    ],
    "Name one inquiry habit you'll use in your next class.",
    "For example: sourcing every document before trusting it",
    "If you can't name one, revisit sourcing, corroboration or CER.",
    [
        ("Responding to questions should use", ["evidence", "guesses", "silence"], 0),
        ("Reflection asks", ["what you learned", "what your grade is", "nothing"], 0),
        (
            "The inquiry arc is useful in",
            ["every social studies class", "only this module", "no class"],
            0,
        ),
    ],
)
