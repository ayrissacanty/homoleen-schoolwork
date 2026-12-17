// Checks that the curriculum is complete: every grade K-12, every unit has objectives, an 8-week plan,
// assessments and at least one lesson, and every lesson is well formed. Run: node tools/validate.mjs
import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const read = (p) => JSON.parse(readFileSync(path.join(ROOT, p), "utf8"));
const errors = [];
const err = (m) => errors.push(m);
const SUBJECTS = new Set(["math", "ela", "science", "history", "language", "careers", "life", "art", "tech"]);

// lessons
const lessons = new Map();
for (const f of readdirSync(path.join(ROOT, "curriculum/lessons")).filter((f) => f.endsWith(".json")).sort()) {
  const list = read(`curriculum/lessons/${f}`);
  if (!Array.isArray(list)) { err(`${f}: not an array`); continue; }
  for (const l of list) {
    const where = `${f} ${l.id}`;
    if (!l.id) { err(`${f}: lesson without id`); continue; }
    if (lessons.has(l.id)) err(`${where}: duplicate id (also in ${lessons.get(l.id).file})`);
    lessons.set(l.id, { ...l, file: f });
    if (!SUBJECTS.has(l.subject)) err(`${where}: unknown subject ${l.subject}`);
    for (const k of ["title", "intro", "homework"]) if (!l[k] || typeof l[k] !== "string") err(`${where}: missing ${k}`);
    if (!Array.isArray(l.points) || l.points.length < 2) err(`${where}: needs at least 2 teaching points`);
    if (!l.glossary || typeof l.glossary !== "object") err(`${where}: missing glossary`);
    if (f.startsWith("grade-")) {
      // lessons written for this repo meet the full bar
      if (!l.examples?.length || l.examples.length < 2) err(`${where}: needs at least 2 examples`);
      if (!l.whys?.length || l.whys.length < 2) err(`${where}: needs at least 2 whys`);
      if (Object.keys(l.glossary || {}).length < 3) err(`${where}: needs at least 3 glossary words`);
      if (!Array.isArray(l.script) || l.script.length < 6) err(`${where}: needs a teacher script of at least 6 steps`);
      if (!Array.isArray(l.quiz) || l.quiz.length < 3) err(`${where}: needs a quiz of at least 3 questions`);
      for (const q of l.quiz || []) if (!q.q || !Array.isArray(q.c) || !(q.a >= 0 && q.a < q.c.length)) err(`${where}: bad quiz question ${JSON.stringify(q).slice(0, 80)}`);
      if (!l.unit) err(`${where}: missing unit`);
      if (!l.wrap) err(`${where}: missing wrap`);
    }
    for (const s of l.script || []) if (typeof s === "object" && !s.say && !s.board && !s.ask && !s.read) err(`${where}: empty script step`);
  }
}

// daily lessons (tools/DAILY_LESSONS.md)
const daily = new Map();
const dailyDir = path.join(ROOT, "curriculum/lessons/daily");
for (const f of readdirSync(dailyDir).filter((f) => f.endsWith(".json")).sort()) {
  let list;
  try { list = read(`curriculum/lessons/daily/${f}`); } catch (e) { err(`daily/${f}: not valid JSON (${e.message.slice(0, 80)})`); continue; }
  for (const l of list) {
    const where = `daily/${f} ${l.id}`;
    if (daily.has(l.id) || lessons.has(l.id)) err(`${where}: duplicate id`);
    daily.set(l.id, l);
    if (!SUBJECTS.has(l.subject)) err(`${where}: unknown subject ${l.subject}`);
    for (const k of ["title", "intro", "homework", "wrap", "unit"]) if (!l[k] || typeof l[k] !== "string") err(`${where}: missing ${k}`);
    if (!Array.isArray(l.points) || l.points.length < 3) err(`${where}: needs at least 3 teaching points`);
    if (!Array.isArray(l.examples) || l.examples.length < 2) err(`${where}: needs at least 2 examples`);
    if (!l.glossary || Object.keys(l.glossary).length < 1) err(`${where}: needs glossary words`);
    if (!Array.isArray(l.script) || l.script.length < 5) err(`${where}: needs a script of at least 5 steps`);
    if (!Array.isArray(l.quiz) || l.quiz.length < 2) err(`${where}: needs at least 2 exit-ticket questions`);
    for (const q of l.quiz || []) if (!q.q || !Array.isArray(q.c) || !(q.a >= 0 && q.a < q.c.length)) err(`${where}: bad quiz question`);
    for (const st of l.script || []) if (typeof st !== "object" || (!st.say && !st.board && !st.ask && !st.read)) err(`${where}: empty script step`);
  }
}

// grades and units
const GRADES = ["K", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"];
const used = new Set();
const dailyMissing = {};
let units = 0;
for (const g of GRADES) {
  let doc;
  try { doc = read(`curriculum/grades/grade-${g.toLowerCase()}.json`); } catch { err(`grade ${g}: no grade file`); continue; }
  // four core subjects x four quarters, plus a world language (four units) in grades 7-12
  const expected = g !== "K" && +g >= 7 ? 20 : 16;
  if (doc.units.length !== expected) err(`grade ${g}: expected ${expected} units, found ${doc.units.length}`);
  for (const u of doc.units) {
    units++;
    const where = `grade ${g} ${u.id}`;
    if (!u.objectives || u.objectives.length < 3) err(`${where}: needs at least 3 objectives`);
    if (!Array.isArray(u.weekPlan) || u.weekPlan.length !== 8) err(`${where}: needs an 8-week plan (has ${u.weekPlan?.length || 0})`);
    for (const k of ["preCheck", "midUnit", "endOfUnit"]) if (!u.assessments?.[k]) err(`${where}: missing assessments.${k}`);
    if (!u.lessons?.length) err(`${where}: no lessons`);
    if (!Array.isArray(u.days) || u.days.length !== 40) err(`${where}: needs a 40-day calendar (run tools/build-catalog.mjs)`);
    const missingDaily = (u.days || []).filter((d) => d.kind === "lesson" && !daily.has(d.lesson)).length;
    if (missingDaily) dailyMissing[`grade ${g} ${u.subject}`] = (dailyMissing[`grade ${g} ${u.subject}`] || 0) + missingDaily;
    for (const d of u.days || []) if (d.kind === "lesson" && daily.has(d.lesson) && daily.get(d.lesson).unit !== u.id) err(`${where}: daily lesson ${d.lesson} names unit ${daily.get(d.lesson).unit}`);
    for (const id of u.lessons || []) {
      if (!lessons.has(id)) err(`${where}: lesson ${id} does not exist`);
      if (used.has(id)) err(`${where}: lesson ${id} is already placed in another unit`);
      used.add(id);
    }
  }
}

// gap modules (curriculum/gap-modules.json): every listed lesson exists, belongs to the module and is in session order
const gapDoc = read("curriculum/gap-modules.json");
let gapWritten = 0;
for (const m of gapDoc.modules) {
  if (!m.lessons?.length) continue;
  gapWritten++;
  const where = `gap module ${m.id}`;
  if (m.lessons.length !== m.weeks * m.sessionsPerWeek) err(`${where}: ${m.lessons.length} lessons for ${m.weeks} weeks x ${m.sessionsPerWeek} sessions`);
  if (!Array.isArray(m.weekPlan) || m.weekPlan.length !== m.weeks) err(`${where}: needs a week plan with ${m.weeks} lines`);
  if (!m.preCheck?.length || m.preCheck.length < 5) err(`${where}: needs a pre-check of 5 to 8 items`);
  if (!m.checkpoint?.items?.length) err(`${where}: missing checkpoint`);
  for (const q of [...(m.preCheck || []), ...(m.checkpoint?.items || [])]) if (!q.q || !Array.isArray(q.c) || !(q.a >= 0 && q.a < q.c.length)) err(`${where}: bad check item ${JSON.stringify(q).slice(0, 80)}`);
  for (const q of m.preCheck || []) if (!m.lessons.includes(q.lesson)) err(`${where}: pre-check item points to ${q.lesson}, not in the module`);
  m.lessons.forEach((id, i) => {
    const l = lessons.get(id);
    if (!l) return err(`${where}: lesson ${id} does not exist`);
    if (l.module !== m.id) err(`${where}: lesson ${id} names module ${l.module}`);
    if (used.has(id)) err(`${where}: lesson ${id} is also placed in a grade unit`);
    const want = `gap-${m.id.toLowerCase()}-w${Math.floor(i / m.sessionsPerWeek) + 1}s${(i % m.sessionsPerWeek) + 1}`;
    if (id !== want) err(`${where}: lesson ${i + 1} is ${id}, expected ${want}`);
    if (!l.examples?.length || l.examples.length < 2) err(`${where} ${id}: needs at least 2 examples`);
    if (!Array.isArray(l.script) || l.script.length < 5) err(`${where} ${id}: needs a script of at least 5 steps`);
    if (!l.script?.some((s) => s.board) || !l.script?.some((s) => s.ask)) err(`${where} ${id}: script needs a board step and an ask step`);
    if (!Array.isArray(l.quiz) || l.quiz.length < 2) err(`${where} ${id}: needs at least 2 exit-ticket questions`);
    for (const q of l.quiz || []) if (!q.q || !Array.isArray(q.c) || !(q.a >= 0 && q.a < q.c.length)) err(`${where} ${id}: bad quiz question`);
  });
}
for (const l of lessons.values()) if (l.file.startsWith("gap-") && !gapDoc.modules.some((m) => m.lessons?.includes(l.id))) err(`${l.file} ${l.id}: lesson is not listed in its gap module`);

const unusedNew = [...lessons.values()].filter((l) => l.file.startsWith("grade-") && !used.has(l.id));
for (const l of unusedNew) err(`${l.file} ${l.id}: lesson is not listed in any unit`);

const imported = [...lessons.values()].filter((l) => !l.file.startsWith("grade-") && !l.file.startsWith("gap-"));
const gapLessons = [...lessons.values()].filter((l) => l.file.startsWith("gap-")).length;
console.log(`${GRADES.length} grades, ${units} units, ${lessons.size} lessons (${lessons.size - imported.length - gapLessons} written for units, ${gapLessons} for gap modules, ${imported.length} imported, ${imported.filter((l) => used.has(l.id)).length} of them placed in units)`);
const missingTotal = Object.values(dailyMissing).reduce((a, b) => a + b, 0);
console.log(`gap modules: ${gapWritten} of ${gapDoc.modules.length} have lessons`);
console.log(`daily lessons: ${daily.size} written, ${missingTotal} still to write (${units * 36} in all)`);
if (missingTotal) {
  const done = Object.keys(dailyMissing);
  console.log("still missing daily lessons in: " + done.join(", "));
  err(`${missingTotal} daily lessons still to write`);
}
// career and life-skill schools (curriculum/careers.json, built by tools/careers/build-careers.py)
{
  const doc = read("curriculum/careers.json");
  const bands = new Set(Object.keys(doc.rules?.bands || {}));
  const types = ["learn", "practice", "live", "do", "check"];
  const schools = new Map((doc.schools || []).map((s) => [s.id, s]));
  const ids = new Set();
  if (doc.rules?.mastery !== 0.8) err("careers: mastery bar must be 0.8, as in the K-12 curriculum");
  for (const c of doc.courses || []) {
    const where = `careers ${c.id}`;
    if (ids.has(c.id)) err(`${where}: duplicate id`);
    ids.add(c.id);
    if (!schools.has(c.school)) err(`${where}: unknown school ${c.school}`);
    else if (!schools.get(c.school).courses.includes(c.id)) err(`${where}: not listed in its school`);
    if (!c.bands?.length || c.bands.some((b) => !bands.has(b))) err(`${where}: bad age bands`);
    if (!(c.hours > 0)) err(`${where}: needs suggested hours`);
    if (!Array.isArray(c.units) || c.units.length < 4) err(`${where}: needs at least 4 units`);
    if (!c.interactive?.length) err(`${where}: needs interactive lessons`);
    if (!c.credentials?.length) err(`${where}: needs at least one credential or "No standard exam"`);
    for (const cr of c.credentials || []) if (cr.checked && cr.source && !/^https:\/\//.test(cr.source)) err(`${where}: credential source must be https`);
    for (const u of c.units || []) {
      const got = (u.lessons || []).map((l) => l.type);
      if (types.some((t) => !got.includes(t))) err(`${where} ${u.id}: needs learn, practice, live, do and check lessons`);
      for (const l of u.lessons || []) { if (ids.has(l.id)) err(`${where} ${l.id}: duplicate lesson id`); ids.add(l.id); }
    }
    if (/(license|licence)d? (by|from) homoleen/i.test(JSON.stringify(c))) err(`${where}: must not say Homoleen grants a license`);
  }
  console.log(`career schools: ${(doc.courses || []).length} courses in ${schools.size} schools, ${(doc.courses || []).reduce((a, c) => a + c.units.length, 0)} units`);
}
if (errors.length) {
  console.error(`\n${errors.length} problem(s):`);
  for (const e of errors.slice(0, 60)) console.error(" - " + e);
  if (errors.length > 60) console.error(` ...and ${errors.length - 60} more`);
  process.exit(1);
}
console.log("Curriculum is complete.");
