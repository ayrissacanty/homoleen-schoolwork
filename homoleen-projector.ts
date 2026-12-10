// homoleen-projector.ts
// The classroom projector: a lesson turned into slides (title, key points, each worked example with its
// animation, the practice task, the unit song for K-5 and the exit ticket) that play on one canvas.
//
// In the 3D campus the canvas is the projector screen's texture:
//   const pj = new Projector(document.createElement("canvas"), { onFrame: () => (tex.needsUpdate = true) });
//   const tex = new THREE.CanvasTexture(pj.canvas);  screenMesh.material.map = tex;
//   pj.load(deckFor(lesson)); pj.play();
//   // as the NPC teacher performs script step i:  pj.followScript(i);
// On a page, mountProjector(host, lesson) shows the same screen with Back / Next / Play buttons.
import type { LessonDef } from "./homoleen-curriculum";
import { PALETTE as P, esc, ensureStudyStyle, isElementary } from "./homoleen-study-ui";
import { visualsFor, STAGE_W, STAGE_H, type Visual } from "./homoleen-visuals";
import { songForLesson, lessonChant, songTimeline, playSong, TUNES, type Song, type SongPlayer } from "./homoleen-songs";

export type SlideKind = "title" | "points" | "example" | "picture" | "practice" | "song" | "quiz" | "wrap";
export interface Slide {
  kind: SlideKind;
  title: string;
  lines?: string[];
  visual?: Visual | null;
  song?: Song;
  /** Seconds the slide's animation runs (0 = still). */
  duration: number;
}
export interface Deck {
  lessonId: string;
  title: string;
  slides: Slide[];
  /** For each step of the lesson's teacher script, the slide the projector should show. */
  stepSlide: number[];
}

const W = 1280, H = 720;

/** Build the projector deck for any lesson. */
export function deckFor(lesson: LessonDef): Deck {
  const vis = visualsFor(lesson), slides: Slide[] = [];
  slides.push({ kind: "title", title: lesson.title, lines: [lesson.blurb, lesson.intro].filter(Boolean), duration: 0 });
  const pointsAt = slides.push({ kind: "points", title: "Key points", lines: lesson.points.slice(0, 5), duration: 0.4 * Math.min(5, lesson.points.length) + 0.4 }) - 1;
  const exampleAt: number[] = [];
  (lesson.examples ?? []).forEach((ex, i) => exampleAt.push(slides.push({ kind: "example", title: `Example ${i + 1}`, lines: [ex], visual: vis.examples[i], duration: vis.examples[i]?.duration ?? 0 }) - 1));
  const pictureAt = slides.push({ kind: "picture", title: vis.lesson.kind === "concept-web" ? "Words to know" : "The big picture", lines: [vis.lesson.caption], visual: vis.lesson, duration: vis.lesson.duration }) - 1;
  const practice = (lesson as LessonDef & { practice?: string }).practice;
  const practiceAt = practice ? slides.push({ kind: "practice", title: "Your turn", lines: [practice], duration: 0 }) - 1 : -1;
  let songAt = -1;
  if (isElementary(lesson.grade)) {
    const song = songForLesson(lesson) ?? lessonChant(lesson);
    songAt = slides.push({ kind: "song", title: song.title, song, lines: song.lines, duration: 0 }) - 1;
  }
  const quizAt = lesson.quiz?.length ? slides.push({ kind: "quiz", title: "Exit ticket", lines: lesson.quiz.map((q, i) => `${i + 1}. ${q.q}   ${q.c.map((c, j) => `${"ABCD"[j]}) ${c}`).join("   ")}`), duration: 0 }) - 1 : -1;
  const wrapAt = slides.push({ kind: "wrap", title: "Remember", lines: [lesson.wrap, lesson.homework ? `Homework: ${lesson.homework}` : ""].filter(Boolean), duration: 0 }) - 1;

  // match each script step to a slide
  const stepSlide: number[] = [];
  let cur = 0, nextExample = 0;
  const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9 ]/g, "").slice(0, 28);
  for (const st of lesson.script ?? []) {
    if (st.board) {
      const t = (st.board.title ?? "").toLowerCase();
      cur = /practice|your turn/.test(t) && practiceAt >= 0 ? practiceAt : st.board.side === "left" ? pointsAt : cur;
    } else if (st.say) {
      const say = norm(st.say);
      const hit = (lesson.examples ?? []).findIndex((e) => say.includes(norm(e).slice(0, 20)) || norm(e).includes(say.slice(0, 20)));
      if (hit >= 0) { cur = exampleAt[hit]; nextExample = hit + 1; }
      else if (lesson.wrap && say.startsWith(norm(lesson.wrap).slice(0, 20))) cur = wrapAt;
      else if (/your turn|try (this|one)|now you/.test(st.say.toLowerCase()) && nextExample < exampleAt.length) cur = exampleAt[nextExample++];
      else if (/sing|song|chant/.test(st.say.toLowerCase()) && songAt >= 0) cur = songAt;
      else if (/exit ticket|check yourself|quiz/.test(st.say.toLowerCase()) && quizAt >= 0) cur = quizAt;
    }
    stepSlide.push(cur);
  }
  void pictureAt;
  return { lessonId: lesson.id, title: lesson.title, slides, stepSlide };
}

/* ---------------- drawing a slide ---------------- */
type C = CanvasRenderingContext2D;
function wrapLines(c: C, s: string, max: number, font: string): string[] {
  c.font = font;
  const out: string[] = [];
  for (const para of s.split("\n")) {
    let cur = "";
    for (const w of para.split(/\s+/)) {
      const next = cur ? cur + " " + w : w;
      if (c.measureText(next).width > max && cur) { out.push(cur); cur = w; } else cur = next;
    }
    out.push(cur);
  }
  return out;
}
function frame(c: C, title: string, kind: SlideKind, page: string) {
  c.fillStyle = "#fffdf7"; c.fillRect(0, 0, W, H);
  c.fillStyle = kind === "song" ? P.green : P.brick; c.fillRect(0, 0, W, 92);
  c.fillStyle = P.amber; c.fillRect(0, 92, W, 6);
  c.font = "700 44px system-ui,-apple-system,'Segoe UI',sans-serif"; c.fillStyle = "#fff"; c.textAlign = "left"; c.textBaseline = "middle";
  c.fillText(title, 40, 48, W - 200);
  c.font = "20px system-ui,sans-serif"; c.textAlign = "right"; c.fillStyle = "#ffe9c4"; c.fillText(page, W - 30, 50);
}
function bodyText(c: C, lines: string[], x: number, y: number, max: number, size: number, bullets: boolean, reveal = 99) {
  const font = `${size}px system-ui,-apple-system,'Segoe UI',sans-serif`, lh = size * 1.32;
  c.textAlign = "left"; c.textBaseline = "top";
  let yy = y;
  lines.forEach((l, i) => {
    if (i >= reveal) return;
    const ws = wrapLines(c, l, max - (bullets ? 40 : 0), font);
    c.font = font; c.fillStyle = P.ink;
    if (bullets) { c.fillStyle = P.amber; c.beginPath(); c.arc(x + 12, yy + size * 0.55, size * 0.22, 0, Math.PI * 2); c.fill(); c.fillStyle = P.ink; }
    ws.forEach((w, j) => c.fillText(w, x + (bullets ? 40 : 0), yy + j * lh));
    yy += ws.length * lh + size * 0.45;
  });
  return yy;
}

/** Draw one slide at time t (seconds since it came up). `songLine` lights a lyric line on song slides. */
export function drawSlide(ctx: C, s: Slide, t: number, page: string, songLine = -1, width = W, height = H) {
  ctx.save();
  ctx.scale(width / W, height / H);
  frame(ctx, s.title, s.kind, page);
  switch (s.kind) {
    case "title": {
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      const ws = wrapLines(ctx, s.title, 1100, "700 64px system-ui,sans-serif");
      ctx.font = "700 64px system-ui,sans-serif"; ctx.fillStyle = P.brick;
      ws.forEach((w, i) => ctx.fillText(w, W / 2, 250 + i * 76 - ((ws.length - 1) * 76) / 2));
      ctx.fillStyle = P.green; ctx.font = "30px system-ui,sans-serif";
      wrapLines(ctx, s.lines?.[0] ?? "", 1000, "30px system-ui,sans-serif").forEach((w, i) => ctx.fillText(w, W / 2, 400 + i * 40));
      ctx.fillStyle = P.ink; ctx.font = "26px system-ui,sans-serif";
      wrapLines(ctx, s.lines?.[1] ?? "", 1000, "26px system-ui,sans-serif").slice(0, 4).forEach((w, i) => ctx.fillText(w, W / 2, 500 + i * 36));
      break;
    }
    case "points": case "wrap": case "practice": case "quiz": {
      const size = s.kind === "quiz" ? 30 : 36;
      bodyText(ctx, s.lines ?? [], 70, 140, W - 140, size, s.kind === "points", s.kind === "points" ? Math.floor(t / 0.4) + 1 : 99);
      if (s.kind === "practice") { ctx.font = "26px system-ui,sans-serif"; ctx.fillStyle = P.gray; ctx.textAlign = "left"; ctx.fillText("Work it out in your workbook.", 70, 640); }
      break;
    }
    case "example": case "picture": {
      const v = s.visual;
      if (v) {
        const vw = 880, vh = (vw * STAGE_H) / STAGE_W, vx = (W - vw) / 2, vy = 112;
        ctx.save(); ctx.translate(vx, vy);
        ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, vw, vh);
        v.draw(ctx, vw, vh, t);
        ctx.restore();
        ctx.strokeStyle = "#e6dcc6"; ctx.lineWidth = 3; ctx.strokeRect(vx, vy, vw, vh);
        ctx.textAlign = "center"; ctx.textBaseline = "top"; ctx.fillStyle = P.ink;
        const ws = wrapLines(ctx, s.kind === "example" ? s.lines?.[0] ?? "" : v.caption, W - 160, "28px system-ui,sans-serif").slice(0, 3);
        ctx.font = "28px system-ui,sans-serif"; ws.forEach((w, i) => ctx.fillText(w, W / 2, vy + vh + 14 + i * 34));
      } else bodyText(ctx, s.lines ?? [], 90, 200, W - 180, 44, false);
      break;
    }
    case "song": {
      const lines = s.lines ?? [], size = lines.length > 8 ? 30 : 38, lh = size * 1.35, y0 = Math.max(120, (H + 100 - lines.length * lh) / 2 - 20);
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      lines.forEach((l, i) => {
        const on = i === songLine;
        if (on) { ctx.fillStyle = P.amber; ctx.fillRect(140, y0 + i * lh - lh / 2 + 3, W - 280, lh - 6); }
        ctx.font = `${on ? "700 " : ""}${size}px system-ui,sans-serif`; ctx.fillStyle = on ? P.ink : "#5a524a";
        ctx.fillText(l, W / 2, y0 + i * lh, W - 300);
      });
      const tune = s.song ? TUNES[s.song.tune] : undefined;
      ctx.font = "22px system-ui,sans-serif"; ctx.fillStyle = P.gray;
      ctx.fillText(s.song?.tune === "chant" ? "Teacher says it, class says it back. Clap the beat!" : `Tune: ${tune?.name ?? ""}`, W / 2, H - 30);
      break;
    }
  }
  ctx.restore();
}

/* ---------------- the player ---------------- */
export interface ProjectorOptions {
  /** Called after every drawn frame (three.js: set texture.needsUpdate = true). */
  onFrame?: () => void;
  /** Show finished pictures instead of animating. Defaults to the learner's reduce-motion setting. */
  reducedMotion?: boolean;
  /** Play the song's tune when a song slide comes up (default true on a page, set false for silent screens). */
  sound?: boolean;
}

export class Projector {
  readonly canvas: HTMLCanvasElement;
  deck: Deck | null = null;
  index = 0;
  private shownAt = 0;
  private raf = 0;
  private running = false;
  private songPlayer: SongPlayer | null = null;
  private songLine = -1;
  private listeners: ((i: number) => void)[] = [];
  constructor(canvas: HTMLCanvasElement, private opts: ProjectorOptions = {}) {
    this.canvas = canvas;
    if (!canvas.width || canvas.width === 300) { canvas.width = W; canvas.height = H; }
    if (opts.reducedMotion === undefined && typeof window !== "undefined") this.opts.reducedMotion = !!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  }
  load(deck: Deck) { this.deck = deck; this.show(0); return this; }
  get slide(): Slide | undefined { return this.deck?.slides[this.index]; }
  onChange(f: (i: number) => void) { this.listeners.push(f); }
  show(i: number) {
    if (!this.deck) return;
    this.index = Math.max(0, Math.min(this.deck.slides.length - 1, i));
    this.shownAt = now();
    this.stopSong();
    if (this.slide?.kind === "song" && this.slide.song && this.opts.sound !== false) this.singSong();
    this.listeners.forEach((f) => f(this.index));
    this.draw();
    if (!this.running) this.kick();
  }
  next() { this.show(this.index + 1); }
  prev() { this.show(this.index - 1); }
  /** Replay the current slide's animation. */
  replay() { this.show(this.index); }
  /** Follow the NPC teacher: show the slide that matches script step `step`. */
  followScript(step: number) { const s = this.deck?.stepSlide[step]; if (s !== undefined && s !== this.index) this.show(s); }
  /** Start the song on a song slide (needs a user gesture in browsers before sound can play). */
  singSong(tempo = 1) {
    const song = this.slide?.song;
    if (!song) return;
    this.stopSong();
    this.songPlayer = playSong(song, { tempo, onLine: (i) => { this.songLine = i; this.draw(); }, onEnd: () => { this.songLine = -1; this.draw(); } });
  }
  /** Song timing without sound (for a silent screen that still lights the words in time). */
  songTiming() { return this.slide?.song ? songTimeline(this.slide.song) : []; }
  stopSong() { this.songPlayer?.stop(); this.songPlayer = null; this.songLine = -1; }
  play() { this.running = true; this.kick(); }
  pause() { this.running = false; cancelAnimationFrame(this.raf); }
  destroy() { this.pause(); this.stopSong(); this.listeners = []; }
  draw() {
    const s = this.slide, ctx = this.canvas.getContext("2d");
    if (!s || !ctx || !this.deck) return;
    const t = this.opts.reducedMotion ? 999 : (now() - this.shownAt) / 1000;
    drawSlide(ctx, s, t, `${this.index + 1} / ${this.deck.slides.length}`, this.songLine, this.canvas.width, this.canvas.height);
    this.opts.onFrame?.();
  }
  private kick() {
    cancelAnimationFrame(this.raf);
    const loop = () => {
      this.draw();
      const s = this.slide, t = (now() - this.shownAt) / 1000;
      const animating = !!s && !this.opts.reducedMotion && (t < s.duration + 0.3 || s.visual?.kind === "weather");
      if (this.running || animating) this.raf = requestAnimationFrame(loop);
    };
    this.raf = requestAnimationFrame(loop);
  }
}
const now = () => (typeof performance === "undefined" ? Date.now() : performance.now());

/** The projector on a page: the screen plus Back / Next / Replay / Sing / Full screen, arrow keys too. */
export function mountProjector(host: HTMLElement, lesson: LessonDef): { projector: Projector; close(): void } {
  ensureStudyStyle(host.ownerDocument);
  const doc = host.ownerDocument, wrap = doc.createElement("div");
  wrap.className = "hs-panel";
  wrap.innerHTML = `<div class="hs-bar"><strong>📽️ Classroom screen</strong>
    <button class="hs-btn" data-prev>◀ Back</button><button class="hs-btn primary" data-next>Next ▶</button>
    <button class="hs-btn" data-replay>↻ Replay</button><button class="hs-btn" data-sing hidden>🎵 Sing</button>
    <button class="hs-btn" data-full>⛶ Full screen</button><span class="hs-tip" data-page></span></div>`;
  const canvas = doc.createElement("canvas");
  canvas.width = W; canvas.height = H;
  Object.assign(canvas.style, { width: "100%", borderRadius: "8px", background: "#fff", display: "block" });
  canvas.setAttribute("role", "img");
  canvas.tabIndex = 0;
  wrap.appendChild(canvas);
  const said = doc.createElement("p");
  said.className = "hs-tip";
  said.setAttribute("aria-live", "polite");
  wrap.appendChild(said);
  host.appendChild(wrap);
  const pj = new Projector(canvas).load(deckFor(lesson));
  const q = <T extends HTMLElement>(s: string) => wrap.querySelector<T>(s)!;
  const sync = (i: number) => {
    const s = pj.deck!.slides[i];
    q("[data-page]").textContent = `${i + 1} of ${pj.deck!.slides.length}`;
    q<HTMLButtonElement>("[data-sing]").hidden = s.kind !== "song";
    canvas.setAttribute("aria-label", `${s.title}. ${(s.lines ?? []).join(" ")}`);
    said.textContent = s.visual ? s.visual.caption : "";
  };
  pj.onChange(sync); sync(0);
  q<HTMLButtonElement>("[data-prev]").onclick = () => pj.prev();
  q<HTMLButtonElement>("[data-next]").onclick = () => pj.next();
  q<HTMLButtonElement>("[data-replay]").onclick = () => pj.replay();
  q<HTMLButtonElement>("[data-sing]").onclick = () => pj.singSong();
  q<HTMLButtonElement>("[data-full]").onclick = () => canvas.requestFullscreen?.();
  canvas.onclick = () => pj.next();
  canvas.onkeydown = (e) => { if (e.key === "ArrowRight" || e.key === " ") { pj.next(); e.preventDefault(); } if (e.key === "ArrowLeft") pj.prev(); };
  return { projector: pj, close: () => { pj.destroy(); wrap.remove(); } };
}
void esc;
