// homoleen-textbook.ts
// The textbook reader learners can mark up: select words to highlight them in yellow, green, pink or blue,
// add a sticky note to a highlight or a section, or switch to the pen and circle, underline and scribble in the
// margins. Every mark saves per learner and per book. The daily textbook (one chapter per daily lesson, with the
// lesson's pictures beside the worked examples) is built from the same lessons the class is taught.
import { DailyLessons, unitsFor, type Book, type BookChapter, type Grade, type Subject } from "./homoleen-curriculum";
import { esc, loadSave, writeSave, openPanel, uid } from "./homoleen-study-ui";
import { createInkPad, inkToolbar, type InkPad, type InkStroke } from "./homoleen-ink";
import { visualsFor, mountVisual, type Visual } from "./homoleen-visuals";
import { bookPlace } from "./homoleen-workbook";

export type HighlightColor = "yellow" | "green" | "pink" | "blue";
export interface Mark {
  id: string; book: string; chapter: string; section: number;
  /** Character offsets in the section's plain text. */
  start: number; end: number;
  color: HighlightColor;
  /** The highlighted words, kept so the note list reads well even if the book text changes. */
  quote: string;
  note?: string;
  at?: number;
}
export interface SectionNote { id: string; book: string; chapter: string; section: number; text: string; at: number }

/** A chapter section can carry pictures (the daily textbook puts each example's animation under it). */
export interface StudyBookSection { heading: string; body: string; visuals?: Visual[] }
export interface StudyBookChapter extends BookChapter { sections: StudyBookSection[]; part?: string }
export interface StudyBook extends Book { chapters: StudyBookChapter[] }

/* ---------------- marks: saved per learner ---------------- */
interface MarkSave { marks: Mark[]; notes: SectionNote[]; ink: Record<string, InkStroke[]> }
const load = () => loadSave<MarkSave>("textbook-marks", { marks: [], notes: [], ink: {} });
const save = (s: MarkSave) => writeSave("textbook-marks", s);

export const Marks = {
  list(book: string, chapter?: string): Mark[] { return load().marks.filter((m) => m.book === book && (!chapter || m.chapter === chapter)).sort((a, b) => a.section - b.section || a.start - b.start); },
  add(m: Omit<Mark, "id" | "at"> & { id?: string }): Mark {
    const s = load(), mark: Mark = { ...m, id: m.id ?? uid("mark"), at: Date.now() };
    // a new highlight over the same words replaces the old color
    s.marks = s.marks.filter((x) => !(x.book === m.book && x.chapter === m.chapter && x.section === m.section && x.start < m.end && m.start < x.end && !x.note));
    s.marks.push(mark); save(s); return mark;
  },
  update(id: string, patch: Partial<Pick<Mark, "color" | "note">>) { const s = load(), m = s.marks.find((x) => x.id === id); if (m) { Object.assign(m, patch); save(s); } return m; },
  remove(id: string) { const s = load(); s.marks = s.marks.filter((x) => x.id !== id); save(s); },
  notes(book: string, chapter?: string): SectionNote[] { return load().notes.filter((n) => n.book === book && (!chapter || n.chapter === chapter)); },
  addNote(n: Omit<SectionNote, "id" | "at">): SectionNote { const s = load(), note = { ...n, id: uid("note"), at: Date.now() }; s.notes.push(note); save(s); return note; },
  updateNote(id: string, text: string) { const s = load(), n = s.notes.find((x) => x.id === id); if (n) { n.text = text; n.at = Date.now(); save(s); } },
  removeNote(id: string) { const s = load(); s.notes = s.notes.filter((x) => x.id !== id); save(s); },
  ink(book: string, chapter: string): InkStroke[] { return load().ink[`${book}|${chapter}`] ?? []; },
  setInk(book: string, chapter: string, strokes: InkStroke[]) { const s = load(); s.ink[`${book}|${chapter}`] = strokes; save(s); },
};

/** Split a section's text into plain and highlighted pieces (overlapping marks: the later one wins). */
export function splitMarked(textIn: string, marks: Mark[]): { text: string; mark?: Mark }[] {
  const owner: (Mark | undefined)[] = new Array(textIn.length);
  for (const m of marks) for (let i = Math.max(0, m.start); i < Math.min(textIn.length, m.end); i++) owner[i] = m;
  const out: { text: string; mark?: Mark }[] = [];
  for (let i = 0; i < textIn.length; i++) {
    const last = out[out.length - 1];
    if (last && last.mark === owner[i]) last.text += textIn[i]; else out.push({ text: textIn[i], mark: owner[i] });
  }
  return out;
}
/** Book section text without markdown markers, which is what marks count characters in. */
export const plainSection = (body: string) => body.replace(/\*\*(.+?)\*\*/g, "$1").replace(/^- /gm, "• ");

/* ---------------- the daily textbook ---------------- */
/** A textbook for a grade and subject with one chapter per daily lesson, grouped by unit, pictures included. */
export async function dailyBook(grade: Grade, subject: Subject, base?: string): Promise<StudyBook> {
  const units = unitsFor(grade, subject), lessons = await DailyLessons.load(grade, subject, base);
  const unitTitle = new Map(units.map((u) => [u.id, `Chapter ${u.quarter}: ${u.title}`]));
  const chapters: StudyBookChapter[] = lessons.map((l) => {
    const vis = visualsFor(l);
    const sections: StudyBookSection[] = [
      { heading: "Key points", body: l.points.map((x) => "- " + x).join("\n") },
      ...l.examples.map((x, i) => ({ heading: i === 0 ? "Worked examples" : "", body: "- " + x, visuals: vis.examples[i] ? [vis.examples[i]!] : undefined })),
      ...(Object.keys(l.glossary).length ? [{ heading: "Words to know", body: Object.entries(l.glossary).map(([k, v]) => `- **${k}**: ${v}`).join("\n"), visuals: vis.lesson.kind === "concept-web" ? undefined : [vis.lesson] }] : []),
      ...(l.whys?.length ? [{ heading: "Why does it work this way?", body: l.whys.map((x) => "- " + x).join("\n") }] : []),
      ...(l.practice ? [{ heading: "Practice", body: l.practice }] : []),
      { heading: "Homework", body: l.homework },
    ];
    const at = bookPlace(l);
    const where = at ? `Section ${at.chapter}.${at.section} (pages ${at.pages[0]}-${at.pages[1]})` : `Week ${l.week}, day ${l.day}`;
    return { id: l.id, title: `${where}: ${l.title}`, part: unitTitle.get(l.unit ?? "") ?? "", sections };
  });
  const course = units[0]?.course ?? subject;
  return { id: `textbook-g${grade.toLowerCase()}-${subject}`, subject, title: `${course}, grade ${grade}: textbook`, chapters };
}

/* ---------------- the reader ---------------- */
const COLORS: HighlightColor[] = ["yellow", "green", "pink", "blue"];
const SWATCH: Record<HighlightColor, string> = { yellow: "#ffe97a", green: "#bfe8b0", pink: "#ffc6d6", blue: "#bfe0ff" };

/** Character offset of a DOM point inside `root`'s text. */
function offsetIn(root: Node, node: Node, off: number): number {
  let n = 0;
  const walk = root.ownerDocument!.createTreeWalker(root, 4 /* SHOW_TEXT */);
  for (let t = walk.nextNode(); t; t = walk.nextNode()) {
    if (t === node) return n + off;
    n += (t.textContent ?? "").length;
  }
  return node === root ? off : n;
}

/** Open a book (gradeBook, notesBook or dailyBook) for reading and marking. Returns a close function. */
export function openTextbook(host: HTMLElement, book: Book | StudyBook, opts: { chapter?: string } = {}): () => void {
  const { root, close } = openPanel(host, "hs-book");
  const doc = host.ownerDocument, chapters = book.chapters as StudyBookChapter[];
  let idx = Math.max(0, chapters.findIndex((c) => c.id === opts.chapter));
  let pad: InkPad | null = null, penOn = false;
  root.innerHTML = `<div class="hs-bar"><strong>📗 ${esc(book.title)}</strong>
      <select data-ch aria-label="Chapter" style="max-width:340px">${chapters.map((c, i) => `<option value="${i}">${esc(c.title)}</option>`).join("")}</select>
      <button class="hs-btn" data-prev>◀</button><button class="hs-btn" data-next>▶</button>
      <button class="hs-btn" data-pen aria-pressed="false">✏️ Pen</button><button class="hs-btn" data-list>🗒 My notes</button></div>
    <div data-pentools hidden></div>
    <p class="hs-tip">Select words to highlight them or add a note. Tap a highlight to change it.</p>
    <div class="hs-page" data-page style="position:relative"></div><div data-notes hidden></div>`;
  const page = root.querySelector<HTMLElement>("[data-page]")!, pop = doc.createElement("div");
  pop.className = "hs-pop"; pop.hidden = true; root.style.position = "relative"; root.appendChild(pop);

  const render = () => {
    pad?.destroy(); pad = null;
    const ch = chapters[idx], marks = Marks.list(book.id, ch.id), notes = Marks.notes(book.id, ch.id);
    (root.querySelector("[data-ch]") as HTMLSelectElement).value = String(idx);
    page.innerHTML = `${ch.part ? `<div class="hs-tip">${esc(ch.part)}</div>` : ""}<h2>${esc(ch.title)}</h2>`;
    ch.sections.forEach((s, si) => {
      const sec = doc.createElement("div");
      sec.className = "hs-section";
      if (s.heading) { const h = doc.createElement("h3"); h.textContent = s.heading; sec.appendChild(h); }
      const body = doc.createElement("div");
      body.dataset.sec = String(si);
      body.style.whiteSpace = "pre-line";
      const text = plainSection(s.body);
      for (const piece of splitMarked(text, marks.filter((m) => m.section === si))) {
        if (!piece.mark) { body.appendChild(doc.createTextNode(piece.text)); continue; }
        const mk = doc.createElement("mark");
        mk.className = `hs-hl-${piece.mark.color}`;
        mk.textContent = piece.text;
        mk.dataset.mark = piece.mark.id;
        if (piece.mark.note) { mk.dataset.note = "1"; mk.title = piece.mark.note; }
        body.appendChild(mk);
      }
      sec.appendChild(body);
      for (const v of s.visuals ?? []) mountVisual(sec, v, { width: 420 });
      for (const n of notes.filter((x) => x.section === si)) sec.appendChild(stickyEl(n));
      const add = doc.createElement("button");
      add.className = "hs-btn"; add.textContent = "+ Sticky note"; add.style.fontSize = ".8em";
      add.onclick = () => { const n = Marks.addNote({ book: book.id, chapter: ch.id, section: si, text: "" }); const el = stickyEl(n); sec.insertBefore(el, add); (el.querySelector("textarea") as HTMLTextAreaElement).focus(); };
      sec.appendChild(add);
      page.appendChild(sec);
    });
    pad = createInkPad(page, { overlay: true, strokes: Marks.ink(book.id, ch.id), label: "Pen marks on this page", onChange: (st) => Marks.setInk(book.id, ch.id, st.slice()) });
    pad.setEnabled(penOn);
    renderNoteList();
  };
  const stickyEl = (n: SectionNote) => {
    const d = doc.createElement("div");
    d.className = "hs-sticky";
    d.innerHTML = `<textarea rows="2" style="width:100%;border:none;background:transparent;font:inherit" aria-label="Sticky note">${esc(n.text)}</textarea><button class="hs-btn" style="font-size:.75em">Remove</button>`;
    const ta = d.querySelector("textarea")!;
    ta.oninput = () => Marks.updateNote(n.id, ta.value);
    d.querySelector("button")!.onclick = () => { Marks.removeNote(n.id); d.remove(); renderNoteList(); };
    return d;
  };
  const renderNoteList = () => {
    const box = root.querySelector<HTMLElement>("[data-notes]")!;
    const marks = Marks.list(book.id), notes = Marks.notes(book.id).filter((n) => n.text.trim());
    const title = (id: string) => chapters.find((c) => c.id === id)?.title ?? id;
    box.innerHTML = `<h3>My highlights and notes</h3>${!marks.length && !notes.length ? `<p class="hs-tip">Nothing marked yet.</p>` : ""}
      ${marks.map((m) => `<div class="hs-card"><mark class="hs-hl-${m.color}">${esc(m.quote)}</mark>${m.note ? `<div>✎ ${esc(m.note)}</div>` : ""}<div class="hs-tip"><a href="#" data-go="${esc(m.chapter)}">${esc(title(m.chapter))}</a></div></div>`).join("")}
      ${notes.map((n) => `<div class="hs-sticky">${esc(n.text)}<div class="hs-tip"><a href="#" data-go="${esc(n.chapter)}">${esc(title(n.chapter))}</a></div></div>`).join("")}`;
    box.querySelectorAll<HTMLAnchorElement>("[data-go]").forEach((a) => (a.onclick = (e) => { e.preventDefault(); idx = chapters.findIndex((c) => c.id === a.dataset.go); render(); }));
  };

  // highlight toolbar on selection, edit toolbar on tapping a highlight
  const showPop = (x: number, y: number, html: string) => {
    const r = root.getBoundingClientRect();
    pop.innerHTML = html; pop.hidden = false;
    pop.style.left = `${Math.max(4, x - r.left - 90)}px`; pop.style.top = `${y - r.top + 8}px`;
  };
  const swatches = (attr: string) => COLORS.map((c) => `<button class="hs-swatch" style="background:${SWATCH[c]}" ${attr}="${c}" aria-label="Highlight ${c}"></button>`).join("");
  page.addEventListener("mouseup", () => setTimeout(onSelect, 0));
  page.addEventListener("touchend", () => setTimeout(onSelect, 250));
  function onSelect() {
    if (penOn) return;
    const sel = doc.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) return;
    const range = sel.getRangeAt(0), secEl = (range.startContainer.parentElement?.closest("[data-sec]") as HTMLElement | null);
    if (!secEl || !secEl.contains(range.endContainer)) return;
    const start = offsetIn(secEl, range.startContainer, range.startOffset), end = offsetIn(secEl, range.endContainer, range.endOffset);
    if (end <= start) return;
    const rect = range.getBoundingClientRect(), ch = chapters[idx], si = Number(secEl.dataset.sec), quote = (secEl.textContent ?? "").slice(start, end);
    showPop(rect.left + rect.width / 2, rect.bottom, `${swatches("data-color")}<button class="hs-btn" data-addnote>✎ Note</button>`);
    pop.querySelectorAll<HTMLButtonElement>("[data-color]").forEach((b) => (b.onclick = () => { Marks.add({ book: book.id, chapter: ch.id, section: si, start, end, color: b.dataset.color as HighlightColor, quote }); pop.hidden = true; sel.removeAllRanges(); render(); }));
    pop.querySelector<HTMLButtonElement>("[data-addnote]")!.onclick = () => {
      const note = doc.defaultView?.prompt("Your note:", "") ?? "";
      Marks.add({ book: book.id, chapter: ch.id, section: si, start, end, color: "yellow", quote, note: note || undefined });
      pop.hidden = true; sel.removeAllRanges(); render();
    };
  }
  page.addEventListener("click", (e) => {
    const mk = (e.target as HTMLElement).closest("mark[data-mark]") as HTMLElement | null;
    if (!mk || penOn) return;
    const id = mk.dataset.mark!, m = Marks.list(book.id).find((x) => x.id === id);
    const r = mk.getBoundingClientRect();
    showPop(r.left + r.width / 2, r.bottom, `${swatches("data-recolor")}<button class="hs-btn" data-note>✎ ${m?.note ? "Edit note" : "Note"}</button><button class="hs-btn" data-remove>Remove</button>`);
    pop.querySelectorAll<HTMLButtonElement>("[data-recolor]").forEach((b) => (b.onclick = () => { Marks.update(id, { color: b.dataset.recolor as HighlightColor }); pop.hidden = true; render(); }));
    pop.querySelector<HTMLButtonElement>("[data-note]")!.onclick = () => { const note = doc.defaultView?.prompt("Your note:", m?.note ?? ""); if (note !== null && note !== undefined) Marks.update(id, { note: note || undefined }); pop.hidden = true; render(); };
    pop.querySelector<HTMLButtonElement>("[data-remove]")!.onclick = () => { Marks.remove(id); pop.hidden = true; render(); };
  });
  const hidePop = (e: Event) => { if (!pop.contains(e.target as Node)) pop.hidden = true; };
  doc.addEventListener("mousedown", hidePop, { capture: true });

  const q = <T extends HTMLElement>(s: string) => root.querySelector<T>(s)!;
  q<HTMLSelectElement>("[data-ch]").onchange = (e) => { idx = Number((e.target as HTMLSelectElement).value); render(); };
  q<HTMLButtonElement>("[data-prev]").onclick = () => { idx = Math.max(0, idx - 1); render(); };
  q<HTMLButtonElement>("[data-next]").onclick = () => { idx = Math.min(chapters.length - 1, idx + 1); render(); };
  q<HTMLButtonElement>("[data-list]").onclick = () => { const b = q<HTMLElement>("[data-notes]"); b.hidden = !b.hidden; renderNoteList(); };
  const penBtn = q<HTMLButtonElement>("[data-pen]");
  inkToolbar(q<HTMLElement>("[data-pentools]"), () => (pad ? [pad] : []));
  penBtn.onclick = () => { penOn = !penOn; penBtn.setAttribute("aria-pressed", String(penOn)); q<HTMLElement>("[data-pentools]").hidden = !penOn; pad?.setEnabled(penOn); };
  render();
  return () => { doc.removeEventListener("mousedown", hidePop, { capture: true }); pad?.destroy(); close(); };
}
