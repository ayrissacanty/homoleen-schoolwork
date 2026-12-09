# SS3. US history and civics readiness (grades 8-12). 8 weeks x 3 sessions = 24 lessons.
MODULE = {
    "id": "SS3",
    "subject": "history",
    "grades": "8-12",
    "band": 3,
    "weeks": 8,
    "sessionsPerWeek": 3,
    "minutes": 50,
    "weekPlan": [
        "First peoples, European colonization and the thirteen colonies",
        "Roots of revolution and the Declaration of Independence",
        "The Revolutionary War, the Articles of Confederation and the Constitutional Convention",
        "The Constitution: principles, the three branches and checks and balances",
        "The Bill of Rights, later amendments and citizens' rights and duties",
        "How a bill becomes law, elections and federalism",
        "A growing nation: expansion, reform and sectional conflict to 1860",
        "The Civil War and Reconstruction to 1877",
    ],
    "preCheck": [
        {
            "q": "The colony founded at Jamestown in 1607 was in",
            "c": ["Virginia", "Massachusetts", "Georgia"],
            "a": 0,
            "lesson": "gap-ss3-w1s2",
        },
        {
            "q": "The Declaration of Independence was adopted in",
            "c": ["1776", "1787", "1791"],
            "a": 0,
            "lesson": "gap-ss3-w2s3",
        },
        {
            "q": "The first US plan of government, which proved too weak, was the",
            "c": ["Articles of Confederation", "Bill of Rights", "Mayflower Compact"],
            "a": 0,
            "lesson": "gap-ss3-w3s2",
        },
        {
            "q": "Which branch makes federal laws?",
            "c": ["legislative", "executive", "judicial"],
            "a": 0,
            "lesson": "gap-ss3-w4s2",
        },
        {
            "q": "Freedom of speech is protected by the",
            "c": ["First Amendment", "Fifth Amendment", "Tenth Amendment"],
            "a": 0,
            "lesson": "gap-ss3-w5s1",
        },
        {
            "q": "A bill becomes law after both houses pass it and the president",
            "c": ["signs it", "reads it aloud", "takes it to court"],
            "a": 0,
            "lesson": "gap-ss3-w6s1",
        },
        {
            "q": "The Missouri Compromise and Kansas-Nebraska Act were mainly about",
            "c": ["the spread of slavery", "taxes on tea", "voting age"],
            "a": 0,
            "lesson": "gap-ss3-w7s3",
        },
        {
            "q": "The amendment that abolished slavery is the",
            "c": ["13th", "1st", "19th"],
            "a": 0,
            "lesson": "gap-ss3-w8s3",
        },
    ],
    "preCheckRule": "Give all eight items. A learner bound for US History reviews the weeks whose items they missed among 1-3 and 7-8; a learner bound for Government and Economics reviews missed weeks among 4-6. All right skips the module.",
    "checkpoint": {
        "when": "Quarter week 9 reteach window",
        "pass": 0.8,
        "items": [
            {
                "q": "The Columbian Exchange was",
                "c": [
                    "the transfer of plants, animals and diseases between hemispheres",
                    "a 1700s stock market",
                    "a peace treaty",
                ],
                "a": 0,
            },
            {
                "q": "The Mayflower Compact was an early example of",
                "c": ["self-government", "a royal law", "a tax"],
                "a": 0,
            },
            {
                "q": "The Stamp Act angered colonists because it",
                "c": [
                    "taxed them without representation in Parliament",
                    "banned newspapers",
                    "freed enslaved people",
                ],
                "a": 0,
            },
            {
                "q": "Natural rights in the Declaration include",
                "c": [
                    "life, liberty and the pursuit of happiness",
                    "free land and free food",
                    "the right to a king",
                ],
                "a": 0,
            },
            {
                "q": "The Great Compromise created",
                "c": [
                    "a two-house Congress",
                    "the Supreme Court",
                    "the Bill of Rights",
                ],
                "a": 0,
            },
            {
                "q": "Federalists supported",
                "c": [
                    "ratifying the Constitution",
                    "keeping the Articles",
                    "a monarchy",
                ],
                "a": 0,
            },
            {
                "q": "Separation of powers divides government into",
                "c": ["three branches", "fifty states", "two parties"],
                "a": 0,
            },
            {
                "q": "The Supreme Court declaring a law unconstitutional is",
                "c": ["judicial review", "a veto", "impeachment"],
                "a": 0,
            },
            {
                "q": "The power to tax and declare war belongs to",
                "c": ["Congress", "the Supreme Court", "governors"],
                "a": 0,
            },
            {
                "q": "The 19th Amendment",
                "c": [
                    "gave women the right to vote",
                    "ended slavery",
                    "lowered the voting age to 18",
                ],
                "a": 0,
            },
            {
                "q": "Federalism means power is shared between",
                "c": [
                    "national and state governments",
                    "the president and the courts",
                    "two political parties",
                ],
                "a": 0,
            },
            {
                "q": "The number of House seats a state gets depends on its",
                "c": ["population", "land area", "age"],
                "a": 0,
            },
            {
                "q": "Manifest Destiny was the belief that the US should",
                "c": [
                    "expand across the continent",
                    "stay east of the Appalachians",
                    "return to Britain",
                ],
                "a": 0,
            },
            {
                "q": "The Emancipation Proclamation (1863)",
                "c": [
                    "declared enslaved people in Confederate states free",
                    "ended the Civil War",
                    "gave women the vote",
                ],
                "a": 0,
            },
            {
                "q": "The 14th Amendment guarantees",
                "c": [
                    "citizenship and equal protection of the laws",
                    "freedom of religion",
                    "a two-term limit",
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
    ["D2.His.2.6-8", "D2.Geo.5.6-8"],
    "First peoples and first contact",
    "Americas before and after 1492.",
    "Millions of people lived in the Americas before Europeans arrived. What were their societies like?",
    [
        "Diverse Native nations with their own governments, trade and cultures",
        "Europeans arrived for trade, wealth, land and religion",
        "The Columbian Exchange moved crops, animals and diseases both ways",
        "Disease and conflict devastated Native populations",
    ],
    [
        "The Haudenosaunee (Iroquois) Confederacy had a shared council.",
        "Corn and potatoes went to Europe; horses and wheat came to the Americas.",
        "Smallpox killed huge numbers of Native people.",
    ],
    "Map the Columbian Exchange and compare two Native nations.",
    "Many nations, then a world-changing exchange.",
    "Find out which Native nations lived where you live now.",
    {
        "Columbian Exchange": "the transfer of goods, people and diseases between hemispheres",
        "confederacy": "a union of nations or states",
        "colonization": "settling and controlling another land",
    },
    [
        "US history starts long before 1607.",
        "The Exchange shaped what the whole world eats.",
    ],
    "Name one item that went from the Americas to Europe and one that came the other way.",
    "For example: corn to Europe; horses to the Americas",
    "If you named two items going the same direction, check which hemisphere each came from.",
    [
        (
            "Smallpox came to the Americas from",
            ["Europe", "the Americas", "nowhere"],
            0,
        ),
        (
            "The Haudenosaunee formed a",
            ["confederacy", "colony", "kingdom ruled by Spain"],
            0,
        ),
        (
            "The Columbian Exchange moved goods",
            ["both ways", "only to Europe", "only to the Americas"],
            0,
        ),
    ],
)

les(
    1,
    2,
    ["D2.His.1.6-8", "D2.Geo.7.6-8"],
    "The thirteen colonies",
    "Three regions, three economies.",
    "Why did New England, the Middle Colonies and the South develop so differently?",
    [
        "New England: rocky soil, fishing, shipbuilding, town meetings",
        "Middle: fertile farms, trade, religious variety",
        "Southern: plantations, cash crops, enslaved labour",
        "Geography and climate shaped each region",
    ],
    [
        "Jamestown, Virginia, 1607: first lasting English colony.",
        "Plymouth, 1620: Pilgrims and the Mayflower Compact.",
        "South Carolina rice and indigo relied on enslaved Africans' skill and labour.",
    ],
    "Build a regions chart: geography, economy, government, labour.",
    "Land and climate shaped the colonies.",
    "Write how South Carolina's Lowcountry geography shaped its colonial economy.",
    {
        "cash crop": "a crop grown to sell",
        "plantation": "a large farm worked by many labourers",
        "Mayflower Compact": "an early agreement for self-government",
    },
    [
        "Regional differences lead to later conflict.",
        "It's the start of every US history course.",
    ],
    "Why did plantations grow in the South but not New England?",
    "The South's warm climate and long growing season suited cash crops",
    "If you said New Englanders didn't want money, check the soil and climate.",
    [
        ("Jamestown was founded in", ["1607", "1776", "1492"], 0),
        (
            "New England's economy relied on",
            ["fishing and shipbuilding", "rice plantations", "cotton"],
            0,
        ),
        (
            "The Mayflower Compact showed",
            ["self-government", "royal control", "a trade law"],
            0,
        ),
    ],
)

les(
    1,
    3,
    ["D2.Civ.14.6-8", "D2.His.14.6-8"],
    "Colonial self-government and slavery",
    "Freedom for some, bondage for others.",
    "Colonists elected assemblies. Who was left out?",
    [
        "Colonial assemblies like the Virginia House of Burgesses (1619)",
        "Town meetings in New England",
        "Voting was limited to white male property owners",
        "Slavery grew through all colonies, especially the South",
    ],
    [
        "1619: first elected assembly and first recorded enslaved Africans in Virginia.",
        "Women, enslaved people and Native Americans could not vote.",
        "The Stono Rebellion in South Carolina, 1739.",
    ],
    "Analyze who could participate in colonial government.",
    "Self-government, but not for everyone.",
    "Research one act of resistance by enslaved people.",
    {
        "House of Burgesses": "Virginia's elected assembly",
        "town meeting": "local direct democracy",
        "enslaved": "held in slavery against one's will",
    },
    ["Both traditions shaped the nation.", "It sets up later struggles for rights."],
    "Name a group excluded from colonial voting.",
    "Women (or enslaved people, Native Americans, men without property)",
    "If you said all colonists could vote, voting was tied to sex, race and property.",
    [
        ("The House of Burgesses was in", ["Virginia", "Massachusetts", "New York"], 0),
        (
            "Colonial voters were mostly",
            ["white male property owners", "everyone over 18", "women"],
            0,
        ),
        ("The Stono Rebellion happened in", ["South Carolina", "Maine", "Ohio"], 0),
    ],
)

les(
    2,
    1,
    ["D2.His.14.6-8"],
    "After the French and Indian War",
    "Debt, taxes and tension.",
    "Britain won a war but went deep into debt. Who should pay?",
    [
        "French and Indian War (1754-1763) left Britain in debt",
        "Proclamation of 1763 limited western settlement",
        "New taxes: Sugar Act, Stamp Act, Townshend Acts",
        "'No taxation without representation'",
    ],
    [
        "Stamp Act 1765 taxed printed paper.",
        "Colonists boycotted British goods.",
        "Stamp Act repealed in 1766.",
    ],
    "Cause-and-effect chain from the war to the boycotts.",
    "War debt, new taxes, colonial anger.",
    "Explain 'no taxation without representation' in your own words.",
    {
        "boycott": "refusing to buy as protest",
        "repeal": "cancel a law",
        "Parliament": "Britain's lawmaking body",
    },
    ["It begins the road to revolution.", "Cause and effect in action."],
    "Why did Britain tax the colonies after 1763?",
    "To pay its war debt and the cost of protecting the colonies",
    "If you said to punish them, the first reason was debt.",
    [
        ("The Stamp Act taxed", ["printed paper", "tea only", "land"], 0),
        (
            "Colonists protested by",
            ["boycotting goods", "joining Parliament", "moving to France"],
            0,
        ),
        (
            "The Proclamation of 1763 limited",
            ["western settlement", "voting", "trade with Africa"],
            0,
        ),
    ],
)

les(
    2,
    2,
    ["D2.His.14.6-8", "D2.His.16.6-8"],
    "Toward revolution",
    "From protest to war.",
    "How did protests turn into shooting?",
    [
        "Boston Massacre, 1770",
        "Boston Tea Party, 1773",
        "Intolerable Acts punished Massachusetts, 1774",
        "Lexington and Concord, April 1775: fighting begins",
    ],
    [
        "Five colonists killed in the Boston Massacre.",
        "Tea dumped into Boston Harbor.",
        "First Continental Congress met in 1774.",
    ],
    "Build a timeline 1763-1775 and mark escalation points.",
    "Each step raised the stakes.",
    "Pick one event and write it from a British and a colonial view.",
    {
        "Intolerable Acts": "British laws punishing Boston",
        "Continental Congress": "meeting of colonial delegates",
        "militia": "citizen soldiers",
    },
    ["Escalation explains how wars start.", "It practises perspective and causation."],
    "Which came first: the Tea Party or Lexington and Concord?",
    "The Boston Tea Party (1773)",
    "If you said Lexington, that was 1775.",
    [
        ("The Boston Tea Party was in", ["1773", "1776", "1781"], 0),
        (
            "The first battles were at",
            ["Lexington and Concord", "Yorktown", "Gettysburg"],
            0,
        ),
        ("The Intolerable Acts targeted", ["Massachusetts", "Georgia", "Virginia"], 0),
    ],
)

les(
    2,
    3,
    ["D2.Civ.8.6-8", "D2.His.10.6-8"],
    "The Declaration of Independence",
    "Ideas that broke an empire.",
    "'All men are created equal.' What did that mean in 1776, and to whom?",
    [
        "Adopted July 4, 1776; written mainly by Thomas Jefferson",
        "Natural rights: life, liberty, pursuit of happiness",
        "Government gets power from the consent of the governed",
        "A list of grievances against King George III",
    ],
    [
        "Influenced by John Locke.",
        "Grievance: taxes without consent.",
        "Its ideals were later used by abolitionists and women's rights activists.",
    ],
    "Close-read the preamble and sort grievances by type.",
    "Rights come first; government serves the people.",
    "Explain one Declaration idea that matters today.",
    {
        "natural rights": "rights people have by being human",
        "consent of the governed": "government's power comes from the people",
        "grievance": "a complaint",
    },
    ["It's the founding statement of US ideals.", "It's tested in history and civics."],
    "According to the Declaration, where does government's power come from?",
    "The consent of the governed",
    "If you said the king or God alone, the Declaration says from the people.",
    [
        (
            "The main author was",
            ["Thomas Jefferson", "George Washington", "Abraham Lincoln"],
            0,
        ),
        ("Adopted on", ["July 4, 1776", "July 4, 1787", "January 1, 1800"], 0),
        ("It listed complaints against", ["King George III", "France", "Congress"], 0),
    ],
)

les(
    3,
    1,
    ["D2.His.1.6-8", "D2.His.14.6-8"],
    "Winning independence",
    "How the underdog won.",
    "How did a new nation beat the strongest empire on Earth?",
    [
        "Washington kept the Continental Army together",
        "Saratoga (1777) brought France in as an ally",
        "Help from Spain and the Netherlands",
        "Victory at Yorktown (1781); Treaty of Paris (1783)",
    ],
    [
        "Valley Forge winter 1777-1778.",
        "French navy trapped the British at Yorktown.",
        "Thousands of Black soldiers fought, many for promised freedom.",
    ],
    "Map major battles and explain why each mattered.",
    "Allies, persistence and home-field advantage.",
    "Research one person who served in the Revolution.",
    {
        "ally": "a partner in war",
        "Treaty of Paris": "1783 treaty ending the war",
        "Continental Army": "the colonies' army",
    },
    ["Independence created the nation.", "Turning points help explain outcomes."],
    "Why was Saratoga important?",
    "It convinced France to ally with the Americans",
    "If you said it ended the war, the war ended at Yorktown years later.",
    [
        (
            "The war ended with the",
            ["Treaty of Paris", "Declaration", "Constitution"],
            0,
        ),
        ("The last major battle was", ["Yorktown", "Saratoga", "Bunker Hill"], 0),
        ("A key ally was", ["France", "Britain", "Russia"], 0),
    ],
)

les(
    3,
    2,
    ["D2.Civ.4.6-8"],
    "The Articles of Confederation",
    "Too weak to work.",
    "The first US government couldn't tax or keep an army. What could go wrong?",
    [
        "Ratified 1781: a 'league of friendship' among states",
        "Congress could not tax, regulate trade or enforce laws",
        "No executive or national courts",
        "Shays' Rebellion (1786) showed the weakness",
    ],
    [
        "Congress begged states for money.",
        "States printed their own money.",
        "Northwest Ordinance (1787) was a success: rules for new states.",
    ],
    "List weaknesses and match each to a problem it caused.",
    "Strong states, weak center.",
    "Explain why Shays' Rebellion scared leaders.",
    {
        "Articles of Confederation": "first US plan of government",
        "Shays' Rebellion": "farmers' uprising in Massachusetts",
        "ordinance": "a law",
    },
    ["Its failures shaped the Constitution.", "It shows why balance matters."],
    "Name one power Congress lacked under the Articles.",
    "The power to tax (or to regulate trade, or enforce laws)",
    "If you said declare war, it could do that; it couldn't tax.",
    [
        (
            "Under the Articles, Congress could not",
            ["tax", "make treaties", "declare war"],
            0,
        ),
        (
            "Shays' Rebellion showed the government was",
            ["weak", "too strong", "perfect"],
            0,
        ),
        (
            "A success under the Articles was the",
            ["Northwest Ordinance", "Stamp Act", "Bill of Rights"],
            0,
        ),
    ],
)

les(
    3,
    3,
    ["D2.Civ.3.6-8", "D2.His.4.6-8"],
    "The Constitutional Convention",
    "Compromise in Philadelphia.",
    "Big states and small states wanted different things. How did they agree?",
    [
        "1787 convention in Philadelphia",
        "Great Compromise: House by population, Senate equal",
        "Three-Fifths Compromise counted enslaved people as 3/5 for representation",
        "Federalists vs Anti-Federalists debated ratification",
    ],
    [
        "Virginia Plan vs New Jersey Plan.",
        "The Federalist Papers argued for ratification.",
        "Anti-Federalists demanded a bill of rights.",
    ],
    "Role-play convention delegates and reach a compromise.",
    "Compromise built the Constitution, including painful ones.",
    "Explain why the Three-Fifths Compromise matters to US history.",
    {
        "Great Compromise": "two-house Congress plan",
        "ratify": "formally approve",
        "Federalist": "supporter of the Constitution",
    },
    [
        "Compromise is how the system was built.",
        "It explains the structure of Congress.",
    ],
    "How is the Senate different from the House in representation?",
    "Each state gets two senators; House seats depend on population",
    "If you said both depend on population, the Senate is equal per state.",
    [
        (
            "The Great Compromise created",
            ["a two-house Congress", "the presidency", "the courts"],
            0,
        ),
        ("Anti-Federalists wanted", ["a bill of rights", "a king", "no states"], 0),
        ("The convention met in", ["Philadelphia", "Boston", "Washington, D.C."], 0),
    ],
)

les(
    4,
    1,
    ["D2.Civ.8.6-8"],
    "Principles of the Constitution",
    "The big ideas.",
    "Six ideas hold the whole Constitution together.",
    [
        "Popular sovereignty: people hold power",
        "Limited government and rule of law",
        "Separation of powers and checks and balances",
        "Federalism and individual rights",
    ],
    [
        "'We the People' in the Preamble.",
        "No one is above the law.",
        "Power divided among branches and levels.",
    ],
    "Match Constitution clauses to principles.",
    "People rule, power is limited and divided.",
    "Find one principle at work in a news story.",
    {
        "popular sovereignty": "people hold the power",
        "rule of law": "everyone must follow the law",
        "limited government": "government has only the powers given to it",
    },
    ["These ideas explain how government works.", "Civics tests focus on them."],
    "Which principle is 'We the People'?",
    "Popular sovereignty",
    "If you said federalism, that's about national and state power.",
    [
        (
            "Rule of law means",
            [
                "no one is above the law",
                "the president makes all laws",
                "laws are optional",
            ],
            0,
        ),
        (
            "Power shared between national and state governments is",
            ["federalism", "judicial review", "popular sovereignty"],
            0,
        ),
        (
            "Limited government means",
            ["government has only given powers", "no government", "unlimited power"],
            0,
        ),
    ],
)

les(
    4,
    2,
    ["D2.Civ.1.6-8", "D2.Civ.5.9-12"],
    "The three branches",
    "Make, carry out, interpret.",
    "Who does what in the federal government?",
    [
        "Legislative (Article I): Congress makes laws",
        "Executive (Article II): the president enforces laws",
        "Judicial (Article III): courts interpret laws",
        "Each branch has its own powers",
    ],
    [
        "Congress: 100 senators, 435 representatives.",
        "President: commander in chief, signs treaties.",
        "Supreme Court: nine justices.",
    ],
    "Sort twenty powers into branches.",
    "Congress makes, president enforces, courts interpret.",
    "Name your two senators and your representative.",
    {
        "Congress": "the Senate and House of Representatives",
        "executive": "branch that carries out laws",
        "judicial": "branch that interprets laws",
    },
    ["You'll vote for people in two of the branches.", "It's core civics."],
    "Which branch declares war?",
    "Legislative (Congress)",
    "If you said the president, the president commands the military but Congress declares war.",
    [
        ("The Supreme Court has how many justices?", ["9", "12", "100"], 0),
        ("Laws are made by", ["Congress", "the president", "the courts"], 0),
        ("Article II describes", ["the executive", "the legislature", "the courts"], 0),
    ],
)

les(
    4,
    3,
    ["D2.Civ.5.9-12"],
    "Checks and balances",
    "No branch too powerful.",
    "Congress passes a law. Can anyone stop it?",
    [
        "The president can veto bills",
        "Congress can override a veto with two-thirds in each house",
        "Courts can strike down laws (judicial review)",
        "Senate confirms judges and appointees; Congress can impeach",
    ],
    [
        "Marbury v. Madison (1803) established judicial review.",
        "Senate confirmation of Supreme Court justices.",
        "Impeachment by the House, trial in the Senate.",
    ],
    "Map checks between all three branches on a diagram.",
    "Each branch can check the others.",
    "Find a recent example of one branch checking another.",
    {
        "veto": "the president rejecting a bill",
        "judicial review": "courts deciding if laws are constitutional",
        "impeachment": "charging an official with wrongdoing",
    },
    ["Checks protect against abuse of power.", "It's tested on every civics exam."],
    "How can Congress override a veto?",
    "With a two-thirds vote in both the House and Senate",
    "If you said a simple majority, overriding needs two-thirds in each house.",
    [
        (
            "Judicial review came from",
            ["Marbury v. Madison", "the Declaration", "the Articles"],
            0,
        ),
        ("Federal judges are confirmed by the", ["Senate", "House", "president"], 0),
        ("The House can", ["impeach", "veto", "appoint judges"], 0),
    ],
)

les(
    5,
    1,
    ["D2.Civ.10.6-8"],
    "The Bill of Rights",
    "The first ten amendments.",
    "What rights do you have that the government can't take away?",
    [
        "Ratified 1791 to protect individual rights",
        "1st: speech, religion, press, assembly, petition",
        "4th-8th: rights of the accused",
        "9th and 10th: other rights and powers kept by people and states",
    ],
    [
        "1st: you can criticize the government.",
        "4th: protection from unreasonable searches.",
        "5th: right to remain silent.",
    ],
    "Match scenarios to amendments.",
    "Rights limit government.",
    "Write which Bill of Rights freedom matters most to you and why.",
    {
        "amendment": "a change to the Constitution",
        "due process": "fair legal procedures",
        "Bill of Rights": "first ten amendments",
    },
    ["Knowing your rights protects you.", "It's central to civics."],
    "Which amendment protects freedom of religion?",
    "The First Amendment",
    "If you said the Second, that's about bearing arms.",
    [
        ("The Bill of Rights was ratified in", ["1791", "1776", "1865"], 0),
        (
            "Protection from unreasonable searches is in the",
            ["4th Amendment", "1st Amendment", "10th Amendment"],
            0,
        ),
        (
            "The 10th Amendment reserves powers to",
            ["states and people", "the president", "Congress only"],
            0,
        ),
    ],
)

les(
    5,
    2,
    ["D2.Civ.10.9-12"],
    "Later amendments",
    "Expanding rights.",
    "Who could vote in 1790? Who can vote now? What changed it?",
    [
        "13th (1865): abolished slavery",
        "14th (1868): citizenship and equal protection",
        "15th (1870): voting regardless of race",
        "19th (1920) women's suffrage; 26th (1971) voting age 18",
    ],
    [
        "14th Amendment used in Brown v. Board (1954).",
        "Voting Rights Act of 1965 enforced the 15th.",
        "The 26th came during the Vietnam War.",
    ],
    "Build a timeline of voting rights amendments.",
    "Amendments widened who is included.",
    "Interview someone about when they first voted.",
    {
        "suffrage": "the right to vote",
        "equal protection": "laws must treat people equally",
        "ratification": "formal approval",
    },
    ["The Constitution changes over time.", "It shows how rights expanded."],
    "Which amendment lowered the voting age to 18?",
    "The 26th",
    "If you said the 19th, that gave women the vote.",
    [
        (
            "Women's suffrage was the",
            ["19th Amendment", "13th Amendment", "26th Amendment"],
            0,
        ),
        (
            "Equal protection is in the",
            ["14th Amendment", "1st Amendment", "2nd Amendment"],
            0,
        ),
        (
            "The 15th Amendment addressed",
            ["voting regardless of race", "taxes", "prohibition"],
            0,
        ),
    ],
)

les(
    5,
    3,
    ["D2.Civ.2.9-12", "D2.Civ.10.9-12"],
    "Citizens' rights and responsibilities",
    "Duties that keep democracy working.",
    "What does a citizen owe the country, and what does the country owe a citizen?",
    [
        "Duties: obey laws, pay taxes, serve on juries",
        "Responsibilities: vote, stay informed, take part",
        "Becoming a citizen: birth or naturalization",
        "Civic participation keeps rights strong",
    ],
    [
        "Jury duty is required when called.",
        "Voting is a right and a responsibility.",
        "Naturalized citizens take an oath.",
    ],
    "Sort actions into duties and responsibilities; plan one civic action.",
    "Rights need active citizens.",
    "Find out how to register to vote in your state.",
    {
        "naturalization": "becoming a citizen",
        "jury duty": "serving on a jury",
        "civic": "relating to citizens",
    },
    ["Democracy depends on participation.", "It prepares you for adult citizenship."],
    "Is voting a legal duty or a responsibility in the US?",
    "A responsibility (it is not required by law)",
    "If you said a legal duty, US law doesn't require voting, though it's important.",
    [
        (
            "A legal duty of citizens is",
            ["serving on a jury when called", "joining a party", "attending rallies"],
            0,
        ),
        (
            "Becoming a citizen through a legal process is",
            ["naturalization", "ratification", "impeachment"],
            0,
        ),
        ("Staying informed is a", ["responsibility", "law", "tax"], 0),
    ],
)

les(
    6,
    1,
    ["D2.Civ.3.9-12", "D2.Civ.4.9-12"],
    "How a bill becomes law",
    "From idea to law.",
    "A student has an idea for a law. What path does it take?",
    [
        "A member of Congress introduces a bill",
        "Committees study and change it",
        "Both houses must pass the same version",
        "The president signs or vetoes; Congress can override",
    ],
    [
        "Bill introduced in the House, sent to committee.",
        "Conference committee settles differences.",
        "Pocket veto when Congress adjourns.",
    ],
    "Simulate a bill moving through a mock Congress.",
    "Introduce, committee, both houses, president.",
    "Track a real bill on congress.gov and note its stage.",
    {
        "bill": "a proposed law",
        "committee": "a small group that studies bills",
        "override": "overrule a veto",
    },
    ["It's how policy actually changes.", "A standard civics test question."],
    "After both houses pass a bill, what happens next?",
    "It goes to the president to sign or veto",
    "If you said it becomes law immediately, the president acts first.",
    [
        (
            "Bills are studied first in",
            ["committees", "the Supreme Court", "state legislatures"],
            0,
        ),
        (
            "Both houses must pass",
            ["the same version", "any version", "only a summary"],
            0,
        ),
        ("The president can", ["sign or veto", "rewrite", "ignore with no result"], 0),
    ],
)

les(
    6,
    2,
    ["D2.Civ.12.9-12"],
    "Elections and political parties",
    "How leaders are chosen.",
    "How does a president actually get elected?",
    [
        "Primaries choose party candidates",
        "Political parties organize ideas and candidates",
        "The Electoral College elects the president",
        "House every 2 years; Senate 6; president 4",
    ],
    [
        "270 electoral votes to win.",
        "Electors per state = House seats + 2 senators.",
        "Midterm elections in between presidential ones.",
    ],
    "Calculate electoral votes for sample states and map a mock election.",
    "Primaries, general, Electoral College.",
    "Find your state's number of electoral votes.",
    {
        "Electoral College": "the system that elects the president",
        "primary": "election to choose a party's candidate",
        "midterm": "election halfway through a president's term",
    },
    ["Knowing the system makes your vote count.", "It's core civics."],
    "How many electoral votes are needed to win?",
    "270",
    "If you said 538, that's the total; a majority is 270.",
    [
        ("Senators serve", ["6 years", "2 years", "4 years"], 0),
        ("Representatives serve", ["2 years", "6 years", "life"], 0),
        ("A state's electors equal its House seats plus", ["2", "1", "10"], 0),
    ],
)

les(
    6,
    3,
    ["D2.Civ.4.9-12", "D2.Civ.6.9-12"],
    "Federalism in practice",
    "Who does what: nation or state.",
    "Why can driving ages and school rules differ by state?",
    [
        "Delegated powers belong to the national government",
        "Reserved powers belong to states",
        "Concurrent powers are shared",
        "The Supremacy Clause: federal law wins in conflicts",
    ],
    [
        "Federal: print money, declare war.",
        "State: run schools, issue licences.",
        "Shared: tax, build roads.",
    ],
    "Sort powers into a federalism Venn diagram.",
    "Some national, some state, some both.",
    "List three state laws that differ from a neighbouring state.",
    {
        "delegated powers": "powers given to the national government",
        "reserved powers": "powers kept by states",
        "concurrent powers": "powers shared",
    },
    ["Federalism explains why states differ.", "It ties to the 10th Amendment."],
    "Is running public schools a delegated, reserved or concurrent power?",
    "Reserved (state)",
    "If you said delegated, education is mainly run by states.",
    [
        ("Printing money is", ["delegated", "reserved", "concurrent"], 0),
        ("Collecting taxes is", ["concurrent", "only state", "only national"], 0),
        (
            "In a conflict, federal law wins because of the",
            ["Supremacy Clause", "Bill of Rights", "Articles"],
            0,
        ),
    ],
)

les(
    7,
    1,
    ["D2.His.1.6-8", "D2.Geo.6.6-8"],
    "Expansion westward",
    "Land, promise and cost.",
    "The US doubled in size in 1803. How, and at whose expense?",
    [
        "Louisiana Purchase (1803) doubled the country",
        "Manifest Destiny drove expansion to the Pacific",
        "Indian Removal Act (1830) and the Trail of Tears",
        "Mexican-American War (1846-1848) added the Southwest",
    ],
    [
        "Lewis and Clark explored with help from Sacagawea.",
        "Cherokee forced from Georgia.",
        "Gold Rush 1849 brought thousands to California.",
    ],
    "Map territorial growth and note who lived on each land first.",
    "Growth for some, loss for others.",
    "Research the Native nation removed from your region.",
    {
        "Manifest Destiny": "belief the US should expand across the continent",
        "Louisiana Purchase": "1803 land purchase from France",
        "Indian Removal Act": "1830 law forcing Native nations west",
    },
    ["Expansion shaped the map and conflicts.", "Perspective matters for this period."],
    "From whom did the US buy the Louisiana Territory?",
    "France",
    "If you said Spain, Spain had given it back to France before 1803.",
    [
        (
            "The Trail of Tears forced the removal of",
            ["the Cherokee", "the British", "the Spanish"],
            0,
        ),
        ("The Mexican-American War added", ["the Southwest", "Florida", "Alaska"], 0),
        ("Manifest Destiny was a belief in", ["expansion", "isolation", "monarchy"], 0),
    ],
)

les(
    7,
    2,
    ["D2.His.3.6-8", "D2.Civ.14.6-8"],
    "Reform movements",
    "Changing society from within.",
    "In the 1830s-1850s, people organized to change slavery, women's rights and schools.",
    [
        "Abolitionism: ending slavery (Frederick Douglass, Harriet Tubman)",
        "Women's rights: Seneca Falls Convention (1848)",
        "Education reform: public schools (Horace Mann)",
        "Reformers used speeches, newspapers and petitions",
    ],
    [
        "Douglass's newspaper The North Star.",
        "Declaration of Sentiments echoed the Declaration of Independence.",
        "Underground Railroad helped people escape slavery.",
    ],
    "Profile a reformer and their methods.",
    "Ordinary people pushed for change.",
    "Compare a 1840s reform method with a modern one.",
    {
        "abolitionist": "a person working to end slavery",
        "Seneca Falls Convention": "1848 women's rights meeting",
        "Underground Railroad": "network helping enslaved people escape",
    },
    ["Reform shows civic action works.", "It connects to amendments later."],
    "Which 1848 event launched the women's rights movement?",
    "The Seneca Falls Convention",
    "If you said the 19th Amendment, that came in 1920.",
    [
        ("Frederick Douglass was an", ["abolitionist", "explorer", "president"], 0),
        (
            "Harriet Tubman is known for",
            [
                "the Underground Railroad",
                "the Louisiana Purchase",
                "the Bill of Rights",
            ],
            0,
        ),
        (
            "Horace Mann worked for",
            ["public education", "westward war", "a monarchy"],
            0,
        ),
    ],
)

les(
    7,
    3,
    ["D2.His.14.6-8"],
    "Sectional conflict",
    "A nation dividing.",
    "Every new state raised one question: slave or free?",
    [
        "Missouri Compromise (1820) drew a line",
        "Compromise of 1850 included a harsh Fugitive Slave Act",
        "Kansas-Nebraska Act (1854) led to violence",
        "Dred Scott decision (1857) and Lincoln's election (1860)",
    ],
    [
        "'Bleeding Kansas' fighting.",
        "Dred Scott: Court said Black Americans weren't citizens.",
        "South Carolina seceded first, December 1860.",
    ],
    "Timeline 1820-1861 with rising tension marked.",
    "Each compromise bought time, then failed.",
    "Explain why South Carolina seceded first.",
    {
        "sectionalism": "loyalty to a region over the nation",
        "secede": "formally leave",
        "popular sovereignty (1850s)": "letting settlers vote on slavery",
    },
    ["It explains the Civil War's causes.", "Causation practice."],
    "What did the Kansas-Nebraska Act let settlers decide?",
    "Whether their territory would allow slavery",
    "If you said where to build railroads, the main issue was slavery.",
    [
        ("The first state to secede was", ["South Carolina", "Virginia", "Texas"], 0),
        ("The Dred Scott decision was in", ["1857", "1776", "1865"], 0),
        ("Bleeding Kansas was violence over", ["slavery", "taxes", "religion"], 0),
    ],
)

les(
    8,
    1,
    ["D2.His.14.6-8", "D2.His.1.6-8"],
    "The Civil War",
    "Union versus Confederacy.",
    "How did each side expect to win, and what turned the war?",
    [
        "Fort Sumter (1861) began the war",
        "Union: more people, factories and railroads; Confederacy: defensive war and skilled officers",
        "Gettysburg and Vicksburg (1863) were turning points",
        "Lee surrendered at Appomattox (1865)",
    ],
    [
        "About 620,000 to 750,000 soldiers died.",
        "Black soldiers served in the Union army after 1863.",
        "Sherman's March to the Sea.",
    ],
    "Compare Union and Confederate advantages; map turning points.",
    "Resources and turning points decided it.",
    "Research one soldier's or civilian's experience.",
    {
        "Union": "the Northern states",
        "Confederacy": "the Southern states that seceded",
        "Appomattox": "where Lee surrendered",
    },
    ["The war decided the nation's future.", "It's central to US History."],
    "Name one Union advantage.",
    "More factories (or population, railroads)",
    "If you said better generals, the South had strong commanders; the North had more resources.",
    [
        ("The war began at", ["Fort Sumter", "Gettysburg", "Yorktown"], 0),
        (
            "A major 1863 turning point was",
            ["Gettysburg", "Fort Sumter", "Saratoga"],
            0,
        ),
        ("Lee surrendered at", ["Appomattox", "Boston", "Richmond Harbor"], 0),
    ],
)

les(
    8,
    2,
    ["D2.His.16.6-8", "D2.Civ.10.6-8"],
    "Emancipation",
    "From war to freedom.",
    "Did the Emancipation Proclamation free every enslaved person?",
    [
        "Issued January 1, 1863, by Lincoln",
        "Declared enslaved people in Confederate-held areas free",
        "Did not apply to loyal border states",
        "Made ending slavery a war aim; 13th Amendment (1865) finished it",
    ],
    [
        "Juneteenth: June 19, 1865, news reached Texas.",
        "Many enslaved people freed themselves by escaping to Union lines.",
        "The 13th Amendment applied everywhere.",
    ],
    "Close-read the Proclamation and compare with the 13th Amendment.",
    "A war measure, then a constitutional promise.",
    "Find out how Juneteenth is celebrated.",
    {
        "emancipation": "freeing from slavery",
        "border states": "slave states that stayed in the Union",
        "Juneteenth": "June 19, celebration of emancipation",
    },
    ["It's a turning point in American freedom.", "Precise reading prevents myths."],
    "Why didn't the Proclamation free enslaved people in Kentucky?",
    "Kentucky was a border state loyal to the Union, so it wasn't covered",
    "If you said Kentucky had no slavery, it did; the Proclamation only covered rebel areas.",
    [
        ("The Emancipation Proclamation was issued in", ["1863", "1776", "1870"], 0),
        (
            "Slavery was abolished everywhere by the",
            ["13th Amendment", "Proclamation alone", "Declaration"],
            0,
        ),
        (
            "Juneteenth marks",
            ["news of freedom reaching Texas", "Independence Day", "the war's start"],
            0,
        ),
    ],
)

les(
    8,
    3,
    ["D2.His.14.9-12", "D2.Civ.10.9-12"],
    "Reconstruction and handing back",
    "Rebuilding the nation, 1865-1877.",
    "The war ended. How would the country rejoin, and what would freedom mean?",
    [
        "13th, 14th and 15th Amendments",
        "Freedmen's Bureau built schools and helped families",
        "Black Americans voted and held office, including in South Carolina",
        "Reconstruction ended in 1877; Jim Crow laws and violence rolled back rights",
    ],
    [
        "Robert Smalls of Beaufort served in Congress.",
        "South Carolina's legislature had a Black majority for a time.",
        "Compromise of 1877 withdrew federal troops.",
    ],
    "Analyze gains and losses of Reconstruction in a two-column chart.",
    "Real gains, then a long setback.",
    "Research Robert Smalls's story.",
    {
        "Reconstruction": "rebuilding the South after the Civil War, 1865-1877",
        "Freedmen's Bureau": "federal agency helping freed people",
        "Jim Crow": "laws enforcing segregation",
    },
    [
        "It explains the long civil rights struggle.",
        "This hands you back ready for US History or Government.",
    ],
    "Name one Reconstruction amendment and what it did.",
    "For example: the 15th protected voting rights regardless of race",
    "If you named the 19th, that came in 1920.",
    [
        ("Reconstruction ended in", ["1877", "1865", "1900"], 0),
        (
            "The Freedmen's Bureau",
            ["helped formerly enslaved people", "ran the army", "collected taxes"],
            0,
        ),
        (
            "Robert Smalls was from",
            ["Beaufort, South Carolina", "Boston", "Chicago"],
            0,
        ),
    ],
)
