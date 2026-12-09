// homoleen-schedule.ts
// The school day and year, from the campus bell schedule (sources/campus/schedule.js) and the K-12 plan's calendar.
// NPC crowds call whereToBe() each tick so they head to class during periods instead of wandering.
import { unitForWeek, type Grade, type Subject, type UnitDef } from "./homoleen-curriculum";

export interface Period { id: string; name: string; s: number; e: number; cls?: number; brk?: boolean; lunch?: boolean; club?: boolean; }

/** K-12 day. s/e are hours (8.5 = 8:30 AM). Friday is test day. */
export const PERIODS: Period[] = [
  { id: "home", name: "Homeroom", s: 7.75, e: 8.0 },
  { id: "p1", name: "Period 1", s: 8.0, e: 8.83, cls: 1 },
  { id: "p2", name: "Period 2", s: 8.92, e: 9.75, cls: 2 },
  { id: "p3", name: "Period 3", s: 9.83, e: 10.67, cls: 3 },
  { id: "recess", name: "Recess / Break", s: 10.67, e: 11.0, brk: true },
  { id: "p4", name: "Period 4", s: 11.0, e: 11.83, cls: 4 },
  { id: "lunch", name: "Lunch", s: 11.83, e: 12.5, lunch: true },
  { id: "p5", name: "Period 5", s: 12.5, e: 13.33, cls: 5 },
  { id: "p6", name: "Period 6", s: 13.42, e: 14.25, cls: 6 },
  { id: "club", name: "Clubs & Tutoring", s: 14.25, e: 15.25, club: true },
];
export const ADULT_SESSIONS: Period[] = [
  { id: "a1", name: "Morning Session", s: 9, e: 10.5, cls: 1 },
  { id: "a2", name: "Afternoon Session", s: 13, e: 14.5, cls: 2 },
  { id: "a3", name: "Evening Session", s: 18, e: 19.5, cls: 3 },
];

/** Which subject each class period teaches. Periods 5 and 6 are electives and the intervention block (gap modules). */
export const PERIOD_SUBJECT: Record<number, Subject | "elective" | "intervention"> = { 1: "ela", 2: "math", 3: "science", 4: "history", 5: "elective", 6: "intervention" };

export const isSchoolDay = (dow: number) => dow >= 1 && dow <= 5;
export function periodAt(h: number, list = PERIODS): Period | null { return list.find((p) => h >= p.s && h < p.e) ?? null; }
export function nextPeriod(h: number, list = PERIODS): Period | null { return list.find((p) => p.s > h) ?? null; }
export const fmtH = (h: number) => {
  const H = Math.floor(h), m = Math.round((h - H) * 60), hh = ((H + 11) % 12) + 1;
  return `${hh}:${String(m).padStart(2, "0")} ${H < 12 ? "AM" : "PM"}`;
};
/** Staggered so not every class quizzes on the same day: quiz when (lessonNo + courseIdx) % 3 == 2; test on Fridays. */
export function assessmentFor(courseIdx: number, dow: number, lessonNo: number): "test" | "quiz" | null {
  if (dow === 5) return "test";
  return (lessonNo + courseIdx) % 3 === 2 ? "quiz" : null;
}

/** School-year week (1-36) for a date, counted from the first Monday of the year's start date. Outside the year returns null. */
export function schoolWeek(date: Date, yearStart: Date): number | null {
  const days = Math.floor((date.getTime() - yearStart.getTime()) / 864e5);
  const w = Math.floor(days / 7) + 1;
  return w >= 1 && w <= 36 ? w : null;
}
/** What a calendar week is for: diagnostic week 1, review/benchmark weeks 9, 18, 27, end-of-year week 36, otherwise teaching. */
export function weekKind(week: number): "diagnostic" | "benchmark" | "end-of-year" | "teaching" {
  if (week === 1) return "diagnostic";
  if (week === 36) return "end-of-year";
  return week % 9 === 0 ? "benchmark" : "teaching";
}

export interface Destination { kind: "class" | "break" | "lunch" | "club" | "home" | "free"; period: Period | null; subject?: Subject | "elective" | "intervention"; unit?: UnitDef | null; }

/** Where a learner (or an NPC student of a grade) should be at hour h on weekday dow in school week `week`. Feed this into the crowd loop. */
export function whereToBe(grade: Grade, h: number, dow: number, week: number): Destination {
  if (!isSchoolDay(dow)) return { kind: "free", period: null };
  const p = periodAt(h);
  if (!p) return { kind: h < PERIODS[0].s || h >= PERIODS[PERIODS.length - 1].e ? "home" : "free", period: null };
  if (p.brk) return { kind: "break", period: p };
  if (p.lunch) return { kind: "lunch", period: p };
  if (p.club) return { kind: "club", period: p };
  if (!p.cls) return { kind: "class", period: p };
  // grades 7-12 take their world language (Spanish) in the elective period
  const subject = p.cls === 5 && grade !== "K" && +grade >= 7 ? "language" : PERIOD_SUBJECT[p.cls];
  const unit = subject === "elective" || subject === "intervention" ? null : unitForWeek(grade, subject, week);
  return { kind: "class", period: p, subject, unit };
}

/** Weight 0-1 for how strongly an NPC should be pulled toward its class room right now (1 during class, ramping up 10 minutes before). */
export function classPull(h: number): number {
  const p = periodAt(h);
  if (p?.cls) return 1;
  const n = nextPeriod(h);
  if (n?.cls && n.s - h <= 1 / 6) return 1 - (n.s - h) * 6;
  return 0;
}
