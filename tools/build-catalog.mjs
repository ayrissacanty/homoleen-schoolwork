// Builds the curriculum from the K-12 scope and sequence (sources/docs/k12-scope-and-sequence.md).
//  - Creates curriculum/grades/<grade>.json for any grade that has none yet (units with standards, empty week plans).
//  - Rebuilds curriculum/catalog.json, the index the README tells integrators to load.
// Run: node tools/build-catalog.mjs
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const md = readFileSync(path.join(ROOT, "sources/docs/k12-scope-and-sequence.md"), "utf8");
const GRADES = ["K", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"];
const SUBJECTS = ["math", "ela", "science", "history"];
const SUBJECT_NAME = { math: "Math", ela: "English language arts", science: "Science", history: "Social studies" };
// the 40 class days of a unit: 36 lessons and 4 checkpoints (see tools/DAILY_LESSONS.md)
const CHECK = { "1-1": "pre-check", "4-5": "mid-unit check", "8-4": "review", "8-5": "end-of-unit assessment" };
const unitDays = (unitId) => {
  const days = [];
  for (let w = 1; w <= 8; w++) for (let d = 1; d <= 5; d++) {
    const kind = CHECK[`${w}-${d}`];
    days.push(kind ? { week: w, day: d, kind } : { week: w, day: d, kind: "lesson", lesson: `${unitId}-w${w}d${d}` });
  }
  return days;
};
// world language (Spanish by default), grades 7-12, period 5: units live in the grade files, not the scope doc table
const LANGUAGE_COURSES = { 7: "Spanish I, part 1", 8: "Spanish I, part 2", 9: "Spanish II", 10: "Spanish III", 11: "Spanish IV", 12: "Spanish V" };
const band = (g) => (g === "K" || +g <= 2 ? "K-2" : +g <= 5 ? "3-5" : +g <= 8 ? "6-8" : "9-12");

// split into "## Kindergarten" / "## Grade N" sections
const sections = {};
for (const part of md.split(/\n(?=## )/)) {
  const m = part.match(/^## (Kindergarten|Grade (\d+))\n/);
  if (m) sections[m[2] || "K"] = part;
}

function parseCell(text) {
  const t = text.replace(/\*\*\\\[Confirm[^\]]*\\\]\*\*/g, "").trim();
  const standards = [...t.matchAll(/\(([^()]*\d[^()]*)\)/g)].flatMap((m) => m[1].split(/,\s*/)).map((s) => s.trim()).filter(Boolean);
  const title = t.replace(/\s*\([^()]*\d[^()]*\)/g, "").replace(/\s+;/g, ";").trim();
  return { title, standards };
}

const gradesDir = path.join(ROOT, "curriculum/grades");
mkdirSync(gradesDir, { recursive: true });
const catalog = {
  title: "Homoleen K-12 Core Curriculum",
  standards: { math: "Common Core State Standards", ela: "Common Core State Standards", science: "Next Generation Science Standards (NGSS)", history: "C3 Framework for Social Studies" },
  year: { weeks: 36, quarters: 4, teachWeeksPerQuarter: 8, reviewWeek: 9, note: "Week 1 is the diagnostic week; weeks 9, 18 and 27 are review, reteach and benchmark; week 36 is the end-of-year assessment." },
  masteryBar: 0.8,
  lessonsPerUnit: { classDays: 40, lessons: 36, checkpointDays: ["week 1 day 1: pre-check", "week 4 day 5: mid-unit check", "week 8 day 4: review", "week 8 day 5: end-of-unit assessment"] },
  checkpoints: ["Pre-check on day 1 of a unit (5-8 questions)", "Exit tickets 2-3 times a week", "Mid-unit check", "End-of-unit assessment at the 80% mastery bar", "Quarterly benchmark in weeks 9, 18 and 27; end-of-year assessment in week 36"],
  fluencyTargets: { "1": 60, "2": 100, "3": 112, "4": 133, "5": 146, "6": 146 },
  grades: [],
  gapModules: "curriculum/gap-modules.json",
  electives: "curriculum/electives.json",
};

for (const g of GRADES) {
  const sec = sections[g];
  if (!sec) throw new Error("scope and sequence has no section for grade " + g);
  const lines = sec.split("\n").filter((l) => l.startsWith("|"));
  const header = lines[0].split("|").slice(2, 6).map((s) => s.trim().replace(/\s*\*\*\\\[Confirm[^\]]*\\\]\*\*/g, ""));
  const rows = lines.filter((l) => /^\| Q\d/.test(l));
  const endOfYear = (sec.match(/\*\*(End of year|Graduation profile):\*\* (.*)/) || [])[2] || "";
  const units = [];
  for (const row of rows) {
    const cells = row.split("|").slice(1, -1).map((c) => c.trim());
    const q = +cells[0].slice(1);
    SUBJECTS.forEach((subject, i) => {
      const { title, standards } = parseCell(cells[i + 1]);
      units.push({ id: `g${g.toLowerCase()}-${subject}-q${q}`, grade: g, subject, course: header[i], quarter: q, weeks: `${(q - 1) * 9 + 1}-${(q - 1) * 9 + 8}`, title, standards });
    });
  }
  const file = path.join(gradesDir, `grade-${g.toLowerCase()}.json`);
  let doc;
  if (existsSync(file)) {
    doc = JSON.parse(readFileSync(file, "utf8"));
    // keep the written plans, refresh titles and standards from the scope doc
    for (const u of units) {
      const have = doc.units.find((x) => x.id === u.id);
      if (have) Object.assign(have, { title: u.title, standards: u.standards, course: u.course, quarter: u.quarter, weeks: u.weeks });
      else doc.units.push({ ...u, objectives: [], weekPlan: [], assessments: {}, lessons: [] });
    }
  } else {
    doc = { grade: g, band: band(g), endOfYear, courses: Object.fromEntries(SUBJECTS.map((s, i) => [s, header[i] || SUBJECT_NAME[s]])),
      units: units.map((u) => ({ ...u, objectives: [], weekPlan: [], assessments: {}, lessons: [] })) };
  }
  if (LANGUAGE_COURSES[g]) {
    doc.courses.language = LANGUAGE_COURSES[g];
    for (let q = 1; q <= 4; q++) {
      const id = `g${g}-language-q${q}`;
      if (!doc.units.find((x) => x.id === id))
        doc.units.push({ id, grade: g, subject: "language", course: LANGUAGE_COURSES[g], quarter: q, weeks: `${(q - 1) * 9 + 1}-${(q - 1) * 9 + 8}`, title: "", standards: [], objectives: [], weekPlan: [], assessments: {}, lessons: [] });
    }
  }
  doc.endOfYear = endOfYear;
  for (const u of doc.units) u.days = unitDays(u.id);
  writeFileSync(file, JSON.stringify(doc, null, 1) + "\n");
  catalog.grades.push({ grade: g, band: band(g), file: `curriculum/grades/grade-${g.toLowerCase()}.json`, courses: doc.courses, endOfYear,
    dailyLessons: Object.fromEntries([...new Set(doc.units.map((u) => u.subject))].map((s) => [s, `curriculum/lessons/daily/g${g.toLowerCase()}-${s}.json`])),
    units: doc.units.map((u) => ({ id: u.id, subject: u.subject, quarter: u.quarter, title: u.title, standards: u.standards, lessons: u.lessons })) });
}

// electives and extras: imported lessons that no grade-level unit uses (life skills, careers, art, tech, geography, catch-up)
{
  const placed = new Set(catalog.grades.flatMap((g) => g.units.flatMap((u) => u.lessons)));
  const imported = JSON.parse(readFileSync(path.join(ROOT, "curriculum/lessons/imported.json"), "utf8"));
  const BANDS = ["K-2", "3-5", "6-8", "9-12"];
  const groups = {};
  for (const l of imported.filter((l) => !placed.has(l.id))) {
    const bandName = typeof l.band === "number" ? BANDS[l.band] : "all grades";
    const name = l.elective || l.course || { life: "Life Skills", careers: "Careers", art: "Art", tech: "Technology" }[l.subject] || "Extra lessons";
    const key = `${bandName}|${name}`;
    (groups[key] ||= { band: bandName, name, subject: l.subject, lessons: [] }).lessons.push(l.id);
  }
  const electives = Object.values(groups).sort((a, b) => a.band.localeCompare(b.band) || a.name.localeCompare(b.name));
  writeFileSync(path.join(ROOT, "curriculum/electives.json"), JSON.stringify({ note: "Courses and extra lessons outside the four core subjects, plus imported lessons no core unit uses.", courses: electives }, null, 1) + "\n");
}

// lesson index: every lesson file and how many lessons each grade has
const lessonFiles = existsSync(path.join(ROOT, "curriculum/lessons")) ? readdirSync(path.join(ROOT, "curriculum/lessons")).filter((f) => f.endsWith(".json")).sort() : [];
catalog.lessonFiles = lessonFiles.map((f) => `curriculum/lessons/${f}`);
writeFileSync(path.join(ROOT, "curriculum/catalog.json"), JSON.stringify(catalog, null, 1) + "\n");
console.log(`catalog: ${catalog.grades.length} grades, ${catalog.grades.reduce((n, g) => n + g.units.length, 0)} units, ${lessonFiles.length} lesson files`);
