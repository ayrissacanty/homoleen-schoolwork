# S3. Biology readiness (grades 8-10). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "S3",
    "subject": "science",
    "grades": "8-10",
    "band": 3,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 50,
    "weekPlan": [
        "Characteristics of life and levels of organization",
        "Cell structure, prokaryotes and eukaryotes, and the cell membrane",
        "Cell energy: photosynthesis, cellular respiration and the role of ATP",
        "Cell division: mitosis and meiosis",
        "Body systems and homeostasis",
        "Ecosystems: energy flow, cycles and population dynamics",
        "Heredity: DNA, genes, Punnett squares and protein synthesis basics",
        "Evolution: evidence, natural selection and reading cladograms and models",
    ],
    "preCheck": [
        {
            "q": "Which is NOT a characteristic of all living things?",
            "c": ["can move from place to place", "made of cells", "uses energy"],
            "a": 0,
            "lesson": "gap-s3-w1s1",
        },
        {
            "q": "Prokaryotic cells lack",
            "c": ["a nucleus", "a cell membrane", "DNA"],
            "a": 0,
            "lesson": "gap-s3-w2s1",
        },
        {
            "q": "Water moving across a membrane from high to low water concentration is",
            "c": ["osmosis", "photosynthesis", "mitosis"],
            "a": 0,
            "lesson": "gap-s3-w2s3",
        },
        {
            "q": "The main energy molecule cells use is",
            "c": ["ATP", "DNA", "water"],
            "a": 0,
            "lesson": "gap-s3-w3s3",
        },
        {
            "q": "Mitosis produces",
            "c": ["two identical cells", "four sex cells", "one larger cell"],
            "a": 0,
            "lesson": "gap-s3-w4s1",
        },
        {
            "q": "Sweating to cool down is an example of",
            "c": ["homeostasis", "mutation", "photosynthesis"],
            "a": 0,
            "lesson": "gap-s3-w5s3",
        },
        {
            "q": "DNA's sequence of bases codes for",
            "c": ["proteins", "sugars only", "water"],
            "a": 0,
            "lesson": "gap-s3-w7s3",
        },
        {
            "q": "On a cladogram, species on nearby branches",
            "c": [
                "share a more recent common ancestor",
                "are unrelated",
                "are the same species",
            ],
            "a": 0,
            "lesson": "gap-s3-w8s3",
        },
    ],
    "preCheckRule": "Give all eight items with the cladogram printed. A learner starts at the first week whose item they missed and may skip later weeks they answered right; all right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Correct order, smallest to largest",
                "c": [
                    "cell, tissue, organ, organ system, organism",
                    "organ, cell, tissue, organism",
                    "tissue, cell, organ, system",
                ],
                "a": 0,
            },
            {
                "q": "The organelle that makes proteins is the",
                "c": ["ribosome", "vacuole", "cell wall"],
                "a": 0,
            },
            {
                "q": "The cell membrane is described as",
                "c": [
                    "selectively permeable",
                    "completely solid",
                    "fully open to everything",
                ],
                "a": 0,
            },
            {
                "q": "A cell placed in very salty water will",
                "c": ["lose water and shrink", "gain water and burst", "stay the same"],
                "a": 0,
            },
            {
                "q": "Products of photosynthesis are",
                "c": ["glucose and oxygen", "carbon dioxide and water", "ATP and DNA"],
                "a": 0,
            },
            {
                "q": "Cellular respiration mainly happens in the",
                "c": ["mitochondria", "chloroplasts", "nucleus"],
                "a": 0,
            },
            {
                "q": "Meiosis produces cells with",
                "c": [
                    "half the chromosomes",
                    "double the chromosomes",
                    "the same chromosomes",
                ],
                "a": 0,
            },
            {
                "q": "A human body cell has 46 chromosomes. A human sperm cell has",
                "c": ["23", "46", "92"],
                "a": 0,
            },
            {
                "q": "Insulin lowering blood sugar after a meal is an example of",
                "c": ["negative feedback", "positive feedback", "mutation"],
                "a": 0,
            },
            {
                "q": "A population's carrying capacity is",
                "c": [
                    "the largest population the environment can support",
                    "its birth rate",
                    "the number of species",
                ],
                "a": 0,
            },
            {
                "q": "DNA base pairs are",
                "c": ["A with T, C with G", "A with C, T with G", "A with G, C with T"],
                "a": 0,
            },
            {"q": "Aa x Aa. Chance of aa?", "c": ["25%", "50%", "75%"], "a": 0},
            {
                "q": "Transcription makes",
                "c": ["mRNA from DNA", "protein from mRNA", "DNA from protein"],
                "a": 0,
            },
            {
                "q": "Similar bones in a human arm and a bat wing are",
                "c": ["homologous structures", "vestigial structures", "unrelated"],
                "a": 0,
            },
            {
                "q": "Natural selection requires",
                "c": [
                    "variation in a population",
                    "all individuals to be identical",
                    "no reproduction",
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
    ["MS-LS1-1", "HS-LS1-2"],
    "What makes something alive",
    "The characteristics of life.",
    "Is fire alive? It grows, uses oxygen and makes more fire.",
    [
        "Living things are made of cells",
        "They use energy and grow",
        "They respond to their environment and maintain stable conditions",
        "They reproduce and pass on DNA; populations evolve",
    ],
    [
        "A seed is alive: it has cells and DNA and can grow.",
        "Fire is not: no cells, no DNA.",
        "Viruses are borderline: no cells, reproduce only inside hosts.",
    ],
    "Sort twelve items as living, non-living or once living, with reasons.",
    "Cells, energy, response, reproduction.",
    "Pick something at home and argue whether it's alive.",
    {
        "organism": "a living thing",
        "homeostasis": "keeping internal conditions stable",
        "stimulus": "something that causes a response",
    },
    [
        "Biology is the study of life, so start with its definition.",
        "Edge cases sharpen thinking.",
    ],
    "Is a virus alive? Give one reason each way.",
    "Alive-like: has genetic material; not alive: no cells, can't reproduce alone",
    "If you said simply yes, consider that viruses need a host cell to reproduce.",
    [
        (
            "All living things",
            ["are made of cells", "can fly", "make their own food"],
            0,
        ),
        (
            "A dog panting to cool off shows",
            ["homeostasis", "photosynthesis", "a chemical change"],
            0,
        ),
        ("Fire is not alive because it lacks", ["cells and DNA", "heat", "motion"], 0),
    ],
)

les(
    1,
    2,
    ["HS-LS1-2"],
    "Levels of organization",
    "From atoms to the biosphere.",
    "Zoom out from a single cell to the whole planet.",
    [
        "Cell, tissue, organ, organ system, organism",
        "Organism, population, community, ecosystem, biosphere",
        "Each level has new properties",
        "Biology studies every level",
    ],
    [
        "Muscle cell, muscle tissue, heart, circulatory system, you.",
        "All deer in a forest: a population.",
        "All species in the forest: a community.",
    ],
    "Arrange picture cards on a levels ladder.",
    "Each level is built from the one below.",
    "Describe your neighborhood at the population, community and ecosystem levels.",
    {
        "population": "one species in one area",
        "community": "all species in an area",
        "ecosystem": "a community plus non-living parts",
    },
    ["Biology questions happen at every level.", "It organizes the whole course."],
    "All the bass in one lake form a",
    "Population",
    "If you said community, that would include every species in the lake.",
    [
        ("Smallest level listed", ["cell", "organ", "tissue"], 0),
        (
            "A community plus water, soil and air is",
            ["an ecosystem", "a population", "an organ"],
            0,
        ),
        ("The heart is", ["an organ", "a tissue", "a system"], 0),
    ],
)

les(
    1,
    3,
    ["HS-LS1-1", "SEP 2"],
    "Reading biology diagrams and models",
    "Labels, arrows and scale.",
    "Biology textbooks are full of diagrams. Let's learn to read them like a map.",
    [
        "Read the title and key first",
        "Labels name parts; arrows show movement or change",
        "Check the scale or magnification",
        "Models simplify reality and have limits",
    ],
    [
        "Arrows in a food web show energy flow.",
        "A cell diagram at 1000x.",
        "A model membrane leaves out real proteins.",
    ],
    "Interpret four diagrams and state one limit of each model.",
    "Key, labels, arrows, scale.",
    "Find a diagram in a science text and explain it to someone.",
    {
        "model": "a simplified representation",
        "key": "explanation of symbols",
        "magnification": "how much bigger an image is",
    },
    [
        "Biology tests use many diagrams.",
        "Knowing model limits prevents misconceptions.",
    ],
    "What do arrows in a food web show?",
    "The direction energy flows",
    "If you said 'what eats what' backwards, arrows point toward the eater.",
    [
        (
            "First read on a diagram",
            ["title and key", "the smallest label", "the page number"],
            0,
        ),
        ("Models are", ["simplified", "exact copies", "always wrong"], 0),
        (
            "400x magnification means",
            ["400 times larger", "400 times smaller", "400 cells"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["HS-LS1-2", "MS-LS1-2"],
    "Prokaryotes and eukaryotes",
    "Simple and complex cells.",
    "A bacterium and your skin cell are both cells. How are they different?",
    [
        "Prokaryotes: no nucleus, no membrane-bound organelles (bacteria)",
        "Eukaryotes: nucleus and organelles (plants, animals, fungi, protists)",
        "Both have membrane, cytoplasm, ribosomes, DNA",
        "Eukaryotic cells are usually much larger",
    ],
    ["E. coli: prokaryote.", "Yeast: eukaryote.", "Both make proteins at ribosomes."],
    "Compare images and fill a Venn diagram.",
    "No nucleus: prokaryote.",
    "Research one helpful bacterium.",
    {
        "prokaryote": "a cell without a nucleus",
        "eukaryote": "a cell with a nucleus",
        "cytoplasm": "the fluid inside a cell",
    },
    ["Classification starts here.", "It explains antibiotics and infections."],
    "A cell has a nucleus and mitochondria. Prokaryote or eukaryote?",
    "Eukaryote",
    "If you said prokaryote, those cells have no nucleus.",
    [
        ("Bacteria are", ["prokaryotes", "eukaryotes"], 0),
        ("Both cell types have", ["ribosomes", "a nucleus", "chloroplasts"], 0),
        ("Your cells are", ["eukaryotic", "prokaryotic"], 0),
    ],
)

les(
    2,
    2,
    ["HS-LS1-2"],
    "Organelles and their jobs",
    "The cell's factory.",
    "If a cell were a factory, what would each part do?",
    [
        "Nucleus: holds DNA, controls the cell",
        "Ribosomes: make proteins",
        "Endoplasmic reticulum and Golgi: process and ship proteins",
        "Mitochondria: release energy; chloroplasts: capture light (plants)",
    ],
    [
        "Ribosome: assembly line.",
        "Golgi: shipping department.",
        "Lysosome: recycling centre.",
    ],
    "Build a factory analogy chart for ten organelles.",
    "Each part has a job.",
    "Create your own analogy (school, city or kitchen) for five organelles.",
    {
        "ribosome": "makes proteins",
        "Golgi apparatus": "packages and ships proteins",
        "lysosome": "breaks down waste",
    },
    ["Cell structure explains cell function.", "Biology builds on these names."],
    "Which organelle packages proteins for export?",
    "Golgi apparatus",
    "If you said ribosome, ribosomes make proteins; the Golgi ships them.",
    [
        ("Proteins are made at", ["ribosomes", "vacuoles", "cell walls"], 0),
        ("The control centre is the", ["nucleus", "lysosome", "membrane"], 0),
        ("Breaks down waste", ["lysosome", "chloroplast", "nucleus"], 0),
    ],
)

les(
    2,
    3,
    ["HS-LS1-3"],
    "The cell membrane and transport",
    "Diffusion, osmosis and active transport.",
    "Why does a raisin swell in water?",
    [
        "The membrane is selectively permeable",
        "Diffusion: particles move from high to low concentration",
        "Osmosis: diffusion of water across a membrane",
        "Active transport uses energy to move against the gradient",
    ],
    [
        "Food colouring spreading in water: diffusion.",
        "Raisin in water swells: osmosis.",
        "Cells pumping sodium out: active transport.",
    ],
    "Egg-in-vinegar and potato-in-salt-water labs; explain with osmosis.",
    "High to low is free; low to high costs energy.",
    "Put a carrot in salty and plain water overnight and compare.",
    {
        "diffusion": "movement from high to low concentration",
        "osmosis": "water diffusion across a membrane",
        "active transport": "movement using energy",
    },
    ["Transport keeps cells alive.", "It explains dehydration and IV fluids."],
    "A cell in very salty water. Where does water move?",
    "Out of the cell, so it shrinks",
    "If you said in, water moves toward the saltier side, which is outside.",
    [
        ("Osmosis is the movement of", ["water", "salt", "proteins"], 0),
        ("Active transport requires", ["energy", "no energy", "light"], 0),
        (
            "Selectively permeable means",
            [
                "lets some things through",
                "lets everything through",
                "lets nothing through",
            ],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["HS-LS1-5"],
    "Photosynthesis",
    "Light energy to chemical energy.",
    "A tree's mass mostly comes from the air. How?",
    [
        "Takes place in chloroplasts",
        "6CO2 + 6H2O + light gives C6H12O6 + 6O2",
        "Light energy is stored in sugar's chemical bonds",
        "Carbon in sugar comes from CO2 in air",
    ],
    [
        "Leaves in light release oxygen bubbles.",
        "A tree's wood is built from carbon dioxide.",
        "No light, no glucose.",
    ],
    "Elodea bubble lab at different light levels; graph results.",
    "Light in, sugar and oxygen out.",
    "Explain to someone where a tree's mass comes from.",
    {
        "chloroplast": "organelle where photosynthesis happens",
        "chlorophyll": "green pigment that absorbs light",
        "glucose": "C6H12O6, a sugar",
    },
    ["All food energy starts here.", "It's tested in every biology course."],
    "Where does most of a plant's mass come from?",
    "Carbon dioxide from the air",
    "If you said soil, soil provides minerals; the carbon comes from CO2.",
    [
        (
            "Photosynthesis happens in",
            ["chloroplasts", "mitochondria", "the nucleus"],
            0,
        ),
        ("A product of photosynthesis is", ["oxygen", "carbon dioxide", "nitrogen"], 0),
        ("The energy source is", ["light", "soil", "heat from the ground"], 0),
    ],
)

les(
    3,
    2,
    ["HS-LS1-7"],
    "Cellular respiration",
    "Releasing energy from food.",
    "You eat a sandwich. How does it become energy for your muscles?",
    [
        "Takes place mainly in mitochondria",
        "C6H12O6 + 6O2 gives 6CO2 + 6H2O + energy (ATP)",
        "Aerobic needs oxygen; anaerobic doesn't but makes less ATP",
        "Plants and animals both do respiration",
    ],
    [
        "Breathing faster when exercising supplies oxygen.",
        "Muscle burn: lactic acid from anaerobic respiration.",
        "Yeast fermentation makes bread rise.",
    ],
    "Bromothymol blue lab: show CO2 release from breath and yeast.",
    "Sugar plus oxygen gives energy.",
    "Explain why you breathe harder when running.",
    {
        "cellular respiration": "releasing energy from sugar",
        "ATP": "the cell's energy molecule",
        "fermentation": "anaerobic energy release",
    },
    ["It powers every living cell.", "It mirrors photosynthesis."],
    "Do plants do cellular respiration?",
    "Yes",
    "If you said no, plants need energy too; they make sugar and then use it.",
    [
        (
            "Cellular respiration happens in",
            ["mitochondria", "chloroplasts", "ribosomes"],
            0,
        ),
        ("Aerobic respiration needs", ["oxygen", "light", "carbon dioxide only"], 0),
        ("Bread rising involves", ["fermentation", "photosynthesis", "osmosis"], 0),
    ],
)

les(
    3,
    3,
    ["HS-LS1-7", "HS-LS2-5"],
    "ATP and the carbon cycle link",
    "Energy currency and cycling carbon.",
    "Photosynthesis and respiration are partners. How?",
    [
        "ATP stores energy in a usable form",
        "Photosynthesis takes in CO2; respiration releases it",
        "Carbon cycles between organisms and air",
        "Energy flows one way; matter cycles",
    ],
    [
        "ATP to ADP releases energy for muscle movement.",
        "Carbon: air to leaf to deer to air.",
        "Fossil fuels are stored ancient carbon.",
    ],
    "Diagram both processes as a cycle; trace a carbon atom.",
    "Matter cycles, energy flows.",
    "Write a story of one carbon atom's journey.",
    {
        "ATP": "adenosine triphosphate, energy carrier",
        "ADP": "ATP after it releases energy",
        "carbon cycle": "movement of carbon through Earth's systems",
    },
    ["It ties cells to ecosystems and climate.", "A key exam idea."],
    "Which process returns CO2 to the air?",
    "Cellular respiration (and combustion)",
    "If you said photosynthesis, that removes CO2.",
    [
        ("ATP is", ["the cell's energy currency", "a sugar", "DNA"], 0),
        ("Photosynthesis takes in", ["carbon dioxide", "oxygen", "ATP"], 0),
        ("In ecosystems, energy", ["flows one way", "cycles forever", "is created"], 0),
    ],
)

les(
    4,
    1,
    ["HS-LS1-4"],
    "The cell cycle and mitosis",
    "One cell becomes two.",
    "You grew from one cell to trillions. How?",
    [
        "Interphase: cell grows and copies DNA",
        "Mitosis: prophase, metaphase, anaphase, telophase",
        "Cytokinesis splits the cell",
        "Result: two identical cells",
    ],
    [
        "Skin cells divide to heal a cut.",
        "Metaphase: chromosomes line up in the middle.",
        "Anaphase: copies pulled apart.",
    ],
    "Identify mitosis phases in onion root tip images.",
    "Copy, line up, pull apart, split.",
    "Make a flip-book of mitosis.",
    {
        "mitosis": "division producing two identical nuclei",
        "chromosome": "a packaged strand of DNA",
        "interphase": "growth and DNA copying stage",
    },
    ["Growth and repair depend on it.", "Cancer is uncontrolled division."],
    "In which phase do chromosomes line up in the middle?",
    "Metaphase",
    "If you said anaphase, that's when they're pulled apart.",
    [
        ("Mitosis produces", ["two identical cells", "four sex cells", "one cell"], 0),
        ("DNA is copied during", ["interphase", "anaphase", "telophase"], 0),
        (
            "Uncontrolled cell division can cause",
            ["cancer", "photosynthesis", "osmosis"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["HS-LS3-2"],
    "Meiosis",
    "Making sex cells.",
    "If eggs and sperm had 46 chromosomes, a baby would have 92. What prevents that?",
    [
        "Meiosis makes gametes (egg and sperm)",
        "Two divisions produce four cells",
        "Each has half the chromosomes (23 in humans)",
        "Crossing over shuffles genes for variation",
    ],
    [
        "46 in body cells, 23 in gametes.",
        "Fertilization restores 46.",
        "Crossing over: chromosome pairs swap pieces.",
    ],
    "Model meiosis with pipe-cleaner chromosomes.",
    "Half the chromosomes, lots of variety.",
    "Explain why siblings look different.",
    {
        "meiosis": "division producing sex cells",
        "gamete": "a sex cell",
        "crossing over": "exchange of DNA between paired chromosomes",
    },
    ["It explains inheritance and variation.", "It links to genetics."],
    "A dog body cell has 78 chromosomes. A dog egg cell has",
    "39",
    "If you said 78, gametes have half.",
    [
        ("Meiosis produces", ["four cells", "two cells", "one cell"], 0),
        ("Gametes have", ["half the chromosomes", "double", "the same number"], 0),
        ("Crossing over increases", ["variation", "chromosome number", "cell size"], 0),
    ],
)

les(
    4,
    3,
    ["HS-LS1-4", "HS-LS3-2"],
    "Comparing mitosis and meiosis",
    "Growth versus reproduction.",
    "Two kinds of division, two very different jobs.",
    [
        "Mitosis: body cells, 2 identical, same number",
        "Meiosis: sex cells, 4 different, half number",
        "Mitosis for growth and repair; meiosis for reproduction",
        "Both start with copying DNA",
    ],
    [
        "Healing a scrape: mitosis.",
        "Making pollen: meiosis.",
        "Both have prophase, metaphase, anaphase, telophase stages.",
    ],
    "Complete a comparison chart and sort ten scenarios.",
    "Mitosis: copies. Meiosis: mixes and halves.",
    "Make a one-page comparison poster.",
    {
        "diploid": "two sets of chromosomes",
        "haploid": "one set of chromosomes",
        "fertilization": "egg and sperm joining",
    },
    ["Mixing them up is a common exam error.", "Clear comparison makes both stick."],
    "Which produces genetically different cells?",
    "Meiosis",
    "If you said mitosis, mitosis makes identical copies.",
    [
        ("Repairing skin uses", ["mitosis", "meiosis"], 0),
        ("Haploid cells come from", ["meiosis", "mitosis"], 0),
        ("Mitosis makes how many cells?", ["2", "4", "1"], 0),
    ],
)

les(
    5,
    1,
    ["HS-LS1-2"],
    "Organ systems working together",
    "Teamwork inside the body.",
    "When you eat lunch, how many systems get involved?",
    [
        "Digestive breaks food into nutrients",
        "Circulatory carries nutrients and oxygen",
        "Respiratory exchanges gases",
        "Nervous and endocrine coordinate everything",
    ],
    [
        "Lunch: digestive absorbs glucose, circulatory delivers it.",
        "Exercise: respiratory and circulatory speed up.",
        "Fear: nervous and endocrine release adrenaline.",
    ],
    "Trace a nutrient from mouth to muscle cell across systems.",
    "Systems depend on each other.",
    "Write how three systems help you play a sport.",
    {
        "endocrine system": "glands that release hormones",
        "nervous system": "brain, spinal cord and nerves",
        "hormone": "a chemical messenger",
    },
    [
        "Health problems often involve several systems.",
        "It's core to biology and health.",
    ],
    "Which system delivers glucose to muscle cells?",
    "Circulatory",
    "If you said digestive, it absorbs the glucose; blood carries it.",
    [
        (
            "Chemical messengers are made by the",
            ["endocrine system", "skeletal system", "digestive system"],
            0,
        ),
        ("Gas exchange happens in the", ["lungs", "stomach", "bones"], 0),
        (
            "The brain is part of the",
            ["nervous system", "circulatory system", "respiratory system"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["HS-LS1-2"],
    "Defense and the immune system",
    "Keeping invaders out.",
    "You catch a cold, and a week later you're fine. What happened?",
    [
        "Barriers: skin and mucus",
        "White blood cells attack invaders",
        "Antibodies mark specific germs",
        "Vaccines train the immune system without the disease",
    ],
    [
        "A cut lets bacteria in; inflammation responds.",
        "Memory cells remember chickenpox.",
        "Vaccines expose the body to a harmless piece.",
    ],
    "Model an immune response as a comic strip.",
    "Barriers first, then targeted attack.",
    "Explain how handwashing helps the immune system.",
    {
        "pathogen": "a disease-causing organism",
        "antibody": "a protein that tags invaders",
        "vaccine": "a substance that trains immunity",
    },
    ["It explains illness and recovery.", "It informs health decisions."],
    "Why do you rarely get chickenpox twice?",
    "Memory cells recognize it and respond quickly",
    "If you said the virus disappears, it's the memory of the immune system that protects you.",
    [
        ("First line of defense", ["skin", "antibodies", "vaccines"], 0),
        ("Antibodies", ["mark specific invaders", "make food", "carry oxygen"], 0),
        (
            "Vaccines work by",
            ["training the immune system", "killing all bacteria", "replacing blood"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["HS-LS1-3"],
    "Homeostasis and feedback",
    "Keeping balance.",
    "Your body stays near 37 degrees C whether it's hot or cold outside. How?",
    [
        "Homeostasis keeps internal conditions stable",
        "Negative feedback reverses a change",
        "Positive feedback amplifies a change (rare)",
        "Examples: temperature, blood sugar, water balance",
    ],
    [
        "Too hot: sweat; too cold: shiver.",
        "High blood sugar: insulin lowers it.",
        "Positive feedback: blood clotting speeds up.",
    ],
    "Graph a feedback loop and analyze a blood sugar chart.",
    "Detect, respond, return to normal.",
    "Record how your body responds to cold or heat.",
    {
        "homeostasis": "maintaining stable internal conditions",
        "negative feedback": "a response that reverses a change",
        "set point": "the target value",
    },
    [
        "Diseases like diabetes are homeostasis failures.",
        "Feedback loops appear across science.",
    ],
    "Shivering when cold is which feedback?",
    "Negative feedback",
    "If you said positive, shivering reverses the drop in temperature.",
    [
        (
            "Insulin after a meal",
            ["lowers blood sugar", "raises blood sugar", "has no effect"],
            0,
        ),
        ("Sweating is", ["negative feedback", "positive feedback", "mutation"], 0),
        ("Homeostasis keeps conditions", ["stable", "changing wildly", "at zero"], 0),
    ],
)

les(
    6,
    1,
    ["HS-LS2-4"],
    "Energy in ecosystems",
    "Trophic levels and the 10% rule.",
    "Why are top predators rare?",
    [
        "Producers capture energy; consumers pass it on",
        "About 10% moves to each next level",
        "Biomass decreases up the pyramid",
        "Decomposers recycle matter, not energy",
    ],
    [
        "Grass 10,000 kcal to mice 1,000 to snakes 100 to hawks 10.",
        "Eating plants directly uses energy more efficiently.",
        "Fewer hawks than mice.",
    ],
    "Calculate energy and biomass pyramids from data.",
    "Energy shrinks at each level.",
    "Explain why a large predator needs a large territory.",
    {
        "trophic level": "a feeding step",
        "biomass": "total mass of organisms",
        "kilocalorie": "a unit of energy",
    },
    ["It explains food webs and fisheries.", "It uses proportional reasoning."],
    "Producers have 20,000 kcal. Tertiary consumers get about",
    "20 kcal",
    "If you said 200, you stopped at secondary consumers. Divide by 10 three times.",
    [
        ("Energy moving up a level is about", ["10%", "50%", "100%"], 0),
        (
            "Biomass is largest at the",
            ["producer level", "top predator level", "same everywhere"],
            0,
        ),
        ("Decomposers recycle", ["matter", "sunlight", "energy back to the sun"], 0),
    ],
)

les(
    6,
    2,
    ["HS-LS2-5"],
    "Biogeochemical cycles",
    "Carbon, nitrogen and water.",
    "Your body contains nitrogen. Where did it come from?",
    [
        "Carbon cycle: photosynthesis, respiration, combustion, decomposition",
        "Nitrogen cycle: bacteria fix nitrogen into usable forms",
        "Water cycle: evaporation, condensation, precipitation",
        "Humans change cycles: fossil fuels, fertilizers",
    ],
    [
        "Nitrogen-fixing bacteria on bean roots.",
        "Fertilizer runoff causes algae blooms.",
        "Burning fuel adds CO2.",
    ],
    "Draw the nitrogen cycle and add a human impact.",
    "Matter cycles, and we change the cycles.",
    "Find out what fertilizer contains and why.",
    {
        "nitrogen fixation": "turning air nitrogen into usable forms",
        "runoff": "water flowing over land",
        "eutrophication": "excess nutrients causing algae growth",
    },
    [
        "Cycles connect biology and Earth science.",
        "Human impacts are real-world issues.",
    ],
    "What organisms make nitrogen usable for plants?",
    "Bacteria",
    "If you said plants, plants can't use nitrogen gas directly.",
    [
        (
            "Nitrogen-fixing bacteria live on",
            ["legume roots", "leaves only", "rocks"],
            0,
        ),
        (
            "Fertilizer runoff can cause",
            ["algae blooms", "more oxygen in lakes", "nothing"],
            0,
        ),
        ("Combustion adds", ["carbon dioxide", "nitrogen gas only", "water only"], 0),
    ],
)

les(
    6,
    3,
    ["HS-LS2-1", "HS-LS2-2"],
    "Population dynamics",
    "Growth, limits and carrying capacity.",
    "Rabbits on an island with no predators. What happens over time?",
    [
        "Exponential growth: fast increase with unlimited resources",
        "Logistic growth: levels off at carrying capacity",
        "Limiting factors: food, space, predators, disease",
        "Predator and prey populations rise and fall together",
    ],
    [
        "J-curve: bacteria in fresh broth.",
        "S-curve: deer in a forest.",
        "Lynx and hare cycles.",
    ],
    "Graph and interpret population data sets.",
    "Growth meets limits.",
    "Find a population graph online and describe it.",
    {
        "carrying capacity": "the maximum population an environment supports",
        "exponential growth": "growth by a constant factor",
        "limiting factor": "something that slows growth",
    },
    ["It explains wildlife management.", "Graph reading is tested heavily."],
    "An S-shaped growth curve levels off at the",
    "Carrying capacity",
    "If you said birth rate, the level-off point is the carrying capacity.",
    [
        ("A J-shaped curve shows", ["exponential growth", "decline", "stability"], 0),
        (
            "Which is a limiting factor?",
            ["food supply", "the population's name", "colour"],
            0,
        ),
        (
            "If prey increase, predators usually",
            ["increase later", "decrease", "stay the same"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["HS-LS1-1", "HS-LS3-1"],
    "DNA structure",
    "The double helix.",
    "Every cell carries about two meters of DNA. What is it?",
    [
        "DNA is a double helix of nucleotides",
        "Bases: A, T, C, G",
        "A pairs with T; C pairs with G",
        "The order of bases is the genetic code",
    ],
    [
        "Strand ATCG pairs with TAGC.",
        "Sugar-phosphate backbone, bases inside.",
        "Genes are sections of DNA.",
    ],
    "Build a paper DNA model and write complementary strands.",
    "A with T, C with G.",
    "Write the complementary strand for AATGCC.",
    {
        "DNA": "deoxyribonucleic acid, the genetic material",
        "nucleotide": "a DNA building block",
        "base pair": "two matching bases",
    },
    ["DNA explains heredity and biotechnology.", "Base pairing is the key rule."],
    "Complement of GATTACA?",
    "CTAATGT",
    "If you wrote GATTACA again, swap each base for its partner.",
    [
        ("A pairs with", ["T", "C", "G"], 0),
        ("DNA's shape is a", ["double helix", "single circle", "cube"], 0),
        ("A gene is", ["a section of DNA", "a whole cell", "a protein"], 0),
    ],
)

les(
    7,
    2,
    ["HS-LS3-1", "HS-LS3-3"],
    "Genetics problems",
    "Punnett squares and probability.",
    "Two brown-eyed parents have a blue-eyed child. How?",
    [
        "Genotype: allele combination (BB, Bb, bb)",
        "Phenotype: the trait shown",
        "Homozygous: two same alleles; heterozygous: different",
        "Punnett squares give probabilities, not certainties",
    ],
    [
        "Bb x Bb: 1 BB, 2 Bb, 1 bb; 75% brown, 25% blue.",
        "Two brown-eyed carriers can have a blue-eyed child.",
        "Incomplete dominance: red x white gives pink.",
    ],
    "Solve eight Punnett square problems including one with incomplete dominance.",
    "Genotype is the code; phenotype is what shows.",
    "Solve a cross for a trait in a pet or plant.",
    {
        "genotype": "allele combination",
        "phenotype": "observable trait",
        "heterozygous": "having two different alleles",
    },
    ["Genetics problems are core biology.", "Probability links to math."],
    "Tt x tt. Percent tt?",
    "50%",
    "If you said 25%, the tt parent can only give t; half the boxes are tt.",
    [
        ("Bb is", ["heterozygous", "homozygous dominant", "homozygous recessive"], 0),
        ("The trait you can see is the", ["phenotype", "genotype", "allele"], 0),
        (
            "Red x white giving pink shows",
            ["incomplete dominance", "complete dominance", "mutation"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["HS-LS1-1"],
    "From DNA to protein",
    "Transcription and translation.",
    "DNA stays in the nucleus. Proteins are made outside. How does the message get out?",
    [
        "Transcription: DNA is copied into mRNA in the nucleus",
        "In RNA, U replaces T",
        "Translation: ribosomes read mRNA codons",
        "Each codon codes for an amino acid; amino acids form proteins",
    ],
    [
        "DNA TAC becomes mRNA AUG (start codon).",
        "Codon: three bases.",
        "A changed base can change the protein (mutation).",
    ],
    "Transcribe and translate short sequences with a codon chart.",
    "DNA to RNA to protein.",
    "Explain the process with a recipe analogy.",
    {
        "transcription": "copying DNA into mRNA",
        "translation": "building a protein from mRNA",
        "codon": "three bases coding an amino acid",
    },
    ["It explains how genes work.", "It's the central idea of molecular biology."],
    "Transcribe DNA strand ACG into mRNA.",
    "UGC",
    "If you wrote TGC, RNA uses U instead of T.",
    [
        ("Transcription happens in the", ["nucleus", "ribosome", "membrane"], 0),
        ("A codon is", ["three bases", "one base", "a whole gene"], 0),
        ("Proteins are made of", ["amino acids", "nucleotides", "sugars"], 0),
    ],
)

les(
    8,
    1,
    ["HS-LS4-1"],
    "Evidence for evolution",
    "Fossils, anatomy, DNA.",
    "How do we know whales evolved from land mammals?",
    [
        "Fossils show changes over time",
        "Homologous structures show common ancestry",
        "Vestigial structures are leftovers",
        "DNA similarities confirm relationships",
    ],
    [
        "Whale fossils with legs.",
        "Human arm, bat wing, whale flipper: same bones.",
        "Whales have tiny hip bones.",
    ],
    "Analyze evidence stations and write a CER on whale evolution.",
    "Many lines of evidence agree.",
    "Research one vestigial structure in humans.",
    {
        "homologous structure": "similar structure from a common ancestor",
        "vestigial structure": "a reduced structure with little function",
        "fossil record": "preserved remains over time",
    },
    ["Evolution unifies biology.", "Weighing evidence is a core skill."],
    "Bat wing and human arm share bones. These are",
    "Homologous structures",
    "If you said analogous, analogous structures have similar function but different origins.",
    [
        (
            "Whale hip bones are",
            ["vestigial", "homologous to fins", "new structures"],
            0,
        ),
        ("DNA similarity shows", ["relatedness", "size", "diet only"], 0),
        ("Fossils show", ["change over time", "nothing", "only modern life"], 0),
    ],
)

les(
    8,
    2,
    ["HS-LS4-2", "HS-LS4-4"],
    "Natural selection in depth",
    "Variation, inheritance, selection, time.",
    "Bacteria become resistant to antibiotics. Walk through how.",
    [
        "Variation exists in populations",
        "Some variations are heritable",
        "More offspring than can survive",
        "Individuals with helpful traits reproduce more; populations change",
    ],
    [
        "A few resistant bacteria survive treatment and multiply.",
        "Finch beak sizes changed during droughts.",
        "Individuals don't evolve; populations do.",
    ],
    "Simulate selection with beaks and seeds; graph the population change.",
    "VIST: variation, inheritance, selection, time.",
    "Explain why finishing antibiotics matters.",
    {
        "fitness": "ability to survive and reproduce",
        "adaptation": "a heritable trait that improves fitness",
        "selective pressure": "a factor that affects survival",
    },
    [
        "It explains medicine, farming and conservation.",
        "It's tested in every biology exam.",
    ],
    "Do individual bacteria become resistant because they need to?",
    "No; resistant ones already existed and survived",
    "If you said yes, mutations happen randomly; selection favours the useful ones.",
    [
        (
            "Natural selection needs",
            ["variation", "identical individuals", "no reproduction"],
            0,
        ),
        ("Who evolves?", ["populations", "individuals", "rocks"], 0),
        (
            "A drought favouring large beaks is a",
            ["selective pressure", "mutation", "vestigial trait"],
            0,
        ),
    ],
)

les(
    8,
    3,
    ["HS-LS4-1", "SEP 2"],
    "Reading cladograms and handing back",
    "Family trees of species.",
    "Which is more closely related to a bird: a crocodile or a lizard?",
    [
        "Cladograms show evolutionary relationships",
        "Nodes are common ancestors",
        "Species sharing a more recent node are more closely related",
        "Traits are added along the branches",
    ],
    [
        "Birds and crocodiles share a more recent ancestor than either does with lizards.",
        "Trait 'feathers' marks the bird branch.",
        "Read from the root outward.",
    ],
    "Interpret three cladograms and build one from a trait table.",
    "Closest shared node, closest relatives.",
    "Draw a cladogram for five animals using two traits.",
    {
        "cladogram": "a diagram of evolutionary relationships",
        "node": "a branch point showing a common ancestor",
        "derived trait": "a new trait shared by a group",
    },
    [
        "Cladograms appear in every biology unit on evolution.",
        "This hands you back ready for Biology Q1.",
    ],
    "On a cladogram, what does a node represent?",
    "A common ancestor",
    "If you said a living species, nodes are branch points, not tips.",
    [
        (
            "Species sharing a more recent node are",
            ["more closely related", "less related", "the same species"],
            0,
        ),
        ("Tips of a cladogram are", ["species or groups", "ancestors", "traits"], 0),
        (
            "Traits shown on branches are",
            ["shared derived traits", "random", "ages"],
            0,
        ),
    ],
)
