#!/usr/bin/env python3
"""Builds curriculum/careers.json: the career and life-skill schools, their courses and the shared rules.

The course list matches the "Homoleen Career and Life-Skill Schools: Course Catalog" doc (Dec 13, 2026).
Credential facts marked checked=True were read on the issuer's own site on 2026-12-13; checked=False means
the course names the credential but its current rules were not confirmed. Run: python3 tools/careers/build-careers.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKED_ON = "2026-12-13"

RULES = {
    "mastery": 0.8,
    "retakeWithinDays": 14,
    "idleMinutes": 5,
    "bands": {
        "explorer": {"label": "Explorer", "minAge": 10, "maxAge": 13, "note": "A short taste of the career; no exam prep."},
        "teen": {"label": "Teen", "minAge": 14, "maxAge": 18, "note": "Full course with exam prep where an exam exists."},
        "adult": {"label": "Adult", "minAge": 19, "maxAge": None, "note": "Held in the adult refreshers wing of the GED building."},
    },
    "lessonTypes": {
        "learn": "Short reading, diagram or video.",
        "practice": "A minigame or simulation.",
        "live": "A coached session: the learner's camera feed beside a lifelike instructor labeled 'AI instructor' at all times. Camera use under 18 needs a parent's yes; uploads stay private.",
        "do": "A real-world task the learner photographs or films and uploads; counts toward hours after a parent, mentor or instructor signs off.",
        "check": "The unit quiz; 80% finishes the unit, one retake within 2 weeks, or test out at 80%.",
    },
    "safety": "Anything with fire, blades, heat, tools, animals or chemicals is simulated first; the real Do task needs an adult present.",
    "certificateNote": "Homoleen gives a certificate of completion and a study-hours transcript, never a license. Outside bodies decide what they accept.",
}

SCHOOLS = [
    ("aviation", "Aviation Academy", ["Control tower cab", "Radar room", "Briefing room", "Drone field"]),
    ("business", "Bank and Business District", ["Bank lobby with teller windows and vault", "Loan office", "Trading room", "Startup storefronts", "Pitch room", "Career office"]),
    ("tech", "Tech Center", ["PC repair bench", "Server room", "Art studio", "Gallery wall", "Photo studio", "Editing suite"]),
    ("health", "Health Sciences Campus", ["Patient rooms", "Clinic front desk", "Dental operatory", "X-ray room", "Chemistry lab"]),
    ("culinary", "Culinary Institute", ["Teaching kitchen with camera stations", "Restaurant dining room", "Pantry and walk-in"]),
    ("farm", "Farm and Animal Center", ["Crop fields and greenhouse", "Barn and pasture", "Vet clinic", "Training yard"]),
    ("trades", "Energy and Trades Yard", ["Solar roof", "Wind turbine with nacelle", "Build site", "Welding booths", "Auto garage", "Maker lab"]),
    ("language", "Language House", ["Conversation rooms", "Cafe", "Formal dining room"]),
    ("justice", "Justice Center", ["Law office", "Courtroom", "Forensics lab"]),
    ("family", "Family and Community Center", ["Model classroom", "Nursery", "Model home", "Workshop circle rooms", "Sewing studio", "Hotel front desk"]),
    ("library", "Study and Research Library", ["Stacks", "Study carrels", "Testing room"]),
]

E, T, A = "explorer", "teen", "adult"
FAA = "https://www.faa.gov/air-traffic-controller-qualifications"
P107 = "https://www.faa.gov/uas/commercial_operators"
SIE = "https://www.finra.org/registration-exams-ce/qualification-exams/securities-industry-essentials-exam/for-students"
NHA = "https://knowledge.nhanow.com/what-are-the-requirements-to-take-an-nha-exam"
CFP = "https://www.cfp.net/certification-process"
COMPTIA = "https://www.comptia.org/en-us/blog/comptia-a-has-two-exams-what-you-need-to-know/"
NNAAP = "https://ncsbn.org/729.htm"
DANB = "https://www.danb.org/exams/certification-roadmap"
SERVSAFE = "https://www.servsafe.com/ServSafe-Manager/FAQs/ServSafe-Manager-Food-Handler-Difference"
NAVTA = "https://navta.net/veterinary-assistants-program/"
CCPDT = "https://www.ccpdt.org/certification/dog-trainer-certification/"
NABCEP = "https://www.nabcep.org/certifications/associate-program/"
OSHA = "https://www.osha.gov/training/outreach/faq"
AWS = "https://www.aws.org/certification/CW_FAQs"
ASE = "https://www.aseeducationfoundation.org/schools/entry-level/"
REDCROSS = "https://www.redcross.org/take-a-class/babysitting/babysitting-child-care-training"
MHFA = "https://mentalhealthfirstaid.org/individuals/recertification/"
NALA = "https://nala.org/wp-content/uploads/2025/05/2025-Certification-FAQs.pdf"
PARAPRO = "https://parapro.ets.org/test-takers/test-overview.html"
CDA = "https://www.cdacouncil.org/faqs/"
ICF = "https://coachingfederation.org/credentialing/icf-credentials-overview/acc/"

def cred(name, notes, checked=False, source=None):
    c = {"name": name, "notes": notes, "checked": checked}
    if checked:
        c["checkedOn"] = CHECKED_ON
    if source:
        c["source"] = source
    return c

NONE = [cred("No standard exam", "Homoleen certificate and hours log.", True)]

# (title, school, bands, minAge, hours, units, interactive, credentials, hoursNote, handsOn, added)
COURSES = [
 ("Air Traffic Control", "aviation", [T, A], 14, 120,
  ["Airspace classes and charts", "Phonetic alphabet and radio phraseology", "Weather and METARs", "Aircraft performance and separation", "Tower: ground and local control", "Approach and radar vectors", "En route sector management", "Emergencies and irregular operations", "FAA hiring path and aptitude-test skills"],
  ["Tower cab game: clear planes for taxi, takeoff and landing on a growing airport", "Radar scope sim with rising traffic", "Radio drill: the AI instructor plays pilots and grades readbacks", "Timed memory and spatial games that mirror aptitude-test skills"],
  [cred("FAA air traffic controller hiring", "Under 31, US citizen, one year of work or a bachelor's degree, pre-employment tests including the ATSA, medical exam, security check, then the FAA Academy in Oklahoma City. The FAA does the hiring and training.", True, FAA)],
  "Shows aviation study for FAA applications and college aviation programs.", False, False),
 ("Drone Pilot", "aviation", [E, T, A], 10, 30,
  ["Drone parts and flight controls", "Airspace and where you may fly", "Weather", "Part 107 rules", "Flight planning and preflight checks", "Aerial photo and inspection jobs"],
  ["Drone flight sim over the campus with obstacle and inspection missions", "Airspace map puzzle", "Preflight checklist game"],
  [cred("FAA Part 107 Remote Pilot Certificate", "At least 16; pass the Unmanned Aircraft General (UAG) knowledge test at an FAA-approved testing center.", True, P107)],
  "Study record for the knowledge test, with a test-day checklist.", False, True),
 ("Banking from the Ground Up", "business", [E, T, A], 10, 60,
  ["What a bank is and how it makes money", "Opening a checking and savings account", "Deposits, withdrawals and balancing", "Debit, credit and credit scores", "Loans, interest and amortization", "Teller and universal banker duties", "Fraud, scams and identity theft", "How banks are regulated", "Investing basics and the securities industry"],
  ["Bank sim: open a first account at the Homoleen bank counter, then run a monthly budget with paychecks and bills", "Teller-window game: the cash drawer must balance at close", "Loan-officer game comparing applicants", "Scam-spotting game with fake texts and emails"],
  [cred("FINRA Securities Industry Essentials (SIE)", "18 or older, no firm sponsor needed, valid 4 years; does not by itself allow securities work.", True, SIE),
   cred("Entry-level bank teller certificates", "Offered by banking associations.")],
  "Study record for the SIE and for bank job applications.", False, False),
 ("Accounting and Bookkeeping", "business", [T, A], 14, 90,
  ["The accounting equation", "Debits and credits", "Journals and ledgers", "Bank reconciliation", "Payroll basics", "Accounts payable and receivable", "Financial statements", "Small-business taxes overview", "Bookkeeping software"],
  ["Shop-owner sim where each day's sales and bills post to a live ledger", "Reconciliation puzzle hunting the missing $40", "Month-end close race"],
  [cred("QuickBooks Certified User (Certiport)", ""), cred("AIPB Certified Bookkeeper", ""), cred("CLEP Financial Accounting", "College-credit option.")],
  "Study record; Do tasks are real budgets or a family business's books.", False, False),
 ("Excel and Office Skills", "business", [E, T, A], 10, 40,
  ["Workbook basics", "Formatting", "Formulas and functions", "Tables and sorting", "Charts", "Lookups (XLOOKUP)", "PivotTables", "Data checks", "Templates for budgets, grade books and inventories"],
  ["Speed challenges in a live spreadsheet", "Build-the-budget quests that feed the bank sim", "Bug hunt for broken formulas"],
  [cred("Microsoft Office Specialist: Excel (Certiport)", "")],
  "Study record plus a portfolio of built workbooks.", False, False),
 ("Medical Billing and Coding", "health", [T, A], 16, 100,
  ["The claim cycle", "Medical terminology", "Anatomy for coders", "ICD-10-CM", "CPT and HCPCS", "Insurance types", "Claim forms and denials", "Privacy (HIPAA)", "Patient billing and collections"],
  ["Clinic front-desk sim where patient visits turn into claims", "Coding match game", "Denied-claim detective game"],
  [cred("NHA Certified Billing and Coding Specialist (CBCS)", "High school diploma or equivalent plus a training program or one year of health-field work; provisional certification if the diploma comes within 18 months.", True, NHA),
   cred("AAPC CPC", ""), cred("AHIMA CCA", "")],
  "Shows training hours; whether NHA accepts Homoleen as the training program is unconfirmed.", False, False),
 ("Financial Advisor Pathway", "business", [T, A], 16, 80,
  ["Personal finance", "Budgeting and debt", "Saving, compounding and retirement", "Stocks, bonds and funds", "Risk and diversification", "Insurance", "Taxes", "Ethics and fiduciary duty", "Client conversations"],
  ["Market sim with a practice portfolio over simulated decades", "Client role-play: the AI instructor plays a family with goals"],
  [cred("FINRA SIE", "18 or older, no sponsor needed.", True, SIE),
   cred("CFP certification", "Bachelor's degree, CFP Board registered coursework, a 170-question exam, 6,000 hours of experience (or 4,000 apprenticeship hours) and an ethics review.", True, CFP)],
  "Study record for the SIE and for registered programs.", False, False),
 ("Business Building", "business", [E, T, A], 10, 60,
  ["Finding an idea", "Customers and market research", "Business plans", "Pricing and costs", "Legal setup and licenses", "Marketing and social media", "Sales", "Hiring", "Growth and funding"],
  ["Storefront tycoon game on a Homoleen street", "Pitch room: present on camera to an AI investor panel", "Real Do task selling a product or service"],
  [cred("Certiport Entrepreneurship and Small Business (ESB)", "")],
  "Study record plus the finished business plan.", False, False),
 ("Better Business Practices", "business", [T, A], 14, 30,
  ["Customer service", "Honest advertising", "Contracts and paperwork", "Record keeping", "Workplace safety basics", "Managing people fairly", "Online reviews and reputation", "Ethics"],
  ["Customer-complaint role-play with the AI instructor", "Choose-your-path ethics game"],
  NONE, "Homoleen certificate and hours log; pairs with ESB and ServSafe Manager.", False, False),
 ("Resume and Career Pursuit", "business", [T, A], 14, 25,
  ["Strengths and interests", "Career research", "Resumes", "Cover letters", "Job searching", "Interviews", "First-job skills", "Raises and promotions"],
  ["Resume builder that pulls in the learner's Homoleen certificates and hours", "Mock interviews on camera with AI interviewers for each career school"],
  [cred("ACT WorkKeys National Career Readiness Certificate", "")],
  "The transcript itself becomes a resume attachment.", False, False),
 ("IT Support", "tech", [E, T, A], 10, 120,
  ["Computer parts", "Operating systems", "Networking", "Mobile devices", "Printers and peripherals", "Security and malware", "Troubleshooting method", "Help-desk communication", "Cloud and virtualization"],
  ["Build-a-PC bench", "Help-desk ticket game with broken virtual machines", "Network cabling puzzle"],
  [cred("CompTIA A+", "Two exams, Core 1 and Core 2.", True, COMPTIA), cred("CompTIA Tech+", "For beginners.")],
  "Study record for CompTIA.", False, False),
 ("Coding and Web Building", "tech", [E, T, A], 10, 80,
  ["Logic and blocks", "HTML and CSS", "JavaScript", "Data", "Building a small game", "Publishing a site"],
  ["Coding puzzles that move objects in the Homoleen world", "Build a mini game for the arcade"],
  [cred("AP Computer Science Principles", "For teens; Homoleen certificate for everyone.")],
  "Study record plus the built game and site.", False, True),
 ("Animation and Drawing", "tech", [E, T, A], 10, 80,
  ["Drawing basics: line, shape, value", "Perspective", "Anatomy and gesture", "Color theory", "Character design", "Storyboarding", "2D animation principles", "Digital tools", "Portfolio"],
  ["Draw-along live session: the instructor watches the learner's paper or tablet on camera", "Flipbook animation maker", "Gallery wall in the Arts building showing learner work"],
  [cred("Adobe Certified Professional (Certiport)", ""), cred("AP Art and Design portfolio", "")],
  "Study record plus the portfolio.", False, False),
 ("Video and Photography", "tech", [E, T, A], 10, 70,
  ["Cameras and exposure", "Composition", "Lighting", "Portraits and products", "Video shooting", "Sound", "Editing", "Storytelling", "Drone footage", "Client work and rights"],
  ["Photo-walk minigame around the campus graded on composition", "Lighting studio sim", "Editing timeline game", "Real shoots uploaded for feedback"],
  [cred("Adobe Certified Professional", ""), cred("FAA Part 107 Remote Pilot Certificate", "For paid drone work; 16 or older.", True, P107)],
  "Study record plus the portfolio.", False, False),
 ("Medical Careers: Nurse Aide and Medical Assistant", "health", [E, T, A], 10, 100,
  ["The care team", "Infection control", "Vital signs", "Patient rights and privacy", "Body mechanics and safe transfers", "Daily care skills", "Nutrition", "Medical terminology", "Front-office tasks", "Emergencies"],
  ["Patient-room sim for vital signs and hand hygiene", "Skill check-offs on camera: the AI instructor watches practice on a family member or mannequin"],
  [cred("NNAAP nurse aide exam", "Given by Credentia for NCSBN after state-approved training.", True, NNAAP),
   cred("NHA medical assistant exams (CCMA, CMAA)", "Diploma plus training or a year of health-field work.", True, NHA)],
  "Study record; states approve nurse aide training, so the course points learners to a program for the clinical part. Explorer band covers body and first-aid basics only; full course from 16.", True, False),
 ("Dental Assisting", "health", [T, A], 16, 80,
  ["Tooth anatomy", "Dental instruments", "Infection control", "Radiation safety and X-rays", "Chairside assisting", "Patient care", "Office work"],
  ["Instrument tray setup game", "Chairside sim passing instruments on cue"],
  [cred("DANB Certified Dental Assistant", "Pass Radiation Health and Safety, Infection Control and General Chairside within 5 years. States set their own assistant rules.", True, DANB)],
  "Study record for DANB.", False, False),
 ("Dental Hygiene Pathway", "health", [T, A], 14, 50,
  ["Oral health science", "Periodontal disease", "Prevention and patient education", "Hygiene tools", "Career path and program applications"],
  ["Plaque-and-gum health sim", "Patient-teaching role-play"],
  [cred("Accredited dental hygiene program, national board exam and state license", "Prepares for applying to an accredited program; exact licensing steps not confirmed.")],
  "Prerequisite study record for program applications.", False, False),
 ("Chemistry Lab", "health", [E, T, A], 10, 120,
  ["Matter and measurement", "Atoms and the periodic table", "Bonding", "Reactions and stoichiometry", "Gases", "Solutions", "Acids and bases", "Energy", "Lab safety and technique"],
  ["Virtual lab bench with glassware and titrations", "Periodic-table builder game", "Safe home Do labs with an adult present"],
  [cred("AP Chemistry and CLEP Chemistry", "College credit. AP has no age limit; CLEP remote testing is 13 and up (checked in the K-12 work).", True)],
  "Lab notebook and study record. Explorer band is kitchen chemistry.", True, False),
 ("Chef School", "culinary", [E, T, A], 10, 120,
  ["Kitchen safety and sanitation", "Knife skills", "Stocks and sauces", "Eggs and breakfast", "Vegetables and grains", "Meat, poultry and fish", "Baking and pastry", "Plating", "World cuisines", "Menu planning"],
  ["Live kitchen sessions: the AI chef instructor watches the stove on camera, gives timing cues and checks knife grip", "Photo and video uploads of each dish for feedback", "Restaurant-line rush minigame"],
  [cred("ServSafe Food Handler", "A 40-question exam after an accredited course.", True, SERVSAFE), cred("ACF culinary certifications", "A later step.")],
  "Logs kitchen practice hours with dish photos. Explorer band uses no-knife recipes.", True, False),
 ("Food Service Management", "culinary", [T, A], 16, 70,
  ["Food safety management", "Menu costing", "Purchasing and inventory", "Staffing and scheduling", "Customer service", "Health inspections", "Profit and loss"],
  ["Restaurant manager sim with inspections, shortages and rush hours", "Inventory count game"],
  [cred("ServSafe Manager", "90 questions, ANAB accredited.", True, SERVSAFE), cred("ManageFirst", "")],
  "Study record for ServSafe Manager.", False, False),
 ("Agriculture", "farm", [E, T, A], 10, 80,
  ["Soil", "Seeds and plant growth", "Planting seasons", "Irrigation", "Pests and plant disease", "Crops and gardens", "Harvest and storage", "Farm business", "Sustainable practice"],
  ["Farm minigame in the style of the fishing game: plant, water, fight pests and harvest with real growing rules", "Soil-test lab", "Real garden Do task with weekly photos"],
  [cred("FFA and 4-H projects", "For youth."), cred("Certified Crop Adviser", "Later in a career.")],
  "Garden journal plus study record.", True, False),
 ("Animal Husbandry", "farm", [E, T, A], 10, 70,
  ["Livestock species", "Housing", "Feeding and nutrition", "Health and biosecurity", "Breeding", "Handling and welfare", "Record keeping", "Farm to market"],
  ["Barn sim caring for chickens, goats and cattle through the seasons", "Body-condition scoring game"],
  [cred("Beef Quality Assurance certification", ""), cred("FFA or 4-H livestock projects", "")],
  "Animal-care log plus study record.", True, False),
 ("Veterinary Assistant", "farm", [T, A], 16, 90,
  ["Animal anatomy", "Restraint and handling", "Exam room help", "Lab samples", "Medications and safety", "Surgery prep", "Client care", "Clinic records"],
  ["Vet clinic sim", "Pet health check-off on camera with the learner's own pet"],
  [cred("NAVTA Approved Veterinary Assistant (AVA)", "Open to graduates of NAVTA-approved programs; proctored exam; renewed every 2 years with 10 continuing-education hours.", True, NAVTA)],
  "Study record; the AVA needs an approved program, which Homoleen is not today.", True, False),
 ("Animal Training", "farm", [E, T, A], 10, 60,
  ["Learning theory", "Body language", "Positive reinforcement", "Marker training", "Basic obedience", "Problem behaviors", "Working with clients", "Safety"],
  ["Dog-training sim with clicker timing", "Live sessions: the AI instructor coaches the learner training their own dog on camera"],
  [cred("CCPDT Certified Professional Dog Trainer (CPDT-KA)", "18 or older, diploma or GED, 300 hours of dog training in 3 years, an attestation and a 200-question exam.", True, CCPDT)],
  "Helps track the 300 training hours, which must be real training of dogs.", True, False),
 ("Wind and Solar Technician", "trades", [E, T, A], 10, 120,
  ["Electricity basics", "Solar cells and modules", "Site surveys and sun paths", "System design", "Racking and installation", "Inverters and batteries", "Wind turbine parts", "Climbing and tower rescue concepts", "Maintenance", "The vocabulary of the trade"],
  ["Rooftop solar design game", "Turbine nacelle sim: diagnose faults", "Vocabulary race", "Wiring puzzle"],
  [cred("NABCEP PV Associate", "Through a NABCEP registered training provider course or 6 months of solar work.", True, NABCEP), cred("GWO Basic Safety Training", "For wind work.")],
  "Study record; NABCEP's education path needs a registered provider, which Homoleen is not today.", False, False),
 ("Construction", "trades", [E, T, A], 10, 100,
  ["Safety", "Tools", "Blueprints", "Measuring and math", "Framing", "Concrete", "Roofing", "Finish work", "Job-site communication"],
  ["Build-a-house sim from foundation to roof", "Blueprint reading puzzle", "Measuring game"],
  [cred("NCCER Core Curriculum", ""), cred("OSHA 10-hour Construction card", "OSHA says the card is not a certification; no minimum age.", True, OSHA)],
  "Study record.", True, False),
 ("Welding", "trades", [T, A], 16, 100,
  ["Welding safety", "Metals", "Blueprints and weld symbols", "Cutting", "SMAW (stick)", "GMAW (MIG)", "GTAW (TIG)", "Joint types and positions", "Inspection"],
  ["Welding sim scoring travel speed, angle and arc length", "Weld-symbol game", "Real welding only at a shop with a certified instructor"],
  [cred("AWS Certified Welder", "No prerequisites; a test weld at an AWS Accredited Test Facility, checked by a Certified Welding Inspector.", True, AWS)],
  "Study record and sim scores.", True, False),
 ("Mechanical: Auto Technician", "trades", [E, T, A], 10, 120,
  ["Shop safety", "Engines", "Brakes", "Suspension and steering", "Electrical", "Heating and air", "Drivetrain", "Diagnostics", "Maintenance and light repair"],
  ["Garage sim with diagnostic scan tools", "Engine teardown puzzle", "Do tasks like an oil-level check with an adult present"],
  [cred("ASE Entry-Level certification", "Taken through schools and training programs; full ASE certification also needs work experience.", True, ASE)],
  "Study record.", True, False),
 ("Engineering", "trades", [E, T, A], 10, 120,
  ["The design process", "Forces and structures", "Machines", "Electricity and circuits", "Materials", "CAD drawing", "Coding for machines", "Testing", "Capstone build"],
  ["Bridge-builder stress game", "Circuit sandbox", "CAD challenges", "Build-and-test Do projects"],
  [cred("AP Physics and AP Calculus", "College credit."), cred("FE exam", "Much later, after an engineering degree.")],
  "Project portfolio plus study record.", True, False),
 ("Safety and First Aid", "trades", [E, T, A], 10, 30,
  ["Hazard spotting", "Fire safety", "First aid", "CPR and AED", "Workplace safety rights", "Protective gear", "Emergency plans", "Mental health first aid"],
  ["Hazard-hunt game in every campus building", "CPR rhythm practice on camera with instructor feedback"],
  [cred("Red Cross First Aid and CPR/AED", "Good for 2 years.", True, REDCROSS),
   cred("OSHA 10-hour card", "Not a certification; no minimum age.", True, OSHA),
   cred("Mental Health First Aid", "Good for 3 years.", True, MHFA)],
  "Study record; the real cards come from those providers.", False, False),
 ("Electrical and HVAC Basics", "trades", [T, A], 14, 60,
  ["Electrical safety", "Circuits and code basics", "Wiring", "Heating and cooling cycles", "Refrigerants", "Troubleshooting"],
  ["House-wiring puzzle", "HVAC fault-finding sim"],
  [cred("EPA Section 608 refrigerant exam", ""), cred("Apprenticeship applications", "")],
  "Study record.", True, True),
 ("Sign Language (ASL)", "language", [E, T, A], 10, 120,
  ["Fingerspelling and numbers", "Everyday signs", "Grammar and facial expression", "Conversation", "Deaf culture and history", "Storytelling"],
  ["Live sessions: the AI instructor watches the learner's hands on camera and corrects handshape and movement", "Fingerspelling speed game"],
  [cred("ASL proficiency interviews", ""), cred("Seal of Biliteracy", "")],
  "Study record; about 120 hours per level.", False, False),
 ("Foreign Languages", "language", [E, T, A], 10, 150,
  ["Sounds", "Greetings", "Daily life", "Food and shopping", "Travel", "School and work", "Culture", "Reading and writing"],
  ["Conversation sessions: the AI instructor speaks back on camera", "Market and restaurant role-play in a Homoleen downtown shop"],
  [cred("AP Spanish and CLEP language exams", "College credit; in the K-12 plan.", True), cred("DELE, DELF and Seal of Biliteracy", "")],
  "Study record; Spanish first, then French and others; about 150 hours per level.", False, False),
 ("Etiquette", "language", [E, T, A], 10, 20,
  ["Greetings and introductions", "Table manners", "Phone and email", "Dress for the occasion", "Guests and hosting", "Workplace manners", "Thank-you notes"],
  ["Formal dinner place-setting game", "Dinner-party role-play with NPCs"],
  NONE, "Homoleen certificate and hours log.", False, False),
 ("Paralegal", "justice", [T, A], 16, 120,
  ["The legal system", "Ethics", "Legal research", "Legal writing", "Civil procedure", "Contracts", "Family law", "Criminal law", "Court documents"],
  ["Law-office sim drafting documents for AI clients", "Citation-hunt game", "Mock courtroom"],
  [cred("NALA Certified Paralegal (CP)", "A paralegal program; a bachelor's degree plus a year of paralegal work or 15 credits of paralegal courses; or a diploma plus 5 years of paralegal work and 20 hours of legal education. Knowledge exam plus skills exam.", True, NALA)],
  "Study record.", False, False),
 ("Criminal Justice", "justice", [T, A], 14, 80,
  ["The justice system", "Constitutional rights", "Policing", "Courts", "Corrections", "Criminology", "Forensics", "Report writing", "Ethics"],
  ["Crime-scene forensics game", "Report-writing exercise", "Mock trial"],
  [cred("State police academy entrance", "No single national exam; each state sets its academy rules.")],
  "Study record for academy and college applications.", False, False),
 ("Assistant Teacher", "family", [T, A], 16, 120,
  ["Child development", "Classroom routines", "Reading, writing and math support", "Positive behavior", "Inclusion and special needs", "Safety", "Family communication", "Observation and records"],
  ["Classroom sim with student NPCs", "Read-aloud practice session on camera"],
  [cred("ETS ParaPro Assessment", "90 questions on reading, writing, math and using them in class; about 2.5 hours at a test center or remote.", True, PARAPRO),
   cred("CDA credential", "Diploma (or a high school junior or senior in an early childhood program), 120 training hours from an approved organization, 480 hours with young children in 3 years, a 65-question exam and a verification visit.", True, CDA)],
  "Study record; CDA training hours count only from an organization with early childhood teacher-prep expertise.", False, False),
 ("Parenting for New Parents", "family", [T, A], 14, 30,
  ["Pregnancy and newborn care", "Feeding", "Sleep", "Safety and car seats", "Growth milestones", "Caring for yourself", "When to call the doctor"],
  ["Newborn-care sim", "Infant CPR practice on camera", "Safe-sleep room check game"],
  [cred("Red Cross Babysitting Basics and infant CPR", "Babysitting Basics online is for youth 11 and up.", True, REDCROSS)],
  "Study record. Teen band follows the babysitting track.", False, False),
 ("Parenting Skills for Experienced Parents", "family", [A], 19, 25,
  ["Discipline that teaches", "Communication", "Homework and school", "Screens", "Teens and independence", "Siblings", "Blended families"],
  ["Scenario role-play with AI child characters"],
  NONE, "Homoleen certificate and hours log.", False, False),
 ("Traditional Family Rearing and Homemaking", "family", [E, T, A], 10, 40,
  ["Household budgeting", "Meal planning and cooking", "Cleaning and home care", "Laundry and mending", "Family routines and chores", "Hospitality", "Responsibility and accountability", "Family traditions"],
  ["Home management sim with weekly chores and budgets", "Family chore-chart Do tasks"],
  NONE, "Homoleen certificate and hours log.", True, False),
 ("Marriage: Commitment and Mutual Respect", "family", [A], 19, 25,
  ["Shared values", "Communication", "Serving each other", "Dividing roles in the home", "Money as a couple", "Conflict and forgiveness", "Keeping commitment", "Spotting unhealthy patterns and where to get help"],
  ["Couple conversation guides", "Role-play with AI characters"],
  NONE, "Homoleen certificate and hours log. Traditional role division is the couple's own agreed choice.", False, False),
 ("Family Workshops", "family", [T, A], 14, 20,
  ["Family strengths", "Listening", "Boundaries", "Stress and change", "Grief", "Repairing after conflict"],
  ["Guided family activities and reflection"],
  [cred("Skills workshop, not therapy", "Each lesson lists the 988 crisis line and how to find a licensed family therapist.", True)],
  "Homoleen certificate and hours log.", False, False),
 ("Counseling Skills Workshops", "family", [T, A], 14, 25,
  ["Active listening", "Empathy", "Helping a friend in distress", "Boundaries and referral", "Self-care for helpers"],
  ["Listening role-play with AI characters, graded on reflective listening"],
  [cred("Mental Health First Aid", "Good for 3 years. This is a skills workshop, not counselor training or therapy.", True, MHFA)],
  "Homoleen certificate and hours log.", False, False),
 ("Life Coaching and Mentorship", "family", [A], 19, 60,
  ["Coaching versus advising", "Powerful questions", "Goal setting", "Accountability", "Ethics", "Mentoring youth", "Running sessions"],
  ["Coaching role-play on camera with AI clients", "Peer mentoring inside Homoleen"],
  [cred("ICF Associate Certified Coach (ACC)", "60 hours of coaching education, 100 coaching hours (75 paid), 10 hours of mentor coaching over 3 months, a performance evaluation and an exam.", True, ICF)],
  "Study record; ICF counts only education from programs it recognizes.", False, False),
 ("Sewing, Stitching and Crochet", "family", [E, T, A], 10, 40,
  ["Hand stitches", "Sewing machine basics", "Patterns and measuring", "Mending", "A first garment", "Crochet stitches", "Crochet projects"],
  ["Stitch-along live session: the instructor watches the learner's hands", "Project photo uploads"],
  NONE, "Homoleen certificate and project portfolio.", True, False),
 ("Babysitting and Child Safety", "family", [E, T], 11, 15,
  ["A babysitter's job", "Safety", "First aid", "Feeding and diapering", "Play", "Handling emergencies"],
  ["Babysitting sim with a family's house rules"],
  [cred("Red Cross Babysitting Basics or Babysitter's Training", "Online for 11 and up; in person for about 11 to 16.", True, REDCROSS)],
  "Study record.", False, True),
 ("Study and Research Skills", "library", [E, T, A], 10, 25,
  ["How memory works", "Note-taking", "Test strategies", "Time planning", "Finding sources", "Checking if a source is trustworthy", "Citing", "Writing a research paper"],
  ["Library quest hunting for sources", "Fact-check game", "Spaced-review deck that runs across all courses"],
  NONE, "Supports every AP and CLEP exam.", False, False),
 ("Test Prep Hub", "library", [T, A], 14, 20,
  ["Picking an exam and its rules", "Building a study plan", "Timed practice tests", "Test-day readiness"],
  ["Countdown planner", "Full timed mock exams for every exam named in the career courses"],
  NONE, "One place to schedule and track all outside exams.", False, True),
 ("Personal Finance for Everyone", "business", [E, T, A], 10, 20,
  ["Earning", "Budgeting", "Saving", "Credit", "Renting and buying", "Insurance"],
  ["Life-sim months tied to the Homoleen bank"],
  NONE, "Feeds Banking and Financial Advisor.", False, True),
 ("Hospitality and Customer Service", "family", [T, A], 14, 25,
  ["Greeting guests", "Problem solving", "The front desk", "Teamwork"],
  ["Hotel front-desk sim"],
  NONE, "Homoleen certificate and hours log.", False, True),
]

def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")

def unit_lessons(cid, i, title, interactive, hands_on):
    uid = f"{cid}-u{i}"
    practice = interactive[(i - 1) % len(interactive)]
    do_note = "Upload a photo or video; a parent, mentor or instructor signs off." + (" An adult must be present." if hands_on else "")
    return {
        "id": uid, "n": i, "title": title,
        "lessons": [
            {"id": f"{uid}-learn", "type": "learn", "title": f"Learn: {title}"},
            {"id": f"{uid}-practice", "type": "practice", "title": f"Practice: {title}", "activity": practice},
            {"id": f"{uid}-live", "type": "live", "title": f"Live session: {title}", "instructor": "AI instructor"},
            {"id": f"{uid}-do", "type": "do", "title": f"Do: {title}", "note": do_note, "adultPresent": hands_on},
            {"id": f"{uid}-check", "type": "check", "title": f"Check: {title}", "passAt": RULES["mastery"]},
        ],
    }

def build():
    schools = [{"id": s, "name": n, "rooms": r, "courses": []} for s, n, r in SCHOOLS]
    by_school = {s["id"]: s for s in schools}
    courses = []
    for n, (title, school, bands, min_age, hours, units, interactive, creds, hours_note, hands_on, added) in enumerate(COURSES, 1):
        cid = "career-" + slug(title)
        c = {
            "id": cid, "n": n, "title": title, "school": school, "bands": bands, "minAge": min_age,
            "hours": hours, "handsOn": hands_on, "added": added,
            "units": [unit_lessons(cid, i, u, interactive, hands_on) for i, u in enumerate(units, 1)],
            "interactive": interactive, "credentials": creds, "hoursNote": hours_note,
        }
        courses.append(c)
        by_school[school]["courses"].append(cid)
    out = {
        "note": "Career and life-skill schools for every age band. Each course names the real exam it prepares for; Homoleen gives a certificate and an hours transcript, never a license.",
        "version": 1, "checkedOn": CHECKED_ON, "rules": RULES, "schools": schools, "courses": courses,
    }
    path = ROOT / "curriculum" / "careers.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(courses)} courses in {len(schools)} schools, {sum(len(c['units']) for c in courses)} units -> {path.relative_to(ROOT)}")

if __name__ == "__main__":
    build()
