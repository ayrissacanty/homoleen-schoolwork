// Converts every lesson source in sources/ into one lesson format (see homoleen-curriculum.ts LessonDef)
// and writes curriculum/lessons/imported.json. Run: node tools/import-sources.mjs
import { readFileSync, writeFileSync, mkdirSync, readdirSync, copyFileSync, rmSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";
import vm from "node:vm";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SRC = path.join(ROOT, "sources");
const out = [];

const SUBJECT = { math: "math", Math: "math", ela: "ela", English: "ela", science: "science", sci: "science", Science: "science",
  history: "history", hist: "history", History: "history", Geography: "history", careers: "careers", life: "life", "Life Skills": "life",
  tech: "tech", art: "art" };
const BAND_OF = { "K-2": 0, k2: 0, "3-5": 1, g35: 1, "6-8": 2, g68: 2, "9-12": 3, hs: 3 };
const bandOfGrade = (g) => { const n = g.startsWith("K") ? 0 : parseInt(g, 10); return n <= 2 ? 0 : n <= 5 ? 1 : n <= 8 ? 2 : 3; };
const GRADES_LABEL = ["K-2", "3-5", "6-8", "9-12"];
const asText = (x) => (typeof x === "string" ? x : x == null ? "" : x.q || x.question || x.prompt || x.text || JSON.stringify(x));

function base(o) {
  return { pics: [], videos: [], examples: [], whys: [], glossary: {}, points: [], wrap: "", homework: "", intro: "", blurb: "", ...o };
}

// ---------- 1. UNIFY curriculum seeds (126 lessons) ----------
{
  const ctx = { window: {} };
  vm.createContext(ctx);
  const dir = path.join(SRC, "unify-academy/seeds");
  for (const f of readdirSync(dir).sort()) vm.runInContext(readFileSync(path.join(dir, f), "utf8"), ctx);
  for (const s of ctx.window.UNIFY_CURRICULUM_SEED.lessons) {
    const band = BAND_OF[s.gradeBand];
    const segs = s.segments || [];
    out.push(base({
      id: s.id, subject: SUBJECT[s.subject] || "life", title: s.topic || s.title,
      blurb: `${s.subject} · ${s.gradeBand} · ${s.durationMin || 20} min`,
      intro: segs[0]?.activity || s.objectives?.[0] || "",
      points: s.objectives || [],
      examples: segs.slice(1, 4).map((g) => g.activity),
      wrap: segs[segs.length - 1]?.activity || "",
      homework: asText(s.homework) + (s.extraCredit ? ` Extra credit: ${asText(s.extraCredit)}` : ""),
      glossary: Object.fromEntries((s.vocabulary || []).map((v) => [v.term.toLowerCase(), v.def])),
      whys: (s.questions || []).map(asText).slice(0, 4),
      resources: s.resources || [],
      script: segs.map((g) => ({ say: g.activity, mood: g.expression, gesture: g.gesture })),
      grades: s.gradeBand, band, source: "unify-academy seed", topic: s.topic,
      elective: s.subject === "Life Skills" ? "Life Skills" : s.subject === "Geography" ? "Geography" : undefined,
    }));
  }
}

// ---------- 2. Homoleen campus courses (K-8 and high school) ----------
{
  const k8 = await import(pathToFileURL(path.join(SRC, "campus/curriculum_k8.js")).href);
  const hs = await import(pathToFileURL(path.join(SRC, "campus/curriculum_hs.js")).href);
  for (const c of [...k8.K8, ...hs.HS]) {
    const isHs = c.band === "hs" || /9/.test(String(c.grade));
    const band = isHs ? 3 : bandOfGrade(String(c.grade));
    for (const l of c.lessons) {
      out.push(base({
        id: "campus-" + l.id, subject: SUBJECT[c.subject] || c.subject, title: l.title,
        blurb: `${c.name} · ${c.book || ""}`.trim(),
        intro: l.hook, points: l.points,
        examples: [l.side].filter(Boolean),
        whys: [l.ask?.why, l.sq?.a].filter(Boolean),
        wrap: `Remember: ${l.points.join(" ")}`,
        homework: l.hw,
        glossary: Object.fromEntries((l.vocab || []).map(([t, d]) => [t.toLowerCase(), d])),
        quiz: [...(l.ask ? [{ q: l.ask.q, c: l.ask.c, a: l.ask.a }] : []), ...(l.quiz || [])],
        studentQuestion: l.sq,
        figure: l.fig,
        script: [
          { say: l.hook, mood: "smile", gesture: "wave" },
          { board: { side: "left", title: l.title, lines: l.points } },
          ...l.points.map((p) => ({ say: p, mood: "smile", gesture: "point" })),
          ...(l.ask ? [{ say: l.ask.q + " " + l.ask.c.map((x, i) => `${"ABCD"[i]}) ${x}`).join("  "), mood: "thinking" }, { ask: true }, { say: l.ask.why, mood: "joy" }] : []),
          { say: `For homework: ${l.hw}`, mood: "smile" },
        ],
        grades: isHs ? "9-12" : String(c.grade).replace("–", "-"), grade: isHs || /[-–]/.test(String(c.grade)) ? undefined : String(c.grade), band,
        course: c.name, source: "homoleen campus",
        elective: ["art", "tech"].includes(c.subject) ? c.name : undefined,
      }));
    }
  }
}

// ---------- 3. UNIFY Academy full lessons (6) and catch-up lessons (24): TypeScript, compiled on the fly ----------
{
  const tmp = path.join(ROOT, ".tmp-import");
  rmSync(tmp, { recursive: true, force: true });
  mkdirSync(tmp, { recursive: true });
  for (const f of ["fulllessons.ts", "catchup.ts"]) copyFileSync(path.join(SRC, "unify-academy/class3d", f), path.join(tmp, f));
  writeFileSync(path.join(tmp, "labs.ts"), "export const SETS: Record<string, any> = {}; export type Order = any; export type Sort = any;\n");
  writeFileSync(path.join(tmp, "curriculum.ts"), "export type LessonDef = any;\n");
  writeFileSync(path.join(tmp, "packs.ts"), "export type ScriptStep = any;\n");
  const tsc = path.join(ROOT, "node_modules/.bin/tsc");
  try {
    execFileSync(tsc, ["--module", "commonjs", "--target", "es2020", "--outDir", path.join(tmp, "js"), "--skipLibCheck", "--noCheck",
      path.join(tmp, "fulllessons.ts"), path.join(tmp, "catchup.ts")], { stdio: "pipe" });
  } catch (e) { /* type errors are expected from the stubs; the JS is still emitted */ }
  writeFileSync(path.join(tmp, "js", "package.json"), "{\"type\": \"commonjs\"}\n");
  const req = createRequire(path.join(tmp, "js", "x.js"));
  const { FULL } = req("./fulllessons.js");
  const { CATCHUP } = req("./catchup.js");
  for (const l of Object.values(FULL).flat()) out.push({ ...base({}), ...l, grades: l.grades || "any", source: "unify-academy full lesson" });
  for (const l of CATCHUP) out.push({ ...base({}), ...l, grades: GRADES_LABEL[l.band], source: "unify-academy catch-up" });
  rmSync(tmp, { recursive: true, force: true });
}

// ---------- dedupe by id (first wins) and write ----------
const seen = new Set();
const lessons = out.filter((l) => (seen.has(l.id) ? false : (seen.add(l.id), true)));
mkdirSync(path.join(ROOT, "curriculum/lessons"), { recursive: true });
writeFileSync(path.join(ROOT, "curriculum/lessons/imported.json"), JSON.stringify(lessons, null, 1) + "\n");
const count = {};
for (const l of lessons) count[`${l.source} | ${l.grades} | ${l.subject}`] = (count[`${l.source} | ${l.grades} | ${l.subject}`] || 0) + 1;
console.log(`${lessons.length} lessons imported (${out.length - lessons.length} duplicates dropped)`);
for (const [k, v] of Object.entries(count).sort()) console.log(String(v).padStart(4), k);
