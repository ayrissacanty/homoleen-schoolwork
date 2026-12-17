// homoleen-careers.ts
// Career and life-skill schools: 50 courses in 11 campus schools, each with units built from five lesson types
// (learn, practice, live, do, check), the real exam it prepares for, and a per-learner study-hours log.
// Homoleen gives a certificate of completion and an hours transcript, never a license.
// Data: curriculum/careers.json, built by tools/careers/build-careers.py.
import careersDoc from "./curriculum/careers.json";
import { profileKey } from "./homoleen-curriculum";

// ---------------- types ----------------
export type AgeBand = "explorer" | "teen" | "adult";
export type CareerLessonType = "learn" | "practice" | "live" | "do" | "check";

export interface CareerLesson {
  id: string; type: CareerLessonType; title: string;
  activity?: string; instructor?: string; note?: string; adultPresent?: boolean; passAt?: number;
}
export interface CareerUnit { id: string; n: number; title: string; lessons: CareerLesson[]; }
export interface Credential {
  name: string; notes: string;
  /** True when the issuer's own site was read to confirm the notes (see checkedOn). */
  checked: boolean; checkedOn?: string; source?: string;
}
export interface CareerCourse {
  id: string; n: number; title: string; school: string; bands: AgeBand[]; minAge: number;
  /** Suggested study hours for the whole course. */
  hours: number;
  /** Has fire, blades, heat, tools, animals or chemicals: real Do tasks need an adult present. */
  handsOn: boolean;
  /** Not on the original list; added because it fits the campus. */
  added: boolean;
  units: CareerUnit[]; interactive: string[]; credentials: Credential[]; hoursNote: string;
}
export interface CareerSchool { id: string; name: string; rooms: string[]; courses: string[]; }
export interface CareerRules {
  mastery: number; retakeWithinDays: number; idleMinutes: number;
  bands: Record<AgeBand, { label: string; minAge: number; maxAge: number | null; note: string }>;
  lessonTypes: Record<CareerLessonType, string>;
  safety: string; certificateNote: string;
}

const DOC = careersDoc as unknown as { rules: CareerRules; schools: CareerSchool[]; courses: CareerCourse[]; checkedOn: string };
export const CAREER_RULES: CareerRules = DOC.rules;
export const CAREER_SCHOOLS: CareerSchool[] = DOC.schools;
export const CAREER_COURSES: CareerCourse[] = DOC.courses;

// ---------------- lookups ----------------
const COURSE_INDEX = new Map(CAREER_COURSES.map((c) => [c.id, c]));
const LESSON_INDEX = new Map<string, { course: CareerCourse; unit: CareerUnit; lesson: CareerLesson }>();
for (const course of CAREER_COURSES) for (const unit of course.units) for (const lesson of unit.lessons) LESSON_INDEX.set(lesson.id, { course, unit, lesson });

export const careerCourse = (id: string) => COURSE_INDEX.get(id);
export const careerSchool = (id: string) => CAREER_SCHOOLS.find((s) => s.id === id);
export const careerLesson = (id: string) => LESSON_INDEX.get(id);
/** Courses taught in one campus school, in catalog order. */
export const coursesInSchool = (schoolId: string) => CAREER_COURSES.filter((c) => c.school === schoolId);

/** The age band for an age: 10-13 explorer, 14-18 teen, 19+ adult. Under 10 has no career band. */
export function bandForAge(age: number): AgeBand | null {
  for (const [band, b] of Object.entries(CAREER_RULES.bands) as [AgeBand, CareerRules["bands"][AgeBand]][])
    if (age >= b.minAge && (b.maxAge == null || age <= b.maxAge)) return band;
  return null;
}
/** Courses a learner of this age can take: their band is offered and they meet the course's minimum age. */
export function coursesForAge(age: number): CareerCourse[] {
  const band = bandForAge(age);
  if (!band) return [];
  return CAREER_COURSES.filter((c) => c.bands.includes(band) && age >= c.minAge);
}
/** Plain-language line on what a course leads to, for a course card. */
export function leadsTo(course: CareerCourse): string {
  return course.credentials.map((c) => c.name + (c.checked ? "" : " (rules not yet confirmed)")).join("; ");
}

// ---------------- hours log ----------------
// Active time in learn, practice, live and check counts, with the timer pausing after CAREER_RULES.idleMinutes idle.
// Do tasks count the minutes the learner enters, and only once an upload exists and someone signs off.
export interface StudySession { lessonId: string; start: number; end: number; minutes: number; }
export interface DoTask {
  lessonId: string; minutes: number; uploads: string[]; submittedAt: number;
  signedOffBy?: { name: string; role: "parent" | "mentor" | "instructor"; at: number };
}
export interface CheckAttempt { lessonId: string; score: number; at: number; }
interface CareerLog { sessions: StudySession[]; doTasks: DoTask[]; checks: CheckAttempt[]; }

const store = () => (typeof localStorage === "undefined" ? null : localStorage);
const LOG_KEY = () => profileKey("careers");
function readLog(): CareerLog {
  try { const raw = store()?.getItem(LOG_KEY()); if (raw) return JSON.parse(raw); } catch { /* corrupt or unavailable */ }
  return { sessions: [], doTasks: [], checks: [] };
}
function writeLog(log: CareerLog) {
  try { store()?.setItem(LOG_KEY(), JSON.stringify(log)); } catch { /* storage full or private mode */ }
}

/** A running study timer for one lesson. Call activity() on input; time stops counting after the idle limit. */
export class StudyTimer {
  private activeMs = 0;
  private lastTick: number;
  private readonly started: number;
  private stopped = false;
  constructor(readonly lessonId: string, private now: () => number = () => Date.now()) {
    if (!LESSON_INDEX.has(lessonId)) throw new Error(`Unknown career lesson ${lessonId}`);
    if (LESSON_INDEX.get(lessonId)!.lesson.type === "do") throw new Error("Do tasks are logged with submitDoTask, not a timer");
    this.started = this.lastTick = this.now();
  }
  /** Counts time since the last activity, up to the idle limit. */
  activity() {
    if (this.stopped) return;
    const t = this.now();
    this.activeMs += Math.min(t - this.lastTick, CAREER_RULES.idleMinutes * 60_000);
    this.lastTick = t;
  }
  get minutes() { return Math.floor(this.activeMs / 60_000); }
  /** Stops the timer and saves the session. Returns the minutes logged. */
  stop(): number {
    if (this.stopped) return this.minutes;
    this.activity();
    this.stopped = true;
    const minutes = this.minutes;
    if (minutes > 0) {
      const log = readLog();
      log.sessions.push({ lessonId: this.lessonId, start: this.started, end: this.now(), minutes });
      writeLog(log);
    }
    return minutes;
  }
}

/** Saves a Do task's upload(s) and the minutes the learner spent. It counts once signed off. */
export function submitDoTask(lessonId: string, minutes: number, uploads: string[], at = Date.now()): DoTask {
  const hit = LESSON_INDEX.get(lessonId);
  if (!hit || hit.lesson.type !== "do") throw new Error(`${lessonId} is not a Do task`);
  if (!uploads.length) throw new Error("A Do task needs a photo or video upload");
  const task: DoTask = { lessonId, minutes: Math.max(0, Math.round(minutes)), uploads, submittedAt: at };
  const log = readLog();
  log.doTasks = log.doTasks.filter((d) => d.lessonId !== lessonId).concat(task);
  writeLog(log);
  return task;
}
/** A parent, mentor or instructor confirms the Do task was done. */
export function signOffDoTask(lessonId: string, name: string, role: "parent" | "mentor" | "instructor", at = Date.now()): boolean {
  const log = readLog();
  const task = log.doTasks.find((d) => d.lessonId === lessonId);
  if (!task || !name.trim()) return false;
  task.signedOffBy = { name: name.trim(), role, at };
  writeLog(log);
  return true;
}

// ---------------- checks, retakes and test-out ----------------
export type CheckResult = "passed" | "retake-open" | "retake-closed";
/** Records a unit check. 80% passes; a failed first try opens one retake within 2 weeks. */
export function recordCheck(lessonId: string, score: number, at = Date.now()): CheckResult {
  const hit = LESSON_INDEX.get(lessonId);
  if (!hit || hit.lesson.type !== "check") throw new Error(`${lessonId} is not a unit check`);
  const log = readLog();
  const prior = log.checks.filter((c) => c.lessonId === lessonId);
  log.checks.push({ lessonId, score, at });
  writeLog(log);
  if (score >= CAREER_RULES.mastery) return "passed";
  const first = prior[0]?.at ?? at;
  const windowOpen = at - first <= CAREER_RULES.retakeWithinDays * 86_400_000;
  return prior.length === 0 && windowOpen ? "retake-open" : "retake-closed";
}
/** Test out of a whole course at 80%: every unit counts as passed. */
export function testOutOfCourse(courseId: string, score: number, at = Date.now()): boolean {
  const course = COURSE_INDEX.get(courseId);
  if (!course || score < CAREER_RULES.mastery) return false;
  const log = readLog();
  for (const u of course.units) log.checks.push({ lessonId: `${u.id}-check`, score, at });
  writeLog(log);
  return true;
}

// ---------------- progress and transcript ----------------
export interface UnitStatus { unitId: string; title: string; passed: boolean; bestScore: number | null; minutes: number; }
export interface CourseStatus {
  courseId: string; title: string; units: UnitStatus[]; unitsPassed: number; complete: boolean;
  minutesByType: Record<CareerLessonType, number>; totalMinutes: number; suggestedHours: number;
}
export function courseStatus(courseId: string): CourseStatus | undefined {
  const course = COURSE_INDEX.get(courseId);
  if (!course) return;
  const log = readLog();
  const minutesByType: Record<CareerLessonType, number> = { learn: 0, practice: 0, live: 0, do: 0, check: 0 };
  const unitMinutes = new Map<string, number>();
  const add = (lessonId: string, m: number) => {
    const hit = LESSON_INDEX.get(lessonId);
    if (!hit || hit.course.id !== courseId) return;
    minutesByType[hit.lesson.type] += m;
    unitMinutes.set(hit.unit.id, (unitMinutes.get(hit.unit.id) || 0) + m);
  };
  for (const s of log.sessions) add(s.lessonId, s.minutes);
  for (const d of log.doTasks) if (d.signedOffBy) add(d.lessonId, d.minutes);
  const units = course.units.map((u) => {
    const scores = log.checks.filter((c) => c.lessonId === `${u.id}-check`).map((c) => c.score);
    const best = scores.length ? Math.max(...scores) : null;
    return { unitId: u.id, title: u.title, passed: best != null && best >= CAREER_RULES.mastery, bestScore: best, minutes: unitMinutes.get(u.id) || 0 };
  });
  const unitsPassed = units.filter((u) => u.passed).length;
  const totalMinutes = Object.values(minutesByType).reduce((a, b) => a + b, 0);
  return { courseId, title: course.title, units, unitsPassed, complete: unitsPassed === units.length, minutesByType, totalMinutes, suggestedHours: course.hours };
}

/** A short code that changes if the transcript's numbers are edited, printed on the transcript. */
function verificationCode(text: string): string {
  let h = 2166136261;
  for (let i = 0; i < text.length; i++) { h ^= text.charCodeAt(i); h = Math.imul(h, 16777619); }
  return (h >>> 0).toString(36).toUpperCase().padStart(7, "0");
}
export interface Transcript {
  learner: string; issued: string; code: string; note: string;
  courses: (CourseStatus & { leadsTo: string; doTasks: { lesson: string; minutes: number; signedOffBy: string; uploads: number }[] })[];
}
/** The study-hours transcript for the current profile: every course with logged time or checks. */
export function careerTranscript(learnerName: string, at = new Date()): Transcript {
  const log = readLog();
  const touched = new Set<string>();
  for (const id of [...log.sessions.map((s) => s.lessonId), ...log.doTasks.map((d) => d.lessonId), ...log.checks.map((c) => c.lessonId)]) {
    const hit = LESSON_INDEX.get(id);
    if (hit) touched.add(hit.course.id);
  }
  const courses = CAREER_COURSES.filter((c) => touched.has(c.id)).map((c) => ({
    ...(courseStatus(c.id) as CourseStatus),
    leadsTo: leadsTo(c),
    doTasks: log.doTasks.filter((d) => LESSON_INDEX.get(d.lessonId)?.course.id === c.id).map((d) => ({
      lesson: LESSON_INDEX.get(d.lessonId)!.lesson.title, minutes: d.minutes, uploads: d.uploads.length,
      signedOffBy: d.signedOffBy ? `${d.signedOffBy.name} (${d.signedOffBy.role})` : "not signed off",
    })),
  }));
  const issued = at.toISOString().slice(0, 10);
  const code = verificationCode(JSON.stringify([learnerName, issued, courses.map((c) => [c.courseId, c.totalMinutes, c.unitsPassed])]));
  return { learner: learnerName, issued, code, note: CAREER_RULES.certificateNote, courses };
}
/** The transcript as printable HTML (open it and print to PDF). */
export function transcriptHtml(t: Transcript): string {
  const esc = (s: string) => s.replace(/[&<>"]/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]!));
  const hrs = (m: number) => (m / 60).toFixed(1);
  const rows = t.courses.map((c) => `
    <section><h2>${esc(c.title)}</h2>
      <p>${c.unitsPassed} of ${c.units.length} units passed${c.complete ? " (complete)" : ""}. ${hrs(c.totalMinutes)} study hours logged of about ${c.suggestedHours} suggested.</p>
      <p>Learn ${hrs(c.minutesByType.learn)} h, practice ${hrs(c.minutesByType.practice)} h, live ${hrs(c.minutesByType.live)} h, do ${hrs(c.minutesByType.do)} h, checks ${hrs(c.minutesByType.check)} h.</p>
      <table><tr><th>Unit</th><th>Best check</th><th>Hours</th></tr>${c.units.map((u) => `<tr><td>${esc(u.title)}</td><td>${u.bestScore == null ? "-" : Math.round(u.bestScore * 100) + "%"}</td><td>${hrs(u.minutes)}</td></tr>`).join("")}</table>
      ${c.doTasks.length ? `<p>Do tasks: ${c.doTasks.map((d) => `${esc(d.lesson)}, ${d.minutes} min, ${esc(d.signedOffBy)}`).join("; ")}</p>` : ""}
      <p>Prepares for: ${esc(c.leadsTo)}</p></section>`).join("");
  return `<!doctype html><html><head><meta charset="utf-8"><title>Homoleen study transcript</title>
<style>body{font:14px/1.5 Georgia,serif;margin:2em;color:#2b2118}h1{color:#7a2e1d}table{border-collapse:collapse}td,th{border:1px solid #c9b79c;padding:2px 8px;text-align:left}</style></head>
<body><h1>Homoleen study transcript</h1><p>${esc(t.learner)}, issued ${t.issued}. Verification code ${t.code}.</p><p>${esc(t.note)}</p>${rows}</body></html>`;
}
