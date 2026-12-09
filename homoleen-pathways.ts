// homoleen-pathways.ts
// How a learner's year is laid out and how they move up.
// - Schedules: the same units on four calendars parents can pick from (quarters, semesters, year-round, part-time).
//   Part-time takes any mix of classes from any grades.
// - Adult refreshers: learners older than MAX_SCHOOL_AGE take any class in the Adult refreshers program (GED building).
// - Advancement: finish a class step by step, test out of a unit or a whole class, or move up a grade by assessment.
//   Results are saved per family profile under profileKey("advancement"). The mastery bar is 80%.
import { GRADES, profileKey, unitsFor, type Grade, type Subject, type UnitDay, type UnitDef } from "./homoleen-curriculum";
import { ADULT_SESSIONS, type Period } from "./homoleen-schedule";

// ---------------- units and courses ----------------
let UNIT_INDEX: Map<string, UnitDef> | null = null;
/** A unit by id from any grade. */
export function unitById(id: string): UnitDef | undefined {
  if (!UNIT_INDEX) UNIT_INDEX = new Map(GRADES.flatMap((g) => unitsFor(g)).map((u) => [u.id, u]));
  return UNIT_INDEX.get(id);
}
/** The subjects a grade teaches, read from its units (grades 7-12 include a world language). */
export function subjectsFor(grade: Grade): Subject[] {
  return [...new Set(unitsFor(grade).map((u) => u.subject))];
}
/** Course id for a grade and subject, e.g. "g9-math". */
export const courseId = (grade: Grade, subject: Subject) => `g${grade.toLowerCase()}-${subject}`;
const lessonIds = (u: UnitDef) => (u.days || []).filter((d) => d.kind === "lesson" && d.lesson).map((d) => d.lesson as string);

// ---------------- schedules ----------------
export type ScheduleMode = "quarters" | "semesters" | "year-round" | "part-time";
export type CalendarWeekKind = "teaching" | "review" | "exam" | "intersession" | "break";

/** One class a learner takes: a whole course (grade + subject, all its units in order) or a single unit. */
export type ClassPick = { grade: Grade; subject: Subject } | { unitId: string };

/** A class meeting on one weekday (1 = Monday ... 5 = Friday): which unit day it teaches, a lesson or a check. */
export interface Session { weekday: number; day: UnitDay; }
export interface ClassWeek {
  classId: string; grade: Grade; subject: Subject; course: string;
  unitId: string; unitTitle: string; unitWeek: number;
  sessions: Session[];
}
export interface CalendarWeek {
  week: number; kind: CalendarWeekKind;
  /** What the week is, in a parent's words: "Quarter 1, week 3", "Semester 1 exam week", "Intersession break". */
  label: string;
  classes: ClassWeek[];
}
export interface Schedule {
  mode: ScheduleMode; summary: string; weeks: CalendarWeek[];
  daysPerWeek: number;
  /** Where classes meet when that differs from the grade's own rooms (adult refreshers). */
  location?: string;
}
export interface ScheduleOptions {
  mode: ScheduleMode;
  /** Full-time modes: the learner's grade. */
  grade?: Grade;
  /** Full-time modes: limit to these subjects (default: every subject of the grade). */
  subjects?: Subject[];
  /** Part-time: the classes picked, from any grades. */
  classes?: ClassPick[];
  /** Part-time: class days per week, 1-5 (default 3). */
  daysPerWeek?: number;
}

/** Which weekdays a part-time class meets for n days a week. */
export const PART_TIME_DAYS: Record<number, number[]> = { 1: [3], 2: [2, 4], 3: [1, 3, 5], 4: [1, 2, 4, 5], 5: [1, 2, 3, 4, 5] };
const clampDays = (n?: number) => Math.min(5, Math.max(1, Math.round(n ?? 3)));

/** Plain-language description of a schedule for a parent screen. */
export function scheduleSummary(mode: ScheduleMode, daysPerWeek = 3): string {
  switch (mode) {
    case "quarters":
      return "Quarters: 36 weeks in four 9-week quarters. Each class teaches one unit per quarter for 8 weeks, then week 9 is review and a check-in test. Classes meet 5 days a week.";
    case "semesters":
      return "Semesters: 2 halves of 18 weeks. Each class teaches two units back to back for 16 weeks, then a review week and a semester exam week. Classes meet 5 days a week.";
    case "year-round":
      return "Year-round: four 9-week terms, each followed by a 3-week intersession break (48 weeks in all). Each term teaches one unit for 8 weeks, then a review and check-in week. Classes meet 5 days a week.";
    case "part-time": {
      const n = clampDays(daysPerWeek);
      return `Part-time: pick any classes, from any grades, and meet ${n} day${n === 1 ? "" : "s"} a week. Each unit still has its 36 lessons and 4 checks, so a unit takes about ${Math.ceil(40 / n)} weeks instead of 8. No set breaks; take time off whenever you like.`;
    }
  }
}

function classWeek(u: UnitDef, classId: string, unitWeek: number, sessions: Session[]): ClassWeek {
  return { classId, grade: u.grade, subject: u.subject, course: u.course, unitId: u.id, unitTitle: u.title, unitWeek, sessions };
}
/** A full-time week of one unit: every class day of that unit week, on its own weekday. */
function fullWeek(u: UnitDef, unitWeek: number): ClassWeek {
  const sessions = (u.days || []).filter((d) => d.week === unitWeek).map((d) => ({ weekday: d.day, day: d }));
  return classWeek(u, courseId(u.grade, u.subject), unitWeek, sessions);
}
function courses(grade: Grade, subjects?: Subject[]): UnitDef[][] {
  return (subjects?.length ? subjects : subjectsFor(grade)).map((s) => unitsFor(grade, s)).filter((us) => us.length);
}

/** Lay a learner's classes on a week-by-week calendar. */
export function buildSchedule(opts: ScheduleOptions): Schedule {
  const { mode } = opts;
  if (mode === "part-time") return partTime(opts.classes || [], opts.daysPerWeek);
  if (!opts.grade) throw new Error(`${mode} schedule needs a grade`);
  const cs = courses(opts.grade, opts.subjects);
  const unitOf = (q: number) => cs.map((us) => us.find((u) => u.quarter === q)).filter((u): u is UnitDef => !!u);
  const weeks: CalendarWeek[] = [];
  const teach = (q: number, unitWeek: number, label: string) =>
    weeks.push({ week: weeks.length + 1, kind: "teaching", label, classes: unitOf(q).map((u) => fullWeek(u, unitWeek)) });

  if (mode === "quarters") {
    // identical to unitForWeek: calendar weeks 1-8, 10-17, 19-26, 28-35 teach; 9, 18, 27 review; 36 end-of-year
    for (let q = 1; q <= 4; q++) {
      for (let w = 1; w <= 8; w++) teach(q, w, `Quarter ${q}, week ${w}`);
      weeks.push(q < 4
        ? { week: weeks.length + 1, kind: "review", label: `Quarter ${q} review and check-in test`, classes: [] }
        : { week: weeks.length + 1, kind: "exam", label: "End-of-year review and assessment", classes: [] });
    }
  } else if (mode === "semesters") {
    for (let s = 1; s <= 2; s++) {
      for (const q of [2 * s - 1, 2 * s]) for (let w = 1; w <= 8; w++) teach(q, w, `Semester ${s}, week ${weeks.length - (s - 1) * 18 + 1}`);
      weeks.push({ week: weeks.length + 1, kind: "review", label: `Semester ${s} review week`, classes: [] });
      weeks.push({ week: weeks.length + 1, kind: "exam", label: s === 1 ? "Semester 1 exam week" : "Semester 2 exam week (end of year)", classes: [] });
    }
  } else {
    for (let t = 1; t <= 4; t++) {
      for (let w = 1; w <= 8; w++) teach(t, w, `Term ${t}, week ${w}`);
      weeks.push({ week: weeks.length + 1, kind: t < 4 ? "review" : "exam", label: t < 4 ? `Term ${t} review and check-in test` : "End-of-year review and assessment", classes: [] });
      for (let b = 1; b <= 3; b++) weeks.push({ week: weeks.length + 1, kind: "intersession", label: `Intersession break, week ${b} of 3`, classes: [] });
    }
  }
  return { mode, summary: scheduleSummary(mode), weeks, daysPerWeek: 5 };
}

/** Units of one picked class, in teaching order. */
function unitsOfPick(p: ClassPick): UnitDef[] {
  if ("unitId" in p) { const u = unitById(p.unitId); return u ? [u] : []; }
  return unitsFor(p.grade, p.subject);
}

function partTime(picks: ClassPick[], daysPerWeek?: number): Schedule {
  const n = clampDays(daysPerWeek);
  const weekdays = PART_TIME_DAYS[n];
  // each class is a queue of its units' class days, taught n at a time
  const queues = picks.map((p) => {
    const units = unitsOfPick(p);
    const id = "unitId" in p ? p.unitId : courseId(p.grade, p.subject);
    return { id, steps: units.flatMap((u) => (u.days || []).map((day) => ({ u, day }))) };
  }).filter((q) => q.steps.length);
  const longest = Math.max(0, ...queues.map((q) => q.steps.length));
  const weeks: CalendarWeek[] = [];
  for (let w = 0; w * n < longest; w++) {
    const classes: ClassWeek[] = [];
    for (const q of queues) {
      const slice = q.steps.slice(w * n, w * n + n);
      // a week can straddle two units: list each unit's sessions separately
      const byUnit = new Map<string, { u: UnitDef; sessions: Session[] }>();
      slice.forEach((s, i) => {
        const e = byUnit.get(s.u.id) || { u: s.u, sessions: [] };
        e.sessions.push({ weekday: weekdays[i], day: s.day });
        byUnit.set(s.u.id, e);
      });
      for (const { u, sessions } of byUnit.values()) classes.push(classWeek(u, q.id, sessions[0].day.week, sessions));
    }
    weeks.push({ week: w + 1, kind: "teaching", label: `Week ${w + 1}`, classes });
  }
  return { mode: "part-time", summary: scheduleSummary("part-time", n), weeks, daysPerWeek: n };
}

/** The Monday a schedule week starts, counted from the week containing `start`. */
export function weekStartDate(start: Date, week: number): Date {
  const d = new Date(start.getFullYear(), start.getMonth(), start.getDate());
  d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); // back to Monday
  d.setDate(d.getDate() + (week - 1) * 7);
  return d;
}
/** Start and end (Friday) dates of every week of a schedule, for a calendar view. */
export function scheduleDates(schedule: Schedule, start: Date): { week: number; monday: Date; friday: Date; label: string }[] {
  return schedule.weeks.map((w) => {
    const monday = weekStartDate(start, w.week);
    const friday = new Date(monday); friday.setDate(monday.getDate() + 4);
    return { week: w.week, monday, friday, label: w.label };
  });
}

// ---------------- school age and adult refreshers ----------------
/** Oldest age that places in a K-12 grade. Older learners join Adult refreshers. Change this to suit your school. */
export const MAX_SCHOOL_AGE = 18;
export const ADULT_PROGRAM = { name: "Adult refreshers", building: "GED building" } as const;

export type Placement =
  | { program: "school"; grade: Grade; band: "K-2" | "3-5" | "6-8" | "9-12" }
  | { program: "early"; note: string }
  | { program: "adult-refreshers"; name: string; building: string; sessions: Period[]; anyGrade: true; mode: "part-time" };

const bandOf = (g: Grade): "K-2" | "3-5" | "6-8" | "9-12" => (g === "K" || +g <= 2 ? "K-2" : +g <= 5 ? "3-5" : +g <= 8 ? "6-8" : "9-12");

/** Where a learner belongs by age: a grade (age 5 = K ... 17-18 = grade 12), or Adult refreshers past MAX_SCHOOL_AGE. */
export function placeByAge(age: number, maxSchoolAge = MAX_SCHOOL_AGE): Placement {
  if (age > maxSchoolAge) return { program: "adult-refreshers", ...ADULT_PROGRAM, sessions: ADULT_SESSIONS, anyGrade: true, mode: "part-time" };
  if (age < 5) return { program: "early", note: "Too young for kindergarten; K starts at age 5." };
  const grade = GRADES[Math.min(12, Math.floor(age) - 5)];
  return { program: "school", grade, band: bandOf(grade) };
}

/** An adult refresher's schedule: any classes from any grades, part-time, meeting in the GED building's adult sessions. */
export function adultSchedule(classes: ClassPick[], daysPerWeek = 3): Schedule {
  const s = partTime(classes, daysPerWeek);
  return { ...s, summary: `${ADULT_PROGRAM.name} (${ADULT_PROGRAM.building}): ` + s.summary, location: `${ADULT_PROGRAM.name}, ${ADULT_PROGRAM.building}` };
}

// ---------------- advancement ----------------
/** The mastery bar: 80% on a check, assessment, course final or placement test. */
export const MASTERY = 0.8;
export type CheckKind = "pre-check" | "mid-unit check" | "end-of-unit assessment";

interface UnitRecord { lessons: string[]; scores: Partial<Record<CheckKind, number>>; testedOut?: boolean; }
interface AdvancementRecord {
  units: Record<string, UnitRecord>;
  /** Course finals by course id (g9-math), for testing out of a whole class. */
  finals: Record<string, number>;
  /** Grade placement assessments: grade -> subject -> best score. */
  placement: Record<string, Record<string, number>>;
}

const advStore = () => (typeof localStorage === "undefined" ? null : localStorage);
function readAdv(): AdvancementRecord {
  try {
    const raw = advStore()?.getItem(profileKey("advancement"));
    if (raw) { const r = JSON.parse(raw); return { units: r.units || {}, finals: r.finals || {}, placement: r.placement || {} }; }
  } catch { /* corrupt or unavailable storage */ }
  return { units: {}, finals: {}, placement: {} };
}
function writeAdv(r: AdvancementRecord) {
  try { advStore()?.setItem(profileKey("advancement"), JSON.stringify(r)); } catch { /* storage full or private mode */ }
}
/** Scores are 0-1; 0-100 is accepted and converted. */
const norm = (score: number) => Math.max(0, Math.min(1, score > 1 ? score / 100 : score));
const best = (a: number | undefined, b: number) => (a == null ? b : Math.max(a, b));
const unitRec = (r: AdvancementRecord, id: string) => (r.units[id] ||= { lessons: [], scores: {} });

/** Mark a daily lesson done. */
export function recordLesson(unitId: string, lessonId: string) {
  const r = readAdv(); const u = unitRec(r, unitId);
  if (!u.lessons.includes(lessonId)) u.lessons.push(lessonId);
  writeAdv(r);
}
/** Record a check or assessment. Retakes keep the best score. Passing the end-of-unit assessment before finishing the lessons tests out of the unit. */
export function recordCheck(unitId: string, kind: CheckKind, score: number) {
  const r = readAdv(); const u = unitRec(r, unitId); const s = norm(score);
  u.scores[kind] = best(u.scores[kind], s);
  if (kind === "end-of-unit assessment" && s >= MASTERY) {
    const unit = unitById(unitId);
    const all = unit ? lessonIds(unit) : [];
    if (all.some((id) => !u.lessons.includes(id))) u.testedOut = true;
  }
  writeAdv(r);
}
/** Record a whole-course final (test out of a class). */
export function recordCourseFinal(grade: Grade, subject: Subject, score: number) {
  const r = readAdv(); const id = courseId(grade, subject);
  r.finals[id] = best(r.finals[id], norm(score)); writeAdv(r);
}
/** Record one subject of a grade placement assessment. */
export function recordPlacement(grade: Grade, subject: Subject, score: number) {
  const r = readAdv(); const g = (r.placement[grade] ||= {});
  g[subject] = best(g[subject], norm(score)); writeAdv(r);
}
/** Clear the current profile's advancement record. */
export function resetAdvancement() { writeAdv({ units: {}, finals: {}, placement: {} }); }

export type UnitState = "not-started" | "in-progress" | "ready-for-assessment" | "complete" | "tested-out";
export interface UnitStatus {
  unitId: string; state: UnitState; lessonsDone: number; lessonsTotal: number;
  scores: Partial<Record<CheckKind, number>>;
  /** Mid-unit check below 80%: review is suggested, nothing is blocked. */
  needsReview: boolean;
}
export function unitStatus(unitId: string): UnitStatus {
  const unit = unitById(unitId);
  const rec = readAdv().units[unitId] || { lessons: [], scores: {} };
  const all = unit ? lessonIds(unit) : [];
  const done = all.filter((id) => rec.lessons.includes(id)).length;
  const end = rec.scores["end-of-unit assessment"];
  const mid = rec.scores["mid-unit check"];
  let state: UnitState;
  if (rec.testedOut) state = "tested-out";
  else if (done === all.length && all.length && end != null && end >= MASTERY) state = "complete";
  else if (done === all.length && all.length) state = "ready-for-assessment";
  else if (done || Object.keys(rec.scores).length) state = "in-progress";
  else state = "not-started";
  return { unitId, state, lessonsDone: done, lessonsTotal: all.length, scores: { ...rec.scores }, needsReview: mid != null && mid < MASTERY };
}
const passed = (s: UnitStatus) => s.state === "complete" || s.state === "tested-out";

export type CourseState = "not-started" | "in-progress" | "complete" | "tested-out";
export interface CourseStatus { courseId: string; grade: Grade; subject: Subject; state: CourseState; units: UnitStatus[]; final?: number; }
/** A class is tested out by testing out of every unit or by a course final of 80%+; complete when every unit is passed. */
export function courseStatus(grade: Grade, subject: Subject): CourseStatus {
  const id = courseId(grade, subject);
  const units = unitsFor(grade, subject).map((u) => unitStatus(u.id));
  const final = readAdv().finals[id];
  let state: CourseState;
  if ((final != null && final >= MASTERY) || (units.length && units.every((u) => u.state === "tested-out"))) state = "tested-out";
  else if (units.length && units.every(passed)) state = "complete";
  else if (units.some((u) => u.state !== "not-started")) state = "in-progress";
  else state = "not-started";
  return { courseId: id, grade, subject, state, units, final };
}

/** Core subjects of a grade for placement: every subject except the world language. */
const coreSubjects = (grade: Grade) => subjectsFor(grade).filter((s) => s !== "language");

export interface GradeStatus {
  grade: Grade; courses: CourseStatus[];
  /** Every class of the grade complete or tested out. */
  allClassesDone: boolean;
  /** Grade placement assessment: every core subject 80%+. */
  placementPassed: boolean;
  /** The grade is finished either way; the learner may move up. */
  done: boolean;
}
export function gradeStatus(grade: Grade): GradeStatus {
  const courses = subjectsFor(grade).map((s) => courseStatus(grade, s));
  const allClassesDone = courses.length > 0 && courses.every((c) => c.state === "complete" || c.state === "tested-out");
  const p = readAdv().placement[grade] || {};
  const core = coreSubjects(grade);
  const placementPassed = core.length > 0 && core.every((s) => (p[s] ?? 0) >= MASTERY);
  return { grade, courses, allClassesDone, placementPassed, done: allClassesDone || placementPassed };
}
/** Grades a learner in `current` may move up to: the next grade once `current` is done, and further while each next grade is done too. */
export function gradesCanMoveTo(current: Grade): Grade[] {
  const out: Grade[] = [];
  for (let i = GRADES.indexOf(current); i >= 0 && i < GRADES.length - 1 && gradeStatus(GRADES[i]).done; i++) out.push(GRADES[i + 1]);
  return out;
}

export interface NextStep {
  unitId?: string;
  action: "pre-check" | "lesson" | "mid-unit check" | "end-of-unit assessment" | "course done";
  lessonId?: string;
  /** What to tell the learner or parent. */
  note: string;
}
/** The next thing to do in one class, plus the test-out option. */
export function nextStep(grade: Grade, subject: Subject): NextStep {
  const c = courseStatus(grade, subject);
  if (c.state === "complete" || c.state === "tested-out") return { action: "course done", note: `${c.courseId} is ${c.state === "complete" ? "complete" : "tested out"}.` };
  const unit = unitsFor(grade, subject).find((u) => !passed(unitStatus(u.id)));
  if (!unit) return { action: "course done", note: `${c.courseId} is complete.` };
  const st = unitStatus(unit.id);
  const rec = readAdv().units[unit.id] || { lessons: [], scores: {} };
  const testOut = " Or take the end-of-unit assessment now to test out (80% to pass).";
  if (st.scores["pre-check"] == null) return { unitId: unit.id, action: "pre-check", note: `Start "${unit.title}" with its pre-check.` + testOut };
  const days = unit.days || [];
  for (const d of days) {
    if (d.kind === "lesson" && d.lesson && !rec.lessons.includes(d.lesson))
      return { unitId: unit.id, action: "lesson", lessonId: d.lesson, note: `Next lesson in "${unit.title}".` + (st.needsReview ? " The mid-unit check was under 80%, so review weeks 1-4 too." : "") + testOut };
    if (d.kind === "mid-unit check" && st.scores["mid-unit check"] == null)
      return { unitId: unit.id, action: "mid-unit check", note: `Take the mid-unit check for "${unit.title}".` };
  }
  const end = st.scores["end-of-unit assessment"];
  return { unitId: unit.id, action: "end-of-unit assessment",
    note: end == null ? `All lessons done. Take the end-of-unit assessment for "${unit.title}" (80% to pass).`
      : `Best score ${Math.round(end * 100)}%. Review and retake the end-of-unit assessment (80% to pass).` };
}
