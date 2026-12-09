# M3. Fractions and decimals (grades 3-5). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "M3",
    "subject": "math",
    "grades": "3-5",
    "band": 1,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 40,
    "weekPlan": [
        "Fractions as equal parts, unit fractions and fractions on a number line",
        "Equivalent fractions and comparing fractions",
        "Adding and subtracting fractions and mixed numbers with like denominators",
        "Multiplying a fraction by a whole number; adding and subtracting with unlike denominators",
        "Fraction word problems, fractions as division, multiplying fractions",
        "Multiplication as scaling, mixed-number products, dividing with unit fractions",
        "Decimal fractions: tenths, hundredths, thousandths and comparing decimals",
        "Rounding, adding, subtracting, multiplying and dividing decimals",
    ],
    "preCheck": [
        {
            "q": "Which fraction shows 3 of 8 equal parts shaded?",
            "c": ["8/3", "3/8", "3/5"],
            "a": 1,
            "lesson": "gap-m3-w1s2",
        },
        {
            "q": "Which fraction is equal to 1/2?",
            "c": ["2/3", "3/6", "2/5"],
            "a": 1,
            "lesson": "gap-m3-w2s1",
        },
        {
            "q": "Which is greater, 3/4 or 5/8?",
            "c": ["3/4", "5/8", "They are equal"],
            "a": 0,
            "lesson": "gap-m3-w2s3",
        },
        {
            "q": "2/5 + 1/5 =",
            "c": ["3/10", "3/5", "2/25"],
            "a": 1,
            "lesson": "gap-m3-w3s2",
        },
        {
            "q": "1/2 + 1/3 =",
            "c": ["2/5", "5/6", "1/6"],
            "a": 1,
            "lesson": "gap-m3-w4s3",
        },
        {
            "q": "2/3 x 3/4 =",
            "c": ["6/12, which is 1/2", "5/7", "8/9"],
            "a": 0,
            "lesson": "gap-m3-w5s3",
        },
        {
            "q": "Which decimal is greater, 0.4 or 0.35?",
            "c": ["0.35", "0.4", "They are equal"],
            "a": 1,
            "lesson": "gap-m3-w7s2",
        },
        {
            "q": "2.5 + 1.75 =",
            "c": ["3.80", "4.25", "1.00"],
            "a": 1,
            "lesson": "gap-m3-w8s2",
        },
    ],
    "preCheckRule": "Each item points to the lesson that teaches it. A learner starts at the first lesson whose item they missed and skips any later lesson whose item they got right, unless the checkpoint shows the gap again.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Where does 2/3 go on a number line from 0 to 1 cut into thirds?",
                "c": ["At the first mark", "At the second mark", "At 1"],
                "a": 1,
            },
            {"q": "Which fraction equals 4/6?", "c": ["2/3", "4/12", "6/4"], "a": 0},
            {
                "q": "Put in order from least to greatest: 1/2, 3/8, 5/6",
                "c": ["3/8, 1/2, 5/6", "1/2, 3/8, 5/6", "5/6, 1/2, 3/8"],
                "a": 0,
            },
            {"q": "3 1/4 - 1 3/4 =", "c": ["2 2/4", "1 2/4", "1 1/4"], "a": 1},
            {"q": "5 x 2/3 =", "c": ["10/15", "10/3, which is 3 1/3", "7/3"], "a": 1},
            {"q": "3/4 - 1/6 =", "c": ["2/2", "7/12", "1/2"], "a": 1},
            {
                "q": "Four friends share 3 pizzas equally. How much does each get?",
                "c": ["4/3 pizza", "3/4 pizza", "1/7 pizza"],
                "a": 1,
            },
            {"q": "2/5 x 3/4 =", "c": ["6/20, which is 3/10", "5/9", "8/15"], "a": 0},
            {
                "q": "Without multiplying, is 3/4 x 12 more or less than 12?",
                "c": ["More", "Less", "The same"],
                "a": 1,
            },
            {"q": "1/3 divided by 4 =", "c": ["4/3", "1/12", "3/4"], "a": 1},
            {"q": "6 divided by 1/2 =", "c": ["3", "12", "1/12"], "a": 1},
            {"q": "Which decimal is 47/100?", "c": ["4.7", "0.47", "0.047"], "a": 1},
            {
                "q": "Which is greatest: 0.6, 0.58, 0.605?",
                "c": ["0.6", "0.58", "0.605"],
                "a": 2,
            },
            {
                "q": "Round 3.468 to the nearest hundredth.",
                "c": ["3.46", "3.47", "3.5"],
                "a": 1,
            },
            {"q": "4.2 - 1.75 =", "c": ["2.45", "3.53", "2.55"], "a": 0},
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
        dict(
            w=w,
            s=s,
            std=std,
            title=title,
            blurb=blurb,
            intro=intro,
            points=points,
            examples=examples,
            practice=practice,
            wrap=wrap,
            homework=homework,
            glossary=glossary,
            whys=whys,
            try_q=try_q,
            try_a=try_a,
            ifline=ifline,
            quiz=quiz,
        )
    )


# Week 1
les(
    1,
    1,
    ["3.NF.1"],
    "Equal parts and unit fractions",
    "A unit fraction is one of the equal parts of a whole.",
    "If I cut a sandwich into 4 pieces and one piece is huge, did I make fourths?",
    [
        "Fractions need equal parts of one whole",
        "The bottom number tells how many equal parts make the whole",
        "One of those parts is a unit fraction, written 1 over that number",
        "More equal parts means each part is smaller",
    ],
    [
        "A pizza cut into 6 equal slices: one slice is 1/6.",
        "A rope cut into 3 equal lengths: one length is 1/3.",
        "1/8 is smaller than 1/4, because 8 pieces share the same whole.",
    ],
    "Fold paper strips into halves, fourths and eighths. Label one part of each strip.",
    "Fractions start with equal parts. One part is a unit fraction.",
    "Fold a napkin or sheet of paper into 4 equal parts and label one part 1/4.",
    {
        "unit fraction": "one equal part of a whole",
        "denominator": "number of equal parts",
        "whole": "the one thing being shared",
    },
    [
        "Every other fraction is built from unit fractions.",
        "Equal parts make fair shares.",
    ],
    "A cake is cut into 5 equal pieces. What fraction is one piece?",
    "1/5",
    "If you said 1/4 is smaller than 1/8 because 4 is smaller, picture the pizza: cut into 8, every slice gets thinner.",
    [
        ("A shape is cut into 3 equal parts. One part is", ["1/3", "3/1", "1/2"], 0),
        ("Which unit fraction is the biggest piece?", ["1/10", "1/6", "1/2"], 2),
        ("A shape cut into 4 unequal parts shows fourths.", ["True", "False"], 1),
    ],
)

les(
    1,
    2,
    ["3.NF.1"],
    "Building fractions from unit fractions",
    "3/4 means three pieces that are each 1/4.",
    "If one piece is 1/4 of a granola bar, what do three pieces make?",
    [
        "The top number counts how many unit fractions we have",
        "a/b means a copies of 1/b",
        "When the top equals the bottom, we have one whole",
        "A top number bigger than the bottom means more than one whole",
    ],
    [
        "3/4 = 1/4 + 1/4 + 1/4.",
        "5/5 is one whole: all five fifths.",
        "7/4 is seven fourths, which is one whole and 3/4 more.",
    ],
    "Shade fraction strips to show 2/3, 5/6 and 4/4. Write each as a sum of unit fractions.",
    "The numerator counts the unit fractions we have.",
    "Draw 3/8 of a rectangle and write it as a sum of unit fractions.",
    {
        "numerator": "how many parts we have",
        "fraction": "a number of equal parts",
        "copies": "the same piece repeated",
    },
    [
        "Counting unit fractions makes adding fractions make sense later.",
        "It explains why 4/4 is 1.",
    ],
    "Write 4/6 as a sum of unit fractions.",
    "1/6 + 1/6 + 1/6 + 1/6",
    "If you wrote 4/6 as 1/4 + 1/6, remember every piece is the same size: four pieces that are each one sixth.",
    [
        ("5/8 is how many copies of 1/8?", ["8", "5", "3"], 1),
        ("Which fraction equals one whole?", ["6/6", "1/6", "6/1"], 0),
        ("1/3 + 1/3 =", ["2/6", "2/3", "1/6"], 1),
    ],
)

les(
    1,
    3,
    ["3.NF.2"],
    "Fractions on a number line",
    "A number line shows where a fraction lives.",
    "Is 3/4 closer to 0 or to 1? Let's find out on a number line.",
    [
        "Cut the space from 0 to 1 into equal parts",
        "The denominator tells how many parts to cut",
        "Count jumps from 0: each jump is a unit fraction",
        "The point after b jumps of 1/b lands on 1",
    ],
    [
        "From 0 to 1 in fourths: 1/4, 2/4, 3/4, then 4/4 at 1.",
        "2/3 is two jumps of 1/3 from 0.",
        "5/4 is one jump past 1 on a fourths line.",
    ],
    "Label number lines from 0 to 2 in halves, thirds and fourths.",
    "Count equal jumps from zero to place a fraction.",
    "Draw a number line from 0 to 1 in sixths and mark 5/6.",
    {
        "number line": "a line with numbers in order",
        "interval": "the space between two marks",
        "point": "an exact spot on the line",
    },
    [
        "Fractions are numbers, not only pieces of pizza.",
        "The number line is how we will compare and add fractions.",
    ],
    "On a number line from 0 to 1 cut into fifths, how many jumps to 3/5?",
    "3 jumps",
    "If you counted the marks instead of the jumps, start at 0 and count each space, not each tick.",
    [
        (
            "On a 0 to 1 line cut into 8 equal parts, each part is",
            ["1/8", "1/7", "8"],
            0,
        ),
        ("Where is 4/4 on a number line?", ["At 0", "At 1", "Between 0 and 1"], 1),
        ("Which is closer to 1: 1/4 or 3/4?", ["1/4", "3/4"], 1),
    ],
)

# Week 2
les(
    2,
    1,
    ["3.NF.3a", "3.NF.3b"],
    "Equivalent fractions",
    "Different fractions can name the same amount.",
    "Is half a sandwich the same as two quarters of it?",
    [
        "Equivalent fractions name the same point on a number line",
        "1/2 = 2/4 = 4/8",
        "More parts, each smaller, can cover the same amount",
        "Fraction strips side by side show equivalence",
    ],
    [
        "1/2 and 2/4 cover the same length of strip.",
        "2/3 = 4/6: cut each third in half.",
        "3/3 = 1 = 4/4.",
    ],
    "Use fraction strips to find two fractions equal to 1/2 and one equal to 2/3.",
    "Equivalent fractions are the same amount, cut differently.",
    "Fold a paper in half, then in half again. Write two fractions that name the shaded half.",
    {
        "equivalent": "equal in value",
        "fraction strip": "a bar cut into equal parts",
        "same amount": "covers the same length",
    },
    [
        "We need equivalent fractions to compare and add fractions.",
        "Recipes and measuring use them every day.",
    ],
    "Name a fraction equal to 1/3 using sixths.",
    "2/6",
    "If you said 1/3 = 1/6, look at the strips: one sixth is only half as long as one third.",
    [
        ("2/4 is equal to", ["1/2", "2/8", "4/2"], 0),
        ("Which fraction equals 2/3?", ["4/6", "3/4", "2/6"], 0),
        ("4/8 and 1/2 are at the same point on a number line.", ["True", "False"], 0),
    ],
)

les(
    2,
    2,
    ["4.NF.1"],
    "Making equivalent fractions",
    "Multiply the top and bottom by the same number.",
    "Can I turn 3/4 into a fraction with 12 parts without changing how much it is?",
    [
        "Multiply numerator and denominator by the same number",
        "That is the same as multiplying by 1, written n/n",
        "Dividing both by the same factor simplifies a fraction",
        "The amount stays the same; only the size of the parts changes",
    ],
    ["3/4 = (3x3)/(4x3) = 9/12.", "2/5 = 4/10 = 6/15.", "8/12 = (8/4)/(12/4) = 2/3."],
    "Make three equivalent fractions for 3/5 and simplify 6/9 and 10/15.",
    "Same factor top and bottom keeps the value the same.",
    "Write 1/4 with a denominator of 8, 12 and 100.",
    {
        "factor": "a number we multiply by",
        "simplify": "write with smaller numbers",
        "simplest form": "top and bottom share no factor but 1",
    },
    [
        "Common denominators come from this step.",
        "Simplified answers are easier to read.",
    ],
    "Write 2/3 with a denominator of 12.",
    "8/12",
    "If you got 2/12, you changed only the bottom. Whatever you do to the bottom, do to the top.",
    [
        ("3/4 = ?/8", ["3/8", "6/8", "4/8"], 1),
        ("Simplify 10/15.", ["2/3", "1/5", "5/10"], 0),
        (
            "To make an equivalent fraction, multiply",
            [
                "only the top",
                "only the bottom",
                "the top and bottom by the same number",
            ],
            2,
        ),
    ],
)

les(
    2,
    3,
    ["4.NF.2", "3.NF.3d"],
    "Comparing fractions",
    "Same denominator, same numerator, or a benchmark like 1/2.",
    "Would you rather have 3/8 or 2/3 of a pizza?",
    [
        "Same denominator: the bigger numerator is bigger",
        "Same numerator: the smaller denominator is bigger",
        "Compare to 1/2: is each fraction more or less than half?",
        "Otherwise make a common denominator",
    ],
    [
        "5/8 > 3/8: same size pieces, more of them.",
        "2/3 > 2/5: same number of pieces, thirds are bigger.",
        "3/8 < 1/2 < 2/3, so 3/8 < 2/3.",
    ],
    "Sort ten fraction cards into less than 1/2, equal to 1/2 and more than 1/2.",
    "Pick the comparing tool that fits the two fractions.",
    "Compare 4/5 and 7/10 and explain your tool.",
    {
        "compare": "decide which is greater",
        "benchmark": "a friendly number like 1/2 or 1",
        "common denominator": "the same bottom number",
    },
    [
        "Comparing fractions comes up in sports stats and recipes.",
        "It checks whether an answer makes sense.",
    ],
    "Compare 3/4 and 5/6. Which is greater?",
    "5/6, because 9/12 < 10/12",
    "If you picked 3/4 because 4 is smaller than 6, remember: a smaller denominator means bigger pieces only when the numerators match.",
    [
        ("Which is greater, 2/5 or 2/7?", ["2/5", "2/7"], 0),
        ("3/10 is", ["more than 1/2", "less than 1/2", "equal to 1/2"], 1),
        ("Which is greater, 2/3 or 3/4?", ["2/3", "3/4"], 1),
    ],
)

# Week 3
les(
    3,
    1,
    ["4.NF.3b"],
    "Breaking fractions apart",
    "Any fraction can be split into a sum of smaller fractions.",
    "How many ways can I split 5/8 of a garden into smaller beds?",
    [
        "A fraction can be written as a sum of fractions with the same denominator",
        "The numerators add up to the original numerator",
        "There is usually more than one way",
        "Mixed numbers break into wholes plus a fraction",
    ],
    [
        "5/8 = 1/8 + 4/8 = 2/8 + 3/8.",
        "7/6 = 6/6 + 1/6 = 1 + 1/6.",
        "2 1/3 = 1 + 1 + 1/3.",
    ],
    "Write 6/10 three different ways as a sum. Check with fraction strips.",
    "Splitting a fraction keeps the denominator and splits the numerator.",
    "Write 4/5 as a sum two different ways.",
    {
        "decompose": "break into parts",
        "sum": "the answer to an addition",
        "mixed number": "a whole number and a fraction",
    },
    [
        "This is the idea behind adding and subtracting fractions.",
        "It helps with mental math on mixed numbers.",
    ],
    "Write 3/4 as a sum of two fractions.",
    "1/4 + 2/4, or 2/4 + 1/4",
    "If you wrote 1/2 + 1/2, check the total: two halves make a whole, not three fourths.",
    [
        ("5/6 = 2/6 + ?", ["3/6", "3/12", "2/6"], 0),
        ("9/8 = 1 + ?", ["1/8", "9/8", "1/9"], 0),
        ("Which is NOT equal to 4/7?", ["1/7 + 3/7", "2/7 + 2/7", "2/7 + 2/14"], 2),
    ],
)

les(
    3,
    2,
    ["4.NF.3a", "4.NF.3d"],
    "Adding and subtracting like denominators",
    "Add or subtract the numerators; keep the denominator.",
    "If I walk 2/8 of a mile and then 3/8 more, how far did I go?",
    [
        "Same denominator means same size pieces",
        "Add or subtract the numerators",
        "Keep the denominator; the piece size does not change",
        "Simplify the answer if you can",
    ],
    ["2/8 + 3/8 = 5/8.", "7/10 - 4/10 = 3/10.", "3/6 + 1/6 = 4/6 = 2/3."],
    "Solve six word problems about a 1-mile walking trail marked in tenths.",
    "Add the pieces; the piece size stays the same.",
    "A bottle is 9/10 full. You drink 4/10. How full is it now?",
    {
        "like denominators": "the same bottom number",
        "difference": "the answer to a subtraction",
        "simplify": "rename with smaller numbers",
    },
    [
        "Measuring, cooking and distance problems need this.",
        "It prepares for unlike denominators.",
    ],
    "5/12 + 4/12 =",
    "9/12, which is 3/4",
    "If you got 9/24, you added the denominators too. Twelfths plus twelfths are still twelfths.",
    [
        ("3/5 + 1/5 =", ["4/10", "4/5", "3/25"], 1),
        ("7/8 - 2/8 =", ["5/8", "5/0", "9/8"], 0),
        ("2/6 + 2/6 = 4/6. In simplest form that is", ["2/3", "1/3", "4/12"], 0),
    ],
)

les(
    3,
    3,
    ["4.NF.3c", "4.NF.3b"],
    "Mixed numbers",
    "Rename, add and subtract mixed numbers with like denominators.",
    "A recipe needs 1 3/4 cups of flour and you add 2 2/4 more. How much in all?",
    [
        "Change a mixed number to an improper fraction: whole x denominator + numerator",
        "Change back by dividing the numerator by the denominator",
        "Add wholes and fractions separately, then regroup",
        "Borrow a whole when the fraction part is too small to subtract",
    ],
    [
        "2 1/3 = 7/3, because 2 x 3 + 1 = 7.",
        "1 3/4 + 2 2/4 = 3 5/4 = 4 1/4.",
        "3 1/5 - 1 3/5 = 2 6/5 - 1 3/5 = 1 3/5.",
    ],
    "Rename five mixed numbers both ways, then solve four recipe problems.",
    "Add or subtract the parts, then regroup into wholes.",
    "Write 11/4 as a mixed number and 3 2/5 as an improper fraction.",
    {
        "improper fraction": "top bigger than or equal to bottom",
        "regroup": "trade fractional parts for a whole",
        "mixed number": "a whole number and a fraction",
    },
    [
        "Measurements usually come as mixed numbers.",
        "Regrouping works the same way as with whole numbers.",
    ],
    "4 1/6 - 2 5/6 =",
    "1 2/6, which is 1 1/3",
    "If you got 2 4/6, you subtracted 1 from 5 instead of 5 from 1. Borrow a whole: 4 1/6 = 3 7/6.",
    [
        ("9/4 as a mixed number is", ["2 1/4", "1 5/4", "4 1/9"], 0),
        ("1 2/3 + 1 2/3 =", ["2 4/3, which is 3 1/3", "2 4/6", "3 2/3"], 0),
        ("5 1/4 - 2 3/4 =", ["3 2/4", "2 2/4", "2 1/4"], 1),
    ],
)

# Week 4
les(
    4,
    1,
    ["4.NF.4a"],
    "Fractions as multiples of unit fractions",
    "5/3 is 5 groups of 1/3.",
    "If each scoop holds 1/4 cup and I use 7 scoops, how much is that?",
    [
        "Any fraction a/b equals a x 1/b",
        "Multiplying a whole number by a unit fraction counts copies",
        "Repeated addition and multiplication say the same thing",
        "A number line shows the jumps",
    ],
    [
        "5/3 = 5 x 1/3.",
        "7 x 1/4 = 7/4 = 1 3/4.",
        "1/6 + 1/6 + 1/6 + 1/6 = 4 x 1/6 = 4/6.",
    ],
    "Write six fractions as a multiple of a unit fraction and draw the jumps.",
    "A fraction counts copies of a unit fraction.",
    "Write 9/5 as a multiplication and as a mixed number.",
    {
        "multiple": "the result of multiplying",
        "unit fraction": "a fraction with numerator 1",
        "repeated addition": "adding the same number again",
    },
    [
        "It links fractions to the multiplication you already know.",
        "It is the first step to multiplying any fraction.",
    ],
    "Write 6 x 1/5 as a fraction.",
    "6/5, which is 1 1/5",
    "If you got 6/30, you multiplied the denominator. Six copies of one fifth are six fifths.",
    [
        ("4/7 =", ["4 x 1/7", "7 x 1/4", "4 x 7"], 0),
        ("3 x 1/8 =", ["3/24", "3/8", "8/3"], 1),
        ("5 x 1/2 =", ["5/2, which is 2 1/2", "5/10", "1/10"], 0),
    ],
)

les(
    4,
    2,
    ["4.NF.4b", "4.NF.4c"],
    "Multiplying a fraction by a whole number",
    "n x a/b = (n x a)/b.",
    "Each of 3 friends eats 2/5 of a pizza. How many pizzas is that?",
    [
        "n x a/b is n groups of a/b",
        "Multiply the whole number by the numerator",
        "Keep the denominator",
        "Rename as a mixed number when it is more than 1",
    ],
    [
        "3 x 2/5 = 6/5 = 1 1/5.",
        "4 x 3/8 = 12/8 = 1 4/8 = 1 1/2.",
        "6 x 2/3 = 12/3 = 4.",
    ],
    "Solve five word problems about running laps that are each a fraction of a mile.",
    "Multiply the numerator; the piece size stays.",
    "A plant grows 3/4 inch a week. How much does it grow in 5 weeks?",
    {
        "product": "the answer to multiplication",
        "group": "a set of equal amounts",
        "rename": "write the same amount another way",
    },
    [
        "Many real problems repeat a fractional amount.",
        "It sets up multiplying two fractions.",
    ],
    "5 x 3/4 =",
    "15/4, which is 3 3/4",
    "If you got 15/20, you multiplied the bottom too. Five groups of three fourths are still fourths.",
    [
        ("2 x 3/7 =", ["6/7", "6/14", "5/7"], 0),
        ("4 x 2/3 =", ["8/12", "8/3, which is 2 2/3", "6/3"], 1),
        (
            "A rope is 3/10 meter. Five ropes are",
            ["15/10 m, which is 1 1/2 m", "15/50 m", "8/10 m"],
            0,
        ),
    ],
)

les(
    4,
    3,
    ["5.NF.1"],
    "Adding and subtracting unlike denominators",
    "Make the pieces the same size first.",
    "Is 1/2 + 1/3 equal to 2/5? Let's test it.",
    [
        "Different denominators mean different size pieces",
        "Find a common denominator: a number both denominators divide into",
        "Rename each fraction with equivalent fractions",
        "Then add or subtract the numerators",
    ],
    [
        "1/2 + 1/3 = 3/6 + 2/6 = 5/6.",
        "3/4 - 1/6 = 9/12 - 2/12 = 7/12.",
        "2 1/3 + 1 3/4 = 2 4/12 + 1 9/12 = 3 13/12 = 4 1/12.",
    ],
    "Solve eight sums and differences, showing the renamed fractions each time.",
    "Same size pieces first, then add or subtract.",
    "Find 2/5 + 1/2 and 5/6 - 1/4.",
    {
        "common denominator": "a denominator both fractions share",
        "least common multiple": "smallest number both divide into",
        "rename": "write as an equivalent fraction",
    },
    [
        "Real measurements rarely share a denominator.",
        "This is the core skill middle school math builds on.",
    ],
    "2/3 + 1/4 =",
    "8/12 + 3/12 = 11/12",
    "If you got 3/7, you added tops and bottoms. 2/3 alone is already bigger than 3/7, so that can't be right.",
    [
        ("1/2 + 1/4 =", ["2/6", "3/4", "1/6"], 1),
        ("5/6 - 1/3 =", ["4/3", "3/6, which is 1/2", "4/6"], 1),
        ("A common denominator for 1/4 and 1/6 is", ["10", "12", "24 only"], 1),
    ],
)

# Week 5
les(
    5,
    1,
    ["5.NF.2"],
    "Fraction word problems and estimating",
    "Use benchmarks to check if an answer makes sense.",
    "Mia says 2/5 + 1/2 = 3/7. Without solving, how can we tell she's wrong?",
    [
        "Read for what is being joined, compared or taken away",
        "Draw a bar model",
        "Estimate with 0, 1/2 and 1 before solving",
        "Check the exact answer against the estimate",
    ],
    [
        "2/5 is a little less than 1/2, so 2/5 + 1/2 is a little less than 1; 3/7 is too small.",
        "A board is 7/8 m. Cut off 1/3 m: 7/8 is about 1 and 1/3 is a bit less than 1/2, so a bit more than 1/2 m is left. Exact: 21/24 - 8/24 = 13/24 m.",
        "Sam ran 1 1/2 miles, Ana ran 2 3/4. Ana ran 1 1/4 miles farther.",
    ],
    "Solve four story problems. Write an estimate before each exact answer.",
    "Estimate first, then solve, then compare.",
    "You have 3/4 of a pound of grapes and eat 1/3 of a pound. Estimate, then find what is left.",
    {
        "estimate": "a close guess using friendly numbers",
        "benchmark": "0, 1/2 or 1",
        "bar model": "a drawing of the amounts as bars",
    },
    [
        "Estimating catches mistakes before they cost you.",
        "Word problems are how fractions show up in life.",
    ],
    "Estimate 5/6 + 3/8. More or less than 1?",
    "More than 1, because both are more than 1/2 and 5/6 is near 1",
    "If you said less than 1, check each fraction against 1/2 first.",
    [
        ("Is 4/9 + 1/10 more or less than 1/2?", ["More", "Less"], 0),
        (
            "A jug holds 7/8 gallon. You pour out 1/4 gallon. How much is left?",
            ["5/8 gallon", "6/4 gallon", "1/2 gallon"],
            0,
        ),
        ("Which estimate fits 11/12 + 1/9?", ["About 1", "About 1/2", "About 2"], 0),
    ],
)

les(
    5,
    2,
    ["5.NF.3"],
    "Fractions as division",
    "a/b also means a divided by b.",
    "Three friends share 2 sandwiches equally. How much does each get?",
    [
        "A fraction bar is a division sign",
        "a/b = a divided by b",
        "Sharing a things among b people gives each a/b",
        "The answer can be more than 1",
    ],
    [
        "2 sandwiches shared by 3 people: 2/3 each.",
        "5 pizzas among 4 people: 5/4 = 1 1/4 each.",
        "7 divided by 2 = 7/2 = 3 1/2.",
    ],
    "Act out sharing paper strips, then solve five sharing problems.",
    "Sharing a things among b people gives each a/b.",
    "Six cups of juice are shared by 8 friends. How much does each get?",
    {
        "divide": "share into equal groups",
        "quotient": "the answer to division",
        "fraction bar": "the line in a fraction",
    },
    [
        "It turns remainders into exact answers.",
        "It ties fractions and division together for good.",
    ],
    "3 brownies shared by 5 people. How much each?",
    "3/5 of a brownie",
    "If you said 5/3, flip your thinking: the things shared go on top, the people on the bottom.",
    [
        ("4 divided by 7 =", ["7/4", "4/7", "3"], 1),
        (
            "9 cookies shared by 2 people. Each gets",
            ["2/9", "9/2, which is 4 1/2", "7"],
            1,
        ),
        ("5/8 means", ["8 divided by 5", "5 divided by 8", "5 times 8"], 1),
    ],
)

les(
    5,
    3,
    ["5.NF.4"],
    "Multiplying fractions",
    "Multiply numerators, multiply denominators.",
    "What is half of 3/4 of a garden? Let's draw it.",
    [
        "a/b x c/d means a/b of c/d",
        "An area model shows the overlap",
        "Multiply the numerators and multiply the denominators",
        "Simplify, before or after multiplying",
    ],
    [
        "1/2 x 3/4 = 3/8.",
        "2/3 x 3/5 = 6/15 = 2/5.",
        "Area: a 2/3 by 3/4 rectangle covers 6 of 12 boxes, 1/2 of a square.",
    ],
    "Draw area models for three products, then compute six more.",
    "Top times top, bottom times bottom, then simplify.",
    "Find 3/4 x 2/5 and draw it as an area model.",
    {
        "area model": "a rectangle drawn to show multiplying",
        "of": "means multiply with fractions",
        "simplify": "write in lowest terms",
    },
    [
        "It finds part of a part, like half of a recipe.",
        "Area of land and rooms uses it.",
    ],
    "2/3 x 1/4 =",
    "2/12, which is 1/6",
    "If you found a common denominator first, you don't need one to multiply. Just multiply straight across.",
    [
        ("1/2 x 1/3 =", ["1/6", "2/5", "2/6"], 0),
        ("3/4 x 2/3 =", ["6/12, which is 1/2", "5/7", "9/8"], 0),
        ("2/5 x 5/6 =", ["10/30, which is 1/3", "7/11", "1/2"], 0),
    ],
)

# Week 6
les(
    6,
    1,
    ["5.NF.5a", "5.NF.5b"],
    "Multiplication as scaling",
    "Times less than 1 shrinks; times more than 1 grows.",
    "If I multiply 10 by 3/4, will the answer be more or less than 10?",
    [
        "Multiplying by a fraction less than 1 makes a smaller product",
        "Multiplying by a number greater than 1 makes a larger product",
        "Multiplying by 1, or by n/n, keeps the same value",
        "You can predict before you compute",
    ],
    [
        "3/4 x 10 = 7 1/2, less than 10.",
        "5/4 x 10 = 12 1/2, more than 10.",
        "This is why 2/3 = 4/6: 2/3 x 2/2.",
    ],
    "Sort twelve products into bigger than, smaller than or equal to the starting number, without computing.",
    "The factor tells you whether the product grows or shrinks.",
    "Predict, then check: 7/8 x 16 and 9/8 x 16.",
    {
        "scaling": "resizing by multiplying",
        "factor": "a number being multiplied",
        "product": "the result of multiplying",
    },
    [
        "It explains map scales and recipe changes.",
        "It is a fast way to check an answer.",
    ],
    "Without computing: is 2/5 x 30 more or less than 30?",
    "Less, because 2/5 is less than 1",
    "If you said more, remember the old rule 'multiplying makes bigger' only holds for factors greater than 1.",
    [
        ("6/5 x 20 is", ["more than 20", "less than 20", "equal to 20"], 0),
        ("1/3 x 9 =", ["3", "27", "9"], 0),
        ("Which product equals 8?", ["4/4 x 8", "3/4 x 8", "5/4 x 8"], 0),
    ],
)

les(
    6,
    2,
    ["5.NF.6"],
    "Multiplying mixed numbers in real problems",
    "Rename as improper fractions, then multiply.",
    "A recipe uses 2 1/2 cups of rice. You make 1 1/2 batches. How much rice?",
    [
        "Rename mixed numbers as improper fractions",
        "Multiply straight across",
        "Rename the answer as a mixed number",
        "Estimate first: round each to a whole",
    ],
    [
        "2 1/2 x 1 1/2 = 5/2 x 3/2 = 15/4 = 3 3/4 cups.",
        "A room is 3 1/3 m by 2 m: 10/3 x 2 = 20/3 = 6 2/3 square meters.",
        "3/4 of 1 1/3 hours = 3/4 x 4/3 = 1 hour.",
    ],
    "Solve four area and recipe problems. Estimate each first.",
    "Improper first, multiply, then rename.",
    "A garden bed is 4 1/2 feet by 2 1/3 feet. Find its area.",
    {
        "area": "space a flat shape covers",
        "improper fraction": "top at least as big as bottom",
        "estimate": "a quick close answer",
    },
    ["Floor plans and recipes use mixed numbers.", "Estimating stops wild answers."],
    "1 1/2 x 2 =",
    "3",
    "If you got 2 1/2, you multiplied only the whole part. Multiply the whole mixed number: 3/2 x 2 = 3.",
    [
        ("1 1/4 x 4 =", ["5", "4 1/4", "4 1/16"], 0),
        ("2 1/3 x 3/7 =", ["1", "6/21", "2 3/21"], 0),
        (
            "A path is 3 1/2 m long and 2 m wide. Its area is",
            ["7 square meters", "6 1/2 square meters", "5 1/2 square meters"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["5.NF.7a", "5.NF.7b", "5.NF.7c"],
    "Dividing with unit fractions",
    "How many halves fit in 3? How much is half split 4 ways?",
    "How many 1/4-cup scoops are in 3 cups of flour?",
    [
        "Whole number divided by a unit fraction: how many pieces fit?",
        "Unit fraction divided by a whole number: share the piece",
        "Check with multiplication",
        "A model or number line shows the answer",
    ],
    [
        "3 divided by 1/4 = 12, because 12 x 1/4 = 3.",
        "1/3 divided by 4 = 1/12, because 1/12 x 4 = 1/3.",
        "5 divided by 1/2 = 10 half-sandwiches.",
    ],
    "Solve six scoop-and-share problems with drawings.",
    "How many fit, or how big is each share? Check with multiplication.",
    "How many 1/3-hour chores fit in 2 hours? How much is 1/2 a pie shared by 3?",
    {
        "divisor": "the number you divide by",
        "quotient": "the answer to division",
        "share": "split equally",
    },
    [
        "Measuring and portioning use it.",
        "It prepares for dividing any fractions in grade 6.",
    ],
    "4 divided by 1/2 =",
    "8",
    "If you got 2, you divided by 2 instead of by one half. Count how many halves fit in 4.",
    [
        ("2 divided by 1/5 =", ["10", "2/5", "5/2"], 0),
        ("1/2 divided by 3 =", ["1/6", "3/2", "6"], 0),
        ("How many 1/8 pizzas are in 2 pizzas?", ["16", "4", "1/4"], 0),
    ],
)

# Week 7
les(
    7,
    1,
    ["4.NF.5", "4.NF.6"],
    "Tenths and hundredths",
    "Decimals are fractions with 10, 100 or 1,000 parts.",
    "Why does a price of $0.75 mean 75 hundredths of a dollar?",
    [
        "Tenths: a whole cut into 10 parts; 0.3 = 3/10",
        "Hundredths: a whole cut into 100 parts; 0.47 = 47/100",
        "3/10 = 30/100, so 0.3 = 0.30",
        "Add tenths and hundredths by renaming tenths as hundredths",
    ],
    ["0.6 = 6/10.", "0.08 = 8/100.", "3/10 + 4/100 = 30/100 + 4/100 = 34/100 = 0.34."],
    "Shade hundred grids for five decimals and write each as a fraction and a decimal.",
    "A decimal is a fraction with a denominator of 10, 100 or 1,000.",
    "Write 0.9, 0.09 and 0.90 as fractions. Which two are equal?",
    {
        "decimal": "a number with a decimal point",
        "tenth": "one of 10 equal parts",
        "hundredth": "one of 100 equal parts",
    },
    [
        "Money and measurement use decimals.",
        "Seeing decimals as fractions makes them less mysterious.",
    ],
    "Write 7/100 as a decimal.",
    "0.07",
    "If you wrote 0.7, that is seven tenths. Seven hundredths needs the 7 in the hundredths place.",
    [
        ("0.4 =", ["4/100", "4/10", "4/1"], 1),
        ("25/100 =", ["2.5", "0.25", "0.025"], 1),
        ("6/10 + 5/100 =", ["11/100", "0.65", "0.11"], 1),
    ],
)

les(
    7,
    2,
    ["4.NF.7", "5.NBT.3b"],
    "Comparing decimals",
    "Line up the places; compare from the left.",
    "Is 0.5 smaller than 0.45 because it has fewer digits?",
    [
        "Line up the decimal points",
        "Compare digits from the left, place by place",
        "Adding zeros at the end does not change the value: 0.5 = 0.50",
        "Longer is not always bigger",
    ],
    [
        "0.5 = 0.50 > 0.45.",
        "0.307 < 0.31, because 0 hundredths < 1 hundredth.",
        "2.09 < 2.1.",
    ],
    "Order eight race times from fastest to slowest.",
    "Line up the points and compare place by place.",
    "Order 0.6, 0.06, 0.66 and 0.606 from least to greatest.",
    {
        "place value": "a digit's value from its position",
        "thousandth": "one of 1,000 equal parts",
        "compare": "decide which is greater",
    },
    [
        "Race results and prices need it.",
        "It breaks the habit of 'more digits means bigger'.",
    ],
    "Which is greater: 0.8 or 0.75?",
    "0.8, because 0.80 > 0.75",
    "If you picked 0.75, write 0.8 as 0.80. Now compare 80 hundredths and 75 hundredths.",
    [
        ("Which is greater: 0.3 or 0.29?", ["0.3", "0.29"], 0),
        ("0.70 and 0.7 are", ["equal", "different"], 0),
        ("Which is least: 1.2, 1.19, 1.205?", ["1.2", "1.19", "1.205"], 1),
    ],
)

les(
    7,
    3,
    ["5.NBT.1", "5.NBT.3a"],
    "Place value to thousandths",
    "Each place is 10 times the place to its right.",
    "What does the 4 mean in 3.142?",
    [
        "Places right of the point: tenths, hundredths, thousandths",
        "Each place is 10 times the place to its right",
        "Each place is 1/10 of the place to its left",
        "Expanded form shows each digit's value",
    ],
    [
        "In 3.142, the 4 is 4 hundredths.",
        "0.3 is 10 times 0.03.",
        "5.726 = 5 + 7 x 1/10 + 2 x 1/100 + 6 x 1/1000.",
    ],
    "Write five decimals in word, standard and expanded form.",
    "Every place is ten times the one to its right.",
    "Write 2.408 in expanded form and in words.",
    {
        "expanded form": "a number written as a sum of place values",
        "thousandths": "the third place after the point",
        "standard form": "the usual way to write a number",
    },
    [
        "Science and money measurements go to thousandths.",
        "It explains shifting digits when we multiply by 10.",
    ],
    "What is the value of the 7 in 0.475?",
    "7 hundredths, or 0.07",
    "If you said 7 tenths, count the places: tenths, hundredths. The 7 is second.",
    [
        (
            "The value of 3 in 4.003 is",
            ["3 tenths", "3 hundredths", "3 thousandths"],
            2,
        ),
        ("0.6 is how many times 0.06?", ["10", "100", "1/10"], 0),
        ("Four and twenty-five thousandths is", ["4.25", "4.025", "4.0025"], 1),
    ],
)

# Week 8
les(
    8,
    1,
    ["5.NBT.4"],
    "Rounding decimals",
    "Look one place to the right of where you round.",
    "A runner finishes in 12.468 seconds. What time does the scoreboard show to the hundredth?",
    [
        "Find the place you are rounding to",
        "Look at the digit just to its right",
        "5 or more: round up; 4 or less: stay",
        "Drop the digits after the rounded place",
    ],
    [
        "12.468 to the nearest hundredth: 12.47.",
        "3.45 to the nearest tenth: 3.5.",
        "0.982 to the nearest tenth: 1.0.",
    ],
    "Round ten race times to the nearest tenth and hundredth.",
    "Look one place right, then decide.",
    "Round 7.349 to the nearest whole, tenth and hundredth.",
    {
        "round": "find the nearest simpler value",
        "nearest tenth": "rounded to one decimal place",
        "digit": "one of 0 to 9",
    },
    [
        "Scoreboards, prices and measurements are rounded.",
        "Rounding makes quick estimates possible.",
    ],
    "Round 5.263 to the nearest tenth.",
    "5.3",
    "If you got 5.2, look at the hundredths digit: it is 6, so the tenths go up.",
    [
        ("Round 2.74 to the nearest tenth.", ["2.7", "2.8", "3"], 0),
        ("Round 0.395 to the nearest hundredth.", ["0.39", "0.40", "0.30"], 1),
        ("Round 9.51 to the nearest whole number.", ["9", "10", "9.5"], 1),
    ],
)

les(
    8,
    2,
    ["5.NBT.7"],
    "Adding and subtracting decimals",
    "Line up the points; fill empty places with zeros.",
    "You buy a book for $4.75 and a pen for $1.30. How much is that?",
    [
        "Line up the decimal points",
        "Fill empty places with zeros",
        "Add or subtract like whole numbers, regrouping as needed",
        "Bring the decimal point straight down",
    ],
    [
        "4.75 + 1.30 = 6.05.",
        "5.2 - 1.75 = 5.20 - 1.75 = 3.45.",
        "0.6 + 0.48 = 0.60 + 0.48 = 1.08.",
    ],
    "Plan a shopping trip with a $20 budget and find the change.",
    "Points in a line, then add or subtract as usual.",
    "Find 7 - 2.36 and 3.9 + 0.45.",
    {
        "regroup": "trade 10 of one place for 1 of the next",
        "sum": "the answer to addition",
        "difference": "the answer to subtraction",
    },
    ["Money is decimals.", "Lining up places is the same rule as with whole numbers."],
    "6.4 - 2.85 =",
    "3.55",
    "If you got 4.45, you lined up the last digits. Line up the decimal points and write 6.4 as 6.40.",
    [
        ("2.5 + 1.25 =", ["3.75", "3.30", "1.50"], 0),
        ("8 - 3.6 =", ["5.6", "4.4", "5.4"], 1),
        ("0.9 + 0.35 =", ["1.25", "0.44", "1.44"], 0),
    ],
)

les(
    8,
    3,
    ["5.NBT.2", "5.NBT.7"],
    "Multiplying and dividing decimals by whole numbers",
    "Powers of ten shift digits; whole numbers work like money.",
    "If one ticket is $2.50, what do 6 tickets cost?",
    [
        "x10 shifts digits one place left; /10 shifts one place right",
        "x100 and x1,000 shift two and three places",
        "Decimal x whole number: multiply, then place the point by estimating",
        "Decimal / whole number: divide and keep the point lined up",
    ],
    [
        "2.50 x 6 = 15.00.",
        "3.6 x 100 = 360; 3.6 / 10 = 0.36.",
        "7.2 / 4 = 1.8, because 1.8 x 4 = 7.2.",
    ],
    "Work out costs and equal shares for a class trip with six decimal problems.",
    "Shift for powers of ten; estimate to place the point.",
    "Find 0.45 x 10, 0.45 x 1,000 and 9.6 / 3.",
    {
        "power of ten": "10, 100, 1,000 and so on",
        "estimate": "a close guess to check the point",
        "share": "split equally",
    },
    [
        "Prices, unit costs and metric units use it.",
        "It hands you straight into grade 6 decimal work.",
    ],
    "1.25 x 4 =",
    "5",
    "If you got 50, check with an estimate: 1.25 is a little more than 1, so four of them is about 4 or 5.",
    [
        ("0.7 x 100 =", ["0.07", "7", "70"], 2),
        ("4.8 / 6 =", ["0.8", "8", "0.08"], 0),
        ("3.2 x 3 =", ["9.6", "96", "6.6"], 0),
    ],
)
