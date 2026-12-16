# Builds curriculum/songs/elementary.json: one memory song per K-5 core unit (96 songs).
# Original words, sung to public-domain tunes (see TUNES in homoleen-songs.ts for the phrase lengths):
#   twinkle   6 lines: 7 7 7 7 7 7 syllables
#   mary      4 lines: 7 6 8 5      (repeat for 8 lines)
#   row       4 lines: 5 5 12 5
#   frere     8 lines: 4 4 3 3 6 6 3 3
#   london    5 lines: 7 3 3 7 4
#   macdonald 4 lines: 7 5 8 5
# Run: python3 tools/songs/build-songs.py   (then npm run check)
import json
import pathlib

S = {}


def song(unit, title, tune, lines, hook=None):
    S[unit] = {"title": title, "tune": tune, "lines": lines, "hook": hook or lines[0]}


# ---------------- Kindergarten ----------------
song(
    "gk-math-q1",
    "Count to Ten",
    "twinkle",
    [
        "Count with me from one to ten",
        "Touch each thing, say one, two, three",
        "Eight and nine and then comes ten",
        "Circle, square and triangle",
        "Rectangle has corners four",
        "Count and name them, then count more",
    ],
    "Touch each thing once as you count it.",
)
song(
    "gk-math-q2",
    "More or Less",
    "row",
    [
        "More or less or same?",
        "Count them and compare",
        "Add some on for more, and take away for less",
        "Count on up to twenty",
    ],
    "Adding makes more, taking away makes less.",
)
song(
    "gk-math-q3",
    "Make a Ten",
    "mary",
    [
        "Seven and three can make ten",
        "six and four, five and five",
        "Break a number into parts, then",
        "put it back again",
        "Teen numbers start with a ten",
        "one full ten and some ones",
        "Ten and three is thirteen, ten and",
        "six is sixteen, see?",
    ],
    "Teen numbers are one ten and some ones.",
)
song(
    "gk-math-q4",
    "Count by Tens",
    "london",
    [
        "Count by tens to one hundred",
        "ten, twenty,",
        "thirty, forty",
        "Flat shapes, solid shapes we sort",
        "cube, cone, sphere",
    ],
    "Count by tens: 10, 20, 30, all the way to 100.",
)
song(
    "gk-ela-q1",
    "Front to Back",
    "twinkle",
    [
        "Hold the book, the front is here",
        "Read from left to right, my dear",
        "Every letter has a name",
        "And a sound, it's not the same",
        "A says /a/ and B says /b/",
        "Letters, sounds, for you and me",
    ],
    "Every letter has a name and a sound.",
)
song(
    "gk-ela-q2",
    "Rhyme Time",
    "mary",
    [
        "Cat and hat and bat all rhyme",
        "they all end the same way",
        "Say the sounds and blend them fast:",
        "c, a, t, cat!",
    ],
    "Words that rhyme end with the same sound.",
)
song(
    "gk-ela-q3",
    "Who, Where, What",
    "twinkle",
    [
        "Characters are who we meet",
        "Setting is the where and when",
        "Events are what happens then",
        "Sight words we just know by heart",
        "Like and see and you and go",
        "Read them fast and now you know",
    ],
    "Characters, setting, events.",
)
song(
    "gk-ela-q4",
    "Read and Tell",
    "row",
    [
        "Read to learn, for fun",
        "Ask a question too",
        "Find the facts together, then we tell it, start to end",
        "Beginning, middle, end",
    ],
    "A story has a beginning, a middle and an end.",
)
song(
    "gk-science-q1",
    "Weather Watch",
    "twinkle",
    [
        "Look outside, what do you see?",
        "Sun or rain or clouds or breeze",
        "Write the weather every day",
        "Patterns help us know the way",
        "Sunlight warms the Earth so bright",
        "Shade can block the sun's warm light",
    ],
    "Sunlight warms the Earth.",
)
song(
    "gk-science-q2",
    "Push and Pull",
    "frere",
    [
        "Push it away",
        "Pull it to me",
        "Push and pull",
        "Makes things move",
        "Push it harder, it goes far",
        "Bump it and it turns",
        "Push or pull",
        "That's a force!",
    ],
    "A push or a pull makes things move.",
)
song(
    "gk-science-q3",
    "What Living Things Need",
    "mary",
    [
        "Plants need water, air and sun",
        "animals need food too",
        "Living things will grow and change, and",
        "rocks do not, it's true",
    ],
    "Living things need food, water and air, and they grow.",
)
song(
    "gk-science-q4",
    "Care for the Earth",
    "twinkle",
    [
        "People change the land and sea",
        "Help the Earth, it's up to me",
        "Reuse, recycle, turn off lights",
        "Pick up trash and treat it right",
        "Storms and floods and hurricanes",
        "Get prepared and stay safe, friends",
    ],
    "We can help protect the Earth.",
)
song(
    "gk-history-q1",
    "Our Class Rules",
    "london",
    [
        "Class rules help us all be safe",
        "Take your turn",
        "Share and learn",
        "Name your feelings, kind words too",
        "We're a team!",
    ],
    "Class rules keep us safe and fair.",
)
song(
    "gk-history-q2",
    "Families",
    "twinkle",
    [
        "Every family's not the same",
        "Big or small, they love and care",
        "Traditions are things we share",
        "Holidays and food we make",
        "Long ago, life was different",
        "Ask your family how it went",
    ],
    "Families are different, and traditions are things we share.",
)
song(
    "gk-history-q3",
    "Maps",
    "mary",
    [
        "Maps show places from above",
        "like a bird flying by",
        "Near and far and left and right, we",
        "find our way with maps",
    ],
    "A map shows a place from above.",
)
song(
    "gk-history-q4",
    "Needs and Wants",
    "london",
    [
        "Needs are things we have to have",
        "food and home",
        "water, clothes",
        "Wants are things that would be nice",
        "work earns pay",
    ],
    "Needs come first; wants are nice to have.",
)

# ---------------- Grade 1 ----------------
song(
    "g1-math-q1",
    "Count On",
    "twinkle",
    [
        "Start with the bigger, count on",
        "Eight, then nine, ten, eleven, done",
        "Make a ten to add with ease",
        "Nine plus four is ten plus three",
        "Add and take away are friends",
        "Use one fact to check, my friend",
    ],
    "Start with the bigger number and count on.",
)
song(
    "g1-math-q2",
    "Tens and Ones",
    "mary",
    [
        "Tens and ones make a number",
        "three tens, two ones: thirty-two",
        "Check the tens, then check the ones, to",
        "see which one is more",
    ],
    "Compare the tens first, then the ones.",
)
song(
    "g1-math-q3",
    "Ten More",
    "london",
    [
        "Ten more makes the tens go up",
        "twenty-three",
        "thirty-three",
        "Line them up with no gaps, then",
        "count the units",
    ],
    "Ten more changes the tens digit by one.",
)
song(
    "g1-math-q4",
    "Tick Tock",
    "twinkle",
    [
        "Short hand tells the hour, you see",
        "Long hand on the twelve: o'clock",
        "On the six, it's half past, so",
        "Halves: two equal parts, you know",
        "Fourths are four, all the same size",
        "Sort the data, count them, wise",
    ],
    "The short hand tells the hour.",
)
song(
    "g1-ela-q1",
    "Short Vowels",
    "row",
    [
        "Short a, e, i, o, u",
        "cat, bed, pig, dog, bug",
        "sh says shh, and ch says chew, and th says thank you",
        "Retell what you read",
    ],
    "Two letters can make one sound: sh, ch, th.",
)
song(
    "g1-ela-q2",
    "Magic E",
    "mary",
    [
        "Magic e is at the end",
        "it makes cap a cape",
        "Headings, pictures, captions help us",
        "find the facts we need",
    ],
    "Silent e at the end makes the vowel say its name.",
)
song(
    "g1-ela-q3",
    "Vowel Teams",
    "twinkle",
    [
        "Vowel teams work side by side",
        "Rain and seed and boat, they ride",
        "Clap the parts: rab-bit, bas-ket",
        "Two books on one topic: compare",
        "Tell what you think and why, too",
        "Give a reason, that's your view",
    ],
    "Two vowels can team up to make one sound.",
)
song(
    "g1-ela-q4",
    "Smooth Reading",
    "london",
    [
        "Read it smooth and with expression",
        "not too fast",
        "fix mistakes",
        "Ask a question, find the facts",
        "share what you found",
    ],
    "Read smoothly, like you are talking.",
)
song(
    "g1-science-q1",
    "Light and Sound",
    "twinkle",
    [
        "Sound is made when things vibrate",
        "Pluck a string and feel it shake",
        "We see things when light shines bright",
        "No light means we have no sight",
        "Glass lets light go through, clear",
        "Wood and walls block light, my dear",
    ],
    "Sound comes from vibrations.",
)
song(
    "g1-science-q2",
    "Parts and Jobs",
    "mary",
    [
        "Roots and stems and leaves, flowers",
        "every part has a job",
        "Animals have parts that help them",
        "eat, see, move and hide",
        "Parents help their babies grow",
        "feed them and keep them safe",
        "Birds bring worms and lions guard their",
        "little cubs from harm",
    ],
    "Every part of a plant or animal has a job.",
)
song(
    "g1-science-q3",
    "Like My Parents",
    "london",
    [
        "Babies look like their parents",
        "not the same",
        "puppy, dog",
        "Kittens of one kind can differ",
        "spots, stripes, fur",
    ],
    "Young animals look like their parents, but not exactly.",
)
song(
    "g1-science-q4",
    "Sky Patterns",
    "twinkle",
    [
        "Sun comes up and goes back down",
        "Every day across our town",
        "Moon can change its shape we see",
        "Stars come out at night for me",
        "Summer days are long and bright",
        "Winter days have shorter light",
    ],
    "The sun, moon and stars move in patterns.",
)
song(
    "g1-history-q1",
    "Rules Keep Us Safe",
    "frere",
    [
        "Rules keep us safe",
        "Rules keep us fair",
        "At school, home",
        "Follow them",
        "Make my bed and feed the dog",
        "Those are my jobs at home",
        "I help out",
        "Yes I do",
    ],
    "Rules keep us safe and fair.",
)
song(
    "g1-history-q2",
    "Then and Now",
    "mary",
    [
        "Long ago, no washing machines",
        "people washed clothes by hand",
        "Old photos give us clues about",
        "how life used to be",
        "Make a timeline of my life",
        "baby, walking, then school",
        "First things first and last things last, in",
        "order, one by one",
    ],
    "A timeline puts things in order, first to last.",
)
song(
    "g1-history-q3",
    "My Community",
    "twinkle",
    [
        "Community is where we live",
        "Neighbors help and workers give",
        "A map key shows what symbols mean",
        "Blue is water, land is green",
        "On a globe we spin and see",
        "Land and water, you and me",
    ],
    "A map key tells what the symbols mean.",
)
song(
    "g1-history-q4",
    "Goods and Services",
    "london",
    [
        "Goods are things that we can touch",
        "like a ball",
        "or a doll",
        "Services are jobs people do",
        "Save for later",
    ],
    "Goods are things; services are jobs people do for us.",
)

# ---------------- Grade 2 ----------------
song(
    "g2-math-q1",
    "Doubles Snap",
    "row",
    [
        "Doubles are a snap",
        "six and six make twelve",
        "Add the tens, then add the ones, and put them back together",
        "Check: does it make sense?",
    ],
    "Add tens to tens and ones to ones.",
)
song(
    "g2-math-q2",
    "Hundreds, Tens and Ones",
    "twinkle",
    [
        "Hundreds, tens and ones in place",
        "Every digit has its space",
        "Count by fives and tens and more",
        "Hundreds to a thousand, roar!",
        "Compare hundreds first, then tens",
        "Then the ones, and that's the end",
    ],
    "Each digit's place tells its value.",
)
song(
    "g2-math-q3",
    "Coins and Graphs",
    "mary",
    [
        "Penny one and nickel five",
        "dime ten, quarter twenty-five",
        "Inches, feet and meters measure",
        "length from end to end",
        "Picture graphs and bar graphs show",
        "which group has the most",
        "Read the key and count the bars to",
        "find out more or less",
    ],
    "Penny 1, nickel 5, dime 10, quarter 25.",
)
song(
    "g2-math-q4",
    "Arrays",
    "twinkle",
    [
        "Rows and columns, all the same",
        "Arrays is their special name",
        "Three rows of four, twelve, it's fun",
        "Halves and thirds and fourths, each one",
        "Equal parts, the same in size",
        "Triangle, square, count the sides",
    ],
    "An array is equal rows.",
)
song(
    "g2-ela-q1",
    "Long Words",
    "row",
    [
        "Break the long word up",
        "Prefix, root, suffix",
        "Re in front and ing behind, say each part, then blend it",
        "How did they respond?",
    ],
    "Break a long word into parts, then blend them.",
)
song(
    "g2-ela-q2",
    "Main Topic",
    "mary",
    [
        "What's the main topic, the big",
        "idea of the book?",
        "Key details hold it up like legs",
        "under a table top",
    ],
    "Key details hold up the main topic, like legs on a table.",
)
song(
    "g2-ela-q3",
    "Fables",
    "twinkle",
    [
        "Fables teach a lesson, friend",
        "Find the message at the end",
        "Folktales passed from long ago",
        "Compare two versions as you go",
        "Tell your opinion, reasons too",
        "Use because to tell them true",
    ],
    "A fable teaches a lesson.",
)
song(
    "g2-ela-q4",
    "Poems and Notes",
    "london",
    [
        "Poems have a rhythm and rhyme",
        "beat by beat",
        "tap your feet",
        "Research: ask, then read and take notes",
        "write the facts",
    ],
    "Poems use rhythm and rhyme.",
)
song(
    "g2-science-q1",
    "Materials",
    "twinkle",
    [
        "Hard or soft or rough or smooth",
        "Bendy, stretchy, test and prove",
        "Wood or metal, glass or clay",
        "Pick the best for the job today",
        "Blocks can build a brand new thing",
        "Take apart, rebuild, and sing",
    ],
    "Choose a material by its properties.",
)
song(
    "g2-science-q2",
    "Habitats",
    "mary",
    [
        "Plants need water, light to grow",
        "soil and air and some space",
        "Bees move pollen, birds spread seeds, and",
        "habitats are homes",
    ],
    "Animals help plants spread pollen and seeds.",
)
song(
    "g2-science-q3",
    "Changing Land",
    "london",
    [
        "Wind and water change the land",
        "some are fast",
        "some are slow",
        "Plants and walls can stop erosion",
        "keep the soil",
    ],
    "Wind and water change the land, fast or slow.",
)
song(
    "g2-science-q4",
    "Engineers",
    "frere",
    [
        "What's the problem?",
        "Draw a plan, then",
        "Build and test",
        "Try two ways",
        "Which one works? Make it better",
        "Engineers improve",
        "Try again",
        "Never quit",
    ],
    "Plan, build, test, improve.",
)
song(
    "g2-history-q1",
    "Good Citizens",
    "twinkle",
    [
        "Good citizens help and share",
        "Pick up trash and show you care",
        "Firefighters, doctors, too",
        "Community helpers help you",
        "Leaders make the rules and laws",
        "We follow them for a good cause",
    ],
    "Good citizens help their community.",
)
song(
    "g2-history-q2",
    "Landforms and Maps",
    "mary",
    [
        "Mountains high and valleys low",
        "plains are flat and so wide",
        "Seven continents, five oceans",
        "a globe spinning round",
        "Title, key and compass rose",
        "help us read any map",
        "Grid lines help us find a spot, like",
        "B four, there it is",
    ],
    "Seven continents and five oceans.",
)
song(
    "g2-history-q3",
    "Long Ago Town",
    "london",
    [
        "Long ago our town was small",
        "dirt roads then",
        "paved roads now",
        "Old photos show us how it was",
        "inventions change things",
    ],
    "Old photos are clues about the past.",
)
song(
    "g2-history-q4",
    "Producers and Consumers",
    "twinkle",
    [
        "Producers make or grow the goods",
        "Bread and corn and other foods",
        "Consumers buy and use them, too",
        "That means me and that means you",
        "Trade is swapping what we've got",
        "For the things that we have not",
    ],
    "Producers make goods; consumers buy and use them.",
)

# ---------------- Grade 3 ----------------
song(
    "g3-math-q1",
    "Equal Groups",
    "twinkle",
    [
        "Equal groups, the same in each",
        "Multiply to find them all",
        "Share them fair and that's divide",
        "Equal shares on every side",
        "Round to tens: look at the ones",
        "Five or more, round up, you're done!",
    ],
    "Multiplication is equal groups; division is fair shares.",
)
song(
    "g3-math-q2",
    "Turn Around Facts",
    "mary",
    [
        "Turn the factors, same answer",
        "four times six, six times four",
        "Area: squares that fill it, so",
        "length times width, that's it",
    ],
    "Area is length times width.",
)
song(
    "g3-math-q3",
    "Fractions",
    "twinkle",
    [
        "Fractions name the equal parts",
        "Bottom number: how many parts",
        "Top: how many parts we take",
        "On a line the jumps we make",
        "One half is the same as two fourths",
        "Equal size, the same amount",
    ],
    "The bottom number tells how many equal parts make the whole.",
)
song(
    "g3-math-q4",
    "All the Way Around",
    "london",
    [
        "Perimeter goes all around",
        "add the sides",
        "every side",
        "Area fills the space inside",
        "tell the time",
    ],
    "Perimeter goes around; area fills inside.",
)
song(
    "g3-ela-q1",
    "Character Traits",
    "row",
    [
        "What's the character like?",
        "Why do they act so?",
        "What they say and do and think will show you who they are",
        "Traits, motives, feelings",
    ],
    "What characters say, do and think shows their traits.",
)
song(
    "g3-ela-q2",
    "Main Idea",
    "twinkle",
    [
        "Main idea is the big point",
        "Details back it up, each one",
        "Cause and effect, first and next",
        "Compare, contrast, in the text",
        "Problem, then a solution",
        "Text structure, now we're done",
    ],
    "Details support the main idea.",
)
song(
    "g3-ela-q3",
    "Point of View",
    "mary",
    [
        "Who is telling? Point of view",
        "is it I or they?",
        "First person says I; third says",
        "he, she, they or it",
        "My opinion, reasons too",
        "linking words like because",
        "Two stories by one author, compare",
        "alike and different",
    ],
    "First person says I; third person says he, she or they.",
)
song(
    "g3-ela-q4",
    "Research",
    "london",
    [
        "Ask a research question first",
        "find sources",
        "take your notes",
        "Use your own words, sort them out",
        "Present it clear",
    ],
    "Take notes in your own words.",
)
song(
    "g3-science-q1",
    "Forces and Magnets",
    "twinkle",
    [
        "Balanced forces: motion stays",
        "Unbalanced, it changes ways",
        "Magnets pull on iron, see",
        "Opposite poles pull, it's true",
        "Same poles push away from you",
        "Patterns help predict what's new",
    ],
    "Opposite poles attract; same poles push apart.",
)
song(
    "g3-science-q2",
    "Life Cycles",
    "mary",
    [
        "Egg to larva, pupa, then",
        "butterfly again",
        "Seed to sprout to plant with flowers, then",
        "seeds to start anew",
        "Traits are passed from parent down",
        "like eye color or fur",
        "Some traits come from where you live, like",
        "plants that lean toward sun",
    ],
    "Living things go through life cycles and get traits from their parents.",
)
song(
    "g3-science-q3",
    "Survival",
    "london",
    [
        "Some animals live in groups",
        "safe in herds",
        "flocks of birds",
        "Fossils tell us about the past",
        "traits help them survive",
    ],
    "Fossils tell us about environments long ago.",
)
song(
    "g3-science-q4",
    "Weather and Climate",
    "twinkle",
    [
        "Weather's what it's like today",
        "Climate is the usual way",
        "Lowcountry summers, hot and wet",
        "Hurricanes? Be ready, set",
        "Data tables, graphs will show",
        "Patterns in the rain and snow",
    ],
    "Weather is today; climate is the usual pattern over years.",
)
song(
    "g3-history-q1",
    "Local Government",
    "frere",
    [
        "Who is the mayor?",
        "Council votes",
        "Local leaders",
        "Help our town",
        "Taxes pay for parks, roads",
        "Fire trucks, schools and libraries",
        "Services",
        "For us all",
    ],
    "Local government gives services like parks, roads and fire trucks.",
)
song(
    "g3-history-q2",
    "Fifty States",
    "twinkle",
    [
        "Fifty states in one big land",
        "Mountains, rivers, coasts of sand",
        "Northeast, Southeast, Midwest too",
        "Southwest and the West for you",
        "Canada north, Mexico south",
        "Two oceans hug us, east and west",
    ],
    "Five regions: Northeast, Southeast, Midwest, Southwest, West.",
)
song(
    "g3-history-q3",
    "First Peoples",
    "mary",
    [
        "First peoples lived across the land",
        "long, long before the ships",
        "Cherokee, Lakota, Hopi, they",
        "used what the land gave",
    ],
    "American Indian nations lived across the land long before the ships came.",
)
song(
    "g3-history-q4",
    "Resources",
    "london",
    [
        "Goods and services we trade",
        "timber, corn",
        "fish and oil",
        "Every region has resources",
        "choices cost",
    ],
    "Every region has natural resources.",
)

# ---------------- Grade 4 ----------------
song(
    "g4-math-q1",
    "Ten Times",
    "twinkle",
    [
        "Each place is ten times the one",
        "To its right, now see it run",
        "Ones and tens and hundreds, then",
        "Thousands, up to a million, friend",
        "Line the places, add or take",
        "Regroup tens for goodness' sake",
    ],
    "Each place is ten times the place to its right.",
)
song(
    "g4-math-q2",
    "Partial Products",
    "mary",
    [
        "Break the number into parts",
        "multiply each part",
        "Add the partial products up and",
        "there's your answer, done",
        "Dividing shares in equal groups",
        "leftovers? Remainder",
        "Multiply to check your answer, then",
        "add what's left to it",
    ],
    "Check division by multiplying, then add the remainder.",
)
song(
    "g4-math-q3",
    "Same Amount",
    "twinkle",
    [
        "Times the top and bottom too",
        "Same amount, but looks brand new",
        "Same bottom? Just add the top",
        "Keep the bottom, never swap",
        "Tenths and hundredths, decimals",
        "Point five equals one half, pals",
    ],
    "Multiply the top and bottom by the same number to make an equivalent fraction.",
)
song(
    "g4-math-q4",
    "Measure and Angles",
    "london",
    [
        "Twelve inches make one foot, friend",
        "three feet: yard",
        "not too hard",
        "Right angles are ninety degrees",
        "acute, obtuse",
    ],
    "12 inches = 1 foot; a right angle is 90 degrees.",
)
song(
    "g4-ela-q1",
    "Theme",
    "row",
    [
        "What's the lesson here?",
        "That's the theme, my dear",
        "Summarize in your own words, just the most important parts",
        "Leave the small stuff out",
    ],
    "The theme is the story's big lesson.",
)
song(
    "g4-ela-q2",
    "Text Structures",
    "twinkle",
    [
        "Chronological: time order",
        "Compare things, one and the other",
        "Cause and effect: this made that",
        "Problem, solution: here's the fact",
        "Firsthand: I was there, I saw",
        "Secondhand: I read it all",
    ],
    "Firsthand means I was there; secondhand means I read or heard about it.",
)
song(
    "g4-ela-q3",
    "Back It Up",
    "mary",
    [
        "State your opinion clearly first",
        "back it up with some facts",
        "For instance and in addition link",
        "reasons to your claim",
    ],
    "Back up your opinion with reasons and facts.",
)
song(
    "g4-ela-q4",
    "Poems, Plays and Prose",
    "london",
    [
        "Poems have stanzas and lines",
        "drama: acts",
        "scenes and casts",
        "Prose is written in paragraphs",
        "list your sources",
    ],
    "Poems have stanzas, plays have scenes, prose has paragraphs.",
)
song(
    "g4-science-q1",
    "Energy",
    "twinkle",
    [
        "Faster things have more energy",
        "Energy moves, it travels free",
        "Sound and light and heat, current too",
        "Bump! Collisions pass it through",
        "Energy changes form, not gone",
        "Light bulbs, motors, carry on",
    ],
    "The faster something moves, the more energy it has.",
)
song(
    "g4-science-q2",
    "Waves",
    "mary",
    [
        "Waves go up and down and on",
        "amplitude is height",
        "Wavelength: from one peak to the next, and",
        "patterns send a code",
    ],
    "Amplitude is how tall a wave is; wavelength is peak to peak.",
)
song(
    "g4-science-q3",
    "Structures and Senses",
    "london",
    [
        "Structures help us to survive",
        "heart and lungs",
        "roots and stems",
        "Senses send the brain a message",
        "see, hear, touch, smell",
    ],
    "Senses send messages to the brain.",
)
song(
    "g4-science-q4",
    "Rock Layers",
    "twinkle",
    [
        "Rock layers tell a story old",
        "Fossils in them, so we're told",
        "Weathering breaks rock apart",
        "Erosion moves the pieces far",
        "Earthquakes, floods and volcanoes",
        "Plan ahead wherever you go",
    ],
    "Weathering breaks rock; erosion moves it.",
)
song(
    "g4-history-q1",
    "Land and First Peoples",
    "mary",
    [
        "Rivers, coasts and mountains shaped",
        "where the first people lived",
        "Nations all across the country, like",
        "Navajo, Seminole",
    ],
    "Land and water shaped where people lived.",
)
song(
    "g4-history-q2",
    "Colonies to States",
    "twinkle",
    [
        "Thirteen colonies, three kinds",
        "New England, Middle, South, in lines",
        "Then the country grew and grew",
        "Adding states, both old and new",
        "Territory first, then a state",
        "Fifty states now, isn't it great",
    ],
    "Thirteen colonies grew into fifty states.",
)
song(
    "g4-history-q3",
    "State Government",
    "frere",
    [
        "State constitution",
        "Three branches",
        "Governor",
        "Leads the state",
        "Lawmakers make the laws",
        "Courts decide what laws mean",
        "Speak up too",
        "Take a part",
    ],
    "Three branches: governor, lawmakers, courts.",
)
song(
    "g4-history-q4",
    "State Economies",
    "london",
    [
        "Farming, trapping long ago",
        "factories",
        "services",
        "Now technology and tourists",
        "ports and rivers",
    ],
    "State economies changed from farming to factories to services.",
)

# ---------------- Grade 5 ----------------
song(
    "g5-math-q1",
    "Powers of Ten",
    "twinkle",
    [
        "One place left is ten times as much",
        "One place right, a tenth, and such",
        "Times ten, the digits slide one place",
        "Powers of ten keep up the pace",
        "Line up digits, multiply",
        "Estimate to check, that's why",
    ],
    "One place left is 10 times as much; one place right is a tenth.",
)
song(
    "g5-math-q2",
    "Decimals and Fractions",
    "mary",
    [
        "Line the decimal points up straight",
        "then add or take away",
        "Unlike bottoms? Make them match, then",
        "add or take the tops",
    ],
    "Line up the decimal points; give fractions a common denominator.",
)
song(
    "g5-math-q3",
    "Fractions Divide",
    "london",
    [
        "A fraction is division too",
        "share three pies",
        "four ways, wise",
        "Volume: length times width times height",
        "cubic units",
    ],
    "Volume = length x width x height.",
)
song(
    "g5-math-q4",
    "Plot the Point",
    "twinkle",
    [
        "Origin is zero, zero",
        "Across on x, then up we go",
        "Ordered pairs, x first, then y",
        "Plot the point where both lines lie",
        "Squares are rectangles, it's true",
        "Rhombuses with right angles too",
    ],
    "Go across x first, then up y.",
)
song(
    "g5-ela-q1",
    "Compare and Theme",
    "row",
    [
        "Compare two characters",
        "Use the details, please",
        "Alike, different? Find the proof inside the text",
        "Theme is the big lesson",
    ],
    "Use details from the text to compare.",
)
song(
    "g5-ela-q2",
    "Points of View",
    "twinkle",
    [
        "One event, two points of view",
        "Read them both and find what's true",
        "Who wrote it and what they saw",
        "Compare the facts without a flaw",
        "Inform with facts and topics clear",
        "Introduce, support, conclude here",
    ],
    "Different writers can tell the same event in different ways.",
)
song(
    "g5-ela-q3",
    "Claim, Reason, Evidence",
    "mary",
    [
        "Claim and reason, evidence",
        "strong support makes your case",
        "Which reasons have the strongest proof? Use",
        "facts from sources, please",
    ],
    "Claim, reason, evidence.",
)
song(
    "g5-ela-q4",
    "Sources and Similes",
    "london",
    [
        "Paraphrase in your own words",
        "cite each source",
        "of course, of course",
        "Metaphor and simile",
        "like or as",
    ],
    "A simile uses like or as.",
)
song(
    "g5-science-q1",
    "Tiny Particles",
    "twinkle",
    [
        "Matter's made of tiny bits",
        "Particles too small to see",
        "Melt it, mix it, weight's the same",
        "Matter's conserved, that's the game",
        "Mix and make a new substance",
        "Test the properties, take a chance",
    ],
    "Matter is made of particles too small to see, and its weight stays the same.",
)
song(
    "g5-science-q2",
    "Energy from the Sun",
    "mary",
    [
        "Energy comes from the Sun",
        "plants catch it in their leaves",
        "Plants grow from air and water, then",
        "animals eat plants",
        "Decomposers break things down",
        "making soil rich and new",
        "Matter cycles round and round in an",
        "ecosystem, see",
    ],
    "The energy in food was first energy from the Sun.",
)
song(
    "g5-science-q3",
    "Earth's Four Systems",
    "london",
    [
        "Geosphere is rock and land",
        "hydrosphere",
        "is water",
        "Atmosphere is air, biosphere life",
        "most water's salt",
    ],
    "Geosphere, hydrosphere, atmosphere, biosphere.",
)
song(
    "g5-science-q4",
    "Our Star",
    "twinkle",
    [
        "Our Sun's a star, so big and bright",
        "Closer than the stars at night",
        "Gravity pulls all things down",
        "Toward Earth's center, all around",
        "Shadows grow and shrink each day",
        "As the Earth spins on its way",
    ],
    "The Sun is a star; it looks brightest because it is closest.",
)
song(
    "g5-history-q1",
    "First Americans",
    "mary",
    [
        "First people came long, long ago",
        "many nations then grew",
        "Explorers sailed from Europe looking",
        "for new trade and gold",
    ],
    "Many nations lived in the Americas before explorers came.",
)
song(
    "g5-history-q2",
    "Three Colonial Regions",
    "twinkle",
    [
        "New England had rocky ground",
        "Fishing, shipping all around",
        "Middle colonies grew grain",
        "Breadbasket was their name",
        "South grew rice, tobacco, too",
        "Work enslaved people were forced to do",
    ],
    "New England, Middle and Southern colonies lived in different ways.",
)
song(
    "g5-history-q3",
    "Revolution",
    "london",
    [
        "No taxation without say",
        "colonists cried",
        "took a side",
        "Seventeen seventy-six, declared",
        "independence",
    ],
    "1776: the Declaration of Independence.",
)
song(
    "g5-history-q4",
    "We the People",
    "twinkle",
    [
        "Constitution: we the people",
        "Three branches, each one equal",
        "Congress makes the laws we need",
        "President carries them out, indeed",
        "Courts decide what laws all mean",
        "Bill of Rights guards you and me",
    ],
    "Three branches share the power; the Bill of Rights protects our freedoms.",
)

out = []
for unit, s in S.items():
    g = unit.split("-")[0][1:].upper()
    out.append(
        {
            "id": f"song-{unit}",
            "unit": unit,
            "grade": g,
            "subject": unit.split("-")[1],
            **s,
        }
    )
root = pathlib.Path(__file__).resolve().parents[2]
(root / "curriculum/songs/elementary.json").write_text(
    json.dumps({"songs": out}, indent=1, ensure_ascii=False) + "\n"
)
print(f"wrote {len(out)} songs")
