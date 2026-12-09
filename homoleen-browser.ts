// homoleen-browser.ts
// A small curriculum browser (grade -> subject -> units -> lesson, with read-aloud) and the lesson-anchor hook for the campus.
// No framework: plain DOM, so it drops into the three.js campus or any page.
import { GRADES, lessonById, unitsFor, Progress, type Grade, type LessonDef, type Subject } from "./homoleen-curriculum";
import { homeworkFor, noteCuesFor } from "./homoleen-homework";

const SUBJECT_NAME: Record<string, string> = { math: "Math", ela: "English", science: "Science", history: "Social studies", language: "Spanish" };
const esc = (s: string) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);

/** Read text aloud with the browser's speech voice, if there is one. */
export function readAloud(text: string) {
  if (typeof speechSynthesis === "undefined") return;
  speechSynthesis.cancel();
  speechSynthesis.speak(new SpeechSynthesisUtterance(text));
}

function lessonHtml(l: LessonDef): string {
  const list = (xs: string[]) => `<ul>${xs.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
  return `<h2>${esc(l.title)}</h2><p><em>${esc(l.blurb)}</em></p>
    <button data-read>Read aloud</button> <label><input type="checkbox" data-studied> Studied</label>
    <p>${esc(l.intro)}</p><h3>Key points</h3>${list(l.points)}<h3>Examples</h3>${list(l.examples)}
    ${Object.keys(l.glossary).length ? `<h3>Words to know</h3><dl>${Object.entries(l.glossary).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("")}</dl>` : ""}
    ${l.quiz?.length ? `<h3>Check yourself</h3><ol>${l.quiz.map((q) => `<li>${esc(q.q)}<br>${q.c.map((c, i) => `<label><input type="radio" name="${esc(l.id + q.q)}" data-ok="${i === q.a}"> ${esc(c)}</label>`).join(" ")}</li>`).join("")}</ol>` : ""}
    ${noteCuesFor(l).length ? `<h3>&#9998; Write this down</h3>${list(noteCuesFor(l))}` : ""}
    <h3>Homework</h3><p>${esc(homeworkFor(l)?.text ?? l.homework)}</p><p>${esc(l.wrap)}</p>`;
}

/** Open the curriculum browser inside `host`. Returns a function that closes it. */
export function openCurriculumBrowser(host: HTMLElement, start: { grade?: Grade; subject?: Subject } = {}): () => void {
  const root = document.createElement("div");
  root.className = "homoleen-curriculum";
  host.appendChild(root);
  let grade: Grade = start.grade ?? "K", subject: Subject = start.subject ?? "math";

  const showLesson = (l: LessonDef) => {
    root.querySelector("[data-lesson-view]")!.innerHTML = lessonHtml(l);
    const view = root.querySelector("[data-lesson-view]")!;
    view.querySelector<HTMLButtonElement>("[data-read]")!.onclick = () => readAloud([l.title, l.intro, ...l.points, l.wrap].join(". "));
    const box = view.querySelector<HTMLInputElement>("[data-studied]")!;
    box.checked = Progress.studiedIds(l.subject).includes(l.id);
    box.onchange = () => Progress.setStudied(l.subject, l.id, box.checked);
    view.querySelectorAll<HTMLInputElement>("input[type=radio]").forEach((r) => (r.onchange = () => (r.parentElement!.style.fontWeight = r.dataset.ok === "true" ? "bold" : "normal")));
  };

  const render = () => {
    const units = unitsFor(grade, subject);
    root.innerHTML = `<div><label>Grade <select data-grade>${GRADES.map((g) => `<option ${g === grade ? "selected" : ""}>${g}</option>`).join("")}</select></label>
      <label>Subject <select data-subject>${Object.entries(SUBJECT_NAME).map(([k, v]) => `<option value="${k}" ${k === subject ? "selected" : ""}>${v}</option>`).join("")}</select></label></div>
      <h1>${esc(units[0]?.course ?? "")}, grade ${esc(grade)}</h1>
      ${units.map((u) => `<section><h3>Q${u.quarter}: ${esc(u.title)}</h3><p>${esc(u.standards.join(", "))}</p><ol>${u.weekPlan.map((w) => `<li>${esc(w)}</li>`).join("")}</ol>
        <p>${u.lessons.map((id) => { const l = lessonById(id); return l ? `<button data-open="${esc(id)}">${esc(l.title)}</button>` : ""; }).join(" ")}</p></section>`).join("")}
      <div data-lesson-view></div>`;
    root.querySelector<HTMLSelectElement>("[data-grade]")!.onchange = (e) => { grade = (e.target as HTMLSelectElement).value as Grade; render(); };
    root.querySelector<HTMLSelectElement>("[data-subject]")!.onchange = (e) => { subject = (e.target as HTMLSelectElement).value as Subject; render(); };
    root.querySelectorAll<HTMLButtonElement>("[data-open]").forEach((b) => (b.onclick = () => { const l = lessonById(b.dataset.open!); if (l) showLesson(l); }));
  };
  render();
  return () => root.remove();
}

/**
 * Lesson anchors: any campus element with data-lesson="<lesson id>" starts that lesson when clicked or tapped.
 * Call once after the campus DOM/UI is built; elements added later are handled too (event delegation).
 */
export function bindLessonAnchors(root: HTMLElement | Document, activateLesson: (lesson: LessonDef) => void): () => void {
  const onClick = (e: Event) => {
    const el = (e.target as HTMLElement | null)?.closest?.("[data-lesson]") as HTMLElement | null;
    const l = el?.dataset.lesson ? lessonById(el.dataset.lesson) : undefined;
    if (l) activateLesson(l);
  };
  root.addEventListener("click", onClick);
  return () => root.removeEventListener("click", onClick);
}
