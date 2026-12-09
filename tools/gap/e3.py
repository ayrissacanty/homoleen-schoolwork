# E3. Comprehension and vocabulary (grades 3-8). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "E3",
    "subject": "ela",
    "grades": "3-8",
    "band": 2,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 45,
    "weekPlan": [
        "Main idea and key details in informational text",
        "Summarizing informational and literary text",
        "Text structure: sequence, compare and contrast, cause and effect, problem and solution",
        "Making inferences and supporting them with evidence",
        "Character, setting and plot in literature",
        "Theme and author's purpose and point of view",
        "Vocabulary: context clues, roots and affixes, reference tools",
        "Academic and figurative language, and putting the strategies together",
    ],
    "olderReaders": "Grades 7 and 8 use the same lessons with longer passages (feature articles, short stories, speeches) and write answers as short constructed responses with a quoted line of evidence.",
    "preCheck": [
        {
            "q": "Passage about bees pollinating crops. Its main idea is",
            "c": [
                "Bees help farmers grow food.",
                "Bees have six legs.",
                "Some people fear bees.",
            ],
            "a": 0,
            "lesson": "gap-e3-w1s1",
        },
        {
            "q": "Which is the best summary of a short article?",
            "c": [
                "Two sentences with the main idea and key points",
                "Every detail in order",
                "Your opinion of it",
            ],
            "a": 0,
            "lesson": "gap-e3-w2s1",
        },
        {
            "q": "'Because the river flooded, the town moved uphill.' This is",
            "c": ["cause and effect", "compare and contrast", "sequence"],
            "a": 0,
            "lesson": "gap-e3-w3s2",
        },
        {
            "q": "Mia slammed the door and stomped upstairs. You can infer she is",
            "c": ["angry", "sleepy", "proud"],
            "a": 0,
            "lesson": "gap-e3-w4s1",
        },
        {
            "q": "A theme is",
            "c": [
                "a lesson or message about life",
                "where the story happens",
                "the main character's name",
            ],
            "a": 0,
            "lesson": "gap-e3-w6s1",
        },
        {
            "q": "'The arid desert got no rain for months.' Arid means",
            "c": ["very dry", "very cold", "very large"],
            "a": 0,
            "lesson": "gap-e3-w7s1",
        },
        {
            "q": "In 'unbreakable', the prefix un- means",
            "c": ["not", "again", "before"],
            "a": 0,
            "lesson": "gap-e3-w7s2",
        },
    ],
    "preCheckRule": "Give the items with the short passages printed for the learner. A learner starts at the first lesson whose item they missed; all right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Key details should",
                "c": [
                    "support the main idea",
                    "be the longest sentences",
                    "come from another text",
                ],
                "a": 0,
            },
            {
                "q": "A summary leaves out",
                "c": ["minor details and opinions", "the main idea", "the topic"],
                "a": 0,
            },
            {
                "q": "Signal words 'first', 'next', 'finally' show",
                "c": ["sequence", "comparison", "problem and solution"],
                "a": 0,
            },
            {
                "q": "Signal words 'however', 'similarly', 'unlike' show",
                "c": ["compare and contrast", "sequence", "description"],
                "a": 0,
            },
            {
                "q": "An inference is",
                "c": [
                    "a conclusion from clues plus what you know",
                    "a fact stated in the text",
                    "a guess with no evidence",
                ],
                "a": 0,
            },
            {
                "q": "The best evidence for an inference is",
                "c": [
                    "a quote from the text",
                    "your favourite part",
                    "the title alone",
                ],
                "a": 0,
            },
            {
                "q": "A character changes from selfish to generous. This is",
                "c": ["character development", "setting", "the climax"],
                "a": 0,
            },
            {
                "q": "The turning point of a story is the",
                "c": ["climax", "exposition", "resolution"],
                "a": 0,
            },
            {
                "q": "An author writes a flyer urging people to recycle. The purpose is to",
                "c": ["persuade", "entertain", "describe a person"],
                "a": 0,
            },
            {
                "q": "Which is a theme, not a topic?",
                "c": ["Honesty earns trust.", "Friendship", "Dogs"],
                "a": 0,
            },
            {
                "q": "'The fragile vase, which could break at a touch, sat on the shelf.' The clue for 'fragile' is",
                "c": ["could break at a touch", "sat on the shelf", "vase"],
                "a": 0,
            },
            {"q": "The root 'port' means", "c": ["carry", "see", "write"], "a": 0},
            {
                "q": "'Her voice was music to my ears' is",
                "c": ["a metaphor", "a simile", "a fact"],
                "a": 0,
            },
            {
                "q": "Which word is academic vocabulary used across subjects?",
                "c": ["analyze", "pizza", "awesome"],
                "a": 0,
            },
            {
                "q": "A glossary is found",
                "c": [
                    "at the back of a book",
                    "on the cover",
                    "in the table of contents",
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
    ["RI.3.2", "RI.4.2"],
    "Topic versus main idea",
    "The topic is one word; the main idea is the point.",
    "This article is about sea turtles. Is 'sea turtles' the main idea?",
    [
        "The topic is what the text is about, in a word or two",
        "The main idea is the point the author makes about the topic",
        "Ask: what does the author want me to know?",
        "Main ideas are full sentences",
    ],
    [
        "Topic: sea turtles. Main idea: plastic in the ocean harms sea turtles.",
        "Topic: recess. Main idea: recess helps students focus.",
        "A title can hint at the main idea.",
    ],
    "Sort cards into topics and main ideas, then match them.",
    "Topic is a word; main idea is a sentence.",
    "Read a news article and write its topic and its main idea.",
    {
        "topic": "what a text is about",
        "main idea": "the most important point about the topic",
        "author": "the person who wrote the text",
    },
    [
        "Main ideas are what you remember and use.",
        "Tests and classes ask for them constantly.",
    ],
    "Topic: volcanoes. Write a main idea a writer might make.",
    "For example: Volcanoes can both destroy and create land.",
    "If you wrote 'volcanoes', that's still the topic. Say what the author says about them.",
    [
        ("Which is a main idea?", ["Exercise improves sleep.", "Exercise", "Sleep"], 0),
        ("A topic is usually", ["a word or phrase", "a paragraph", "a question"], 0),
        (
            "To find the main idea ask",
            [
                "What does the author want me to know?",
                "How long is it?",
                "Who drew the pictures?",
            ],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["RI.3.2", "RI.5.2"],
    "Key details",
    "The facts that hold up the main idea.",
    "If the main idea is a table top, the key details are the legs.",
    [
        "Key details support or explain the main idea",
        "They include facts, examples and reasons",
        "Interesting details aren't always key",
        "Ask: does this help prove the main idea?",
    ],
    [
        "Main idea: recess helps focus. Key detail: students scored higher after recess.",
        "Not key: the playground is blue.",
        "Key: doctors recommend breaks every hour.",
    ],
    "Highlight key details in one colour and extra details in another.",
    "Key details hold up the main idea.",
    "Find two key details in a short article and explain how they support the main idea.",
    {
        "key detail": "a fact that supports the main idea",
        "support": "help prove",
        "example": "a specific case",
    },
    [
        "Evidence makes points believable.",
        "Separating key from extra sharpens understanding.",
    ],
    "Main idea: dogs make good pets. Which detail is key: 'Dogs are loyal' or 'My dog is brown'?",
    "Dogs are loyal",
    "If you picked 'my dog is brown', it's true but doesn't show why dogs are good pets.",
    [
        (
            "Key details",
            ["support the main idea", "are always the first sentence", "are opinions"],
            0,
        ),
        (
            "Main idea: bikes save money. Key detail?",
            ["Bikes need no gas.", "Bikes come in red.", "My bike is old."],
            0,
        ),
        ("An interesting detail is always key.", ["True", "False"], 1),
    ],
)

les(
    1,
    3,
    ["RI.4.2", "RI.6.2"],
    "Main idea when it's not stated",
    "Put the details together yourself.",
    "This paragraph never says its point. How can we figure it out?",
    [
        "List the key details",
        "Ask what they have in common",
        "Write one sentence that covers them all",
        "Check it against every detail",
    ],
    [
        "Details: owls see in the dark, hear tiny sounds, fly silently. Main idea: owls are built to hunt at night.",
        "Details about rising seas, hotter summers, melting ice: the climate is warming.",
        "Check that no detail is left out.",
    ],
    "Write unstated main ideas for four paragraphs.",
    "Details add up to the point.",
    "Write the unstated main idea of a paragraph from a textbook.",
    {
        "implied": "suggested but not stated",
        "common thread": "what details share",
        "infer": "figure out from clues",
    },
    ["Many texts never state their main idea.", "This builds toward inference."],
    "Details: cheetahs run 70 mph, have light bodies, long legs. Main idea?",
    "Cheetahs are built for speed",
    "If you wrote 'cheetahs have long legs', that's one detail. Cover all of them.",
    [
        (
            "First step for an unstated main idea",
            ["list key details", "read the title only", "guess"],
            0,
        ),
        ("Implied means", ["suggested, not stated", "said directly", "untrue"], 0),
        (
            "A good main idea covers",
            ["all the key details", "one detail", "no details"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["RI.4.2", "RI.5.2"],
    "Summarizing informational text",
    "Short, in your own words, no opinions.",
    "Tell me about this article in two sentences.",
    [
        "Start with the main idea",
        "Add the most important key details",
        "Use your own words",
        "Leave out small details and opinions",
    ],
    [
        "Summary: 'Honeybees pollinate about a third of our food crops. Their numbers are falling because of pesticides and disease.'",
        "Not a summary: every fact in order.",
        "Not a summary: 'I think bees are cool.'",
    ],
    "Write two-sentence summaries of three articles, then trade and check.",
    "Main idea plus key details, in your words.",
    "Summarize a news story for someone at home in two sentences.",
    {
        "summary": "a short retelling of the most important ideas",
        "paraphrase": "say in your own words",
        "opinion": "what someone thinks or feels",
    },
    ["Summaries prove understanding.", "They're used in every subject."],
    "Which belongs in a summary: the main idea or the author's middle name?",
    "The main idea",
    "If you included tiny details, keep only what's needed to understand the text.",
    [
        ("A summary includes", ["the main idea", "your opinion", "every detail"], 0),
        (
            "A summary should be",
            ["short", "longer than the text", "copied word for word"],
            0,
        ),
        ("'I loved this article' belongs in a summary.", ["True", "False"], 1),
    ],
)

les(
    2,
    2,
    ["RL.3.2", "RL.5.2"],
    "Summarizing a story",
    "Somebody wanted, but, so, then.",
    "Let's summarize Cinderella in one sentence using five words.",
    [
        "Somebody: the main character",
        "Wanted: their goal",
        "But: the problem",
        "So: what they did",
        "Then: how it ended",
    ],
    [
        "Cinderella wanted to go to the ball, but her stepmother forbade it, so her fairy godmother helped, then she married the prince.",
        "Use it for any story or chapter.",
        "Keep it to one or two sentences.",
    ],
    "Write SWBST summaries for two stories read in class.",
    "Somebody wanted, but, so, then.",
    "Write a SWBST summary of a movie you've seen.",
    {
        "SWBST": "somebody, wanted, but, so, then",
        "plot": "the events of a story",
        "goal": "what a character wants",
    },
    ["It gives every story summary a shape.", "It shows you understand the plot."],
    "Write SWBST for 'The Three Little Pigs'.",
    "The pigs wanted safe houses, but the wolf blew two down, so they hid in the brick house, then the wolf gave up.",
    "If you listed every house in detail, keep it to the five parts.",
    [
        ("In SWBST, 'But' is", ["the problem", "the ending", "the setting"], 0),
        ("'Somebody' is", ["the main character", "the author", "the reader"], 0),
        ("'Then' tells", ["how it ended", "the goal", "the title"], 0),
    ],
)

les(
    2,
    3,
    ["RI.6.2", "RL.6.2"],
    "Objective summaries",
    "Leave yourself out.",
    "Compare: 'The boring article says...' and 'The article explains...'",
    [
        "Objective means without your feelings",
        "Use neutral verbs: explains, describes, argues",
        "Name the title and author",
        "Keep the text's order and emphasis",
    ],
    [
        "'In \"Saving the Monarchs,\" Ana Lee explains why monarch numbers are falling.'",
        "Avoid: 'amazing', 'dumb', 'I think'.",
        "Order: main idea, then key points.",
    ],
    "Rewrite three biased summaries to make them objective.",
    "Report the text, not your feelings.",
    "Write an objective summary of an opinion article.",
    {
        "objective": "without personal feelings",
        "neutral": "not taking sides",
        "bias": "a leaning toward one side",
    },
    [
        "Middle school writing requires objective summaries.",
        "It shows you can represent others' ideas fairly.",
    ],
    "Make objective: 'This silly story is about a lazy fox.'",
    "This story is about a fox who avoids work.",
    "If you kept 'silly', that's your opinion. Remove judging words.",
    [
        (
            "Objective means",
            ["without your feelings", "with lots of opinions", "very short"],
            0,
        ),
        ("Which verb is neutral?", ["explains", "rambles", "brags"], 0),
        (
            "An objective summary includes",
            ["the title and author", "a star rating", "your favourite part"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["RI.3.8", "RI.4.5"],
    "Sequence and description",
    "Order and features.",
    "A recipe and a description of a planet are organized differently. How?",
    [
        "Sequence: events or steps in order",
        "Signal words: first, next, then, finally, after",
        "Description: features or details about one thing",
        "Signal words: for example, such as, also",
    ],
    [
        "Sequence: how a caterpillar becomes a butterfly.",
        "Description: what makes Jupiter unique.",
        "Timelines show sequence.",
    ],
    "Sort six paragraphs by structure and highlight signal words.",
    "Look for the signal words.",
    "Find a sequence text at home (instructions, recipes).",
    {
        "text structure": "how information is organized",
        "sequence": "order of events or steps",
        "signal words": "words that hint at the structure",
    },
    [
        "Knowing the structure helps you take notes.",
        "Writers choose structure on purpose.",
    ],
    "'First, soak the beans. Next, boil them. Finally, mash them.' Structure?",
    "Sequence",
    "If you said description, the words first, next, finally show order.",
    [
        (
            "'For example' and 'such as' often signal",
            ["description", "sequence", "cause and effect"],
            0,
        ),
        ("A timeline shows", ["sequence", "comparison", "opinion"], 0),
        (
            "Instructions are usually",
            ["sequence", "compare and contrast", "problem and solution"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["RI.4.5", "RI.5.5"],
    "Compare and contrast; cause and effect",
    "Alike and different; why and what happened.",
    "Frogs and toads: how are they alike, how are they different?",
    [
        "Compare/contrast: similarities and differences",
        "Signals: both, similarly, however, unlike",
        "Cause/effect: why something happened and the result",
        "Signals: because, so, as a result, therefore",
    ],
    [
        "Frogs have smooth skin; however, toads have bumpy skin.",
        "Because the dam broke, the valley flooded.",
        "A Venn diagram shows compare/contrast.",
    ],
    "Fill a Venn diagram and a cause-effect chain from two articles.",
    "Alike and different, or why and what happened.",
    "Compare two of your favourite foods in a Venn diagram.",
    {
        "compare": "show how things are alike",
        "contrast": "show how they differ",
        "effect": "what happens as a result",
    },
    ["Science and history texts use these constantly.", "They help organise notes."],
    "'As a result of the drought, crops failed.' Structure?",
    "Cause and effect",
    "If you said compare and contrast, 'as a result' shows a cause leading to an effect.",
    [
        ("'Unlike' signals", ["contrast", "sequence", "cause"], 0),
        ("'Because' signals", ["cause and effect", "description", "sequence"], 0),
        (
            "A Venn diagram is best for",
            ["compare and contrast", "sequence", "description"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["RI.5.5", "RI.6.5"],
    "Problem and solution",
    "What's wrong, and how it's fixed.",
    "Too much traffic downtown. What could a city do?",
    [
        "The text names a problem",
        "Then gives one or more solutions",
        "Signals: the problem is, one solution, to fix this",
        "Some texts judge which solution is best",
    ],
    [
        "Problem: litter on beaches. Solutions: more bins, clean-up days, fines.",
        "Problem: low reading scores. Solution: tutoring.",
        "Weighing solutions: cost and effect.",
    ],
    "Fill a problem-solution chart for two articles and choose the best solution.",
    "Problem first, then the fixes.",
    "Write a short problem-solution paragraph about something at school.",
    {
        "problem": "something that needs fixing",
        "solution": "a way to fix it",
        "evaluate": "judge how good something is",
    },
    ["Persuasive and science writing use this.", "It builds toward argument writing."],
    "'Bees are disappearing. Planting wildflowers can help.' Which part is the solution?",
    "Planting wildflowers",
    "If you said 'bees are disappearing', that's the problem.",
    [
        (
            "'One way to fix this is...' signals",
            ["a solution", "a cause", "a sequence"],
            0,
        ),
        (
            "Problem-solution texts often",
            ["suggest fixes", "list steps to bake", "describe a person"],
            0,
        ),
        (
            "Which is a problem?",
            ["Lunch lines are too long.", "Add a second line.", "Serve faster."],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["RL.3.1", "RI.4.1"],
    "Making inferences",
    "Clues plus what you know.",
    "Jamal grabbed an umbrella and frowned at the window. What's the weather?",
    [
        "Authors don't say everything",
        "Use text clues plus your own knowledge",
        "Clues + knowledge = inference",
        "Inferences must fit the clues",
    ],
    [
        "Umbrella + frown: it's raining.",
        "Yawning, rubbing eyes: tired.",
        "Empty plates and smiles: the meal was good.",
    ],
    "Inference detective cards: read clues, make and justify inferences.",
    "Clues plus what you know.",
    "Make three inferences about people in a TV show and note the clues.",
    {
        "inference": "a conclusion from clues and knowledge",
        "clue": "a hint in the text",
        "background knowledge": "what you already know",
    },
    [
        "Most meaning in stories is implied.",
        "Inference is the most tested reading skill.",
    ],
    "'Lena's hands shook as she walked onto the stage.' Infer how she feels.",
    "Nervous",
    "If you said excited, shaking hands on stage usually signal nerves; check the clue.",
    [
        (
            "An inference uses",
            ["clues and what you know", "only the title", "nothing from the text"],
            0,
        ),
        (
            "'He wiped sweat and gulped water.' He is probably",
            ["hot or tired", "cold", "asleep"],
            0,
        ),
        (
            "Inferences must",
            ["fit the clues", "be wild guesses", "be stated in the text"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["RL.4.1", "RI.5.1"],
    "Supporting inferences with evidence",
    "Show where you got it.",
    "You say the character is lonely. Prove it.",
    [
        "State your inference",
        "Quote or point to the text",
        "Explain how the evidence shows it",
        "Use 'The text says... This shows...'",
    ],
    [
        "'Sam ate lunch alone every day.' This shows Sam is lonely.",
        "Quote exact words in quotation marks.",
        "Use the strongest, most direct evidence.",
    ],
    "Answer four inference questions with a quote and an explanation.",
    "Claim, quote, explain.",
    "Write one inference about a character with a quote.",
    {
        "evidence": "proof from the text",
        "quote": "the author's exact words",
        "cite": "point to where you found it",
    },
    ["Teachers ask 'how do you know?'", "Evidence turns opinions into arguments."],
    "Inference: Tom is generous. Pick evidence: 'Tom gave his coat to a stranger' or 'Tom is tall'.",
    "Tom gave his coat to a stranger",
    "If you picked 'Tom is tall', height doesn't show generosity.",
    [
        (
            "Strong evidence is",
            [
                "a direct quote that proves the point",
                "a summary of the whole book",
                "your opinion",
            ],
            0,
        ),
        (
            "After the quote you should",
            ["explain how it supports you", "end the answer", "add another opinion"],
            0,
        ),
        (
            "Quotation marks show",
            ["the author's exact words", "your words", "a question"],
            0,
        ),
    ],
)

les(
    4,
    3,
    ["RL.6.1", "RI.6.1"],
    "Drawing conclusions across a text",
    "Connect clues from different places.",
    "Clues on page 1 and page 4 point to the same idea. Let's connect them.",
    [
        "Collect clues as you read",
        "Look for patterns",
        "Draw a conclusion that explains them",
        "Revise if new clues disagree",
    ],
    [
        "The house is quiet, letters pile up, plants wilt: the owner has been away.",
        "A character avoids water in three scenes: they fear it.",
        "A new clue can change your conclusion.",
    ],
    "Track clues in a chart across a short story and write a conclusion.",
    "Many clues, one conclusion.",
    "Keep a clue log while reading a chapter tonight.",
    {
        "conclusion": "a decision based on evidence",
        "pattern": "something that repeats",
        "revise": "change based on new information",
    },
    ["Longer texts need connected thinking.", "Good readers stay flexible."],
    "Clues: dark clouds, wind picking up, birds flying low. Conclusion?",
    "A storm is coming",
    "If you said 'it's night', the clues point to weather, not time.",
    [
        ("Conclusions come from", ["several clues", "one random word", "the cover"], 0),
        (
            "If a new clue disagrees you should",
            ["revise", "ignore it", "stop reading"],
            0,
        ),
        ("A clue log helps", ["track evidence", "count pages", "spell words"], 0),
    ],
)

les(
    5,
    1,
    ["RL.3.3", "RL.4.3"],
    "Character traits and motives",
    "What they're like and why they act.",
    "The character steals bread. Are they bad? Why did they do it?",
    [
        "Traits describe what a character is like",
        "Find traits through actions, words, thoughts, others' reactions",
        "Motives are reasons for actions",
        "Actions plus motives tell the full story",
    ],
    [
        "Trait: brave. Evidence: she ran into the fire to save the dog.",
        "Motive: he stole bread to feed his sister.",
        "Others' reactions: everyone laughed when he spoke.",
    ],
    "Make a trait chart with evidence for two characters.",
    "Traits from evidence; motives explain actions.",
    "Pick a character from a show and list three traits with evidence.",
    {
        "trait": "a quality of a character",
        "motive": "the reason for an action",
        "characterization": "how an author shows a character",
    },
    ["Understanding characters is the heart of literature.", "Motives explain plot."],
    "'Rosa practised every night for the contest.' Trait?",
    "Determined or hard-working",
    "If you said happy, practising nightly shows effort, not mood.",
    [
        (
            "A motive is",
            ["why a character acts", "how they look", "where they live"],
            0,
        ),
        ("Which reveals a trait best?", ["actions", "the font", "the page number"], 0),
        ("'He shared his last cookie.' Trait?", ["generous", "lazy", "angry"], 0),
    ],
)

les(
    5,
    2,
    ["RL.3.5", "RL.5.5"],
    "Plot structure",
    "Beginning, rising action, climax, falling action, resolution.",
    "Every story is a hill. Where's the top?",
    [
        "Exposition: characters and setting",
        "Rising action: the conflict builds",
        "Climax: the turning point",
        "Falling action and resolution: things settle",
    ],
    [
        "Climax in 'Jack and the Beanstalk': chopping down the beanstalk.",
        "Rising action: Jack's three trips up.",
        "Resolution: Jack and his mother are rich.",
    ],
    "Map a short story on a plot mountain.",
    "Find the turning point.",
    "Draw a plot mountain for a movie you know.",
    {
        "conflict": "the main problem",
        "climax": "the turning point",
        "resolution": "how the problem is solved",
    },
    [
        "Plot structure helps you predict and summarize.",
        "Writers use it to build tension.",
    ],
    "In 'Goldilocks', what's the climax?",
    "The bears find Goldilocks in the bed",
    "If you said she ate the porridge, that's rising action; the turning point is when she's discovered.",
    [
        ("The turning point is the", ["climax", "exposition", "resolution"], 0),
        (
            "Rising action is where",
            ["the conflict builds", "the story ends", "characters are introduced only"],
            0,
        ),
        (
            "Exposition introduces",
            ["characters and setting", "the climax", "the ending"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["RL.5.3", "RL.6.3"],
    "Setting and conflict",
    "How the where and when shape the problem.",
    "Would this story work in a big city instead of the desert?",
    [
        "Setting is where and when",
        "Setting can create or worsen the conflict",
        "Conflict types: character vs character, self, nature, society",
        "Characters respond and change",
    ],
    [
        "A blizzard (nature) traps a family.",
        "A girl breaks a rule her town follows (society).",
        "A boy fights his fear (self).",
    ],
    "Identify setting and conflict type in four excerpts and explain the link.",
    "Setting shapes the struggle.",
    "Identify the conflict type in a book you're reading.",
    {
        "setting": "where and when a story happens",
        "conflict": "the struggle in a story",
        "internal conflict": "a struggle inside a character",
    },
    ["Setting is more than background.", "Conflict drives every story."],
    "'Lost at sea in a small boat, Kai rationed his water.' Conflict type?",
    "Character vs nature",
    "If you said character vs self, the main struggle is against the sea.",
    [
        (
            "A character struggling with fear is",
            ["character vs self", "character vs nature", "character vs society"],
            0,
        ),
        ("Setting includes", ["time and place", "the theme", "the author"], 0),
        (
            "Two rivals competing is",
            ["character vs character", "character vs nature", "no conflict"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["RL.3.2", "RL.4.2"],
    "Finding theme",
    "The lesson the story teaches.",
    "What does 'The Tortoise and the Hare' teach us?",
    [
        "Theme is a message about life",
        "It applies beyond the story",
        "Write it as a full sentence, not one word",
        "Look at how characters change and what they learn",
    ],
    [
        "Topic: perseverance. Theme: slow and steady effort wins.",
        "Topic: honesty. Theme: telling the truth builds trust.",
        "One story can have several themes.",
    ],
    "Write theme statements for three fables and support each.",
    "Theme is a lesson, in a sentence.",
    "Write the theme of your favourite movie as a sentence.",
    {
        "theme": "a message about life",
        "fable": "a short story that teaches a lesson",
        "moral": "a stated lesson",
    },
    ["Themes connect stories to real life.", "They're central to literary analysis."],
    "Turn the topic 'kindness' into a theme.",
    "For example: small acts of kindness can change someone's day.",
    "If you wrote just 'kindness', make it a sentence that says what the story teaches about it.",
    [
        ("Which is a theme?", ["Hard work pays off.", "Hard work", "A rabbit"], 0),
        (
            "Themes apply",
            ["beyond the story", "only to the main character", "only in fables"],
            0,
        ),
        (
            "To find theme, look at",
            ["what characters learn", "the page count", "the cover"],
            0,
        ),
    ],
)

les(
    6,
    2,
    ["RI.3.8", "RI.4.8", "RI.6.6"],
    "Author's purpose",
    "Persuade, inform or entertain.",
    "Why would someone write an ad, a recipe and a comic?",
    [
        "Persuade: convince you",
        "Inform: teach facts",
        "Entertain: amuse or tell a story",
        "Look at word choice and features for clues",
    ],
    [
        "Ad for sneakers: persuade.",
        "Article on volcanoes: inform.",
        "Funny poem: entertain.",
    ],
    "Sort ten texts by purpose and highlight the clues.",
    "Ask why the author wrote it.",
    "Find one text of each purpose at home.",
    {
        "purpose": "the reason for writing",
        "persuade": "convince",
        "inform": "teach facts",
    },
    [
        "Knowing purpose helps you read critically.",
        "Persuasive texts need extra questioning.",
    ],
    "A letter says 'Vote for longer recess because it helps us learn.' Purpose?",
    "Persuade",
    "If you said inform, the letter wants you to do something: vote.",
    [
        ("A textbook chapter mostly", ["informs", "entertains", "persuades"], 0),
        ("'Buy now and save!' aims to", ["persuade", "inform", "entertain"], 0),
        ("A joke book mostly", ["entertains", "informs", "persuades"], 0),
    ],
)

les(
    6,
    3,
    ["RL.6.6", "RI.6.6"],
    "Point of view",
    "Who tells it, and how they see it.",
    "How would the wolf tell 'Little Red Riding Hood'?",
    [
        "First person: I, me, we",
        "Third person: he, she, they",
        "Narrator's view shapes what we know",
        "Authors' views show in word choice",
    ],
    [
        "'I opened the door' is first person.",
        "'She opened the door' is third person.",
        "The wolf's version makes him sympathetic.",
    ],
    "Rewrite a paragraph from another character's point of view.",
    "Who's telling changes the story.",
    "Retell a family event from someone else's point of view.",
    {
        "point of view": "who tells the story",
        "narrator": "the teller",
        "perspective": "how someone sees things",
    },
    ["Readers must notice whose view they're getting.", "It builds critical thinking."],
    "'We ran to the bus, laughing.' Point of view?",
    "First person",
    "If you said third person, 'we' is a first-person word.",
    [
        ("'He felt cold' is", ["third person", "first person"], 0),
        (
            "Changing the narrator can change",
            ["what readers know", "nothing", "the title only"],
            0,
        ),
        ("Word choice can show the author's", ["view", "age", "address"], 0),
    ],
)

les(
    7,
    1,
    ["L.3.4a", "L.4.4a", "L.5.4a"],
    "Context clues",
    "The sentence helps define the word.",
    "'The arid land had not seen rain for months.' What does arid mean?",
    [
        "Definition clues: the meaning is given",
        "Synonym or antonym clues: a similar or opposite word nearby",
        "Example clues: examples show the meaning",
        "General sense: what fits?",
    ],
    [
        "Definition: 'a herbivore, an animal that eats plants'.",
        "Antonym: 'Unlike his timid sister, Max was bold.'",
        "Example: 'Citrus fruits, such as lemons and oranges'.",
    ],
    "Find and label clue types for ten unknown words.",
    "Look around the word for help.",
    "Find two new words in a book and use context to define them.",
    {
        "context clue": "a hint near an unknown word",
        "synonym": "a word with a similar meaning",
        "antonym": "a word with an opposite meaning",
    },
    [
        "You'll meet unknown words every day.",
        "Context is the fastest way to learn them.",
    ],
    "'The famished hikers devoured every crumb.' Famished means",
    "Very hungry",
    "If you said tired, 'devoured every crumb' points to hunger.",
    [
        (
            "'Unlike' often signals",
            ["an antonym clue", "a definition clue", "no clue"],
            0,
        ),
        (
            "'Such as' often signals",
            ["an example clue", "an antonym clue", "a question"],
            0,
        ),
        (
            "'She was elated, overjoyed.' Elated means",
            ["very happy", "very sad", "very tired"],
            0,
        ),
    ],
)

les(
    7,
    2,
    ["L.3.4b", "L.4.4b", "L.5.4b"],
    "Roots and affixes",
    "Word parts unlock meanings.",
    "If 'tele' means far and 'scope' means see, what's a telescope?",
    [
        "Prefixes come before the root: un-, re-, pre-, dis-",
        "Suffixes come after: -ful, -less, -able, -tion",
        "Roots carry the core meaning: port, rupt, graph, dict",
        "Break the word, then combine meanings",
    ],
    [
        "re + view = look again.",
        "port (carry): transport, portable.",
        "rupt (break): erupt, interrupt.",
    ],
    "Build words from part cards and define them.",
    "Break it, define each part, combine.",
    "Make a list of five words with the root 'graph'.",
    {
        "root": "the core part of a word",
        "prefix": "a part added before",
        "suffix": "a part added after",
    },
    ["One root unlocks many words.", "Science vocabulary uses Greek and Latin parts."],
    "What does 'predict' mean? pre (before) + dict (say)",
    "To say before it happens",
    "If you said 'to say again', 'pre' means before, not again.",
    [
        ("'dis-' in 'disagree' means", ["not", "again", "before"], 0),
        ("'-less' in 'fearless' means", ["without", "full of", "again"], 0),
        ("'port' means", ["carry", "write", "break"], 0),
    ],
)

les(
    7,
    3,
    ["L.4.4c", "L.5.4c"],
    "Reference tools",
    "Dictionary, glossary, thesaurus.",
    "Context didn't help. Where else can we look?",
    [
        "Dictionary: meanings, pronunciation, part of speech",
        "Glossary: meanings for one book's terms, at the back",
        "Thesaurus: synonyms and antonyms",
        "Choose the meaning that fits the sentence",
    ],
    [
        "'bank' has several meanings; pick the one for 'river bank'.",
        "Glossary in a science book defines 'photosynthesis'.",
        "Thesaurus for 'happy': cheerful, glad.",
    ],
    "Use each tool to answer five word questions.",
    "Pick the meaning that fits the sentence.",
    "Look up three words in a dictionary and note the part of speech.",
    {
        "dictionary": "a book or site of word meanings",
        "glossary": "a list of terms at the back of a book",
        "thesaurus": "a book of synonyms",
    },
    ["Tools confirm or correct guesses.", "Multiple-meaning words need checking."],
    "Which tool finds a synonym for 'big'?",
    "A thesaurus",
    "If you said glossary, it only covers that book's special terms.",
    [
        (
            "A glossary is found",
            ["at the back of a book", "on the cover", "in the middle"],
            0,
        ),
        (
            "Pronunciation is in",
            ["a dictionary", "a thesaurus", "a table of contents"],
            0,
        ),
        (
            "With multiple meanings, choose the one that",
            ["fits the sentence", "is listed first", "is longest"],
            0,
        ),
    ],
)

les(
    8,
    1,
    ["L.4.5", "L.5.5"],
    "Figurative language",
    "Words that mean more than they say.",
    "'It's raining cats and dogs.' Are animals falling?",
    [
        "Simile: compares using like or as",
        "Metaphor: compares without like or as",
        "Personification: gives human traits to things",
        "Idiom: a saying that isn't literal",
    ],
    [
        "Simile: 'as brave as a lion'.",
        "Metaphor: 'The classroom was a zoo.'",
        "Personification: 'The wind whispered.'",
    ],
    "Find and explain figurative language in a poem and a story.",
    "Ask what it really means.",
    "Find two idioms people say at home and explain them.",
    {
        "simile": "a comparison using like or as",
        "metaphor": "a direct comparison",
        "idiom": "a phrase with a non-literal meaning",
    },
    ["Authors use it to create pictures.", "Misreading it causes confusion."],
    "'Time is a thief.' What kind and what does it mean?",
    "Metaphor: time takes things away from us",
    "If you said simile, there's no like or as.",
    [
        ("'Her smile was like sunshine' is a", ["simile", "metaphor", "idiom"], 0),
        ("'The leaves danced' is", ["personification", "a simile", "a fact"], 0),
        ("'Break a leg' means", ["good luck", "get hurt", "run fast"], 0),
    ],
)

les(
    8,
    2,
    ["L.5.6", "L.6.6"],
    "Academic vocabulary",
    "Words every subject uses.",
    "'Analyze', 'compare', 'evidence'. You see these in math, science and history.",
    [
        "Academic words appear across subjects",
        "They often tell you what to do: analyze, describe, explain",
        "Learn their exact meaning",
        "Use them in your own writing",
    ],
    [
        "Analyze: break into parts to understand.",
        "Evaluate: judge the quality.",
        "Infer: figure out from evidence.",
    ],
    "Match academic verbs to tasks from different subjects.",
    "Know what the question asks you to do.",
    "Find three academic words in your homework and define them.",
    {
        "academic vocabulary": "words used across school subjects",
        "analyze": "examine the parts",
        "evaluate": "judge the value",
    },
    ["Misreading the task word loses points.", "These words help you write clearly."],
    "A question says 'compare'. What must you do?",
    "Show how things are alike (and often different)",
    "If you only described one thing, 'compare' needs at least two.",
    [
        ("'Explain' means", ["tell how or why", "list only", "draw"], 0),
        ("'Evaluate' means", ["judge", "copy", "count"], 0),
        ("Which is an academic word?", ["evidence", "yummy", "dude"], 0),
    ],
)

les(
    8,
    3,
    ["RI.6.1", "RL.6.2", "L.6.4"],
    "Putting the strategies together",
    "A full read of a new text.",
    "Here's a new article. Let's use everything from this module.",
    [
        "Preview: title, headings, purpose",
        "Read: track structure and key details",
        "Stop to infer and to check new words",
        "Finish: summary, main idea, theme or purpose",
    ],
    [
        "Preview shows a problem-solution structure.",
        "Context clue defines a new term.",
        "Final summary in two sentences.",
    ],
    "Read a new text with a strategy checklist and answer five questions with evidence.",
    "All the tools, one text.",
    "Use the checklist on a chapter from another class.",
    {
        "strategy": "a plan for reading",
        "checklist": "a list of steps",
        "independent": "on your own",
    },
    [
        "Strategies work best together.",
        "This is how you'll read in your regular class.",
    ],
    "Which comes first: preview or summary?",
    "Preview",
    "If you said summary, you summarize after reading, not before.",
    [
        ("Previewing includes", ["title and headings", "the last word", "nothing"], 0),
        (
            "After reading you should",
            ["summarize", "skip the end", "close the book"],
            0,
        ),
        (
            "When you meet a new word, try",
            ["context clues", "skipping the page", "stopping for good"],
            0,
        ),
    ],
)
