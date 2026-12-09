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

const unusedNew = [...lessons.values()].filter((l) => l.file.startsWith("grade-") && !used.has(l.id));
for (const l of unusedNew) err(`${l.file} ${l.id}: lesson is not listed in any unit`);

const imported = [...lessons.values()].filter((l) => !l.file.startsWith("grade-"));
console.log(`${GRADES.length} grades, ${units} units, ${lessons.size} lessons (${lessons.size - imported.length} written for units, ${imported.length} imported, ${imported.filter((l) => used.has(l.id)).length} of them placed in units)`);
const missingTotal = Object.values(dailyMissing).reduce((a, b) => a + b, 0);
console.log(`daily lessons: ${daily.size} written, ${missingTotal} still to write (${units * 36} in all)`);
if (missingTotal) {
  const done = Object.keys(dailyMissing);
  console.log("still missing daily lessons in: " + done.join(", "));
  err(`${missingTotal} daily lessons still to write`);
}
if (errors.length) {
  console.error(`\n${errors.length} problem(s):`);
  for (const e of errors.slice(0, 60)) console.error(" - " + e);
  if (errors.length > 60) console.error(` ...and ${errors.length - 60} more`);
  process.exit(1);
}
console.log("Curriculum is complete.");
