# S2. Middle school core ideas review (grades 8-9). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "S2",
    "subject": "science",
    "grades": "8-9",
    "band": 2,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 45,
    "weekPlan": [
        "Earth and space: the solar system, gravity, and seasons and moon phases",
        "Earth's systems: rock cycle, plate tectonics and the water cycle",
        "Weather, climate and human impacts",
        "Life: cells, body systems and organisms' needs",
        "Ecosystems: food webs, energy flow and cycling matter",
        "Heredity, variation and natural selection",
        "Matter: particles, states, properties and chemical change",
        "Forces, motion, energy and waves",
    ],
    "preCheck": [
        {
            "q": "Earth has seasons mainly because",
            "c": [
                "its axis is tilted",
                "it moves closer to the sun in summer",
                "the moon blocks sunlight",
            ],
            "a": 0,
            "lesson": "gap-s2-w1s3",
        },
        {
            "q": "Mountains like the Himalayas form where",
            "c": ["tectonic plates collide", "rivers meet", "deserts spread"],
            "a": 0,
            "lesson": "gap-s2-w2s2",
        },
        {
            "q": "Weather is",
            "c": [
                "short-term conditions",
                "the average over 30 years",
                "the same as climate",
            ],
            "a": 0,
            "lesson": "gap-s2-w3s1",
        },
        {
            "q": "The basic unit of life is the",
            "c": ["cell", "organ", "atom"],
            "a": 0,
            "lesson": "gap-s2-w4s1",
        },
        {
            "q": "In a food chain, energy flows from",
            "c": [
                "producers to consumers",
                "consumers to producers",
                "decomposers to the sun",
            ],
            "a": 0,
            "lesson": "gap-s2-w5s1",
        },
        {
            "q": "Traits are passed from parents to offspring through",
            "c": ["genes", "habits", "food"],
            "a": 0,
            "lesson": "gap-s2-w6s1",
        },
        {
            "q": "Which is a chemical change?",
            "c": ["burning wood", "melting ice", "cutting paper"],
            "a": 0,
            "lesson": "gap-s2-w7s3",
        },
        {
            "q": "Pushing harder on a cart with the same mass makes it",
            "c": ["speed up more", "speed up less", "stop"],
            "a": 0,
            "lesson": "gap-s2-w8s1",
        },
    ],
    "preCheckRule": "Give all eight items. A learner reviews only the weeks whose item they missed and joins the rest of the group for the checkpoint; all right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "Gravity keeps the planets",
                "c": ["orbiting the sun", "spinning faster", "the same size"],
                "a": 0,
            },
            {
                "q": "A lunar eclipse happens when",
                "c": [
                    "Earth is between the sun and moon",
                    "the moon is between Earth and sun",
                    "the sun is between Earth and moon",
                ],
                "a": 0,
            },
            {
                "q": "Sedimentary rock forms from",
                "c": [
                    "layers of pressed sediment",
                    "cooled lava",
                    "heat and pressure on rock",
                ],
                "a": 0,
            },
            {
                "q": "Water vapour turning into clouds is",
                "c": ["condensation", "evaporation", "precipitation"],
                "a": 0,
            },
            {
                "q": "Burning fossil fuels adds which gas linked to warming?",
                "c": ["carbon dioxide", "oxygen", "nitrogen"],
                "a": 0,
            },
            {
                "q": "Plant cells have, but animal cells lack,",
                "c": ["cell walls and chloroplasts", "nuclei", "cell membranes"],
                "a": 0,
            },
            {
                "q": "The system that carries oxygen to cells is the",
                "c": ["circulatory system", "digestive system", "skeletal system"],
                "a": 0,
            },
            {
                "q": "Decomposers",
                "c": [
                    "break down dead matter",
                    "make food from sunlight",
                    "only eat plants",
                ],
                "a": 0,
            },
            {
                "q": "Only about what share of energy passes to the next level of a food chain?",
                "c": ["10%", "90%", "50%"],
                "a": 0,
            },
            {
                "q": "A helpful trait that becomes more common over generations shows",
                "c": ["natural selection", "weather", "a chemical change"],
                "a": 0,
            },
            {
                "q": "In a solid, particles",
                "c": [
                    "vibrate in fixed positions",
                    "move freely far apart",
                    "don't move at all",
                ],
                "a": 0,
            },
            {
                "q": "Density = ",
                "c": ["mass / volume", "volume / mass", "mass x volume"],
                "a": 0,
            },
            {
                "q": "In a chemical reaction, mass is",
                "c": ["conserved", "created", "destroyed"],
                "a": 0,
            },
            {
                "q": "A ball at the top of a hill has the most",
                "c": ["potential energy", "kinetic energy", "sound energy"],
                "a": 0,
            },
            {
                "q": "Sound waves need",
                "c": ["a medium like air or water", "empty space", "light"],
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
    ["MS-ESS1-3"],
    "The solar system and scale",
    "Sun, planets and huge distances.",
    "If the sun were a beach ball, how far away would Earth be? About 25 meters.",
    [
        "The sun is a star at the centre of our solar system",
        "Eight planets: four rocky inner, four gas and ice giants outer",
        "Moons, asteroids and comets also orbit",
        "Distances are enormous compared with sizes",
    ],
    [
        "Inner: Mercury, Venus, Earth, Mars.",
        "Outer: Jupiter, Saturn, Uranus, Neptune.",
        "The asteroid belt lies between Mars and Jupiter.",
    ],
    "Build a pocket scale model of the solar system on a strip of paper.",
    "Rocky inside, giants outside, lots of space.",
    "Look up one planet and write three facts.",
    {
        "solar system": "the sun and everything that orbits it",
        "orbit": "a curved path around an object",
        "asteroid": "a rocky object orbiting the sun",
    },
    ["Scale shows why space travel is hard.", "It sets up gravity and orbits."],
    "Is Mars an inner or outer planet?",
    "Inner",
    "If you said outer, Mars is the fourth planet, before the asteroid belt.",
    [
        ("The largest planet is", ["Jupiter", "Earth", "Mars"], 0),
        ("The sun is a", ["star", "planet", "moon"], 0),
        ("Which is a gas giant?", ["Saturn", "Venus", "Mercury"], 0),
    ],
)

les(
    1,
    2,
    ["MS-ESS1-2", "MS-PS2-4"],
    "Gravity and orbits",
    "Why planets don't fly away.",
    "Swing a ball on a string. What happens if you let go?",
    [
        "Gravity pulls all masses toward each other",
        "More mass means stronger gravity",
        "Closer objects pull harder",
        "Gravity plus forward motion makes an orbit",
    ],
    [
        "The sun's gravity holds Earth in orbit.",
        "The moon's gravity causes tides.",
        "Without gravity, Earth would move in a straight line.",
    ],
    "Model an orbit with a ball on a string; explain each part.",
    "Gravity pulls, motion keeps it going around.",
    "Explain to someone why the moon doesn't fall to Earth.",
    {
        "gravity": "a force of attraction between masses",
        "mass": "amount of matter",
        "tide": "rise and fall of sea level",
    },
    ["Gravity shapes the whole universe.", "It returns in physics."],
    "Would a heavier planet have stronger or weaker gravity?",
    "Stronger",
    "If you said weaker, more mass means a stronger pull.",
    [
        ("Gravity depends on", ["mass and distance", "colour", "temperature only"], 0),
        (
            "Tides are caused mainly by",
            ["the moon's gravity", "wind", "earthquakes"],
            0,
        ),
        (
            "If gravity vanished, Earth would",
            ["move off in a straight line", "orbit faster", "stop"],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["MS-ESS1-1"],
    "Seasons, moon phases and eclipses",
    "Tilt and position.",
    "It's summer here and winter in Australia. Same sun. How?",
    [
        "Earth's axis is tilted about 23.5 degrees",
        "The hemisphere tilted toward the sun gets more direct light: summer",
        "Moon phases come from seeing different parts of the lit half",
        "Eclipses happen when one body blocks another's light",
    ],
    [
        "June: north tilted toward sun, northern summer.",
        "Full moon: Earth between sun and moon.",
        "Solar eclipse: moon between sun and Earth.",
    ],
    "Model seasons and phases with a lamp, a globe and a ball.",
    "Tilt makes seasons; position makes phases.",
    "Observe the moon for three nights and sketch it.",
    {
        "axis": "an imaginary line Earth spins around",
        "phase": "the shape of the lit moon we see",
        "eclipse": "when one body blocks light to another",
    },
    ["The tilt myth (closer in summer) is very common.", "Models make 3D ideas clear."],
    "During a solar eclipse, what is in the middle?",
    "The moon",
    "If you said Earth, that's a lunar eclipse.",
    [
        (
            "Seasons are caused by",
            ["Earth's tilt", "distance from the sun", "the moon"],
            0,
        ),
        (
            "A full moon happens when",
            [
                "Earth is between sun and moon",
                "the moon is between Earth and sun",
                "the moon is hidden",
            ],
            0,
        ),
        (
            "When it's summer in the north, the south has",
            ["winter", "summer", "spring"],
            0,
        ),
    ],
)

les(
    2,
    1,
    ["MS-ESS2-1"],
    "The rock cycle",
    "Rocks change form over time.",
    "This rock was once lava. That one was once sand. How?",
    [
        "Igneous: cooled magma or lava",
        "Sedimentary: pressed layers of sediment",
        "Metamorphic: changed by heat and pressure",
        "Any rock can become any other type",
    ],
    [
        "Granite and basalt: igneous.",
        "Sandstone and limestone: sedimentary.",
        "Marble from limestone: metamorphic.",
    ],
    "Rock sorting lab and a rock-cycle diagram.",
    "Cool, press or squeeze.",
    "Find a rock outside and guess its type with reasons.",
    {
        "igneous": "rock from cooled molten rock",
        "sedimentary": "rock from pressed layers",
        "metamorphic": "rock changed by heat and pressure",
    },
    ["Rocks record Earth's history.", "The cycle shows matter is recycled."],
    "Limestone heated and squeezed deep underground becomes",
    "Marble (metamorphic)",
    "If you said igneous, it didn't melt; heat and pressure changed it.",
    [
        (
            "Fossils are usually found in",
            ["sedimentary rock", "igneous rock", "lava"],
            0,
        ),
        ("Cooled lava forms", ["igneous rock", "sedimentary rock", "soil only"], 0),
        ("Heat and pressure make", ["metamorphic rock", "sediment", "magma only"], 0),
    ],
)

les(
    2,
    2,
    ["MS-ESS2-2", "MS-ESS2-3"],
    "Plate tectonics",
    "Earth's moving puzzle pieces.",
    "Africa and South America fit like puzzle pieces. Coincidence?",
    [
        "Earth's crust is broken into plates",
        "Plates move a few centimeters a year",
        "Collide: mountains; pull apart: rift or new ocean floor; slide: earthquakes",
        "Evidence: fitting coastlines, matching fossils, sea-floor ages",
    ],
    [
        "Himalayas: India colliding with Asia.",
        "Mid-Atlantic Ridge: plates pulling apart.",
        "San Andreas Fault: plates sliding past.",
    ],
    "Map earthquakes and volcanoes and find the plate edges.",
    "Plates move; edges are where the action is.",
    "Find the nearest plate boundary to where you live.",
    {
        "tectonic plate": "a large piece of Earth's crust",
        "boundary": "where plates meet",
        "fault": "a crack where rocks move",
    },
    [
        "It explains earthquakes and volcanoes.",
        "It shows how evidence builds a theory.",
    ],
    "What happens where two plates pull apart under the ocean?",
    "New sea floor forms (a ridge)",
    "If you said mountains, those form where plates collide.",
    [
        ("Plates move about", ["a few cm a year", "a mile a day", "not at all"], 0),
        (
            "Most earthquakes happen",
            ["at plate boundaries", "in the middle of plates", "in space"],
            0,
        ),
        (
            "Matching fossils on two continents is evidence of",
            ["plate movement", "weather", "erosion only"],
            0,
        ),
    ],
)

les(
    2,
    3,
    ["MS-ESS2-4"],
    "The water cycle",
    "Water on the move.",
    "The water you drink may once have been in a dinosaur. How?",
    [
        "Evaporation: liquid to vapour, driven by the sun",
        "Condensation: vapour to droplets (clouds)",
        "Precipitation: rain, snow, hail",
        "Runoff and groundwater return water to oceans",
    ],
    [
        "Puddle drying: evaporation.",
        "Cold glass sweating: condensation.",
        "Snow melting into a river: runoff.",
    ],
    "Build a water cycle in a bag and label each process.",
    "Sun powers it; gravity brings it down.",
    "Spot three water cycle processes at home.",
    {
        "evaporation": "liquid turning to gas",
        "condensation": "gas turning to liquid",
        "precipitation": "water falling from clouds",
    },
    ["Water is recycled, never used up.", "It drives weather."],
    "Drops forming on a cold can are",
    "Condensation",
    "If you said evaporation, water is turning from gas to liquid, not the reverse.",
    [
        ("What powers evaporation?", ["the sun", "the moon", "gravity"], 0),
        ("Clouds form by", ["condensation", "evaporation", "runoff"], 0),
        ("Snow is", ["precipitation", "evaporation", "groundwater"], 0),
    ],
)

les(
    3,
    1,
    ["MS-ESS2-5", "MS-ESS2-6"],
    "Weather versus climate",
    "Today versus the long run.",
    "'It's cold today, so global warming isn't real.' What's wrong with that?",
    [
        "Weather: conditions over hours or days",
        "Climate: average conditions over 30+ years",
        "Air masses and fronts change weather",
        "Latitude, oceans and altitude shape climate",
    ],
    [
        "Weather: rain this afternoon.",
        "Climate: the Southeast is warm and humid.",
        "A cold front brings storms, then cooler air.",
    ],
    "Sort twenty statements into weather and climate.",
    "Weather is your mood; climate is your personality.",
    "Track weather for a week and compare with your area's climate averages.",
    {
        "weather": "short-term atmospheric conditions",
        "climate": "long-term average weather",
        "front": "a boundary between air masses",
    },
    [
        "Confusing them leads to bad conclusions.",
        "Climate change is about long-term averages.",
    ],
    "'Phoenix averages 2 inches of summer rain.' Weather or climate?",
    "Climate",
    "If you said weather, an average over years describes climate.",
    [
        ("Climate is measured over about", ["30 years", "a week", "a day"], 0),
        ("'A storm tomorrow' is", ["weather", "climate"], 0),
        (
            "A cold front often brings",
            ["storms then cooler air", "nothing", "heat waves"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["MS-ESS3-5"],
    "Climate change",
    "Greenhouse gases and evidence.",
    "A car in the sun gets hot inside. How is Earth like that?",
    [
        "Greenhouse gases trap heat in the atmosphere",
        "Burning fossil fuels adds carbon dioxide",
        "Evidence: rising temperatures, melting ice, rising seas",
        "Reducing emissions slows warming",
    ],
    [
        "CO2 has risen from about 280 to over 420 parts per million since 1800.",
        "Glaciers shrinking worldwide.",
        "Solutions: renewable energy, efficiency.",
    ],
    "Analyze a temperature-and-CO2 graph and write a CER.",
    "More greenhouse gas, more trapped heat.",
    "List three ways your household uses fossil fuels.",
    {
        "greenhouse effect": "warming from gases trapping heat",
        "carbon dioxide": "a greenhouse gas from burning fuels",
        "fossil fuel": "coal, oil or gas",
    },
    [
        "It's a major issue of your lifetime.",
        "Reading data graphs builds science literacy.",
    ],
    "Which human activity adds the most CO2?",
    "Burning fossil fuels",
    "If you said breathing, people breathe out CO2 but burning fuels adds far more.",
    [
        ("Greenhouse gases", ["trap heat", "block all sunlight", "cool Earth"], 0),
        (
            "Which is evidence of warming?",
            ["shrinking glaciers", "a cold day", "a snowy winter"],
            0,
        ),
        (
            "Which reduces emissions?",
            ["solar power", "more coal", "longer car trips"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["MS-ESS3-3", "MS-ESS3-4"],
    "Human impact and resources",
    "Using Earth wisely.",
    "Where does your water, power and trash come from and go?",
    [
        "Renewable: replaced naturally (sun, wind, water)",
        "Nonrenewable: limited (oil, coal, minerals)",
        "Population growth increases resource use",
        "Engineering solutions reduce impact",
    ],
    [
        "Recycling aluminium saves 95% of the energy.",
        "Overfishing reduces fish populations.",
        "Rain gardens reduce runoff pollution.",
    ],
    "Design a plan to reduce one school impact.",
    "Use less, use renewable, design better.",
    "Do a one-day trash audit at home.",
    {
        "renewable": "naturally replaced",
        "nonrenewable": "limited supply",
        "sustainable": "able to continue long-term",
    },
    ["Resource choices affect the future.", "It links science and civic action."],
    "Is wind renewable or nonrenewable?",
    "Renewable",
    "If you said nonrenewable, wind keeps blowing; it isn't used up.",
    [
        ("Coal is", ["nonrenewable", "renewable"], 0),
        (
            "Which reduces impact?",
            ["reusing bottles", "littering", "leaving lights on"],
            0,
        ),
        (
            "Growing population usually",
            ["increases resource use", "decreases resource use", "has no effect"],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["MS-LS1-1", "MS-LS1-2"],
    "Cells",
    "The units of life.",
    "Every living thing, from a bacterium to you, is made of cells.",
    [
        "All living things are made of one or more cells",
        "Nucleus: holds DNA",
        "Cell membrane: controls what enters and leaves",
        "Plant cells add a cell wall and chloroplasts",
    ],
    [
        "Mitochondria release energy from food.",
        "Chloroplasts make food using light.",
        "Bacteria have no nucleus.",
    ],
    "Microscope or image lab: compare onion and cheek cells.",
    "Same basic parts, plants add a wall and chloroplasts.",
    "Make an analogy: a cell is like a city. Match five parts.",
    {
        "cell": "the basic unit of life",
        "nucleus": "control centre holding DNA",
        "organelle": "a part of a cell with a job",
    },
    ["Biology starts with cells.", "Cell parts explain health and disease."],
    "Which organelle makes food in plants?",
    "Chloroplast",
    "If you said mitochondria, those release energy from food; chloroplasts make it.",
    [
        ("Holds DNA", ["nucleus", "membrane", "wall"], 0),
        (
            "Plant cells have, animal cells don't:",
            ["cell wall", "nucleus", "membrane"],
            0,
        ),
        ("Releases energy from food", ["mitochondria", "chloroplast", "cell wall"], 0),
    ],
)

les(
    4,
    2,
    ["MS-LS1-3"],
    "Body systems",
    "Cells to tissues to organs to systems.",
    "When you run, which systems are working together?",
    [
        "Cells form tissues; tissues form organs; organs form systems",
        "Circulatory: carries oxygen and nutrients",
        "Respiratory: takes in oxygen, removes CO2",
        "Digestive, nervous, muscular and skeletal work together",
    ],
    [
        "Running: muscles, heart, lungs, nerves all working.",
        "Heart is an organ; cardiac muscle is a tissue.",
        "Digestive system breaks food into nutrients for cells.",
    ],
    "Map how three systems work together during exercise.",
    "Systems team up.",
    "Measure your pulse before and after jumping jacks and explain the change.",
    {
        "tissue": "a group of similar cells",
        "organ": "a structure made of tissues",
        "system": "organs working together",
    },
    [
        "Health depends on systems cooperating.",
        "It's core to biology and health classes.",
    ],
    "Order from smallest: organ, cell, system, tissue.",
    "cell, tissue, organ, system",
    "If you put organ before tissue, organs are made of tissues.",
    [
        (
            "Carries oxygen to cells",
            ["circulatory system", "skeletal system", "digestive system"],
            0,
        ),
        (
            "The lungs belong to the",
            ["respiratory system", "nervous system", "muscular system"],
            0,
        ),
        ("A group of similar cells is a", ["tissue", "system", "organ"], 0),
    ],
)

les(
    4,
    3,
    ["MS-LS1-6", "MS-LS1-7"],
    "Photosynthesis and respiration",
    "Making and using food.",
    "Plants make food. You eat food. Where does the energy come from first?",
    [
        "Photosynthesis: plants use light, water and CO2 to make sugar and oxygen",
        "Cellular respiration: cells use sugar and oxygen to release energy",
        "They are opposite processes",
        "Energy flows from the sun through living things",
    ],
    [
        "6CO2 + 6H2O + light energy gives sugar + 6O2.",
        "Respiration releases CO2 and water.",
        "A leaf in light gives off oxygen.",
    ],
    "Compare the two processes in a T-chart; analyze an elodea bubble experiment.",
    "Plants make it; all cells use it.",
    "Explain why forests matter for the air.",
    {
        "photosynthesis": "making sugar using light",
        "cellular respiration": "releasing energy from sugar",
        "glucose": "a sugar made by plants",
    },
    ["It explains where all food energy comes from.", "It links to the carbon cycle."],
    "What gas do plants release in photosynthesis?",
    "Oxygen",
    "If you said carbon dioxide, that's taken in; oxygen is given off.",
    [
        (
            "Photosynthesis needs",
            ["light, water and carbon dioxide", "only soil", "only oxygen"],
            0,
        ),
        (
            "Respiration happens in",
            ["all living cells", "only plants", "only animals"],
            0,
        ),
        ("Respiration releases", ["energy", "sunlight", "chlorophyll"], 0),
    ],
)

les(
    5,
    1,
    ["MS-LS2-3"],
    "Food chains and webs",
    "Who eats whom.",
    "Grass, rabbit, fox. Where does the fox's energy start?",
    [
        "Producers make their own food",
        "Consumers eat other organisms",
        "Decomposers break down dead matter",
        "Food webs show many connected chains",
    ],
    [
        "Grass (producer) to rabbit (primary consumer) to fox (secondary consumer).",
        "Fungi decompose fallen leaves.",
        "Removing one species affects the web.",
    ],
    "Build a food web from organism cards and predict effects of removing one.",
    "Arrows show energy moving.",
    "Draw a food web for a backyard or park.",
    {
        "producer": "makes its own food",
        "consumer": "eats other organisms",
        "decomposer": "breaks down dead matter",
    },
    ["Ecosystems depend on connections.", "It explains why species loss matters."],
    "In a food chain, which way do arrows point?",
    "From the eaten to the eater",
    "If you pointed them from fox to rabbit, arrows show energy going into the fox.",
    [
        ("Plants are", ["producers", "consumers", "decomposers"], 0),
        ("Mushrooms are usually", ["decomposers", "producers", "carnivores"], 0),
        (
            "If rabbits disappear, foxes",
            ["have less food", "have more food", "aren't affected"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["MS-LS2-3"],
    "Energy pyramids",
    "Most energy is lost at each step.",
    "Why are there fewer lions than zebras?",
    [
        "Only about 10% of energy passes to the next level",
        "The rest is used for life or lost as heat",
        "So there are fewer organisms at higher levels",
        "Pyramids show this shape",
    ],
    [
        "10,000 units in grass, 1,000 in rabbits, 100 in foxes.",
        "Top predators are rare.",
        "Eating lower on the chain uses energy more efficiently.",
    ],
    "Calculate energy at each level for three pyramids.",
    "About 10% moves up.",
    "Explain why a field supports more mice than hawks.",
    {
        "energy pyramid": "a diagram of energy at each level",
        "trophic level": "a step in a food chain",
        "10% rule": "about a tenth of energy passes up",
    },
    ["It explains population sizes.", "It uses ratio skills from math."],
    "Producers have 5,000 units. How much reaches secondary consumers?",
    "50 units",
    "If you said 500, that's primary consumers; take 10% again.",
    [
        ("About what share of energy moves up a level?", ["10%", "90%", "100%"], 0),
        (
            "Most energy at each level is",
            ["used or lost as heat", "stored forever", "passed up"],
            0,
        ),
        (
            "Which level has the most energy?",
            ["producers", "top predators", "secondary consumers"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["MS-LS2-1", "MS-LS2-4"],
    "Cycling matter and ecosystem change",
    "Matter recycles; populations shift.",
    "Energy flows through, but atoms get reused. How?",
    [
        "Carbon cycles through photosynthesis, respiration and decomposition",
        "Nutrients return to soil through decomposers",
        "Limited resources limit populations",
        "Changes like drought or invasive species shift ecosystems",
    ],
    [
        "A carbon atom: air, leaf, rabbit, air.",
        "Drought reduces plants, then herbivores.",
        "Invasive species outcompete natives.",
    ],
    "Trace a carbon atom through a diagram; analyze a population graph.",
    "Energy flows, matter cycles.",
    "Find an example of an invasive species in your state.",
    {
        "carbon cycle": "the path of carbon through living and non-living things",
        "limiting factor": "something that limits a population",
        "invasive species": "a non-native species that spreads harmfully",
    },
    ["It connects living and non-living parts.", "It explains ecosystem disruptions."],
    "What returns nutrients to the soil?",
    "Decomposers",
    "If you said producers, they take nutrients from soil; decomposers return them.",
    [
        ("Matter in ecosystems is", ["recycled", "used up forever", "created"], 0),
        (
            "Which is a limiting factor?",
            ["food supply", "the colour of the sky", "the name of the species"],
            0,
        ),
        ("Plants take carbon from", ["the air", "rocks only", "sunlight"], 0),
    ],
)

les(
    6,
    1,
    ["MS-LS3-1", "MS-LS3-2"],
    "Genes and inheritance",
    "Why you look like your family.",
    "You have your mom's eyes and your dad's smile. How?",
    [
        "DNA carries genes; genes carry instructions for traits",
        "You get one copy of each gene from each parent",
        "Dominant alleles show when present; recessive need two copies",
        "Punnett squares predict probabilities",
    ],
    [
        "Brown eyes (B) dominant over blue (b).",
        "Bb x Bb: 3/4 chance of brown, 1/4 blue.",
        "Sexual reproduction mixes genes.",
    ],
    "Complete Punnett squares for four crosses.",
    "One from each parent; dominant shows.",
    "List traits you share with family members.",
    {
        "gene": "a section of DNA for a trait",
        "allele": "a version of a gene",
        "dominant": "an allele that shows when present",
    },
    ["Genetics explains variation.", "Punnett squares preview probability."],
    "Bb x bb. Chance of bb?",
    "1/2 (50%)",
    "If you said 1/4, draw the square: two of four boxes are bb.",
    [
        (
            "You get genes from",
            ["both parents", "only your mother", "only your father"],
            0,
        ),
        (
            "A recessive trait shows when an organism has",
            ["two recessive alleles", "one recessive allele", "one dominant allele"],
            0,
        ),
        ("BB x bb offspring are all", ["Bb", "BB", "bb"], 0),
    ],
)

les(
    6,
    2,
    ["MS-LS3-1", "MS-LS4-5"],
    "Mutations and variation",
    "Changes in DNA.",
    "Why aren't siblings identical, unless they're twins?",
    [
        "Mutations are changes in DNA",
        "They can be harmful, helpful or neutral",
        "Sexual reproduction shuffles genes, creating variation",
        "Variation is the raw material for evolution",
    ],
    [
        "Sickle cell: harmful but protects against malaria.",
        "Lactose tolerance in adults: a helpful mutation in some populations.",
        "Many mutations have no effect.",
    ],
    "Classify mutation examples and discuss environment effects.",
    "Variation comes from shuffling and mutation.",
    "Find two variations among family members or pets.",
    {
        "mutation": "a change in DNA",
        "variation": "differences among individuals",
        "neutral": "neither helpful nor harmful",
    },
    ["Variation is why populations survive change.", "It links genetics to evolution."],
    "Is every mutation harmful?",
    "No; many are neutral and some are helpful",
    "If you said yes, consider lactose tolerance, a helpful mutation.",
    [
        ("A mutation is", ["a change in DNA", "a type of cell", "a body system"], 0),
        (
            "Sexual reproduction increases",
            ["variation", "identical offspring", "mutations only"],
            0,
        ),
        (
            "Variation helps populations",
            ["adapt to change", "stay the same", "disappear"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["MS-LS4-2", "MS-LS4-4"],
    "Natural selection",
    "Survival of the best fit.",
    "In a snowy forest, which mouse survives better: brown or white?",
    [
        "Individuals vary",
        "Some traits help survival and reproduction",
        "Those individuals have more offspring",
        "Over generations, helpful traits become common",
    ],
    [
        "White mice in snow are hidden from hawks.",
        "Antibiotic-resistant bacteria survive and multiply.",
        "Peppered moths darkened in sooty cities.",
    ],
    "Run a bead predator simulation and graph the results.",
    "Variation, selection, inheritance, time.",
    "Explain how a trait of a local animal helps it survive.",
    {
        "natural selection": "better-suited individuals reproduce more",
        "adaptation": "a trait that helps survival",
        "evolution": "change in a population over generations",
    },
    ["It explains the diversity of life.", "It's central to high school biology."],
    "Why did dark moths become common in sooty cities?",
    "Birds saw light moths more easily on dark trees, so dark moths survived and reproduced",
    "If you said moths changed colour on purpose, individuals don't change; the population does.",
    [
        (
            "Natural selection acts on",
            ["variation", "wishes", "only one individual"],
            0,
        ),
        ("Helpful traits become", ["more common", "less common", "the same"], 0),
        (
            "Antibiotic resistance is an example of",
            ["natural selection", "photosynthesis", "weather"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["MS-PS1-1", "MS-PS1-4"],
    "Atoms, molecules and states",
    "Particles in motion.",
    "Ice, water and steam are the same stuff. What's different?",
    [
        "Matter is made of atoms; atoms join into molecules",
        "Solids: particles vibrate in place",
        "Liquids: particles slide past each other",
        "Gases: particles move fast and far apart",
    ],
    [
        "H2O: two hydrogen, one oxygen.",
        "Heating adds energy so particles move faster.",
        "Melting point of ice: 0 degrees C.",
    ],
    "Particle model drawings for each state; act out the states.",
    "Add energy, particles speed up.",
    "Observe ice melting and explain it with particles.",
    {
        "atom": "the smallest unit of an element",
        "molecule": "atoms bonded together",
        "state of matter": "solid, liquid or gas",
    },
    ["Particle models explain most of chemistry.", "They return in high school."],
    "What happens to particles when a liquid freezes?",
    "They slow down and lock into fixed positions",
    "If you said they speed up, freezing removes energy.",
    [
        (
            "In a gas, particles are",
            ["far apart and fast", "fixed in place", "touching and slow"],
            0,
        ),
        ("H2O has how many atoms?", ["3", "2", "1"], 0),
        ("Adding heat makes particles", ["move faster", "move slower", "disappear"], 0),
    ],
)

les(
    7,
    2,
    ["MS-PS1-2"],
    "Properties and density",
    "How to identify a substance.",
    "Why does a log float but a pebble sinks?",
    [
        "Physical properties: colour, hardness, melting point, density",
        "Density = mass / volume",
        "Less dense than water (1 g/mL) floats",
        "Properties identify substances",
    ],
    [
        "Wood about 0.6 g/mL floats.",
        "Iron about 7.9 g/mL sinks.",
        "50 g / 25 mL = 2 g/mL.",
    ],
    "Measure mass and volume of objects and calculate densities.",
    "Density is mass per volume.",
    "Test five objects for float or sink and explain with density.",
    {
        "density": "mass per unit volume",
        "physical property": "a trait observed without changing the substance",
        "buoyancy": "the upward push of a fluid",
    },
    ["Density explains floating, layers and weather.", "It uses ratio skills."],
    "Mass 60 g, volume 20 mL. Density?",
    "3 g/mL",
    "If you said 1,200, divide mass by volume, don't multiply.",
    [
        ("Density =", ["mass / volume", "mass x volume", "volume / mass"], 0),
        ("An object with density 0.8 g/mL in water will", ["float", "sink"], 0),
        (
            "Which is a physical property?",
            ["boiling point", "ability to burn", "rusting"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["MS-PS1-2", "MS-PS1-5"],
    "Physical and chemical changes",
    "New substance or not?",
    "Tearing paper and burning paper. Which makes something new?",
    [
        "Physical change: form changes, substance stays",
        "Chemical change: new substances form",
        "Signs: gas, colour change, temperature change, light, precipitate",
        "Mass is conserved in both",
    ],
    [
        "Melting, dissolving, cutting: physical.",
        "Rusting, baking, burning: chemical.",
        "Vinegar plus baking soda: gas bubbles, chemical.",
    ],
    "Lab stations: classify six changes and record evidence.",
    "New substance means chemical.",
    "Find three chemical changes in a kitchen.",
    {
        "physical change": "a change without a new substance",
        "chemical change": "a change forming a new substance",
        "conservation of mass": "mass stays the same in a reaction",
    },
    [
        "Chemistry is the study of chemical changes.",
        "Signs of change help you identify reactions.",
    ],
    "Is dissolving sugar in water physical or chemical?",
    "Physical",
    "If you said chemical, the sugar is still sugar; evaporating the water gets it back.",
    [
        (
            "Which is a chemical change?",
            ["rusting iron", "melting butter", "breaking glass"],
            0,
        ),
        (
            "A sign of a chemical change is",
            ["gas bubbles forming", "changing shape", "being cut"],
            0,
        ),
        ("In a reaction, total mass", ["stays the same", "increases", "disappears"], 0),
    ],
)

les(
    8,
    1,
    ["MS-PS2-2"],
    "Forces and Newton's laws",
    "Pushes, pulls and motion.",
    "Why does a soccer ball keep rolling, then stop?",
    [
        "Objects keep moving or stay still unless a force acts (inertia)",
        "More force means more acceleration; more mass means less (F = ma)",
        "Every action has an equal and opposite reaction",
        "Friction slows motion",
    ],
    [
        "A ball stops because of friction.",
        "Pushing an empty cart vs a full cart.",
        "A rocket pushes gas down; gas pushes rocket up.",
    ],
    "Cart lab: change force and mass and measure motion.",
    "Unbalanced forces change motion.",
    "Find examples of each law in sports.",
    {
        "force": "a push or pull",
        "inertia": "resistance to change in motion",
        "friction": "a force that resists sliding",
    },
    ["Forces explain all motion.", "These laws are the base of physics."],
    "Same push, heavier cart. More or less acceleration?",
    "Less",
    "If you said more, more mass resists change in motion.",
    [
        (
            "A ball rolling to a stop is slowed by",
            ["friction", "inertia", "gravity only"],
            0,
        ),
        (
            "F = ma means more force gives",
            ["more acceleration", "less acceleration", "no change"],
            0,
        ),
        ("Jumping off a boat pushes the boat", ["backward", "forward", "nowhere"], 0),
    ],
)

les(
    8,
    2,
    ["MS-PS3-1", "MS-PS3-2", "MS-PS3-5"],
    "Kinetic and potential energy",
    "Stored and moving energy.",
    "A roller coaster climbs, then drops. Where's the energy?",
    [
        "Kinetic energy: energy of motion, more with speed and mass",
        "Potential energy: stored energy, more with height",
        "Energy changes form but is conserved",
        "Some energy turns into heat from friction",
    ],
    [
        "Top of the hill: most potential energy.",
        "Bottom: most kinetic energy.",
        "Brakes turn kinetic energy to heat.",
    ],
    "Ramp-and-ball lab: track energy changes at each point.",
    "Height stores it, motion spends it.",
    "Find three energy transformations at home.",
    {
        "kinetic energy": "energy of motion",
        "potential energy": "stored energy",
        "conservation of energy": "energy isn't created or destroyed",
    },
    [
        "Energy is the core idea of physics and chemistry.",
        "It explains machines and power plants.",
    ],
    "Where does a pendulum have the most kinetic energy?",
    "At the bottom of its swing",
    "If you said the top, it pauses there; it's fastest at the bottom.",
    [
        (
            "A stretched rubber band has",
            ["potential energy", "no energy", "only sound energy"],
            0,
        ),
        ("Faster objects have more", ["kinetic energy", "potential energy", "mass"], 0),
        ("Energy can be", ["changed in form", "destroyed", "created from nothing"], 0),
    ],
)

les(
    8,
    3,
    ["MS-PS4-1", "MS-PS4-2"],
    "Waves: sound and light",
    "Energy that travels.",
    "You see lightning before you hear thunder. Why?",
    [
        "Waves carry energy, not matter",
        "Amplitude relates to loudness or brightness; frequency to pitch or colour",
        "Sound needs a medium; light can travel through space",
        "Light reflects, refracts and is absorbed",
    ],
    [
        "Light: about 300,000 km per second; sound in air about 343 m per second.",
        "Higher frequency: higher pitch.",
        "A straw looks bent in water: refraction.",
    ],
    "Slinky wave lab, then light reflection and refraction stations.",
    "Waves carry energy; light is faster than sound.",
    "Count seconds between lightning and thunder; divide by 3 for km away.",
    {
        "wave": "a disturbance carrying energy",
        "frequency": "waves per second",
        "amplitude": "the height of a wave",
    },
    [
        "Waves explain hearing, seeing and communication.",
        "This hands you back ready for high school science.",
    ],
    "Can sound travel through space?",
    "No, it needs a medium",
    "If you said yes, space is nearly empty, so there's nothing to vibrate.",
    [
        ("Higher frequency sound has", ["higher pitch", "lower pitch", "no pitch"], 0),
        (
            "Light bending as it enters water is",
            ["refraction", "reflection", "absorption"],
            0,
        ),
        ("Waves carry", ["energy", "matter", "nothing"], 0),
    ],
)
