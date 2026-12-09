// homoleen-homework.ts
// Ties every grade lesson to its textbook section and workbook page, builds the homework and the weekly
// assignments from them, and picks out the key details the teacher writes on the board for learners to note.
// Everything is worked out from the curriculum data, so all 8,352 daily lessons and the anchor lessons get it.
import { GRADE_PLANS, GRADES, type Grade, type LessonDef, type ScriptStep, type UnitDef, type UnitDay } from "./homoleen-curriculum";

/** Pages a textbook section takes, so section pages can be cited ("pages 41-42"). */
export const TEXTBOOK_PAGES_PER_SECTION = 2;

export interface TextbookRef {
  /** Book id, one textbook per grade and subject: textbook-g7-language. */
  book: string; bookTitle: string;
  /** Chapter = the unit (quarter 1-4); section = the lesson's place in the unit (1-36). */
  chapter: number; chapterTitle: string; section: number; sectionTitle: string;
  pages: [number, number];
}
export interface WorkbookRef {
  /** Workbook id, one per grade and subject: workbook-g7-language. */
  book: string; bookTitle: string;
  /** One workbook page per lesson, numbered through the year (1-144). */
  page: number;
}
export interface Homework { text: string; textbook: TextbookRef; workbook: WorkbookRef; task: string; }

const UNITS = new Map<string, UnitDef>();
for (const g of GRADES) for (const u of GRADE_PLANS[g].units) UNITS.set(u.id, u);

const lessonDays = (u: UnitDef): UnitDay[] => (u.days ?? []).filter((d) => d.kind === "lesson");
/** The unit a grade lesson belongs to: its `unit` field, or the unit whose lesson list names it. */
export function unitOf(lesson: LessonDef): UnitDef | undefined {
  if (lesson.unit && UNITS.has(lesson.unit)) return UNITS.get(lesson.unit);
  for (const u of UNITS.values()) if (u.lessons.includes(lesson.id)) return u;
  return undefined;
}
const courseName = (u: UnitDef) => GRADE_PLANS[u.grade].courses[u.subject] ?? u.course;
const bookKey = (u: UnitDef) => `g${u.grade.toLowerCase()}-${u.subject}`;
const gradeName = (g: Grade) => (g === "K" ? "Kindergarten" : `Grade ${g}`);

/** Where a lesson sits in its unit: section 1-36 for daily lessons, 0 for a unit's anchor or added lessons (the chapter opener). */
function sectionOf(lesson: LessonDef, u: UnitDef): number {
  const i = lessonDays(u).findIndex((d) => d.lesson === lesson.id);
  return i + 1;
}

export function textbookRef(lesson: LessonDef): TextbookRef | null {
  const u = unitOf(lesson);
  if (!u) return null;
  const section = sectionOf(lesson, u);
  const sectionsPerChapter = 36, perChapter = (sectionsPerChapter + 1) * TEXTBOOK_PAGES_PER_SECTION;
  const first = (u.quarter - 1) * perChapter + section * TEXTBOOK_PAGES_PER_SECTION + 1;
  return {
    book: `textbook-${bookKey(u)}`, bookTitle: `${courseName(u)}, ${gradeName(u.grade)}: textbook`,
    chapter: u.quarter, chapterTitle: u.title, section, sectionTitle: section ? lesson.title : "Chapter opener: " + lesson.title,
    pages: [first, first + TEXTBOOK_PAGES_PER_SECTION - 1],
  };
}

export function workbookRef(lesson: LessonDef): WorkbookRef | null {
  const u = unitOf(lesson);
  if (!u) return null;
  const section = sectionOf(lesson, u);
  // anchor lessons share the unit's first workbook page; daily lessons get their own page
  const page = (u.quarter - 1) * 36 + Math.max(1, section);
  return { book: `workbook-${bookKey(u)}`, bookTitle: `${courseName(u)}, ${gradeName(u.grade)}: workbook`, page };
}

const pagesText = (p: [number, number]) => (p[0] === p[1] ? `page ${p[0]}` : `pages ${p[0]}-${p[1]}`);
const trimDot = (s: string) => s.trim().replace(/\.$/, "");
/** "a invitation" -> "an invitation"; leaves phrases without an article alone. */
const article = (s: string) => s.replace(/^(an?)\s+(\S)/i, (_m, _a, c: string) => (/[aeiou]/i.test(c) ? "an " : "a ") + c);

/** Homework that sends the learner to the textbook section and the workbook page, then gives the lesson's own task. */
export function homeworkFor(lesson: LessonDef): Homework | null {
  const textbook = textbookRef(lesson), workbook = workbookRef(lesson);
  if (!textbook || !workbook) return null;
  const young = ["K", "1", "2"].includes(unitOf(lesson)!.grade);
  const read = young
    ? `With a grown-up, look at your textbook, chapter ${textbook.chapter}, ${pagesText(textbook.pages)}`
    : `Read textbook chapter ${textbook.chapter}, section ${textbook.section || "opener"}, ${pagesText(textbook.pages)}`;
  const task = trimDot(lesson.homework || "Finish the practice from class");
  return { text: `${read}. Then do workbook page ${workbook.page}: ${task}.`, textbook, workbook, task };
}

// ---------------- weekly assignments ----------------
export interface Assignment {
  id: string; unit: string; week: number; title: string;
  /** What to turn in, in plain words. */
  task: string;
  /** Workbook pages it collects, and the lessons behind them. */
  workbookPages: number[]; lessons: string[];
  /** Due on this unit week's day (Friday unless the week ends with a check). */
  dueDay: number; kind: "weekly" | "unit project";
}

/** One assignment for each teaching week of a unit (the week's workbook pages and practice), plus the unit project in week 8. */
export function assignmentsFor(unitId: string): Assignment[] {
  const u = UNITS.get(unitId);
  if (!u) return [];
  const out: Assignment[] = [];
  for (let week = 1; week <= 8; week++) {
    const days = lessonDays(u).filter((d) => d.week === week);
    if (!days.length) continue;
    const pages = days.map((d) => (u.quarter - 1) * 36 + lessonDays(u).indexOf(d) + 1);
    const plan = (u.weekPlan[week - 1] ?? `Week ${week}`).replace(/^Week \d+:\s*/, "");
    const due = Math.max(...days.map((d) => d.day));
    out.push({
      id: `${u.id}-a${week}`, unit: u.id, week, kind: "weekly", dueDay: due, title: `Week ${week}: ${plan}`,
      task: `Finish workbook pages ${pages[0]}-${pages[pages.length - 1]} (every practice task from this week) and fix anything marked wrong.`,
      workbookPages: pages, lessons: days.map((d) => d.lesson!),
    });
  }
  // the project the unit's end-of-unit assessment pairs with its test ("a test and a labeled map"), or week 8's product
  const end = (u.assessments.endOfUnit ?? "").replace(/;?\s*80% to move on\.?/i, "");
  const fromEnd = /\b(?:test|assessment|exam)\b[^,;]*?\band\s+(.+)$/i.exec(end)?.[1];
  const fromWeek8 = (u.weekPlan[7] ?? "").split(" - ")[1];
  const product = fromEnd ?? (fromWeek8 && !/\b(test|exam|assessment)\b/i.test(fromWeek8) ? fromWeek8 : "");
  out.push(product
    ? { id: `${u.id}-project`, unit: u.id, week: 8, kind: "unit project", dueDay: 5, title: `Unit project: ${u.title}`,
        task: `Finish the unit project: ${article(trimDot(product).replace(/\s+project$/i, ""))}. Use your textbook chapter ${u.quarter} and the notes you copied this unit.`,
        workbookPages: [], lessons: [] }
    : { id: `${u.id}-project`, unit: u.id, week: 8, kind: "unit project", dueDay: 4, title: `Study guide: ${u.title}`,
        task: `Write a one-page study guide from the notes you copied this unit and textbook chapter ${u.quarter}, ready for the end-of-unit assessment.`,
        workbookPages: [], lessons: [] });
  return out;
}

// ---------------- note cues ----------------
/** The key details of a lesson, short enough to copy: its glossary words, then its teaching points. */
export function noteCuesFor(lesson: LessonDef, max = 5): string[] {
  const words = Object.entries(lesson.glossary ?? {}).map(([t, d]) => `${t}: ${d}`);
  const points = (lesson.points ?? []).map((p) => (p.length > 110 ? p.slice(0, 107).replace(/\s+\S*$/, "") + "..." : p));
  return [...words.slice(0, 3), ...points].slice(0, max);
}

/** A script step that is a note cue: the projector and board show it with a "write this down" mark. */
export type CueStep = ScriptStep & { note?: boolean };

/**
 * The lesson's teacher script with note cues and homework woven in:
 * every board step is marked as a note, a "Write this down" board with the key details goes in before the
 * closing question, and the teacher ends by giving the textbook and workbook homework.
 */
export function scriptWithCues(lesson: LessonDef): CueStep[] {
  const script: CueStep[] = (lesson.script ?? []).map((s) => (s.board ? { ...s, note: true } : { ...s }));
  const cues = noteCuesFor(lesson);
  const hw = homeworkFor(lesson);
  const cue: CueStep[] = cues.length
    ? [{ say: "This is important, so copy it into your notes.", mood: "thinking", gesture: "point" },
       { board: { side: "right", title: "Write this down", lines: cues }, note: true }]
    : [];
  const at = script.findIndex((s) => s.ask);
  if (at >= 0) script.splice(at, 0, ...cue); else script.push(...cue);
  if (hw) script.push({ say: `Homework: ${hw.text}`, mood: "smile", gesture: "point" });
  return script;
}
