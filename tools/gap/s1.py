# S1. Science practices (grades 3-8). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "S1",
    "subject": "science",
    "grades": "3-8",
    "band": 2,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 45,
    "weekPlan": [
        "Observing, inferring and asking questions",
        "Testable questions and hypotheses",
        "Variables and planning a fair test",
        "Measuring: tools, units and repeated trials",
        "Recording data in tables",
        "Graphing data: bar graphs and line graphs",
        "Analyzing results and drawing conclusions",
        "Claim, evidence and reasoning; sharing and revising explanations",
    ],
    "preCheck": [
        {
            "q": "Which is an observation?",
            "c": [
                "The leaf is green and has jagged edges.",
                "The plant is sad.",
                "The plant must be old.",
            ],
            "a": 0,
            "lesson": "gap-s1-w1s1",
        },
        {
            "q": "Which question can be tested with an experiment?",
            "c": [
                "Does salt water freeze faster than fresh water?",
                "Why is the sky pretty?",
                "Which colour is nicest?",
            ],
            "a": 0,
            "lesson": "gap-s1-w2s1",
        },
        {
            "q": "Testing whether fertilizer helps plants grow, the plants should all get",
            "c": ["the same water and light", "different water and light", "no water"],
            "a": 0,
            "lesson": "gap-s1-w3s2",
        },
        {
            "q": "Which unit measures volume of a liquid?",
            "c": ["milliliters", "grams", "centimeters"],
            "a": 0,
            "lesson": "gap-s1-w4s1",
        },
        {
            "q": "Showing plant height each day over two weeks, the best graph is",
            "c": ["a line graph", "a pie chart", "no graph"],
            "a": 0,
            "lesson": "gap-s1-w6s2",
        },
        {
            "q": "A conclusion should be based on",
            "c": ["the data", "what you hoped", "a guess"],
            "a": 0,
            "lesson": "gap-s1-w7s2",
        },
    ],
    "preCheckRule": "Give the six items, then watch the learner set up a simple ramp-and-toy-car test. A learner starts at the first lesson whose item they missed; all right and a fair setup skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "An inference is",
                "c": [
                    "an explanation based on observations",
                    "something seen directly",
                    "a measurement",
                ],
                "a": 0,
            },
            {
                "q": "A hypothesis is",
                "c": [
                    "a testable prediction with a reason",
                    "a final answer",
                    "a list of materials",
                ],
                "a": 0,
            },
            {
                "q": "The variable you change on purpose is the",
                "c": [
                    "independent variable",
                    "dependent variable",
                    "controlled variable",
                ],
                "a": 0,
            },
            {
                "q": "The variable you measure is the",
                "c": ["dependent variable", "independent variable", "constant"],
                "a": 0,
            },
            {
                "q": "Controlled variables are",
                "c": ["kept the same", "changed every trial", "ignored"],
                "a": 0,
            },
            {
                "q": "Why repeat trials?",
                "c": [
                    "to make results more reliable",
                    "to waste time",
                    "to change the variable",
                ],
                "a": 0,
            },
            {
                "q": "Which tool measures mass?",
                "c": ["a balance", "a thermometer", "a ruler"],
                "a": 0,
            },
            {
                "q": "In a data table, the independent variable usually goes in",
                "c": ["the left column", "the title", "a footnote"],
                "a": 0,
            },
            {
                "q": "On a line graph, the independent variable goes on the",
                "c": ["x-axis", "y-axis", "title"],
                "a": 0,
            },
            {
                "q": "Trials: 10, 12, 11 seconds. The mean is",
                "c": ["11 seconds", "33 seconds", "12 seconds"],
                "a": 0,
            },
            {
                "q": "A trend in data is",
                "c": ["a general pattern", "one odd result", "the title"],
                "a": 0,
            },
            {
                "q": "If results don't support the hypothesis, a scientist",
                "c": ["reports it and may test again", "changes the data", "hides it"],
                "a": 0,
            },
            {
                "q": "In CER, the reasoning",
                "c": [
                    "explains why the evidence supports the claim",
                    "lists the materials",
                    "states the question",
                ],
                "a": 0,
            },
            {
                "q": "Which is a source of error?",
                "c": [
                    "starting the timer late",
                    "using the same cups",
                    "measuring carefully",
                ],
                "a": 0,
            },
            {
                "q": "Scientists share results so others can",
                "c": ["check and repeat them", "copy homework", "ignore them"],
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
    ["NGSS SEP 1", "NGSS SEP 3"],
    "Observations",
    "Use your senses, report what's there.",
    "Look at this mystery object. Tell me only what you can see, feel, hear or smell.",
    [
        "Observations use the senses",
        "Qualitative: describe qualities (colour, texture)",
        "Quantitative: use numbers (5 cm, 30 grams)",
        "Observations don't include guesses",
    ],
    [
        "Qualitative: the rock is grey and rough.",
        "Quantitative: the rock has a mass of 120 g.",
        "Not an observation: the rock is from a volcano.",
    ],
    "Observation stations: record five observations at each of four objects.",
    "Describe what's there, not what you think.",
    "Observe a plant or pet for five minutes and record ten observations.",
    {
        "observation": "information gathered with the senses",
        "qualitative": "described with words",
        "quantitative": "described with numbers",
    },
    [
        "All science starts with careful observing.",
        "Good observations lead to good questions.",
    ],
    "Is 'The apple is red and 8 cm wide' qualitative, quantitative or both?",
    "Both",
    "If you said only qualitative, '8 cm' is a number, so it's quantitative too.",
    [
        (
            "Which is quantitative?",
            ["The water is 22 degrees C.", "The water is clear.", "The water is nice."],
            0,
        ),
        (
            "Which is NOT an observation?",
            ["The bird is hungry.", "The bird is blue.", "The bird chirped 3 times."],
            0,
        ),
        ("Observations use", ["the senses", "guesses", "opinions"], 0),
    ],
)

les(
    1,
    2,
    ["NGSS SEP 6"],
    "Inferences",
    "Explain what you observe.",
    "The ground is wet and there are puddles. What might have happened?",
    [
        "An inference explains observations",
        "It uses observations plus what you know",
        "More than one inference may fit",
        "Inferences can be tested",
    ],
    [
        "Observation: wet ground. Inference: it rained.",
        "Another inference: a sprinkler was on.",
        "Test: check the weather report.",
    ],
    "Footprint puzzle: list observations, then propose inferences.",
    "Observe first, then explain.",
    "Make one observation and two possible inferences about something at home.",
    {
        "inference": "an explanation based on observations",
        "evidence": "observations that support an idea",
        "test": "a way to check an idea",
    },
    [
        "Science moves from what we see to why.",
        "Knowing several inferences can fit keeps us open-minded.",
    ],
    "Observation: the cookie jar is empty and there are crumbs on the dog's nose. Inference?",
    "The dog ate the cookies",
    "If you said 'the jar is empty', that's the observation; explain it.",
    [
        (
            "An inference is",
            ["an explanation of observations", "a direct observation", "a unit"],
            0,
        ),
        ("Can more than one inference fit?", ["Yes", "No"], 0),
        ("'The candle got shorter' is", ["an observation", "an inference"], 0),
    ],
)

les(
    1,
    3,
    ["NGSS SEP 1"],
    "Asking scientific questions",
    "Wonder, then sharpen.",
    "Why do some things float? Let's turn that wonder into questions we can investigate.",
    [
        "Start with 'I notice... I wonder...'",
        "Scientific questions can be answered with evidence",
        "Not science: questions of opinion or value",
        "Sort questions: research, observe or test",
    ],
    [
        "I notice ice floats. I wonder if all ice floats in all liquids.",
        "Not science: Which drink tastes best?",
        "Testable: Does salt change how fast ice melts?",
    ],
    "Generate twenty questions about a phenomenon and sort them.",
    "Turn wonder into evidence-based questions.",
    "Write five 'I wonder' questions about your kitchen.",
    {
        "scientific question": "a question answerable with evidence",
        "phenomenon": "an event we can observe",
        "investigate": "study carefully",
    },
    ["Questions drive investigations.", "Sorting saves time on dead ends."],
    "Is 'Which pet is the cutest?' a scientific question?",
    "No, it's an opinion",
    "If you said yes, ask what evidence could answer it; it depends on taste.",
    [
        (
            "Which is scientific?",
            [
                "How does temperature affect dissolving speed?",
                "Is blue the best colour?",
                "Should I eat pizza?",
            ],
            0,
        ),
        (
            "'I notice... I wonder...' helps",
            ["generate questions", "make conclusions", "graph data"],
            0,
        ),
        (
            "Scientific questions are answered with",
            ["evidence", "opinions", "votes"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["NGSS SEP 1", "NGSS SEP 3"],
    "Testable questions",
    "Change one thing, measure one thing.",
    "'Does the height of a ramp affect how far a car rolls?' Why is that testable?",
    [
        "A testable question names what you change",
        "And what you measure",
        "Pattern: How does ___ affect ___?",
        "It must be safe and doable",
    ],
    [
        "How does ramp height affect roll distance?",
        "How does water temperature affect sugar dissolving time?",
        "Not testable here: How did the universe begin?",
    ],
    "Rewrite ten wonder questions as testable questions.",
    "How does what you change affect what you measure?",
    "Write three testable questions you could do at home.",
    {
        "testable question": "a question answered by an experiment",
        "measure": "find an amount with a tool",
        "affect": "change or influence",
    },
    ["Testable questions lead to experiments.", "They make results clear."],
    "Make testable: 'Do plants like music?'",
    "For example: 'How does playing music affect bean plant height over two weeks?'",
    "If you kept 'like', name what you can measure, like height.",
    [
        (
            "A testable question names",
            ["what you change and measure", "only your opinion", "the answer"],
            0,
        ),
        (
            "Which is testable?",
            [
                "How does paper type affect plane flight distance?",
                "Why are planes cool?",
                "Who invented planes?",
            ],
            0,
        ),
        (
            "'How does ___ affect ___?' first blank is",
            ["what you change", "what you measure", "the title"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["NGSS SEP 3"],
    "Writing a hypothesis",
    "If, then, because.",
    "Before we test, what do you predict, and why?",
    [
        "A hypothesis is a testable prediction",
        "Format: If ___, then ___, because ___",
        "The 'because' gives scientific reasoning",
        "It can be supported or not supported",
    ],
    [
        "If the ramp is higher, then the car will roll farther, because it gains more speed.",
        "If water is warmer, then sugar dissolves faster, because particles move faster.",
        "Not a hypothesis: 'The car is cool.'",
    ],
    "Write hypotheses for five testable questions.",
    "If, then, because.",
    "Write a hypothesis for one of your home questions.",
    {
        "hypothesis": "a testable prediction with a reason",
        "prediction": "what you expect to happen",
        "supported": "agreed with by the data",
    },
    ["Hypotheses focus the test.", "Even a wrong hypothesis teaches something."],
    "Write a hypothesis: How does light affect plant growth?",
    "If plants get more light, then they will grow taller, because they use light to make food.",
    "If you skipped 'because', add a reason based on what you know.",
    [
        ("A hypothesis must be", ["testable", "proven already", "an opinion"], 0),
        ("The 'because' part gives", ["a reason", "the results", "the title"], 0),
        (
            "If data disagree with a hypothesis, it is",
            ["not supported", "a failure of science", "deleted"],
            0,
        ),
    ],
)

les(
    2,
    3,
    ["NGSS SEP 3", "NGSS SEP 8"],
    "Safety and materials",
    "Plan to be safe.",
    "Before any investigation: goggles, gloves, or none? Let's decide.",
    [
        "Read the steps before starting",
        "Wear goggles with liquids, heat or flying parts",
        "Never taste or smell chemicals directly",
        "Clean up and wash hands",
    ],
    [
        "Vinegar and baking soda: goggles.",
        "Hot water: adult help, mitts.",
        "Glass: report breaks, don't touch.",
    ],
    "Safety scenario cards: decide what's needed and why.",
    "Safety first, every time.",
    "Make a safety checklist for a home experiment.",
    {
        "goggles": "eye protection",
        "procedure": "the steps of an investigation",
        "materials": "the items needed",
    },
    ["Safe habits prevent injuries.", "Labs require them in every grade."],
    "You spill a liquid on the table. What should you do?",
    "Tell the adult and follow cleanup directions",
    "If you'd wipe it with your hand, it might be harmful; tell an adult first.",
    [
        (
            "Wear goggles when",
            ["working with liquids or heat", "reading a book", "drawing"],
            0,
        ),
        ("Should you taste lab materials?", ["No", "Yes"], 0),
        (
            "After the lab you should",
            ["wash your hands", "leave everything out", "skip cleanup"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["NGSS SEP 3", "MS-ETS1-3"],
    "Independent and dependent variables",
    "What you change and what you measure.",
    "In our ramp test, what are we changing? What are we measuring?",
    [
        "Independent variable: what you change on purpose",
        "Dependent variable: what you measure",
        "The dependent depends on the independent",
        "Only one independent variable at a time",
    ],
    [
        "Ramp: independent = height; dependent = distance.",
        "Plants: independent = light hours; dependent = height.",
        "Dissolving: independent = temperature; dependent = time.",
    ],
    "Identify variables in eight experiment descriptions.",
    "Change one, measure one.",
    "Name the variables in one of your home questions.",
    {
        "independent variable": "the variable you change",
        "dependent variable": "the variable you measure",
        "variable": "a factor that can change",
    },
    ["Clear variables make clear results.", "Every lab report asks for them."],
    "Testing if paper towel brand affects how much water it soaks up. Independent variable?",
    "Paper towel brand",
    "If you said water soaked up, that's what you measure: the dependent variable.",
    [
        (
            "What you measure is the",
            ["dependent variable", "independent variable", "control"],
            0,
        ),
        (
            "How many independent variables per test?",
            ["one", "three", "as many as you like"],
            0,
        ),
        (
            "Testing sleep hours and test scores, sleep hours is",
            ["independent", "dependent"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["NGSS SEP 3"],
    "Controlled variables and fair tests",
    "Keep everything else the same.",
    "If one car is heavier, is the ramp test fair?",
    [
        "Controlled variables stay the same in every trial",
        "A fair test changes only the independent variable",
        "List what must stay the same",
        "Unfair tests can't show cause",
    ],
    [
        "Ramp: same car, same surface, same release.",
        "Plants: same soil, water, pot, seed type.",
        "Unfair: different cars and different heights.",
    ],
    "Find what's unfair in five experiment stories and fix them.",
    "Only one thing changes.",
    "List the controlled variables for your home question.",
    {
        "controlled variable": "a factor kept the same",
        "fair test": "a test that changes only one variable",
        "constant": "something that doesn't change",
    },
    ["Fair tests let you say what caused the result.", "Unfair tests mislead."],
    "Testing which ball bounces highest. Name two controlled variables.",
    "Drop height and floor surface",
    "If you named the ball type, that's what you're changing.",
    [
        ("Controlled variables are", ["kept the same", "measured", "changed"], 0),
        ("A test changing two things at once is", ["unfair", "fair", "better"], 0),
        (
            "Testing fertilizer, plants should get the same",
            ["water", "fertilizer amount", "nothing"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["NGSS SEP 3", "MS-ETS1-4"],
    "Control groups and writing a procedure",
    "Compare to normal; write steps anyone can follow.",
    "How do we know fertilizer helped if we don't have plants without it?",
    [
        "A control group gets no change, for comparison",
        "Procedures are numbered steps",
        "Include amounts and times",
        "Someone else should be able to repeat it",
    ],
    [
        "Control: plants with no fertilizer.",
        "Step 3: Add 50 mL of water at 9 a.m. daily.",
        "Vague: 'Water it some.'",
    ],
    "Write a procedure for the ramp test and swap to test clarity.",
    "Clear steps, with a control to compare.",
    "Write a full procedure for a home investigation.",
    {
        "control group": "the group with no change",
        "procedure": "numbered steps",
        "replicate": "repeat an investigation",
    },
    [
        "Controls show what 'normal' looks like.",
        "Clear procedures make science repeatable.",
    ],
    "Testing whether music helps plants grow. What's the control group?",
    "Plants grown without music",
    "If you said plants with loud music, that's a test group; the control has no change.",
    [
        (
            "A control group",
            ["gets no change", "gets the most change", "is skipped"],
            0,
        ),
        (
            "Which step is clearer?",
            ["Add 20 mL of water.", "Add some water.", "Water it."],
            0,
        ),
        ("A good procedure lets others", ["repeat it", "guess it", "skip steps"], 0),
    ],
)

les(
    4,
    1,
    ["NGSS SEP 3", "5.MD.1"],
    "Measuring with tools and units",
    "The right tool, the right unit.",
    "How would you measure the length of a pencil, the mass of an apple and the temperature of water?",
    [
        "Length: ruler or meter stick (cm, m)",
        "Mass: balance (g, kg)",
        "Volume: graduated cylinder (mL, L)",
        "Temperature: thermometer (degrees C)",
    ],
    ["Pencil: 17.5 cm.", "Apple: 150 g.", "Water: 250 mL at 20 degrees C."],
    "Measurement stations with each tool; record with units.",
    "Always write the unit.",
    "Measure three things at home with a ruler or measuring cup.",
    {
        "metric system": "the measurement system scientists use",
        "mass": "the amount of matter",
        "volume": "the space something takes up",
    },
    [
        "Scientists worldwide use metric units.",
        "A number without a unit is meaningless.",
    ],
    "Which tool measures the volume of water?",
    "A graduated cylinder",
    "If you said a balance, that measures mass.",
    [
        ("Mass is measured in", ["grams", "milliliters", "meters"], 0),
        ("A thermometer measures", ["temperature", "length", "mass"], 0),
        ("1 meter = ", ["100 centimeters", "10 centimeters", "1,000 centimeters"], 0),
    ],
)

les(
    4,
    2,
    ["NGSS SEP 3", "NGSS SEP 5"],
    "Reading scales precisely",
    "Read at eye level, to the smallest mark.",
    "Two people read the same cylinder and got 42 and 45 mL. Why?",
    [
        "Read at eye level",
        "For liquids, read the bottom of the curve (meniscus)",
        "Know what each small mark is worth",
        "Record to the smallest marked unit",
    ],
    [
        "Meniscus read at 42 mL.",
        "A ruler with mm marks: 12.3 cm.",
        "Thermometer marks every 2 degrees.",
    ],
    "Read ten pictured scales and record values.",
    "Eye level, smallest mark.",
    "Read a measuring cup at eye level and at an angle; compare.",
    {
        "meniscus": "the curve at a liquid's surface",
        "scale": "marks on a tool",
        "precision": "how exact a measurement is",
    },
    ["Small reading errors add up.", "Precise data is trustworthy."],
    "Marks on a cylinder are every 2 mL. The liquid is halfway between 40 and 42. Reading?",
    "41 mL",
    "If you said 40, look halfway between the marks.",
    [
        (
            "Read a graduated cylinder at the",
            ["bottom of the meniscus", "top of the curve", "very top of the cylinder"],
            0,
        ),
        ("Read scales at", ["eye level", "an angle", "from above"], 0),
        ("Precision means", ["how exact", "how fast", "how big"], 0),
    ],
)

les(
    4,
    3,
    ["NGSS SEP 5", "6.SP.3"],
    "Repeated trials and averages",
    "One try isn't enough.",
    "My car went 120 cm, then 95 cm, then 118 cm. Which is right?",
    [
        "Do at least three trials",
        "Repeated trials reduce the effect of errors",
        "Find the mean: add, then divide by the number of trials",
        "Note any outliers",
    ],
    [
        "120 + 118 + 122 = 360; 360 / 3 = 120 cm.",
        "Outlier: 95 when others are near 120.",
        "Recheck or explain outliers.",
    ],
    "Run three ramp trials and calculate the mean.",
    "Repeat, then average.",
    "Time three tries of a task and find the mean.",
    {
        "trial": "one run of a test",
        "mean": "the average",
        "outlier": "a value far from the others",
    },
    ["Repeating makes results reliable.", "Means smooth out small errors."],
    "Trials: 8, 10, 12 seconds. Mean?",
    "10 seconds",
    "If you said 30, divide the total by the number of trials.",
    [
        (
            "Why repeat trials?",
            ["to make results reliable", "to change variables", "to finish faster"],
            0,
        ),
        ("Mean of 4, 6, 8", ["6", "18", "8"], 0),
        ("Trials 20, 21, 19, 45. The outlier is", ["45", "20", "19"], 0),
    ],
)

les(
    5,
    1,
    ["NGSS SEP 4"],
    "Building a data table",
    "Organize before you collect.",
    "Where should we write our ramp results so they're easy to read?",
    [
        "Title the table",
        "Independent variable in the first column",
        "Dependent variable with units in the next columns",
        "Add columns for each trial and the mean",
    ],
    [
        "Columns: Ramp height (cm) | Trial 1 (cm) | Trial 2 | Trial 3 | Mean.",
        "Rows: 10, 20, 30 cm.",
        "Units in headers, not in every cell.",
    ],
    "Design tables for three experiments before collecting data.",
    "Independent left, dependent right, units in headers.",
    "Make a data table for your home investigation.",
    {
        "data table": "an organized grid for data",
        "column": "a vertical list",
        "header": "the label at the top of a column",
    },
    ["Tables prevent lost or confused data.", "They make graphing easy."],
    "Where does 'Temperature (degrees C)' go in a dissolving test table?",
    "The first column (independent variable)",
    "If you put it last, the variable you change goes first.",
    [
        ("Units should go in", ["the column headers", "nowhere", "the title only"], 0),
        (
            "The first column usually holds",
            ["the independent variable", "the mean", "notes"],
            0,
        ),
        ("Tables should have", ["a title", "no labels", "only numbers"], 0),
    ],
)

les(
    5,
    2,
    ["NGSS SEP 3", "NGSS SEP 4"],
    "Collecting data carefully",
    "Record right away, record everything.",
    "Why not just remember the numbers and write them later?",
    [
        "Record data immediately",
        "Write what you see, even surprises",
        "Note anything that went wrong",
        "Never erase: cross out with one line",
    ],
    [
        "Trial 2: car hit the wall, crossed out and redone.",
        "Note: room was warmer on day 2.",
        "Raw data stays in your notebook.",
    ],
    "Collect ramp data with a partner using roles: tester, timer, recorder.",
    "Record now, record honestly.",
    "Collect data for your home investigation.",
    {
        "raw data": "data as first recorded",
        "notebook": "a record of an investigation",
        "honest": "truthful, not changed",
    },
    ["Honest data is the core of science.", "Notes explain odd results later."],
    "You make a mistake writing a number. What do you do?",
    "Cross it out with one line and write the correct value",
    "If you'd erase it, scientists keep a record of every change.",
    [
        (
            "Record data",
            ["right away", "at the end of the week", "only if it's good"],
            0,
        ),
        ("Surprising results should be", ["recorded", "thrown out", "hidden"], 0),
        (
            "Fix a mistake by",
            ["crossing out with one line", "erasing completely", "using a new page"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["NGSS SEP 4", "NGSS SEP 8"],
    "Lab notebooks",
    "Your science diary.",
    "A scientist in 50 years should understand your notebook. What must be in it?",
    [
        "Date every entry",
        "Question, hypothesis, procedure",
        "Data tables and observations",
        "Sketches with labels",
    ],
    [
        "Entry: Dec 3, ramp test, trial data, labelled diagram.",
        "Sketch with arrows and labels.",
        "Reflection: what I'd change next time.",
    ],
    "Set up a notebook entry for the class investigation.",
    "If it's not written, it didn't happen.",
    "Write a full notebook entry for your home investigation.",
    {
        "lab notebook": "a record of investigations",
        "sketch": "a simple labelled drawing",
        "reflection": "thinking about what happened",
    },
    ["Notebooks let others check your work.", "They help you write reports later."],
    "What should a sketch always include?",
    "Labels",
    "If you drew it beautifully but without labels, others won't know what the parts are.",
    [
        ("Every notebook entry needs", ["a date", "a cover", "colours"], 0),
        ("Sketches should be", ["labelled", "artistic only", "skipped"], 0),
        (
            "A reflection says",
            ["what you'd change", "the materials list", "the date"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["NGSS SEP 4", "3.MD.3"],
    "Bar graphs",
    "Compare categories.",
    "Which paper towel brand soaked up the most water? Let's see it at a glance.",
    [
        "Use bar graphs for categories",
        "Categories on the x-axis; measurement on the y-axis",
        "Label axes with units; title the graph",
        "Even intervals on the scale",
    ],
    [
        "Brands A, B, C on the x-axis; mL absorbed on the y-axis.",
        "Scale by 10s: 0, 10, 20, 30.",
        "Title: Water Absorbed by Paper Towel Brand.",
    ],
    "Graph a provided data set as a bar graph.",
    "Categories across, amounts up.",
    "Make a bar graph of your family's favourite fruits.",
    {
        "bar graph": "a graph comparing categories with bars",
        "axis": "a reference line on a graph",
        "interval": "the step between scale numbers",
    },
    ["Graphs show patterns faster than tables.", "Choosing the right graph matters."],
    "What goes on the y-axis in a bar graph of brand vs mL absorbed?",
    "mL absorbed",
    "If you put brands, they're categories and go on the x-axis.",
    [
        (
            "Bar graphs are best for",
            ["comparing categories", "change over time", "parts of a whole"],
            0,
        ),
        ("Scale intervals should be", ["even", "random", "skipped"], 0),
        ("A graph needs", ["a title and axis labels", "only bars", "colours only"], 0),
    ],
)

les(
    6,
    2,
    ["NGSS SEP 4", "5.G.2"],
    "Line graphs",
    "Show change.",
    "How did the plant's height change each day?",
    [
        "Use line graphs for continuous change, often over time",
        "Independent variable on the x-axis",
        "Dependent variable on the y-axis",
        "Plot points, then connect them",
    ],
    [
        "Day (x) vs height in cm (y).",
        "Temperature (x) vs dissolving time (y).",
        "A rising line shows increase.",
    ],
    "Graph plant-growth data as a line graph and describe the shape.",
    "x is what you change, y is what you measure.",
    "Track and graph a daily temperature for a week.",
    {
        "line graph": "a graph showing change with connected points",
        "x-axis": "the horizontal axis",
        "y-axis": "the vertical axis",
    },
    ["Line graphs reveal trends.", "Math and science graphs use the same rules."],
    "Graphing ramp height vs distance, which goes on the x-axis?",
    "Ramp height",
    "If you said distance, that's what you measure: the y-axis.",
    [
        (
            "Line graphs are best for",
            ["change over time", "categories", "parts of a whole"],
            0,
        ),
        (
            "The x-axis holds the",
            ["independent variable", "dependent variable", "title"],
            0,
        ),
        ("A line going down shows", ["a decrease", "an increase", "no change"], 0),
    ],
)

les(
    6,
    3,
    ["NGSS SEP 4", "6.SP.5"],
    "Reading graphs",
    "What's the story?",
    "This graph has a lot to say. Let's read it like a sentence.",
    [
        "Read the title and axes first",
        "Find the trend: up, down, flat, or up then flat",
        "Find highest and lowest points",
        "Look for outliers",
    ],
    [
        "As temperature rises, dissolving time falls.",
        "Growth rises quickly then levels off.",
        "One point far off the line: outlier.",
    ],
    "Write a two-sentence description for five graphs.",
    "Title, axes, trend, details.",
    "Find a graph in a newspaper or site and describe it.",
    {
        "trend": "the general direction of data",
        "level off": "stop increasing",
        "interpret": "explain meaning",
    },
    ["Graphs are everywhere: news, health, sports.", "Reading them is a life skill."],
    "A graph of exercise minutes vs heart rate slopes upward. What's the trend?",
    "More exercise, higher heart rate",
    "If you said heart rate goes down, check the direction: up to the right means both increase.",
    [
        (
            "First thing to read on a graph",
            ["title and axes", "the last point", "colours"],
            0,
        ),
        ("A flat line shows", ["no change", "increase", "decrease"], 0),
        ("A point far from the rest is", ["an outlier", "the trend", "the title"], 0),
    ],
)

les(
    7,
    1,
    ["NGSS SEP 4", "6.SP.2"],
    "Finding patterns in data",
    "What changed together?",
    "Look at our table. What happens to distance as height goes up?",
    [
        "Compare the independent and dependent variables",
        "Describe the pattern: as ___ increases, ___ increases or decreases",
        "Check whether it's consistent",
        "Patterns don't always prove cause",
    ],
    [
        "As ramp height increases, distance increases.",
        "As temperature increases, dissolving time decreases.",
        "Ice cream sales and sunburns rise together: both caused by sunny days.",
    ],
    "Describe patterns in six data tables.",
    "As one changes, how does the other change?",
    "Find a pattern in data you collected.",
    {
        "pattern": "a regular relationship",
        "correlation": "variables changing together",
        "cause": "something that makes another thing happen",
    },
    [
        "Patterns lead to conclusions.",
        "Knowing correlation isn't cause avoids mistakes.",
    ],
    "Heights 10, 20, 30 cm; distances 50, 100, 150 cm. Pattern?",
    "As height increases, distance increases",
    "If you said no pattern, compare each pair: distance doubles and triples with height.",
    [
        (
            "'As X increases, Y decreases' describes",
            ["a pattern", "a hypothesis", "a material"],
            0,
        ),
        (
            "Things changing together always means one causes the other.",
            ["True", "False"],
            1,
        ),
        (
            "In a fair test, a pattern suggests",
            ["the independent variable affects the dependent", "nothing", "bad data"],
            0,
        ),
    ],
)

les(
    7,
    2,
    ["NGSS SEP 6", "NGSS SEP 7"],
    "Drawing conclusions",
    "Answer the question with the data.",
    "So, does ramp height affect distance? What do our data say?",
    [
        "Restate the question",
        "Answer it using data",
        "Say if the hypothesis was supported",
        "Give specific numbers",
    ],
    [
        "The higher the ramp, the farther the car went: 50 cm at 10 cm height, 150 cm at 30 cm. The hypothesis was supported.",
        "Not a conclusion: 'It was fun.'",
        "If not supported: say so.",
    ],
    "Write conclusions for the class investigation.",
    "Answer with the data.",
    "Write a conclusion for your home investigation.",
    {
        "conclusion": "an answer to the question based on data",
        "supported": "agreed with by data",
        "specific": "exact, with numbers",
    },
    ["Conclusions show what you learned.", "Using numbers makes them convincing."],
    "Hypothesis: warmer water dissolves sugar faster. Data: 20 C took 60 s; 60 C took 20 s. Supported?",
    "Yes",
    "If you said no, compare times: warmer water took less time.",
    [
        ("A conclusion should include", ["data", "feelings", "the materials list"], 0),
        (
            "If data don't match the hypothesis, say it was",
            ["not supported", "proven", "wrong to test"],
            0,
        ),
        (
            "Which is a conclusion?",
            [
                "Plants with more light grew 5 cm taller.",
                "Plants are fun.",
                "We used pots.",
            ],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["NGSS SEP 7", "MS-ETS1-3"],
    "Error and improving the investigation",
    "What could be better?",
    "No experiment is perfect. Where might ours have gone wrong?",
    [
        "Sources of error: timing, measuring, uncontrolled variables",
        "Error is not the same as a mistake you can ignore",
        "Suggest specific improvements",
        "More trials, better tools, clearer steps",
    ],
    [
        "Timer started late: use a sensor or video.",
        "Floor was uneven in one spot: use a board.",
        "Only two trials: do five.",
    ],
    "List errors and improvements for three investigations.",
    "Name the error, suggest a fix.",
    "Write two improvements for your home investigation.",
    {
        "source of error": "something that makes data less accurate",
        "improvement": "a change to make it better",
        "accuracy": "closeness to the true value",
    },
    ["Honest scientists explain limits.", "Improvements lead to better tests."],
    "Name one source of error in timing a toy car by hand.",
    "Human reaction time starting or stopping the timer",
    "If you said 'the car was blue', that doesn't affect measurement.",
    [
        (
            "Which is a source of error?",
            [
                "reading the cylinder at an angle",
                "using the same ramp",
                "repeating trials",
            ],
            0,
        ),
        ("A good improvement is", ["specific", "vague", "'do better'"], 0),
        ("More trials improve", ["reliability", "the hypothesis", "nothing"], 0),
    ],
)

les(
    8,
    1,
    ["NGSS SEP 6", "NGSS SEP 7"],
    "Claim, evidence and reasoning in science",
    "Explain the why.",
    "Our claim: higher ramps make cars go farther. How do we convince someone?",
    [
        "Claim: answers the question",
        "Evidence: specific data",
        "Reasoning: science ideas explaining why the evidence supports the claim",
        "Reasoning links to concepts like energy or force",
    ],
    [
        "Claim: higher ramps make cars roll farther.",
        "Evidence: 50 cm at 10 cm height, 150 cm at 30 cm.",
        "Reasoning: higher ramps give the car more energy as it rolls down, so it travels farther.",
    ],
    "Write CER for two investigations.",
    "Claim, data, science reasons.",
    "Write a CER for your home investigation.",
    {
        "claim": "an answer to the question",
        "evidence": "data supporting a claim",
        "reasoning": "a science explanation linking evidence and claim",
    },
    [
        "CER is how scientists argue.",
        "Every middle and high school science class uses it.",
    ],
    "Evidence: ice in salt water melted in 8 min, plain water 12 min. Claim?",
    "Salt makes ice melt faster",
    "If your claim was 'ice melts', make it answer the question about salt.",
    [
        ("Reasoning uses", ["science ideas", "opinions", "the title"], 0),
        ("Evidence should be", ["specific data", "a guess", "the question"], 0),
        ("The claim", ["answers the question", "lists materials", "is the title"], 0),
    ],
)

les(
    8,
    2,
    ["NGSS SEP 7", "NGSS SEP 8"],
    "Peer review and argument",
    "Check each other's science.",
    "Scientists check each other. Let's review a classmate's CER.",
    [
        "Is the claim clear?",
        "Is the evidence specific and enough?",
        "Does the reasoning use science ideas?",
        "Give respectful, specific feedback",
    ],
    [
        "Feedback: 'Add the actual distances.'",
        "Feedback: 'Explain why salt matters.'",
        "Respond: revise or explain with evidence.",
    ],
    "Peer review CERs with a checklist; revise your own.",
    "Question the evidence, respect the scientist.",
    "Revise your CER after feedback.",
    {
        "peer review": "checking by other scientists",
        "critique": "careful judgment",
        "revise": "improve based on feedback",
    },
    ["Science improves through critique.", "It builds communication skills."],
    "Give useful feedback: 'Plants grew more in light.'",
    "For example: 'How much more? Add the heights.'",
    "If you said 'good job', add something specific to improve.",
    [
        ("Good feedback is", ["specific and respectful", "vague", "rude"], 0),
        (
            "Peer review checks",
            ["claim, evidence and reasoning", "handwriting", "colours"],
            0,
        ),
        ("After feedback you", ["revise", "give up", "ignore it"], 0),
    ],
)

les(
    8,
    3,
    ["NGSS SEP 8"],
    "Sharing results",
    "Tell the world what you found.",
    "Let's present our investigation as a mini science conference.",
    [
        "Share question, hypothesis, method, data, conclusion",
        "Use a graph as your main visual",
        "Explain errors and next steps",
        "Answer questions with evidence",
    ],
    [
        "Poster with a graph in the centre.",
        "Two-minute talk following the sections.",
        "Next step: test different surfaces.",
    ],
    "Present investigations; audience asks one question each.",
    "Question, method, data, conclusion, next step.",
    "Explain your home investigation to someone and answer their questions.",
    {
        "present": "share with an audience",
        "visual": "a picture, graph or diagram",
        "next step": "what to investigate next",
    },
    [
        "Sharing lets others repeat and build on work.",
        "This hands you back to class ready for labs.",
    ],
    "What's the best main visual for showing results?",
    "A labelled graph",
    "If you said a photo of the setup, it's helpful but the graph shows the results.",
    [
        (
            "Presentations should include",
            ["data and conclusion", "only pictures", "only the title"],
            0,
        ),
        ("Explaining errors shows", ["honesty", "failure", "nothing"], 0),
        ("A next step is", ["a new question to test", "the title", "the materials"], 0),
    ],
)
