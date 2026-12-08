# SS1. Maps, time and community (grades 3-5). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "SS1",
    "subject": "history",
    "grades": "3-5",
    "band": 1,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 40,
    "weekPlan": [
        "Map basics: title, key, compass rose and scale",
        "Globes, continents, oceans and the grid (latitude and longitude)",
        "Physical and political maps; regions and landforms",
        "Timelines, chronology and decades and centuries",
        "Past and present: change over time in a community",
        "Communities and citizenship: rules, laws and responsibilities",
        "Local government: mayor, council and services",
        "State government and putting it all together",
    ],
    "preCheck": [
        {
            "q": "The part of a map that explains symbols is the",
            "c": ["key (legend)", "title", "scale"],
            "a": 0,
            "lesson": "gap-ss1-w1s2",
        },
        {
            "q": "On a compass rose, the opposite of east is",
            "c": ["west", "north", "south"],
            "a": 0,
            "lesson": "gap-ss1-w1s1",
        },
        {
            "q": "Which is a continent?",
            "c": ["Africa", "Pacific", "Mississippi"],
            "a": 0,
            "lesson": "gap-ss1-w2s1",
        },
        {
            "q": "A map showing mountains and rivers is a",
            "c": ["physical map", "political map", "road map"],
            "a": 0,
            "lesson": "gap-ss1-w3s1",
        },
        {
            "q": "On a timeline, 1990 comes",
            "c": ["before 2010", "after 2010", "at the same time as 2010"],
            "a": 0,
            "lesson": "gap-ss1-w4s1",
        },
        {
            "q": "The leader of a city government is usually the",
            "c": ["mayor", "governor", "president"],
            "a": 0,
            "lesson": "gap-ss1-w7s1",
        },
        {
            "q": "The leader of a state government is the",
            "c": ["governor", "mayor", "principal"],
            "a": 0,
            "lesson": "gap-ss1-w8s1",
        },
    ],
    "preCheckRule": "Give the items with a simple state map printed. A learner starts at the first lesson whose item they missed; all right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "A map scale helps you find",
                "c": ["real distance", "the title", "the colour key"],
                "a": 0,
            },
            {
                "q": "The intermediate direction between north and east is",
                "c": ["northeast", "southwest", "northwest"],
                "a": 0,
            },
            {
                "q": "The largest ocean is the",
                "c": ["Pacific", "Atlantic", "Indian"],
                "a": 0,
            },
            {
                "q": "The equator is at latitude",
                "c": ["0 degrees", "90 degrees", "180 degrees"],
                "a": 0,
            },
            {
                "q": "Lines of longitude run",
                "c": [
                    "north and south",
                    "east and west",
                    "in circles around the equator",
                ],
                "a": 0,
            },
            {
                "q": "A political map mainly shows",
                "c": ["borders, states and cities", "mountains", "rainfall"],
                "a": 0,
            },
            {
                "q": "A region is",
                "c": [
                    "an area with shared features",
                    "a single city",
                    "a kind of map key",
                ],
                "a": 0,
            },
            {
                "q": "A century is",
                "c": ["100 years", "10 years", "1,000 years"],
                "a": 0,
            },
            {
                "q": "The 1800s are the",
                "c": ["19th century", "18th century", "20th century"],
                "a": 0,
            },
            {
                "q": "A primary source from the past could be",
                "c": [
                    "an old photograph",
                    "a modern textbook",
                    "an encyclopedia article",
                ],
                "a": 0,
            },
            {
                "q": "A responsibility of citizens is",
                "c": ["obeying laws", "owning a car", "living downtown"],
                "a": 0,
            },
            {
                "q": "Taxes help pay for",
                "c": ["roads and schools", "private toys", "nothing"],
                "a": 0,
            },
            {
                "q": "City councils",
                "c": [
                    "make local laws",
                    "run the country's army",
                    "write the state constitution",
                ],
                "a": 0,
            },
            {
                "q": "The three branches of state government are",
                "c": [
                    "legislative, executive and judicial",
                    "mayor, council and police",
                    "federal, state and local",
                ],
                "a": 0,
            },
            {
                "q": "A state's capital is",
                "c": [
                    "where its government meets",
                    "its biggest city always",
                    "its oldest town always",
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
    ["D2.Geo.1.3-5"],
    "Directions and the compass rose",
    "North, south, east, west and in between.",
    "If you face the sunrise, which direction are you facing?",
    [
        "Cardinal directions: north, south, east, west",
        "Intermediate directions: northeast, northwest, southeast, southwest",
        "A compass rose shows directions on a map",
        "North is usually at the top",
    ],
    [
        "The sun rises in the east.",
        "Northeast is between north and east.",
        "On most maps, up is north.",
    ],
    "Treasure hunt using compass directions on a classroom map.",
    "Never Eat Soggy Waffles: N, E, S, W clockwise.",
    "Draw a map of your room with a compass rose.",
    {
        "cardinal directions": "north, south, east and west",
        "intermediate directions": "directions between cardinal ones",
        "compass rose": "a symbol showing directions",
    },
    [
        "Directions help you navigate and read any map.",
        "They're used in every geography lesson.",
    ],
    "What direction is between south and west?",
    "Southwest",
    "If you said northwest, check: south is down and west is left.",
    [
        ("Opposite of north", ["south", "east", "west"], 0),
        ("The sun sets in the", ["west", "east", "north"], 0),
        ("Between north and west is", ["northwest", "southeast", "northeast"], 0),
    ],
)

les(
    1,
    2,
    ["D2.Geo.1.3-5"],
    "Map titles, keys and symbols",
    "What the map is about and what its symbols mean.",
    "This map has stars, blue lines and little trees. What do they mean?",
    [
        "The title tells what the map shows",
        "The key (legend) explains symbols and colours",
        "Symbols stand for real things",
        "Always read the title and key first",
    ],
    ["Star: state capital.", "Blue line: river.", "Green area: park."],
    "Read three maps and answer questions using their keys.",
    "Title first, then the key.",
    "Make a map of your neighborhood with a key of five symbols.",
    {
        "map key": "a box explaining map symbols",
        "symbol": "a picture standing for something",
        "title": "the name of a map",
    },
    ["Maps are useless without the key.", "Reading keys works on any map."],
    "On a map key, a tent symbol most likely means",
    "A campground",
    "If you said a house, check the key; tents usually mark camping.",
    [
        ("A map key explains", ["symbols", "the author", "the date only"], 0),
        (
            "A star with a circle usually means",
            ["a capital city", "a lake", "a mountain"],
            0,
        ),
        ("Read first on a map", ["title and key", "the smallest town", "the edges"], 0),
    ],
)

les(
    1,
    3,
    ["D2.Geo.1.3-5", "3.MD.4"],
    "Map scale",
    "Measuring real distances.",
    "On this map, 1 inch equals 10 miles. How far is it between these two towns?",
    [
        "A scale shows how map distance matches real distance",
        "Measure with a ruler or a strip of paper",
        "Multiply by the scale",
        "Larger-scale maps show more detail",
    ],
    [
        "3 inches x 10 miles = 30 miles.",
        "1 cm = 5 km: 4 cm is 20 km.",
        "A city map shows streets; a world map doesn't.",
    ],
    "Measure distances between places on two maps using scales.",
    "Measure, then multiply.",
    "Find the distance between two cities on a state map using its scale.",
    {
        "scale": "the ratio of map distance to real distance",
        "distance": "how far apart places are",
        "ruler": "a measuring tool",
    },
    ["Scale helps plan trips.", "It uses multiplication and measurement."],
    "Scale: 1 inch = 25 miles. Towns are 4 inches apart. Real distance?",
    "100 miles",
    "If you said 29, multiply, don't add.",
    [
        ("1 cm = 2 km; 5 cm =", ["10 km", "7 km", "2.5 km"], 0),
        ("A scale bar tells", ["real distance", "direction", "the title"], 0),
        ("1 in = 50 mi; 2 in =", ["100 mi", "52 mi", "25 mi"], 0),
    ],
)

les(
    2,
    1,
    ["D2.Geo.2.3-5"],
    "Continents and oceans",
    "The big pieces of Earth.",
    "How many continents can you name? How about oceans?",
    [
        "Seven continents: Africa, Antarctica, Asia, Australia, Europe, North America, South America",
        "Five oceans: Pacific, Atlantic, Indian, Southern, Arctic",
        "We live in North America",
        "The Pacific is the largest ocean",
    ],
    [
        "Asia is the largest continent.",
        "The Atlantic lies between the Americas and Europe and Africa.",
        "Antarctica is covered in ice.",
    ],
    "Label a blank world map; play continent and ocean bingo.",
    "Seven continents, five oceans.",
    "Find something in your house made on another continent.",
    {
        "continent": "a large land mass",
        "ocean": "a very large body of salt water",
        "hemisphere": "half of Earth",
    },
    [
        "Knowing continents places world events.",
        "It's the base of all world geography.",
    ],
    "Which ocean lies between North America and Europe?",
    "Atlantic",
    "If you said Pacific, that's west of North America.",
    [
        ("Largest continent", ["Asia", "Africa", "Europe"], 0),
        ("We live on", ["North America", "South America", "Europe"], 0),
        ("Coldest continent", ["Antarctica", "Australia", "Africa"], 0),
    ],
)

les(
    2,
    2,
    ["D2.Geo.1.3-5"],
    "Globes, the equator and hemispheres",
    "Earth's imaginary lines.",
    "Why do we cut Earth in half on maps?",
    [
        "A globe is a model of Earth",
        "The equator divides north and south",
        "The prime meridian divides east and west",
        "Hemispheres: northern, southern, eastern, western",
    ],
    [
        "The United States is in the northern and western hemispheres.",
        "Brazil is mostly in the southern hemisphere.",
        "The equator passes through Ecuador.",
    ],
    "Find hemispheres for ten countries on a globe.",
    "Equator for north-south; prime meridian for east-west.",
    "Find your home's two hemispheres.",
    {
        "globe": "a round model of Earth",
        "equator": "imaginary line around Earth's middle",
        "prime meridian": "imaginary line through Greenwich, England",
    },
    [
        "Hemispheres explain seasons and time zones.",
        "They prepare you for latitude and longitude.",
    ],
    "Which hemispheres is Australia in?",
    "Southern and eastern",
    "If you said northern, Australia is below the equator.",
    [
        ("The equator divides", ["north and south", "east and west"], 0),
        ("The US is in the", ["northern hemisphere", "southern hemisphere"], 0),
        ("A globe is", ["a model of Earth", "a flat map", "a compass"], 0),
    ],
)

les(
    2,
    3,
    ["D2.Geo.1.3-5"],
    "Latitude and longitude",
    "Earth's address grid.",
    "Every place on Earth has an address made of two numbers.",
    [
        "Latitude lines run east-west and measure north or south of the equator",
        "Longitude lines run north-south and measure east or west of the prime meridian",
        "Measured in degrees",
        "Latitude first, then longitude",
    ],
    [
        "Equator: 0 degrees latitude.",
        "North Pole: 90 degrees N.",
        "Washington, D.C.: about 39 N, 77 W.",
    ],
    "Find places from coordinates and coordinates for places.",
    "Latitude is like ladder rungs; longitude runs long top to bottom.",
    "Look up your town's coordinates.",
    {
        "latitude": "distance north or south of the equator",
        "longitude": "distance east or west of the prime meridian",
        "coordinates": "a pair of numbers giving a location",
    },
    ["GPS and maps apps use coordinates.", "It's an exact way to locate places."],
    "A place at 0 degrees latitude is on the",
    "Equator",
    "If you said prime meridian, that's 0 degrees longitude.",
    [
        ("Lines of latitude run", ["east and west", "north and south"], 0),
        ("The North Pole is at", ["90 degrees N", "0 degrees", "180 degrees"], 0),
        (
            "Coordinates list",
            ["latitude then longitude", "longitude then latitude", "only latitude"],
            0,
        ),
    ],
)

les(
    3,
    1,
    ["D2.Geo.2.3-5"],
    "Physical and political maps",
    "Land features versus borders.",
    "Two maps of the same state look totally different. Why?",
    [
        "Physical maps show landforms and water",
        "Political maps show borders, states, capitals and cities",
        "Special maps show one theme: climate, population, roads",
        "Choose the map that fits your question",
    ],
    [
        "Physical: Appalachian Mountains.",
        "Political: state lines and capitals.",
        "Thematic: rainfall by region.",
    ],
    "Answer questions by choosing the right map type.",
    "Pick the map that matches the question.",
    "Find one physical and one political map of your state.",
    {
        "physical map": "shows landforms and water",
        "political map": "shows borders and places",
        "thematic map": "shows one topic",
    },
    [
        "Different questions need different maps.",
        "Map choice is a real research skill.",
    ],
    "To find your state capital, use which map?",
    "A political map",
    "If you said physical, that shows mountains and rivers, not capitals.",
    [
        ("Mountains show best on a", ["physical map", "political map", "road map"], 0),
        (
            "State borders show on a",
            ["political map", "physical map", "weather map"],
            0,
        ),
        (
            "A map of rainfall is a",
            ["thematic map", "political map", "physical map only"],
            0,
        ),
    ],
)

les(
    3,
    2,
    ["D2.Geo.2.3-5", "D2.Geo.4.3-5"],
    "Landforms and bodies of water",
    "Mountains, plains, rivers and more.",
    "Where would you rather build a town: a mountain top, a river valley or a desert? Why?",
    [
        "Landforms: mountains, hills, plains, plateaus, valleys",
        "Water: rivers, lakes, oceans, gulfs, bays",
        "People settle near water and flat land",
        "Landforms affect how people live",
    ],
    [
        "Plains are good for farming.",
        "Rivers provide water and transport.",
        "Mountains are harder to travel through.",
    ],
    "Build a clay landform model and label it.",
    "Land shapes life.",
    "Name three landforms or bodies of water near where you live.",
    {
        "plain": "a large flat area",
        "plateau": "high flat land",
        "valley": "low land between hills",
    },
    ["Geography explains where cities grow.", "It connects to history and economics."],
    "Why did many early towns grow along rivers?",
    "Rivers gave water, food and transport",
    "If you said for the view, think about what people need to survive and trade.",
    [
        ("High, flat land is a", ["plateau", "valley", "plain"], 0),
        ("Water partly surrounded by land is a", ["bay", "mountain", "plateau"], 0),
        ("Good farmland is often on", ["plains", "mountain peaks", "glaciers"], 0),
    ],
)

les(
    3,
    3,
    ["D2.Geo.6.3-5", "D2.Geo.7.3-5"],
    "Regions of the United States",
    "Areas with shared features.",
    "The US is often split into regions. Which region do you live in?",
    [
        "A region shares features: climate, land, culture or economy",
        "Common regions: Northeast, Southeast, Midwest, Southwest, West",
        "Regions have different resources and jobs",
        "Regions connect through trade",
    ],
    [
        "Southeast: warm, coastal, farming and tourism.",
        "Midwest: plains, corn and wheat.",
        "West: mountains, deserts, Pacific coast.",
    ],
    "Create a region fact card for each US region.",
    "Shared features make a region.",
    "Write three ways your region is different from another.",
    {
        "region": "an area with shared features",
        "climate": "usual weather over a long time",
        "resource": "something useful from nature",
    },
    [
        "Regions explain differences across the country.",
        "They're used in grade 4 and 5 social studies.",
    ],
    "Which region is known for growing much of the nation's corn?",
    "The Midwest",
    "If you said the Southwest, it's dry; the Midwest's plains grow corn.",
    [
        (
            "A region shares",
            [
                "features like climate or land",
                "the same name for every town",
                "one city only",
            ],
            0,
        ),
        ("South Carolina is in the", ["Southeast", "Midwest", "West"], 0),
        (
            "Regions trade because they have",
            ["different resources", "the same resources", "no resources"],
            0,
        ),
    ],
)

les(
    4,
    1,
    ["D2.His.1.3-5"],
    "Timelines",
    "Putting events in order.",
    "Let's put your life on a timeline: born, first steps, first day of school.",
    [
        "Timelines show events in order",
        "Earlier on the left, later on the right",
        "Equal spaces for equal time",
        "Label dates and events",
    ],
    [
        "1776 before 1865 before 1969.",
        "Each tick is 10 years.",
        "Your timeline: birth year to now.",
    ],
    "Build a personal timeline and a class history timeline.",
    "Earlier left, later right.",
    "Make a timeline of five events in a family member's life.",
    {
        "timeline": "a line showing events in order",
        "chronological order": "time order",
        "event": "something that happened",
    },
    ["History makes sense in order.", "Timelines show cause and effect."],
    "Order: 2001, 1945, 1989.",
    "1945, 1989, 2001",
    "If you started with 2001, the earliest year goes first.",
    [
        ("On a timeline, earlier events go", ["left", "right", "anywhere"], 0),
        ("Which came first?", ["1620", "1776", "1865"], 0),
        (
            "Chronological order means",
            ["time order", "alphabetical order", "size order"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["D2.His.1.3-5"],
    "Decades, centuries and eras",
    "Grouping time.",
    "If 2026 is in the 21st century, why isn't it the 20th?",
    [
        "A decade is 10 years: the 1990s",
        "A century is 100 years",
        "The 1800s are the 19th century: add one to the first two digits",
        "BCE and CE count years before and after year 1",
    ],
    [
        "1950s: a decade.",
        "1776 is in the 18th century.",
        "The 2000s are the 21st century.",
    ],
    "Sort twenty dates into decades and centuries.",
    "Hundreds plus one gives the century.",
    "Find the century each grandparent was born in.",
    {
        "decade": "10 years",
        "century": "100 years",
        "era": "a long period with shared features",
    },
    ["Historians talk in centuries.", "It avoids confusion reading history."],
    "Which century is 1865 in?",
    "19th century",
    "If you said 18th, add one: 18 + 1 = 19.",
    [
        ("A decade is", ["10 years", "100 years", "1,000 years"], 0),
        ("1492 is in the", ["15th century", "14th century", "16th century"], 0),
        ("The 1960s are a", ["decade", "century", "millennium"], 0),
    ],
)

les(
    4,
    3,
    ["D2.His.10.3-5", "D2.His.11.3-5"],
    "Primary and secondary sources",
    "Clues from the past.",
    "How do we know what life was like 100 years ago?",
    [
        "Primary sources come from the time: letters, photos, objects",
        "Secondary sources are written later about the time: textbooks",
        "Ask: who made it, when and why?",
        "Use both to learn history",
    ],
    [
        "A 1920 photo: primary.",
        "A biography written in 2010: secondary.",
        "A diary from the Civil War: primary.",
    ],
    "Sort sources and analyze one old photograph.",
    "Made then or written later?",
    "Find a primary source in your family: an old photo or letter.",
    {
        "primary source": "made at the time of an event",
        "secondary source": "made later about an event",
        "artifact": "an object from the past",
    },
    [
        "Historians build stories from sources.",
        "It leads to historical thinking (SS2).",
    ],
    "Is your grandmother's 1970 school report card primary or secondary?",
    "Primary",
    "If you said secondary, it was made at the time.",
    [
        ("A textbook is usually", ["secondary", "primary"], 0),
        (
            "An old tool from a farm is",
            ["an artifact", "a secondary source", "a map"],
            0,
        ),
        ("Ask about a source: who made it and", ["why", "how heavy", "what colour"], 0),
    ],
)

les(
    5,
    1,
    ["D2.His.2.3-5"],
    "Change over time in a community",
    "Then and now.",
    "Here's a photo of our town's main street in 1920 and today. What changed?",
    [
        "Communities change: buildings, jobs, transport, technology",
        "Some things stay the same",
        "Compare then and now with evidence",
        "Ask why things changed",
    ],
    [
        "Horses to cars.",
        "General store to supermarket.",
        "The same church still stands.",
    ],
    "Compare then-and-now photos and fill a change chart.",
    "Look for change and continuity.",
    "Ask an older relative what has changed in their town.",
    {
        "change": "something that is different",
        "continuity": "something that stays the same",
        "community": "a place where people live, work and play",
    },
    ["Change over time is the heart of history.", "It connects past to present."],
    "Name one thing that changes in towns over time and one that may stay the same.",
    "Changes: transport or shops; stays: a landmark or the river",
    "If you only named changes, look for continuity too.",
    [
        ("Continuity means", ["staying the same", "changing a lot", "ending"], 0),
        ("Horse to car is a change in", ["transportation", "weather", "language"], 0),
        ("Then-and-now photos show", ["change over time", "the future", "nothing"], 0),
    ],
)

les(
    5,
    2,
    ["D2.His.3.3-5"],
    "People who shaped a community",
    "Founders, builders and helpers.",
    "Who founded our town? Who made a difference here?",
    [
        "Communities are shaped by people",
        "Some are famous; many are everyday people",
        "Ask what they did and why it mattered",
        "Different groups contributed in different ways",
    ],
    [
        "A founder chose the town site.",
        "A teacher started the first school.",
        "Immigrant families opened businesses.",
    ],
    "Research one local person and make a profile card.",
    "People make places.",
    "Interview someone about a person who helped your community.",
    {
        "founder": "a person who starts something",
        "contribution": "something given or done to help",
        "immigrant": "a person who moves to a new country",
    },
    ["History is about people.", "Many voices tell a fuller story."],
    "Why study everyday people, not only famous ones?",
    "Most of a community's story was made by ordinary people",
    "If you said they aren't important, think of who built the roads and ran the shops.",
    [
        ("A founder", ["starts a town or group", "ends a war", "draws maps"], 0),
        ("Contributions come from", ["many groups", "only leaders", "no one"], 0),
        (
            "A good profile includes",
            [
                "what the person did and why it mattered",
                "only their name",
                "their favourite colour",
            ],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["D2.His.14.3-5"],
    "Causes of change",
    "Why communities change.",
    "Why did the railroad make some towns grow and others shrink?",
    [
        "Causes: new technology, jobs, transport, disasters, decisions",
        "One cause can have many effects",
        "Effects can be good for some, hard for others",
        "Use 'because' and 'as a result'",
    ],
    [
        "Railroad arrived, so the town grew.",
        "Factory closed; as a result, people moved away.",
        "Flood led to new levees.",
    ],
    "Build cause-and-effect chains for three local changes.",
    "Ask what caused it and what happened next.",
    "Find one change in your community and its cause.",
    {
        "cause": "why something happened",
        "effect": "what happened as a result",
        "technology": "tools and inventions",
    },
    ["Cause and effect explains history.", "It's practice for historical thinking."],
    "A new highway bypasses a small town. Likely effect?",
    "Fewer travellers stop, so some shops lose business",
    "If you said the town grows, consider that traffic now goes around it.",
    [
        ("'As a result' signals", ["an effect", "a cause", "a date"], 0),
        (
            "New technology can",
            ["change how people live", "stop all change", "only affect cities"],
            0,
        ),
        (
            "One cause can have",
            ["many effects", "no effects", "only one effect always"],
            0,
        ),
    ],
)

les(
    6,
    1,
    ["D2.Civ.3.3-5", "D2.Civ.8.3-5"],
    "Rules and laws",
    "Why we have them.",
    "What would recess be like with no rules at all?",
    [
        "Rules guide behaviour in groups",
        "Laws are rules made by governments",
        "Laws protect rights and safety",
        "Breaking laws has consequences",
    ],
    [
        "School rule: walk in the halls.",
        "Law: stop at red lights.",
        "Consequence: a ticket or fine.",
    ],
    "Design classroom rules and explain the reason for each.",
    "Rules keep people safe and fair.",
    "List three rules at home and the reasons behind them.",
    {
        "rule": "a guide for behaviour",
        "law": "a rule made by government",
        "consequence": "what happens after an action",
    },
    ["Rules make communities work.", "It leads to understanding government."],
    "Why do we have speed limit laws?",
    "To keep drivers and walkers safe",
    "If you said to slow people down for no reason, think about what could happen at high speeds.",
    [
        ("Laws are made by", ["governments", "teachers only", "stores"], 0),
        ("A consequence is", ["what happens after an action", "a rule", "a map"], 0),
        ("Rules help groups be", ["safe and fair", "noisy", "confusing"], 0),
    ],
)

les(
    6,
    2,
    ["D2.Civ.2.3-5", "D2.Civ.7.3-5"],
    "Rights and responsibilities",
    "Freedoms and duties.",
    "You have the right to speak. Do you also have a responsibility?",
    [
        "Rights are freedoms people have",
        "Responsibilities are duties citizens should do",
        "Rights come with responsibilities",
        "Examples: voting, obeying laws, helping the community",
    ],
    [
        "Right: free speech. Responsibility: speak respectfully.",
        "Right: education. Responsibility: do your best.",
        "Adults have the right and responsibility to vote.",
    ],
    "Match rights to responsibilities and act out scenarios.",
    "Every right comes with a responsibility.",
    "Do one act of community responsibility this week.",
    {
        "right": "a freedom or protection",
        "responsibility": "a duty",
        "citizen": "a member of a community or country",
    },
    ["Good citizens know both.", "It's central to civics."],
    "Name a responsibility that goes with the right to a clean park.",
    "Not littering, or helping clean it",
    "If you said playing there, that's using the right; the duty is caring for it.",
    [
        (
            "Voting is a",
            ["right and a responsibility", "rule at school", "type of map"],
            0,
        ),
        ("Obeying laws is a", ["responsibility", "right only", "landform"], 0),
        (
            "Free speech is a",
            ["right", "responsibility only", "law against talking"],
            0,
        ),
    ],
)

les(
    6,
    3,
    ["D2.Civ.10.3-5", "D2.Civ.14.3-5"],
    "Making a difference",
    "Citizens solving problems.",
    "The park near school has no recycling bins. What could kids do?",
    [
        "Identify a community problem",
        "Research and propose solutions",
        "Contact leaders: letters, petitions, meetings",
        "Work together and follow up",
    ],
    [
        "Students wrote letters and got crosswalk signs.",
        "A petition for a new library.",
        "Volunteers cleaned a creek.",
    ],
    "Plan a small civic action project for the school.",
    "Notice, plan, speak up, act.",
    "Write a short letter about a problem you care about.",
    {
        "civic action": "working to improve a community",
        "petition": "a request signed by many people",
        "volunteer": "someone who helps without pay",
    },
    ["Kids can make real change.", "It builds active citizenship."],
    "What's a good first step to fix a community problem?",
    "Learn about the problem and who can fix it",
    "If you said complain on social media, start by researching and contacting the right leaders.",
    [
        ("A petition is", ["a request signed by many", "a law", "a map"], 0),
        ("Volunteers work", ["without pay", "for high pay", "never"], 0),
        (
            "Civic action means",
            ["helping improve a community", "ignoring problems", "playing games"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["D2.Civ.1.3-5", "D2.Civ.4.3-5"],
    "Local government",
    "Who runs the town.",
    "Who decides where a new stop sign goes?",
    [
        "Local government runs cities and counties",
        "Mayor or city manager leads",
        "City or county council makes local laws",
        "Citizens elect local leaders",
    ],
    [
        "Council votes on a new park.",
        "Mayor signs a budget.",
        "County commissioners maintain roads.",
    ],
    "Role-play a council meeting about a new skate park.",
    "Local government handles local needs.",
    "Find out who your mayor is.",
    {
        "mayor": "leader of a city",
        "council": "a group that makes local laws",
        "county": "a section of a state with its own government",
    },
    ["Local government affects daily life most.", "It's the easiest to reach."],
    "Who makes local laws in most cities?",
    "The city council",
    "If you said the governor, that's state government.",
    [
        ("Leader of a city", ["mayor", "president", "governor"], 0),
        ("City councils", ["make local laws", "run the army", "print money"], 0),
        ("Local leaders are chosen by", ["voters", "lottery", "the president"], 0),
    ],
)

les(
    7,
    2,
    ["D2.Eco.1.3-5", "D2.Civ.6.3-5"],
    "Community services and taxes",
    "What government provides.",
    "Who pays the firefighters and fixes the potholes?",
    [
        "Governments provide services: police, fire, schools, parks, roads",
        "Taxes pay for services",
        "Communities decide how to spend money",
        "Some services come from volunteers or businesses",
    ],
    [
        "Sales tax helps fund roads.",
        "Property tax helps fund schools.",
        "Library: a public service.",
    ],
    "Budget game: decide how to spend a town's money.",
    "Taxes pay for things we share.",
    "List five public services your family used this week.",
    {
        "tax": "money paid to government",
        "public service": "a service provided for everyone",
        "budget": "a plan for spending money",
    },
    [
        "Knowing where taxes go builds informed citizens.",
        "It links civics and economics.",
    ],
    "Name two services paid for by taxes.",
    "For example: public schools and fire departments",
    "If you named a movie theatre, that's a private business.",
    [
        ("Taxes pay for", ["public services", "private toys", "nothing"], 0),
        (
            "Which is a public service?",
            ["a public library", "a toy store", "a private gym"],
            0,
        ),
        ("A budget is", ["a spending plan", "a map", "a law"], 0),
    ],
)

les(
    7,
    3,
    ["D2.Civ.12.3-5"],
    "Elections and voting",
    "Choosing leaders.",
    "How does a class choose a class president fairly?",
    [
        "In a democracy, citizens vote for leaders",
        "Candidates share ideas; voters decide",
        "Secret ballots keep votes private",
        "Majority usually wins",
    ],
    [
        "Class vote: 14 to 10, the winner has the majority.",
        "Citizens 18 and older can vote.",
        "Voting at a polling place or by mail.",
    ],
    "Hold a mock election with candidates, speeches and secret ballots.",
    "One person, one vote.",
    "Ask an adult why voting matters to them.",
    {
        "democracy": "government by the people",
        "ballot": "a way to cast a vote",
        "majority": "more than half",
    },
    ["Voting is how citizens choose leaders.", "It's the core of US government."],
    "25 students vote: 13 for Ana, 12 for Ben. Who has the majority?",
    "Ana",
    "If you said a tie, 13 is more than half of 25.",
    [
        ("A secret ballot keeps votes", ["private", "public", "lost"], 0),
        ("In the US, voting age is", ["18", "12", "30"], 0),
        ("Majority means", ["more than half", "exactly half", "less than half"], 0),
    ],
)

les(
    8,
    1,
    ["D2.Civ.1.3-5", "D2.Civ.4.3-5"],
    "State government",
    "Three branches at the state level.",
    "Who makes laws for the whole state? Who enforces them?",
    [
        "Legislative branch makes laws (state legislature)",
        "Executive branch carries out laws (governor)",
        "Judicial branch interprets laws (state courts)",
        "The state capital is where they meet",
    ],
    [
        "South Carolina's capital: Columbia.",
        "Governor signs or vetoes bills.",
        "State supreme court decides hard cases.",
    ],
    "Sort state jobs into the three branches.",
    "Make, carry out, interpret.",
    "Find your state's capital, governor and legislature name.",
    {
        "legislative": "law-making",
        "executive": "law-enforcing",
        "judicial": "law-interpreting",
    },
    [
        "States make many laws that affect you.",
        "It previews federal government in SS3.",
    ],
    "Which branch does the governor lead?",
    "Executive",
    "If you said legislative, that's the lawmakers.",
    [
        (
            "Courts are the",
            ["judicial branch", "executive branch", "legislative branch"],
            0,
        ),
        ("The legislature", ["makes laws", "enforces laws", "judges laws"], 0),
        (
            "A state's capital is where",
            [
                "its government meets",
                "its biggest stadium is",
                "it was first settled always",
            ],
            0,
        ),
    ],
)

les(
    8,
    2,
    ["D2.Civ.5.3-5"],
    "Local, state and national",
    "Who handles what.",
    "Mail delivery, driver's licences, stop signs: which level of government handles each?",
    [
        "Local: streets, parks, trash, police",
        "State: driver's licences, state roads, state parks",
        "National: mail, military, money, foreign relations",
        "Levels work together",
    ],
    ["Trash pickup: local.", "Driver's licence: state.", "Passport: national."],
    "Sort twenty services into local, state and national.",
    "The bigger the reach, the higher the level.",
    "Find one example of each level in your life.",
    {
        "federal": "national government",
        "state": "one of 50 governments",
        "local": "city or county government",
    },
    [
        "Knowing who's responsible tells you who to contact.",
        "It builds civics understanding.",
    ],
    "Which level prints money?",
    "National (federal)",
    "If you said state, only the national government prints money.",
    [
        ("Driver's licences come from", ["the state", "the city", "the nation"], 0),
        ("The military is run by the", ["national government", "city", "county"], 0),
        ("Trash pickup is usually", ["local", "national", "international"], 0),
    ],
)

les(
    8,
    3,
    ["D2.Geo.2.3-5", "D2.His.1.3-5", "D2.Civ.4.3-5"],
    "Putting it all together",
    "Map, time and government project.",
    "Let's make a guidebook for our state: a map, a timeline and how it's governed.",
    [
        "Map: capital, regions, landforms, key and scale",
        "Timeline: five events in state history",
        "Government: three branches and local leaders",
        "Present with sources",
    ],
    [
        "Map shows Columbia with a star.",
        "Timeline from statehood to today.",
        "Government page: governor, legislature, courts.",
    ],
    "Complete and present a state guidebook.",
    "Maps, time and government together.",
    "Share your guidebook with your family.",
    {
        "guidebook": "a book that informs visitors",
        "present": "share with an audience",
        "source": "where information comes from",
    },
    [
        "Pulling skills together shows understanding.",
        "This hands you back ready for grade 4 or 5 social studies.",
    ],
    "What three parts go in your state guidebook?",
    "A map, a timeline and how the state is governed",
    "If you left out the timeline, the guide needs history too.",
    [
        ("A good map includes", ["a key and scale", "no labels", "only pictures"], 0),
        ("A timeline shows", ["events in order", "the state flag", "the weather"], 0),
        ("State government has", ["three branches", "one branch", "no branches"], 0),
    ],
)
