// Smoke test for the study tools: transpiles the study modules with TypeScript into .tmp-study/, swaps the
// curriculum module for a small stand-in (so no JSON bundling is needed) and runs the pure parts against every
// lesson: pictures for all 7,488 daily lessons, a workbook for each, songs and chants for K-5, groups and marks.
// Run: node tools/study-smoke.mjs   (part of npm run check)
import { readFileSync, writeFileSync, mkdirSync, readdirSync, rmSync } from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import ts from "typescript";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const OUT = path.join(ROOT, ".tmp-study");
rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT, { recursive: true });

const MODULES = ["homoleen-study-ui", "homoleen-ink", "homoleen-visuals", "homoleen-projector", "homoleen-workbook", "homoleen-textbook", "homoleen-songs", "homoleen-groups"];
for (const m of MODULES) {
  const src = readFileSync(path.join(ROOT, `${m}.ts`), "utf8");
  let js = ts.transpileModule(src, { compilerOptions: { target: ts.ScriptTarget.ES2020, module: ts.ModuleKind.ESNext } }).outputText;
  js = js.replace(/import (\w+) from "\.\/curriculum\/songs\/elementary\.json";/, 'import { SONG_DATA as $1 } from "./homoleen-curriculum.js";');
  js = js.replace(/from "\.\/([a-z-]+)"/g, (_, n) => `from "./${n}.js"`);
  writeFileSync(path.join(OUT, `${m}.js`), js);
}
// stand-in for homoleen-curriculum (profiles + a few lookups the study modules import)
const songs = readFileSync(path.join(ROOT, "curriculum/songs/elementary.json"), "utf8");
writeFileSync(path.join(OUT, "homoleen-curriculum.js"), `
let profileId = "default";
export const Profiles = { current: () => profileId, use(id) { profileId = id; } };
export const profileKey = (what) => \`homoleen:\${profileId}:\${what}\`;
export const GRADES = ["K","1","2","3","4","5","6","7","8","9","10","11","12"];
export const unitsFor = () => [];
export const lessonsForGrade = () => [];
export const lessonById = () => undefined;
export const DailyLessons = { load: async () => [] };
export const SONG_DATA = ${songs};
`);

// browser stand-ins: localStorage and a 2D context that accepts every call
const mem = new Map();
globalThis.localStorage = { getItem: (k) => (mem.has(k) ? mem.get(k) : null), setItem: (k, v) => mem.set(k, String(v)), removeItem: (k) => mem.delete(k), clear: () => mem.clear() };
const grad = { addColorStop() {} };
const ctx = new Proxy({}, {
  get(t, k) {
    if (k === "measureText") return (s) => ({ width: String(s).length * 10 });
    if (k === "createRadialGradient" || k === "createLinearGradient") return () => grad;
    if (k in t) return t[k];
    return () => {};
  },
  set(t, k, v) { t[k] = v; return true; },
});

const imp = (m) => import(pathToFileURL(path.join(OUT, `${m}.js`)).href);
const V = await imp("homoleen-visuals");
const W = await imp("homoleen-workbook");
const S = await imp("homoleen-songs");
const G = await imp("homoleen-groups");
const T = await imp("homoleen-textbook");
const PJ = await imp("homoleen-projector");

const errors = [];
const kinds = {};
let lessons = 0, withExampleVisual = 0, examples = 0, exampleVisuals = 0;
const dailyDir = path.join(ROOT, "curriculum/lessons/daily");
for (const f of readdirSync(dailyDir).filter((f) => f.endsWith(".json")).sort()) {
  const list = JSON.parse(readFileSync(path.join(dailyDir, f), "utf8"));
  for (const l of list) {
    lessons++;
    let vs;
    try { vs = V.visualsFor(l); } catch (e) { errors.push(`${l.id}: visualsFor threw ${e.message}`); continue; }
    const all = [...vs.examples.filter(Boolean), vs.lesson];
    examples += vs.examples.length;
    exampleVisuals += vs.examples.filter(Boolean).length;
    if (vs.examples.some(Boolean)) withExampleVisual++;
    for (const v of all) {
      kinds[v.kind] = (kinds[v.kind] || 0) + 1;
      if (!v.caption || !(v.duration > 0)) errors.push(`${l.id}: ${v.kind} without caption or duration`);
      for (const t of [0, v.duration / 3, v.duration / 2, v.duration + 1]) {
        try { v.draw(ctx, 800, 450, t); } catch (e) { errors.push(`${l.id}: ${v.kind} draw(t=${t.toFixed(2)}) threw ${e.message}`); break; }
      }
    }
    // workbook pairs with every lesson
    try {
      const wb = W.workbookFor(l);
      if (wb.lessonId !== l.id || wb.items.length < 4) errors.push(`${l.id}: workbook has ${wb.items.length} items`);
      if (!wb.items.some((i) => i.kind === "practice")) errors.push(`${l.id}: workbook has no practice item`);
    } catch (e) { errors.push(`${l.id}: workbookFor threw ${e.message}`); }
    // songs and chants for K-5
    const g = String(l.grade);
    if (g === "K" || Number(g) <= 5) {
      const song = S.songForLesson(l);
      if (!song) errors.push(`${l.id}: no unit song`);
      const chant = S.lessonChant(l);
      if (!chant || chant.lines.length < 4) errors.push(`${l.id}: chant too short`);
    }
    // projector deck
    try { const deck = PJ.deckFor(l); if (deck.slides.length < 4) errors.push(`${l.id}: deck has ${deck.slides.length} slides`); } catch (e) { errors.push(`${l.id}: deckFor threw ${e.message}`); }
  }
}

// songs file: every K-5 unit has a song and every song fits its tune
const songErrors = S.checkSongs();
errors.push(...songErrors);

// workbook saves stay per learner
W.Workbooks.saveAnswer("g3-math-q1-w1d2", "try-1", { text: "12" });
const a = W.Workbooks.load("g3-math-q1-w1d2");
if (a.answers["try-1"]?.text !== "12") errors.push("workbook: answer not saved");

// textbook marks
const m = T.Marks.add({ book: "book-g3-math-daily", chapter: "c1", section: 0, start: 2, end: 9, color: "yellow", quote: "example" });
T.Marks.update(m.id, { note: "remember this" });
if (T.Marks.list("book-g3-math-daily")[0]?.note !== "remember this") errors.push("marks: note not saved");
const segs = T.splitMarked("Equal groups have the same number.", [{ ...m, start: 6, end: 12 }]);
if (segs.map((s) => s.text).join("") !== "Equal groups have the same number." || !segs.some((s) => s.mark)) errors.push("marks: splitMarked broke the text");

// groups: elementary joining a stranger's group waits for a grown-up
G.Groups.setFamily(["ava", "default"]);
const grp = await G.Groups.create({ name: "Fraction Friends", kind: "study", grade: "3", subject: "math", owner: { id: "ava", name: "Ava", grade: "3" } });
const j1 = await G.Groups.join(grp.id, { id: "default", name: "Sam", grade: "3" });
const j2 = await G.Groups.join(grp.id, { id: "zed", name: "Zed", grade: "3" });
if (j1.status !== "member") errors.push(`groups: family member should join straight away, got ${j1.status}`);
if (j2.status !== "pending-parent") errors.push(`groups: elementary stranger should wait for a parent, got ${j2.status}`);
await G.Groups.approve(grp.id, "zed");
const after = await G.Groups.get(grp.id);
if (after.members.find((x) => x.id === "zed")?.status !== "member") errors.push("groups: approval did not let Zed in");
await G.Groups.addTask(grp.id, { title: "Draw the fraction poster", assignee: "ava" });
await G.Groups.post(grp.id, { from: "ava", text: "Hi team!" });
const g2 = await G.Groups.get(grp.id);
if (g2.tasks.length !== 1 || g2.messages.length !== 1) errors.push("groups: task or message not saved");
const hs = await G.Groups.create({ name: "Bio lab", kind: "project", grade: "10", subject: "science", owner: { id: "kai", name: "Kai", grade: "10" } });
const j3 = await G.Groups.join(hs.id, { id: "lee", name: "Lee", grade: "10" });
if (j3.status !== "member") errors.push("groups: high school learners join directly");

const pct = (a, b) => `${Math.round((a / b) * 100)}%`;
console.log(`lessons: ${lessons}; with a picture on at least one example: ${withExampleVisual} (${pct(withExampleVisual, lessons)}); example pictures: ${exampleVisuals}/${examples} (${pct(exampleVisuals, examples)})`);
console.log("visual kinds:", Object.entries(kinds).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${k} ${n}`).join(", "));
console.log(`songs: ${S.SONGS.length}`);
rmSync(OUT, { recursive: true, force: true });
if (errors.length) {
  console.error(`${errors.length} problem(s):\n` + errors.filter((e) => !/no unit song|no song yet/.test(e)).slice(0, 40).join("\n"));
  process.exit(1);
}
console.log("study tools: OK");
