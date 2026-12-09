# E2. Fluency (grades 2-6). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "E2",
    "subject": "ela",
    "grades": "2-6",
    "band": 1,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 30,
    "weekPlan": [
        "What fluent reading sounds like; taking a baseline words-correct-per-minute",
        "Accuracy: phrase-level decoding, high-frequency words and self-correction",
        "Rate: repeated reading, timed rereads and graphing progress",
        "Phrasing: reading in meaningful chunks and using punctuation",
        "Expression: voice, emphasis and dialogue",
        "Fluency with informational text: headings, numbers and new terms",
        "Reader's theater and poetry for performance",
        "Putting it together: cold reads, a final timing and setting next goals",
    ],
    "olderReaders": "Grades 5 and 6 use passages at or slightly below their instructional level (news briefs, sports write-ups, science explainers) and set targets from the grade-level fluency norms rather than the grade 2 to 3 ones.",
    "preCheck": [
        {
            "q": "Teacher times a one-minute cold read. Did the learner read at least 90% of words correctly?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w2s1",
        },
        {
            "q": "Did the learner reach the grade's spring words-correct-per-minute target on the cold read?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w3s1",
        },
        {
            "q": "Did the learner pause at periods and commas on the cold read?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w4s2",
        },
        {
            "q": "Did the learner read in phrases rather than word by word?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w4s1",
        },
        {
            "q": "Did the learner's voice change for questions and dialogue?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w5s1",
        },
        {
            "q": "On a short informational passage, did the learner read numbers and headings smoothly?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e2-w6s1",
        },
    ],
    "preCheckRule": "Run a one-minute cold read of a grade-level passage, then answer each item from what you heard. A learner starts at the first lesson whose item was answered No. A learner with all Yes skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "What does WCPM stand for?",
                "c": [
                    "words correct per minute",
                    "words copied per minute",
                    "writing checks per month",
                ],
                "a": 0,
            },
            {
                "q": "Fluent reading is",
                "c": [
                    "accurate, at a good pace, with expression",
                    "as fast as possible",
                    "slow and careful on every word",
                ],
                "a": 0,
            },
            {
                "q": "What should you do at a period?",
                "c": ["Stop briefly", "Keep going without a break", "Raise your voice"],
                "a": 0,
            },
            {
                "q": "A question mark tells your voice to",
                "c": ["go up at the end", "go down and stop", "whisper"],
                "a": 0,
            },
            {
                "q": "Which is read in good phrases?",
                "c": [
                    "The big dog / ran across / the yard.",
                    "The / big / dog / ran / across",
                    "The big / dog ran across the / yard.",
                ],
                "a": 0,
            },
            {
                "q": "When you misread a word and it doesn't make sense, you should",
                "c": ["go back and fix it", "skip it", "read faster"],
                "a": 0,
            },
            {
                "q": "Repeated reading means",
                "c": [
                    "reading the same passage several times",
                    "reading many books once",
                    "reading only in your head",
                ],
                "a": 0,
            },
            {
                "q": "Words in italics or bold usually get",
                "c": ["extra emphasis", "skipped", "a whisper"],
                "a": 0,
            },
            {
                "q": "How should you read 1,250?",
                "c": [
                    "one thousand two hundred fifty",
                    "one two five zero",
                    "twelve fifty only",
                ],
                "a": 0,
            },
            {
                "q": "Quotation marks show",
                "c": [
                    "someone speaking",
                    "a title of a book",
                    "the end of a paragraph",
                ],
                "a": 0,
            },
            {
                "q": "An exclamation point tells your voice to show",
                "c": ["strong feeling", "a question", "nothing"],
                "a": 0,
            },
            {
                "q": "Why do readers graph their timings?",
                "c": ["to see progress", "to make it harder", "to skip passages"],
                "a": 0,
            },
            {
                "q": "A cold read is",
                "c": ["a first read of a new passage", "reading outside", "a reread"],
                "a": 0,
            },
            {
                "q": "Reading too fast can hurt",
                "c": ["understanding", "your eyes", "spelling"],
                "a": 0,
            },
            {
                "q": "Reader's theater helps practise",
                "c": ["expression", "multiplication", "handwriting"],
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
    ["RF.2.4", "RF.3.4"],
    "What fluent reading sounds like",
    "Accurate, smooth and with feeling.",
    "Listen to me read this sentence two ways. Which one sounds like talking?",
    [
        "Fluent readers read the right words",
        "They read at a comfortable, steady pace",
        "They sound like they are talking",
        "Fluency frees your brain to understand",
    ],
    [
        "Robot reading: 'The. cat. sat. on. the. mat.'",
        "Fluent: 'The cat sat on the mat.'",
        "Too fast: words blur and meaning is lost.",
    ],
    "Partners listen to three recordings and rate each for accuracy, pace and expression.",
    "Read it the way you'd say it.",
    "Read a page aloud to a family member like a storyteller.",
    {
        "fluency": "reading accurately, at a good pace, with expression",
        "accuracy": "reading the right words",
        "expression": "reading with feeling",
    },
    ["Fluent readers understand more.", "It makes reading less tiring."],
    "Which matters more: reading fast or reading so it makes sense?",
    "Reading so it makes sense",
    "If you said fast, speed only helps when the words are right and the meaning comes through.",
    [
        ("Fluent reading sounds like", ["talking", "a robot", "a race"], 0),
        (
            "Which is part of fluency?",
            ["expression", "neat handwriting", "spelling tests"],
            0,
        ),
        (
            "Why does fluency matter?",
            [
                "It helps you understand",
                "It makes books shorter",
                "It's only for tests",
            ],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["RF.3.4"],
    "Taking a baseline",
    "A one-minute read shows where we start.",
    "Today we find your starting line. It's not a test you pass or fail.",
    [
        "Read a new passage for one minute",
        "The listener marks any errors",
        "Words read minus errors = WCPM",
        "We'll compare to this every week",
    ],
    [
        "Read 98 words with 4 errors: 94 WCPM.",
        "A skipped word counts as an error.",
        "A self-corrected word is not an error.",
    ],
    "Each learner takes a one-minute cold read and records WCPM on a graph.",
    "Your baseline is your starting line.",
    "Practise counting words in a short paragraph at home.",
    {
        "WCPM": "words correct per minute",
        "baseline": "a first measure to compare against",
        "cold read": "a first reading of new text",
    },
    [
        "You can only see growth if you know where you started.",
        "A graph keeps you motivated.",
    ],
    "A reader read 110 words with 6 errors. WCPM?",
    "104",
    "If you said 116, errors come off the total, not on.",
    [
        ("75 words, 3 errors =", ["72", "78", "75"], 0),
        ("Does a self-correction count as an error?", ["Yes", "No"], 1),
        (
            "A cold read is",
            ["the first read of a passage", "a reread", "reading in the cold"],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["RF.3.4"],
    "Setting a fluency goal",
    "Small steps, every week.",
    "If you add 2 words a week, how many more words in 8 weeks?",
    [
        "Look at your baseline",
        "Set a goal of 1 to 3 more WCPM each week",
        "Write your goal on your graph",
        "Accuracy comes before speed",
    ],
    [
        "Baseline 60, goal +2 a week: 76 by week 8.",
        "Accuracy goal: 95% or better.",
        "Expression goal: change voice for dialogue.",
    ],
    "Learners set a rate goal and an accuracy goal and draw a goal line.",
    "Aim a little higher each week.",
    "Tell a grown-up your goal and why you chose it.",
    {
        "goal": "what you are aiming for",
        "goal line": "a line on a graph showing the target",
        "percent accuracy": "correct words out of all words, as a percent",
    },
    ["Goals make practice purposeful.", "Small wins add up."],
    "Baseline 80, goal +2 a week for 5 weeks. Target?",
    "90",
    "If you said 82, multiply: 2 words for each of 5 weeks is 10.",
    [
        ("Which comes first?", ["accuracy", "speed"], 0),
        ("A good weekly gain is about", ["1 to 3 words", "50 words", "0 words"], 0),
        (
            "A goal line shows",
            ["where you're aiming", "your errors", "the book title"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["RF.2.3", "RF.3.4c"],
    "Reading every word right",
    "Look all the way through each word.",
    "Did I say 'house' or 'horse'? One letter changes everything.",
    [
        "Look at every letter, left to right",
        "Use your phonics for tricky parts",
        "Don't guess from the first letter",
        "Check: does it look right and make sense?",
    ],
    ["'house' vs 'horse'", "'through' vs 'though'", "'quiet' vs 'quite'"],
    "Word-pair drills, then a passage with tricky look-alikes.",
    "Look right, sound right, make sense.",
    "Find five look-alike word pairs in a book.",
    {
        "look-alike words": "words that look similar",
        "decode": "sound out a word",
        "guess": "say a word without checking it",
    },
    ["Small misreads change meaning.", "Accuracy is the base of fluency."],
    "Read: 'She was quiet, not quite ready.'",
    "quiet (kwy-et), then quite (kwite)",
    "If you mixed them up, look at the ending: -et is quiet; -te is quite.",
    [
        ("Which word means 'not loud'?", ["quiet", "quite", "quit"], 0),
        (
            "Good readers",
            ["look at every letter", "guess from the first letter", "skip long words"],
            0,
        ),
        (
            "'though' and 'through' are",
            ["look-alike words", "the same word", "rhymes"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["RF.2.3f", "RF.3.3d"],
    "High-frequency words",
    "Words you should know in a blink.",
    "Some words show up on every page. Let's make them instant.",
    [
        "Common words like 'because', 'their', 'would'",
        "Many don't follow regular patterns",
        "Read them in a blink, not sounded out",
        "Practise in phrases, not just alone",
    ],
    [
        "Phrase: 'because they were'",
        "Phrase: 'would have been'",
        "Phrase: 'there was a'",
    ],
    "Phrase card race: read twenty common phrases, retiming twice.",
    "Common words, read in a blink.",
    "Practise ten phrase cards each night.",
    {
        "high-frequency word": "a word that appears very often",
        "sight word": "a word read instantly",
        "phrase": "a small group of words",
    },
    ["About half of most texts is common words.", "Knowing them frees attention."],
    "Read this phrase quickly: 'could have been'",
    "could-have-been, smoothly",
    "If you read 'could of been', look again: it's 'have'.",
    [
        ("Which is a high-frequency word?", ["because", "hippopotamus", "volcano"], 0),
        ("Best way to practise them?", ["in phrases", "only once", "never aloud"], 0),
        ("'their' means", ["belonging to them", "in that place", "they are"], 0),
    ],
)

les(
    2,
    3,
    ["RF.3.4c", "RF.4.4c"],
    "Self-correcting",
    "Notice, go back, fix it.",
    "I read 'The dog bark at the mailman.' Hmm, does that sound right?",
    [
        "Listen to yourself as you read",
        "If it doesn't sound right or make sense, stop",
        "Go back and reread",
        "Fixing errors is what good readers do",
    ],
    [
        "'bark' becomes 'barked'.",
        "'house' becomes 'horse' when the story is about a farm.",
        "Rereading a sentence after a fix.",
    ],
    "Partners read and signal 'check' when a sentence doesn't make sense.",
    "If it doesn't make sense, fix it.",
    "Notice one self-correction you make tonight and tell someone.",
    {
        "self-correct": "fix your own reading mistake",
        "reread": "read again",
        "monitor": "keep checking your understanding",
    },
    [
        "Errors are normal; fixing them is a skill.",
        "Self-correcting builds understanding.",
    ],
    "Read: 'I put my coat on because it was hot.' What's wrong?",
    "It doesn't make sense; check the word 'hot'",
    "If you didn't notice, ask: would you wear a coat because it's hot?",
    [
        (
            "What should you do if a sentence doesn't make sense?",
            ["reread", "keep going", "close the book"],
            0,
        ),
        ("Is a self-correction an error in WCPM?", ["Yes", "No"], 1),
        (
            "Good readers",
            ["notice their mistakes", "never make mistakes", "skip mistakes"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["RF.3.4b", "RF.4.4b"],
    "Repeated reading",
    "Practice makes smooth.",
    "Read this passage once. Now read it three more times. What changed?",
    [
        "Read the same passage 3 or 4 times",
        "Each read gets smoother",
        "Listen for tricky spots and fix them",
        "Then try a new passage",
    ],
    [
        "Read 1: 70 WCPM. Read 3: 92 WCPM.",
        "Practise the hard sentence alone, then put it back.",
        "Last read: focus on expression.",
    ],
    "Each learner rereads a passage four times and records each WCPM.",
    "Smoother every time.",
    "Reread a favourite page three times for a grown-up.",
    {
        "repeated reading": "reading a passage several times",
        "smooth": "without stops or stumbles",
        "practice passage": "a passage chosen for rereading",
    },
    ["Rereading builds speed and confidence.", "Gains carry over to new texts."],
    "Why reread the same passage?",
    "To build speed, accuracy and expression",
    "If you said 'to memorize it', the goal is smoother reading that carries to new texts.",
    [
        ("How many times is good for repeated reading?", ["3 or 4", "once", "20"], 0),
        (
            "What usually happens to WCPM on rereads?",
            ["goes up", "goes down", "stays the same"],
            0,
        ),
        ("Focus of the last read?", ["expression", "speed only", "skipping"], 0),
    ],
)

les(
    3,
    2,
    ["RF.3.4b"],
    "Timed rereads and graphs",
    "Watch your line climb.",
    "Let's time your third read and add a dot to your graph.",
    [
        "Time one minute",
        "Count words and errors",
        "Plot WCPM on your graph",
        "Compare to your goal line",
    ],
    [
        "Week 1 dot at 60; goal line rising to 76.",
        "Dots above the line: raise the goal.",
        "Dots below: practise more phrases.",
    ],
    "Learners time and graph a reread with a partner.",
    "The graph tells your story.",
    "Show your graph to a grown-up and explain it.",
    {
        "graph": "a picture of data",
        "data point": "one dot on a graph",
        "trend": "the direction the dots go",
    },
    ["Seeing progress keeps you going.", "Graphs help adjust goals."],
    "Your dots are above the goal line three weeks in a row. What now?",
    "Raise your goal",
    "If you said 'stop practising', keep going and set a new target.",
    [
        (
            "What goes on a fluency graph?",
            ["WCPM", "spelling words", "page numbers"],
            0,
        ),
        (
            "Dots below the goal line mean",
            ["more practice", "you're done", "change books"],
            0,
        ),
        ("A rising trend means", ["improvement", "slowing down", "no change"], 0),
    ],
)

les(
    3,
    3,
    ["RF.4.4b", "RF.5.4b"],
    "Pace for understanding",
    "Not too fast, not too slow.",
    "I'll read like a race car. Can you tell me what happened?",
    [
        "Read at the speed you talk",
        "Slow down for hard parts",
        "Speed up a bit for easy parts",
        "Check: can you retell it?",
    ],
    [
        "Too fast: can't retell.",
        "Too slow: lose the thread.",
        "Just right: smooth and you remember.",
    ],
    "Read a passage at three speeds and retell after each.",
    "Talking speed is the target.",
    "Read a page and retell it in three sentences.",
    {
        "pace": "how fast you read",
        "retell": "say what happened in your own words",
        "adjust": "change to fit the text",
    },
    ["Fluency serves understanding.", "Good readers change pace on purpose."],
    "You hit a hard science word. What should you do to your pace?",
    "Slow down",
    "If you said speed up, slowing down helps you get the word and its meaning.",
    [
        (
            "Best reading pace is about",
            ["talking speed", "as fast as possible", "one word a second"],
            0,
        ),
        (
            "Reading too fast can make you",
            ["miss the meaning", "understand more", "read louder"],
            0,
        ),
        (
            "How can you check your pace?",
            ["retell the passage", "count pages", "look at pictures"],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["RF.3.4b", "RF.4.4b"],
    "Reading in phrases",
    "Group words that go together.",
    "Read with me: 'The little girl / in the red coat / waved.'",
    [
        "Words that belong together are read together",
        "Phrases often follow who, did what, where, when",
        "Slashes can mark phrases while practising",
        "Phrased reading sounds like speech",
    ],
    [
        "After school / we walked / to the park.",
        "The tallest tree / in the forest / fell down.",
        "Not: The tallest / tree in / the forest.",
    ],
    "Mark phrase slashes in a passage, then read it smoothly.",
    "Read in chunks that carry meaning.",
    "Mark phrases in three sentences from a book.",
    {
        "phrase": "a group of words that go together",
        "chunk": "a small meaningful group",
        "scoop": "sweep under words that go together",
    },
    ["Phrasing shows you understand.", "Word-by-word reading slows meaning."],
    "Mark phrases: 'My brother and I went to the store on Saturday.'",
    "My brother and I / went to the store / on Saturday.",
    "If you split 'my brother' from 'and I', keep the people together.",
    [
        (
            "Which is read in good phrases?",
            ["The boy / kicked the ball.", "The / boy kicked / the ball."],
            0,
        ),
        ("Phrased reading sounds like", ["talking", "a list", "a robot"], 0),
        (
            "Where would a phrase usually break?",
            ["before 'in the park'", "between 'the' and 'park'"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["RF.2.4b", "L.3.2"],
    "Punctuation as road signs",
    "Stop, pause, rise.",
    "Punctuation is like traffic signs for your voice.",
    [
        "Period: stop",
        "Comma: short pause",
        "Question mark: voice goes up",
        "Exclamation point: strong feeling",
    ],
    [
        "'Wait, where are you going?' pause then rise.",
        "'We won!' with excitement.",
        "'First, mix the eggs.' pause after First.",
    ],
    "Read sentences with the same words and different punctuation.",
    "Let punctuation steer your voice.",
    "Read a comic aloud paying attention to every mark.",
    {
        "punctuation": "marks that guide reading",
        "comma": "a mark for a short pause",
        "exclamation point": "a mark for strong feeling",
    },
    ["Punctuation carries meaning.", "Ignoring it makes reading confusing."],
    "Read: 'You ate it?' then 'You ate it!'",
    "First rises like a question; second shows surprise",
    "If they sounded the same, let the question mark lift your voice and the exclamation point add feeling.",
    [
        ("A comma tells you to", ["pause briefly", "stop completely", "shout"], 0),
        ("A question mark makes your voice", ["rise", "fall", "stop"], 0),
        ("Which mark shows strong feeling?", ["!", ",", "."], 0),
    ],
)

les(
    4,
    3,
    ["RF.4.4b"],
    "Long sentences",
    "Hold the thread to the end.",
    "This sentence is 30 words long. How do we keep from getting lost?",
    [
        "Find the main subject and verb",
        "Use commas to find the phrases",
        "Keep your voice up until the period",
        "Reread if you lose the thread",
    ],
    [
        "'When the storm finally passed, the children, who had waited all morning, ran outside.'",
        "Main idea: the children ran outside.",
        "Middle phrase: who had waited all morning.",
    ],
    "Read five long sentences, then say each one's main idea.",
    "Find the core, carry the rest.",
    "Find the longest sentence in a book and read it smoothly.",
    {
        "subject": "who or what the sentence is about",
        "clause": "a group of words with a subject and verb",
        "thread": "the main meaning running through",
    },
    ["Upper-grade texts use long sentences.", "Holding meaning builds comprehension."],
    "Main idea of: 'Although it was late, the baker, tired from a long day, kept working.'",
    "The baker kept working",
    "If you picked 'it was late', that's extra detail. Who did what?",
    [
        (
            "Long sentences are easier when you find the",
            ["subject and verb", "longest word", "last word"],
            0,
        ),
        (
            "Commas in long sentences help mark",
            ["phrases", "new paragraphs", "questions"],
            0,
        ),
        ("If you lose track, you should", ["reread", "skip ahead", "stop reading"], 0),
    ],
)

les(
    5,
    1,
    ["RF.2.4b", "RF.3.4b"],
    "Reading with expression",
    "Let your voice show meaning.",
    "Say 'I can't wait' as if you're excited, then bored, then nervous.",
    [
        "Expression shows feeling and meaning",
        "Change your volume, speed and tone",
        "Match your voice to what's happening",
        "Expression proves you understand",
    ],
    ["Excited: fast, bright.", "Sad: slower, softer.", "Scary: low, careful."],
    "Read one sentence in five moods; then choose the mood that fits the story.",
    "Your voice shows what the words mean.",
    "Read a bedtime story with expression to someone.",
    {
        "tone": "the feeling in your voice",
        "volume": "how loud or soft",
        "mood": "the feeling of a part of a story",
    },
    ["Expression helps listeners and you understand.", "It makes reading enjoyable."],
    "How should you read 'The house was dark and silent'?",
    "Slow and quiet, a little spooky",
    "If you read it loud and cheerful, think about the mood the words create.",
    [
        (
            "Expression shows",
            ["feeling and meaning", "how fast you read", "spelling"],
            0,
        ),
        ("A sad part should sound", ["softer and slower", "fast and loud", "flat"], 0),
        (
            "Which can you change for expression?",
            ["volume", "the words", "the punctuation"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["RF.3.4b"],
    "Emphasis on key words",
    "Stress changes meaning.",
    "'I didn't take your pen.' Say it stressing a different word each time.",
    [
        "Stressing a word makes it stand out",
        "Different stress, different meaning",
        "Italic or bold words often need stress",
        "Stress the word that carries the point",
    ],
    [
        "'I didn't take your pen' (someone else did).",
        "'I didn't take your pen' (I took someone else's).",
        "'It was *huge*.'",
    ],
    "Read sentences with stress on each word and explain the meaning change.",
    "Lean on the important word.",
    "Find three italic words in a book and read them with stress.",
    {
        "emphasis": "saying a word with extra force",
        "stress": "the push on a word",
        "italics": "slanted print",
    },
    ["Emphasis makes meaning clear.", "Writers use italics to tell you where."],
    "Which word gets stress? 'I said *blue*, not green.'",
    "blue",
    "If you stressed 'said', look at the italics; the contrast is between colours.",
    [
        ("Italic words usually get", ["emphasis", "skipped", "whispered"], 0),
        ("Changing stress can change", ["meaning", "spelling", "nothing"], 0),
        (
            "'She *did* finish' stresses that",
            ["she finished", "someone else finished", "she started"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["RF.3.4b", "RL.3.6"],
    "Reading dialogue",
    "Give each character a voice.",
    "'Hurry up!' shouted Dad. 'I'm coming,' sighed Maya. How should each line sound?",
    [
        "Quotation marks show who is speaking",
        "Dialogue tags tell how: shouted, whispered, sighed",
        "Give each character a voice that fits",
        "Read the tag in your normal voice",
    ],
    [
        "'Hurry up!' loud and quick.",
        "'I'm coming,' slow and tired.",
        "'Shh,' whispered Grandma: soft.",
    ],
    "Partners read a dialogue scene, each taking a character.",
    "Let the tag tell you how it sounds.",
    "Read a dialogue page with a family member taking parts.",
    {
        "dialogue": "words characters say",
        "quotation marks": "marks around spoken words",
        "dialogue tag": "words like 'she said'",
    },
    ["Dialogue brings characters to life.", "Voicing it shows you understand them."],
    "How should '\"Leave me alone,\" he muttered' sound?",
    "Low and grumpy",
    "If you shouted it, 'muttered' means quiet and grumbling.",
    [
        ("Quotation marks show", ["someone speaking", "a title", "a list"], 0),
        ("'whispered' means read it", ["softly", "loudly", "fast"], 0),
        (
            "Read the dialogue tag in",
            ["your normal voice", "the character's voice", "a whisper"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["RF.4.4", "RI.4.5"],
    "Fluency in informational text",
    "Headings, captions and new terms.",
    "Science books read differently from stories. What do you notice?",
    [
        "Read the heading first: it tells the topic",
        "Slow down for new terms",
        "Read captions and labels too",
        "Keep a steady, clear voice",
    ],
    [
        "Heading: 'How Volcanoes Form'.",
        "New term: 'magma' read carefully.",
        "Caption under a diagram.",
    ],
    "Read a science article aloud, practising headings and new words first.",
    "Preview, then read clearly.",
    "Read a news article aloud to someone.",
    {
        "heading": "a title for a section",
        "caption": "words under a picture",
        "term": "a special word for a subject",
    },
    ["Most later reading is informational.", "Clear reading helps you learn facts."],
    "What should you do before reading a section?",
    "Read the heading",
    "If you skipped it, the heading gets your brain ready for the topic.",
    [
        ("A caption is", ["words under a picture", "the book title", "a question"], 0),
        ("With a new term you should", ["slow down", "skip it", "guess fast"], 0),
        ("Informational text is mostly", ["facts", "made-up stories", "poems"], 0),
    ],
)

les(
    6,
    2,
    ["RF.4.4", "4.NBT.2"],
    "Numbers, dates and symbols",
    "Read them smoothly too.",
    "How do you say 1,250? 1865? 3.5? 25%?",
    [
        "Big numbers: say the thousands then the rest",
        "Years: usually in two parts (eighteen sixty-five)",
        "Decimals: 'three point five'",
        "Symbols: % is percent, $ is dollars",
    ],
    [
        "1,250: one thousand two hundred fifty.",
        "1865: eighteen sixty-five.",
        "$4.99: four dollars and ninety-nine cents.",
    ],
    "Read a fact sheet full of numbers and symbols aloud.",
    "Numbers are words too.",
    "Read the prices on a receipt or menu aloud.",
    {
        "decimal": "a number with a point",
        "percent": "out of 100",
        "symbol": "a sign that stands for a word",
    },
    [
        "Science and history texts are full of numbers.",
        "Stumbling on numbers breaks the flow.",
    ],
    "Read: 'In 1969, 600 million people watched.'",
    "In nineteen sixty-nine, six hundred million people watched.",
    "If you said 'one nine six nine', years are read in two parts.",
    [
        ("How do you read 2.5?", ["two point five", "twenty-five", "two five"], 0),
        ("'%' means", ["percent", "dollars", "number"], 0),
        (
            "How is 1776 usually read?",
            ["seventeen seventy-six", "one seven seven six", "one thousand"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["RF.5.4", "L.5.4"],
    "Multisyllable content words",
    "Break them, then blend them.",
    "Photosynthesis. Constitution. Let's not panic.",
    [
        "Find the parts: prefixes, roots, suffixes",
        "Read part by part",
        "Blend the parts smoothly",
        "Reread the whole sentence",
    ],
    ["pho-to-syn-the-sis", "con-sti-tu-tion", "ir-re-spon-si-ble"],
    "Break and read fifteen content words, then use them in sentences.",
    "Break it, blend it, reread.",
    "Find three long words in a textbook and break them.",
    {
        "syllable": "a word part with one vowel sound",
        "prefix": "a part at the start",
        "suffix": "a part at the end",
    },
    ["Long words carry key content.", "Breaking them makes them easy."],
    "Break: 'transportation'",
    "trans-por-ta-tion",
    "If you stopped at 'trans', keep going part by part.",
    [
        ("How many syllables in 'environment'?", ["4", "3", "5"], 0),
        ("First step with a long word", ["find the parts", "skip it", "guess"], 0),
        ("'un-be-liev-a-ble' has how many parts?", ["5", "3", "4"], 0),
    ],
)

les(
    7,
    1,
    ["RF.3.4b", "RL.3.5"],
    "Reader's theater",
    "Read a script like a performer.",
    "Today we're a cast. Our job is to make the audience see the story.",
    [
        "Each reader has a part",
        "Practise your lines several times",
        "Use expression and timing",
        "Listen and come in on cue",
    ],
    [
        "Narrator sets the scene clearly.",
        "Characters speak with feeling.",
        "Pause for the audience to react.",
    ],
    "Groups rehearse a short script three times.",
    "Rehearse, then perform.",
    "Practise your lines with a family member.",
    {
        "script": "words written for performance",
        "cue": "the line before yours",
        "narrator": "the storyteller",
    },
    ["Performance gives a reason to reread.", "It builds expression and confidence."],
    "What does a narrator do?",
    "Tells the parts of the story that aren't dialogue",
    "If you said 'plays the main character', the narrator describes, not acts.",
    [
        ("A cue is", ["the line before yours", "your costume", "the stage"], 0),
        ("Reader's theater practises", ["expression", "math facts", "spelling"], 0),
        ("How many times should you rehearse?", ["several", "zero", "once"], 0),
    ],
)

les(
    7,
    2,
    ["RF.4.4b", "RL.4.5"],
    "Reading poetry aloud",
    "Rhythm, rhyme and line breaks.",
    "Poems are meant to be heard. Listen to the beat.",
    [
        "Feel the rhythm: the beat of stressed syllables",
        "Line breaks are small pauses, not full stops",
        "Follow punctuation over line ends",
        "Read slowly enough to enjoy the sound",
    ],
    [
        "Rhythm: 'TWIN-kle, TWIN-kle, LIT-tle STAR'.",
        "A line ending without punctuation flows on.",
        "Repetition gets a little more feeling each time.",
    ],
    "Practise a short poem three times and perform it.",
    "Let the beat carry you.",
    "Memorize a short poem and say it aloud.",
    {
        "rhythm": "the beat of a poem",
        "line break": "where a line ends",
        "stanza": "a group of lines in a poem",
    },
    ["Poetry builds expression and memory.", "Rhythm makes reading smooth."],
    "A line has no punctuation at its end. Do you stop?",
    "No, flow into the next line",
    "If you stopped hard, follow punctuation, not the line end.",
    [
        ("A stanza is", ["a group of lines", "a single word", "the title"], 0),
        ("Rhythm is", ["the beat", "the rhyme", "the title"], 0),
        (
            "At a line end with no punctuation you",
            ["keep going", "stop fully", "skip a line"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["RF.5.4b"],
    "Performance day",
    "Share and give feedback.",
    "Today we perform. Listeners, use our fluency checklist.",
    [
        "Perform a passage, poem or script",
        "Listeners note accuracy, pace, phrasing and expression",
        "Give one star and one wish",
        "Set a next goal from the feedback",
    ],
    [
        "Star: 'Your dialogue voices were clear.'",
        "Wish: 'Slow down at the commas.'",
        "Goal: 'Pause at every comma next week.'",
    ],
    "Each learner performs; peers give a star and a wish.",
    "Kind, specific feedback helps everyone.",
    "Write your own star and wish after listening to a recording of yourself.",
    {
        "feedback": "comments that help improve",
        "star": "something done well",
        "wish": "something to work on",
    },
    ["Feedback shows what to practise.", "Performing builds confidence."],
    "Give a useful wish for someone who read too fast.",
    "Slow down to talking speed so we can follow",
    "If you said 'be better', make it specific so they know what to do.",
    [
        ("A good wish is", ["specific", "mean", "vague"], 0),
        ("Fluency checklist includes", ["phrasing", "handwriting", "spelling"], 0),
        (
            "After feedback you should",
            ["set a next goal", "stop practising", "ignore it"],
            0,
        ),
    ],
)

les(
    8,
    1,
    ["RF.4.4"],
    "Cold reads",
    "New text, same skills.",
    "Rereading helped. Now can you read something brand new smoothly?",
    [
        "Preview the passage: title, headings, bold words",
        "Read at talking pace",
        "Self-correct as you go",
        "Use phrasing and punctuation from the start",
    ],
    [
        "Preview finds two hard words first.",
        "Self-correction mid-sentence.",
        "Steady pace through a new article.",
    ],
    "Three short cold reads with a partner checking accuracy.",
    "Preview, then read like a pro.",
    "Do a cold read of a new page each night this week.",
    {
        "preview": "look over before reading",
        "cold read": "first reading of new text",
        "transfer": "use a skill in a new place",
    },
    ["Real reading is mostly cold reads.", "The goal is fluency in any text."],
    "What do you do before a cold read?",
    "Preview it",
    "If you jumped straight in, a quick preview helps you spot hard words.",
    [
        ("Cold reads are", ["new passages", "rereads", "memorized"], 0),
        (
            "Previewing includes",
            ["headings and bold words", "the last page only", "nothing"],
            0,
        ),
        (
            "Fluency should transfer to",
            ["new texts", "only practised texts", "no texts"],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["RF.5.4"],
    "Final timing",
    "See how far you've come.",
    "Same kind of passage as week 1. Let's see the difference.",
    [
        "Take a one-minute cold read",
        "Calculate WCPM and accuracy",
        "Plot it on your graph",
        "Compare to your baseline and goal",
    ],
    [
        "Baseline 62, final 80: up 18.",
        "Accuracy from 92% to 97%.",
        "Expression rated higher on the checklist.",
    ],
    "Each learner takes and graphs a final cold read.",
    "Look how far you've come.",
    "Share your graph with your family.",
    {
        "growth": "how much you improved",
        "final": "the last measure",
        "compare": "look at differences",
    },
    ["Seeing growth builds confidence.", "It decides your next step."],
    "Baseline 70, final 85. Growth?",
    "15 WCPM",
    "If you said 155, find the difference, not the sum.",
    [
        ("Growth = final minus", ["baseline", "goal", "errors"], 0),
        ("97 correct out of 100 words is", ["97% accuracy", "3% accuracy", "100%"], 0),
        ("Final timing should use", ["a new passage", "the same reread passage"], 0),
    ],
)

les(
    8,
    3,
    ["RF.5.4", "SL.5.1"],
    "Next goals and handing back",
    "Keep the habit going.",
    "You've built fluency. How do you keep it growing in your regular class?",
    [
        "Read aloud a little every day",
        "Keep rereading tricky passages",
        "Use phrasing and expression in all subjects",
        "Set one new goal for next quarter",
    ],
    [
        "Goal: 100 WCPM by spring.",
        "Habit: 10 minutes of aloud reading nightly.",
        "Plan: reread science sections before class.",
    ],
    "Learners write a fluency plan and share it.",
    "Fluency grows with daily practice.",
    "Post your plan where you'll see it.",
    {
        "habit": "something you do regularly",
        "plan": "steps to reach a goal",
        "independent": "on your own",
    },
    ["Skills fade without practice.", "Owning your plan keeps you going."],
    "Write a goal for next quarter.",
    "Any specific, measurable goal, like '95 WCPM with 97% accuracy'",
    "If your goal was 'read better', make it something you can measure.",
    [
        ("A good goal is", ["specific and measurable", "vague", "impossible"], 0),
        (
            "Daily aloud reading helps",
            ["keep fluency growing", "nothing", "only spelling"],
            0,
        ),
        ("Fluency matters in", ["all subjects", "reading class only", "no class"], 0),
    ],
)
