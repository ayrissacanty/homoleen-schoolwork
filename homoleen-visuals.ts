// homoleen-visuals.ts
// Pictures, diagrams and short animations for the teaching examples, made in code from the lesson text,
// so every lesson can show something without image files or paid services.
//
// A Visual draws itself onto any 2D canvas at a time t (seconds), on an 800 x 450 stage that is scaled to fit.
// The classroom projector (homoleen-projector.ts) plays them on the board screen; the reading view, the workbook
// and the textbook draw them in small canvases. reduced motion: draw at t = visual.duration for the final frame.
import type { LessonDef } from "./homoleen-curriculum";
import { PALETTE as P } from "./homoleen-study-ui";

export type VisualKind =
  | "groups" | "array" | "counters" | "take-away" | "number-line" | "fraction" | "fraction-compare" | "clock" | "plane"
  | "graph" | "place-value" | "count" | "coins" | "shapes" | "angle" | "area" | "tape" | "percent" | "hops"
  | "word-build" | "sound-boxes" | "rhyme" | "labeled-cards" | "cycle" | "chain" | "plant" | "weather" | "push-pull"
  | "timeline" | "compass" | "branches" | "then-now" | "t-chart" | "concept-web"
  | "base-ten" | "share" | "compare" | "bars" | "round";

export interface Visual {
  kind: VisualKind;
  /** One short line said or shown under the picture. */
  caption: string;
  /** Seconds the animation takes; draw at t >= duration for the finished picture. */
  duration: number;
  draw(ctx: CanvasRenderingContext2D, width: number, height: number, t: number): void;
}

export const STAGE_W = 800, STAGE_H = 450;

/* ---------------- drawing helpers ---------------- */
type C = CanvasRenderingContext2D;
const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (x: number) => { const k = clamp(x); return k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; };
/** Progress 0-1 of a step that starts at `start` and lasts `dur` seconds. */
const prog = (t: number, start: number, dur: number) => ease((t - start) / dur);
const pop = (t: number, start: number, dur = 0.35) => { const k = clamp((t - start) / dur); return k <= 0 ? 0 : k >= 1 ? 1 : 1 + Math.sin(k * Math.PI) * 0.25 * (1 - k) + (k - 1) * 0; };

function stage(ctx: C, w: number, h: number, paint: (c: C) => void) {
  ctx.save();
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = "#fffdf7";
  ctx.fillRect(0, 0, w, h);
  const s = Math.min(w / STAGE_W, h / STAGE_H);
  ctx.translate((w - STAGE_W * s) / 2, (h - STAGE_H * s) / 2);
  ctx.scale(s, s);
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  paint(ctx);
  ctx.restore();
}
function text(c: C, s: string, x: number, y: number, o: { size?: number; color?: string; align?: CanvasTextAlign; bold?: boolean; max?: number; base?: CanvasTextBaseline } = {}) {
  c.font = `${o.bold ? "700 " : ""}${o.size ?? 22}px system-ui,-apple-system,"Segoe UI",sans-serif`;
  c.fillStyle = o.color ?? P.ink;
  c.textAlign = o.align ?? "center";
  c.textBaseline = o.base ?? "middle";
  c.fillText(s, x, y, o.max);
}
/** Wrap text into lines that fit `max` pixels. */
function wrap(c: C, s: string, max: number, size: number): string[] {
  c.font = `${size}px system-ui,-apple-system,"Segoe UI",sans-serif`;
  const words = s.split(/\s+/), lines: string[] = [];
  let cur = "";
  for (const w of words) {
    const next = cur ? cur + " " + w : w;
    if (c.measureText(next).width > max && cur) { lines.push(cur); cur = w; } else cur = next;
  }
  if (cur) lines.push(cur);
  return lines;
}
function paragraph(c: C, s: string, x: number, y: number, max: number, o: { size?: number; color?: string; align?: CanvasTextAlign; bold?: boolean; lineH?: number } = {}) {
  const size = o.size ?? 20, lh = o.lineH ?? size * 1.3;
  const ls = wrap(c, s, max, size);
  ls.forEach((l, i) => text(c, l, x, y + i * lh, { ...o, size }));
  return ls.length * lh;
}
function round(c: C, x: number, y: number, w: number, h: number, r: number, fill?: string, stroke?: string, lw = 2) {
  c.beginPath();
  c.moveTo(x + r, y);
  c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r);
  c.closePath();
  if (fill) { c.fillStyle = fill; c.fill(); }
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); }
}
function dot(c: C, x: number, y: number, r: number, fill: string, stroke?: string) {
  c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fillStyle = fill; c.fill();
  if (stroke) { c.strokeStyle = stroke; c.lineWidth = 2; c.stroke(); }
}
function arrow(c: C, x1: number, y1: number, x2: number, y2: number, color = P.ink, lw = 3, k = 1) {
  const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k;
  c.strokeStyle = color; c.fillStyle = color; c.lineWidth = lw;
  c.beginPath(); c.moveTo(x1, y1); c.lineTo(x, y); c.stroke();
  if (k < 0.98) return;
  const a = Math.atan2(y2 - y1, x2 - x1), hl = 10 + lw;
  c.beginPath(); c.moveTo(x2, y2);
  c.lineTo(x2 - hl * Math.cos(a - 0.45), y2 - hl * Math.sin(a - 0.45));
  c.lineTo(x2 - hl * Math.cos(a + 0.45), y2 - hl * Math.sin(a + 0.45));
  c.closePath(); c.fill();
}
/** A curved hop arrow from x1 to x2 at baseline y (number lines). */
function hop(c: C, x1: number, x2: number, y: number, k: number, color = P.brick, label?: string) {
  if (k <= 0) return;
  const mx = (x1 + x2) / 2, hgt = Math.min(70, Math.abs(x2 - x1) * 0.5 + 18);
  c.strokeStyle = color; c.lineWidth = 3;
  c.beginPath();
  const steps = 24;
  for (let i = 0; i <= steps * k; i++) {
    const u = i / steps, x = x1 + (x2 - x1) * u, yy = y - 4 * hgt * u * (1 - u);
    i === 0 ? c.moveTo(x, yy) : c.lineTo(x, yy);
  }
  c.stroke();
  if (k >= 1) {
    const dir = Math.sign(x2 - x1) || 1;
    c.fillStyle = color;
    c.beginPath(); c.moveTo(x2, y - 2); c.lineTo(x2 - 12 * dir, y - 14); c.lineTo(x2 - 2 * dir, y - 18); c.closePath(); c.fill();
    if (label) text(c, label, mx, y - hgt - 14, { size: 18, color, bold: true });
  }
}

/* ---------------- little pictures of things ---------------- */
type Icon = "apple" | "cookie" | "marble" | "star" | "flower" | "fish" | "block" | "egg" | "car" | "dot" | "pencil" | "ball" | "shell";
const ICON_WORDS: [RegExp, Icon][] = [
  [/apple|orange|peach|cherr|berr|tomato/, "apple"], [/cookie|cracker|pie|pizza|muffin|biscuit/, "cookie"],
  [/marble|bead|bubble|grape|pea\b|peas/, "marble"], [/star|sticker/, "star"], [/flower|daisy|rose|tulip/, "flower"],
  [/fish|shrimp|crab/, "fish"], [/block|cube|brick|box/, "block"], [/egg/, "egg"], [/car|bus|truck|boat/, "car"],
  [/pencil|crayon|marker/, "pencil"], [/ball|orange/, "ball"], [/shell|oyster/, "shell"],
];
function iconFor(noun: string): Icon {
  const n = noun.toLowerCase();
  for (const [re, i] of ICON_WORDS) if (re.test(n)) return i;
  return "dot";
}
function drawIcon(c: C, icon: Icon, x: number, y: number, r: number, color?: string) {
  c.save();
  switch (icon) {
    case "apple":
      dot(c, x, y + r * 0.1, r, color ?? "#c8382f");
      c.strokeStyle = P.wood; c.lineWidth = r * 0.18; c.beginPath(); c.moveTo(x, y - r * 0.7); c.lineTo(x + r * 0.15, y - r * 1.15); c.stroke();
      c.fillStyle = P.leaf; c.beginPath(); c.ellipse(x + r * 0.45, y - r * 0.95, r * 0.35, r * 0.18, -0.5, 0, Math.PI * 2); c.fill();
      break;
    case "cookie":
      dot(c, x, y, r, color ?? "#d9a35b", "#a8733a");
      for (const [dx, dy] of [[-0.4, -0.3], [0.35, -0.1], [-0.1, 0.35], [0.3, 0.45], [-0.45, 0.25]]) dot(c, x + dx * r, y + dy * r, r * 0.13, "#5a3a22");
      break;
    case "marble": {
      const g = c.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r);
      g.addColorStop(0, "#ffffff"); g.addColorStop(0.35, color ?? P.sky); g.addColorStop(1, "#2d5f86");
      c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill();
      break;
    }
    case "star": {
      c.fillStyle = color ?? P.amber; c.beginPath();
      for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? r * 0.45 : r; c.lineTo(x + rr * Math.cos(a), y + rr * Math.sin(a)); }
      c.closePath(); c.fill(); c.strokeStyle = "#b07a1a"; c.lineWidth = 1.5; c.stroke();
      break;
    }
    case "flower":
      for (let i = 0; i < 6; i++) { const a = (i * Math.PI) / 3; dot(c, x + Math.cos(a) * r * 0.55, y + Math.sin(a) * r * 0.55, r * 0.42, color ?? P.rose); }
      dot(c, x, y, r * 0.38, P.amber);
      break;
    case "fish":
      c.fillStyle = color ?? "#e07b39"; c.beginPath(); c.ellipse(x - r * 0.1, y, r * 0.8, r * 0.5, 0, 0, Math.PI * 2); c.fill();
      c.beginPath(); c.moveTo(x + r * 0.55, y); c.lineTo(x + r, y - r * 0.45); c.lineTo(x + r, y + r * 0.45); c.closePath(); c.fill();
      dot(c, x - r * 0.45, y - r * 0.1, r * 0.1, P.ink);
      break;
    case "block":
      c.fillStyle = color ?? P.brick; c.fillRect(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6);
      c.strokeStyle = "#5e2a18"; c.lineWidth = 2; c.strokeRect(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6);
      break;
    case "egg":
      c.fillStyle = color ?? "#f7efe0"; c.strokeStyle = "#c9b89a"; c.lineWidth = 2;
      c.beginPath(); c.ellipse(x, y, r * 0.72, r, 0, 0, Math.PI * 2); c.fill(); c.stroke();
      break;
    case "car":
      round(c, x - r, y - r * 0.35, r * 2, r * 0.7, r * 0.2, color ?? P.sky);
      round(c, x - r * 0.55, y - r * 0.8, r * 1.1, r * 0.5, r * 0.2, color ?? P.sky);
      dot(c, x - r * 0.55, y + r * 0.4, r * 0.25, P.ink); dot(c, x + r * 0.55, y + r * 0.4, r * 0.25, P.ink);
      break;
    case "pencil":
      c.translate(x, y); c.rotate(-0.6);
      c.fillStyle = color ?? P.amber; c.fillRect(-r, -r * 0.22, r * 1.5, r * 0.44);
      c.fillStyle = "#e8c9a0"; c.beginPath(); c.moveTo(r * 0.5, -r * 0.22); c.lineTo(r, 0); c.lineTo(r * 0.5, r * 0.22); c.closePath(); c.fill();
      c.fillStyle = P.rose; c.fillRect(-r * 1.15, -r * 0.22, r * 0.18, r * 0.44);
      break;
    case "ball":
      dot(c, x, y, r, color ?? "#e46a3a");
      c.strokeStyle = "#7a2d15"; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.moveTo(x - r, y); c.quadraticCurveTo(x, y - r * 0.5, x + r, y); c.stroke();
      break;
    case "shell":
      c.fillStyle = color ?? "#f0c9a8"; c.beginPath(); c.moveTo(x, y + r * 0.8);
      c.arc(x, y, r, Math.PI * 0.85, Math.PI * 0.15, false); c.closePath(); c.fill();
      c.strokeStyle = "#b88763"; c.lineWidth = 1.5;
      for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(x, y + r * 0.8); c.lineTo(x + i * r * 0.38, y - r * 0.85 + Math.abs(i) * r * 0.2); c.stroke(); }
      break;
    default:
      dot(c, x, y, r, color ?? P.brick);
  }
  c.restore();
}

/* ---------------- math visuals ---------------- */
function vGroups(groups: number, each: number, container: string, thing: string): Visual {
  const icon = iconFor(thing), dur = 0.6 + groups * each * 0.12 + 0.8;
  return {
    kind: "groups", duration: dur,
    caption: `${groups} ${container} with ${each} ${thing} in each: ${groups} groups of ${each} make ${groups * each}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cols = Math.min(groups, 5), rows = Math.ceil(groups / cols), gw = 760 / cols, gh = (rows === 1 ? 300 : 340) / rows;
      const r = Math.min(gw, gh) * 0.42, ir = Math.max(6, Math.min(16, r / (Math.sqrt(each) + 1.2)));
      for (let g = 0; g < groups; g++) {
        const cx = 20 + gw * (g % cols) + gw / 2, cy = 30 + gh * Math.floor(g / cols) + gh / 2;
        const k = prog(t, g * 0.1, 0.4);
        c.globalAlpha = k;
        c.fillStyle = "#f3e6cf"; c.strokeStyle = P.wood; c.lineWidth = 3;
        c.beginPath(); c.ellipse(cx, cy, r, r * 0.8, 0, 0, Math.PI * 2); c.fill(); c.stroke();
        c.globalAlpha = 1;
        for (let i = 0; i < each; i++) {
          const start = 0.6 + (g * each + i) * 0.12, kk = prog(t, start, 0.3);
          if (kk <= 0) continue;
          const ring = Math.ceil(Math.sqrt(each)), ix = i % ring, iy = Math.floor(i / ring);
          const tx = cx + (ix - (ring - 1) / 2) * ir * 2.3, ty = cy + (iy - (Math.ceil(each / ring) - 1) / 2) * ir * 2.3;
          drawIcon(c, icon, tx, ty - (1 - kk) * 120, ir);
        }
      }
      const done = prog(t, dur - 0.6, 0.5);
      if (done > 0) { c.globalAlpha = done; text(c, `${groups} groups of ${each} = ${groups * each}`, 400, 425, { size: 30, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function vArray(rows: number, cols: number): Visual {
  const dur = 0.5 + rows * 0.45 + 1;
  return {
    kind: "array", duration: dur, caption: `${rows} rows of ${cols}: ${rows} x ${cols} = ${rows * cols}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cell = Math.min(60, 560 / Math.max(rows, cols)), x0 = 400 - (cols * cell) / 2, y0 = 200 - (rows * cell) / 2;
      for (let r = 0; r < rows; r++) {
        const k = prog(t, 0.3 + r * 0.45, 0.4);
        for (let q = 0; q < cols; q++) if (k > 0) dot(c, x0 + q * cell + cell / 2, y0 + r * cell + cell / 2, cell * 0.36 * k, r % 2 ? P.green : P.brick);
        if (k >= 1) text(c, String((r + 1) * cols), x0 + cols * cell + 30, y0 + r * cell + cell / 2, { size: 18, color: P.gray, align: "left" });
      }
      const d = prog(t, dur - 0.7, 0.5);
      if (d > 0) { c.globalAlpha = d; text(c, `${rows} x ${cols} = ${rows * cols}`, 400, 420, { size: 32, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function tenFrames(c: C, n: number, x0: number, y0: number, cell: number, colorOf: (i: number) => string, shown: (i: number) => number, crossed?: (i: number) => number) {
  const frames = Math.max(1, Math.ceil(n / 10));
  for (let f = 0; f < frames; f++) {
    const fx = x0, fy = y0 + f * (cell * 2 + 24);
    for (let i = 0; i < 10; i++) {
      const x = fx + (i % 5) * cell, y = fy + Math.floor(i / 5) * cell;
      c.strokeStyle = P.wood; c.lineWidth = 2; c.strokeRect(x, y, cell, cell);
      const idx = f * 10 + i;
      if (idx >= n) continue;
      const k = shown(idx);
      if (k > 0) dot(c, x + cell / 2, y + cell / 2, cell * 0.36 * k, colorOf(idx));
      const xk = crossed?.(idx) ?? 0;
      if (xk > 0) { c.strokeStyle = P.ink; c.lineWidth = 4; c.beginPath(); c.moveTo(x + 8, y + 8); c.lineTo(x + 8 + (cell - 16) * xk, y + 8 + (cell - 16) * xk); c.stroke(); if (xk >= 1) { c.beginPath(); c.moveTo(x + cell - 8, y + 8); c.lineTo(x + 8, y + cell - 8); c.stroke(); } }
    }
  }
}
function vCounters(a: number, b: number): Visual {
  const n = a + b, dur = 0.4 + n * 0.12 + 1.2;
  return {
    kind: "counters", duration: dur, caption: `${a} and ${b} more make ${n}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cell = n > 10 ? 52 : 64, x0 = 400 - cell * 2.5;
      tenFrames(c, n, x0, n > 10 ? 70 : 120, cell, (i) => (i < a ? P.brick : P.green), (i) => prog(t, 0.3 + (i < a ? i * 0.1 : a * 0.1 + 0.4 + (i - a) * 0.15), 0.3));
      text(c, `${a}`, x0 - 60, 140, { size: 34, bold: true, color: P.brick });
      const k = prog(t, 0.3 + a * 0.1 + 0.3, 0.3);
      if (k > 0) { c.globalAlpha = k; text(c, `+ ${b}`, x0 + cell * 5 + 70, 140, { size: 34, bold: true, color: P.green }); c.globalAlpha = 1; }
      const d = prog(t, dur - 0.8, 0.5);
      if (d > 0) { c.globalAlpha = d; text(c, `${a} + ${b} = ${n}`, 400, 415, { size: 34, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function vTakeAway(a: number, b: number): Visual {
  const dur = 0.3 + a * 0.08 + b * 0.25 + 1.2;
  return {
    kind: "take-away", duration: dur, caption: `Start with ${a}, take away ${b}, and ${a - b} are left.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cell = a > 10 ? 52 : 64, x0 = 400 - cell * 2.5, start = 0.3 + a * 0.08;
      tenFrames(c, a, x0, a > 10 ? 70 : 120, cell, () => P.brick, (i) => prog(t, 0.2 + i * 0.08, 0.25), (i) => (i >= a - b ? prog(t, start + (a - 1 - i) * 0.25, 0.22) : 0));
      const d = prog(t, dur - 0.8, 0.5);
      if (d > 0) { c.globalAlpha = d; text(c, `${a} - ${b} = ${a - b}`, 400, 415, { size: 34, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function numberLine(c: C, lo: number, hi: number, y: number, ticks: number, labelEvery = 1, fmt: (v: number) => string = String) {
  const x0 = 70, x1 = 730, X = (v: number) => x0 + ((v - lo) / (hi - lo)) * (x1 - x0);
  c.strokeStyle = P.ink; c.lineWidth = 3;
  c.beginPath(); c.moveTo(x0 - 20, y); c.lineTo(x1 + 20, y); c.stroke();
  for (let i = 0; i <= ticks; i++) {
    const v = lo + ((hi - lo) * i) / ticks, x = X(v);
    c.beginPath(); c.moveTo(x, y - 10); c.lineTo(x, y + 10); c.stroke();
    if (i % labelEvery === 0) text(c, fmt(Math.round(v * 1000) / 1000), x, y + 30, { size: 18 });
  }
  return X;
}
function niceRange(a: number, b: number): [number, number, number] {
  const lo0 = Math.min(a, b), hi0 = Math.max(a, b), span = Math.max(1, hi0 - lo0);
  const step = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].find((s) => span / s <= 10) ?? 1000;
  const lo = Math.floor(lo0 / step) * step - (lo0 % step === 0 && lo0 > 0 ? step : 0), hi = Math.ceil(hi0 / step) * step + (hi0 % step === 0 ? step : 0);
  return [Math.max(lo0 >= 0 ? 0 : lo, lo), hi, Math.round((hi - Math.max(lo0 >= 0 ? 0 : lo, lo)) / step)];
}
function vJump(a: number, b: number, op: "+" | "-"): Visual {
  const r = op === "+" ? a + b : a - b, [lo, hi, ticks] = niceRange(a, r), dur = 2.4;
  return {
    kind: "number-line", duration: dur, caption: `Start at ${a} and jump ${op === "+" ? "forward" : "back"} ${b} to land on ${r}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const X = numberLine(c, lo, hi, 280, ticks, ticks > 12 ? 2 : 1);
      dot(c, X(a), 280, 10, P.brick);
      text(c, `start ${a}`, X(a), 320 + 18, { size: 16, color: P.brick });
      hop(c, X(a), X(r), 280, prog(t, 0.4, 1.2), P.green, `${op}${b}`);
      const d = prog(t, 1.6, 0.5);
      if (d > 0) { dot(c, X(r), 280, 10 * d, P.green); c.globalAlpha = d; text(c, `${a} ${op} ${b} = ${r}`, 400, 90, { size: 34, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function vHops(nums: number[]): Visual {
  const step = nums[1] - nums[0], [lo, hi, ticks] = niceRange(nums[0], nums[nums.length - 1]), dur = 0.5 + nums.length * 0.5;
  return {
    kind: "hops", duration: dur, caption: `Count on by ${Math.abs(step) === 1 ? "ones" : Math.abs(step)}: ${nums.join(", ")}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const X = numberLine(c, lo, hi, 300, ticks, ticks > 12 ? 2 : 1);
      nums.forEach((v, i) => {
        if (i > 0) hop(c, X(nums[i - 1]), X(v), 300, prog(t, 0.3 + (i - 1) * 0.5, 0.45), i % 2 ? P.green : P.brick);
        const k = prog(t, 0.3 + i * 0.5, 0.3);
        if (k > 0) { dot(c, X(v), 300, 8 * k, P.brick); text(c, String(v), X(v), 220 - (i % 2) * 26, { size: 24, bold: true, color: P.brick }); }
      });
    }),
  };
}
function shadeFraction(c: C, n: number, d: number, x: number, y: number, w: number, h: number, k: number, color: string, label = true) {
  const parts = Math.max(n, d), seg = w / d;
  for (let i = 0; i < Math.ceil(parts / d) * d; i++) {
    const row = Math.floor(i / d), px = x + (i % d) * seg, py = y + row * (h + 14);
    const on = i < n && prog(k * (n + 1), i, 1) > 0;
    c.fillStyle = on ? color : "#fff";
    c.globalAlpha = on ? Math.min(1, k * (n + 1) - i) : 1;
    c.fillRect(px, py, seg, h);
    c.globalAlpha = 1;
    c.strokeStyle = P.ink; c.lineWidth = 2; c.strokeRect(px, py, seg, h);
  }
  if (label) text(c, `${n}/${d}`, x + w + 50, y + h / 2, { size: 30, bold: true, color });
}
function vFraction(n: number, d: number, onLine: boolean): Visual {
  const dur = 0.6 + n * 0.35 + 0.8;
  return {
    kind: onLine ? "number-line" : "fraction", duration: dur,
    caption: onLine ? `${n}/${d} sits ${n} jumps of 1/${d} from 0.` : `${n}/${d}: the whole is cut into ${d} equal parts and ${n} ${n === 1 ? "is" : "are"} shaded.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      if (onLine) {
        const hi = Math.max(1, Math.ceil(n / d)), X = numberLine(c, 0, hi, 290, d * hi, 1, (v) => { const k = Math.round(v * d); return k % d === 0 ? String(k / d) : `${k}/${d}`; });
        for (let i = 0; i < n; i++) hop(c, X(i / d), X((i + 1) / d), 290, prog(t, 0.4 + i * 0.35, 0.33), i % 2 ? P.green : P.brick);
        const k = prog(t, 0.4 + n * 0.35, 0.3);
        if (k > 0) { dot(c, X(n / d), 290, 11 * k, P.brick); text(c, `${n}/${d}`, X(n / d), 140, { size: 34, bold: true, color: P.brick }); }
        return;
      }
      const whole = Math.max(1, Math.ceil(n / d)), bw = 520, bh = whole > 1 ? 70 : 100;
      shadeFraction(c, n, d, 80, 200 - (whole - 1) * 42, bw, bh, prog(t, 0.4, n * 0.35), P.amber);
      if (d <= 12 && whole === 1) {
        const cx = 400, cy = 95, r = 62;
        for (let i = 0; i < d; i++) {
          c.beginPath(); c.moveTo(cx, cy);
          c.arc(cx, cy, r, -Math.PI / 2 + (i * 2 * Math.PI) / d, -Math.PI / 2 + ((i + 1) * 2 * Math.PI) / d);
          c.closePath();
          c.fillStyle = i < n && prog(t, 0.4 + i * 0.35, 0.3) > 0 ? P.amber : "#fff"; c.fill();
          c.strokeStyle = P.ink; c.lineWidth = 2; c.stroke();
        }
      }
    }),
  };
}
function vFractionCompare(fr: [number, number][]): Visual {
  const dur = 0.5 + fr.length * 0.9 + 0.8;
  const vals = fr.map(([n, d]) => n / d), eq = vals.every((v) => Math.abs(v - vals[0]) < 1e-9);
  const best = vals.indexOf(Math.max(...vals));
  return {
    kind: "fraction-compare", duration: dur,
    caption: eq ? `${fr.map(([n, d]) => `${n}/${d}`).join(" and ")} cover the same amount: they are equal.` : `${fr.map(([n, d]) => `${n}/${d}`).join(", ")}: the longer shaded bar is the bigger fraction.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const bh = 60, gap = (360 - fr.length * bh) / (fr.length + 1);
      fr.forEach(([n, d], i) => shadeFraction(c, Math.min(n, d), d, 80, 30 + gap + i * (bh + gap), 520, bh, prog(t, 0.4 + i * 0.9, 0.8), [P.amber, P.green, P.sky][i % 3]));
      const k = prog(t, dur - 0.7, 0.5);
      if (k > 0) {
        c.globalAlpha = k;
        if (eq) { c.setLineDash([8, 8]); c.strokeStyle = P.brick; c.lineWidth = 3; const x = 80 + 520 * vals[0]; c.beginPath(); c.moveTo(x, 20); c.lineTo(x, 400); c.stroke(); c.setLineDash([]); }
        text(c, eq ? "Same size!" : `${fr[best][0]}/${fr[best][1]} is the biggest`, 400, 425, { size: 28, bold: true, color: P.brick });
        c.globalAlpha = 1;
      }
    }),
  };
}
function vClock(hh: number, mm: number): Visual {
  const dur = 2.2;
  return {
    kind: "clock", duration: dur, caption: `The short hand points near ${hh}, the long hand at ${mm === 0 ? "12" : mm / 5 === Math.floor(mm / 5) ? String(mm / 5) : `${mm} minutes`}: ${hh}:${String(mm).padStart(2, "0")}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cx = 300, cy = 225, r = 170, k = prog(t, 0.2, 1.6);
      dot(c, cx, cy, r, "#fff", P.brick); c.lineWidth = 8; c.strokeStyle = P.brick; c.beginPath(); c.arc(cx, cy, r, 0, Math.PI * 2); c.stroke();
      for (let i = 0; i < 60; i++) {
        const a = (i / 60) * Math.PI * 2, big = i % 5 === 0;
        c.strokeStyle = P.ink; c.lineWidth = big ? 4 : 1.5;
        c.beginPath(); c.moveTo(cx + Math.sin(a) * (r - (big ? 22 : 12)), cy - Math.cos(a) * (r - (big ? 22 : 12))); c.lineTo(cx + Math.sin(a) * (r - 6), cy - Math.cos(a) * (r - 6)); c.stroke();
      }
      for (let i = 1; i <= 12; i++) { const a = (i / 12) * Math.PI * 2; text(c, String(i), cx + Math.sin(a) * (r - 45), cy - Math.cos(a) * (r - 45), { size: 28, bold: true }); }
      const total = (hh % 12) * 60 + mm, cur = total * k;
      const ma = ((cur % 60) / 60) * Math.PI * 2, ha = ((cur / 60) / 12) * Math.PI * 2;
      c.strokeStyle = P.green; c.lineWidth = 7; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.sin(ma) * (r - 30), cy - Math.cos(ma) * (r - 30)); c.stroke();
      c.strokeStyle = P.brick; c.lineWidth = 11; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.sin(ha) * (r - 80), cy - Math.cos(ha) * (r - 80)); c.stroke();
      dot(c, cx, cy, 10, P.ink);
      if (k >= 1) { round(c, 520, 180, 220, 90, 14, P.ink); text(c, `${hh}:${String(mm).padStart(2, "0")}`, 630, 225, { size: 52, bold: true, color: "#ffe9a8" }); }
      text(c, "short hand: hour", 630, 320, { size: 18, color: P.brick }); text(c, "long hand: minutes", 630, 348, { size: 18, color: P.green });
    }),
  };
}
function vPlane(points: { x: number; y: number; label?: string }[], line?: { m: number; b: number } | "parabola"): Visual {
  const all = points.flatMap((p) => [Math.abs(p.x), Math.abs(p.y)]);
  const R = Math.max(5, Math.min(20, Math.ceil(Math.max(5, ...all) + 1)));
  const neg = points.some((p) => p.x < 0 || p.y < 0) || !!line;
  const dur = 0.8 + points.length * 0.5 + (line ? 1.2 : 0);
  return {
    kind: line ? "graph" : "plane", duration: dur,
    caption: line ? (line === "parabola" ? "The graph of y = x squared makes a U shape called a parabola." : `y = ${line.m}x ${line.b < 0 ? "-" : "+"} ${Math.abs(line.b)}: a straight line.`)
      : `Plot ${points.map((p) => `${p.label ?? ""}(${p.x}, ${p.y})`).join(", ")}: go across x, then up or down y.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const size = 400, x0 = neg ? 400 : 230, y0 = neg ? 225 : 420, unit = (neg ? size / 2 : size) / R;
      const X = (v: number) => x0 + v * unit, Y = (v: number) => y0 - v * unit;
      c.strokeStyle = P.line; c.lineWidth = 1;
      for (let i = neg ? -R : 0; i <= R; i++) { c.beginPath(); c.moveTo(X(i), Y(neg ? -R : 0)); c.lineTo(X(i), Y(R)); c.stroke(); c.beginPath(); c.moveTo(X(neg ? -R : 0), Y(i)); c.lineTo(X(R), Y(i)); c.stroke(); }
      c.strokeStyle = P.ink; c.lineWidth = 3;
      arrow(c, X(neg ? -R : 0), y0, X(R) + 14, y0); arrow(c, x0, Y(neg ? -R : 0), x0, Y(R) - 14);
      text(c, "x", X(R) + 24, y0 + 2, { size: 22, bold: true }); text(c, "y", x0, Y(R) - 26, { size: 22, bold: true });
      const lbl = R <= 10 ? 1 : 5;
      for (let i = neg ? -R : 1; i <= R; i++) if (i !== 0 && i % lbl === 0) { text(c, String(i), X(i), y0 + 16, { size: 13, color: P.gray }); text(c, String(i), x0 - 14, Y(i), { size: 13, color: P.gray }); }
      points.forEach((p, i) => {
        const k = prog(t, 0.5 + i * 0.5, 0.45);
        if (k <= 0) return;
        c.setLineDash([6, 6]); c.strokeStyle = P.amber; c.lineWidth = 2;
        c.beginPath(); c.moveTo(X(0), Y(0)); c.lineTo(X(p.x * Math.min(1, k * 2)), Y(0));
        if (k > 0.5) c.lineTo(X(p.x), Y(p.y * (k - 0.5) * 2));
        c.stroke(); c.setLineDash([]);
        if (k >= 1) { dot(c, X(p.x), Y(p.y), 8, P.brick); text(c, `${p.label ?? ""}(${p.x}, ${p.y})`, X(p.x) + 12, Y(p.y) - 16, { size: 17, bold: true, color: P.brick, align: "left" }); }
      });
      if (line) {
        const k = prog(t, 0.8 + points.length * 0.5, 1.1), f = line === "parabola" ? (x: number) => x * x : (x: number) => line.m * x + line.b;
        c.save(); c.beginPath(); c.rect(X(neg ? -R : 0), Y(R), (neg ? 2 : 1) * R * unit, (neg ? 2 : 1) * R * unit); c.clip();
        c.strokeStyle = P.green; c.lineWidth = 4; c.beginPath();
        const a = neg ? -R : 0, span = (R - a) * k;
        for (let i = 0; i <= 80; i++) { const x = a + (span * i) / 80; i === 0 ? c.moveTo(X(x), Y(f(x))) : c.lineTo(X(x), Y(f(x))); }
        c.stroke(); c.restore();
      }
    }),
  };
}
function vPlaceValue(num: number): Visual {
  const digits = String(Math.round(num)).split(""), names = ["ones", "tens", "hundreds", "thousands", "ten thousands", "hundred thousands", "millions", "ten millions"];
  const n = digits.length, dur = 0.4 + n * 0.35 + 0.8;
  return {
    kind: "place-value", duration: dur, caption: `${num.toLocaleString("en-US")}: each digit's place tells what it is worth.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cw = Math.min(110, 740 / n), x0 = 400 - (cw * n) / 2;
      digits.forEach((dg, i) => {
        const place = n - 1 - i, x = x0 + i * cw;
        round(c, x + 3, 120, cw - 6, 60, 8, ["#f3e6cf", "#e6efe1", "#e1ecf5"][Math.floor(place / 3) % 3], P.wood);
        text(c, names[place] ?? "", x + cw / 2, 150, { size: Math.min(16, cw / 7), bold: true, max: cw - 10 });
        const k = prog(t, 0.3 + i * 0.35, 0.35);
        if (k > 0) {
          c.globalAlpha = k; text(c, dg, x + cw / 2, 240 - (1 - k) * 60, { size: 56, bold: true, color: P.brick });
          const worth = Number(dg) * Math.pow(10, place);
          text(c, worth.toLocaleString("en-US"), x + cw / 2, 310, { size: Math.min(18, cw / 5), color: P.green, max: cw - 6 }); c.globalAlpha = 1;
        }
      });
      const k = prog(t, dur - 0.7, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, num.toLocaleString("en-US"), 400, 395, { size: 40, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function vCount(n: number, thing: string): Visual {
  const icon = iconFor(thing), dur = 0.4 + n * 0.35 + 0.6;
  return {
    kind: "count", duration: dur, caption: `Count them one by one: ${n} ${thing}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cols = Math.min(10, n), rows = Math.ceil(n / cols), gap = 720 / cols, r = Math.min(26, gap * 0.36);
      for (let i = 0; i < n; i++) {
        const k = prog(t, 0.3 + i * 0.35, 0.3);
        if (k <= 0) continue;
        const x = 40 + gap * (i % cols) + gap / 2, y = 190 - (rows - 1) * 55 + Math.floor(i / cols) * 110;
        drawIcon(c, icon, x, y, r * k);
        text(c, String(i + 1), x, y + r + 24, { size: 22, bold: true, color: P.green });
      }
      const k = prog(t, dur - 0.5, 0.4);
      if (k > 0) { c.globalAlpha = k; text(c, `${n}!`, 400, 410, { size: 48, bold: true, color: P.brick }); c.globalAlpha = 1; }
    }),
  };
}
const COINS: Record<string, { v: number; r: number; color: string; name: string }> = {
  penny: { v: 1, r: 30, color: "#c27a46", name: "penny" }, nickel: { v: 5, r: 34, color: "#c9c9c9", name: "nickel" },
  dime: { v: 10, r: 27, color: "#d6d6d6", name: "dime" }, quarter: { v: 25, r: 38, color: "#cfcfcf", name: "quarter" },
};
function vCoins(list: string[]): Visual {
  const coins = list.map((k) => COINS[k]).filter(Boolean), dur = 0.4 + coins.length * 0.45 + 0.8;
  const total = coins.reduce((s, x) => s + x.v, 0);
  return {
    kind: "coins", duration: dur, caption: `${coins.map((x) => x.name).join(", ")}: ${total} cents.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const gap = Math.min(150, 720 / coins.length);
      let run = 0;
      coins.forEach((co, i) => {
        const k = prog(t, 0.3 + i * 0.45, 0.35);
        if (k <= 0) return;
        run += co.v;
        const x = 400 - (gap * (coins.length - 1)) / 2 + i * gap;
        dot(c, x, 190, co.r * k, co.color, "#8d8d8d");
        text(c, `${co.v}¢`, x, 190, { size: 20, bold: true });
        text(c, co.name, x, 250, { size: 18 });
        text(c, `${run}¢`, x, 290, { size: 18, color: P.green, bold: true });
      });
      const k = prog(t, dur - 0.7, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, `Total: ${total}¢`, 400, 390, { size: 38, bold: true, color: P.brick }); c.globalAlpha = 1; }
    }),
  };
}
const SHAPES = ["circle", "square", "triangle", "rectangle", "hexagon", "pentagon", "trapezoid", "rhombus", "oval", "octagon", "cube", "sphere", "cone", "cylinder", "pyramid"] as const;
function drawShape(c: C, s: string, x: number, y: number, r: number, k: number, color: string) {
  c.save(); c.fillStyle = color; c.strokeStyle = P.ink; c.lineWidth = 3; c.globalAlpha = k;
  c.beginPath();
  const poly = (n: number, rot = -Math.PI / 2) => { for (let i = 0; i < n; i++) { const a = rot + (i * Math.PI * 2) / n; c.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); } c.closePath(); };
  switch (s) {
    case "circle": c.arc(x, y, r, 0, Math.PI * 2); break;
    case "oval": c.ellipse(x, y, r * 1.2, r * 0.75, 0, 0, Math.PI * 2); break;
    case "square": c.rect(x - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6); break;
    case "rectangle": c.rect(x - r * 1.15, y - r * 0.65, r * 2.3, r * 1.3); break;
    case "triangle": poly(3); break;
    case "pentagon": poly(5); break;
    case "hexagon": poly(6, 0); break;
    case "octagon": poly(8, Math.PI / 8); break;
    case "rhombus": c.moveTo(x, y - r); c.lineTo(x + r * 0.7, y); c.lineTo(x, y + r); c.lineTo(x - r * 0.7, y); c.closePath(); break;
    case "trapezoid": c.moveTo(x - r * 0.6, y - r * 0.6); c.lineTo(x + r * 0.6, y - r * 0.6); c.lineTo(x + r * 1.1, y + r * 0.6); c.lineTo(x - r * 1.1, y + r * 0.6); c.closePath(); break;
    case "cube": {
      const a = r * 0.75, d = r * 0.4;
      c.rect(x - a, y - a + d, a * 2, a * 2); c.fill(); c.stroke();
      c.beginPath(); c.moveTo(x - a, y - a + d); c.lineTo(x - a + d, y - a); c.lineTo(x + a + d, y - a); c.lineTo(x + a, y - a + d); c.closePath(); c.fillStyle = "#ffffff66"; c.fill(); c.stroke();
      c.beginPath(); c.moveTo(x + a, y - a + d); c.lineTo(x + a + d, y - a); c.lineTo(x + a + d, y + a); c.lineTo(x + a, y + a + d); c.closePath(); c.fillStyle = "#00000022"; c.fill();
      break;
    }
    case "sphere": { const g = c.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r); g.addColorStop(0, "#fff"); g.addColorStop(1, color); c.fillStyle = g; c.arc(x, y, r, 0, Math.PI * 2); break; }
    case "cone": c.moveTo(x, y - r); c.lineTo(x + r * 0.75, y + r * 0.65); c.ellipse(x, y + r * 0.65, r * 0.75, r * 0.22, 0, 0, Math.PI); c.closePath(); break;
    case "cylinder": c.ellipse(x, y + r * 0.7, r * 0.7, r * 0.2, 0, 0, Math.PI); c.lineTo(x - r * 0.7, y - r * 0.7); c.ellipse(x, y - r * 0.7, r * 0.7, r * 0.2, 0, Math.PI, Math.PI * 2); c.closePath(); c.fill(); c.stroke(); c.beginPath(); c.ellipse(x, y - r * 0.7, r * 0.7, r * 0.2, 0, 0, Math.PI * 2); c.fillStyle = "#ffffff55"; break;
    case "pyramid": c.moveTo(x, y - r); c.lineTo(x + r * 0.9, y + r * 0.55); c.lineTo(x + r * 0.2, y + r * 0.85); c.lineTo(x - r * 0.8, y + r * 0.5); c.closePath(); c.fill(); c.stroke(); c.beginPath(); c.moveTo(x, y - r); c.lineTo(x + r * 0.2, y + r * 0.85); break;
  }
  c.fill(); c.stroke(); c.restore();
}
function vShapes(list: string[]): Visual {
  const sides: Record<string, string> = { circle: "no corners", oval: "no corners", triangle: "3 sides", square: "4 equal sides", rectangle: "4 sides, 4 square corners", rhombus: "4 equal sides", trapezoid: "4 sides", pentagon: "5 sides", hexagon: "6 sides", octagon: "8 sides",
    cube: "6 square faces", sphere: "round like a ball", cone: "1 flat circle, 1 point", cylinder: "2 flat circles, rolls and stacks", pyramid: "a flat base and triangle faces" };
  const dur = 0.4 + list.length * 0.5 + 0.4, colors = [P.amber, P.sky, P.rose, P.leaf, P.plum];
  return {
    kind: "shapes", duration: dur, caption: list.map((s) => `${s}: ${sides[s]}`).join("; ") + ".",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const gap = 760 / list.length, r = Math.min(80, gap * 0.32);
      list.forEach((s, i) => {
        const k = prog(t, 0.3 + i * 0.5, 0.45), x = 20 + gap * i + gap / 2;
        if (k <= 0) return;
        drawShape(c, s, x, 200, r * (0.6 + 0.4 * k), k, colors[i % colors.length]);
        text(c, s, x, 330, { size: 24, bold: true }); text(c, sides[s] ?? "", x, 362, { size: 16, color: P.gray, max: gap - 10 });
      });
    }),
  };
}
function vAngle(deg: number): Visual {
  const dur = 2, kind = deg === 90 ? "right" : deg < 90 ? "acute" : deg < 180 ? "obtuse" : deg === 180 ? "straight" : "reflex";
  return {
    kind: "angle", duration: dur, caption: `A ${deg}° angle is ${kind === "reflex" ? "a reflex angle" : `${kind === "acute" ? "an" : "a"} ${kind} angle`}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cx = 400, cy = 330, r = 240, k = prog(t, 0.2, 1.4), a = (deg * Math.PI) / 180 * k;
      c.strokeStyle = P.line; c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, r, Math.PI, 0); c.stroke();
      for (let i = 0; i <= 180; i += 10) { const q = Math.PI + (i * Math.PI) / 180; c.beginPath(); c.moveTo(cx + Math.cos(q) * (r - (i % 30 ? 10 : 20)), cy + Math.sin(q) * (r - (i % 30 ? 10 : 20))); c.lineTo(cx + Math.cos(q) * r, cy + Math.sin(q) * r); c.stroke(); if (i % 30 === 0) text(c, String(i), cx + Math.cos(q) * (r + 18), cy + Math.sin(q) * (r + 18), { size: 14, color: P.gray }); }
      c.strokeStyle = P.ink; c.lineWidth = 5;
      c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + r - 20, cy); c.stroke();
      c.strokeStyle = P.brick; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(-a) * (r - 20), cy + Math.sin(-a) * (r - 20)); c.stroke();
      c.fillStyle = "#e0a43a55"; c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, 70, 0, -a, true); c.closePath(); c.fill();
      if (deg === 90 && k >= 1) { c.strokeStyle = P.ink; c.lineWidth = 2; c.strokeRect(cx, cy - 26, 26, 26); }
      text(c, `${Math.round(deg * k)}°`, cx + 110, cy - 40, { size: 34, bold: true, color: P.brick });
      if (k >= 1) text(c, `${kind} angle`, cx, 410, { size: 26, bold: true, color: P.green });
    }),
  };
}
function vArea(L: number, W: number, perimeter: boolean): Visual {
  const dur = perimeter ? 2.6 : 0.5 + W * 0.35 + 0.8;
  return {
    kind: "area", duration: dur,
    caption: perimeter ? `Walk all the way around: ${L} + ${W} + ${L} + ${W} = ${2 * (L + W)}.` : `${W} rows of ${L} square units: ${L} x ${W} = ${L * W} square units.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const u = Math.min(46, 600 / L, 300 / W), x0 = 400 - (L * u) / 2, y0 = 200 - (W * u) / 2;
      for (let r = 0; r < W; r++) for (let q = 0; q < L; q++) {
        const k = perimeter ? 1 : prog(t, 0.3 + r * 0.35, 0.3);
        c.fillStyle = k > 0 && !perimeter ? (r % 2 ? "#cfe3c6" : "#f3dfb8") : "#fff"; c.fillRect(x0 + q * u, y0 + r * u, u, u * (perimeter ? 1 : 1));
        c.strokeStyle = P.line; c.lineWidth = 1; c.strokeRect(x0 + q * u, y0 + r * u, u, u);
      }
      c.strokeStyle = P.ink; c.lineWidth = 3; c.strokeRect(x0, y0, L * u, W * u);
      text(c, `${L}`, 400, y0 - 22, { size: 24, bold: true }); text(c, `${W}`, x0 - 26, 200, { size: 24, bold: true });
      if (perimeter) {
        const k = prog(t, 0.3, 1.8), tot = 2 * (L + W) * u;
        let left = tot * k;
        c.strokeStyle = P.brick; c.lineWidth = 7; c.beginPath(); c.moveTo(x0, y0);
        const seg: [number, number][] = [[x0 + L * u, y0], [x0 + L * u, y0 + W * u], [x0, y0 + W * u], [x0, y0]];
        let px = x0, py = y0;
        for (const [sx, sy] of seg) { const len = Math.hypot(sx - px, sy - py), f = Math.min(1, left / len); c.lineTo(px + (sx - px) * f, py + (sy - py) * f); left -= len; px = sx; py = sy; if (left <= 0) break; }
        c.stroke();
      }
      const k = prog(t, dur - 0.6, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, perimeter ? `Perimeter = ${2 * (L + W)} units` : `Area = ${L} x ${W} = ${L * W} square units`, 400, 425, { size: 28, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function vTape(a: number, b: number, nameA: string, nameB: string): Visual {
  const dur = 2.2;
  return {
    kind: "tape", duration: dur, caption: `For every ${a} ${nameA} there are ${b} ${nameB}: the ratio is ${a} to ${b}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const max = Math.max(a, b), u = Math.min(70, 560 / max);
      [[a, nameA, P.brick, 130], [b, nameB, P.sky, 250]].forEach(([n, name, col, y], j) => {
        text(c, String(name), 120, (y as number) + 25, { size: 22, bold: true, align: "right" });
        for (let i = 0; i < (n as number); i++) {
          const k = prog(t, 0.3 + j * 0.7 + i * 0.08, 0.25);
          if (k > 0) round(c, 140 + i * u, y as number, u * k - 4, 50, 6, col as string, P.ink, 1.5);
        }
      });
      const k = prog(t, 1.6, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, `${a} : ${b}`, 400, 380, { size: 44, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function vPercent(p: number): Visual {
  const dur = 0.4 + Math.min(p, 100) * 0.02 + 0.6;
  return {
    kind: "percent", duration: dur, caption: `${p}% means ${p} out of every 100.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const u = 36, x0 = 400 - u * 5 - 120, y0 = 45, shown = Math.round(Math.min(p, 100) * prog(t, 0.3, Math.min(p, 100) * 0.02));
      for (let i = 0; i < 100; i++) { const x = x0 + (i % 10) * u, y = y0 + Math.floor(i / 10) * u; c.fillStyle = i < shown ? P.green : "#fff"; c.fillRect(x, y, u, u); c.strokeStyle = P.line; c.lineWidth = 1; c.strokeRect(x, y, u, u); }
      c.strokeStyle = P.ink; c.lineWidth = 2; c.strokeRect(x0, y0, u * 10, u * 10);
      text(c, `${shown}%`, 640, 200, { size: 60, bold: true, color: P.green }); text(c, `${shown} out of 100`, 640, 260, { size: 22 });
    }),
  };
}


function vBaseTen(tens: number, ones: number, hundreds = 0): Visual {
  const dur = 0.4 + (hundreds + tens) * 0.3 + ones * 0.15 + 0.7, total = hundreds * 100 + tens * 10 + ones;
  return {
    kind: "base-ten", duration: dur, caption: `${hundreds ? `${hundreds} hundreds, ` : ""}${tens} tens and ${ones} ones make ${total}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      let x = 60, step = 0;
      for (let i = 0; i < hundreds; i++, step++) {
        const k = prog(t, 0.3 + step * 0.3, 0.3); if (k <= 0) continue;
        for (let r = 0; r < 10; r++) for (let q = 0; q < 10; q++) { c.fillStyle = "#e9c46a"; c.fillRect(x + q * 14, 80 + r * 14, 13 * k, 13 * k); }
        c.strokeStyle = P.wood; c.lineWidth = 2; c.strokeRect(x, 80, 140, 140); x += 160;
      }
      for (let i = 0; i < tens; i++, step++) {
        const k = prog(t, 0.3 + step * 0.3, 0.3); if (k <= 0) continue;
        for (let r = 0; r < 10; r++) { c.fillStyle = P.green; c.fillRect(x, 220 - 14 * 10 + r * 14 * k + (1 - k) * 60, 14, 13); }
        c.strokeStyle = "#1e3d26"; c.lineWidth = 2; c.strokeRect(x, 80, 14, 140); x += 24;
      }
      x += 20;
      for (let i = 0; i < ones; i++) { const k = prog(t, 0.3 + step * 0.3 + i * 0.15, 0.2); if (k > 0) { c.fillStyle = P.brick; c.fillRect(x + (i % 5) * 20, 160 + Math.floor(i / 5) * 20 - (1 - k) * 40, 16, 16); } }
      if (hundreds) text(c, `${hundreds} hundreds`, 130, 260, { size: 20, color: P.wood, bold: true });
      text(c, `${tens} tens`, 60 + hundreds * 160 + tens * 12, 260, { size: 20, color: P.green, bold: true });
      text(c, `${ones} ones`, x + 45, 260, { size: 20, color: P.brick, bold: true });
      const k = prog(t, dur - 0.6, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, `= ${total}`, 400, 370, { size: 52, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function vShare(total: number, groups: number): Visual {
  const each = Math.floor(total / groups), rem = total - each * groups, dur = 0.5 + total * 0.12 + 0.9;
  return {
    kind: "share", duration: dur, caption: `Share ${total} into ${groups} equal groups: ${each} in each${rem ? `, ${rem} left over` : ""}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const gw = 760 / groups, r = Math.min(gw * 0.4, 110);
      for (let g = 0; g < groups; g++) { const cx = 20 + gw * g + gw / 2; c.fillStyle = "#f3e6cf"; c.strokeStyle = P.wood; c.lineWidth = 3; c.beginPath(); c.ellipse(cx, 200, r, r * 0.8, 0, 0, Math.PI * 2); c.fill(); c.stroke(); }
      const ir = Math.max(5, Math.min(14, r / (Math.sqrt(each + 1) + 1.4)));
      for (let i = 0; i < total; i++) {
        const k = prog(t, 0.4 + i * 0.12, 0.25), g = i % groups, n = Math.floor(i / groups), leftover = n >= each;
        const ring = Math.max(1, Math.ceil(Math.sqrt(each))), cx = 20 + gw * g + gw / 2;
        const tx = leftover ? 400 + (g - (rem - 1) / 2) * 34 : cx + ((n % ring) - (ring - 1) / 2) * ir * 2.3;
        const ty = leftover ? 380 : 200 + (Math.floor(n / ring) - (Math.ceil(each / ring) - 1) / 2) * ir * 2.3;
        if (k > 0) dot(c, 400 + (tx - 400) * k, 30 + (ty - 30) * k, ir, leftover ? P.rose : P.brick);
      }
      const k = prog(t, dur - 0.7, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, `${total} ÷ ${groups} = ${each}${rem ? ` R${rem}` : ""}`, 400, 425, { size: 32, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function vCompareNums(a: number, b: number): Visual {
  const [lo, hi, ticks] = niceRange(Math.min(a, b), Math.max(a, b)), dur = 1.8, sym = a < b ? "<" : a > b ? ">" : "=";
  return {
    kind: "compare", duration: dur, caption: `${a} ${sym} ${b}: on a number line the smaller number is farther left.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const X = numberLine(c, lo, hi, 300, ticks, ticks > 12 ? 2 : 1);
      [a, b].forEach((v, i) => { const k = prog(t, 0.2 + i * 0.5, 0.35); if (k > 0) { dot(c, X(v), 300, 11 * k, i ? P.green : P.brick); text(c, String(v), X(v), 250, { size: 30, bold: true, color: i ? P.green : P.brick }); } });
      const k = prog(t, 1.2, 0.4);
      if (k > 0) { c.globalAlpha = k; text(c, `${a}  ${sym}  ${b}`, 400, 120, { size: 56, bold: true }); c.globalAlpha = 1; }
    }),
  };
}
function vBars(data: [string, number][]): Visual {
  const max = Math.max(...data.map((d) => d[1]), 1), dur = 0.4 + data.length * 0.4 + 0.4;
  const colors = [P.brick, P.green, P.sky, P.amber, P.plum, P.rose];
  return {
    kind: "bars", duration: dur, caption: data.map(([k, v]) => `${k} ${v}`).join(", ") + ".",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const bw = Math.min(110, 600 / data.length), x0 = 400 - (data.length * (bw + 20)) / 2, base = 380, top = 60;
      c.strokeStyle = P.ink; c.lineWidth = 2; c.beginPath(); c.moveTo(x0 - 20, top); c.lineTo(x0 - 20, base); c.lineTo(x0 + data.length * (bw + 20), base); c.stroke();
      for (let v = 0; v <= max; v += Math.max(1, Math.ceil(max / 10))) { const y = base - (v / max) * (base - top); text(c, String(v), x0 - 36, y, { size: 14, color: P.gray }); c.strokeStyle = P.line; c.lineWidth = 1; c.beginPath(); c.moveTo(x0 - 20, y); c.lineTo(x0 + data.length * (bw + 20), y); c.stroke(); }
      data.forEach(([label, v], i) => {
        const k = prog(t, 0.3 + i * 0.4, 0.4), hgt = (v / max) * (base - top) * k, x = x0 + i * (bw + 20);
        c.fillStyle = colors[i % colors.length]; c.fillRect(x, base - hgt, bw, hgt);
        text(c, label, x + bw / 2, base + 22, { size: 18, bold: true, max: bw + 16 });
        if (k >= 1) text(c, String(v), x + bw / 2, base - hgt - 16, { size: 20, bold: true });
      });
    }),
  };
}
function vRound(n: number, lo: number, hi: number): Visual {
  const mid = (lo + hi) / 2, to = n >= mid ? hi : lo, dur = 2.2;
  return {
    kind: "round", duration: dur, caption: `${n} is between ${lo} and ${hi}. It is closer to ${to}, so it rounds to ${to}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const X = numberLine(c, lo, hi, 300, 10, 5);
      c.setLineDash([6, 6]); c.strokeStyle = P.gray; c.lineWidth = 2; c.beginPath(); c.moveTo(X(mid), 220); c.lineTo(X(mid), 320); c.stroke(); c.setLineDash([]);
      text(c, `halfway ${mid}`, X(mid), 205, { size: 16, color: P.gray });
      dot(c, X(n), 300, 11, P.brick); text(c, String(n), X(n), 345, { size: 24, bold: true, color: P.brick });
      hop(c, X(n), X(to), 300, prog(t, 0.5, 1), P.green);
      const k = prog(t, 1.6, 0.4);
      if (k > 0) { c.globalAlpha = k; text(c, `${n} rounds to ${to}`, 400, 110, { size: 44, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}

/* ---------------- reading and language visuals ---------------- */
function tiles(c: C, letters: string[], x: number, y: number, size: number, color: string) {
  letters.forEach((l, i) => { round(c, x + i * (size + 6), y, size, size, 8, color, P.ink, 2); text(c, l, x + i * (size + 6) + size / 2, y + size / 2 + 2, { size: size * 0.6, bold: true }); });
  return letters.length * (size + 6) - 6;
}
function vWordBuild(a: string, b: string, word: string): Visual {
  const dur = 2.6;
  return {
    kind: "word-build", duration: dur, caption: `${a} + ${b} = ${word}. Say each part, then blend them fast: ${word}!`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const size = 74, gapIn = prog(t, 0.6, 1.1), wa = a.length * (size + 6), wb = b.length * (size + 6);
      const total = wa + wb + 60 * (1 - gapIn), x = 400 - total / 2;
      tiles(c, a.split(""), x, 140, size, "#f3dfb8");
      if (!/^[+]$/.test(b)) tiles(c, b.split(""), x + wa + 60 * (1 - gapIn), 140, size, "#cfe3c6");
      if (gapIn < 0.9) text(c, "+", x + wa + 24, 140 + size / 2, { size: 40, bold: true, color: P.gray });
      const k = prog(t, 1.9, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, word, 400, 330, { size: 70, bold: true, color: P.brick }); c.globalAlpha = 1; }
    }),
  };
}
function vSoundBoxes(parts: string[], word: string, label: "sounds" | "syllables"): Visual {
  const dur = 0.5 + parts.length * 0.6 + 0.8;
  return {
    kind: "sound-boxes", duration: dur, caption: `${word}: ${parts.join(" - ")}. ${parts.length} ${label}${label === "syllables" ? " (clap them!)" : ""}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const bw = Math.min(160, 700 / parts.length), x0 = 400 - (bw * parts.length) / 2;
      parts.forEach((p, i) => {
        const on = t >= 0.4 + i * 0.6 && t < 0.4 + (i + 1) * 0.6;
        round(c, x0 + i * bw + 4, 120, bw - 8, 110, 10, on ? P.amber : "#fff", P.ink, 3);
        if (t >= 0.4 + i * 0.6) text(c, p, x0 + i * bw + bw / 2, 175, { size: Math.min(56, bw * 0.5), bold: true });
        const k = prog(t, 0.4 + i * 0.6, 0.25);
        if (k > 0 && k < 1 && label === "syllables") text(c, "👏", x0 + i * bw + bw / 2, 80, { size: 40 });
        dot(c, x0 + i * bw + bw / 2, 262, 9, t >= 0.4 + i * 0.6 ? P.brick : "#ddd");
      });
      const k = prog(t, dur - 0.7, 0.5);
      if (k > 0) { c.globalAlpha = k; text(c, word, 400, 350, { size: 60, bold: true, color: P.green }); c.globalAlpha = 1; }
    }),
  };
}
function vRhyme(a: string, b: string, rhymes: boolean): Visual {
  const tail = (s: string) => { const m = s.toLowerCase().match(/[aeiouy][^aeiouy]*$/); return m ? m[0] : s.slice(-2); };
  const ta = tail(a), tb = tail(b), dur = 2.2;
  return {
    kind: "rhyme", duration: dur, caption: rhymes ? `${a} and ${b} rhyme: they both end with -${ta}.` : `${a} and ${b} do not rhyme: their endings sound different.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      [a, b].forEach((wd, i) => {
        const y = 130 + i * 130, k = prog(t, 0.2 + i * 0.5, 0.4), tl = i ? tb : ta, head = wd.slice(0, wd.length - tl.length);
        if (k <= 0) return;
        c.globalAlpha = k;
        c.font = "700 72px system-ui,sans-serif";
        const wh = c.measureText(head).width, wt = c.measureText(wd.slice(head.length)).width, x = 400 - (wh + wt) / 2;
        text(c, head, x, y, { size: 72, bold: true, align: "left" });
        const hl = prog(t, 1.2, 0.4);
        if (hl > 0) round(c, x + wh - 4, y - 44, wt + 8, 88, 12, rhymes ? "#cfe3c6" : "#fbe0e0");
        text(c, wd.slice(head.length), x + wh, y, { size: 72, bold: true, align: "left", color: rhymes ? P.green : P.rose });
        c.globalAlpha = 1;
      });
      const k = prog(t, 1.6, 0.4);
      if (k > 0) { c.globalAlpha = k; text(c, rhymes ? "Rhyme! ✓" : "No rhyme ✗", 400, 400, { size: 36, bold: true, color: rhymes ? P.green : P.rose }); c.globalAlpha = 1; }
    }),
  };
}
const CARD_LABELS = ["Fact", "Opinion", "Claim", "Reason", "Evidence", "Counterclaim", "Topic", "Theme", "Central idea", "Main idea", "Detail", "Trait", "Retell", "Summary",
  "Weak", "Strong", "Broad", "Narrower", "Too narrow", "Too broad", "Question", "Sources", "Know", "Want to know", "Choppy", "Fluent", "Lesson", "Big", "Cause", "Effect", "Problem", "Solution",
  "Before", "After", "Mixed", "Story detail", "Inquiry question", "Not an argument", "Rule", "Long ago", "Today", "Need", "Want", "Good", "Service", "Producer", "Consumer", "Primary", "Secondary"];
const LABEL_RE = new RegExp(`(?:^|[.;!?]\\s+|\\(\\s*)(${CARD_LABELS.map((l) => l.replace(/ /g, "\\s")).join("|")}):\\s*`, "gi");
function labeledParts(s: string): { label: string; body: string }[] {
  const out: { label: string; body: string; at: number; end: number }[] = [];
  let m: RegExpExecArray | null;
  LABEL_RE.lastIndex = 0;
  while ((m = LABEL_RE.exec(s))) out.push({ label: m[1], body: "", at: m.index + m[0].length, end: 0 });
  out.forEach((p, i) => { p.end = i + 1 < out.length ? out[i + 1].at - out[i + 1].label.length - 2 : s.length; p.body = s.slice(p.at, p.end).replace(/^['"‘“]|[.;,\s]+$/g, "").trim(); });
  return out.filter((p) => p.body.length > 1).map(({ label, body }) => ({ label: label[0].toUpperCase() + label.slice(1), body }));
}
function vCards(parts: { label: string; body: string }[], caption: string): Visual {
  const colors = [P.amber, P.sky, P.leaf, P.rose, P.plum], dur = 0.4 + parts.length * 0.7 + 0.3;
  return {
    kind: "labeled-cards", duration: dur, caption,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const n = parts.length, ch = Math.min(130, (400 - (n - 1) * 14) / n);
      parts.forEach((p, i) => {
        const k = prog(t, 0.3 + i * 0.7, 0.45), y = 25 + i * (ch + 14);
        if (k <= 0) return;
        c.globalAlpha = k;
        const x = 40 + (1 - k) * 60;
        round(c, x, y, 720, ch, 14, "#fff", colors[i % colors.length], 4);
        round(c, x, y, 170, ch, 14, colors[i % colors.length]);
        text(c, p.label, x + 85, y + ch / 2, { size: 24, bold: true, color: "#fff", max: 160 });
        const ls = wrap(c, p.body, 510, 20).slice(0, Math.floor(ch / 26));
        ls.forEach((l, j) => text(c, l, x + 190, y + ch / 2 - ((ls.length - 1) * 26) / 2 + j * 26, { size: 20, align: "left" }));
        c.globalAlpha = 1;
      });
    }),
  };
}

/* ---------------- science and social studies diagrams ---------------- */
const CYCLES: { re: RegExp; title: string; steps: string[] }[] = [
  { re: /water cycle|(evaporat|condens|precipitat).*(cloud|rain|ocean|lake|puddle|sky)|(cloud|rain|ocean|lake|puddle|sky).*(evaporat|condens|precipitat)/i, title: "The water cycle", steps: ["evaporation: the sun warms water into vapor", "condensation: vapor cools into clouds", "precipitation: rain or snow falls", "collection: water gathers in oceans, lakes and rivers"] },
  { re: /(butterfl|caterpillar|chrysalis|monarch).*(life cycle|egg|larva|pupa|hatch|grows?|turns? into)|(life cycle|egg|larva|pupa|hatch).*(butterfl|caterpillar|chrysalis)/i, title: "Life cycle of a butterfly", steps: ["egg", "caterpillar (larva)", "chrysalis (pupa)", "adult butterfly"] },
  { re: /tadpole|(frog).*(life cycle|egg|hatch|grows?|turns? into)|(life cycle|egg|hatch).*frog/i, title: "Life cycle of a frog", steps: ["egg", "tadpole", "froglet", "adult frog"] },
  { re: /\b(chicks?|hens?|chickens?)\b.*(life cycle|egg|hatch|grows?)|(life cycle|egg|hatch).*\b(chicks?|hens?|chickens?)\b/i, title: "Life cycle of a chicken", steps: ["egg", "chick", "young chicken", "adult hen or rooster"] },
  { re: /seed.*(sprout|grow|plant)|sprout|seedling|life cycle of a plant|germinat/i, title: "Life cycle of a plant", steps: ["seed", "sprout", "young plant", "adult plant with flowers and new seeds"] },
  { re: /rock cycle|igneous|sedimentary|metamorphic/i, title: "The rock cycle", steps: ["igneous rock forms from cooled magma", "weathering breaks rock into sediment", "sediment presses into sedimentary rock", "heat and pressure make metamorphic rock", "melting makes magma again"] },
  { re: /moon phase|new moon|full moon|crescent|quarter moon/i, title: "Phases of the moon", steps: ["new moon", "first quarter", "full moon", "third quarter"] },
  { re: /\bseasons\b|four seasons|season (cycle|changes)/i, title: "The seasons", steps: ["spring", "summer", "fall", "winter"] },
  { re: /day and night|sunrise|sunset|earth (spins|rotates)/i, title: "Day and night", steps: ["sunrise: our side turns toward the sun", "day: our side faces the sun", "sunset: our side turns away", "night: our side faces away from the sun"] },
  { re: /carbon cycle|photosynthes.*respirat|respirat.*photosynthes/i, title: "Carbon moves around", steps: ["plants take in carbon dioxide", "animals eat plants", "living things breathe out carbon dioxide", "decomposers return carbon to soil and air"] },
];
function vCycle(title: string, steps: string[]): Visual {
  const n = steps.length, dur = 0.4 + n * 0.8 + 0.4;
  return {
    kind: "cycle", duration: dur, caption: `${title}: ${steps.map((s) => s.split(":")[0]).join(", then ")}, and around again.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cx = 400, cy = 235, R = 150;
      text(c, title, cx, cy, { size: 24, bold: true, color: P.green, max: 200 });
      steps.forEach((s, i) => {
        const a = -Math.PI / 2 + (i * 2 * Math.PI) / n, x = cx + Math.cos(a) * R * 1.55, y = cy + Math.sin(a) * R;
        const k = prog(t, 0.3 + i * 0.8, 0.4);
        if (k > 0) {
          c.globalAlpha = k;
          round(c, x - 120, y - 36, 240, 72, 14, ["#f3dfb8", "#cfe3c6", "#d6e7f5", "#f6d6d9", "#e6dcef"][i % 5], P.wood, 2);
          const [head, rest] = s.split(":");
          text(c, head, x, rest ? y - 12 : y, { size: 19, bold: true, max: 228 });
          if (rest) text(c, rest.trim(), x, y + 14, { size: 13, max: 228 });
          c.globalAlpha = 1;
        }
        const ka = prog(t, 0.3 + i * 0.8 + 0.4, 0.35);
        if (ka > 0) {
          const a2 = -Math.PI / 2 + ((i + 1) * 2 * Math.PI) / n, mid = (a + a2) / 2;
          c.strokeStyle = P.brick; c.lineWidth = 4; c.beginPath();
          for (let j = 0; j <= 20 * ka; j++) { const q = a + 0.32 + (a2 - a - 0.64) * (j / 20); const px = cx + Math.cos(q) * R * 1.05, py = cy + Math.sin(q) * R * 0.68; j === 0 ? c.moveTo(px, py) : c.lineTo(px, py); }
          c.stroke();
          if (ka >= 1) { const q = a2 - 0.32, px = cx + Math.cos(q) * R * 1.05, py = cy + Math.sin(q) * R * 0.68, dir = q + Math.PI / 2; c.fillStyle = P.brick; c.beginPath(); c.moveTo(px + Math.cos(dir) * 10, py + Math.sin(dir) * 7); c.lineTo(px - Math.cos(dir - 0.6) * 12, py - Math.sin(dir - 0.6) * 9); c.lineTo(px - Math.cos(dir + 0.6) * 12, py - Math.sin(dir + 0.6) * 9); c.closePath(); c.fill(); }
          void mid;
        }
      });
    }),
  };
}
function vChain(items: string[], caption: string): Visual {
  const n = items.length, dur = 0.4 + n * 0.6 + 0.3;
  return {
    kind: "chain", duration: dur, caption,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const bw = Math.min(190, (760 - (n - 1) * 40) / n), x0 = 400 - (n * bw + (n - 1) * 40) / 2;
      items.forEach((it, i) => {
        const k = prog(t, 0.3 + i * 0.6, 0.4), x = x0 + i * (bw + 40);
        if (k <= 0) return;
        c.globalAlpha = k;
        round(c, x, 170, bw, 110, 14, ["#f3dfb8", "#cfe3c6", "#d6e7f5", "#f6d6d9", "#e6dcef"][i % 5], P.wood);
        const ls = wrap(c, it, bw - 16, 18).slice(0, 4);
        ls.forEach((l, j) => text(c, l, x + bw / 2, 225 - ((ls.length - 1) * 22) / 2 + j * 22, { size: 18, bold: j === 0 }));
        c.globalAlpha = 1;
        if (i > 0) arrow(c, x - 36, 225, x - 6, 225, P.brick, 4, prog(t, 0.3 + i * 0.6 - 0.2, 0.25));
      });
    }),
  };
}
function vPlant(): Visual {
  const parts: [string, string, number, number, number, number][] = [["flower", "makes seeds", 400, 95, 560, 80], ["leaves", "make food from sunlight", 445, 190, 590, 190], ["stem", "holds the plant up, carries water", 400, 260, 210, 250], ["roots", "drink water, hold the soil", 400, 375, 590, 380]];
  const dur = 0.6 + parts.length * 0.6;
  return {
    kind: "plant", duration: dur, caption: "Plant parts: roots, stem, leaves and flower, and the job each one does.",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const g = prog(t, 0, 0.6);
      c.fillStyle = "#8a5a34"; c.fillRect(150, 330, 500, 100);
      c.strokeStyle = "#c9a67a"; c.lineWidth = 3;
      for (const dx of [-60, -25, 15, 50]) { c.beginPath(); c.moveTo(400, 330); c.quadraticCurveTo(400 + dx * 0.6, 370, 400 + dx, 410 * g + 330 * (1 - g)); c.stroke(); }
      c.strokeStyle = P.leaf; c.lineWidth = 10; c.beginPath(); c.moveTo(400, 330); c.lineTo(400, 330 - 210 * g); c.stroke();
      if (g >= 1) {
        c.fillStyle = P.leaf; c.beginPath(); c.ellipse(450, 200, 55, 22, -0.4, 0, Math.PI * 2); c.fill(); c.beginPath(); c.ellipse(350, 240, 50, 20, 0.4, 0, Math.PI * 2); c.fill();
        drawIcon(c, "flower", 400, 100, 44, P.amber);
      }
      parts.forEach(([name, job, px, py, lx, ly], i) => {
        const k = prog(t, 0.6 + i * 0.6, 0.4);
        if (k <= 0) return;
        c.globalAlpha = k; c.strokeStyle = P.gray; c.lineWidth = 2; c.beginPath(); c.moveTo(px, py); c.lineTo(lx, ly); c.stroke();
        text(c, name, lx + (lx < 400 ? -10 : 10), ly - 12, { size: 22, bold: true, color: P.brick, align: lx < 400 ? "right" : "left" });
        text(c, job, lx + (lx < 400 ? -10 : 10), ly + 14, { size: 15, align: lx < 400 ? "right" : "left" });
        c.globalAlpha = 1;
      });
    }),
  };
}
function vWeather(kinds: string[]): Visual {
  const dur = 0.5 + kinds.length * 0.5 + 0.8;
  return {
    kind: "weather", duration: dur, caption: `Weather words: ${kinds.join(", ")}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const gap = 760 / kinds.length;
      kinds.forEach((k0, i) => {
        const k = prog(t, 0.3 + i * 0.5, 0.4), x = 20 + gap * i + gap / 2, y = 190;
        if (k <= 0) return;
        c.globalAlpha = k;
        const cloud = (cx: number, cy: number, col = "#dfe6ee") => { for (const [dx, dy, r] of [[-35, 8, 30], [0, -10, 40], [38, 8, 30]]) dot(c, cx + dx, cy + dy, r, col); };
        if (k0 === "sunny") { for (let j = 0; j < 12; j++) { const a = (j / 12) * Math.PI * 2 + t * 0.6; c.strokeStyle = P.amber; c.lineWidth = 5; c.beginPath(); c.moveTo(x + Math.cos(a) * 52, y + Math.sin(a) * 52); c.lineTo(x + Math.cos(a) * 72, y + Math.sin(a) * 72); c.stroke(); } dot(c, x, y, 42, "#f7c948"); }
        if (k0 === "cloudy") cloud(x, y);
        if (k0 === "rainy") { cloud(x, y - 20, "#b8c4d2"); for (let j = 0; j < 7; j++) { const yy = y + 20 + ((t * 120 + j * 37) % 70); c.strokeStyle = P.sky; c.lineWidth = 3; c.beginPath(); c.moveTo(x - 45 + j * 15, yy); c.lineTo(x - 49 + j * 15, yy + 12); c.stroke(); } }
        if (k0 === "snowy") { cloud(x, y - 20, "#c9d3de"); for (let j = 0; j < 7; j++) { const yy = y + 20 + ((t * 50 + j * 29) % 70); text(c, "❄", x - 45 + j * 15, yy, { size: 14, color: P.sky }); } }
        if (k0 === "windy") { c.strokeStyle = P.gray; c.lineWidth = 4; for (let j = 0; j < 3; j++) { const off = ((t * 80) % 40) - 20; c.beginPath(); c.moveTo(x - 60 + off, y - 25 + j * 25); c.bezierCurveTo(x - 10 + off, y - 40 + j * 25, x + 20 + off, y - 10 + j * 25, x + 55 + off, y - 25 + j * 25); c.stroke(); } }
        if (k0 === "stormy") { cloud(x, y - 20, "#7d8794"); c.fillStyle = P.amber; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 18, y + 45); c.lineTo(x, y + 40); c.lineTo(x - 10, y + 80); c.lineTo(x + 18, y + 30); c.lineTo(x, y + 34); c.closePath(); c.fill(); }
        text(c, k0, x, 320, { size: 26, bold: true });
        c.globalAlpha = 1;
      });
    }),
  };
}
function vPushPull(kind: "push" | "pull"): Visual {
  const dur = 2.4;
  return {
    kind: "push-pull", duration: dur, caption: kind === "push" ? "A push moves something away from you." : "A pull moves something toward you.",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      c.fillStyle = "#e8dcc4"; c.fillRect(0, 320, 800, 130);
      const k = prog(t, 0.6, 1.4), hand = kind === "push" ? 200 : 600;
      const bx = kind === "push" ? 260 + k * 300 : 470 - k * 230;
      round(c, bx, 230, 120, 90, 10, P.amber, P.wood, 3);
      dot(c, bx + 25, 325, 14, P.ink); dot(c, bx + 95, 325, 14, P.ink);
      text(c, kind === "push" ? "✋" : "🤚", kind === "push" ? bx - 40 : bx + 160, 270, { size: 60 });
      arrow(c, kind === "push" ? bx + 140 : bx - 20, 190, kind === "push" ? bx + 260 : bx - 140, 190, P.brick, 6, prog(t, 0.2, 0.4));
      text(c, kind.toUpperCase(), 400, 80, { size: 44, bold: true, color: P.brick });
      void hand;
    }),
  };
}
function vTimeline(events: { year: number; label: string }[]): Visual {
  const ev = events.slice().sort((a, b) => a.year - b.year), n = ev.length, dur = 0.5 + n * 0.6 + 0.2;
  const lo = ev[0].year, hi = ev[n - 1].year, span = Math.max(1, hi - lo);
  return {
    kind: "timeline", duration: dur, caption: `In order: ${ev.map((e) => `${e.year}`).join(", then ")}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const X = (y: number) => 90 + ((y - lo) / span) * 620;
      c.strokeStyle = P.wood; c.lineWidth = 8; c.beginPath(); c.moveTo(60, 230); c.lineTo(60 + 680 * prog(t, 0, 0.5), 230); c.stroke();
      ev.forEach((e, i) => {
        const k = prog(t, 0.5 + i * 0.6, 0.4), x = n === 1 ? 400 : X(e.year), up = i % 2 === 0;
        if (k <= 0) return;
        c.globalAlpha = k;
        dot(c, x, 230, 12, P.brick);
        c.strokeStyle = P.gray; c.lineWidth = 2; c.beginPath(); c.moveTo(x, 230); c.lineTo(x, up ? 160 : 300); c.stroke();
        text(c, String(e.year), x, up ? 140 : 320, { size: 26, bold: true, color: P.brick });
        const ls = wrap(c, e.label, 200, 15).slice(0, 3);
        ls.forEach((l, j) => text(c, l, x, (up ? 60 : 350) + j * 18 + (up ? (3 - ls.length) * 18 : 0), { size: 15, max: 210 }));
        c.globalAlpha = 1;
      });
    }),
  };
}
function vCompass(): Visual {
  const dur = 2.4, dirs: [string, number][] = [["N", 0], ["E", 90], ["S", 180], ["W", 270]];
  return {
    kind: "compass", duration: dur, caption: "The compass rose: north is up, south is down, east is right, west is left. Never Eat Soggy Waffles!",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cx = 400, cy = 225;
      dot(c, cx, cy, 170, "#f6eedc", P.wood);
      dirs.forEach(([d, deg], i) => {
        const k = prog(t, 0.2 + i * 0.5, 0.4), a = (deg * Math.PI) / 180;
        if (k <= 0) return;
        c.fillStyle = i % 2 ? P.green : P.brick;
        c.beginPath(); c.moveTo(cx + Math.sin(a) * 150 * k, cy - Math.cos(a) * 150 * k); c.lineTo(cx + Math.sin(a + 1.4) * 22, cy - Math.cos(a + 1.4) * 22); c.lineTo(cx + Math.sin(a - 1.4) * 22, cy - Math.cos(a - 1.4) * 22); c.closePath(); c.fill();
        text(c, d, cx + Math.sin(a) * 195, cy - Math.cos(a) * 195, { size: 38, bold: true, color: i % 2 ? P.green : P.brick });
      });
      dot(c, cx, cy, 10, P.ink);
    }),
  };
}
function vBranches(): Visual {
  const b: [string, string, string][] = [["Legislative", "makes the laws", P.brick], ["Executive", "carries out the laws", P.green], ["Judicial", "decides what laws mean", P.sky]];
  const dur = 0.5 + b.length * 0.6 + 0.4;
  return {
    kind: "branches", duration: dur, caption: "Three branches share the power, and each one checks the others.",
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      c.fillStyle = "#efe5d0"; c.beginPath(); c.moveTo(120, 120); c.lineTo(400, 30); c.lineTo(680, 120); c.closePath(); c.fill();
      text(c, "Government", 400, 95, { size: 26, bold: true, color: P.wood });
      b.forEach(([name, job, col], i) => {
        const k = prog(t, 0.4 + i * 0.6, 0.45), x = 160 + i * 240;
        if (k <= 0) return;
        c.fillStyle = col; c.fillRect(x - 55, 135 + (1 - k) * 200, 110, 200 * k);
        text(c, name, x, 370, { size: 22, bold: true, color: col }); text(c, job, x, 400, { size: 16 });
      });
      c.fillStyle = "#d8c9a8"; c.fillRect(110, 335, 580, 14);
    }),
  };
}
function vTwoColumn(kind: VisualKind, left: string, right: string, l: string[], r: string[], caption: string): Visual {
  const dur = 0.4 + (l.length + r.length) * 0.5 + 0.3;
  return {
    kind, duration: dur, caption,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      round(c, 40, 30, 350, 60, 12, P.brick); round(c, 410, 30, 350, 60, 12, P.green);
      text(c, left, 215, 60, { size: 26, bold: true, color: "#fff" }); text(c, right, 585, 60, { size: 26, bold: true, color: "#fff" });
      c.strokeStyle = P.wood; c.lineWidth = 4; c.beginPath(); c.moveTo(400, 100); c.lineTo(400, 430); c.stroke();
      const items = [...l.map((s) => [s, 0] as const), ...r.map((s) => [s, 1] as const)];
      const ix = [0, 0];
      items.forEach(([s, side], i) => {
        const k = prog(t, 0.3 + i * 0.5, 0.4), row = ix[side]++;
        if (k <= 0) return;
        c.globalAlpha = k;
        round(c, (side ? 420 : 50) + (1 - k) * (side ? 40 : -40), 110 + row * 100, 330, 86, 10, "#fff", side ? P.green : P.brick, 2);
        const ls = wrap(c, s, 310, 17).slice(0, 4);
        ls.forEach((ln, j) => text(c, ln, (side ? 585 : 215), 153 + row * 100 - ((ls.length - 1) * 20) / 2 + j * 20, { size: 17 }));
        c.globalAlpha = 1;
      });
    }),
  };
}
/** The lesson's big idea in the middle and its key words around it: works for every lesson. */
export function conceptWeb(lesson: LessonDef): Visual {
  const terms = Object.entries(lesson.glossary ?? {}).slice(0, 6), n = Math.max(1, terms.length), dur = 0.6 + n * 0.5;
  return {
    kind: "concept-web", duration: dur, caption: `${lesson.title}: ${terms.map(([k]) => k).join(", ") || "today's big idea"}.`,
    draw: (ctx, w, h, t) => stage(ctx, w, h, (c) => {
      const cx = 400, cy = 225;
      terms.forEach(([term, def], i) => {
        const a = -Math.PI / 2 + (i * 2 * Math.PI) / n, x = cx + Math.cos(a) * 270, y = cy + Math.sin(a) * 150, k = prog(t, 0.5 + i * 0.5, 0.4);
        if (k <= 0) return;
        c.globalAlpha = k;
        c.strokeStyle = P.wood; c.lineWidth = 3; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + (x - cx) * k, cy + (y - cy) * k); c.stroke();
        round(c, x - 110, y - 34, 220, 68, 12, ["#f3dfb8", "#cfe3c6", "#d6e7f5", "#f6d6d9", "#e6dcef", "#fbeec3"][i % 6], P.wood, 2);
        text(c, term, x, y - 12, { size: 19, bold: true, max: 205 });
        text(c, def, x, y + 13, { size: 13, max: 205 });
        c.globalAlpha = 1;
      });
      const k = prog(t, 0, 0.5);
      round(c, cx - 150, cy - 45, 300, 90, 45, P.green);
      c.globalAlpha = k;
      const ls = wrap(c, lesson.title, 270, 22).slice(0, 2);
      ls.forEach((l, j) => text(c, l, cx, cy - ((ls.length - 1) * 26) / 2 + j * 26, { size: 22, bold: true, color: "#fff" }));
      c.globalAlpha = 1;
    }),
  };
}

/* ---------------- choosing a visual for a line of text ---------------- */
const num = (s: string) => Number(s.replace(/,/g, ""));
const N = "(?<![\\d.,/])(\\d{1,3}(?:,\\d{3})*|\\d+)(?![\\d.,]\\d|/)";

export interface VisualContext { subject?: string; grade?: string; title?: string; glossary?: Record<string, string> }

/** Pick the best picture or animation for one example (or point) of a lesson, or null when none fits. */
export function visualFor(textIn: string, ctx: VisualContext = {}): Visual | null {
  const s = textIn.replace(/×/g, "x").replace(/−/g, "-").replace(/²/g, "^2");
  const lower = s.toLowerCase(), subj = ctx.subject ?? "", g = ctx.grade === "K" ? 0 : Number(ctx.grade ?? 6), around = `${ctx.title ?? ""} ${Object.keys(ctx.glossary ?? {}).join(" ")}`.toLowerCase();
  let m: RegExpMatchArray | null;

  if (subj === "math") {
    if ((m = s.match(/\b(1[0-2]|[1-9]):([0-5]\d)\b/)) && /clock|time|hour|minute|hand|o'clock|elapsed/.test(lower + around)) return vClock(Number(m[1]), Number(m[2]));
    const pts = [...s.matchAll(/(?:\b([A-Z])'?)?\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)/g)].map((x) => ({ x: Number(x[2]), y: Number(x[3]), label: x[1] }))
      .filter((p) => Math.abs(p.x) <= 20 && Math.abs(p.y) <= 20);
    if ((m = s.match(/\by\s*=\s*(-?\d*(?:\.\d+)?)\s*x(?![\^\d])\s*(?:([+-])\s*(\d+(?:\.\d+)?))?/)) && g >= 6) {
      const mm = m[1] === "" ? 1 : m[1] === "-" ? -1 : Number(m[1]), b = m[3] ? Number(m[3]) * (m[2] === "-" ? -1 : 1) : 0;
      if (Number.isFinite(mm) && Math.abs(b) <= 15) return vPlane(pts.slice(0, 4), { m: mm, b });
    }
    if (/\by\s*=\s*x\s*\^\s*2\b/.test(s) && g >= 8) return vPlane(pts.slice(0, 4), "parabola");
    if (pts.length && (g >= 5 || /plane|graph|plot|axis|coordinate|point/.test(lower + around))) return vPlane(pts.slice(0, 8));
    if ((m = s.match(/\b(1[0-2]|[1-9])\s*o'clock/i))) return vClock(Number(m[1]), 0);
    if ((m = s.match(/(?:(\d)\s+hundreds?,?\s+(?:and\s+)?)?(\d{1,2})\s+(?:tens?|rods?)\s+and\s+(\d{1,2})\s+(?:ones?|cubes?|units?)/i)) && Number(m[2]) <= 12 && Number(m[3]) <= 19) return vBaseTen(Number(m[2]), Number(m[3]), Number(m[1] ?? 0));
    if ((m = s.match(/start at (\d{1,4}),?\s*(?:and\s+)?(?:jump|count|hop|go)\s+(forward|back|backward|on|up|down)\s+(\d{1,4})/i))) { const back = /back|down/.test(m[2].toLowerCase()); if (!back || Number(m[1]) >= Number(m[3])) return vJump(Number(m[1]), Number(m[3]), back ? "-" : "+"); }
    if ((m = s.match(/(\d{1,3}0?)\s+(more|less|fewer)\s+than\s+(\d{1,4})/i)) && /^(1|10|100|1000)$/.test(m[1]) && (m[2] === "more" || Number(m[3]) >= Number(m[1]))) return vJump(Number(m[3]), Number(m[1]), m[2] === "more" ? "+" : "-");
    if ((m = s.match(/(?<![\d.,\/])(\d{1,2})(?:\s*÷\s*|\s+\/\s+)(\d)(?![\d.\/])/)) && Number(m[1]) <= 48 && Number(m[2]) >= 2 && Number(m[2]) <= 8 && g <= 5 && !/fraction|numerator|denominator/.test(lower + around)) return vShare(Number(m[1]), Number(m[2]));
    if ((m = s.match(/(?<![\d.])(\d{1,2})\s+([a-z]+),\s*(\d{1,2})\s+(?:[a-z]+\s+){0,2}(?:fly away|flew away|jumped|hopped|ran|went|left|ate|popped|melted|rolled away|swam away|took|gave)/i)) && Number(m[3]) <= Number(m[1]) && Number(m[1]) <= 20) return vTakeAway(Number(m[1]), Number(m[3]));
    if ((m = s.match(/(\d{2,4})\s+(?:rounds?|rounded)\s+to\s+(?:the nearest (?:ten|hundred)\s+)?(?:is\s+)?(\d{2,4})/i))) { const n = Number(m[1]), to = Number(m[2]), step = Math.abs(to - Math.round(n / 100) * 100) < 1 && to % 100 === 0 ? 100 : 10, lo = Math.floor(n / step) * step; if (Number.isInteger(n) && n !== lo) return vRound(n, lo, lo + step); }
    if ((m = s.match(/(\d+)\s+degree/i)) && Number(m[1]) <= 360) return vAngle(Number(m[1]));
    {
      const pairs = [...s.matchAll(/\b([A-Z]?[a-z]{2,12})\s+(\d{1,3})\b(?!\s*(?:x|\+|-|=|\/|°|%|cm|in|ft|mm|m\b))/g)].map((x) => [x[1], Number(x[2])] as [string, number]).filter(([k]) => !/^(is|are|has|have|of|and|at|by|to|than|ends|was|make|makes|about|with|for|the)$/i.test(k));
      if (pairs.length >= 2 && /bar|graph|vote|tally|chart|column|more|fewer|most|least|data/.test(lower + around)) return vBars(pairs.slice(0, 6));
    }
    if ((m = s.match(/(?<![\d.])(\d{1,4})\s+is\s+(?:to the left of|less than|smaller than|to the right of|greater than|more than|bigger than)\s+(\d{1,4})/i)) || (m = s.match(/(?<![\d.])(\d{1,4})\s*[<>]\s*(\d{1,4})(?![\d.])/)))
      return vCompareNums(Number(m[1]), Number(m[2]));
    if ((m = s.match(new RegExp(`${N}\\s+([a-z]+)\\s+(?:with|of|that hold|that each hold|hold|holds|each hold|each have|each has|have|has)\\s+${N}\\s+([a-z]+)`, "i")))) {
      const gr = num(m[1]), each = num(m[3]);
      if (gr >= 2 && gr <= 10 && each >= 1 && each <= 12 && !/inch|feet|foot|mile|meter|hour|minute|dollar|cent|percent|degree/.test(m[2] + m[4])) return vGroups(gr, each, m[2], m[4]);
    }
    if ((m = s.match(new RegExp(`${N}\\s*(?:x|by)\\s*${N}`))) && /area|perimeter|square unit|sq |rectangle|garden|room|grid|floor/.test(lower + around) && num(m[1]) <= 16 && num(m[2]) <= 12)
      return vArea(num(m[1]), num(m[2]), /perimeter|around|fence|border/.test(lower + around));
    if ((m = s.match(new RegExp(`${N}\\s*x\\s*${N}`))) && g <= 5 && num(m[1]) <= 10 && num(m[2]) <= 12 && num(m[1]) >= 1) return vArray(num(m[1]), num(m[2]));
    const fr = [...s.matchAll(/(?<![\d.\/])(\d{1,2})\/(\d{1,2})(?![\d\/])/g)].map((x) => [Number(x[1]), Number(x[2])] as [number, number]).filter(([n, d]) => d >= 2 && d <= 12 && n <= d * 3);
    const uniq = fr.filter((f, i) => fr.findIndex((q) => q[0] === f[0] && q[1] === f[1]) === i);
    if (uniq.length >= 2 && g <= 8) return vFractionCompare(uniq.slice(0, 3).map(([n, d]) => [Math.min(n, d), d]));
    if (uniq.length === 1 && g <= 8) return vFraction(uniq[0][0], uniq[0][1], /number line|jump|point/.test(lower));
    if ((m = s.match(new RegExp(`${N}\\s*%`))) && num(m[1]) <= 100 && /percent|%/.test(lower)) return vPercent(num(m[1]));
    if ((m = s.match(new RegExp(`${N}\\s+([a-z]+(?:\\s[a-z]+)?)\\s+(?:to|for every)\\s+${N}\\s+([a-z]+)`, "i"))) && /ratio|for every|to \d/.test(lower + around) && num(m[1]) <= 12 && num(m[3]) <= 12)
      return vTape(num(m[1]), num(m[3]), m[2], m[4]);
    if ((m = s.match(/\b(\d{1,3})\s*°/)) && /angle|degree|°|protractor|right|acute|obtuse/.test(lower + around) && Number(m[1]) <= 360) return vAngle(Number(m[1]));
    if ((m = s.match(new RegExp(`${N}\\s*\\+\\s*${N}`)))) {
      const a = num(m[1]), b = num(m[2]);
      if (a + b <= 20 && g <= 3) return vCounters(a, b);
      if (a + b <= 1000 && Number.isInteger(a) && Number.isInteger(b)) return vJump(a, b, "+");
    }
    if ((m = s.match(new RegExp(`${N}\\s+-\\s+${N}|${N}-${N}(?=\\s*=)`)))) {
      const a = num(m[1] ?? m[3]), b = num(m[2] ?? m[4]);
      if (a >= b && a <= 20 && g <= 3) return vTakeAway(a, b);
      if (a >= b && a <= 1000) return vJump(a, b, "-");
    }
    if ((m = s.match(/(?<![\d.])(\d{1,4}),\s*(\d{1,4}),\s*(\d{1,4})(?:,\s*(\d{1,4}))?(?:,\s*(\d{1,4}))?/))) {
      const ns = m.slice(1).filter(Boolean).map(Number), step = ns[1] - ns[0];
      if (step !== 0 && ns.every((v, i) => i === 0 || v - ns[i - 1] === step) && Math.abs(step) <= 100) return vHops(ns);
    }
    if ((m = s.match(/(?<![\d.])(\d{1,3}(?:,\d{3})+|\d{3,7})(?![\d.])/)) && /place|ones|tens|hundreds|thousand|million|digit|expanded|worth/.test(lower)) return vPlaceValue(num(m[1]));
    const coins = [...lower.matchAll(/\b(penny|pennies|nickels?|dimes?|quarters?)\b/g)].map((x) => x[1].replace(/ies$/, "y").replace(/s$/, ""));
    if (coins.length) {
      const counts = [...lower.matchAll(/(\d+)\s+(penny|pennies|nickels?|dimes?|quarters?)/g)];
      const list = counts.length ? counts.flatMap((x) => Array(Math.min(10, Number(x[1]))).fill(x[2].replace(/ies$/, "y").replace(/s$/, ""))) : coins;
      return vCoins(list.slice(0, 10));
    }
    if ((m = s.match(new RegExp(`${N}\\s+([a-z]+)`, "i"))) && g <= 1 && num(m[1]) >= 1 && num(m[1]) <= 20 && iconFor(m[2]) !== "dot") return vCount(num(m[1]), m[2]);
    const shapes = SHAPES.filter((sh) => new RegExp(`\\b${sh}s?\\b`).test(lower));
    if (shapes.length && g <= 6) return vShapes(shapes.slice(0, 4));
    return null;
  }

  if (subj === "ela") {
    if ((m = s.match(/\b([a-z]{1,5})\s*\+\s*([a-z]{1,5})\s*=\s*([a-z]{2,10})\b/i))) return vWordBuild(m[1], m[2], m[3]);
    if ((m = s.match(/\b([a-z]{1,4}(?:-[a-z]{1,5}){1,4})\b\s+(?:reads|says|is|makes)\s+([a-z]{2,12})\b/i))) return vSoundBoxes(m[1].split("-"), m[2], m[1].split("-").some((p) => p.length > 2) ? "syllables" : "sounds");
    if ((m = s.match(/\b([A-Z]?[a-z]{1,6}(?:-[a-z]{1,6}){1,4})\b/)) && /syllable|clap|beat/.test(lower + around)) { const parts = m[1].split("-"); return vSoundBoxes(parts, parts.join("").toLowerCase(), "syllables"); }
    if ((m = s.match(/\b([A-Z]?[a-z]{2,8}) and ([a-z]{2,8}) (don't |do not )?rhyme/i))) return vRhyme(m[1].toLowerCase(), m[2].toLowerCase(), !m[3]);
    const parts = labeledParts(s);
    if (parts.length >= 2) return vCards(parts.slice(0, 4), parts.map((p) => `${p.label}: ${p.body}`).join(" "));
    return null;
  }

  if (subj === "science") {
    for (const cy of CYCLES) if (cy.re.test(lower)) return vCycle(cy.title, cy.steps);
    if (/→|->/.test(s)) { const items = s.split(/\s*(?:→|->)\s*/).map((x) => x.replace(/[.:;]+$/, "").trim()).filter(Boolean).slice(0, 5); if (items.length >= 2) return vChain(items, s); }
    if ((m = s.match(/([A-Za-z' ]+?)'s energy came from (?:a |an |the )?([a-z ]+?), which got it from (?:a |an |the )?([a-z ]+?), which got it from (?:the )?([a-z ]+)/i))) return vChain([m[4], m[3], m[2], m[1]].map((x) => x.trim()), "Energy moves along a food chain, starting with the sun.");
    if (/\broots?\b/.test(lower) && /\bstems?\b/.test(lower) && /\bleaf|leaves\b/.test(lower)) return vPlant();
    const weather = ["sunny", "cloudy", "rainy", "snowy", "windy", "stormy"].filter((x) => lower.includes(x) || (x === "rainy" && /\brain\b/.test(lower)) || (x === "stormy" && /thunderstorm|lightning/.test(lower)));
    if (weather.length && g <= 3) return vWeather(weather.slice(0, 4));
    if (/\bpush(es|ed)?\b/.test(lower) && g <= 3) return vPushPull("push");
    if (/\bpull(s|ed)?\b/.test(lower) && g <= 3) return vPushPull("pull");
    const parts = labeledParts(s);
    if (parts.length >= 2) return vCards(parts.slice(0, 4), s);
    return null;
  }

  if (subj === "history") {
    const years = [...s.matchAll(/\b(1[0-9]{3}|20[0-2][0-9])\b(?!\s*(?:people|miles|feet|acres|soldiers|ships))/g)];
    if (years.length >= 2) {
      const ev = years.map((y, i) => { const from = i === 0 ? 0 : years[i - 1].index! + 4, seg = s.slice(from, y.index!).replace(/^[\s,;.]+|[\s,;]+(in|and|by|of)?\s*$/gi, "").replace(/\b(was|were)\s+(founded|built|signed|born)\s*$/i, "$1 $2"); return { year: Number(y[1]), label: seg.split(/[,;]/).pop()!.trim() || s.slice(0, 40) }; });
      return vTimeline(ev.slice(0, 6));
    }
    if (/\bnorth|south|east|west|compass\b/.test(lower) && /\b(north|south|east|west)\b.*\b(north|south|east|west)\b|compass/.test(lower)) return vCompass();
    if (/legislative|executive|judicial|three branches/.test(lower)) return vBranches();
    if ((m = s.match(/long ago,?\s*([^.]+)\.\s*today,?\s*([^.]+)/i))) return vTwoColumn("then-now", "Long ago", "Today", [m[1]], [m[2]], `Long ago, ${m[1]}. Today, ${m[2]}.`);
    if ((m = s.match(/(.+?) is a need;? (.+?) is a want/i))) return vTwoColumn("t-chart", "Need", "Want", [m[1]], [m[2]], s);
    const parts = labeledParts(s);
    if (parts.length >= 2) return vCards(parts.slice(0, 4), s);
    return null;
  }

  const parts = labeledParts(s);
  return parts.length >= 2 ? vCards(parts.slice(0, 4), s) : null;
}

/** Lesson-wide picture when the examples alone do not make one: a cycle, a sort chart, a timeline or the concept web. */
export function lessonVisual(lesson: LessonDef): Visual {
  const all = [lesson.title, lesson.intro, ...lesson.points, ...lesson.examples].join(" ");
  if (lesson.subject === "science") for (const cy of CYCLES) if (cy.re.test(all)) return vCycle(cy.title, cy.steps);
  const ex = lesson.examples ?? [];
  const sortPairs: [RegExp, RegExp, string, string][] = [
    [/\bnonliving\b|not alive|not living/i, /\bliving\b|alive/i, "Nonliving", "Living"], [/\bwant\b/i, /\bneed\b/i, "Want", "Need"],
    [/\bservice\b/i, /\bgoods?\b/i, "Service", "Good"], [/\bopinion\b/i, /\bfact\b/i, "Opinion", "Fact"], [/\bfiction\b/i, /\bnonfiction\b/i, "Fiction", "Nonfiction"],
  ];
  for (const [reB, reA, nameB, nameA] of sortPairs) {
    const a = ex.filter((e) => reA.test(e) && !reB.test(e)), b = ex.filter((e) => reB.test(e));
    if (a.length && b.length) return vTwoColumn("t-chart", nameA, nameB, a.slice(0, 3), b.slice(0, 3), `Sort it: ${nameA.toLowerCase()} or ${nameB.toLowerCase()}?`);
  }
  if (lesson.subject === "history") {
    const yrs = [...all.matchAll(/\b(1[0-9]{3}|20[0-2][0-9])\b/g)];
    if (new Set(yrs.map((y) => y[1])).size >= 3) {
      const ev = yrs.map((y) => ({ year: Number(y[1]), label: all.slice(Math.max(0, y.index! - 50), y.index!).split(/[.;,]/).pop()!.trim() })).filter((e, i, arr) => arr.findIndex((q) => q.year === e.year) === i);
      return vTimeline(ev.slice(0, 6));
    }
  }
  return conceptWeb(lesson);
}

export interface LessonVisuals {
  /** One visual per example (null where nothing fits). */
  examples: (Visual | null)[];
  /** The lesson-level picture (always present). */
  lesson: Visual;
}

/** Every picture for a lesson: one per example where it fits, plus the lesson-level one. */
export function visualsFor(lesson: LessonDef): LessonVisuals {
  const ctx: VisualContext = { subject: lesson.subject, grade: lesson.grade ?? (lesson.grades ? String(lesson.grades).split(/[-,]/)[0] : undefined), title: lesson.title, glossary: lesson.glossary };
  const examples = (lesson.examples ?? []).map((e) => { try { return visualFor(e, ctx); } catch { return null; } });
  return { examples, lesson: lessonVisual(lesson) };
}

/** Draw a visual into a canvas once (finished frame) — for print, the workbook and thumbnails. */
export function drawStill(canvas: HTMLCanvasElement, v: Visual) {
  const ctx = canvas.getContext("2d");
  if (ctx) v.draw(ctx, canvas.width, canvas.height, v.duration + 1);
}

/**
 * Show a visual in a small animated canvas inside `host` (reading view, textbook). Click replays it.
 * Respects the learner's "reduce motion" setting by showing the finished picture.
 */
export function mountVisual(host: HTMLElement, v: Visual, opts: { width?: number; caption?: boolean } = {}): { canvas: HTMLCanvasElement; replay(): void; stop(): void } {
  const doc = host.ownerDocument, win = doc.defaultView;
  const fig = doc.createElement("figure");
  fig.style.margin = "8px 0";
  const canvas = doc.createElement("canvas");
  const cssW = opts.width ?? 480, dpr = Math.min(2, win?.devicePixelRatio ?? 1);
  canvas.width = cssW * dpr; canvas.height = Math.round((cssW * STAGE_H) / STAGE_W) * dpr;
  canvas.style.width = "100%"; canvas.style.maxWidth = cssW + "px";
  canvas.className = "hs-visual";
  canvas.setAttribute("role", "img");
  canvas.setAttribute("aria-label", v.caption);
  canvas.title = "Tap to play again";
  fig.appendChild(canvas);
  if (opts.caption !== false) { const cap = doc.createElement("figcaption"); cap.className = "hs-tip"; cap.textContent = v.caption; fig.appendChild(cap); }
  host.appendChild(fig);
  const reduce = !!win?.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  let raf = 0, t0 = 0;
  const frame = (now: number) => {
    const t = (now - t0) / 1000, ctx = canvas.getContext("2d");
    if (ctx) v.draw(ctx, canvas.width, canvas.height, t);
    if (t < v.duration + 0.2 || v.kind === "weather") raf = requestAnimationFrame(frame);
  };
  const replay = () => { cancelAnimationFrame(raf); if (reduce) { drawStill(canvas, v); return; } t0 = performance.now(); raf = requestAnimationFrame(frame); };
  canvas.onclick = replay;
  // start when scrolled into view
  const IO = win && "IntersectionObserver" in win ? (win as any).IntersectionObserver : null;
  if (IO) { const io = new IO((es: any[]) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); replay(); } }); io.observe(canvas); drawStill(canvas, { ...v, draw: (c, w, h) => v.draw(c, w, h, 0) }); }
  else replay();
  return { canvas, replay, stop: () => cancelAnimationFrame(raf) };
}
