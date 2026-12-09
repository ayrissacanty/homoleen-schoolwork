# E4. Writing foundations (grades 2-8). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "E4",
    "subject": "ela",
    "grades": "2-8",
    "band": 1,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 45,
    "weekPlan": [
        "Complete sentences: subjects, predicates and fixing fragments",
        "Run-ons, compound sentences and sentence variety",
        "Capitals, end marks, commas and apostrophes",
        "The paragraph: topic sentence, supporting details and closing",
        "Transitions and elaborating with examples and explanation",
        "Planning: purpose, audience and organizers",
        "Writing a multi-paragraph informative piece",
        "Revising, editing and publishing",
    ],
    "olderReaders": "Grades 6 to 8 use the same sequence with grade-level topics and expect longer paragraphs (5 to 8 sentences) and a three- to five-paragraph final piece with a clear introduction and conclusion.",
    "preCheck": [
        {
            "q": "Which is a complete sentence?",
            "c": [
                "The dog barked at the mail carrier.",
                "Barked at the mail carrier.",
                "The dog at the door.",
            ],
            "a": 0,
            "lesson": "gap-e4-w1s1",
        },
        {
            "q": "Which is a run-on?",
            "c": [
                "I like soccer I play every day.",
                "I like soccer, and I play every day.",
                "I like soccer. I play every day.",
            ],
            "a": 0,
            "lesson": "gap-e4-w2s1",
        },
        {
            "q": "Which is punctuated correctly?",
            "c": [
                "We visited Ohio, Texas, and Maine.",
                "we visited ohio texas and maine",
                "We visited, Ohio Texas and Maine.",
            ],
            "a": 0,
            "lesson": "gap-e4-w3s1",
        },
        {
            "q": "Which is the best topic sentence for a paragraph about why dogs make good pets?",
            "c": [
                "Dogs make loyal and fun pets.",
                "My dog is named Max.",
                "Some dogs are brown.",
            ],
            "a": 0,
            "lesson": "gap-e4-w4s1",
        },
        {
            "q": "Which word is a transition?",
            "c": ["However", "Purple", "Jump"],
            "a": 0,
            "lesson": "gap-e4-w5s1",
        },
        {
            "q": "Learner writes three paragraphs on one topic, each with its own main point. Did they?",
            "c": ["Yes", "No"],
            "a": 0,
            "lesson": "gap-e4-w6s3",
        },
    ],
    "preCheckRule": "Give the five choice items, then a 10-minute writing sample on 'a place I know well'. Answer the last item from the sample. A learner starts at the first lesson whose item was missed.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "A sentence needs",
                "c": ["a subject and a predicate", "a comma", "at least ten words"],
                "a": 0,
            },
            {
                "q": "'Running down the hall.' is",
                "c": ["a fragment", "a complete sentence", "a run-on"],
                "a": 0,
            },
            {
                "q": "Fix: 'It was late we went home.'",
                "c": [
                    "It was late, so we went home.",
                    "It was late we, went home.",
                    "It was late we went, home.",
                ],
                "a": 0,
            },
            {
                "q": "Which is a compound sentence?",
                "c": [
                    "I studied, but the test was hard.",
                    "I studied hard.",
                    "Studying hard.",
                ],
                "a": 0,
            },
            {
                "q": "Which needs a capital letter?",
                "c": [
                    "the names of people and places",
                    "every noun",
                    "words after commas",
                ],
                "a": 0,
            },
            {
                "q": "The possessive of 'the dog' is",
                "c": ["the dog's", "the dogs", "the dogs's"],
                "a": 0,
            },
            {
                "q": "Which shows the correct comma use?",
                "c": [
                    "After lunch, we went outside.",
                    "After, lunch we went outside.",
                    "After lunch we, went outside.",
                ],
                "a": 0,
            },
            {
                "q": "A topic sentence",
                "c": [
                    "tells the main idea of the paragraph",
                    "ends the paragraph",
                    "lists every detail",
                ],
                "a": 0,
            },
            {
                "q": "Supporting details should",
                "c": [
                    "explain or prove the topic sentence",
                    "start a new topic",
                    "repeat the topic sentence",
                ],
                "a": 0,
            },
            {
                "q": "Which transition shows a contrast?",
                "c": ["On the other hand", "First", "For example"],
                "a": 0,
            },
            {
                "q": "Elaboration means",
                "c": [
                    "adding examples and explanation",
                    "making sentences shorter",
                    "removing details",
                ],
                "a": 0,
            },
            {
                "q": "Before writing, a planner should decide",
                "c": ["purpose and audience", "the font", "the page count only"],
                "a": 0,
            },
            {
                "q": "An introduction paragraph should",
                "c": [
                    "hook the reader and state the topic",
                    "list every fact",
                    "say 'the end'",
                ],
                "a": 0,
            },
            {
                "q": "Revising is mostly about",
                "c": ["ideas and organization", "spelling only", "handwriting"],
                "a": 0,
            },
            {
                "q": "Editing is mostly about",
                "c": [
                    "spelling, punctuation and grammar",
                    "changing the topic",
                    "adding a title",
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
    ["L.2.1f", "L.3.1i"],
    "Subjects and predicates",
    "Who or what, and what they do.",
    "'The puppy chased the ball.' Who did something? What did they do?",
    [
        "The subject is who or what the sentence is about",
        "The predicate tells what the subject does or is",
        "Every complete sentence has both",
        "It also starts with a capital and ends with a mark",
    ],
    [
        "Subject: The puppy. Predicate: chased the ball.",
        "Subject: My aunt. Predicate: is a nurse.",
        "Subject: The bright stars. Predicate: shone.",
    ],
    "Split ten sentences into subject and predicate with a line.",
    "Who or what, plus what they do.",
    "Write five sentences about your day and underline each subject.",
    {
        "subject": "who or what a sentence is about",
        "predicate": "what the subject does or is",
        "complete sentence": "a sentence with a subject and predicate that makes sense alone",
    },
    [
        "Clear sentences make writing easy to read.",
        "Every other writing skill builds on this.",
    ],
    "Find the subject: 'After school, my best friend rode her bike.'",
    "my best friend",
    "If you said 'After school', that tells when, not who.",
    [
        ("Subject of 'The tall tree fell.'", ["The tall tree", "fell", "tall"], 0),
        ("Predicate of 'Birds sing.'", ["sing", "Birds", "Birds sing"], 0),
        (
            "A complete sentence has",
            ["a subject and a predicate", "only a subject", "only a verb"],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["L.3.1i", "L.4.1f"],
    "Fixing fragments",
    "Add what's missing.",
    "'Under the bed.' What's missing?",
    [
        "A fragment is missing a subject, a predicate, or both",
        "Or it can't stand alone: 'Because it rained.'",
        "Fix by adding the missing part",
        "Or join it to a nearby sentence",
    ],
    [
        "'Under the bed.' becomes 'My shoes are under the bed.'",
        "'Because it rained.' becomes 'We stayed in because it rained.'",
        "'Ate the pizza.' becomes 'Leo ate the pizza.'",
    ],
    "Find and fix fragments in a short paragraph.",
    "Read it alone; does it make sense?",
    "Fix five fragments from a sheet.",
    {
        "fragment": "an incomplete sentence",
        "dependent clause": "a group of words that can't stand alone",
        "fix": "make complete",
    },
    ["Fragments confuse readers.", "Teachers and tests mark them as errors."],
    "Fix: 'When the bell rang.'",
    "For example: 'When the bell rang, we lined up.'",
    "If you left it alone, read it by itself; it leaves you waiting for more.",
    [
        (
            "Which is a fragment?",
            ["Jumping in puddles.", "Kids jump in puddles.", "We jumped."],
            0,
        ),
        (
            "'Because I was tired.' needs",
            ["another part", "nothing", "a question mark"],
            0,
        ),
        (
            "One way to fix a fragment is",
            ["add a subject or predicate", "add more commas", "make it shorter"],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["L.2.1f", "L.3.1h"],
    "Expanding sentences",
    "Add when, where, why and how.",
    "'The dog ran.' Can we make it paint a picture?",
    [
        "Start with a simple sentence",
        "Add details: who, what kind, when, where, why, how",
        "Use strong verbs and specific nouns",
        "Don't overload: keep it clear",
    ],
    [
        "The dog ran. becomes The muddy dog raced across the yard after the squirrel.",
        "She ate. becomes She gobbled her lunch before the bell.",
        "Strong verb: sprinted instead of ran fast.",
    ],
    "Expand five simple sentences with question cards.",
    "Answer when, where, why or how.",
    "Expand three boring sentences from an old piece of writing.",
    {
        "expand": "add details",
        "strong verb": "a precise action word",
        "specific noun": "an exact naming word",
    },
    ["Details make writing interesting.", "It builds sentence control."],
    "Expand: 'The bird sang.'",
    "For example: 'Early this morning, a tiny bird sang outside my window.'",
    "If you only added 'very', try answering when or where instead.",
    [
        (
            "Which is a stronger verb than 'walked slowly'?",
            ["strolled", "went", "moved"],
            0,
        ),
        ("Adding 'in the park' tells", ["where", "when", "why"], 0),
        ("Which is most specific?", ["golden retriever", "animal", "dog"], 0),
    ],
)

les(
    2,
    1,
    ["L.4.1f", "L.5.2a"],
    "Fixing run-ons",
    "Two sentences need a proper join.",
    "'I'm hungry I want a snack.' Where should we stop?",
    [
        "A run-on joins two sentences with no punctuation",
        "A comma splice joins them with only a comma",
        "Fix with a period",
        "Or a comma plus and, but, or, so",
    ],
    [
        "I'm hungry. I want a snack.",
        "I'm hungry, so I want a snack.",
        "Comma splice: I'm hungry, I want a snack.",
    ],
    "Fix eight run-ons two different ways each.",
    "Two thoughts need a period or a joiner.",
    "Check a page of your own writing for run-ons.",
    {
        "run-on": "two sentences joined without correct punctuation",
        "comma splice": "two sentences joined with only a comma",
        "conjunction": "a joining word",
    },
    ["Run-ons are the most common writing error.", "Fixing them makes writing clear."],
    "Fix: 'The game ended we cheered.'",
    "The game ended, and we cheered. (or two sentences)",
    "If you added only a comma, that's a comma splice. Add 'and' or use a period.",
    [
        (
            "Which is a comma splice?",
            [
                "It rained, we stayed in.",
                "It rained, so we stayed in.",
                "It rained. We stayed in.",
            ],
            0,
        ),
        (
            "A run-on can be fixed with",
            ["a period", "an extra noun", "a capital in the middle"],
            0,
        ),
        (
            "Which joiner fits? 'I was tired, ___ I went to bed.'",
            ["so", "but", "or"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["L.3.1h", "L.5.1a"],
    "Compound and complex sentences",
    "Joining ideas on purpose.",
    "Short sentences are choppy. Let's combine.",
    [
        "Compound: two sentences joined with , and / , but / , so",
        "Complex: one sentence plus a dependent part: because, when, although, if",
        "Comma after a dependent part at the start",
        "Combine ideas that belong together",
    ],
    [
        "Compound: I studied, but I forgot the answer.",
        "Complex: Although I studied, I forgot the answer.",
        "Complex: We left when the rain stopped.",
    ],
    "Combine choppy pairs into compound and complex sentences.",
    "Join related ideas with the right word.",
    "Combine three pairs of short sentences from your writing.",
    {
        "compound sentence": "two complete sentences joined",
        "complex sentence": "a sentence with a dependent clause",
        "FANBOYS": "for, and, nor, but, or, yet, so",
    },
    ["Variety makes writing flow.", "Joining words show how ideas connect."],
    "Combine with 'because': 'We cancelled the picnic. It was raining.'",
    "We cancelled the picnic because it was raining.",
    "If you wrote 'Because it was raining.' alone, that's a fragment. Keep both parts together.",
    [
        (
            "Which is complex?",
            [
                "When it snows, school closes.",
                "It snows and school closes.",
                "It snows.",
            ],
            0,
        ),
        (
            "Compound sentences use a comma and",
            ["a conjunction", "a question mark", "nothing"],
            0,
        ),
        ("Which word starts a dependent part?", ["although", "and", "the"], 0),
    ],
)

les(
    2,
    3,
    ["L.4.3a", "L.5.3a"],
    "Sentence variety",
    "Mix lengths and beginnings.",
    "Listen: 'I went. I saw. I left. I ate.' How does that sound?",
    [
        "Use short, medium and long sentences",
        "Start sentences different ways",
        "Begin with a time, place or -ing word sometimes",
        "Read aloud to hear the rhythm",
    ],
    [
        "Start with time: 'At noon, the sky darkened.'",
        "Start with place: 'Behind the barn, a fox waited.'",
        "Short sentence for effect: 'Then silence.'",
    ],
    "Revise a paragraph where every sentence starts with 'I'.",
    "Vary length and openings.",
    "Revise a paragraph to change at least three sentence openings.",
    {
        "sentence variety": "using different kinds of sentences",
        "opening": "how a sentence begins",
        "rhythm": "how writing sounds",
    },
    ["Varied sentences keep readers interested.", "It shows writing skill."],
    "Rewrite with a new opening: 'I went to the beach after school.'",
    "After school, I went to the beach.",
    "If it still starts with 'I', move the time or place to the front.",
    [
        ("Starting 'At dawn, ...' begins with", ["a time", "a place", "a person"], 0),
        (
            "A paragraph where every sentence starts with 'The' needs",
            ["variety", "more 'The'", "nothing"],
            0,
        ),
        (
            "A very short sentence can add",
            ["emphasis", "confusion always", "nothing"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["L.2.2", "L.3.2", "L.4.2"],
    "Capitals and end marks",
    "Start strong, end right.",
    "What gets a capital letter? Let's list them.",
    [
        "Capitalize the first word of a sentence and 'I'",
        "Capitalize names of people, places, days, months, titles",
        "End with a period, question mark or exclamation point",
        "Don't capitalize ordinary nouns",
    ],
    ["On Monday, Aunt Rosa flew to Chicago.", "Did you see the game?", "We won!"],
    "Correct a paragraph with twelve capital and end-mark errors.",
    "Names and starts get capitals.",
    "Write five sentences with a person, a place and a day.",
    {
        "proper noun": "the name of a specific person, place or thing",
        "end mark": "punctuation at the end of a sentence",
        "capital": "an uppercase letter",
    },
    [
        "Capitals and end marks are the first things readers notice.",
        "They make writing look finished.",
    ],
    "Fix: 'my cousin lives in texas'",
    "My cousin lives in Texas.",
    "If you kept 'texas' lowercase, it's the name of a place.",
    [
        ("Which needs a capital?", ["friday", "pencil", "tree"], 0),
        (
            "'Where are you going' needs",
            ["a question mark", "a period", "an exclamation point"],
            0,
        ),
        (
            "Which is correct?",
            ["My dad and I went.", "my Dad and i went.", "My Dad And I went."],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["L.3.2b", "L.4.2c", "L.5.2a"],
    "Commas",
    "Lists, introductions and joining.",
    "Commas tell readers to take a breath. Where do they go?",
    [
        "Between items in a list",
        "After an introductory word or phrase",
        "Before a joining word in a compound sentence",
        "In dates and addresses",
    ],
    [
        "We need eggs, milk, and bread.",
        "After dinner, we played cards.",
        "I called, but no one answered.",
    ],
    "Add commas to ten sentences and say which rule applies.",
    "Lists, intros, joins.",
    "Write a sentence for each comma rule.",
    {
        "comma": "a mark for a short pause",
        "series": "a list of three or more",
        "introductory phrase": "words at the start before the main sentence",
    },
    ["Commas prevent confusion.", "'Let's eat, Grandma' vs 'Let's eat Grandma'."],
    "Add commas: 'Yes I packed socks shirts and shoes.'",
    "Yes, I packed socks, shirts, and shoes.",
    "If you missed the comma after 'Yes', an introductory word needs one.",
    [
        (
            "Which is correct?",
            ["Red, blue, and green", "Red blue, and, green", "Red, blue and, green"],
            0,
        ),
        (
            "Comma after an intro phrase:",
            [
                "In the morning, we ran.",
                "In the, morning we ran.",
                "In the morning we, ran.",
            ],
            0,
        ),
        (
            "Date with correct comma:",
            ["July 4, 1776", "July, 4 1776", "July 4 1776,"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["L.2.2c", "L.3.2d", "L.4.1g"],
    "Apostrophes and commonly confused words",
    "Its or it's, their or there.",
    "Is it 'its' or 'it's'? Let's settle it for good.",
    [
        "Apostrophes show possession: the cat's toy",
        "Or a contraction: do not = don't",
        "it's = it is; its = belonging to it",
        "there (place), their (belonging), they're (they are)",
    ],
    [
        "The dog wagged its tail. It's a sunny day.",
        "Their house is over there; they're home now.",
        "The girls' room (plural possessive).",
    ],
    "Choose the right word in fifteen sentences.",
    "Say the long form to check.",
    "Make flash cards for its/it's and there/their/they're.",
    {
        "possessive": "showing ownership",
        "contraction": "two words shortened with an apostrophe",
        "homophone": "words that sound alike but differ",
    },
    ["These errors are noticed in every grade and job.", "A quick check fixes them."],
    "Choose: '(Its / It's) going to rain.'",
    "It's",
    "If you chose 'Its', try 'It is going to rain'. It works, so use It's.",
    [
        ("'They're' means", ["they are", "belonging to them", "in that place"], 0),
        (
            "The toy belonging to one baby:",
            ["the baby's toy", "the babys toy", "the babies' toy"],
            0,
        ),
        ("'The bird built ___ nest.'", ["its", "it's", "its'"], 0),
    ],
)

les(
    4,
    1,
    ["W.2.2", "W.3.2a"],
    "Topic sentences",
    "Tell the reader what's coming.",
    "Here are five sentences about recycling. Which should go first?",
    [
        "A topic sentence states the main idea of a paragraph",
        "It's general enough to cover the details",
        "It's specific enough to have a point",
        "It usually comes first",
    ],
    [
        "Too broad: 'There are many things.'",
        "Too narrow: 'Cans are aluminum.'",
        "Just right: 'Recycling saves resources and money.'",
    ],
    "Write topic sentences for three groups of details.",
    "One sentence that covers the paragraph.",
    "Write a topic sentence about your favourite season.",
    {
        "topic sentence": "the sentence that states a paragraph's main idea",
        "general": "broad",
        "specific": "exact",
    },
    ["Readers rely on topic sentences.", "Teachers look for them first."],
    "Details: puppies need food, walks and vet visits. Topic sentence?",
    "Taking care of a puppy is a big responsibility.",
    "If you wrote 'Puppies need food', that's only one detail.",
    [
        (
            "A topic sentence",
            [
                "states the main idea",
                "is the last sentence always",
                "is a question only",
            ],
            0,
        ),
        (
            "Which is too broad?",
            [
                "Things are interesting.",
                "Soccer builds teamwork.",
                "Our garden grows tomatoes.",
            ],
            0,
        ),
        ("Topic sentences usually come", ["first", "last", "in the middle"], 0),
    ],
)

les(
    4,
    2,
    ["W.3.2b", "W.4.2b"],
    "Supporting details",
    "Facts, reasons and examples.",
    "We have a topic sentence. Now let's prove it.",
    [
        "Each detail supports the topic sentence",
        "Use facts, reasons, examples or description",
        "Usually three or more details",
        "Cut details that don't fit",
    ],
    [
        "Topic: Recycling saves resources. Detail: one recycled can saves enough energy to run a TV for three hours.",
        "Example: our school collected 500 bottles.",
        "Cut: 'I like the colour green.'",
    ],
    "Sort details as supporting or off-topic, then write a paragraph.",
    "Every detail backs up the topic.",
    "Add three supporting details to last lesson's topic sentence.",
    {
        "supporting detail": "a sentence that backs up the main idea",
        "off-topic": "not related to the main idea",
        "fact": "something that can be proven",
    },
    ["Details are the meat of writing.", "Off-topic details confuse readers."],
    "Topic: Exercise is good for kids. Which detail fits: 'It makes muscles stronger' or 'My bike is red'?",
    "It makes muscles stronger",
    "If you chose 'My bike is red', it doesn't show why exercise is good.",
    [
        (
            "Supporting details should",
            ["back up the topic sentence", "start new topics", "be opinions only"],
            0,
        ),
        (
            "Which can be a supporting detail?",
            ["an example", "a new topic", "a title"],
            0,
        ),
        ("An off-topic detail should be", ["cut", "moved to the start", "repeated"], 0),
    ],
)

les(
    4,
    3,
    ["W.3.2d", "W.4.2e"],
    "Closing sentences and a full paragraph",
    "Wrap it up.",
    "How should a paragraph end so it doesn't just stop?",
    [
        "A closing sentence restates or wraps up the main idea",
        "Use different words from the topic sentence",
        "It can add a final thought",
        "Topic, details, closing: a complete paragraph",
    ],
    [
        "Topic: Recycling saves resources. Closing: Every can we recycle makes a difference.",
        "Not: 'That's all.'",
        "Final thought: 'So next time, think before you toss it.'",
    ],
    "Write a complete paragraph using a paragraph planner.",
    "Open, support, close.",
    "Write a full paragraph about a hobby.",
    {
        "closing sentence": "a sentence that wraps up a paragraph",
        "restate": "say again in new words",
        "paragraph": "a group of sentences about one idea",
    },
    [
        "Paragraphs are the building blocks of all writing.",
        "A strong ending sticks with readers.",
    ],
    "Topic: 'Gardening is relaxing.' Write a closing sentence.",
    "For example: 'Time in the garden helps me slow down and enjoy the day.'",
    "If you wrote 'The end', give a final thought that wraps up the idea.",
    [
        (
            "A closing sentence",
            ["wraps up the main idea", "starts a new topic", "is always a question"],
            0,
        ),
        (
            "A paragraph has",
            ["a topic sentence, details and a closing", "only details", "only a title"],
            0,
        ),
        (
            "A closing should use",
            [
                "different words from the topic sentence",
                "the exact same words",
                "no words",
            ],
            0,
        ),
    ],
)

les(
    5,
    1,
    ["W.3.2c", "W.4.2c"],
    "Transitions",
    "Words that connect ideas.",
    "Without transitions, writing feels like a list. Let's add the glue.",
    [
        "Order: first, next, then, finally",
        "Adding: also, in addition, another",
        "Example: for example, for instance",
        "Contrast: however, on the other hand",
    ],
    [
        "First, mix the flour. Next, add eggs.",
        "Dogs are loyal. In addition, they're fun.",
        "Cats are calm. However, they can be shy.",
    ],
    "Add transitions to a choppy paragraph.",
    "Pick the transition that matches the link.",
    "Highlight transitions in an article.",
    {
        "transition": "a word or phrase that connects ideas",
        "contrast": "showing a difference",
        "sequence": "order",
    },
    ["Transitions guide the reader.", "They show how ideas relate."],
    "Add a transition: 'Bikes are cheap. ___, they don't pollute.'",
    "In addition (or Also)",
    "If you used 'However', that shows contrast, but both sentences are positives.",
    [
        ("Which shows contrast?", ["However", "Also", "First"], 0),
        ("Which introduces an example?", ["For instance", "Finally", "Unlike"], 0),
        ("Which shows order?", ["Next", "However", "Similarly"], 0),
    ],
)

les(
    5,
    2,
    ["W.4.2b", "W.5.2b"],
    "Elaboration",
    "Explain your details.",
    "'Dogs are good pets because they're loyal.' Why does loyalty matter?",
    [
        "Add an example after a detail",
        "Explain why it matters or how it works",
        "Use 'This means...' or 'This shows...'",
        "Aim for two sentences of elaboration per detail",
    ],
    [
        "Detail: Dogs are loyal. Example: My dog waits by the door every day. Explanation: This means you always have a friend.",
        "Detail: Recess helps focus. Explanation: A break lets your brain rest.",
        "Numbers and quotes add power.",
    ],
    "Elaborate on three bare details using an example-explain frame.",
    "Detail, example, explain.",
    "Elaborate two details in a piece you've written.",
    {
        "elaborate": "add more information and explanation",
        "explanation": "telling why or how",
        "example": "a specific case",
    },
    [
        "Elaboration is what makes writing convincing.",
        "It's what raises writing scores.",
    ],
    "Elaborate: 'Reading is important.'",
    "For example: 'Reading builds vocabulary. This means you can understand harder texts in every class.'",
    "If you repeated 'Reading is important', add an example or a reason instead.",
    [
        (
            "Elaboration adds",
            ["examples and explanation", "more commas", "a new topic"],
            0,
        ),
        (
            "'This shows...' helps",
            ["explain a detail", "end the essay", "list items"],
            0,
        ),
        (
            "Which is elaboration of 'Plants need sun'?",
            [
                "Without sunlight, they can't make food.",
                "Plants are green.",
                "I like plants.",
            ],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["W.4.2d", "L.5.3a"],
    "Precise language",
    "The exact word.",
    "'The food was good.' Good how?",
    [
        "Replace vague words: good, nice, thing, stuff",
        "Use specific nouns and verbs",
        "Use domain words when writing about a subject",
        "Don't overdo fancy words",
    ],
    [
        "Good becomes crispy, spicy or sweet.",
        "Thing becomes tool, idea or reason.",
        "Science: 'evaporate' instead of 'go away'.",
    ],
    "Replace vague words in a paragraph with precise ones.",
    "Say exactly what you mean.",
    "Circle vague words in a draft and replace three.",
    {
        "vague": "not exact",
        "precise": "exact",
        "domain-specific word": "a word for a particular subject",
    },
    ["Precise words make writing clear.", "Graders reward word choice."],
    "Replace 'nice': 'It was a nice day.'",
    "For example: 'It was a warm, breezy day.'",
    "If you used 'great', that's still vague. Describe what made it that way.",
    [
        ("Which is most precise?", ["sprinted", "went", "moved"], 0),
        ("Which word is vague?", ["stuff", "hammer", "volcano"], 0),
        ("A domain word for science writing:", ["photosynthesis", "thing", "nice"], 0),
    ],
)

les(
    6,
    1,
    ["W.4.4", "W.5.4"],
    "Purpose and audience",
    "Why and for whom?",
    "Would you write to the principal the same way you text a friend?",
    [
        "Purpose: inform, explain, persuade or tell a story",
        "Audience: who will read it",
        "Purpose and audience shape tone and word choice",
        "Decide both before writing",
    ],
    [
        "Inform classmates about volcanoes: clear and factual.",
        "Persuade the principal: polite and reasoned.",
        "Story for little kids: simple and fun.",
    ],
    "Rewrite one message for three different audiences.",
    "Know why and for whom before you start.",
    "Write a two-sentence note to a grandparent and to a friend about the same news.",
    {
        "purpose": "the reason for writing",
        "audience": "the readers",
        "tone": "the attitude of the writing",
    },
    ["Fitting the audience gets results.", "It's how real-world writing works."],
    "Purpose and audience: a letter asking the city for a crosswalk.",
    "Persuade; city officials",
    "If you said entertain, the letter wants the city to act.",
    [
        ("A recipe's purpose is to", ["explain how", "persuade", "entertain"], 0),
        (
            "Writing to a principal needs a",
            ["polite, formal tone", "jokey tone", "texting style"],
            0,
        ),
        (
            "Decide purpose and audience",
            ["before writing", "after publishing", "never"],
            0,
        ),
    ],
)

les(
    6,
    2,
    ["W.4.5", "W.5.5"],
    "Brainstorming and choosing a focus",
    "From a big topic to one point.",
    "'Animals' is huge. How do we make it something we can write about?",
    [
        "List or web ideas fast",
        "Pick the one you know or care about most",
        "Narrow it to a focus you can cover",
        "Write a one-sentence focus",
    ],
    [
        "Animals, then ocean animals, then how octopuses hide.",
        "Sports, then basketball, then why practice matters.",
        "Focus: 'Octopuses use colour, shape and ink to hide.'",
    ],
    "Web three broad topics and narrow each to a focus.",
    "Narrow until it fits.",
    "Narrow a topic you're interested in and write a focus sentence.",
    {
        "brainstorm": "list ideas quickly",
        "focus": "the specific point of a piece",
        "narrow": "make more specific",
    },
    ["Broad topics lead to shallow writing.", "A focus guides every paragraph."],
    "Narrow 'food' to a writing focus.",
    "For example: 'How tortillas are made by hand.'",
    "If you wrote 'foods I like', narrow to one food and one idea.",
    [
        (
            "Which focus is narrow enough?",
            ["How bees make honey", "Insects", "Nature"],
            0,
        ),
        (
            "Brainstorming should be",
            ["fast and open", "slow and perfect", "skipped"],
            0,
        ),
        ("A focus sentence", ["states the point", "lists sources", "is a title"], 0),
    ],
)

les(
    6,
    3,
    ["W.3.2a", "W.4.2a"],
    "Graphic organizers",
    "Plan the paragraphs before writing.",
    "Let's build the skeleton before the body.",
    [
        "Pick an organizer that fits: web, outline, boxes",
        "Introduction box: hook and focus",
        "Body boxes: one main point each with details",
        "Conclusion box: wrap up",
    ],
    [
        "Outline: I. Intro, II. Colour, III. Shape, IV. Ink, V. Conclusion.",
        "Each body box has 2-3 details.",
        "Organizer notes are short phrases.",
    ],
    "Fill an organizer for the focus chosen last lesson.",
    "Plan first, write second.",
    "Finish your organizer at home.",
    {
        "outline": "an ordered plan of points",
        "graphic organizer": "a visual planning tool",
        "body paragraph": "a middle paragraph with one main point",
    },
    ["Planning prevents rambling.", "It makes drafting faster."],
    "How many main points for a three-body-paragraph piece?",
    "Three",
    "If you said one, each body paragraph gets its own main point.",
    [
        ("Organizer notes should be", ["short phrases", "full paragraphs", "blank"], 0),
        (
            "The introduction box holds",
            ["a hook and focus", "every detail", "the conclusion"],
            0,
        ),
        (
            "Each body paragraph covers",
            ["one main point", "every point", "no point"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["W.4.2a", "W.5.2a"],
    "Introductions",
    "Hook, background, focus.",
    "How do you get someone to keep reading?",
    [
        "Hook: a question, fact, quote or short scene",
        "Background: a sentence or two of context",
        "Focus: say what the piece will explain",
        "Keep it short",
    ],
    [
        "Hook: 'Imagine changing colour in a blink.'",
        "Background: 'Octopuses live in every ocean.'",
        "Focus: 'They hide using colour, shape and ink.'",
    ],
    "Write three different hooks and choose the best.",
    "Hook them, then tell them where you're going.",
    "Write an introduction for your organizer.",
    {
        "hook": "an opening that grabs attention",
        "background": "information that sets up the topic",
        "thesis": "the main point of a piece",
    },
    ["First impressions count.", "A clear focus guides the reader."],
    "Write a question hook about recycling.",
    "For example: 'What if the can in your hand could become a bike?'",
    "If your hook was 'This essay is about recycling', try a question or a surprising fact.",
    [
        (
            "Which is a hook?",
            [
                "Did you know sharks are older than trees?",
                "This is my essay.",
                "The end.",
            ],
            0,
        ),
        (
            "The focus sentence in the intro",
            ["tells what the piece will explain", "is the conclusion", "is optional"],
            0,
        ),
        (
            "An introduction should be",
            ["short and focused", "the longest part", "a list of facts"],
            0,
        ),
    ],
)

les(
    7,
    2,
    ["W.4.2b", "W.5.2c"],
    "Body paragraphs",
    "One point each, well supported.",
    "Turn each organizer box into a full paragraph.",
    [
        "Start with a topic sentence for the point",
        "Add details and elaboration",
        "Use transitions inside and between paragraphs",
        "End each paragraph cleanly",
    ],
    [
        "Topic: 'First, octopuses change colour.'",
        "Detail and elaboration: special skin cells.",
        "Transition to next: 'Colour isn't their only trick.'",
    ],
    "Draft two body paragraphs from the organizer.",
    "One point per paragraph.",
    "Draft your third body paragraph.",
    {
        "draft": "a first version",
        "transition sentence": "a sentence linking paragraphs",
        "indent": "start a paragraph a little to the right",
    },
    ["Body paragraphs carry the content.", "Clear organization is easy to follow."],
    "What should the first sentence of a body paragraph do?",
    "State that paragraph's main point",
    "If you started with a detail, readers won't know the point yet.",
    [
        (
            "Each body paragraph should",
            ["focus on one point", "cover all points", "be one sentence"],
            0,
        ),
        ("Linking paragraphs uses", ["transitions", "titles", "lists"], 0),
        ("Elaboration goes", ["after details", "in the title", "nowhere"], 0),
    ],
)

les(
    7,
    3,
    ["W.4.2e", "W.5.2e"],
    "Conclusions",
    "Wrap up and leave a thought.",
    "How do we end without just stopping?",
    [
        "Restate the focus in new words",
        "Sum up the main points briefly",
        "End with a final thought: why it matters, a call to action, or a question",
        "Don't add new information",
    ],
    [
        "Restate: 'Octopuses are masters of disguise.'",
        "Final thought: 'Next time you see one, look closely.'",
        "Not: 'That's all I know.'",
    ],
    "Write a conclusion and compare with a partner's.",
    "Restate, sum up, final thought.",
    "Finish your full draft with a conclusion.",
    {
        "conclusion": "the final paragraph",
        "restate": "say again differently",
        "call to action": "asking the reader to do something",
    },
    ["Endings stick with readers.", "A strong close finishes the argument."],
    "Should a conclusion bring up a brand-new fact?",
    "No",
    "If you said yes, new facts belong in the body; the conclusion wraps up.",
    [
        (
            "A conclusion should",
            ["restate the focus", "add new topics", "repeat the intro word for word"],
            0,
        ),
        (
            "Which is a final thought?",
            ["So recycle that can.", "That's all.", "The end."],
            0,
        ),
        ("A conclusion sums up", ["the main points", "every detail", "nothing"], 0),
    ],
)

les(
    8,
    1,
    ["W.4.5", "W.5.5"],
    "Revising",
    "Make the ideas stronger.",
    "Revising isn't fixing spelling. It's re-seeing the writing.",
    [
        "Add: missing details or examples",
        "Remove: off-topic or repeated sentences",
        "Move: put ideas in a better order",
        "Substitute: replace weak words",
    ],
    [
        "Add an example to a thin paragraph.",
        "Remove a sentence about your cousin in an octopus essay.",
        "Swap 'good' for 'clever'.",
    ],
    "Revise a draft using the ARMS checklist with a partner.",
    "Add, remove, move, substitute.",
    "Make three revisions to your draft.",
    {
        "revise": "improve ideas and organization",
        "ARMS": "add, remove, move, substitute",
        "peer review": "feedback from a classmate",
    },
    ["First drafts are never final.", "Revising is where writing gets good."],
    "A paragraph has one detail and no example. What ARMS step?",
    "Add",
    "If you said substitute, the paragraph needs more, not different words.",
    [
        (
            "Revising focuses on",
            ["ideas and organization", "spelling only", "handwriting"],
            0,
        ),
        (
            "ARMS stands for",
            [
                "add, remove, move, substitute",
                "always read more slowly",
                "a reading method",
            ],
            0,
        ),
        (
            "An off-topic sentence should be",
            ["removed", "added to", "moved to the title"],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["L.4.2", "L.5.2", "W.5.5"],
    "Editing",
    "Clean up the conventions.",
    "Now we hunt for small errors.",
    [
        "Check capitals",
        "Check punctuation",
        "Check spelling",
        "Check sentences: fragments and run-ons",
    ],
    [
        "COPS: capitals, organization, punctuation, spelling.",
        "Read aloud to catch run-ons.",
        "Read backwards to catch spelling.",
    ],
    "Edit your own draft, then a partner's, with COPS.",
    "COPS before you publish.",
    "Edit your final draft one more time at home.",
    {
        "edit": "fix errors in conventions",
        "conventions": "rules of capitals, punctuation, spelling and grammar",
        "proofread": "read carefully for errors",
    },
    ["Errors distract readers from good ideas.", "Clean writing looks professional."],
    "Edit: 'my friend and me went to the park on saturday'",
    "My friend and I went to the park on Saturday.",
    "If you missed 'me' to 'I', try it alone: 'me went' doesn't work.",
    [
        ("Editing focuses on", ["conventions", "the main idea", "the topic"], 0),
        ("Reading aloud helps catch", ["run-ons", "fonts", "titles"], 0),
        ("COPS includes", ["spelling", "colour", "pictures"], 0),
    ],
)

les(
    8,
    3,
    ["W.4.6", "W.5.6", "SL.5.4"],
    "Publishing and next steps",
    "Share it, then set a goal.",
    "Your piece is ready. Let's share it.",
    [
        "Make a clean final copy, typed or neat",
        "Add a title",
        "Share aloud or post it",
        "Set one writing goal from feedback",
    ],
    [
        "Title: 'Masters of Disguise'.",
        "Author's chair reading.",
        "Goal: 'Use more transitions between paragraphs.'",
    ],
    "Publish and share; peers give a star and a wish.",
    "Share it, then grow.",
    "Share your piece with a family member and ask for one compliment and one suggestion.",
    {
        "publish": "share a final version",
        "title": "a name for a piece",
        "goal": "what to work on next",
    },
    ["Real audiences make writing matter.", "Goals keep improvement going in class."],
    "Write a writing goal for next quarter.",
    "For example: 'I will elaborate every detail with an example.'",
    "If your goal was 'write better', make it specific.",
    [
        (
            "Before publishing you should",
            ["revise and edit", "skip the title", "remove paragraphs"],
            0,
        ),
        ("A good writing goal is", ["specific", "vague", "impossible"], 0),
        (
            "Publishing means",
            ["sharing a final version", "the first draft", "brainstorming"],
            0,
        ),
    ],
)
