// homoleen-songs.ts
// Memory songs for elementary (K-5): one song per unit, sung to old public-domain tunes everyone already knows
// (Twinkle Twinkle, Mary Had a Little Lamb, Row Your Boat, Frère Jacques, London Bridge, Old MacDonald),
// with new words written for the unit. Every K-5 daily lesson also gets a call-and-response word chant made
// from its own key words. Songs play in the browser with a soft built-in instrument (Web Audio) while the
// words light up line by line, so a class, the NPC teacher or a learner at home can sing along.
import type { LessonDef } from "./homoleen-curriculum";
import songData from "./curriculum/songs/elementary.json";
import { esc, isElementary, openPanel } from "./homoleen-study-ui";

export interface Tune { id: string; name: string; bpm: number; phrases: string[] }
export interface Song {
  id: string; unit: string; grade: string; subject: string; title: string;
  /** Tune id from TUNES, or "chant" for a spoken beat with no melody. */
  tune: string;
  /** One line per tune phrase; the tune repeats for more verses. */
  lines: string[];
  /** The one line to remember (shown big on the projector). */
  hook?: string;
}

/** Public-domain melodies. A phrase is notes like "C4 D4:2" (":2" = two beats). One phrase per lyric line. */
export const TUNES: Record<string, Tune> = {
  twinkle: { id: "twinkle", name: "Twinkle, Twinkle, Little Star", bpm: 104, phrases: ["C4 C4 G4 G4 A4 A4 G4:2", "F4 F4 E4 E4 D4 D4 C4:2", "G4 G4 F4 F4 E4 E4 D4:2", "G4 G4 F4 F4 E4 E4 D4:2", "C4 C4 G4 G4 A4 A4 G4:2", "F4 F4 E4 E4 D4 D4 C4:2"] },
  mary: { id: "mary", name: "Mary Had a Little Lamb", bpm: 116, phrases: ["E4 D4 C4 D4 E4 E4 E4:2", "D4 D4 D4:2 E4 G4 G4:2", "E4 D4 C4 D4 E4 E4 E4 E4", "D4 D4 E4 D4 C4:4"] },
  row: { id: "row", name: "Row, Row, Row Your Boat", bpm: 100, phrases: ["C4:1.5 C4:1.5 C4 D4:0.5 E4:1.5", "E4 D4:0.5 E4 F4:0.5 G4:3", "C5:0.5 C5:0.5 C5:0.5 G4:0.5 G4:0.5 G4:0.5 E4:0.5 E4:0.5 E4:0.5 C4:0.5 C4:0.5 C4:0.5", "G4 F4:0.5 E4 D4:0.5 C4:3"] },
  frere: { id: "frere", name: "Frère Jacques (Are You Sleeping?)", bpm: 112, phrases: ["C4 D4 E4 C4", "C4 D4 E4 C4", "E4 F4 G4:2", "E4 F4 G4:2", "G4:0.5 A4:0.5 G4:0.5 F4:0.5 E4 C4", "G4:0.5 A4:0.5 G4:0.5 F4:0.5 E4 C4", "C4 G3 C4:2", "C4 G3 C4:2"] },
  london: { id: "london", name: "London Bridge", bpm: 112, phrases: ["G4:1.5 A4:0.5 G4 F4 E4 F4 G4:2", "D4 E4 F4:2", "E4 F4 G4:2", "G4:1.5 A4:0.5 G4 F4 E4 F4 G4:2", "D4:2 G4:2 E4 C4:2"] },
  macdonald: { id: "macdonald", name: "Old MacDonald Had a Farm", bpm: 120, phrases: ["G4 G4 G4 D4 E4 E4 D4:2", "B4 B4 A4 A4 G4:3", "D4 G4 G4 G4 D4 E4 E4 D4:2", "B4 B4 A4 A4 G4:3"] },
  chant: { id: "chant", name: "Clap-and-say chant", bpm: 96, phrases: ["R:4"] },
};

export const SONGS: Song[] = (songData as { songs: Song[] }).songs;
const BY_UNIT = new Map(SONGS.map((s) => [s.unit, s]));

export const songForUnit = (unitId: string): Song | undefined => BY_UNIT.get(unitId);
/** The unit song for a K-5 lesson (daily or anchor), or undefined above grade 5. */
export function songForLesson(lesson: LessonDef): Song | undefined {
  if (!isElementary(lesson.grade)) return undefined;
  return lesson.unit ? songForUnit(lesson.unit) : undefined;
}

/**
 * A call-and-response chant made from the lesson's own words: the teacher says a line, the class says it back.
 * Every K-5 lesson has one, so even a brand-new lesson can be practiced out loud.
 */
export function lessonChant(lesson: LessonDef): Song {
  const terms = Object.entries(lesson.glossary ?? {}).slice(0, 3);
  const lines: string[] = [];
  for (const [term, def] of terms) {
    const t = term.trim(), d = def.trim().replace(/\.$/, "");
    lines.push(`${cap(t)}, ${t}! (echo)`, `${cap(d)}! (echo)`);
  }
  const point = (lesson.points?.[0] ?? lesson.title).replace(/\.$/, "");
  lines.push(`${cap(point)}! (echo)`);
  lines.push(`${cap(lesson.title.replace(/[.!?]$/, ""))}: now we know! (clap, clap)`);
  return { id: `chant-${lesson.id}`, unit: lesson.unit ?? "", grade: lesson.grade ?? "", subject: lesson.subject, title: `Word chant: ${lesson.title}`, tune: "chant", lines, hook: point };
}
const cap = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

/* ---------------- timing ---------------- */
export interface NoteEv { start: number; dur: number; midi: number | null }
export interface LineTiming { line: number; text: string; start: number; dur: number; notes: NoteEv[] }

const NOTE_RE = /^([A-G])(#|b)?(\d)$/;
function midiOf(n: string): number | null {
  if (n === "R") return null;
  const m = n.match(NOTE_RE);
  if (!m) return null;
  const base = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[m[1] as "C"]!;
  return 12 * (Number(m[3]) + 1) + base + (m[2] === "#" ? 1 : m[2] === "b" ? -1 : 0);
}
function phraseNotes(phrase: string): { midi: number | null; beats: number }[] {
  return phrase.trim().split(/\s+/).map((tok) => { const [n, b] = tok.split(":"); return { midi: midiOf(n), beats: b ? Number(b) : 1 }; });
}
/** How many sung notes (syllables) a tune phrase has. */
export const phraseSyllables = (phrase: string) => phraseNotes(phrase).filter((n) => n.midi !== null).length;

/** When each line starts and its notes, in seconds. */
export function songTimeline(song: Song): LineTiming[] {
  const tune = TUNES[song.tune] ?? TUNES.chant, spb = 60 / tune.bpm, out: LineTiming[] = [];
  let t = 0.4;
  song.lines.forEach((text, i) => {
    const notes = song.tune === "chant" ? [{ midi: null, beats: 4 }] : phraseNotes(tune.phrases[i % tune.phrases.length]);
    const evs: NoteEv[] = [];
    let at = t;
    for (const n of notes) { evs.push({ start: at, dur: n.beats * spb, midi: n.midi }); at += n.beats * spb; }
    const dur = at - t + (song.tune === "chant" ? 0 : spb * 0.25);
    out.push({ line: i, text, start: t, dur, notes: evs });
    t += dur;
  });
  return out;
}

/** Rough English syllable count, for checking that lyrics fit their tune. */
export function syllables(line: string): number {
  const words = line.toLowerCase().replace(/\(.*?\)/g, " ").replace(/[^a-z0-9' -]/g, " ").split(/[\s-]+/).filter(Boolean);
  let n = 0;
  for (const w0 of words) {
    if (/^\d+$/.test(w0)) { n += w0.length; continue; }
    let w = w0.replace(/'s$/, "").replace(/'/g, "");
    if (w.length <= 3) { n += 1; continue; }
    w = w.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/, "").replace(/^y/, "");
    const groups = w.match(/[aeiouy]{1,2}/g);
    n += Math.max(1, groups ? groups.length : 1);
  }
  return n;
}

/** Check the song file: every K-5 core unit has a song and every line roughly fits its tune phrase. */
export function checkSongs(unitIds?: string[]): string[] {
  const errs: string[] = [];
  const seen = new Set<string>();
  for (const s of SONGS) {
    if (seen.has(s.unit)) errs.push(`song ${s.id}: second song for unit ${s.unit}`);
    seen.add(s.unit);
    const tune = TUNES[s.tune];
    if (!tune) { errs.push(`song ${s.id}: unknown tune ${s.tune}`); continue; }
    if (!s.lines?.length || (s.tune !== "chant" && s.lines.length % tune.phrases.length !== 0)) errs.push(`song ${s.id}: ${s.lines?.length} lines do not fill the ${tune.name} tune (${tune.phrases.length} lines a verse)`);
    if (s.tune !== "chant") s.lines.forEach((l, i) => {
      const want = phraseSyllables(tune.phrases[i % tune.phrases.length]), got = syllables(l);
      if (Math.abs(got - want) > 2) errs.push(`song ${s.id} line ${i + 1}: about ${got} syllables for a ${want}-note phrase: "${l}"`);
    });
  }
  const grades = ["k", "1", "2", "3", "4", "5"], subjects = ["math", "ela", "science", "history"];
  const want = unitIds ?? grades.flatMap((g) => subjects.flatMap((s) => [1, 2, 3, 4].map((q) => `g${g}-${s}-q${q}`)));
  for (const u of want) if (!seen.has(u)) errs.push(`unit ${u}: no song yet`);
  return errs;
}

/* ---------------- playing ---------------- */
export interface SongPlayer { stop(): void; readonly playing: boolean; readonly startedAt: number }

/**
 * Play a song with Web Audio. onLine(i) fires as each line starts (use it to light up the words);
 * onEnd fires when it finishes. The chant plays a soft clap on each beat instead of a melody.
 */
export function playSong(song: Song, opts: { onLine?: (i: number) => void; onEnd?: () => void; volume?: number; tempo?: number } = {}): SongPlayer {
  const AC: typeof AudioContext | undefined = typeof window === "undefined" ? undefined : (window.AudioContext ?? (window as any).webkitAudioContext);
  const timeline = songTimeline(song), speed = opts.tempo ?? 1, timers: number[] = [];
  let ac: AudioContext | null = null, playing = true;
  const startedAt = typeof performance === "undefined" ? 0 : performance.now();
  if (AC) {
    ac = new AC();
    const master = ac.createGain();
    master.gain.value = opts.volume ?? 0.25;
    master.connect(ac.destination);
    const t0 = ac.currentTime + 0.05;
    for (const line of timeline) for (const n of line.notes) {
      const at = t0 + n.start / speed, dur = n.dur / speed;
      if (n.midi === null) { // clap on each beat for chants
        const beats = Math.max(1, Math.round(n.dur * (TUNES.chant.bpm / 60)));
        for (let b = 0; b < beats; b++) clap(ac, master, at + (b * dur) / beats);
        continue;
      }
      const f = 440 * Math.pow(2, (n.midi - 69) / 12);
      const o = ac.createOscillator(), g = ac.createGain(), o2 = ac.createOscillator(), g2 = ac.createGain();
      o.type = "triangle"; o.frequency.value = f; o2.type = "sine"; o2.frequency.value = f * 2; g2.gain.value = 0.15;
      g.gain.setValueAtTime(0, at);
      g.gain.linearRampToValueAtTime(0.9, at + 0.02);
      g.gain.exponentialRampToValueAtTime(0.35, at + Math.min(0.25, dur * 0.6));
      g.gain.exponentialRampToValueAtTime(0.001, at + dur * 0.98);
      o.connect(g); o2.connect(g2); g2.connect(g); g.connect(master);
      o.start(at); o2.start(at); o.stop(at + dur); o2.stop(at + dur);
    }
  }
  const total = timeline.length ? (timeline[timeline.length - 1].start + timeline[timeline.length - 1].dur) / speed : 0;
  if (typeof window !== "undefined") {
    timeline.forEach((l) => timers.push(window.setTimeout(() => playing && opts.onLine?.(l.line), (l.start / speed) * 1000)));
    timers.push(window.setTimeout(() => { playing = false; opts.onEnd?.(); ac?.close().catch(() => {}); }, total * 1000 + 300));
  }
  return {
    get playing() { return playing; }, startedAt,
    stop() { playing = false; timers.forEach((t) => clearTimeout(t)); ac?.close().catch(() => {}); },
  };
}
function clap(ac: AudioContext, out: AudioNode, at: number) {
  const len = Math.floor(ac.sampleRate * 0.08), buf = ac.createBuffer(1, len, ac.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3);
  const src = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain();
  src.buffer = buf; f.type = "bandpass"; f.frequency.value = 1500; g.gain.value = 0.6;
  src.connect(f); f.connect(g); g.connect(out); src.start(at);
}

/** A sing-along card: the words, the tune's name and a Play button that lights up each line. */
export function openSong(host: HTMLElement, song: Song): () => void {
  const { root, close } = openPanel(host, "hs-song");
  const tune = TUNES[song.tune];
  root.innerHTML = `<h2>🎵 ${esc(song.title)}</h2>
    <p class="hs-tip">${song.tune === "chant" ? "Teacher says a line, class says it back. Clap on the beat." : `Sing to the tune of “${esc(tune?.name ?? song.tune)}”.`}</p>
    <div class="hs-bar"><button class="hs-btn primary" data-play>▶ Sing along</button><button class="hs-btn" data-slow>🐢 Slower</button><button class="hs-btn" data-stop>■ Stop</button></div>
    <div>${song.lines.map((l, i) => `<div class="hs-line" data-line="${i}">${esc(l)}</div>`).join("")}</div>
    ${song.hook ? `<p><strong>Remember:</strong> ${esc(song.hook)}</p>` : ""}`;
  let player: SongPlayer | null = null;
  const light = (i: number) => root.querySelectorAll(".hs-line").forEach((el) => el.classList.toggle("now", Number((el as HTMLElement).dataset.line) === i));
  const start = (tempo: number) => { player?.stop(); player = playSong(song, { tempo, onLine: light, onEnd: () => light(-1) }); };
  root.querySelector<HTMLButtonElement>("[data-play]")!.onclick = () => start(1);
  root.querySelector<HTMLButtonElement>("[data-slow]")!.onclick = () => start(0.75);
  root.querySelector<HTMLButtonElement>("[data-stop]")!.onclick = () => { player?.stop(); light(-1); };
  return () => { player?.stop(); close(); };
}
