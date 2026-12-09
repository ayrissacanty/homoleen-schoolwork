// homoleen-workbook.ts
// A workbook page for every lesson, made from the lesson itself so the two always match: warm-up, words to know,
// "try it" problems built from the worked examples (with the same picture), the day's practice, the exit ticket,
// homework and a reflection. Learners write in it like a real workbook: type on the lines, or write and draw
// with a finger, stylus or mouse in the work boxes. Everything saves per learner (family profile).
import { unitsFor, type Grade, type LessonDef, type UnitDef } from "./homoleen-curriculum";
import { esc, loadSave, writeSave, openPanel, isElementary } from "./homoleen-study-ui";
import { createInkPad, inkToolbar, type InkPad, type InkStroke } from "./homoleen-ink";
import { visualsFor, mountVisual } from "./homoleen-visuals";

export type WorkbookItemKind = "warmup" | "words" | "try" | "practice" | "check" | "homework" | "reflect";
export interface WorkbookItem {
  id: string;
  kind: WorkbookItemKind;
  /** What the learner reads. */
  prompt: string;
  /** Extra help shown in small print. */
  hint?: string;
  /** Work box style: lines to write on, grid paper (math) or blank space to draw. */
  paper: "lined" | "grid" | "plain";
  /** Writing lines for the typed answer (0 = draw only). */
  lines: number;
  /** words: term -> meaning to match. */
  match?: { term: string; meaning: string }[];
  /** check: circle the answer. */
  choices?: string[];
  answer?: number;
  /** try: which lesson example this comes from (for its picture). */
  example?: number;
}
export interface Workbook {
  lessonId: string; title: string; grade?: string; subject: string; big: boolean; items: WorkbookItem[];
  /** Workbook id (workbook-g3-math) and page number (1-144 through the year), the same numbers homework points to. */
  book?: string; page?: number;
}

/** Where a lesson sits in the grade's books: workbook page 1-144, textbook chapter (the unit's quarter), section 1-36 and its two pages. */
export interface BookPlace { workbook: string; page: number; textbook: string; chapter: number; section: number; pages: [number, number] }
export function bookPlace(lesson: LessonDef): BookPlace | null {
  if (!lesson.grade) return null;
  const u: UnitDef | undefined = unitsFor(lesson.grade as Grade, lesson.subject).find((x) => x.id === lesson.unit || x.lessons.includes(lesson.id));
  if (!u) return null;
  const section = (u.days ?? []).filter((d) => d.kind === "lesson").findIndex((d) => d.lesson === lesson.id) + 1;
  const key = `g${u.grade.toLowerCase()}-${u.subject}`, first = (u.quarter - 1) * 37 * 2 + section * 2 + 1;
  return { workbook: `workbook-${key}`, page: (u.quarter - 1) * 36 + Math.max(1, section), textbook: `textbook-${key}`, chapter: u.quarter, section, pages: [first, first + 1] };
}

export interface WorkbookAnswer { text?: string; ink?: InkStroke[]; choice?: number; match?: Record<string, string>; done?: boolean }
export interface WorkbookSave { answers: Record<string, WorkbookAnswer>; updated?: number; checked?: boolean }

/** Turn a worked example into a problem to try: keep the setup, hide the answer. */
export function exampleToProblem(ex: string): { prompt: string; hint?: string } {
  const s = ex.trim();
  // "6 + 2: 6 counters and 2 counters make 8." -> "6 + 2 = ?"
  let m = s.match(/^(.+?=)\s*[^=]+$/);
  if (m && /\d/.test(m[1]) && m[1].length < 80) return { prompt: `${m[1]} ___`, hint: "Show how you got it." };
  m = s.match(/^([^:]{2,60}):\s*(.+)$/);
  if (m && !/^(fact|opinion|claim|reason|evidence|topic|theme|trait|retell|summary)$/i.test(m[1].trim())) return { prompt: `${m[1].trim()}: work it out.`, hint: `The book shows one way: ${m[2].length > 90 ? m[2].slice(0, 90) + "…" : m[2]} Try it your own way.` };
  if (/\?\s*$/.test(s)) return { prompt: s };
  return { prompt: `Explain this in your own words, or draw it: ${s}` };
}

/** The workbook page that goes with a lesson. */
export function workbookFor(lesson: LessonDef & { practice?: string }): Workbook {
  const grade = lesson.grade ?? undefined, big = isElementary(grade) && (grade === "K" || Number(grade) <= 2);
  const math = lesson.subject === "math", items: WorkbookItem[] = [];
  const paper: WorkbookItem["paper"] = math ? "grid" : big ? "plain" : "lined";
  items.push({ id: "warmup", kind: "warmup", prompt: big ? `Draw or write: ${lesson.intro}` : `Warm-up: ${lesson.intro}`, hint: "Write what you think before the lesson. It's fine to guess.", paper: big ? "plain" : "lined", lines: big ? 1 : 2 });
  const words = Object.entries(lesson.glossary ?? {}).slice(0, 6).map(([term, meaning]) => ({ term, meaning }));
  if (words.length) items.push({ id: "words", kind: "words", prompt: words.length > 1 ? "Words to know: match each word to what it means." : `Word to know: write what "${words[0].term}" means.`, paper: "lined", lines: words.length > 1 ? 0 : 1, match: words.length > 1 ? words : undefined });
  (lesson.examples ?? []).forEach((ex, i) => {
    const p = exampleToProblem(ex);
    items.push({ id: `try-${i + 1}`, kind: "try", prompt: p.prompt, hint: p.hint, paper, lines: big ? 1 : 2, example: i });
  });
  items.push({ id: "practice", kind: "practice", prompt: lesson.practice ? lesson.practice : `Practice: use what you learned about ${lesson.title.toLowerCase()} to make your own example and solve it.`, hint: math ? "Show your work in the box." : "Write or draw in the box.", paper, lines: big ? 2 : 4 });
  (lesson.quiz ?? []).forEach((q, i) => items.push({ id: `check-${i + 1}`, kind: "check", prompt: q.q, choices: q.c, answer: q.a, paper: "plain", lines: 0 }));
  items.push({ id: "homework", kind: "homework", prompt: `Homework: ${lesson.homework}`, paper: big ? "plain" : "lined", lines: big ? 2 : 4 });
  items.push({ id: "reflect", kind: "reflect", prompt: big ? "How do you feel about today's lesson? Circle a face, then draw one thing you learned." : "One thing I learned today, and one thing I still wonder about:", paper: big ? "plain" : "lined", lines: big ? 0 : 3 });
  const place = bookPlace(lesson);
  return { lessonId: lesson.id, title: lesson.title, grade, subject: lesson.subject, big, items, book: place?.workbook, page: place?.page };
}

/* ---------------- saving ---------------- */
const key = (lessonId: string) => `workbook:${lessonId}`;
export const Workbooks = {
  load(lessonId: string): WorkbookSave { return loadSave<WorkbookSave>(key(lessonId), { answers: {} }); },
  save(lessonId: string, save: WorkbookSave) { save.updated = Date.now(); return writeSave(key(lessonId), save); },
  saveAnswer(lessonId: string, itemId: string, patch: WorkbookAnswer) {
    const s = Workbooks.load(lessonId);
    s.answers[itemId] = { ...s.answers[itemId], ...patch };
    return Workbooks.save(lessonId, s);
  },
  /** How much of the page has something written in it, for a parent or teacher view. */
  progress(lessonId: string, wb?: Workbook): { done: number; total: number } {
    const s = Workbooks.load(lessonId), items = wb?.items ?? [];
    const filled = (a?: WorkbookAnswer) => !!a && (!!a.text?.trim() || (a.ink?.length ?? 0) > 0 || a.choice !== undefined || Object.keys(a.match ?? {}).length > 0);
    return { done: items.length ? items.filter((i) => filled(s.answers[i.id])).length : Object.values(s.answers).filter(filled).length, total: items.length };
  },
};

/* ---------------- the page ---------------- */
/** Open the workbook page for a lesson inside `host`. Returns a function that closes it. */
export function openWorkbook(host: HTMLElement, lesson: LessonDef & { practice?: string }, opts: { learnerName?: string } = {}): () => void {
  const wb = workbookFor(lesson), save = Workbooks.load(wb.lessonId), vis = visualsFor(lesson);
  const { root, close } = openPanel(host, wb.big ? "hs-big" : "");
  const doc = host.ownerDocument, pads: InkPad[] = [];
  root.innerHTML = `<div class="hs-bar"><strong>📒 Workbook</strong><span class="hs-tip">Type on the lines or write with your finger, pen or mouse. It saves as you go.</span>
    <button class="hs-btn" data-check>✔ Check my answers</button><button class="hs-btn" data-print>🖨 Print</button></div>
    <div data-tools></div>
    <div class="hs-page"><header><span>${wb.page ? `Page ${wb.page} · ` : ""}${esc(wb.title)}</span><span>Name: <u>${esc(opts.learnerName ?? "")}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</u> Date: ${esc(new Date().toLocaleDateString())}</span></header><div data-items></div></div>`;
  const list = root.querySelector<HTMLElement>("[data-items]")!;
  const persist = () => Workbooks.save(wb.lessonId, save);

  for (const it of wb.items) {
    const ans = (save.answers[it.id] ??= {});
    const box = doc.createElement("section");
    box.className = "hs-item";
    box.innerHTML = `<div class="hs-ask">${esc(it.prompt)}</div>${it.hint ? `<div class="hs-tip">${esc(it.hint)}</div>` : ""}`;
    list.appendChild(box);
    if (it.kind === "try" && it.example !== undefined && vis.examples[it.example]) mountVisual(box, vis.examples[it.example]!, { width: 360, caption: false });
    if (it.match) {
      const grid = doc.createElement("div");
      grid.className = "hs-match";
      const meanings = shuffle(it.match.map((m) => m.meaning), wb.lessonId);
      ans.match ??= {};
      for (const m of it.match) {
        const lab = doc.createElement("label"); lab.textContent = m.term; lab.style.fontWeight = "600";
        const sel = doc.createElement("select");
        sel.innerHTML = `<option value="">choose…</option>${meanings.map((x) => `<option ${ans.match![m.term] === x ? "selected" : ""}>${esc(x)}</option>`).join("")}`;
        sel.setAttribute("aria-label", `Meaning of ${m.term}`);
        sel.onchange = () => { ans.match![m.term] = sel.value; persist(); };
        sel.dataset.term = m.term;
        grid.append(lab, sel);
      }
      box.appendChild(grid);
    }
    if (it.choices) {
      const ch = doc.createElement("div");
      ch.className = "hs-choices";
      ch.setAttribute("role", "radiogroup");
      it.choices.forEach((c, i) => {
        const lab = doc.createElement("label");
        lab.innerHTML = `<input type="radio" name="${esc(wb.lessonId + it.id)}" ${ans.choice === i ? "checked" : ""}> ${esc(c)}`;
        lab.querySelector("input")!.onchange = () => { ans.choice = i; persist(); ch.querySelectorAll("label").forEach((l) => l.classList.remove("right", "wrong")); };
        lab.dataset.i = String(i);
        ch.appendChild(lab);
      });
      box.appendChild(ch);
    }
    if (it.kind === "reflect" && wb.big) {
      const faces = doc.createElement("div");
      faces.className = "hs-choices";
      ["😀 I've got it", "🙂 Almost", "😕 I need help"].forEach((f, i) => {
        const lab = doc.createElement("label");
        lab.innerHTML = `<input type="radio" name="${esc(wb.lessonId)}-face" ${ans.choice === i ? "checked" : ""}> ${f}`;
        lab.querySelector("input")!.onchange = () => { ans.choice = i; persist(); };
        faces.appendChild(lab);
      });
      box.appendChild(faces);
    }
    if (it.lines > 0) {
      const ta = doc.createElement("textarea");
      ta.className = "hs-lined";
      ta.rows = it.lines;
      ta.value = ans.text ?? "";
      ta.setAttribute("aria-label", it.prompt);
      ta.placeholder = wb.big ? "" : "Write here…";
      let tm = 0;
      ta.oninput = () => { ans.text = ta.value; clearTimeout(tm); tm = window.setTimeout(persist, 400); };
      box.appendChild(ta);
    }
    const drawable = it.kind !== "check" && it.kind !== "words";
    if (drawable) {
      const h = it.kind === "practice" ? (wb.big ? 300 : 240) : it.kind === "try" ? 170 : wb.big ? 200 : 130;
      pads.push(createInkPad(box, { height: `${h}px`, paper: it.paper === "plain" ? "plain" : it.paper, strokes: ans.ink ?? [], label: `Work space for: ${it.prompt}`, onChange: (st) => { ans.ink = st.slice(); persist(); } }));
    }
  }
  inkToolbar(root.querySelector<HTMLElement>("[data-tools]")!, () => pads, { compact: wb.big });

  root.querySelector<HTMLButtonElement>("[data-check]")!.onclick = () => {
    let right = 0, total = 0;
    for (const it of wb.items) {
      const ans = save.answers[it.id] ?? {};
      if (it.choices && it.answer !== undefined) {
        total++;
        const box = list.children[wb.items.indexOf(it)] as HTMLElement;
        box.querySelectorAll<HTMLElement>(".hs-choices label").forEach((l) => {
          const i = Number(l.dataset.i);
          l.classList.toggle("right", i === it.answer && ans.choice !== undefined);
          l.classList.toggle("wrong", i === ans.choice && i !== it.answer);
        });
        if (ans.choice === it.answer) right++;
      }
      if (it.match) {
        const box = list.children[wb.items.indexOf(it)] as HTMLElement;
        for (const m of it.match) {
          total++;
          const ok = ans.match?.[m.term] === m.meaning;
          if (ok) right++;
          const sel = box.querySelector<HTMLSelectElement>(`select[data-term="${CSS.escape(m.term)}"]`);
          if (sel) sel.style.outline = ans.match?.[m.term] ? `3px solid ${ok ? "#2f5d3a" : "#c8646b"}` : "";
        }
      }
    }
    save.checked = true; persist();
    const msg = root.querySelector(".hs-bar .hs-tip")!;
    msg.textContent = total ? `${right} of ${total} right. ${right === total ? "Great work!" : "Look again at the ones in pink."}` : "Your written answers are saved for your teacher.";
  };
  root.querySelector<HTMLButtonElement>("[data-print]")!.onclick = () => doc.defaultView?.print();
  return () => { persist(); pads.forEach((p) => p.destroy()); close(); };
}

/** Same order every time for one lesson, so a learner's page doesn't reshuffle on reload. */
function shuffle<T>(xs: T[], seed: string): T[] {
  let h = 0;
  for (const c of seed) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  const a = xs.slice();
  for (let i = a.length - 1; i > 0; i--) { h = (h * 1103515245 + 12345) >>> 0; const j = h % (i + 1); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}
