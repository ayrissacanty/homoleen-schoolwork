// homoleen-ink.ts
// A writing surface for the workbook, textbook and group boards: pen, highlighter and eraser with finger,
// stylus (pressure) or mouse. Strokes are kept as numbers scaled 0-1000 across the box, so a page drawn on a
// phone still lines up on a big screen. Saving is up to the caller (onChange gives the strokes).

export type InkTool = "pen" | "marker" | "eraser";
export interface InkStroke {
  /** tool: p = pen, m = marker (see-through), e = eraser */
  k: "p" | "m" | "e";
  /** color */
  c: string;
  /** width in 1/1000 of the box width */
  w: number;
  /** x, y, pressure (0-100) triples; x and y are 0-1000 of the box width */
  p: number[];
}

/** Pads in the order they were last drawn on, so one Undo button can serve a whole page. */
const DRAWN: InkPad[] = [];

export const INK_COLORS = ["#1d3d8f", "#2b2622", "#9c4a2f", "#2f5d3a", "#c8646b", "#7a5a8c", "#e0a43a"];

export interface InkPad {
  el: HTMLDivElement;
  canvas: HTMLCanvasElement;
  strokes: InkStroke[];
  tool: InkTool;
  color: string;
  size: number;
  setTool(t: InkTool): void;
  setColor(c: string): void;
  setSize(px: number): void;
  undo(): void;
  clear(): void;
  /** Turn drawing on or off (off lets clicks and text selection through). */
  setEnabled(on: boolean): void;
  redraw(): void;
  destroy(): void;
}

export interface InkOptions {
  /** CSS height of the box, e.g. "180px". Ignored when overlay is true. */
  height?: string;
  /** Paper look behind the ink. */
  paper?: "plain" | "lined" | "grid";
  strokes?: InkStroke[];
  /** Lay the pad over an element (for marking up text) instead of making its own box. */
  overlay?: boolean;
  onChange?: (strokes: InkStroke[]) => void;
  label?: string;
}

/** Draw saved strokes onto any 2D context of the given size (used by the pad, printing and the projector). */
export function paintStrokes(ctx: CanvasRenderingContext2D, strokes: InkStroke[], w: number, h: number) {
  ctx.clearRect(0, 0, w, h);
  const s = w / 1000;
  for (const st of strokes) {
    ctx.save();
    ctx.globalCompositeOperation = st.k === "e" ? "destination-out" : "source-over";
    ctx.globalAlpha = st.k === "m" ? 0.35 : 1;
    ctx.strokeStyle = st.c;
    ctx.fillStyle = st.c;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    const pts = st.p;
    if (pts.length === 3) {
      ctx.beginPath();
      ctx.arc(pts[0] * s, pts[1] * s, (st.w * s) / 2, 0, Math.PI * 2);
      ctx.fill();
    } else if (st.k === "m") {
      ctx.lineWidth = st.w * s;
      ctx.beginPath();
      for (let i = 0; i < pts.length; i += 3) i === 0 ? ctx.moveTo(pts[i] * s, pts[i + 1] * s) : ctx.lineTo(pts[i] * s, pts[i + 1] * s);
      ctx.stroke();
    } else {
      for (let i = 3; i < pts.length; i += 3) {
        const pr = (pts[i + 2] || 50) / 100;
        ctx.lineWidth = Math.max(0.6, st.w * s * (0.55 + pr * 0.9));
        ctx.beginPath();
        ctx.moveTo(pts[i - 3] * s, pts[i - 2] * s);
        ctx.lineTo(pts[i] * s, pts[i + 1] * s);
        ctx.stroke();
      }
    }
    ctx.restore();
  }
  void h;
}

/** Make an ink pad inside `host`. */
export function createInkPad(host: HTMLElement, opts: InkOptions = {}): InkPad {
  const doc = host.ownerDocument;
  const el = doc.createElement("div");
  el.className = `hs-ink ${opts.paper && opts.paper !== "plain" ? opts.paper : ""}`.trim();
  if (opts.overlay) {
    Object.assign(el.style, { position: "absolute", inset: "0", border: "none", background: "transparent", pointerEvents: "none" });
  } else el.style.height = opts.height ?? "180px";
  const canvas = doc.createElement("canvas");
  canvas.setAttribute("aria-label", opts.label ?? "Writing space: draw or write with your finger, pen or mouse");
  canvas.setAttribute("role", "img");
  el.appendChild(canvas);
  host.appendChild(el);

  const pad: InkPad = {
    el, canvas, strokes: (opts.strokes ?? []).slice(), tool: "pen", color: INK_COLORS[0], size: 5,
    setTool(t) { pad.tool = t; },
    setColor(c) { pad.color = c; if (pad.tool === "eraser") pad.tool = "pen"; },
    setSize(px) { pad.size = px; },
    undo() { pad.strokes.pop(); pad.redraw(); opts.onChange?.(pad.strokes); },
    clear() { pad.strokes = []; pad.redraw(); opts.onChange?.(pad.strokes); },
    setEnabled(on) { el.style.pointerEvents = on ? "auto" : opts.overlay ? "none" : "auto"; canvas.style.cursor = on ? "crosshair" : "default"; enabled = on; },
    redraw,
    destroy() { ro?.disconnect(); el.remove(); },
  };
  let enabled = !opts.overlay;
  let cur: InkStroke | null = null;

  function size() {
    const r = el.getBoundingClientRect();
    const dpr = Math.min(2, (doc.defaultView?.devicePixelRatio ?? 1));
    const w = Math.max(1, Math.round(r.width * dpr)), h = Math.max(1, Math.round(r.height * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  }
  function redraw() {
    size();
    const ctx = canvas.getContext("2d");
    if (ctx) paintStrokes(ctx, cur ? [...pad.strokes, cur] : pad.strokes, canvas.width, canvas.height);
  }
  const at = (e: PointerEvent): [number, number, number] => {
    const r = canvas.getBoundingClientRect();
    const k = 1000 / Math.max(1, r.width);
    const pr = e.pointerType === "pen" && e.pressure > 0 ? e.pressure : 0.5;
    return [Math.round((e.clientX - r.left) * k), Math.round((e.clientY - r.top) * k), Math.round(pr * 100)];
  };
  canvas.addEventListener("pointerdown", (e) => {
    if (!enabled || (e.pointerType === "mouse" && e.button !== 0)) return;
    canvas.setPointerCapture(e.pointerId);
    e.preventDefault();
    const k = pad.tool === "eraser" ? "e" : pad.tool === "marker" ? "m" : "p";
    const w = k === "e" ? pad.size * 5 : k === "m" ? pad.size * 4 : pad.size;
    cur = { k, c: pad.color, w, p: at(e) };
    redraw();
  });
  canvas.addEventListener("pointermove", (e) => {
    if (!cur) return;
    e.preventDefault();
    const [x, y, pr] = at(e);
    const n = cur.p.length;
    if (Math.abs(x - cur.p[n - 3]) + Math.abs(y - cur.p[n - 2]) < 2) return;
    cur.p.push(x, y, pr);
    redraw();
  });
  const end = () => {
    if (!cur) return;
    pad.strokes.push(cur);
    DRAWN.push(pad);
    if (DRAWN.length > 400) DRAWN.splice(0, 100);
    cur = null;
    redraw();
    opts.onChange?.(pad.strokes);
  };
  canvas.addEventListener("pointerup", end);
  canvas.addEventListener("pointercancel", end);
  const RO = doc.defaultView && "ResizeObserver" in doc.defaultView ? (doc.defaultView as any).ResizeObserver : null;
  const ro = RO ? new RO(() => redraw()) : null;
  ro?.observe(el);
  requestAnimationFrame(redraw);
  if (opts.overlay) pad.setEnabled(false);
  return pad;
}

/** A small toolbar (pen, marker, eraser, colors, undo, clear) for one or more pads. */
export function inkToolbar(host: HTMLElement, pads: () => InkPad[], opts: { compact?: boolean } = {}): HTMLDivElement {
  const doc = host.ownerDocument;
  const bar = doc.createElement("div");
  bar.className = "hs-bar";
  const tools: [InkTool, string][] = [["pen", "✏️ Pen"], ["marker", "🖍️ Marker"], ["eraser", "🧽 Eraser"]];
  let tool: InkTool = "pen", color = INK_COLORS[0];
  const apply = () => pads().forEach((p) => { if (tool !== "eraser") p.setColor(color); p.setTool(tool); });
  for (const [t, label] of tools) {
    const b = doc.createElement("button");
    b.className = "hs-btn";
    b.textContent = label;
    b.setAttribute("aria-pressed", String(t === tool));
    b.onclick = () => { tool = t; bar.querySelectorAll("[data-tool]").forEach((x) => x.setAttribute("aria-pressed", String(x === b))); apply(); };
    b.dataset.tool = t;
    bar.appendChild(b);
  }
  for (const c of opts.compact ? INK_COLORS.slice(0, 4) : INK_COLORS) {
    const s = doc.createElement("button");
    s.className = "hs-swatch" + (c === color ? " on" : "");
    s.style.background = c;
    s.title = "Ink color";
    s.setAttribute("aria-label", `Ink color ${c}`);
    s.onclick = () => { color = c; if (tool === "eraser") tool = "pen"; bar.querySelectorAll(".hs-swatch").forEach((x) => x.classList.toggle("on", x === s)); bar.querySelectorAll("[data-tool]").forEach((x) => x.setAttribute("aria-pressed", String((x as HTMLElement).dataset.tool === tool))); apply(); };
    bar.appendChild(s);
  }
  const undo = doc.createElement("button");
  undo.className = "hs-btn"; undo.textContent = "↶ Undo";
  undo.onclick = () => {
    const mine = new Set(pads());
    for (let i = DRAWN.length - 1; i >= 0; i--) {
      const p = DRAWN[i];
      DRAWN.splice(i, 1);
      if (mine.has(p) && p.strokes.length) { p.undo(); return; }
    }
  };
  bar.appendChild(undo);
  host.appendChild(bar);
  return bar;
}
