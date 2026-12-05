// homoleen-curriculum.ts
// Consolidated curriculum module: best of unify-academy-complete + alley + packs.
// - Rich LessonDef (intro, points, examples, whys, glossary, homework, script, lab, bookRef)
// - Full taught lessons with teacher scripts (moods, gestures, board writing, questions)
// - Pack system: import JSON or Markdown, validate untrusted input, electives + replace
// - Grade banding, progress tracking, today's lesson rotation
// - Auto-generated textbook from lessons
// - NPC explainLesson helper for Gemini chat layer
// - Minimal curriculum browser UI (home, subject shelf, lesson detail, read-aloud)

export type Subject = "math" | "ela" | "science" | "history" | "careers" | "life";

export interface LabRef { id: string; cfg?: string; title: string; intro: string; }
export interface ScriptStep {
  say?: string; mood?: Emotion; gesture?: string;
  board?: { side: "left" | "right"; title?: string; lines: string[] };
  ask?: boolean; read?: string;
}
export type Emotion = "neutral" | "smile" | "joy" | "frown" | "upset"
  | "frustrated" | "surprised" | "thinking" | "stern";

export interface LessonDef {
  id: string; subject: Subject; title: string; blurb: string;
  intro: string; points: string[]; examples: string[]; wrap: string;
  homework: string; glossary: Record<string, string>; whys: string[];
  pics: string[]; videos: string[]; lab: LabRef;
  script?: ScriptStep[]; bookRef?: string; elective?: string;
  grades?: string; pack?: string; band?: number; extra?: boolean;
}

export interface BookSection { heading: string; body: string; }
export interface BookChapter { id: string; title: string; sections: BookSection[]; }
export interface Book { id: string; title: string; subject?: Subject; chapters: BookChapter[]; pack?: string; }

export interface PackLesson {
  id?: string; title: string; blurb?: string; intro?: string;
  points?: string[]; examples?: string[]; wrap?: string; homework?: string;
  glossary?: Record<string, string>; whys?: string[];
  script?: (ScriptStep | string)[]; book?: string; course?: string;
  subject?: Subject; grades?: string;
  check?: { kind: "sort"; prompt: string; groups: Record<string, string[]> }
       | { kind: "order"; prompt: string; items: string[] };
}
export interface Pack {
  id: string; title: string; subject: Subject;
  kind: "regular" | "elective" | "replace";
  grades?: string; course?: string; book?: Omit<Book, "pack">; lessons: PackLesson[];
}

// ---------------- progress ----------------
const PROGRESS_KEY = "homoleen.progress.v1";
export const Progress = {
  studiedIds(subject: Subject): string[] {
    try { return JSON.parse(localStorage.getItem(PROGRESS_KEY) || "{}")[subject] || []; }
    catch { return []; }
  },
  setStudied(subject: Subject, id: string, on: boolean) {
    const all = JSON.parse(localStorage.getItem(PROGRESS_KEY) || "{});
    const set = new Set<string>(all[subject] || []);
    if (on) set.add(id); else set.delete(id);
    all[subject] = [...set];
    localStorage.setItem(PROGRESS_KEY, JSON.stringify(all));
  },
  level(subject: Subject): number | null {
    try { const l = JSON.parse(localStorage.getItem(PROGRESS_KEY) || "{}).levels || {}; return l[subject] ?? null; }
    catch { return null; }
  },
  setLevel(subject: Subject, grade: number) {
    const all = JSON.parse(localStorage.getItem(PROGRESS_KEY) || "{});
    all.levels = { ...all.levels, [subject]: grade };
    localStorage.setItem(PROGRESS_KEY, JSON.stringify(all));
  },
};