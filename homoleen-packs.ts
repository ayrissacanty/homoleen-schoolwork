// homoleen-packs.ts
// Curriculum packs and textbooks, ported from unify-academy-complete (src/class3d/packs.ts) without its 3D-game dependencies.
// - A pack is JSON or Markdown that ADDS lessons to a subject, REPLACES a subject's lessons, or adds ELECTIVES.
// - Packs are untrusted input: everything is validated and clipped before use.
// - Imported packs are saved per family profile: localStorage key homoleen:{profileId}:packs.
// - gradeBook() builds a textbook for a grade and subject from the lessons themselves, so the reader is never empty.
import { CURRICULUM, lessonsForGrade, unitsFor, profileKey, type Emotion, type Grade, type LessonDef, type ScriptStep, type Subject,
  type Book, type BookChapter, type BookSection, type Pack, type PackLesson } from "./homoleen-curriculum";

export const MOODS: Emotion[] = ["neutral", "smile", "joy", "frown", "upset", "frustrated", "surprised", "thinking", "stern"];
export const GESTURES = ["wave", "point", "clap", "nod", "shrug", "think", "write"];
const SUBJECTS: Subject[] = ["math", "ela", "science", "history", "language", "careers", "life", "art", "tech"];

const slug = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40) || "x";
const str = (v: unknown, max = 4000) => (typeof v === "string" ? v.slice(0, max) : "");
const strs = (v: unknown, n = 40) => (Array.isArray(v) ? v.map((x) => str(x, 600)).filter(Boolean).slice(0, n) : []);

/* ---------------- validation (JSON from anywhere is untrusted data) ---------------- */
function cleanStep(raw: unknown): ScriptStep | null {
  if (typeof raw === "string") return raw.trim() ? { say: raw.slice(0, 600) } : null;
  if (!raw || typeof raw !== "object") return null;
  const r = raw as Record<string, any>, s: ScriptStep = {};
  if (r.say) s.say = str(r.say, 600);
  if (MOODS.includes(r.mood)) s.mood = r.mood;
  if (typeof r.gesture === "string" && GESTURES.includes(r.gesture)) s.gesture = r.gesture;
  if (r.board && typeof r.board === "object") {
    const lines = strs(r.board.lines, 12);
    if (lines.length) s.board = { side: r.board.side === "right" ? "right" : "left", title: str(r.board.title, 80) || undefined, lines };
  }
  if (r.ask) s.ask = true;
  if (r.read) s.read = str(r.read, 160);
  return s.say || s.board || s.ask || s.read ? s : null;
}

export function cleanPack(raw: unknown): Pack {
  if (!raw || typeof raw !== "object") throw new Error("Not a curriculum pack.");
  const r = raw as Record<string, any>;
  if (!SUBJECTS.includes(r.subject)) throw new Error(`"subject" must be one of ${SUBJECTS.join(", ")}.`);
  const subject = r.subject as Subject;
  const title = str(r.title, 100).trim();
  if (!title) throw new Error("The pack needs a title.");
  const id = slug(str(r.id, 60) || title);
  const lessons: PackLesson[] = (Array.isArray(r.lessons) ? r.lessons : []).slice(0, 80).map((l: any): PackLesson | null => {
    const t = str(l?.title, 120).trim();
    if (!t) return null;
    const gl: Record<string, string> = {};
    if (l.glossary && typeof l.glossary === "object") for (const k of Object.keys(l.glossary).slice(0, 20)) { const v = str(l.glossary[k], 400); if (v) gl[k.slice(0, 40)] = v; }
    return { id: slug(str(l.id, 60) || t), title: t, blurb: str(l.blurb, 200), intro: str(l.intro, 600), points: strs(l.points, 10),
      examples: strs(l.examples, 10), wrap: str(l.wrap, 500), homework: str(l.homework, 400), glossary: gl, whys: strs(l.whys, 8),
      script: (Array.isArray(l.script) ? l.script : []).slice(0, 60).map(cleanStep).filter(Boolean) as ScriptStep[],
      book: str(l.book, 160) || undefined, course: str(l.course, 80) || undefined, grades: str(l.grades, 40) || undefined };
  }).filter(Boolean) as PackLesson[];
  if (!lessons.length) throw new Error("The pack has no lessons.");
  let book: Pack["book"];
  if (r.book && typeof r.book === "object") {
    const chapters = (Array.isArray(r.book.chapters) ? r.book.chapters : []).slice(0, 60).map((c: any, i: number): BookChapter | null => {
      const ct = str(c?.title, 120).trim();
      const secs = (Array.isArray(c?.sections) ? c.sections : []).slice(0, 40)
        .map((s: any) => ({ heading: str(s?.heading, 120).trim(), body: str(s?.body, 8000) })).filter((s: BookSection) => s.heading || s.body);
      return ct && secs.length ? { id: slug(str(c.id, 60) || ct) || "c" + i, title: ct, sections: secs } : null;
    }).filter(Boolean) as BookChapter[];
    if (chapters.length) book = { id: id + "-book", title: str(r.book.title, 120) || title + " (textbook)", subject, chapters };
  }
  return { id, title, subject, kind: r.kind === "elective" || r.kind === "replace" ? r.kind : "regular",
    grades: str(r.grades, 40) || undefined, course: str(r.course, 80) || undefined, book, lessons };
}

/* ---------------- the Markdown format (easiest to write by hand) ----------------
   title: Fractions pack            <- header lines: id, title, subject, kind, grades, course
   subject: math
   @lesson Adding fractions
   intro: ...
   points:
   - first point
   script:
   - say[smile,wave]: Good morning!
   - board[left] Title: line one | line two
   - ask
   @book Fractions textbook
   ## Chapter: Parts of a whole
   ### Section heading
   body text...                                                                   */
export function parseMarkdownPack(text: string): Pack {
  const head: Record<string, string> = {}, lessons: any[] = [], chapters: BookChapter[] = [];
  let bookTitle = "", mode: "head" | "book" | "lesson" = "head", L: any = null, listKey = "", ch: BookChapter | null = null, sec: BookSection | null = null;
  const buf: string[] = [];
  const flush = () => { if (sec) sec.body = buf.join("\n").trim(); buf.length = 0; };
  const stepOf = (s: string): ScriptStep | null => {
    let m = /^say(?:\[([^\]]*)\])?\s*:\s*(.+)$/i.exec(s);
    if (m) {
      const st: ScriptStep = { say: m[2] };
      for (const tk of (m[1] ?? "").split(",").map((x) => x.trim().toLowerCase()).filter(Boolean)) {
        if (MOODS.includes(tk as Emotion)) st.mood = tk as Emotion; else if (GESTURES.includes(tk)) st.gesture = tk;
      }
      return st;
    }
    m = /^board(?:\[(left|right)\])?\s*(.*)$/i.exec(s);
    if (m) {
      const [t, ...rest] = m[2].split(":");
      const lines = rest.join(":").split("|").map((x) => x.trim()).filter(Boolean);
      return lines.length ? { board: { side: (m[1] || "left").toLowerCase() as "left" | "right", title: t.trim(), lines } } : null;
    }
    if (/^ask\b/i.test(s)) return { ask: true };
    m = /^read\s*:\s*(.+)$/i.exec(s);
    return m ? { read: m[1] } : { say: s };
  };
  for (const raw of text.replace(/\r/g, "").split("\n")) {
    const line = raw.trimEnd(), t = line.trim();
    let m: RegExpExecArray | null;
    if ((m = /^@book\s*(.*)$/i.exec(t))) { flush(); mode = "book"; bookTitle = m[1]; ch = null; sec = null; continue; }
    if ((m = /^@lesson\s+(.+)$/i.exec(t))) { flush(); mode = "lesson"; L = { title: m[1], points: [], examples: [], whys: [], script: [], glossary: {} }; lessons.push(L); listKey = ""; continue; }
    if (mode === "head") { if ((m = /^([a-z]+)\s*:\s*(.*)$/i.exec(t))) head[m[1].toLowerCase()] = m[2]; continue; }
    if (mode === "book") {
      if ((m = /^##\s+(?:Chapter:\s*)?(.+)$/i.exec(t)) && !t.startsWith("###")) { flush(); ch = { id: slug(m[1]), title: m[1], sections: [] }; chapters.push(ch); sec = null; continue; }
      if ((m = /^###\s+(.+)$/.exec(t)) && ch) { flush(); sec = { heading: m[1], body: "" }; ch.sections.push(sec); continue; }
      if (ch && !sec && t) { sec = { heading: "Overview", body: "" }; ch.sections.push(sec); }
      if (sec) buf.push(line);
      continue;
    }
    if (!L || !t) continue;
    if ((m = /^(points|examples|whys|glossary|script)\s*:\s*(.*)$/i.exec(t))) { listKey = m[1].toLowerCase(); continue; }
    if ((m = /^(blurb|intro|wrap|homework|book|course|grades)\s*:\s*(.+)$/i.exec(t))) { L[m[1].toLowerCase()] = m[2]; listKey = ""; continue; }
    if (t.startsWith("-") && listKey) {
      const item = t.replace(/^-\s*/, "");
      if (listKey === "glossary") { const g = item.split(":"); if (g.length > 1) L.glossary[g[0].trim()] = g.slice(1).join(":").trim(); }
      else if (listKey === "script") { const st = stepOf(item); if (st) L.script.push(st); }
      else if (Array.isArray(L[listKey])) L[listKey].push(item);
    }
  }
  flush();
  return cleanPack({ id: head.id || head.pack, title: head.title || head.pack, subject: (head.subject || "").toLowerCase(), kind: (head.kind || "regular").toLowerCase(),
    grades: head.grades, course: head.course, lessons, book: chapters.length ? { title: bookTitle || (head.title ?? "") + " (textbook)", chapters } : undefined });
}
export function parsePackText(text: string): Pack { const t = text.trim(); return t.startsWith("{") ? cleanPack(JSON.parse(t)) : parseMarkdownPack(t); }

/* ---------------- the registry ---------------- */
const BASE: Record<Subject, LessonDef[]> = Object.fromEntries(SUBJECTS.map((s) => [s, CURRICULUM[s].slice()])) as Record<Subject, LessonDef[]>;
export const ELECTIVES: Record<Subject, LessonDef[]> = Object.fromEntries(SUBJECTS.map((s) => [s, []])) as unknown as Record<Subject, LessonDef[]>;
export const BOOKS: Book[] = [];
let bundled: Pack[] = [], user: Pack[] = [];
const listeners: (() => void)[] = [];
const storage = () => (typeof localStorage === "undefined" ? null : localStorage);

function loadUserPacks() {
  try {
    const j = JSON.parse(storage()?.getItem(profileKey("packs")) ?? "[]");
    user = Array.isArray(j) ? j.map((p) => { try { return cleanPack(p); } catch { return null; } }).filter(Boolean) as Pack[] : [];
  } catch { user = []; }
}

function toLesson(p: Pack, l: PackLesson): LessonDef {
  const id = `${p.id}.${l.id ?? slug(l.title)}`, points = l.points?.length ? l.points : [l.title], examples = l.examples?.length ? l.examples : points.slice(0, 2);
  const course = l.course ?? p.course;
  return { id, subject: l.subject ?? p.subject, title: l.title, blurb: l.blurb || (course ? `${course} · ${p.title}` : p.title), points, examples, pics: [], videos: [],
    intro: l.intro || `Today's lesson: ${l.title}.`, wrap: l.wrap || "Good work today. Read the textbook section to go deeper.",
    homework: l.homework || `Read the textbook section on ${l.title} and write down three things you learned.`,
    glossary: l.glossary ?? {}, whys: l.whys?.length ? l.whys : ["Understanding why it works makes it easier to remember."],
    script: (l.script ?? []).map((x) => cleanStep(x)).filter(Boolean) as ScriptStep[], bookRef: l.book,
    elective: p.kind === "elective" ? course || p.title : undefined, grades: l.grades || p.grades, pack: p.id, source: "pack" };
}

function apply() {
  for (const s of SUBJECTS) { CURRICULUM[s].length = 0; CURRICULUM[s].push(...BASE[s]); ELECTIVES[s].length = 0; }
  BOOKS.length = 0;
  const replaced = new Set<Subject>();
  for (const p of [...bundled, ...user]) {
    const ls = p.lessons.map((l) => toLesson(p, l));
    if (p.kind === "elective") for (const l of ls) ELECTIVES[l.subject].push(l);
    else if (p.kind === "replace") { if (!replaced.has(p.subject)) { CURRICULUM[p.subject].length = 0; replaced.add(p.subject); } CURRICULUM[p.subject].push(...ls); }
    else CURRICULUM[p.subject].push(...ls);
    if (p.book) BOOKS.push({ ...p.book, pack: p.id });
  }
  listeners.forEach((f) => f());
}
const persist = () => { try { storage()?.setItem(profileKey("packs"), JSON.stringify(user)); } catch { /* storage full or private mode */ } };

export const Packs = {
  all: () => [...bundled.map((p) => ({ pack: p, source: "bundled" as const })), ...user.map((p) => ({ pack: p, source: "imported" as const }))],
  /** Import a pack from JSON or Markdown text; replaces an imported pack with the same id. Saved for the current profile. */
  add(text: string): Pack { const p = parsePackText(text); user = user.filter((x) => x.id !== p.id); user.push(p); persist(); apply(); return p; },
  remove(id: string) { user = user.filter((x) => x.id !== id); persist(); apply(); },
  onChange(f: () => void) { listeners.push(f); },
  /** Re-read the current profile's packs (call after switching profiles). */
  reloadProfile() { loadUserPacks(); apply(); },
  /** Packs that ship with the app: <base>index.json lists the files, as {"packs": ["file.json", ...]}. */
  async loadBundled(base = "curriculum/packs/") {
    try {
      const idx = await (await fetch(base + "index.json", { cache: "no-cache" })).json();
      const names: string[] = Array.isArray(idx?.packs) ? idx.packs : [];
      const got: Pack[] = [];
      for (const n of names) { try { got.push(parsePackText(await (await fetch(base + n)).text())); } catch { /* skip a bad file */ } }
      bundled = got; apply();
    } catch { /* no bundled packs, or offline */ }
  },
};
loadUserPacks();
apply();

/* ---------------- textbooks made from the lessons ---------------- */
function chapterOf(l: LessonDef): BookChapter {
  return { id: slug(l.id), title: l.title, sections: [
    { heading: "Key points", body: l.points.map((x) => "- " + x).join("\n") },
    { heading: "Worked examples", body: l.examples.map((x) => "- " + x).join("\n") },
    ...(Object.keys(l.glossary).length ? [{ heading: "Words to know", body: Object.entries(l.glossary).map(([k, v]) => `- **${k}**: ${v}`).join("\n") }] : []),
    ...(l.whys.length ? [{ heading: "Why does it work this way?", body: l.whys.map((x) => "- " + x).join("\n") }] : []),
    { heading: "Homework", body: l.homework },
  ] };
}

/** One textbook per grade and subject: a chapter per lesson, in the order the year teaches them, with the unit as the part title. */
export function gradeBook(grade: Grade, subject: Subject): Book {
  const units = unitsFor(grade, subject);
  const course = units[0]?.course ?? subject;
  const chapters = lessonsForGrade(grade, subject).map(chapterOf);
  return { id: `book-g${grade.toLowerCase()}-${subject}`, subject, title: `${course}, grade ${grade}: textbook`, chapters };
}

/** A notes book for any subject's electives and pack lessons. */
export function notesBook(subject: Subject, name: string): Book {
  return { id: "notes-" + subject, subject, title: `${name}: class notes`, chapters: [...CURRICULUM[subject], ...ELECTIVES[subject]].map(chapterOf) };
}
