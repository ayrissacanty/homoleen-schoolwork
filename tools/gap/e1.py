# E1. Phonics and decoding (K-3, and any older non-decoder). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "E1",
    "subject": "ela",
    "grades": "K-3, and any older non-decoder",
    "band": 0,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 40,
    "weekPlan": [
        "Phonemic awareness: syllables, rhyme, first sounds, blending and segmenting",
        "Letter sounds: consonants and the five short vowels",
        "CVC words, high-frequency words and first decodable sentences",
        "Digraphs and consonant blends",
        "Long vowels: silent e and vowel teams",
        "R-controlled vowels, diphthongs and inflected endings",
        "Syllables, prefixes and suffixes",
        "Multisyllable words, irregular words and reading connected text",
    ],
    "olderReaders": "Learners in grades 4 to 12 take the same lessons in the intervention block with age-appropriate word lists and passages (sports, jobs, news, science) in place of picture-book words. The teacher swaps the example words; the skill order stays the same.",
    "preCheck": [
        {
            "q": "Which word rhymes with 'cap'? (said aloud)",
            "c": ["map", "cup", "cat"],
            "a": 0,
            "lesson": "gap-e1-w1s1",
        },
        {
            "q": "Blend the sounds /s/ /u/ /n/. What word?",
            "c": ["sun", "sin", "nut"],
            "a": 0,
            "lesson": "gap-e1-w1s3",
        },
        {
            "q": "What sound does the letter i make in 'pig'?",
            "c": ["the short i in 'it'", "the long i in 'ice'", "the e in 'egg'"],
            "a": 0,
            "lesson": "gap-e1-w2s2",
        },
        {
            "q": "Read: ship. Which picture?",
            "c": ["a boat", "a sheep", "a chip"],
            "a": 0,
            "lesson": "gap-e1-w4s1",
        },
        {
            "q": "Read: stamp. How many sounds?",
            "c": ["3", "4", "5"],
            "a": 2,
            "lesson": "gap-e1-w4s3",
        },
        {
            "q": "Read: cake. Is the a long or short?",
            "c": ["Long", "Short"],
            "a": 0,
            "lesson": "gap-e1-w5s1",
        },
        {
            "q": "Read: boat. Which sound does 'oa' make?",
            "c": ["the o in 'go'", "the o in 'hot'", "the oo in 'moon'"],
            "a": 0,
            "lesson": "gap-e1-w5s3",
        },
        {
            "q": "Read: unhelpful. What does it mean?",
            "c": ["not helpful", "helpful again", "very helpful"],
            "a": 0,
            "lesson": "gap-e1-w7s2",
        },
    ],
    "preCheckRule": "Give items aloud one to one. A learner starts at the first lesson whose item they missed. Older learners who read the week 5 to 8 items correctly skip weeks 1 to 4.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {"q": "How many syllables in 'basketball'?", "c": ["2", "3", "4"], "a": 1},
            {
                "q": "Change the /m/ in 'mat' to /s/. New word?",
                "c": ["sat", "mast", "tam"],
                "a": 0,
            },
            {"q": "Read: chop. First sound?", "c": ["/ch/", "/k/", "/sh/"], "a": 0},
            {
                "q": "Read: frog. Which letters make a blend?",
                "c": ["fr", "og", "ro"],
                "a": 0,
            },
            {
                "q": "Read: kite. Why is the i long?",
                "c": ["The silent e at the end", "The t", "It is always long"],
                "a": 0,
            },
            {
                "q": "Which word has the same vowel sound as 'rain'?",
                "c": ["play", "ran", "read"],
                "a": 0,
            },
            {
                "q": "Read: night. Which letters spell the long i?",
                "c": ["igh", "ni", "ht"],
                "a": 0,
            },
            {
                "q": "Read: farm. The 'ar' sounds like",
                "c": ["the ar in 'car'", "the a in 'cat'", "the a in 'make'"],
                "a": 0,
            },
            {
                "q": "Read: coin. Which word has the same vowel sound?",
                "c": ["boy", "cone", "can"],
                "a": 0,
            },
            {
                "q": "Read: jumped. The -ed sounds like",
                "c": ["/t/", "/d/", "/ed/"],
                "a": 0,
            },
            {
                "q": "Split 'rabbit' into syllables.",
                "c": ["rab-bit", "ra-bbit", "rabb-it"],
                "a": 0,
            },
            {
                "q": "Read: replay. What does it mean?",
                "c": ["play again", "not play", "a good player"],
                "a": 0,
            },
            {
                "q": "Read: careless. What does it mean?",
                "c": ["without care", "full of care", "care again"],
                "a": 0,
            },
            {
                "q": "Which is a word you have to know by sight because it breaks the rules?",
                "c": ["said", "sad", "sat"],
                "a": 0,
            },
            {
                "q": "You read 'The dog barked at the cat' as 'The dog barked at the car'. What should you do?",
                "c": [
                    "Go back and fix it because 'car' doesn't fit the picture or sentence",
                    "Keep going",
                    "Skip the sentence",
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


# Week 1: phonemic awareness (all oral)
les(
    1,
    1,
    ["RF.K.2a", "RF.K.2b"],
    "Clapping syllables and hearing rhymes",
    "Words have beats, and rhyming words end the same.",
    "Clap with me: pan-cake. How many claps did you hear?",
    [
        "A syllable is one beat in a word",
        "Clap or tap each beat",
        "Rhyming words have the same ending sound",
        "We listen first; no letters yet",
    ],
    [
        "pan-cake has 2 beats; but-ter-fly has 3.",
        "cat, hat and sat rhyme: they all end in -at.",
        "dog and log rhyme; dog and dig do not.",
    ],
    "Partner game: one says a word, the other claps the beats and says a rhyming word.",
    "Words have beats, and rhymes share an ending sound.",
    "Clap the beats in three family names. Say a word that rhymes with 'bed'.",
    {
        "syllable": "one beat in a word",
        "rhyme": "same ending sound",
        "beat": "one clap of a word",
    },
    [
        "Hearing parts of words comes before reading them.",
        "Rhymes help us spot word families like -at and -in.",
    ],
    "How many beats in 'elephant'?",
    "3: el-e-phant",
    "If you clapped 2, say it slowly with your hand under your chin: each time your chin drops is a beat.",
    [
        ("How many syllables in 'rainbow'?", ["1", "2", "3"], 1),
        ("Which word rhymes with 'bug'?", ["rug", "bag", "big"], 0),
        ("Do 'sun' and 'fun' rhyme?", ["Yes", "No"], 0),
    ],
)

les(
    1,
    2,
    ["RF.K.2c", "RF.K.2d"],
    "First sounds and word families",
    "Split a word into its first sound and the rest.",
    "Say 'map' without the /m/. What's left?",
    [
        "The onset is the first sound",
        "The rime is the vowel and what follows",
        "Swap the onset to make new words",
        "Listen for the very first sound in a word",
    ],
    [
        "m + ap = map; c + ap = cap; t + ap = tap.",
        "The first sound in 'fish' is /f/.",
        "Change /s/ in 'sit' to /b/: bit.",
    ],
    "Sound swap relay: change the first sound to make as many real words as you can.",
    "First sound plus the rest makes the word.",
    "Find three things at home that start with the same sound.",
    {
        "onset": "the first sound",
        "rime": "the vowel and the sounds after it",
        "sound swap": "trade one sound for another",
    },
    [
        "Word families let us read many words from one pattern.",
        "Hearing the first sound is the first step to spelling.",
    ],
    "Change the /h/ in 'hop' to /t/. New word?",
    "top",
    "If you said 'hot', you changed the last sound. Change only the very first sound.",
    [
        ("First sound in 'moon'?", ["/m/", "/n/", "/oo/"], 0),
        ("c + an makes", ["can", "cap", "nac"], 0),
        ("Change /p/ in 'pig' to /w/.", ["wig", "pit", "big"], 0),
    ],
)

les(
    1,
    3,
    ["RF.1.2b", "RF.1.2c", "RF.1.2d"],
    "Blending and segmenting sounds",
    "Push sounds together, pull them apart.",
    "I'll say sounds slowly: /d/ /o/ /g/. Can you push them together?",
    [
        "Blending: say the sounds smoothly into a word",
        "Segmenting: break a word into each sound",
        "Use one finger or one box for each sound",
        "The middle sound is often a vowel",
    ],
    [
        "/s/ /a/ /t/ = sat.",
        "ship = /sh/ /i/ /p/: three sounds, though four letters.",
        "The middle sound in 'run' is /u/.",
    ],
    "Sound boxes: push a counter into a box for each sound in ten spoken words.",
    "Blend sounds into words; segment words into sounds.",
    "Say each sound in 'jump' and count them on your fingers.",
    {
        "blend": "push sounds together",
        "segment": "break a word into sounds",
        "sound box": "one box for each sound",
    },
    ["Blending is how we read new words.", "Segmenting is how we spell them."],
    "Segment 'fast'. How many sounds?",
    "4: /f/ /a/ /s/ /t/",
    "If you said 3, stretch it like a rubber band: /f/ /a/ /s/ /t/. The /s/ and /t/ are separate sounds.",
    [
        ("Blend /m/ /o/ /p/.", ["mop", "map", "top"], 0),
        ("How many sounds in 'cat'?", ["2", "3", "4"], 1),
        ("Middle sound in 'bed'?", ["/b/", "/e/", "/d/"], 1),
    ],
)

# Week 2: letter sounds
les(
    2,
    1,
    ["RF.K.3a"],
    "Consonant sounds",
    "Each consonant letter stands for a sound.",
    "What sound starts 'ball'? Which letter makes it?",
    [
        "Most consonants make one main sound",
        "Say the sound short and clean: /b/, not 'buh'",
        "c and g have a hard sound in cat and go",
        "Match each letter to a key word",
    ],
    [
        "b /b/ ball, m /m/ moon, s /s/ sun.",
        "t /t/ top, f /f/ fan, p /p/ pen.",
        "c /k/ cat, g /g/ go.",
    ],
    "Letter-sound flash cards: say the sound and a key word for 20 consonants.",
    "Each consonant has a clean, short sound.",
    "Find one object at home for each of the letters m, s, t and p.",
    {
        "consonant": "a letter that is not a vowel",
        "key word": "a word that reminds you of a sound",
        "letter sound": "the sound a letter stands for",
    },
    [
        "Letter sounds are the building blocks of reading.",
        "Clean sounds blend more easily.",
    ],
    "What sound does the letter f make?",
    "/f/, as in fan",
    "If you said 'eff', that's the letter's name. Say the sound only: /fffff/.",
    [
        ("Sound of m?", ["/m/ as in moon", "/n/ as in nut", "'em'"], 0),
        ("Which letter starts 'dog'?", ["b", "d", "g"], 1),
        ("The c in 'cat' sounds like", ["/k/", "/s/", "/ch/"], 0),
    ],
)

les(
    2,
    2,
    ["RF.K.3b", "RF.1.2a"],
    "Short vowels a, i, o",
    "The short vowel sounds in apple, itch and octopus.",
    "Every word needs a vowel. Let's meet three of them.",
    [
        "Vowels are a, e, i, o and u",
        "Short a as in apple",
        "Short i as in itch",
        "Short o as in octopus",
    ],
    ["a: cat, map, bag.", "i: pig, sit, fin.", "o: hot, dog, top."],
    "Vowel sort: put picture cards under apple, itch or octopus.",
    "Short a, i and o each have a key word to remember.",
    "Say three words with short a and three with short o.",
    {
        "vowel": "a, e, i, o or u",
        "short vowel": "the quick vowel sound",
        "key word": "a word that holds the sound",
    },
    [
        "Every syllable has a vowel sound.",
        "Short vowels are the most common in early words.",
    ],
    "What vowel sound is in 'lip'?",
    "short i, as in itch",
    "If you said short e, put your hand under your chin: short i barely moves your mouth, short e opens it more.",
    [
        ("Vowel sound in 'hat'?", ["short a", "short o", "short i"], 0),
        ("Which word has short o?", ["pot", "pit", "pat"], 0),
        ("Which word has short i?", ["fan", "fin", "fun"], 1),
    ],
)

les(
    2,
    3,
    ["RF.K.3b", "RF.1.2a"],
    "Short vowels e and u",
    "Short e as in egg, short u as in up.",
    "Egg and up: listen to the very first sound in each.",
    [
        "Short e as in egg",
        "Short u as in up",
        "Short e and short i sound close; watch your mouth",
        "Now we know all five short vowels",
    ],
    ["e: bed, pen, net.", "u: cup, sun, bug.", "pen and pin differ only in the vowel."],
    "Five-vowel sort with all five key words. Then read pairs: bat-bet-bit-but.",
    "Five short vowels: apple, egg, itch, octopus, up.",
    "Say the five key words for a grown-up and give one more word for each.",
    {
        "short e": "the vowel in 'egg'",
        "short u": "the vowel in 'up'",
        "vowel pair": "two words that differ only by vowel",
    },
    [
        "Knowing all five short vowels unlocks most early words.",
        "Telling e and i apart prevents many misreadings.",
    ],
    "Which word has short u: bag, bug or big?",
    "bug",
    "If you picked big, say it slowly: b-i-g. The middle sound is short i, not short u.",
    [
        ("Vowel sound in 'ten'?", ["short e", "short i", "short a"], 0),
        ("Which word has short u?", ["hut", "hat", "hit"], 0),
        ("How many short vowels are there?", ["3", "5", "26"], 1),
    ],
)

# Week 3: CVC words
les(
    3,
    1,
    ["RF.K.2d", "RF.1.3b"],
    "Reading CVC words",
    "Consonant, vowel, consonant: sound it out, then say it fast.",
    "We know letter sounds and short vowels. Let's put them together.",
    [
        "CVC means consonant, vowel, consonant",
        "Touch each letter and say its sound",
        "Slide the sounds together",
        "Say the word fast and check it makes sense",
    ],
    [
        "s-a-t: /s/ /a/ /t/ = sat.",
        "m-u-d: /m/ /u/ /d/ = mud.",
        "w-e-b: /w/ /e/ /b/ = web.",
    ],
    "Word chain: change one letter at a time (cat, cot, cog, dog, dig) and read each word.",
    "Touch, sound, slide, say.",
    "Read ten CVC word cards to a grown-up.",
    {
        "CVC word": "consonant, vowel, consonant",
        "slide": "blend sounds smoothly",
        "decode": "turn letters into a word",
    },
    [
        "CVC words are the first words most readers decode.",
        "The same sound-slide works for longer words later.",
    ],
    "Read: f-o-x.",
    "fox",
    "If you said 'fix', look at the middle letter again: o says /o/ as in octopus.",
    [
        ("Read: h-u-g", ["hug", "hog", "hag"], 0),
        ("Read: b-e-d", ["bad", "bed", "bud"], 1),
        ("Which is a CVC word?", ["sit", "ship", "stop"], 0),
    ],
)

les(
    3,
    2,
    ["RF.K.3c", "RF.1.3g"],
    "High-frequency words",
    "Some common words we learn by heart.",
    "The word 'the' shows up in almost every sentence. Let's learn it so it's instant.",
    [
        "Some common words don't follow the sound rules",
        "Spot the tricky part of the word",
        "Say it, spell it, write it, say it again",
        "Practice until you read it in one second",
    ],
    [
        "the: the e doesn't make a short e sound.",
        "said: ai sounds like short e here.",
        "was: the a sounds like /u/.",
    ],
    "Heart-word routine: mark the tricky part of the, said, was, of, to, you.",
    "Know the tricky part, then practice until it's instant.",
    "Find 'the' and 'was' in a book or cereal box and read them out loud.",
    {
        "high-frequency word": "a word we see very often",
        "heart word": "a word with a tricky part to learn by heart",
        "tricky part": "the letters that break the rules",
    },
    [
        "About half of the words in most texts are high-frequency words.",
        "Instant words leave brain power for new words.",
    ],
    "Read: said.",
    "said, rhymes with 'red'",
    "If you read 'sayed', that's the trick: ai in 'said' sounds like short e.",
    [
        ("Which is a heart word?", ["of", "cat", "sun"], 0),
        (
            "In 'was', the a sounds like",
            ["/u/ as in up", "/a/ as in apple", "long a"],
            0,
        ),
        (
            "The best way to learn a heart word is to",
            ["mark the tricky part and practice", "guess it", "skip it"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["RF.1.4", "RF.1.3b"],
    "Reading our first sentences",
    "Put CVC and heart words into sentences.",
    "Now we read whole sentences, like real readers.",
    [
        "Point to each word as you read",
        "Sound out new words; read heart words by sight",
        "Stop at the period",
        "Reread the sentence smoothly",
    ],
    ["The cat sat on a mat.", "A big dog had a red bed.", "Was the bug in the cup?"],
    "Read a short decodable story to a partner, then reread it smoothly.",
    "Point, read, and reread smoothly.",
    "Read the class story to a grown-up two times.",
    {
        "sentence": "a complete thought that ends with a period",
        "decodable text": "text made of words you can sound out",
        "reread": "read again to sound smooth",
    },
    [
        "Reading sentences is where sounding out turns into meaning.",
        "Rereading builds fluency.",
    ],
    "Read: The pig is in the mud.",
    "The pig is in the mud.",
    "If you read 'The pig is on the mud', point to each word: i-n says 'in'.",
    [
        ("Read: 'Sam has a hat.' Who has a hat?", ["Sam", "a cat", "the dog"], 0),
        (
            "What do you do at a period?",
            ["Stop briefly", "Keep going", "Ask a question"],
            0,
        ),
        ("Read: 'The sun is hot.' What is hot?", ["the sun", "the cup", "the bed"], 0),
    ],
)

# Week 4: digraphs and blends
les(
    4,
    1,
    ["RF.1.3a"],
    "Digraphs sh, ch, th, wh, ck",
    "Two letters, one sound.",
    "Say 'ship'. How many sounds did you hear at the start?",
    [
        "A digraph is two letters that make one sound",
        "sh as in ship, ch as in chip",
        "th as in thin or this, wh as in when",
        "ck comes at the end after a short vowel: duck",
    ],
    [
        "sh-i-p: 3 sounds, 4 letters.",
        "ch-o-p = chop; th-i-n = thin.",
        "d-u-ck = duck; wh-e-n = when.",
    ],
    "Digraph hunt: underline digraphs in a short passage and read each word.",
    "Two letters, one sound.",
    "Find three things at home with sh or ch in their names.",
    {
        "digraph": "two letters, one sound",
        "ck": "the /k/ sound at the end of a short-vowel word",
        "th": "the sound in 'thin' or 'this'",
    },
    [
        "Digraphs are everywhere: the, that, this, she, check.",
        "Reading them as one sound makes words click.",
    ],
    "Read: shop.",
    "shop: /sh/ /o/ /p/",
    "If you said 's-h-op', the s and h aren't separate here. Together they make one sound: /sh/.",
    [
        ("How many sounds in 'chin'?", ["3", "4", "5"], 0),
        ("Which word has a digraph?", ["that", "tap", "top"], 0),
        (
            "ck usually comes",
            ["at the end after a short vowel", "at the start", "after a long vowel"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["RF.1.3b", "RF.1.2b"],
    "Beginning blends",
    "Two consonants, two sounds, said quickly.",
    "Say 'frog'. Can you hear both /f/ and /r/ at the start?",
    [
        "A blend is two or three consonants where you hear each sound",
        "Common starts: bl, cl, fl, gr, tr, st, sp, sn",
        "Say each sound, then slide them together",
        "Blends are different from digraphs: you hear both sounds",
    ],
    ["f-r-o-g = frog.", "s-t-o-p = stop.", "c-l-a-p = clap."],
    "Blend builder: add bl, cr, sl or st to -ip, -ap and -op and read each real word.",
    "Hear every sound in a blend.",
    "Read: flag, trip, snap, grin, plum.",
    {
        "blend": "consonants where you hear each sound",
        "cluster": "another name for a blend",
        "start blend": "a blend at the beginning of a word",
    },
    [
        "Many common words start with blends.",
        "Hearing both sounds stops misreads like 'fog' for 'frog'.",
    ],
    "Read: slip.",
    "slip",
    "If you read 'sip', look again: there's an l right after the s. Slide /s/ /l/ together.",
    [
        ("Read: drum", ["drum", "dum", "rum"], 0),
        ("Which starts with a blend?", ["spin", "shin", "pin"], 0),
        ("How many sounds in 'flat'?", ["3", "4", "5"], 1),
    ],
)

les(
    4,
    3,
    ["RF.1.3b"],
    "Ending blends",
    "Blends at the end: -st, -mp, -nd, -nk, -lt.",
    "Say 'jump'. What two sounds do you hear at the end?",
    [
        "Ending blends: -st, -mp, -nd, -lt, -sk, -ft",
        "Say every sound to the end of the word",
        "-nk and -ng make a nasal sound: think, ring",
        "Some words have blends at both ends: stamp",
    ],
    ["j-u-m-p = jump.", "h-a-n-d = hand.", "s-t-a-m-p = stamp: 5 sounds."],
    "Read a word list with ending blends, then sort by ending.",
    "Say every sound all the way to the end.",
    "Read: last, belt, sink, gift, pond.",
    {
        "ending blend": "a blend at the end of a word",
        "nasal": "a sound that comes through the nose",
        "word ending": "the last sounds in a word",
    },
    [
        "Dropping the last sound changes the word: band becomes ban.",
        "Careful endings make spelling easier too.",
    ],
    "Read: crisp.",
    "crisp: /k/ /r/ /i/ /s/ /p/",
    "If you read 'crip', run your finger all the way to the end: there's an s before the p.",
    [
        ("Read: tent", ["tent", "ten", "tet"], 0),
        ("Which word ends with a blend?", ["milk", "mill", "miss"], 0),
        ("How many sounds in 'stamp'?", ["4", "5", "6"], 1),
    ],
)

# Week 5: long vowels
les(
    5,
    1,
    ["RF.1.3c", "RF.2.3a"],
    "Silent e makes the vowel long",
    "cap becomes cape; kit becomes kite.",
    "Watch what one silent letter does: cap... cape.",
    [
        "A vowel, a consonant, then e at the end",
        "The e is silent",
        "It makes the first vowel say its name",
        "a_e, i_e, o_e, u_e, and sometimes e_e",
    ],
    [
        "cap to cape; kit to kite.",
        "hop to hope; cub to cube.",
        "made, bike, rope, mule.",
    ],
    "Magic e cards: slide an e onto short-vowel words and read both.",
    "Silent e makes the vowel say its name.",
    "Read: tap, tape, pin, pine, not, note.",
    {
        "silent e": "an e you don't say",
        "long vowel": "a vowel that says its name",
        "vowel name": "a, e, i, o, u said like the letter",
    },
    [
        "Silent e appears in many common words.",
        "It changes the meaning: hop and hope are different words.",
    ],
    "Read: pine.",
    "pine, with a long i",
    "If you read 'pin', check the end: there's a silent e, so the i says its name.",
    [
        ("Read: robe", ["rob", "robe with a long o", "rub"], 1),
        ("Add e to 'tub'. New word?", ["tube", "tab", "tube with short u"], 0),
        ("In 'hike', the i is", ["long", "short"], 0),
    ],
)

les(
    5,
    2,
    ["RF.1.3c", "RF.2.3b"],
    "Vowel teams ai, ay, ee, ea",
    "When two vowels go walking, often the first says its name.",
    "Rain and play both have a long a. Let's see how they're spelled.",
    [
        "A vowel team is two letters that spell one vowel sound",
        "ai in the middle (rain), ay at the end (play)",
        "ee and ea usually spell long e (feet, read)",
        "ea sometimes says short e (head): try both",
    ],
    [
        "r-ai-n = rain; d-ay = day.",
        "f-ee-t = feet; s-ea-t = seat.",
        "br-ea-d = bread: the other ea sound.",
    ],
    "Sort words by vowel team, then read a short passage with them.",
    "Two letters, one vowel sound.",
    "Read: wait, stay, green, beach, head.",
    {
        "vowel team": "two letters, one vowel sound",
        "long a": "the a in 'rain'",
        "long e": "the e in 'feet'",
    },
    [
        "Vowel teams are the most common long-vowel spellings.",
        "Knowing two choices for ea helps you self-correct.",
    ],
    "Read: train.",
    "train, with a long a",
    "If you read 'tran', look at the vowel team: ai says long a.",
    [
        ("Read: sheep", ["ship", "sheep with a long e", "shep"], 1),
        ("Which spells long a at the end of a word?", ["ay", "ai", "ea"], 0),
        ("In 'bread', ea says", ["short e", "long e", "long a"], 0),
    ],
)

les(
    5,
    3,
    ["RF.2.3b"],
    "Vowel teams oa, ow, igh, ie",
    "More long vowel spellings for o and i.",
    "Boat, snow, night, pie: what long vowels do you hear?",
    [
        "oa and ow can spell long o: boat, snow",
        "igh spells long i: night",
        "ie can spell long i: pie",
        "ow can also say /ow/ as in cow: try both",
    ],
    [
        "b-oa-t = boat; sn-ow = snow.",
        "n-igh-t = night; l-igh-t = light.",
        "p-ie = pie; t-ie = tie.",
    ],
    "Read a word list, then write each word under long o or long i.",
    "Learn the team; try the other sound if a word doesn't make sense.",
    "Read: road, grow, bright, lie, coat.",
    {
        "igh": "three letters that spell long i",
        "oa": "long o in the middle of a word",
        "flexible": "try the other sound if it doesn't fit",
    },
    [
        "These teams show up in common words like light and know.",
        "Being flexible helps with tricky spellings.",
    ],
    "Read: sight.",
    "sight, with a long i",
    "If you tried to say the g and h, they're silent here. igh together says long i.",
    [
        ("Read: soap", ["soap with a long o", "sop", "soup"], 0),
        ("Which letters spell long i in 'high'?", ["igh", "hi", "gh"], 0),
        ("'ow' in 'cow' sounds like", ["/ow/ as in ouch", "long o", "short o"], 0),
    ],
)

# Week 6: r-controlled, diphthongs, endings
les(
    6,
    1,
    ["RF.2.3b"],
    "Bossy r: ar, or, er, ir, ur",
    "When r follows a vowel, it changes the sound.",
    "Car, fork, her, bird, turn: the r is bossing the vowel around.",
    [
        "ar as in car",
        "or as in fork",
        "er, ir and ur all say /er/: her, bird, turn",
        "Read the vowel and r together as one chunk",
    ],
    [
        "f-ar-m = farm; st-ar = star.",
        "c-or-n = corn.",
        "h-er, b-ir-d, t-ur-n all have /er/.",
    ],
    "Bossy-r sort: ar, or or /er/. Read each word in a sentence.",
    "Read the vowel and r as one chunk.",
    "Read: park, short, fern, shirt, burn.",
    {
        "r-controlled vowel": "a vowel changed by the r after it",
        "chunk": "letters read together",
        "bossy r": "the r that changes the vowel",
    },
    [
        "Bossy-r words are very common.",
        "Reading the chunk stops misreads like 'cat' for 'cart'.",
    ],
    "Read: sport.",
    "sport",
    "If you read 'spot', check after the o: there's an r. Read 'or' together.",
    [
        ("Read: dark", ["dark", "dack", "dirk"], 0),
        (
            "Which spellings make the same sound?",
            ["er, ir, ur", "ar, or, ur", "ar, er, or"],
            0,
        ),
        ("Read: storm", ["stom", "storm", "stem"], 1),
    ],
)

les(
    6,
    2,
    ["RF.2.3b"],
    "Sliding vowels: oi, oy, ou, ow",
    "Diphthongs glide from one sound to another.",
    "Say 'boy' slowly. Can you feel your mouth slide?",
    [
        "oi in the middle (coin), oy at the end (boy)",
        "ou in the middle (out), ow at the end or before n, l (cow, town)",
        "Your mouth moves during the sound",
        "ow can also be long o: try both",
    ],
    ["c-oi-n = coin; t-oy = toy.", "c-l-ou-d = cloud; c-ow = cow.", "d-ow-n = down."],
    "Read a short passage and highlight oi, oy, ou and ow words.",
    "Feel the slide, and pick the spelling by position.",
    "Read: point, enjoy, shout, crown.",
    {
        "diphthong": "a vowel sound that slides",
        "position": "where letters sit in a word",
        "glide": "move smoothly from one sound to another",
    },
    [
        "Words like out, about and now are everywhere.",
        "Position rules help with spelling.",
    ],
    "Read: noise.",
    "noise",
    "If you read 'nose', look for the team: oi says /oi/ as in coin.",
    [
        ("Read: house", ["house", "hose", "hus"], 0),
        ("Which spelling usually comes at the end of a word?", ["oy", "oi"], 0),
        ("Read: brown", ["brown", "brawn", "bran"], 0),
    ],
)

les(
    6,
    3,
    ["RF.1.3f", "RF.2.3d"],
    "Endings -s, -es, -ed, -ing",
    "Find the base word, then add the ending.",
    "Jump, jumps, jumped, jumping: same word, different endings.",
    [
        "Cover the ending and read the base word first",
        "-s and -es mean more than one, or 'he does it'",
        "-ed can sound like /t/, /d/ or /ed/",
        "-ing means it's happening",
    ],
    [
        "jumped = jump + /t/; played = play + /d/; landed = land + /ed/.",
        "boxes = box + es.",
        "running = run + n + ing: double the last letter after a short vowel.",
    ],
    "Ending sort: sort -ed words by sound, then read a passage with endings.",
    "Base word first, then the ending.",
    "Read: wishes, helped, needed, hopping.",
    {
        "base word": "the word without endings",
        "ending": "letters added to the end",
        "suffix": "a word part added to the end",
    },
    [
        "Endings change meaning and time: walk, walked.",
        "Spotting the base word makes long words short.",
    ],
    "Read: wanted. How does -ed sound?",
    "wanted, -ed sounds like /ed/",
    "If you said /t/, listen: after a t or d sound, -ed adds a whole syllable: want-ed.",
    [
        ("In 'kicked', -ed sounds like", ["/t/", "/d/", "/ed/"], 0),
        ("Base word of 'sitting'?", ["sit", "sitt", "sitting"], 0),
        ("Read: dishes", ["dishes", "dishs", "dish"], 0),
    ],
)

# Week 7: syllables and affixes
les(
    7,
    1,
    ["RF.1.3d", "RF.1.3e", "RF.2.3c"],
    "Two-syllable words",
    "Split between the consonants, read each part.",
    "Rabbit looks long, but it's just two small words: rab-bit.",
    [
        "Every syllable has one vowel sound",
        "Two consonants between vowels: split between them (rab-bit)",
        "Closed syllables end in a consonant and have a short vowel",
        "Read each part, then blend them",
    ],
    ["nap-kin = napkin.", "sun-set = sunset.", "muf-fin = muffin."],
    "Split ten two-syllable words with a pencil line, read each part, then the word.",
    "Find the vowels, split, read the parts.",
    "Read: basket, picnic, tablet, insect.",
    {
        "closed syllable": "ends in a consonant, short vowel",
        "split": "divide a word into syllables",
        "vowel sound": "the heart of every syllable",
    },
    [
        "Most long words are built from short syllables.",
        "Splitting turns a hard word into two easy ones.",
    ],
    "Read: problem.",
    "prob-lem: problem",
    "If you got stuck, find the two vowels first, then split between the b and l: prob-lem.",
    [
        ("Split 'kitten'", ["kit-ten", "ki-tten", "kitt-en"], 0),
        ("How many vowel sounds in 'sunset'?", ["1", "2", "3"], 1),
        ("Read: contest", ["con-test", "co-ntest", "cont-est"], 0),
    ],
)

les(
    7,
    2,
    ["RF.2.3d", "RF.3.3a"],
    "Prefixes un-, re-, dis-, pre-",
    "A prefix at the start changes the meaning.",
    "Happy and unhappy: what did 'un' do?",
    [
        "A prefix is a word part at the start",
        "un- means not",
        "re- means again; pre- means before",
        "dis- means not or the opposite",
    ],
    [
        "unlock = not locked, or opposite of lock.",
        "redo = do again; preheat = heat before.",
        "dislike = not like.",
    ],
    "Prefix builder: add prefixes to base words, read them and say the meaning.",
    "Read the prefix, read the base, put the meaning together.",
    "Read and explain: unsafe, rewrite, disagree, preview.",
    {"prefix": "a word part at the start", "un-": "not", "re-": "again"},
    [
        "Prefixes help you read and understand new words.",
        "One prefix unlocks hundreds of words.",
    ],
    "Read and explain: refill.",
    "refill: fill again",
    "If you said 'not fill', that's un-. Re- means again.",
    [
        ("'unkind' means", ["not kind", "kind again", "very kind"], 0),
        ("'reread' means", ["read again", "not read", "read before"], 0),
        ("Which prefix means before?", ["pre-", "dis-", "un-"], 0),
    ],
)

les(
    7,
    3,
    ["RF.2.3d", "RF.3.3a", "RF.3.3b"],
    "Suffixes -ful, -less, -ly, -er, -able",
    "A suffix at the end changes the meaning or the job of a word.",
    "Help, helpful, helpless: same base, different meaning.",
    [
        "A suffix is a word part at the end",
        "-ful means full of; -less means without",
        "-ly often means in that way: slowly",
        "-er can mean a person who (teacher); -able means can be (readable)",
    ],
    [
        "hopeful = full of hope; hopeless = without hope.",
        "quickly = in a quick way.",
        "painter = a person who paints; washable = can be washed.",
    ],
    "Suffix sort, then use four suffix words in your own sentences.",
    "Base word plus suffix gives the new meaning.",
    "Read and explain: careful, fearless, softly, singer.",
    {"suffix": "a word part at the end", "-ful": "full of", "-less": "without"},
    ["Suffixes change word meaning and use.", "Spotting them shrinks long words."],
    "Read and explain: thankful.",
    "thankful: full of thanks",
    "If you said 'without thanks', that's -less. -ful means full of.",
    [
        ("'painless' means", ["without pain", "full of pain", "pain again"], 0),
        ("A 'farmer' is", ["a person who farms", "a farm", "farming again"], 0),
        (
            "'loudly' tells",
            ["how something was done", "who did it", "when it happened"],
            0,
        ),
    ],
)

# Week 8: multisyllable, irregular, connected text
les(
    8,
    1,
    ["RF.3.3c"],
    "Reading long words",
    "Prefix, base, suffix; then split what's left.",
    "Uncomfortable looks scary. Let's take it apart.",
    [
        "Circle prefixes and suffixes first",
        "Find the vowels in what is left",
        "Split into syllables and read each part",
        "Put it back together and check it's a real word",
    ],
    [
        "un-com-fort-able = uncomfortable.",
        "re-fresh-ment = refreshment.",
        "in-vent-or = inventor.",
    ],
    "Read a list of 3- and 4-syllable words using the steps; time yourself on the second try.",
    "Peel off the parts, read the pieces, put it back.",
    "Read: disagreement, playfully, rebuilding, transportation.",
    {
        "multisyllable": "having many syllables",
        "word part": "a prefix, base or suffix",
        "check": "ask if it's a real word that fits",
    },
    ["Grade-level texts are full of long words.", "A step plan beats guessing."],
    "Read: unbelievable.",
    "un-be-liev-able: unbelievable",
    "If you guessed 'unbelieve', you dropped the suffix. Run your finger to the end: -able.",
    [
        (
            "First step with a long word?",
            ["Circle the prefix and suffix", "Guess from the first letter", "Skip it"],
            0,
        ),
        ("Split 'reporter'", ["re-port-er", "rep-or-ter", "repo-rter"], 0),
        ("Read: helplessly", ["help-less-ly", "help-ly", "helps"], 0),
    ],
)

les(
    8,
    2,
    ["RF.2.3e", "RF.2.3f", "RF.3.3d"],
    "Irregular words",
    "Learn the tricky part, read the rest by sound.",
    "Why is 'friend' not 'fryend'?",
    [
        "Irregular words have a part that breaks the usual pattern",
        "Most of the word still follows the rules",
        "Mark the tricky part and learn it by heart",
        "Common ones: friend, people, because, could, would, should",
    ],
    [
        "friend: the ie says short e.",
        "could, would, should: the oul says /oo/ as in book, and the l is silent.",
        "because: the au says /u/.",
    ],
    "Heart-word practice with eight new words, then find them in a passage.",
    "Most of the word is regular; learn the tricky part.",
    "Write and read: friend, people, because, would.",
    {
        "irregular word": "a word that breaks the usual pattern",
        "silent letter": "a letter you don't say",
        "heart word": "learned by heart",
    },
    [
        "The most common words are often irregular.",
        "Knowing them by sight keeps reading smooth.",
    ],
    "Read: people.",
    "people",
    "If you said 'pee-o-ple', the eo is the tricky part. It says long e: peo-ple.",
    [
        ("The tricky part of 'said' is", ["ai", "s", "d"], 0),
        ("Which letter is silent in 'could'?", ["l", "c", "d"], 0),
        ("Read: friend", ["friend", "fried", "fiend"], 0),
    ],
)

les(
    8,
    3,
    ["RF.2.4", "RF.3.4c", "RF.3.4a"],
    "Reading with accuracy and fixing mistakes",
    "Read, check that it makes sense, and fix it if it doesn't.",
    "Good readers make mistakes too. The trick is catching them.",
    [
        "Read the passage once carefully",
        "Ask: does that make sense? Does it look right?",
        "Go back and reread when it doesn't",
        "Read it again to sound smooth, like talking",
    ],
    [
        "You read 'The horse ran in the feld.' Feld isn't a word; look again: field.",
        "You read 'She went home' for 'She went to her home.' Point word by word.",
        "Second reading: smoother, with expression.",
    ],
    "Partner reading: read, partner marks misses, fix them, reread for smoothness.",
    "Check, fix, reread.",
    "Read a page to a grown-up twice. Did it sound smoother the second time?",
    {
        "accuracy": "reading words correctly",
        "self-correct": "fix your own mistake",
        "fluency": "reading smoothly with expression",
    },
    [
        "Self-correcting is what strong readers do.",
        "Accuracy and fluency hand you back to grade-level reading.",
    ],
    "You read 'The boy rode his bike to the shop' as 'The boy rode his bake to the shop.' What do you do?",
    "Stop, see that 'bake' doesn't make sense, look at the i_e and fix it: bike.",
    "If you'd keep going, remember: if it doesn't make sense, go back. A quick fix keeps the story clear.",
    [
        (
            "A word you read doesn't make sense. You should",
            ["go back and look again", "keep going", "close the book"],
            0,
        ),
        (
            "Why reread a passage?",
            ["To read more smoothly", "To read slower each time", "To skip words"],
            0,
        ),
        (
            "Reading smoothly with expression is called",
            ["fluency", "spelling", "rhyming"],
            0,
        ),
    ],
)
