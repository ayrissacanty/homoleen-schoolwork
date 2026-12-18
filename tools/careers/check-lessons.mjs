// Checks career lessons against tools/careers/LESSONS.md. Run: node tools/careers/check-lessons.mjs [course-id]
import { readFileSync, existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const doc = JSON.parse(readFileSync(path.join(ROOT, "curriculum/careers.json"), "utf8"));
const only = process.argv[2];
const errors = [];
let written = 0, missing = 0;
for (const c of doc.courses) {
  if (only && c.id !== only) continue;
  const f = path.join(ROOT, "curriculum/lessons/careers", `${c.id}.json`);
  if (!existsSync(f)) { missing += c.units.length; if (only) errors.push(`${c.id}: file missing`); continue; }
  let list;
  try { list = JSON.parse(readFileSync(f, "utf8")); } catch (e) { errors.push(`${c.id}: bad JSON ${e.message.slice(0, 80)}`); continue; }
  const byUnit = new Map(list.map((l) => [l.unit, l]));
  for (const u of c.units) {
    const l = byUnit.get(u.id), w = `${c.id} ${u.id}`;
    if (!l) { errors.push(`${w}: no lesson`); missing++; continue; }
    written++;
    if (l.id !== `${u.id}-lesson`) errors.push(`${w}: id should be ${u.id}-lesson`);
    if (l.subject !== "careers" || l.course !== c.id) errors.push(`${w}: subject/course wrong`);
    if (typeof l.title !== "string" || l.title.length < 3) errors.push(`${w}: missing title`);
    for (const k of ["blurb", "intro", "homework", "wrap", "live"]) if (typeof l[k] !== "string" || l[k].length < 10) errors.push(`${w}: missing ${k}`);
    if (!Array.isArray(l.points) || l.points.length < 4) errors.push(`${w}: needs 4+ points`);
    if (!Array.isArray(l.examples) || l.examples.length < 2) errors.push(`${w}: needs 2+ examples`);
    if (!l.glossary || Object.keys(l.glossary).length < 3) errors.push(`${w}: needs 3+ glossary terms`);
    if (!Array.isArray(l.whys) || l.whys.length < 2) errors.push(`${w}: needs 2+ whys`);
    const s = l.script || [];
    if (s.length < 8) errors.push(`${w}: script needs 8+ steps`);
    if (!s.some((x) => x.board?.lines?.length)) errors.push(`${w}: script needs a board step`);
    if (s.filter((x) => x.ask).length < 2) errors.push(`${w}: script needs 2+ ask steps`);
    for (const x of s) if (!x.say && !x.ask && !x.board) errors.push(`${w}: empty script step`);
    if (!Array.isArray(l.quiz) || l.quiz.length < 4) errors.push(`${w}: quiz needs 4+ questions`);
    for (const q of l.quiz || []) if (!q.q || !Array.isArray(q.c) || q.c.length !== 4 || !(q.a >= 0 && q.a < 4)) errors.push(`${w}: bad quiz question`);
    if (!l.practice?.game || !l.practice?.how) errors.push(`${w}: needs practice.game and practice.how`);
    if (!l.doTask?.task || !(l.doTask.minutes >= 10) || typeof l.doTask.adultPresent !== "boolean") errors.push(`${w}: bad doTask`);
    if (c.handsOn && l.doTask && l.doTask.adultPresent === false && /knife|stove|oven|weld|torch|chemical|saw|drill|engine|animal|dog|horse|cattle|fire/i.test(l.doTask.task)) errors.push(`${w}: hands-on doTask should have adultPresent true`);
    if (/homoleen (certifies|licenses|certified|licensed)/i.test(JSON.stringify(l))) errors.push(`${w}: must not say Homoleen certifies or licenses`);
  }
}
console.log(`career lessons: ${written} written, ${missing} missing`);
if (errors.length) { console.error(errors.slice(0, 40).join("\n")); if (errors.length > 40) console.error(`...and ${errors.length - 40} more`); process.exit(1); }
