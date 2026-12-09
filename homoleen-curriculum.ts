// homoleen-curriculum.ts
// Core curriculum module for Homoleen. The pieces:
// - LessonDef: intro, points, examples, whys, glossary, homework, teacher script, quiz, lab, standards
// - The K-12 curriculum: 13 grades x 4 core subjects x 4 quarterly units (curriculum/grades/*.json), every unit with
//   objectives, an 8-week plan, assessments and lessons (curriculum/lessons/*.json); index in curriculum/catalog.json
// - Family profiles: every save is namespaced homoleen:{profileId}:{what}
// - Grade banding, progress tracking, today's lesson rotation, unit-for-week lookup
// - NPC explainLesson helper for the chat layer
// - Packs, textbooks: homoleen-packs.ts. Bell schedule and NPC class pull: homoleen-schedule.ts.
//   Curriculum browser and lesson anchors: homoleen-browser.ts.

// ---------------- curriculum data (JSON, see curriculum/catalog.json) ----------------
import importedLessons from "./curriculum/lessons/imported.json";
import lessonsK from "./curriculum/lessons/grade-k.json";
import lessons1 from "./curriculum/lessons/grade-1.json";
import lessons2 from "./curriculum/lessons/grade-2.json";
import lessons3 from "./curriculum/lessons/grade-3.json";
import lessons4 from "./curriculum/lessons/grade-4.json";
import lessons5 from "./curriculum/lessons/grade-5.json";
import lessons6 from "./curriculum/lessons/grade-6.json";
import lessons7 from "./curriculum/lessons/grade-7.json";
import lessons8 from "./curriculum/lessons/grade-8.json";
import lessons9 from "./curriculum/lessons/grade-9.json";
import lessons10 from "./curriculum/lessons/grade-10.json";
import lessons11 from "./curriculum/lessons/grade-11.json";
import lessons12 from "./curriculum/lessons/grade-12.json";
import planK from "./curriculum/grades/grade-k.json";
import plan1 from "./curriculum/grades/grade-1.json";
import plan2 from "./curriculum/grades/grade-2.json";
import plan3 from "./curriculum/grades/grade-3.json";
import plan4 from "./curriculum/grades/grade-4.json";
import plan5 from "./curriculum/grades/grade-5.json";
import plan6 from "./curriculum/grades/grade-6.json";
import plan7 from "./curriculum/grades/grade-7.json";
import plan8 from "./curriculum/grades/grade-8.json";
import plan9 from "./curriculum/grades/grade-9.json";
import plan10 from "./curriculum/grades/grade-10.json";
import plan11 from "./curriculum/grades/grade-11.json";
import plan12 from "./curriculum/grades/grade-12.json";

export type Subject = "math" | "ela" | "science" | "history" | "language" | "careers" | "life" | "art" | "tech";
export type Grade = "K" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" | "10" | "11" | "12";

export interface LabRef { id: string; cfg?: string; title: string; intro: string; }
export interface ScriptStep {
  say?: string; mood?: Emotion; gesture?: string;
  board?: { side: "left" | "right"; title?: string; lines: string[] };
  ask?: boolean; read?: string;
}
export type Emotion = "neutral" | "smile" | "joy" | "frown" | "upset"
  | "frustrated" | "surprised" | "thinking" | "stern";

export interface LessonDef {
  id: string; subject: Subject; title: string; blurb: string;
  intro: string; points: string[]; examples: string[]; wrap: string;
  homework: string; glossary: Record<string, string>; whys: string[];
  pics: string[]; videos: string[]; lab?: LabRef;
  script?: ScriptStep[]; bookRef?: string; elective?: string;
  grades?: string; pack?: string; band?: number; extra?: boolean;
  /** Single grade this lesson is written for, and the unit (curriculum/grades/*.json) it belongs to. */
  grade?: Grade; unit?: string; standards?: string[];
  /** Multiple-choice check: c = choices, a = index of the right one. */
  quiz?: QuizQuestion[];
  /** Where the lesson came from (unify-academy seed, homoleen campus, homoleen-schoolwork, ...). */
  source?: string; course?: string; topic?: string;
}

export interface QuizQuestion { q: string; c: string[]; a: number; }

export interface UnitDef {
  id: string; grade: Grade; subject: Subject; course: string; quarter: number; weeks: string;
  title: string; standards: string[]; objectives: string[]; weekPlan: string[];
  assessments: { preCheck?: string; midUnit?: string; endOfUnit?: string };
  lessons: string[];
  /** The unit's 40 class days: 36 daily lessons plus pre-check, mid-unit check, review and end-of-unit assessment. */
  days?: UnitDay[];
}
export interface UnitDay {
  week: number; day: number;
  kind: "lesson" | "pre-check" | "mid-unit check" | "review" | "end-of-unit assessment";
  /** Daily lesson id (only on lesson days), found in curriculum/lessons/daily/g<grade>-<subject>.json. */
  lesson?: string;
}
export interface GradePlan { grade: Grade; band: string; endOfYear: string; courses: Record<string, string>; units: UnitDef[]; }

export interface BookSection { heading: string; body: string; }
export interface BookChapter { id: string; title: string; sections: BookSection[]; }
export interface Book { id: string; title: string; subject?: Subject; chapters: BookChapter[]; pack?: string; }

export interface PackLesson {
  id?: string; title: string; blurb?: string; intro?: string;
  points?: string[]; examples?: string[]; wrap?: string; homework?: string;
  glossary?: Record<string, string>; whys?: string[];
  script?: (ScriptStep | string)[]; book?: string; course?: string;
  subject?: Subject; grades?: string;
  check?: { kind: "sort"; prompt: string; groups: Record<string, string[]> }
       | { kind: "order"; prompt: string; items: string[] };
}
export interface Pack {
  id: string; title: string; subject: Subject;
  kind: "regular" | "elective" | "replace";
  grades?: string; course?: string; book?: Omit<Book, "pack">; lessons: PackLesson[];
}

// ---------------- family profiles and progress ----------------
// Every save is namespaced by profile so family members never overwrite each other: homoleen:{profileId}:{what}.
const PROFILE_KEY = "homoleen:profile";
const LEGACY_PROGRESS_KEY = "homoleen.progress.v1";
const store = () => (typeof localStorage === "undefined" ? null : localStorage);
let profileId = (() => { try { return store()?.getItem(PROFILE_KEY) || "default"; } catch { return "default"; } })();

export const Profiles = {
  current: () => profileId,
  /** Switch the active family member. Ids are kept to letters, digits, - and _. */
  use(id: string) {
    profileId = (id || "default").replace(/[^A-Za-z0-9_-]/g, "").slice(0, 40) || "default";
    try { store()?.setItem(PROFILE_KEY, profileId); } catch { /* private mode */ }
  },
};
/** The storage key for one kind of save for the current profile, e.g. profileKey("progress") -> homoleen:{profileId}:progress. */
export const profileKey = (what: string) => `homoleen:${profileId}:${what}`;

function readProgress(): Record<string, any> {
  try {
    const own = store()?.getItem(profileKey("progress"));
    if (own) return JSON.parse(own);
    // first run after the update: the default profile keeps the progress saved before profiles existed
    if (profileId === "default") return JSON.parse(store()?.getItem(LEGACY_PROGRESS_KEY) || "{}");
  } catch { /* corrupt or unavailable storage */ }
  return {};
}
function writeProgress(all: Record<string, any>) {
  try { store()?.setItem(profileKey("progress"), JSON.stringify(all)); } catch { /* storage full or private mode */ }
}

export const Progress = {
  studiedIds(subject: Subject): string[] { return readProgress()[subject] || []; },
  setStudied(subject: Subject, id: string, on: boolean) {
    const all = readProgress();
    const set = new Set<string>(all[subject] || []);
    if (on) set.add(id); else set.delete(id);
    all[subject] = [...set];
    writeProgress(all);
  },
  level(subject: Subject): number | null { return (readProgress().levels || {})[subject] ?? null; },
  setLevel(subject: Subject, grade: number) {
    const all = readProgress();
    all.levels = { ...all.levels, [subject]: grade };
    writeProgress(all);
  },
};

// ---------------- grade banding ----------------
export function lessonsForBand(lessons: LessonDef[], band?: number | null): LessonDef[] {
  if (band == null) return lessons;
  return lessons.filter(l => l.band == null || l.band <= band);
}

// ---------------- today's lesson (rotates by calendar day) ----------------
export function todaysLesson(subject: Subject): LessonDef {
  const list = CURRICULUM[subject];
  const d = Math.floor(Date.now() / 864e5);
  return list[d % Math.max(1, list.length)];
}

// ---------------- NPC helper: answer student questions from lesson data ----------------
export function explainLesson(lesson: LessonDef, text: string, rot = 0): string | null {
  const t = text.toLowerCase();
  for (const [k, v] of Object.entries(lesson.glossary)) if (t.includes(k)) return v;
  if (/\b(again|repeat|confus|lost|don't (get|understand)|slow)\b/.test(t))
    return `Let's go step by step. ${lesson.points[rot % lesson.points.length]}.`;
  if (/\b(example|show me|for instance)\b/.test(t))
    return lesson.examples[rot % lesson.examples.length];
  if (/\b(why|how come|reason)\b/.test(t))
    return lesson.whys[rot % lesson.whys.length];
  if (/\b(homework|assignment|due)\b/.test(t)) return `For homework: ${lesson.homework}`;
  if (/\b(video|clip|movie)\b/.test(t)) return "We'll watch the clip on the projector. I'll point out the key parts as it plays.";
  if (/\b(test|quiz|exam)\b/.test(t)) return "There may be a quick quiz soon. Review the points on the board and you'll be ready.";
  if (/\b(thanks|thank you)\b/.test(t)) return "You're welcome! Great job asking.";
  return null;
}

// ---------------- full taught lessons (from alley fulllessons) ----------------
const say = (t: string, mood?: Emotion, gesture?: string): ScriptStep => ({ say: t, mood, gesture });
const board = (side: "left" | "right", title: string, ...lines: string[]): ScriptStep =>
  ({ board: { side, title, lines } });
const ask: ScriptStep = { ask: true };

const FULL: Record<string, LessonDef[]> = {
  math: [{
    id: "fractions", subject: "math", title: "Fractions: sharing things fairly",
    blurb: "Parts of a whole, comparing, equivalents and adding.",
    pics: ["fractions", "pizza-fraction", "parabola"], videos: ["fractions"],
    intro: "Good morning, mathematicians! Today is one full lesson on fractions: what they mean, how to compare them, how to find equal ones and how to add them. By the end you will be able to share a pizza fairly with anyone.",
    points: ["A fraction names equal parts of a whole", "Denominator (bottom): how many equal parts the whole is cut into",
      "Numerator (top): how many of those parts you have", "A bigger denominator means smaller pieces",
      "Equivalent fractions name the same amount: 1/2 = 2/4 = 4/8", "Same denominator: add the numerators and keep the denominator"],
    examples: ["A pizza cut into 8 slices: you eat 3, so you ate 3/8 and 5/8 is left.",
      "2/4 and 1/2 cover exactly the same part of the circle, so they are equivalent.",
      "1/4 + 2/4 = 3/4: the pieces are the same size, so we just count them."],
    script: [
      say("Let's start with a question. If two friends share a chocolate bar, what is a fair way to split it?", "smile", "wave"), ask,
      say("Right: two EQUAL pieces. That word, equal, is the secret of fractions.", "joy"),
      board("left", "What is a fraction?", "A fraction names equal parts of a whole", "The whole is the entire thing: one pizza, one bar, one hour", "Example: 1 of 2 equal parts = 1/2"),
      say("The bottom number is the denominator. Think of the D as 'down' and 'divided into'. The top is the numerator: it counts the parts you have.", "smile", "point"),
      say("Imagine a pizza cut into 8 equal slices. You eat 3. Which fraction did you eat?", "smile"), ask,
      say("Three eighths. And 3/8 + 5/8 = 8/8 = one whole pizza.", "joy"),
      board("right", "Comparing fractions", "Same numerator? The smaller denominator is the bigger piece", "1/2 > 1/3 > 1/4 > 1/8", "Same denominator? The bigger numerator is more", "5/8 > 3/8"),
      say("One half equals 2/4 equals 4/8. We multiplied the top AND bottom by the same number. The amount stays the same; only the cutting changes.", "joy"),
      board("left", "Adding fractions", "Same denominator: add the numerators", "Keep the denominator the same", "1/4 + 2/4 = 3/4", "Different denominators? Make them equivalent first"),
      say("Try one yourself. A pizza is cut in 6 slices. You eat 1 slice and your friend eats 2. How much did you eat together?", "smile"), ask,
      say("Three sixths — and 3/6 is the same as 1/2. Equivalent fractions and adding working together!", "joy", "clap"),
    ],
    lab: { id: "pizza", title: "Pizza Party", intro: "Serve each classmate exactly the fraction they ask for. Click the slices to hand them out." },
    wrap: "Equal parts make a fraction, the bottom says how many parts, the top says how many you have, and same-size pieces can be added by counting.",
    homework: "Draw three identical rectangles. Shade 1/2, 2/4 and 4/8. Write one sentence about what you notice. Then add 1/8 + 3/8 and show it with a drawing.",
    glossary: { fraction: "A number that names equal parts of a whole.", whole: "The entire thing before it is divided.",
      numerator: "The top number: how many parts you have.", denominator: "The bottom number: how many equal parts make the whole.",
      equivalent: "Look different but name the same amount, like 1/2 and 2/4.",
      compare: "Look at the size of the pieces and how many you have.",
      add: "Same denominator: add the numerators, keep the denominator.", equal: "Exactly the same size." },
    whys: ["The parts must be equal, otherwise 1/4 would not always mean the same amount.",
      "More pieces means smaller pieces, which is why 1/8 is smaller than 1/4.",
      "Equivalent fractions work because cutting every piece in half doubles both numbers and the amount stays the same.",
      "We keep the denominator when adding because the size of the pieces does not change."],
  }],
  ela: [{
    id: "theme", subject: "ela", title: "Finding the theme of a story",
    blurb: "Plot, change, evidence and writing a theme sentence.",
    pics: ["organizer", "simile"], videos: ["theme"],
    intro: "Welcome, readers and writers. Today's full lesson is about theme: the big message hiding inside a story. We will read a short fable together, hunt for evidence, and write a theme in a full sentence.",
    points: ["Plot: what happens in the story", "Character change: how a character is different at the end",
      "Evidence: details and quotes from the text that prove your idea", "A theme is a message, written as a full sentence",
      "A topic is one word; a theme says something about it", "Good readers use clues to make inferences"],
    examples: ["Topic: perseverance. Theme: 'If you keep trying, you can reach your goal.'",
      "The hare naps because he is sure he will win. The tortoise keeps walking. The ending shows what the author wants us to learn.",
      "Not a theme: 'friendship' (one word). A theme says something about it: 'True friends help each other when it is hard.'"],
    script: [
      say("Hands up if you have ever finished a story and thought, 'Oh, so THAT was the point.' That feeling is finding the theme.", "smile", "wave"),
      board("left", "Theme vs topic", "Topic: the subject in one or two words (friendship)", "Theme: the message about the topic, in a full sentence", "'True friends help each other.'"),
      say("A topic tells us what a story is about. A theme tells us what the story is TRYING TO SAY about it.", "smile", "point"),
      say("Let's practice with The Tortoise and the Hare. Listen for what happens, then for what changes.", "smile"),
      board("right", "The plot, in order", "1. The hare brags that he is the fastest runner", "2. The tortoise challenges him to a race",
        "3. The hare sprints ahead, then naps", "4. The tortoise keeps walking, slow and steady", "5. The tortoise crosses the finish line first"),
      say("Step two: what CHANGES? At the start the hare feels sure he will win. At the end, what has he learned?", "smile"),
      board("left", "Step 3: Evidence", "Evidence = a detail from the text that supports your idea",
        "The hare 'lay down and took a nap'", "The tortoise 'never stopped, not even once'", "Evidence makes a theme something we can show"),
      say("Step four: write the theme as a complete sentence and check it against the plot.", "smile"),
      board("right", "Step 4: Write the theme sentence", "Topic: perseverance", "Say something about it, as a full sentence",
        "'Slow and steady effort beats quick but careless work.'", "Check: does the plot prove it?"),
      say("One more skill: inferences. The story never says the hare was embarrassed, but we infer it from clues.", "smile"),
      say("A girl practices piano every day. At her first recital she freezes, but tries again and plays well. Which is a theme: 'piano' or 'Practice and trying again help you improve'?", "smile"), ask,
      say("The second one! 'Piano' is only a topic. The sentence says something about practice, so it is a theme.", "joy", "clap"),
    ],
    lab: { id: "cardsort", cfg: "tortoise", title: "Story Builder", intro: "Put the events of the story in order, then pick the theme the events prove." },
    wrap: "Remember the four steps: what happens, what changes, what is the evidence, then state the theme in a full sentence.",
    homework: "Pick a story, movie or book you know. Write its theme as one full sentence, add one piece of evidence, and tell why that evidence proves your theme.",
    glossary: { theme: "The big message or lesson of a story, written as a full sentence.", topic: "What a story is about, in one or two words.",
      evidence: "A detail or quote from the text that supports your idea.", plot: "The series of events in a story.",
      character: "A person or creature in a story.", conflict: "The problem or struggle that drives the story.",
      inference: "An idea you figure out from clues in the text.", moral: "A lesson that a fable or story teaches." },
    whys: ["We use evidence so the theme is something we can show, not just a guess.",
      "Looking at what changes works because stories are about change, and the change points to the lesson.",
      "A theme is a full sentence because it makes a statement about life, not just a subject.",
      "Checking the plot against your theme tells you whether the theme really fits."],
  }],
  science: [{
    id: "photosynthesis", subject: "science", title: "Photosynthesis: how plants make food",
    blurb: "Plant cells, light, water, air and the sugar they build.",
    pics: ["plant-cell", "photosynthesis", "water-cycle"], videos: ["photosynthesis"],
    intro: "Welcome, scientists! Today's question is a strange one: how does a plant eat? Plants have no mouths and cannot hunt, yet they grow enormous. By the end of this full lesson you will be able to explain exactly how.",
    points: ["Plants make their own food using light: photosynthesis", "Inputs: sunlight, water (through roots), carbon dioxide (through leaves)",
      "Outputs: glucose (sugar for food) and oxygen", "Chlorophyll in the chloroplasts captures the light",
      "The word equation: carbon dioxide + water + light energy -> glucose + oxygen",
      "Photosynthesis happens mostly in leaves, and feeds almost every food chain"],
    examples: ["A plant on a sunny windowsill bends toward the light.",
      "Water goes up through the roots, carbon dioxide enters through tiny holes in the leaves called stomata.",
      "The oxygen we breathe is made by plants and algae."],
    script: [
      say("Let's start with a mystery. A tiny seed becomes a huge tree. Where does all that wood and leaf come from? Take a guess.", "smile", "wave"),
      say("Many people guess soil. Here is the surprise: most of a plant's mass comes from the AIR and from water.", "joy"),
      board("left", "Photosynthesis", "Photo = light, synthesis = putting together", "Plants use light energy to build their own food", "Producers make food; consumers eat it"),
      say("The word means 'putting together with light'. Plants are producers: they make food. Animals are consumers.", "smile", "point"),
      board("right", "Inside a plant cell", "Cell wall: strong outer support", "Chloroplasts: tiny green factories for photosynthesis",
        "Vacuole: stores water", "Nucleus: the control center with DNA", "Mitochondria: release energy from food"),
      say("The star is the chloroplast. Each one is filled with chlorophyll, the green pigment that captures sunlight. That is why leaves are green.", "smile", "point"),
      board("left", "The recipe", "Light energy: from the Sun", "Water: taken in by roots", "Carbon dioxide: enters through leaf pores (stomata)", "Chlorophyll: captures the light"),
      board("right", "The results", "Glucose: a sugar the plant uses for energy and growth", "Oxygen: released into the air",
        "Word equation:", "carbon dioxide + water + light -> glucose + oxygen"),
      say("If I put a plant in a closet with no light for two weeks, what do you predict happens?", "smile"), ask,
      say("It becomes pale and weak, because without light the recipe cannot run. Scientists do this exact test — a fair test changes only ONE thing.", "joy"),
      board("left", "Fair test: plant in the dark", "Question: does a plant need light?", "Change one thing: light or no light",
        "Keep everything else the same: water, soil, type of plant", "Observe and record for 2 weeks"),
      say("Almost every food chain begins with photosynthesis, and plants and algae make much of the oxygen in our air.", "smile"),
    ],
    lab: { id: "photosynth", title: "Grow the Plant", intro: "Give your plant sunlight, water and carbon dioxide in the right balance and grow it tall." },
    wrap: "Sunlight, water and carbon dioxide go in. Glucose and oxygen come out. The chloroplasts, full of chlorophyll, are the factories.",
    homework: "Observe a plant at home or outside for a week. Draw it on day one and day seven and write two sentences about how it changed and what it needs.",
    glossary: { photosynthesis: "How plants turn sunlight, water and carbon dioxide into sugar and oxygen.",
      chlorophyll: "The green pigment that captures sunlight.", chloroplast: "The part of a plant cell where photosynthesis happens.",
      glucose: "The sugar plants make for energy.", oxygen: "The gas plants release that we breathe.",
      "carbon dioxide": "The gas plants take in from the air.", producer: "Something that makes its own food, like a plant.",
      stomata: "Tiny holes in leaves that let gases in and out.", vacuole: "The part of a plant cell that stores water." },
    whys: ["Plants cannot hunt or eat, so they make food from light.", "Light is the energy that powers the reaction.",
      "Oxygen is a leftover the plant releases.", "Leaves are green because chlorophyll reflects green light and absorbs the rest."],
  }],
};

// ---------------- the whole curriculum ----------------
const asLessons = (x: unknown) => x as LessonDef[];
const GRADE_LESSONS: LessonDef[] = [lessonsK, lessons1, lessons2, lessons3, lessons4, lessons5, lessons6,
  lessons7, lessons8, lessons9, lessons10, lessons11, lessons12].flatMap(asLessons);

/** Every lesson, newest first: the hand-taught lessons above, lessons written per unit, then imported lessons. Ids are unique. */
export const ALL_LESSONS: LessonDef[] = (() => {
  const seen = new Set<string>();
  return [...Object.values(FULL).flat(), ...GRADE_LESSONS, ...asLessons(importedLessons)]
    .filter((l) => (seen.has(l.id) ? false : (seen.add(l.id), true)));
})();

const SUBJECTS: Subject[] = ["math", "ela", "science", "history", "language", "careers", "life", "art", "tech"];
export const CURRICULUM: Record<Subject, LessonDef[]> = Object.fromEntries(
  SUBJECTS.map((s) => [s, ALL_LESSONS.filter((l) => l.subject === s)])) as Record<Subject, LessonDef[]>;

export const GRADES: Grade[] = ["K", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"];
export const GRADE_PLANS: Record<Grade, GradePlan> = Object.fromEntries(
  [planK, plan1, plan2, plan3, plan4, plan5, plan6, plan7, plan8, plan9, plan10, plan11, plan12]
    .map((p, i) => [GRADES[i], p as unknown as GradePlan])) as Record<Grade, GradePlan>;

const BY_ID = new Map(ALL_LESSONS.map((l) => [l.id, l]));
export const lessonById = (id: string): LessonDef | undefined => BY_ID.get(id);

/** The units of one grade, in quarter order, optionally for one subject. */
export function unitsFor(grade: Grade, subject?: Subject): UnitDef[] {
  return GRADE_PLANS[grade].units.filter((u) => !subject || u.subject === subject).sort((a, b) => a.quarter - b.quarter);
}

/** The lessons of one grade, in the order the year teaches them. */
export function lessonsForGrade(grade: Grade, subject?: Subject): LessonDef[] {
  return unitsFor(grade, subject).flatMap((u) => u.lessons.map((id) => BY_ID.get(id)).filter((l): l is LessonDef => !!l));
}

/** The unit a calendar week (1-36) falls in, or null in a review/benchmark week (9, 18, 27, 36). */
export function unitForWeek(grade: Grade, subject: Subject, week: number): UnitDef | null {
  if (week % 9 === 0) return null;
  const q = Math.min(4, Math.floor((week - 1) / 9) + 1);
  return unitsFor(grade, subject).find((u) => u.quarter === q) ?? null;
}

// ---------------- daily lessons (fetched, not bundled: 7,488 lessons) ----------------
export interface DailyLessonDef extends LessonDef { week: number; day: number; practice?: string; }

const DAILY_CACHE = new Map<string, Promise<DailyLessonDef[]>>();
const dailyFile = (grade: Grade, subject: Subject) => `g${grade.toLowerCase()}-${subject}.json`;

/** The class day of a calendar week (1-36) and weekday (1-5): which unit day it is, or null in a review/benchmark week. */
export function classDay(grade: Grade, subject: Subject, week: number, day: number): UnitDay | null {
  const unit = unitForWeek(grade, subject, week);
  if (!unit?.days) return null;
  const unitWeek = ((week - 1) % 9) + 1;
  return unit.days.find((d) => d.week === unitWeek && d.day === day) ?? null;
}

export const DailyLessons = {
  /** Load one grade and subject's 144 daily lessons from `base` (defaults to the repo layout). Cached per file. */
  load(grade: Grade, subject: Subject, base = "curriculum/lessons/daily/"): Promise<DailyLessonDef[]> {
    const url = base + dailyFile(grade, subject);
    let p = DAILY_CACHE.get(url);
    if (!p) {
      p = fetch(url).then((r) => {
        if (!r.ok) throw new Error(`daily lessons ${url}: ${r.status}`);
        return r.json() as Promise<DailyLessonDef[]>;
      });
      p.catch(() => DAILY_CACHE.delete(url));
      DAILY_CACHE.set(url, p);
    }
    return p;
  },
  /** The daily lesson taught on a calendar week (1-36) and weekday (1-5), or null on a check, review or benchmark day. */
  async forDay(grade: Grade, subject: Subject, week: number, day: number, base?: string): Promise<DailyLessonDef | null> {
    const d = classDay(grade, subject, week, day);
    if (!d?.lesson) return null;
    return (await DailyLessons.load(grade, subject, base)).find((l) => l.id === d.lesson) ?? null;
  },
};

// ---------------- gap module lessons (fetched, not bundled) ----------------
/** A gap module lesson: three 40-minute sessions a week for the module's weeks (curriculum/gap-modules.json). */
export interface GapLessonDef extends LessonDef { module: string; week: number; session: number; practice?: string; misconception?: string; }

const GAP_CACHE = new Map<string, Promise<GapLessonDef[]>>();

export const GapLessons = {
  /** Load one gap module's lessons (for example "M3" or "E1") from `base`. Cached per file. */
  load(moduleId: string, base = "curriculum/lessons/"): Promise<GapLessonDef[]> {
    const url = `${base}gap-${moduleId.toLowerCase()}.json`;
    let p = GAP_CACHE.get(url);
    if (!p) {
      p = fetch(url).then((r) => {
        if (!r.ok) throw new Error(`gap lessons ${url}: ${r.status}`);
        return r.json() as Promise<GapLessonDef[]>;
      });
      p.catch(() => GAP_CACHE.delete(url));
      GAP_CACHE.set(url, p);
    }
    return p;
  },
  /** The lesson for a module week (1-based) and session (1-3), or null if the module has none there. */
  async forSession(moduleId: string, week: number, session: number, base?: string): Promise<GapLessonDef | null> {
    return (await GapLessons.load(moduleId, base)).find((l) => l.week === week && l.session === session) ?? null;
  },
};
