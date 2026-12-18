# ruff: noqa: C408, E501
"""Aviation Academy: Air Traffic Control and Drone Pilot."""

LIVE = {
    "career-air-traffic-control": "The AI instructor listens to your radio calls on camera during {unit} and corrects wording, order and readbacks one at a time.",
    "career-drone-pilot": "The AI instructor watches your sim screen and checklist on camera during {unit} and flags any rule you would break before you fly.",
}
A = "career-air-traffic-control"
D = "career-drone-pilot"
UNITS = {
    f"{A}-u1": dict(
        b="You can name the six classes of US airspace and find each one on a sectional chart.",
        p=[
            "Class A starts at 18,000 feet above sea level and every flight there is under instrument rules.",
            "Class B surrounds the busiest airports; a pilot needs a clearance from ATC to enter it.",
            "Class C surrounds busy airports with a tower and radar; pilots must talk to ATC on the radio before entering.",
            "Class D surrounds airports with a control tower, usually up to about 2,500 feet above the ground.",
            "Class E is all other controlled airspace, and Class G is uncontrolled airspace close to the ground.",
            "On a sectional chart, Class B is solid blue, Class C is solid magenta and Class D is dashed blue.",
        ],
        e=[
            "A pilot leaving a small field near a big city sees solid blue rings on the chart: that is Class B, so they must hear 'cleared into the Class B' before entering.",
            "A pilot flying at 19,000 feet is in Class A, so they must be on an instrument flight plan with ATC no matter how clear the sky is.",
        ],
        g={
            "sectional chart": "A map pilots use that shows airspace, airports and landmarks.",
            "controlled airspace": "Airspace where ATC gives services to flights (Classes A, B, C, D and E).",
            "MSL": "Mean sea level: altitude measured from sea level.",
            "AGL": "Above ground level: height measured from the ground below.",
        },
        w=[
            "Each class tells pilots what they need before entering, so traffic stays organized.",
            "Reading the chart correctly keeps pilots out of airspace they are not cleared for.",
        ],
        q=[
            (
                "Which airspace class needs an ATC clearance to enter?",
                ["Class B", "Class G", "Class E", "Class D"],
            ),
            (
                "Where does Class A airspace begin?",
                ["18,000 feet MSL", "1,200 feet AGL", "10,000 feet MSL", "The surface"],
            ),
            (
                "How is Class C shown on a sectional chart?",
                [
                    "Solid magenta lines",
                    "Dashed blue lines",
                    "Solid blue lines",
                    "Green shading",
                ],
            ),
            (
                "What kind of airspace is Class G?",
                [
                    "Uncontrolled airspace",
                    "Airspace above 18,000 feet",
                    "Airspace around big airports",
                    "Military-only airspace",
                ],
            ),
        ],
        d=(
            "Print or open a free FAA sectional chart of your area and mark one example each of Class B, C, D and E. Photograph your marked chart.",
            40,
        ),
        h="Find the nearest Class C or Class D airport to your home on a chart and write its airspace class, tower frequency and field elevation.",
    ),
    f"{A}-u2": dict(
        b="You can say the phonetic alphabet and give a correct radio readback.",
        p=[
            "Pilots and controllers spell with the phonetic alphabet: Alpha, Bravo, Charlie, Delta and on through Zulu.",
            "Numbers are said digit by digit, and 9 is said 'niner' so it is not confused with other words.",
            "A call starts with who you are calling, then who you are, then the message.",
            "A readback repeats the key parts of a clearance, such as runway, altitude and heading, so mistakes are caught.",
            "'Roger' means message received; 'wilco' means I will comply; 'unable' means I cannot do it.",
        ],
        e=[
            "Tail number N123AB is said 'November one two three Alpha Bravo'.",
            "Controller: 'Cessna three Alpha Bravo, climb and maintain five thousand.' Pilot readback: 'Climb and maintain five thousand, Cessna three Alpha Bravo.'",
        ],
        g={
            "phonetic alphabet": "A set of code words for letters, like Alpha for A.",
            "readback": "Repeating an instruction back to confirm it was heard right.",
            "call sign": "The name or number that identifies an aircraft or facility on the radio.",
            "wilco": "Radio word meaning 'I will comply'.",
        },
        w=[
            "Radios crackle and voices blur, so clear standard words prevent dangerous mix-ups.",
            "A readback is the controller's last chance to catch a wrong altitude or runway.",
        ],
        q=[
            (
                "How is the letter Q said in the phonetic alphabet?",
                ["Quebec", "Queen", "Quick", "Quiet"],
            ),
            (
                "What does 'wilco' mean?",
                ["I will comply", "Say again", "I cannot comply", "Stand by"],
            ),
            (
                "Why do pilots read back clearances?",
                [
                    "So mistakes are caught right away",
                    "To fill radio silence",
                    "It is optional politeness",
                    "To test the radio volume",
                ],
            ),
            (
                "How is the number 9 said on the radio?",
                ["Niner", "Nine-ah", "Nein", "Nyne"],
            ),
        ],
        d=(
            "Record yourself saying your full name and home street in the phonetic alphabet, then a readback of a practice clearance from the lesson. Upload the video.",
            20,
        ),
        h="Spell five words from your day in the phonetic alphabet without looking, then check yourself.",
    ),
    f"{A}-u3": dict(
        b="You can decode a METAR and say whether conditions are VFR or IFR.",
        p=[
            "A METAR is a routine weather report from an airport, usually issued every hour.",
            "It lists the station, time in UTC (Zulu), wind, visibility, clouds, temperature, dew point and altimeter setting.",
            "Wind is written as direction (where it comes from) and speed in knots, like 24010KT.",
            "Visibility is in statute miles (SM) and cloud layers use FEW, SCT, BKN and OVC with heights in hundreds of feet.",
            "A ceiling is the lowest broken (BKN) or overcast (OVC) layer; VFR means a ceiling of at least 3,000 feet and visibility of at least 5 miles.",
        ],
        e=[
            "METAR KCAE 171756Z 24010KT 10SM FEW040 BKN250 18/06 A3002: Columbia, SC, the 17th at 1756 Zulu, wind from 240 at 10 knots, 10 miles visibility, few clouds at 4,000 feet, broken at 25,000, temperature 18 C, dew point 6 C, altimeter 30.02.",
            "OVC008 with 2SM visibility means the ceiling is 800 feet and visibility 2 miles, which is IFR.",
        ],
        g={
            "METAR": "A routine aviation weather report for an airport.",
            "ceiling": "The height of the lowest broken or overcast cloud layer.",
            "altimeter setting": "The pressure value pilots set so their altimeter reads the right altitude.",
            "Zulu time": "Coordinated Universal Time (UTC), used in all aviation reports.",
        },
        w=[
            "Controllers give pilots the altimeter setting and wind because landings depend on them.",
            "Knowing VFR from IFR tells a controller which rules each flight is flying under.",
        ],
        q=[
            (
                "In 24010KT, what does 240 mean?",
                [
                    "The wind is from 240 degrees",
                    "The wind is 240 knots",
                    "Visibility is 240 feet",
                    "The temperature is 24 C",
                ],
            ),
            ("Which cloud code creates a ceiling?", ["BKN", "FEW", "SCT", "SKC"]),
            (
                "What time zone do METARs use?",
                ["UTC (Zulu)", "Local time", "Eastern time", "Pacific time"],
            ),
            (
                "A ceiling of 800 feet with 2 miles visibility is",
                ["IFR", "VFR", "Clear and calm", "Class G"],
            ),
        ],
        d=(
            "Look up today's METAR for an airport near you on the National Weather Service aviation weather site and write out its full decoding. Photograph your page.",
            25,
        ),
        h="Decode two METARs from different airports and say which one is better weather for a small plane.",
    ),
    f"{A}-u4": dict(
        b="You can explain how controllers keep aircraft apart by distance and altitude.",
        p=[
            "Separation is the minimum space controllers keep between aircraft, either sideways (lateral) or up and down (vertical).",
            "En route radar separation is usually 5 nautical miles; near terminals within 40 miles of the radar it is often 3 miles.",
            "Vertical separation is usually 1,000 feet between aircraft at most altitudes.",
            "Big aircraft leave wake turbulence, so lighter planes behind them need extra spacing.",
            "Faster and slower aircraft need different spacing because the gap between them shrinks or grows.",
        ],
        e=[
            "Two jets on the same route at 34,000 and 35,000 feet have 1,000 feet of vertical separation, so they may pass.",
            "A small Cessna landing behind a heavy airliner gets extra miles of spacing so it does not fly into the airliner's wake.",
        ],
        g={
            "separation": "The minimum required distance between aircraft.",
            "nautical mile": "A mile used at sea and in the air, about 1.15 statute miles.",
            "wake turbulence": "Swirling air behind an aircraft's wings that can upset planes following it.",
            "lateral": "Side to side, across the ground.",
        },
        w=[
            "Separation standards exist because two aircraft cannot safely share the same space.",
            "Wake spacing protects smaller planes from being rolled by stronger swirling air.",
        ],
        q=[
            (
                "What is usual vertical separation between aircraft at most altitudes?",
                ["1,000 feet", "100 feet", "5,000 feet", "50 feet"],
            ),
            (
                "Why does a small plane get extra spacing behind a heavy jet?",
                ["Wake turbulence", "Radio noise", "Fuel smell", "Noise rules"],
            ),
            (
                "Typical en route radar lateral separation is",
                [
                    "5 nautical miles",
                    "1 nautical mile",
                    "50 nautical miles",
                    "Half a mile",
                ],
            ),
            (
                "If a fast jet follows a slow plane on the same path, the gap",
                [
                    "Shrinks over time",
                    "Stays the same",
                    "Always grows",
                    "Does not matter",
                ],
            ),
        ],
        d=(
            "On graph paper, draw two aircraft tracks that cross. Mark where 5-mile separation would be lost and how you would fix it with an altitude change. Photograph it.",
            30,
        ),
        h="Explain in three sentences why an airport might space arrivals farther apart on a windy day.",
    ),
    f"{A}-u5": dict(
        b="You can tell what ground control and local control each handle and give a basic tower clearance.",
        p=[
            "Ground control handles aircraft and vehicles on taxiways; local control (the 'tower' position) handles runways and the air close by.",
            "A pilot must hear 'cleared for takeoff' or 'cleared to land' from local control before using the runway.",
            "'Hold short' means stop before the runway line; pilots must read back hold-short instructions.",
            "'Line up and wait' means enter the runway and wait for takeoff clearance.",
            "Runways are numbered by their magnetic heading divided by 10, so a runway pointing 110 degrees is Runway 11.",
        ],
        e=[
            "Ground: 'Cessna three Alpha Bravo, Runway one one, taxi via Alpha, hold short of Runway one one.' Pilot reads back the runway, route and hold-short.",
            "Tower: 'Cessna three Alpha Bravo, Runway one one, cleared for takeoff.' The pilot reads back and departs.",
        ],
        g={
            "ground control": "The tower position that directs taxiing aircraft and vehicles.",
            "local control": "The tower position that clears aircraft to take off and land.",
            "hold short": "Stop before reaching a runway.",
            "runway incursion": "Something on a runway that should not be there.",
        },
        w=[
            "Splitting ground and local control keeps one controller from watching too much at once.",
            "Hold-short readbacks prevent runway incursions, which are among the most dangerous mistakes.",
        ],
        q=[
            (
                "Who clears an aircraft for takeoff?",
                [
                    "Local control",
                    "Ground control",
                    "Clearance delivery",
                    "The airline",
                ],
            ),
            ("A runway pointing 270 degrees is numbered", ["27", "270", "7", "2"]),
            (
                "What must a pilot do after 'hold short of Runway 11'?",
                [
                    "Stop before the runway and read it back",
                    "Cross the runway quickly",
                    "Take off",
                    "Turn off the radio",
                ],
            ),
            (
                "'Line up and wait' means",
                [
                    "Enter the runway and wait for takeoff clearance",
                    "You are cleared to take off",
                    "Hold at the gate",
                    "Taxi back",
                ],
            ),
        ],
        d=(
            "In the tower game, run five departures and five arrivals with no runway conflicts. Record your screen and your radio calls and upload it.",
            45,
        ),
        h="Draw a simple airport with one runway and two taxiways, and write the ground and tower calls for one plane from the ramp to takeoff.",
    ),
    f"{A}-u6": dict(
        b="You can give radar vectors and an approach clearance in the right order.",
        p=[
            "Approach controllers at a TRACON handle planes climbing out of and descending into busy airports.",
            "A radar vector is a heading the controller assigns, such as 'turn left heading two seven zero'.",
            "Controllers combine headings, altitudes and speeds to line arrivals up for the runway.",
            "An approach clearance, such as 'cleared ILS Runway one one approach', lets a pilot fly a published approach to the runway.",
            "Controllers hand arrivals to the tower near the final approach course.",
        ],
        e=[
            "'Delta two twenty, turn right heading zero niner zero, descend and maintain four thousand.' The pilot reads back heading and altitude.",
            "An arrival is turned onto a heading that crosses the final approach course, then told 'maintain three thousand until established, cleared ILS Runway one one approach'.",
        ],
        g={
            "TRACON": "Terminal radar approach control: the facility that handles arrivals and departures near busy airports.",
            "vector": "A heading assigned by a controller.",
            "ILS": "Instrument landing system: radio beams that guide a plane to the runway.",
            "final approach course": "The straight path lined up with the runway.",
        },
        w=[
            "Vectors let controllers build a smooth line of arrivals instead of a crowd.",
            "Giving altitude with the approach clearance keeps planes safe until they are on the guided path.",
        ],
        q=[
            (
                "What is a radar vector?",
                [
                    "A heading assigned by ATC",
                    "A weather report",
                    "A type of runway",
                    "A fuel reading",
                ],
            ),
            (
                "Who usually handles arrivals 20 miles from a busy airport?",
                [
                    "Approach control at a TRACON",
                    "Ground control",
                    "The airline dispatcher",
                    "The pilot alone",
                ],
            ),
            (
                "What does ILS stand for?",
                [
                    "Instrument landing system",
                    "Internal lighting switch",
                    "Inbound line sequence",
                    "Instant landing signal",
                ],
            ),
            (
                "Arrivals are handed to the tower",
                [
                    "Near the final approach course",
                    "At the gate",
                    "Before takeoff",
                    "At cruising altitude",
                ],
            ),
        ],
        d=(
            "In the radar sim, sequence eight arrivals onto final with no separation loss. Screen-record your session with your spoken calls.",
            45,
        ),
        h="Write the vector and altitude calls you would give to turn a plane from heading 360 onto a final approach heading of 110.",
    ),
    f"{A}-u7": dict(
        b="You can explain how en route centers manage sectors and hand flights between them.",
        p=[
            "Air route traffic control centers (ARTCCs) handle aircraft between airports, mostly at higher altitudes.",
            "Each center's airspace is split into sectors, each worked by a controller team.",
            "A handoff passes radar control of a flight from one sector or facility to the next.",
            "Flight progress strips, paper or electronic, track each flight's route, altitude and times.",
            "IFR cruising altitudes follow direction: eastbound flights use odd thousands and westbound use even thousands, below 41,000 feet.",
        ],
        e=[
            "A jet from Atlanta to Dallas climbs out with approach, is handed to Atlanta Center, then to Memphis Center, then to Fort Worth Center before descent.",
            "A westbound IFR flight on a 270-degree course cruises at 36,000 feet, an even thousand.",
        ],
        g={
            "ARTCC": "Air route traffic control center, which handles flights between airports.",
            "sector": "A slice of a center's airspace worked by one controller team.",
            "handoff": "Passing control of a flight to the next controller.",
            "flight strip": "A record of a flight's route, altitude and times.",
        },
        w=[
            "Sectors keep each controller's workload small enough to stay safe.",
            "Direction-based altitudes keep opposite-direction traffic 1,000 feet apart by design.",
        ],
        q=[
            (
                "Which facility handles flights at cruising altitude between cities?",
                [
                    "An ARTCC (center)",
                    "A control tower",
                    "Ground control",
                    "Flight school",
                ],
            ),
            (
                "A westbound IFR flight cruises at",
                [
                    "An even thousand, like 36,000",
                    "An odd thousand, like 35,000",
                    "Any altitude",
                    "Only 10,000 feet",
                ],
            ),
            (
                "What is a handoff?",
                [
                    "Passing control to the next controller",
                    "Shaking hands with the pilot",
                    "Landing clearance",
                    "A weather update",
                ],
            ),
            (
                "Why is a center split into sectors?",
                [
                    "To keep each controller's workload manageable",
                    "To save radio batteries",
                    "For billing",
                    "To separate airlines",
                ],
            ),
        ],
        d=(
            "Make paper flight strips for four flights crossing your sector and run them through the sim in order. Photograph your strip board.",
            35,
        ),
        h="Pick a real flight route between two US cities and list the centers it would likely pass through, using an online map of ARTCC boundaries.",
    ),
    f"{A}-u8": dict(
        b="You can respond to an emergency call with the right priorities.",
        p=[
            "'Mayday' signals distress (grave danger); 'pan-pan' signals urgency without immediate danger.",
            "Transponder code 7700 means emergency, 7600 means lost radio, and 7500 means unlawful interference.",
            "An aircraft in an emergency gets priority over other traffic.",
            "Controllers ask for souls on board, fuel remaining and the nature of the problem, and keep extra questions short.",
            "Controllers alert airport rescue and firefighting and clear a path to the nearest suitable runway.",
        ],
        e=[
            "'Mayday, mayday, mayday, Cessna three Alpha Bravo, engine failure, ten miles south.' The controller replies, gives the nearest airport's heading and distance, and clears other traffic away.",
            "A plane squawks 7600 and stops answering: the controller expects it to follow its last clearance and keeps airspace clear along that route.",
        ],
        g={
            "mayday": "Radio word for distress, said three times.",
            "pan-pan": "Radio word for urgency, said three times.",
            "squawk": "The four-digit code a transponder sends to radar.",
            "souls on board": "The number of people on the aircraft.",
        },
        w=[
            "Standard codes let controllers see a problem on radar even before a word is spoken.",
            "Short questions keep the pilot's hands and attention on flying.",
        ],
        q=[
            (
                "Which transponder code means emergency?",
                ["7700", "7600", "1200", "7500"],
            ),
            (
                "'Pan-pan' means",
                [
                    "Urgency, not immediate danger",
                    "Grave and immediate danger",
                    "Radio check",
                    "Cleared to land",
                ],
            ),
            (
                "What does 7600 mean?",
                ["Lost radio communication", "Emergency", "Hijack", "VFR flight"],
            ),
            (
                "Which question is most useful first in an emergency?",
                [
                    "Souls on board and fuel remaining",
                    "What airline do you fly for",
                    "Your home address",
                    "When you were born",
                ],
            ),
        ],
        d=(
            "Run the emergency scenario in the tower sim and record your calls. Then write three sentences on what you would do differently.",
            30,
        ),
        h="Make a pocket card listing the three special transponder codes and the first three questions you would ask in an emergency.",
    ),
    f"{A}-u9": dict(
        b="You can describe the FAA hiring path and practice the skills its aptitude tests measure.",
        p=[
            "The FAA requires air traffic controller applicants to be US citizens and under 31 years old when hired, with some exceptions for prior experience.",
            "Applicants need one year of progressively responsible work experience, a bachelor's degree, or a mix of both.",
            "Applicants take FAA pre-employment tests, including the Air Traffic Skills Assessment (ATSA).",
            "New hires train for several months at the FAA Academy in Oklahoma City, and they are paid while they train.",
            "Applicants must also pass a medical exam, a security check and speak English clearly over the radio.",
        ],
        e=[
            "A 22-year-old with a year of full-time work applies when the FAA opens a hiring window, takes the ATSA, then the medical and security steps before the Academy.",
            "A spatial drill: two planes move on a grid at different speeds, and you predict whether they will come within 5 miles. Practicing these builds the same skill the tests measure.",
        ],
        g={
            "ATSA": "Air Traffic Skills Assessment, an FAA aptitude test for controller applicants.",
            "FAA Academy": "The FAA's training center in Oklahoma City.",
            "spatial reasoning": "Picturing how objects move and relate in space.",
            "hiring window": "The period when the FAA accepts controller applications.",
        },
        w=[
            "Knowing the rules early lets a learner plan school and work before the age cutoff.",
            "Aptitude practice builds memory and quick judgment that controllers use every shift.",
        ],
        q=[
            (
                "What is the FAA's usual age limit for new controller hires without experience?",
                ["Under 31", "Under 21", "Under 50", "No limit"],
            ),
            (
                "Where is the FAA Academy?",
                ["Oklahoma City", "Washington, DC", "Atlanta", "Denver"],
            ),
            (
                "Which can meet the education/experience rule?",
                [
                    "A bachelor's degree",
                    "A driver's license",
                    "A pilot's license only",
                    "Any high school class",
                ],
            ),
            (
                "Which test is part of the FAA's pre-employment testing?",
                ["The ATSA", "The SAT", "The GED", "The ServSafe exam"],
            ),
        ],
        d=(
            "Make a one-page timeline from today to your earliest possible FAA application, listing school, work and the hiring steps. Photograph it.",
            30,
        ),
        h="Do two 10-minute memory or spatial drills from the practice games and record your scores.",
    ),
    f"{D}-u1": dict(
        b="You can name a drone's main parts and explain what each stick does.",
        p=[
            "A typical drone has a frame, motors, propellers, a battery, a flight controller and often a camera on a gimbal.",
            "Throttle makes the drone climb or descend; yaw turns it left or right in place.",
            "Pitch tilts it forward or back to fly forward or backward; roll tilts it sideways to slide left or right.",
            "GPS helps the drone hold its position and find its way home if the signal is lost.",
            "Before every flight, check propellers for cracks and make sure the battery is fully charged and seated.",
        ],
        e=[
            "To fly forward and turn right, push the pitch stick forward and add a little yaw right.",
            "A chipped propeller makes the drone shake and drift, so you replace it before flying.",
        ],
        g={
            "gimbal": "A motorized mount that keeps the camera steady.",
            "throttle": "The control that changes how high the drone flies.",
            "yaw": "Turning the drone left or right in place.",
            "return to home": "A feature that flies the drone back to where it took off.",
        },
        w=[
            "Knowing each control keeps you calm when the drone does something unexpected.",
            "Pre-flight part checks prevent most crashes.",
        ],
        q=[
            (
                "Which control turns the drone in place?",
                ["Yaw", "Throttle", "Pitch", "Roll"],
            ),
            (
                "What does a gimbal do?",
                [
                    "Keeps the camera steady",
                    "Charges the battery",
                    "Steers the propellers",
                    "Sends Remote ID",
                ],
            ),
            (
                "Which control makes the drone climb?",
                ["Throttle", "Roll", "Yaw", "Gimbal tilt"],
            ),
            (
                "What should you do with a cracked propeller?",
                ["Replace it before flying", "Fly gently", "Tape it", "Ignore it"],
            ),
        ],
        d=(
            "Fly the sim's 'square pattern' mission using all four controls, then record a short video naming each part of a real or pictured drone.",
            25,
        ),
        h="Draw a drone from above and label six parts.",
        safe=True,
    ),
    f"{D}-u2": dict(
        b="You can tell where a drone may fly and when it needs permission.",
        p=[
            "Drones fly in the same national airspace as airplanes, so airspace rules apply to them too.",
            "Flying in controlled airspace near many airports needs FAA authorization, often through LAANC.",
            "Many places restrict drones, such as stadium events, some national parks and areas with temporary flight restrictions.",
            "Apps like the FAA's B4UFLY partners show airspace and restrictions before you fly.",
            "Always keep the drone in your own visual line of sight.",
        ],
        e=[
            "A park three miles from a Class C airport sits inside controlled airspace, so a Part 107 pilot requests LAANC authorization before flying.",
            "A temporary flight restriction is posted over a big outdoor concert, so you do not fly there that day.",
        ],
        g={
            "LAANC": "Low Altitude Authorization and Notification Capability: a fast way to get FAA permission in controlled airspace.",
            "TFR": "Temporary flight restriction over an area for a set time.",
            "visual line of sight": "Being able to see the drone with your own eyes.",
            "B4UFLY": "An FAA program with apps that show where you can fly.",
        },
        w=[
            "Airspace rules keep drones from crossing paths with airplanes carrying people.",
            "Checking before every flight catches restrictions that change day to day.",
        ],
        q=[
            (
                "What is LAANC used for?",
                [
                    "Getting authorization to fly in controlled airspace",
                    "Charging batteries",
                    "Registering a drone",
                    "Taking photos",
                ],
            ),
            (
                "What is a TFR?",
                [
                    "A temporary flight restriction",
                    "A type of propeller",
                    "A camera setting",
                    "A drone brand",
                ],
            ),
            (
                "Where must the drone stay?",
                [
                    "Within your visual line of sight",
                    "Anywhere GPS works",
                    "Only over water",
                    "Above 500 feet",
                ],
            ),
            (
                "Before flying near an airport, you should",
                [
                    "Check airspace and get authorization if needed",
                    "Just fly low",
                    "Call the airline",
                    "Turn off GPS",
                ],
            ),
        ],
        d=(
            "Using a B4UFLY partner app or website, check three places near you and record whether each needs authorization. Screenshot or photograph the results.",
            20,
        ),
        h="Write a one-paragraph flight plan for a backyard flight that names the airspace and any restrictions.",
        safe=True,
    ),
    f"{D}-u3": dict(
        b="You can decide if the weather is safe for a drone flight.",
        p=[
            "Small drones are light, so strong or gusty wind can push them off course or drain the battery faster.",
            "Part 107 requires at least 3 statute miles of visibility from where you control the drone.",
            "Drones must stay at least 500 feet below clouds and 2,000 feet away from them sideways.",
            "Cold weather shortens battery life, and rain can damage most drones' electronics.",
            "Check the forecast and current wind before every flight, and land early if conditions change.",
        ],
        e=[
            "Wind is 8 knots gusting to 25 knots: the gusts exceed many small drones' limits, so you wait.",
            "Clouds are at 600 feet: to stay 500 feet below them you cannot fly higher than 100 feet.",
        ],
        g={
            "gust": "A short burst of stronger wind.",
            "visibility": "How far you can see clearly.",
            "statute mile": "An ordinary land mile, 5,280 feet.",
            "cloud clearance": "Required distance between the drone and clouds.",
        },
        w=[
            "Weather is a top cause of drone losses, and most of it can be seen coming.",
            "Cloud clearance keeps drones visible to airplane pilots who might fly through.",
        ],
        q=[
            (
                "Minimum Part 107 visibility is",
                ["3 statute miles", "1 mile", "10 miles", "Half a mile"],
            ),
            (
                "How far below clouds must a Part 107 drone stay?",
                ["500 feet", "50 feet", "2,000 feet", "No limit"],
            ),
            (
                "Cold weather tends to",
                [
                    "Shorten battery life",
                    "Make batteries last longer",
                    "Improve GPS",
                    "Have no effect",
                ],
            ),
            (
                "Gusts to 25 knots mean you should",
                [
                    "Wait or not fly",
                    "Fly faster",
                    "Fly higher",
                    "Remove the propellers",
                ],
            ),
        ],
        d=(
            "For three days, record the wind, gusts and cloud base for your area at the same time each day and decide 'fly' or 'no-fly' for each. Photograph your log.",
            20,
        ),
        h="Explain why a drone flying downwind can have trouble getting back.",
        safe=True,
    ),
    f"{D}-u4": dict(
        b="You can state the main Part 107 operating rules.",
        p=[
            "Under Part 107, fly no higher than 400 feet above ground, unless within 400 feet of a structure.",
            "Maximum speed is 100 miles per hour (87 knots), and the drone must weigh under 55 pounds.",
            "Drones over 0.55 pounds (250 grams) must be registered with the FAA and broadcast Remote ID.",
            "The remote pilot must be at least 16, hold a Remote Pilot Certificate and keep current with recurrent training.",
            "Serious injuries or property damage over $500 must be reported to the FAA within 10 days.",
        ],
        e=[
            "Inspecting a 300-foot cell tower, you may fly up to 400 feet above the tower's top while within 400 feet of it.",
            "A 249-gram drone flown only for fun does not need registration, but the same drone flown for pay under Part 107 does.",
        ],
        g={
            "Part 107": "The FAA rules for small drones flown for work or pay.",
            "Remote ID": "A digital license plate a drone broadcasts while flying.",
            "Remote Pilot Certificate": "The FAA certificate a commercial drone pilot holds.",
            "recurrent training": "Free FAA online training to stay current.",
        },
        w=[
            "These limits keep drones below most airplanes and away from people.",
            "Registration and Remote ID let authorities identify a drone if something goes wrong.",
        ],
        q=[
            (
                "What is the usual Part 107 maximum altitude?",
                ["400 feet above ground", "1,000 feet", "100 feet", "No limit"],
            ),
            ("Minimum age for a Remote Pilot Certificate is", ["16", "13", "18", "21"]),
            (
                "Which drones must be registered?",
                [
                    "Over 0.55 pounds (250 grams), and all Part 107 drones",
                    "Only drones over 55 pounds",
                    "None",
                    "Only racing drones",
                ],
            ),
            (
                "Within how many days must a serious accident be reported?",
                ["10 days", "30 days", "1 year", "No report needed"],
            ),
        ],
        d=(
            "Make a laminated or printed Part 107 quick-reference card with the altitude, speed, weight, visibility and cloud rules. Photograph it.",
            25,
        ),
        h="Take one full Part 107 practice quiz in the Test Prep Hub and write down every rule you missed.",
        safe=True,
    ),
    f"{D}-u5": dict(
        b="You can plan a flight and run a full preflight checklist.",
        p=[
            "A flight plan names the purpose, area, maximum height, takeoff spot and a safe landing spot.",
            "Check airspace, weather and any restrictions on the day of the flight.",
            "Inspect the drone: propellers, arms, battery charge, camera and firmware updates.",
            "Brief anyone helping, such as a visual observer, on their job and how you will talk.",
            "Set a return-to-home height above trees and buildings before takeoff.",
        ],
        e=[
            "Roof photo job: max height 120 feet, takeoff from the driveway, landing spot the back lawn, return-to-home set to 150 feet to clear two tall oaks.",
            "The battery shows 60 percent after charging all night: it may be failing, so you swap it before flying.",
        ],
        g={
            "preflight": "Checks done before a flight.",
            "visual observer": "A helper who watches the drone and the sky.",
            "firmware": "Software inside the drone that controls how it works.",
            "contingency plan": "What you will do if something goes wrong.",
        },
        w=[
            "Most drone accidents trace back to a skipped check.",
            "A preset return-to-home height keeps the drone from hitting trees on its way back.",
        ],
        q=[
            (
                "What should a return-to-home height be set above?",
                [
                    "The tallest obstacle nearby",
                    "Ground level",
                    "The clouds",
                    "The 400-foot limit",
                ],
            ),
            (
                "What does a visual observer do?",
                [
                    "Watches the drone and the sky",
                    "Flies a second drone",
                    "Edits photos",
                    "Registers the drone",
                ],
            ),
            (
                "A battery that will not charge fully should be",
                ["Swapped before flying", "Used carefully", "Frozen", "Ignored"],
            ),
            (
                "Which belongs in a flight plan?",
                [
                    "A safe landing spot",
                    "The weather last year",
                    "Your favorite color",
                    "The drone's price",
                ],
            ),
        ],
        d=(
            "Write a full flight plan and checklist for an imaginary roof-inspection job, then run it in the sim. Photograph your plan and record the sim run.",
            40,
        ),
        h="Create your own reusable preflight checklist with at least 12 items.",
        safe=True,
    ),
    f"{D}-u6": dict(
        b="You can plan the shots for a photo or inspection job and deliver them to a client.",
        p=[
            "Good aerial photos use steady, slow movements and the rule of thirds.",
            "Inspection jobs need overlapping photos and close views of every part listed by the client.",
            "Ask clients what they need, when, in what file type, and who owns the images.",
            "Respect privacy: do not photograph people or private yards without permission.",
            "Paid drone work in the US requires a Remote Pilot Certificate under Part 107.",
        ],
        e=[
            "A roofer asks for each roof slope plus close-ups of the chimney: you plan four orbits and six close shots, then deliver labeled photos.",
            "A real-estate photo is framed with the house on the left third and the street leading the eye in.",
        ],
        g={
            "orbit": "Flying a circle around a subject while filming it.",
            "overlap": "Photos that share part of the same view so they can be stitched together.",
            "deliverable": "What you hand the client at the end.",
            "rule of thirds": "Placing the subject along lines that split the frame in thirds.",
        },
        w=[
            "Clear agreements prevent disputes about what was promised.",
            "Respecting privacy keeps neighbors safe and keeps your business trusted.",
        ],
        q=[
            (
                "What do you need to fly for pay in the US?",
                [
                    "A Part 107 Remote Pilot Certificate",
                    "A driver's license",
                    "Nothing",
                    "A FAA air traffic job",
                ],
            ),
            (
                "Overlapping photos are useful because",
                [
                    "They can be stitched together",
                    "They save battery",
                    "They are smaller files",
                    "They blur less",
                ],
            ),
            (
                "Before photographing a neighbor's yard you should",
                ["Get permission", "Fly higher", "Fly at night", "Use a zoom lens"],
            ),
            (
                "Which is a good question to ask a client?",
                [
                    "What file type and deadline do you need?",
                    "What is your Social Security number?",
                    "Can I fly over the stadium?",
                    "Do you own a drone?",
                ],
            ),
        ],
        d=(
            "Plan and shoot (in the sim, or with an adult if you have a real drone and permission) a six-photo set of a building, then deliver them in a labeled folder. Upload two photos.",
            45,
        ),
        h="Write a one-page sample service agreement for a drone photo job listing shots, deadline, price and image ownership.",
    ),
}
