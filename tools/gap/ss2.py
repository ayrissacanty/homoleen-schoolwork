# SS2. Historical thinking (grades 6-8). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "SS2",
    "subject": "history",
    "grades": "6-8",
    "band": 2,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 45,
    "weekPlan": [
        "Chronology: timelines, periods and placing events in context",
        "Cause and effect: multiple causes, short- and long-term effects",
        "Continuity and change; turning points",
        "Sourcing: who made a source, when and why",
        "Close reading and contextualizing primary sources",
        "Corroborating: comparing two or more accounts",
        "Perspective and bias; reading images, maps and data as sources",
        "Building a historical claim from evidence",
    ],
    "preCheck": [
        {
            "q": "Which came first?",
            "c": ["the American Revolution", "the Civil War", "World War I"],
            "a": 0,
            "lesson": "gap-ss2-w1s1",
        },
        {
            "q": "Historians say most big events have",
            "c": ["several causes", "exactly one cause", "no causes"],
            "a": 0,
            "lesson": "gap-ss2-w2s1",
        },
        {
            "q": "A turning point is",
            "c": [
                "an event after which things changed significantly",
                "any date",
                "the end of a book",
            ],
            "a": 0,
            "lesson": "gap-ss2-w3s3",
        },
        {
            "q": "Sourcing a document means asking",
            "c": ["who wrote it, when and why", "how long it is", "what font it uses"],
            "a": 0,
            "lesson": "gap-ss2-w4s1",
        },
        {
            "q": "Two accounts of a battle disagree. A historian should",
            "c": [
                "compare them with other evidence",
                "pick the longer one",
                "ignore both",
            ],
            "a": 0,
            "lesson": "gap-ss2-w6s1",
        },
        {
            "q": "A newspaper owned by a political party may show",
            "c": ["bias", "no point of view", "only facts"],
            "a": 0,
            "lesson": "gap-ss2-w7s1",
        },
        {
            "q": "A historical claim should be supported by",
            "c": ["evidence from sources", "personal opinion only", "a movie"],
            "a": 0,
            "lesson": "gap-ss2-w8s1",
        },
    ],
    "preCheckRule": "Give the seven items, then one short document with three sourcing questions. A learner starts at the first lesson whose item they missed; all right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Periodization means",
                "c": ["dividing history into eras", "reading quickly", "making maps"],
                "a": 0,
            },
            {
                "q": "'Anachronism' means",
                "c": [
                    "something placed in the wrong time",
                    "a primary source",
                    "a turning point",
                ],
                "a": 0,
            },
            {
                "q": "A long-term cause",
                "c": ["builds over years", "happens the day before", "has no effect"],
                "a": 0,
            },
            {
                "q": "A short-term cause is often called a",
                "c": ["trigger", "continuity", "source"],
                "a": 0,
            },
            {
                "q": "Continuity means",
                "c": [
                    "what stays the same over time",
                    "what changes quickly",
                    "a new war",
                ],
                "a": 0,
            },
            {
                "q": "When sourcing, the date matters because",
                "c": [
                    "it shows how close the author was to the event",
                    "older is always right",
                    "it shows the font",
                ],
                "a": 0,
            },
            {
                "q": "A diary written during a war is",
                "c": ["a primary source", "a secondary source", "a textbook"],
                "a": 0,
            },
            {
                "q": "Contextualizing means",
                "c": [
                    "placing a source in its time and place",
                    "copying a source",
                    "translating a source",
                ],
                "a": 0,
            },
            {
                "q": "Close reading means",
                "c": [
                    "paying attention to word choice and claims",
                    "skimming the title",
                    "reading only the last line",
                ],
                "a": 0,
            },
            {
                "q": "Corroboration is",
                "c": [
                    "checking if sources agree",
                    "trusting one source",
                    "summarizing",
                ],
                "a": 0,
            },
            {
                "q": "If two eyewitnesses disagree, it may be because of",
                "c": ["different perspectives", "both being fake always", "no reason"],
                "a": 0,
            },
            {
                "q": "A political cartoon is meant to",
                "c": ["make a point", "show exact facts", "teach maths"],
                "a": 0,
            },
            {
                "q": "Bias means",
                "c": ["a one-sided view", "a primary source", "a date"],
                "a": 0,
            },
            {
                "q": "A strong historical claim is",
                "c": [
                    "arguable and supported by sources",
                    "an obvious fact",
                    "an opinion with no evidence",
                ],
                "a": 0,
            },
            {
                "q": "Historians write 'the evidence suggests' because",
                "c": [
                    "the past can be uncertain",
                    "they're unsure of spelling",
                    "it sounds fancy",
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
    ["D2.His.1.6-8"],
    "Timelines with scale",
    "Order and spacing.",
    "Columbus sailed in 1492, Jamestown in 1607, independence in 1776. Space them out on a line to scale.",
    [
        "Events go in chronological order",
        "Equal distances mean equal time",
        "Gaps show how long between events",
        "Parallel timelines compare places",
    ],
    [
        "115 years between 1492 and 1607.",
        "169 years between 1607 and 1776.",
        "Parallel: events in Europe and the Americas side by side.",
    ],
    "Build a scaled timeline of ten US events and a parallel world timeline.",
    "Order and spacing both carry meaning.",
    "Make a scaled timeline of a decade in your family's life.",
    {
        "chronology": "the order of events in time",
        "scale": "consistent spacing for time",
        "parallel timeline": "timelines side by side for comparison",
    },
    ["Spacing shows how much time passed.", "Comparing places reveals connections."],
    "How many years between 1776 and 1865?",
    "89 years",
    "If you said 1,089, subtract the earlier year from the later one.",
    [
        ("Which came latest?", ["1969", "1865", "1776"], 0),
        (
            "On a scaled timeline, equal spaces mean",
            ["equal time", "equal importance", "nothing"],
            0,
        ),
        ("Years between 1607 and 1620", ["13", "23", "3"], 0),
    ],
)

les(
    1,
    2,
    ["D2.His.1.6-8"],
    "Periods and eras",
    "Naming chunks of time.",
    "Why do historians name periods like 'the colonial era' or 'Reconstruction'?",
    [
        "Periodization groups years with shared features",
        "Periods have turning points at their edges",
        "Different historians may draw lines differently",
        "Labels help but simplify",
    ],
    [
        "Colonial era: about 1607 to 1776.",
        "Reconstruction: 1865 to 1877.",
        "The Industrial Revolution started at different times in different places.",
    ],
    "Match events to eras and debate one boundary.",
    "Eras group years with shared features.",
    "Give your own life three eras and name them.",
    {
        "era": "a period with shared features",
        "periodization": "dividing history into periods",
        "boundary": "where one period ends",
    },
    ["Eras organize textbooks and courses.", "Debating boundaries builds thinking."],
    "Is 1863 in the colonial era or the Civil War era?",
    "The Civil War era",
    "If you said colonial, the colonies became states in 1776.",
    [
        (
            "Reconstruction followed",
            ["the Civil War", "the Revolution", "World War II"],
            0,
        ),
        ("Periods are separated by", ["turning points", "random dates", "alphabet"], 0),
        ("Era labels", ["simplify history", "are always exact", "never change"], 0),
    ],
)

les(
    1,
    3,
    ["D2.His.1.6-8", "D2.His.2.6-8"],
    "Context and anachronism",
    "Things in their time.",
    "A painting shows George Washington checking his phone. What's wrong?",
    [
        "Context: what was happening at the time",
        "Anachronism: something placed in the wrong time",
        "Judge past people by what they could know then, while still evaluating",
        "Ask: what did people know, have and believe then?",
    ],
    [
        "No phones in 1776.",
        "A 1900 letter mentioning the internet would be fake.",
        "Travel took weeks before railroads.",
    ],
    "Spot anachronisms in five passages and explain the context.",
    "Ask what was possible then.",
    "Write a short scene from 1850 with no anachronisms.",
    {
        "context": "the circumstances of a time and place",
        "anachronism": "something out of its time",
        "presentism": "judging the past only by today's standards",
    },
    ["Context prevents misreading the past.", "Anachronisms can expose fake sources."],
    "A source dated 1820 describes a train trip across the whole US. Problem?",
    "The transcontinental railroad wasn't finished until 1869",
    "If you saw no problem, check when the technology existed.",
    [
        (
            "An anachronism is",
            ["something in the wrong time", "a primary source", "a map"],
            0,
        ),
        (
            "Context means",
            ["the circumstances of the time", "the title", "the font"],
            0,
        ),
        (
            "A letter from 1700 using email is",
            ["an anachronism", "accurate", "a secondary source"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["D2.His.14.6-8"],
    "Multiple causes",
    "Big events have many roots.",
    "Why did the American Revolution happen? Is 'taxes' the whole answer?",
    [
        "Big events usually have several causes",
        "Causes can be political, economic, social or ideas",
        "Some causes matter more than others",
        "Historians weigh causes with evidence",
    ],
    [
        "Revolution: taxes, lack of representation, Enlightenment ideas, distance from Britain.",
        "Economic: trade restrictions.",
        "Ideas: natural rights.",
    ],
    "Cause web: sort causes of one event into categories and rank them.",
    "Many causes, some weightier.",
    "List three causes for a change in your school or town.",
    {
        "cause": "something that makes something happen",
        "economic": "about money and trade",
        "political": "about government and power",
    },
    [
        "Single-cause answers are usually wrong.",
        "Weighing causes is a core history skill.",
    ],
    "Name two different kinds of causes for the Revolution.",
    "Economic (taxes) and ideas (natural rights)",
    "If you named two taxes, both are economic; find a political or idea cause too.",
    [
        (
            "'No taxation without representation' is mainly",
            ["political", "geographic", "religious"],
            0,
        ),
        ("Historians usually find", ["several causes", "one cause", "no causes"], 0),
        ("To rank causes, historians use", ["evidence", "guesses", "the alphabet"], 0),
    ],
)

les(
    2,
    2,
    ["D2.His.14.6-8"],
    "Long-term and short-term causes",
    "Fuel and spark.",
    "A forest is dry for months. Then lightning strikes. What caused the fire?",
    [
        "Long-term causes build tension over years",
        "Short-term causes or triggers spark the event",
        "Both are needed",
        "Ask: why then?",
    ],
    [
        "Civil War long-term: slavery, sectional conflict.",
        "Short-term trigger: Lincoln's election and secession.",
        "WWI trigger: an assassination; long-term: alliances and militarism.",
    ],
    "Sort causes of three events into long- and short-term.",
    "Dry forest plus spark.",
    "Explain the long- and short-term causes of something in your life.",
    {
        "long-term cause": "a cause building over time",
        "trigger": "an immediate spark",
        "tension": "rising conflict",
    },
    ["It answers 'why then and not earlier?'", "Common on history tests."],
    "The assassination of Archduke Franz Ferdinand is a ___ cause of WWI.",
    "Short-term (trigger)",
    "If you said long-term, it happened right before the war began.",
    [
        ("A trigger is", ["a short-term cause", "a long-term cause", "an effect"], 0),
        ("Decades of growing conflict is", ["long-term", "short-term", "an effect"], 0),
        (
            "Both causes together explain",
            ["why an event happened when it did", "nothing", "only dates"],
            0,
        ),
    ],
)

les(
    2,
    3,
    ["D2.His.14.6-8", "D2.His.15.6-8"],
    "Effects and consequences",
    "What happened next, and for whom.",
    "The cotton gin made cleaning cotton faster. Was that all good?",
    [
        "Effects can be immediate or long-term",
        "Intended and unintended consequences",
        "Effects differ for different groups",
        "One effect can become a new cause",
    ],
    [
        "Cotton gin: more cotton, but slavery expanded.",
        "Railroads: faster trade; Native lands taken.",
        "Effect becomes cause: industrial growth leads to labour unions.",
    ],
    "Build effect chains and mark who benefited and who was harmed.",
    "Ask: what happened next, and for whom?",
    "Write one unintended consequence of a modern invention.",
    {
        "consequence": "a result",
        "unintended": "not planned",
        "chain": "a series of linked causes and effects",
    },
    [
        "History rarely has simple good or bad outcomes.",
        "Perspective matters for effects.",
    ],
    "Name an unintended consequence of the cotton gin.",
    "Slavery expanded because cotton became more profitable",
    "If you said 'more cotton', that was intended; look for the unplanned effect.",
    [
        (
            "An unintended consequence is",
            ["not planned", "always good", "the cause"],
            0,
        ),
        (
            "Effects can be different for",
            ["different groups", "nobody", "only leaders"],
            0,
        ),
        ("An effect can become", ["a new cause", "a date", "nothing"], 0),
    ],
)

les(
    3,
    1,
    ["D2.His.2.6-8"],
    "Change and continuity",
    "What changed and what stayed.",
    "Compare daily life in 1800 and 1900. What changed? What stayed?",
    [
        "Change: what became different",
        "Continuity: what stayed the same",
        "Both happen at once",
        "Ask how much and how fast",
    ],
    [
        "1800 to 1900: railroads, factories, cities grew.",
        "Continuity: most people still farmed until about 1920.",
        "Fast vs slow change.",
    ],
    "Fill a change-continuity chart for two time periods.",
    "Look for both.",
    "Ask an older relative what's changed and what's stayed the same since they were young.",
    {
        "change": "something that became different",
        "continuity": "something that stayed the same",
        "rate of change": "how fast things change",
    },
    ["History isn't only about change.", "Continuity explains lasting patterns."],
    "Name a continuity in American life from 1800 to 1900.",
    "For example: farming remained a common occupation",
    "If you named railroads, that's a change.",
    [
        ("Continuity means", ["staying the same", "changing", "ending"], 0),
        ("Rapid growth of cities is", ["a change", "a continuity"], 0),
        (
            "Historians study",
            ["both change and continuity", "only change", "only dates"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["D2.His.3.6-8"],
    "Significance",
    "Why does this event matter?",
    "Thousands of things happened in 1776. Why remember the Declaration?",
    [
        "Significance: how much an event mattered",
        "Ask: how many people were affected, how deeply, for how long?",
        "Does it help explain other events?",
        "Significance can be debated",
    ],
    [
        "Declaration: inspired later movements worldwide.",
        "A local flood: deep but brief effects.",
        "The printing press: long-lasting effects.",
    ],
    "Rank five events by significance and defend the ranking.",
    "Depth, breadth, duration, connections.",
    "Pick a family event and explain its significance.",
    {
        "significance": "importance in history",
        "breadth": "how many were affected",
        "duration": "how long effects lasted",
    },
    ["Historians choose what to study by significance.", "It sharpens argument."],
    "Why might the invention of the printing press be highly significant?",
    "It spread ideas widely for centuries",
    "If you said 'it's old', explain its effects on people and time.",
    [
        (
            "Significance considers",
            ["how many and how long", "the date only", "the colour"],
            0,
        ),
        ("Can historians disagree on significance?", ["Yes", "No"], 0),
        (
            "An event with lasting effects is",
            ["more significant", "less significant", "not history"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["D2.His.2.6-8", "D2.His.3.6-8"],
    "Turning points",
    "Before and after.",
    "Was the Battle of Saratoga a turning point? Let's test it.",
    [
        "A turning point marks major change",
        "Compare before and after",
        "Ask: would history be different without it?",
        "Defend with evidence",
    ],
    [
        "Saratoga: France joined the American side.",
        "Emancipation Proclamation: war aims changed.",
        "Moon landing: space race shifted.",
    ],
    "Debate whether three events are turning points.",
    "Before and after must differ.",
    "Identify a turning point in your own life.",
    {
        "turning point": "an event after which things changed significantly",
        "alliance": "an agreement to help each other",
        "test": "check with evidence",
    },
    [
        "Turning points structure history narratives.",
        "Testing them builds argument skills.",
    ],
    "Why is Saratoga called a turning point?",
    "After it, France openly allied with the Americans",
    "If you said it ended the war, the war continued; the alliance was the change.",
    [
        (
            "A turning point shows",
            ["major change after", "no change", "only a date"],
            0,
        ),
        (
            "To test a turning point, compare",
            ["before and after", "two maps", "two names"],
            0,
        ),
        ("Turning points need", ["evidence", "opinion only", "nothing"], 0),
    ],
)

les(
    4,
    1,
    ["D2.His.10.6-8", "D2.His.11.6-8"],
    "Sourcing",
    "Who, when, why.",
    "Before reading a word of the document, read the source line.",
    [
        "Who made it? What was their position?",
        "When was it made? How close to events?",
        "Why was it made? For whom?",
        "Predict what it will say and how reliable it might be",
    ],
    [
        "Letter by a soldier to his mother, 1863.",
        "Speech by a politician running for office.",
        "Memoir written 40 years later.",
    ],
    "Source five documents before reading them.",
    "Read the source line first.",
    "Source a news article: who, when, why.",
    {
        "sourcing": "considering a document's author, date and purpose",
        "purpose": "why something was made",
        "audience": "who it was made for",
    },
    ["Sourcing is the first move of every historian.", "It helps judge reliability."],
    "A memoir written 50 years after a battle. One reliability concern?",
    "Memories may fade or change over time",
    "If you said it's fully reliable because the author was there, consider the time gap.",
    [
        (
            "First step in sourcing",
            ["read the author and date", "read the last line", "count words"],
            0,
        ),
        (
            "A campaign speech's purpose is often to",
            ["persuade", "teach maths", "entertain only"],
            0,
        ),
        (
            "A source written closer to the event is often",
            ["more direct", "always false", "a textbook"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["D2.His.10.6-8"],
    "Primary and secondary sources in depth",
    "Different strengths.",
    "Is a textbook less useful than a letter from 1863?",
    [
        "Primary: created at the time by participants or witnesses",
        "Secondary: later analysis using primaries",
        "Primaries give voices; secondaries give context",
        "Both can be biased",
    ],
    [
        "Primary: Frederick Douglass's speech.",
        "Secondary: a historian's book on abolition.",
        "A photo can be primary but staged.",
    ],
    "Classify sources and list a strength and weakness for each.",
    "Both have uses and limits.",
    "Find one primary and one secondary source on the same event.",
    {
        "primary source": "created at the time",
        "secondary source": "created later to explain",
        "historian": "a person who studies the past",
    },
    ["Choosing sources is a research skill.", "It prepares for DBQs."],
    "A 2015 documentary about the Civil War is",
    "Secondary",
    "If you said primary, it was made long after the war.",
    [
        ("A soldier's letter is", ["primary", "secondary"], 0),
        (
            "Secondary sources give",
            ["analysis and context", "only raw voices", "nothing"],
            0,
        ),
        ("Primary sources can be", ["biased", "never biased", "always secondary"], 0),
    ],
)

les(
    4,
    3,
    ["D2.His.12.6-8"],
    "Asking questions of sources",
    "Interrogate the document.",
    "What questions should we ask before we trust this source?",
    [
        "What does it say? What does it leave out?",
        "What did the author want the audience to think?",
        "What can it tell us, and what can't it?",
        "What else would we need to know?",
    ],
    [
        "A plantation owner's diary: tells us his view, not enslaved people's.",
        "A government report: official view.",
        "A protest poster: what protesters wanted.",
    ],
    "Write five questions for each of two sources.",
    "Question everything; then use it wisely.",
    "Write three questions about a family photo.",
    {
        "silence": "what a source leaves out",
        "reliability": "how trustworthy",
        "interrogate": "question closely",
    },
    [
        "Sources answer some questions, not all.",
        "Good questions lead to better research.",
    ],
    "What can't a factory owner's report on worker conditions tell us?",
    "How the workers themselves experienced conditions",
    "If you said nothing, consider whose voices are missing.",
    [
        (
            "A source's 'silences' are",
            ["what it leaves out", "its loud parts", "its date"],
            0,
        ),
        (
            "Every source can tell us",
            ["something, but not everything", "everything", "nothing"],
            0,
        ),
        ("To fill gaps, use", ["other sources", "guesses", "nothing"], 0),
    ],
)

les(
    5,
    1,
    ["D2.His.11.6-8"],
    "Close reading",
    "Every word counts.",
    "Why did the author call them 'rebels' instead of 'patriots'?",
    [
        "Read slowly and more than once",
        "Notice word choice and tone",
        "Identify claims and evidence",
        "Note what is emphasized or minimized",
    ],
    [
        "'Massacre' vs 'incident' for the Boston event.",
        "Exclamation points show emotion.",
        "Repeated words show emphasis.",
    ],
    "Annotate two short documents for word choice and claims.",
    "Words reveal views.",
    "Find loaded words in a news headline.",
    {
        "close reading": "careful reading for meaning and choices",
        "tone": "the author's attitude",
        "loaded word": "a word with strong feelings",
    },
    [
        "Word choice reveals perspective.",
        "Close reading is tested in history and English.",
    ],
    "Calling the 1770 event 'the Boston Massacre' suggests the author felt",
    "The killings were cruel and unjust",
    "If you said neutral, 'massacre' is a strong, emotional word.",
    [
        ("Close reading focuses on", ["word choice", "page count", "the cover"], 0),
        (
            "'Freedom fighters' vs 'rebels' shows",
            ["perspective", "a date", "nothing"],
            0,
        ),
        ("Tone is", ["the author's attitude", "the title", "the source"], 0),
    ],
)

les(
    5,
    2,
    ["D2.His.4.6-8"],
    "Contextualizing",
    "Place the source in its world.",
    "This 1850 speech makes more sense once we know what was happening that year.",
    [
        "What was happening when and where it was made?",
        "What did people believe then?",
        "How does context change the meaning?",
        "Use background knowledge plus the source",
    ],
    [
        "1850: Fugitive Slave Act makes a speech's anger clear.",
        "1930s photos: the Great Depression.",
        "A 1942 poster: World War II.",
    ],
    "Write a context paragraph for three sources.",
    "Know the world around the source.",
    "Research what was happening the year one of your grandparents was born.",
    {
        "contextualize": "place in its time and place",
        "background knowledge": "what you know before reading",
        "circumstance": "a condition at a time",
    },
    ["Context explains why people said what they did.", "It prevents misreading."],
    "Why does knowing about the Great Depression help read a 1933 photo of a bread line?",
    "It explains why so many people needed food",
    "If you said it doesn't matter, the photo's meaning depends on the economic crisis.",
    [
        (
            "Contextualizing asks",
            ["what was happening then", "how long the source is", "who owns it now"],
            0,
        ),
        ("Context can change", ["a source's meaning", "the date", "nothing"], 0),
        ("A WWII poster's context is", ["the war", "the Revolution", "today"], 0),
    ],
)

les(
    5,
    3,
    ["D2.His.6.6-8"],
    "Reading historical images",
    "Photos, paintings and cartoons.",
    "Is a photograph always the truth?",
    [
        "Observe: list people, objects and actions",
        "Source: who made it, when, why",
        "Photos can be staged or cropped",
        "Cartoons use symbols and exaggeration to make a point",
    ],
    [
        "Staged Civil War battlefield photos.",
        "'Join, or Die' snake cartoon: unity.",
        "Paintings like Washington crossing the Delaware are dramatized.",
    ],
    "Analyze a photo, a painting and a cartoon with an image guide.",
    "Observe, source, question.",
    "Analyze a modern political cartoon.",
    {
        "political cartoon": "a drawing making a political point",
        "symbol": "an image standing for an idea",
        "staged": "arranged on purpose",
    },
    ["Images persuade powerfully.", "Visual literacy matters online."],
    "What does the cut snake in 'Join, or Die' stand for?",
    "The colonies needing to unite",
    "If you said a real snake problem, look for the symbol.",
    [
        (
            "Political cartoons use",
            ["symbols and exaggeration", "exact facts only", "no images"],
            0,
        ),
        ("Photos can be", ["staged", "never changed", "always complete"], 0),
        (
            "First step with an image",
            ["observe details", "guess the ending", "skip it"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["D2.His.17.6-8"],
    "Corroborating sources",
    "Do they agree?",
    "Two accounts of the Battle of Lexington disagree about who fired first. Now what?",
    [
        "Compare what each source says",
        "Note agreements and disagreements",
        "Consider each source's perspective and reliability",
        "Look for a third source",
    ],
    [
        "British and colonial accounts of Lexington differ.",
        "Both agree shots were fired and men died.",
        "Points of agreement are more likely true.",
    ],
    "Corroborate three accounts of one event in a chart.",
    "Agreement strengthens claims.",
    "Compare two news stories about the same event.",
    {
        "corroborate": "check if sources agree",
        "account": "a description of events",
        "reliability": "trustworthiness",
    },
    ["One source is never enough.", "Corroboration is how history is verified."],
    "Two sources disagree on a detail but agree on the main event. What can you conclude?",
    "The main event likely happened; the detail is uncertain",
    "If you said neither can be trusted, agreement on the main event is strong evidence.",
    [
        (
            "Corroboration means",
            ["comparing sources", "trusting one source", "copying"],
            0,
        ),
        (
            "Points where sources agree are",
            ["more likely true", "less likely true", "irrelevant"],
            0,
        ),
        (
            "If two sources disagree, find",
            ["another source", "nothing", "the shorter one"],
            0,
        ),
    ],
)

les(
    6,
    2,
    ["D2.His.4.6-8", "D2.His.5.6-8"],
    "Comparing perspectives",
    "Same event, different views.",
    "How might a Cherokee family and a Georgia settler describe the 1830s differently?",
    [
        "People experience events differently",
        "Perspective comes from role, culture and interests",
        "Include voices often left out",
        "Fuller history uses many perspectives",
    ],
    [
        "Trail of Tears: Cherokee accounts vs government reports.",
        "Factory owners vs workers on industrialization.",
        "Women's letters from the frontier.",
    ],
    "Compare two perspectives on one event in a T-chart.",
    "Whose story is this?",
    "Retell an event from two family members' perspectives.",
    {
        "perspective": "a point of view",
        "marginalized": "left out or pushed aside",
        "voice": "a person's account",
    },
    ["Many voices give a fuller picture.", "Empathy and analysis together."],
    "Why would a government report on removal differ from a Cherokee letter?",
    "They had different roles, interests and experiences",
    "If you said one is lying, perspectives can differ without lies; consider their positions.",
    [
        (
            "Perspective comes from",
            ["role and experience", "font size", "the date only"],
            0,
        ),
        ("Fuller history includes", ["many voices", "one voice", "no voices"], 0),
        (
            "Accounts of the same event can",
            ["differ", "never differ", "be identical always"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["D2.His.17.6-8"],
    "Weighing conflicting evidence",
    "Which account is more trustworthy?",
    "Two sources disagree. How do we decide which to lean on?",
    [
        "Consider closeness to the event",
        "Consider purpose and audience",
        "Consider corroboration by others",
        "Explain your reasoning, not just your choice",
    ],
    [
        "An eyewitness letter vs a later rumour.",
        "A private diary vs a public speech.",
        "A source confirmed by three others.",
    ],
    "Rank conflicting sources and justify the ranking.",
    "Weigh, don't just pick.",
    "Explain which of two conflicting sources you'd trust more and why.",
    {
        "weigh": "judge relative value",
        "eyewitness": "someone who saw an event",
        "rumour": "an unconfirmed story",
    },
    ["History requires judgment.", "It builds research skills."],
    "Why might a private diary be more candid than a public speech?",
    "The writer didn't expect an audience to judge them",
    "If you said speeches are always more honest, consider who the speaker wanted to convince.",
    [
        (
            "A source closer to the event is often",
            ["more direct", "always wrong", "secondary"],
            0,
        ),
        ("Sources confirmed by others are", ["stronger", "weaker", "useless"], 0),
        (
            "When weighing sources, explain your",
            ["reasoning", "favourite colour", "nothing"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["D2.His.6.6-8"],
    "Recognizing bias",
    "One-sided and why.",
    "This 1898 newspaper headline screams for war. Why?",
    [
        "Bias is a one-sided view",
        "Clues: loaded words, missing sides, exaggeration",
        "Biased sources still tell us about their authors",
        "Everyone has a perspective; bias is a matter of degree",
    ],
    [
        "Yellow journalism before the Spanish-American War.",
        "Propaganda posters in wartime.",
        "A company's history of its own founder.",
    ],
    "Rate bias in five sources and list clues.",
    "Biased sources are still evidence about their makers.",
    "Find biased language in an ad or opinion piece.",
    {
        "bias": "a one-sided view",
        "propaganda": "information spread to persuade, often misleading",
        "yellow journalism": "sensational news to sell papers",
    },
    ["Bias detection protects readers.", "It's used in every history class."],
    "Is a biased source useless to historians?",
    "No; it shows what its author or group believed",
    "If you said yes, biased sources reveal views and motives.",
    [
        ("A clue of bias is", ["loaded words", "a date", "page numbers"], 0),
        ("Propaganda aims to", ["persuade", "inform neutrally", "entertain only"], 0),
        (
            "Biased sources can show",
            ["what their authors believed", "nothing", "only facts"],
            0,
        ),
    ],
)

les(
    7,
    2,
    ["D2.Geo.2.6-8", "D2.His.12.6-8"],
    "Maps as historical sources",
    "Maps tell stories too.",
    "Two maps of the same land in 1750 show different borders. Why?",
    [
        "Maps show what mapmakers knew and claimed",
        "Look at the date, maker and purpose",
        "Borders on maps can be claims, not reality",
        "Compare maps over time to see change",
    ],
    [
        "French and British maps claim the same Ohio Valley.",
        "1850 vs 1860 maps show territories becoming states.",
        "Native lands missing from colonial maps.",
    ],
    "Compare historical maps and explain differences.",
    "Who drew it, and what were they claiming?",
    "Find an old map of your area and compare with today.",
    {
        "cartographer": "a mapmaker",
        "territory": "land claimed or governed",
        "claim": "an assertion of ownership",
    },
    ["Maps reveal power and knowledge.", "Geography and history connect."],
    "Why might a 1750 British map show the Ohio Valley as British?",
    "Britain was claiming it",
    "If you said it was settled by Britain, maps can show claims, not reality.",
    [
        (
            "Historical maps show",
            ["what mapmakers knew and claimed", "perfect reality", "nothing"],
            0,
        ),
        ("Comparing maps over time shows", ["change", "nothing", "only colour"], 0),
        ("A cartographer is", ["a mapmaker", "a soldier", "a teacher"], 0),
    ],
)

les(
    7,
    3,
    ["D2.His.12.6-8", "6.SP.4"],
    "Data as historical sources",
    "Numbers tell stories.",
    "Census data from 1790 to 1860. What happened to the population of cities?",
    [
        "Census and data tables are primary sources",
        "Look for trends and changes",
        "Ask who collected the data and how",
        "Data can leave people out",
    ],
    [
        "Urban population grew rapidly 1820-1860.",
        "Early censuses counted enslaved people as three-fifths.",
        "Immigration numbers rose in the 1840s.",
    ],
    "Analyze a census table and graph a trend.",
    "Numbers need sourcing too.",
    "Find your town's population in two different years.",
    {
        "census": "an official count of people",
        "trend": "a general direction in data",
        "statistic": "a number from data",
    },
    ["Data reveals large-scale change.", "It links history to math."],
    "City population: 1820, 50,000; 1860, 250,000. Change?",
    "It grew five times (an increase of 200,000)",
    "If you said it doubled, divide 250,000 by 50,000.",
    [
        ("A census is", ["an official count of people", "a map", "a speech"], 0),
        (
            "Data sources should be",
            ["sourced like documents", "trusted blindly", "ignored"],
            0,
        ),
        (
            "A rising line on a population graph shows",
            ["growth", "decline", "no change"],
            0,
        ),
    ],
)

les(
    8,
    1,
    ["D2.His.16.6-8"],
    "Historical claims",
    "Arguable, supported, qualified.",
    "'The Civil War happened' isn't a claim. 'Slavery was the central cause of the Civil War' is.",
    [
        "A historical claim is arguable",
        "It's supported by evidence from sources",
        "It may be qualified: mostly, primarily",
        "It answers a historical question",
    ],
    [
        "Claim: The cotton gin increased slavery's spread.",
        "Qualified: Economic factors were the primary cause.",
        "Not a claim: The war began in 1861.",
    ],
    "Write claims for three historical questions.",
    "Arguable, specific and supportable.",
    "Write a claim answering 'Why did people move west?'",
    {
        "historical claim": "an arguable statement about the past",
        "qualify": "limit a claim with words like 'mostly'",
        "historical question": "an open question about the past",
    },
    ["Claims organize historical writing.", "It connects to E5 and SS4."],
    "Turn into a claim: 'Railroads were built in the 1800s.'",
    "For example: 'Railroads did more than any other invention to unite the US economy in the 1800s.'",
    "If you kept the fact, make it arguable.",
    [
        (
            "Which is a historical claim?",
            [
                "The Erie Canal was the main reason New York City grew.",
                "The Erie Canal opened in 1825.",
                "Canals hold water.",
            ],
            0,
        ),
        (
            "Qualifying words include",
            ["mostly, primarily", "always, never", "the, a"],
            0,
        ),
        (
            "Claims are supported by",
            ["evidence from sources", "feelings", "nothing"],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["D2.His.16.6-8", "D4.1.6-8"],
    "Writing a historical argument",
    "Claim, evidence, analysis.",
    "Let's build a paragraph like a historian.",
    [
        "State the claim",
        "Introduce and cite evidence from sources",
        "Analyze: explain how evidence supports the claim",
        "Address another view if possible",
    ],
    [
        "Claim, then a quote from a 1860 speech, then analysis.",
        "Cite: (Douglass, 1852).",
        "Counter: some historians stress economic causes.",
    ],
    "Write a DBQ-style paragraph from three documents.",
    "Claim, evidence, analysis.",
    "Write one historical argument paragraph at home.",
    {
        "DBQ": "document-based question",
        "analysis": "explaining how evidence supports a claim",
        "cite": "name the source",
    },
    ["DBQs appear in middle and high school.", "It ties together the module."],
    "After quoting a document, what comes next?",
    "Analysis explaining how it supports the claim",
    "If you added another quote, explain the first before moving on.",
    [
        ("A DBQ uses", ["documents", "only memory", "maps only"], 0),
        (
            "Analysis explains",
            ["how evidence supports the claim", "the date", "the author's age"],
            0,
        ),
        (
            "A strong paragraph starts with",
            ["a claim", "a quote", "a question only"],
            0,
        ),
    ],
)

les(
    8,
    3,
    ["D4.2.6-8", "D4.3.6-8"],
    "Presenting and handing back",
    "Share your history.",
    "Present your historical argument to the group, with sources.",
    [
        "Open with the question and claim",
        "Show two or three key sources",
        "Explain your reasoning and limits",
        "Take questions",
    ],
    [
        "Slide with a primary source image.",
        "Explaining a conflicting source.",
        "Stating what evidence is missing.",
    ],
    "Short presentations with peer feedback on sourcing and reasoning.",
    "Question, claim, sources, reasoning.",
    "Present your argument to someone at home.",
    {
        "presentation": "sharing with an audience",
        "limitation": "what evidence can't show",
        "feedback": "responses that help improve",
    },
    [
        "Sharing history is part of civic life.",
        "This hands you back ready for grade-level social studies.",
    ],
    "Why mention what your evidence can't show?",
    "It shows honest, careful reasoning",
    "If you said it weakens your argument, acknowledging limits builds trust.",
    [
        (
            "A presentation should open with",
            ["the question and claim", "the Works Cited", "a random fact"],
            0,
        ),
        ("Acknowledging limits shows", ["honesty", "weakness only", "nothing"], 0),
        ("Answer questions with", ["evidence", "guesses", "silence"], 0),
    ],
)
