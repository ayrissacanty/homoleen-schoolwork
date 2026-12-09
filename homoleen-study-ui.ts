// homoleen-study-ui.ts
// Shared bits for the study tools (workbook, textbook, songs, groups, projector): HTML escaping, the per-learner
// save helpers and one stylesheet that is added to the page the first time any study tool opens.
// Plain DOM, no framework, so it drops into the three.js campus or any page.
import { profileKey, Profiles } from "./homoleen-curriculum";

export const esc = (s: unknown) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

const store = () => (typeof localStorage === "undefined" ? null : localStorage);

/** Read one save for the current learner (homoleen:{profileId}:{what}). */
export function loadSave<T>(what: string, fallback: T): T {
  try { const raw = store()?.getItem(profileKey(what)); return raw ? (JSON.parse(raw) as T) : fallback; } catch { return fallback; }
}
/** Write one save for the current learner. Returns false when storage is full or unavailable. */
export function writeSave(what: string, value: unknown): boolean {
  try { store()?.setItem(profileKey(what), JSON.stringify(value)); return true; } catch { return false; }
}
/** Read or write a save shared by everyone on this device (groups live here so family members can join the same one). */
export function loadShared<T>(key: string, fallback: T): T {
  try { const raw = store()?.getItem(`homoleen:shared:${key}`); return raw ? (JSON.parse(raw) as T) : fallback; } catch { return fallback; }
}
export function writeShared(key: string, value: unknown): boolean {
  try { store()?.setItem(`homoleen:shared:${key}`, JSON.stringify(value)); return true; } catch { return false; }
}
export const currentLearner = () => Profiles.current();

/** K-5 lessons get songs, chants and the bigger writing lines. */
export function isElementary(grade?: string | null): boolean {
  if (grade == null) return false;
  const g = String(grade).toUpperCase();
  return g === "K" || (/^\d+$/.test(g) && Number(g) <= 5);
}
export function bandOf(grade?: string | null): "elementary" | "middle" | "high" | "adult" | null {
  if (grade == null) return null;
  const g = String(grade).toUpperCase();
  if (g === "K") return "elementary";
  const n = Number(g);
  if (!Number.isFinite(n)) return "adult";
  return n <= 5 ? "elementary" : n <= 8 ? "middle" : n <= 12 ? "high" : "adult";
}

export const uid = (prefix = "x") => `${prefix}-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 7)}`;

/** Campus palette: red-brown brick, cream stone, deep greens, amber, warm wood. */
export const PALETTE = {
  brick: "#9c4a2f", cream: "#f6eedc", paper: "#fffaf0", green: "#2f5d3a", leaf: "#5f8f4e", amber: "#e0a43a",
  wood: "#8a5a34", sky: "#6fa3c7", ink: "#2b2622", rose: "#c8646b", plum: "#7a5a8c", line: "#c9d6e6", gray: "#8b8178",
};

const CSS = `
.hs-panel{font:16px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;color:${PALETTE.ink};background:${PALETTE.cream};border-radius:14px;padding:14px;box-shadow:0 2px 10px #0002;max-width:900px}
.hs-panel h2{margin:.2em 0 .4em;color:${PALETTE.brick}} .hs-panel h3{margin:1em 0 .3em;color:${PALETTE.green}}
.hs-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:6px 0}
.hs-btn{font:inherit;border:1px solid ${PALETTE.wood};background:#fff;color:${PALETTE.ink};border-radius:999px;padding:4px 12px;cursor:pointer}
.hs-btn[aria-pressed=true],.hs-btn.on{background:${PALETTE.amber};border-color:${PALETTE.brick}}
.hs-btn.primary{background:${PALETTE.green};color:#fff;border-color:${PALETTE.green}}
.hs-swatch{width:26px;height:26px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px ${PALETTE.gray};cursor:pointer}
.hs-swatch.on{box-shadow:0 0 0 3px ${PALETTE.ink}}
.hs-page{background:${PALETTE.paper};border-radius:6px;padding:18px 22px;margin:10px 0;box-shadow:0 1px 4px #0002;position:relative}
.hs-page header{display:flex;justify-content:space-between;gap:12px;border-bottom:2px solid ${PALETTE.brick};margin-bottom:8px;padding-bottom:4px;font-size:.9em}
.hs-item{margin:14px 0;break-inside:avoid}
.hs-item .hs-ask{font-weight:600}
.hs-lined{display:block;width:100%;box-sizing:border-box;border:none;resize:vertical;background:repeating-linear-gradient(transparent 0 calc(var(--hs-lh,28px) - 1px),${PALETTE.line} calc(var(--hs-lh,28px) - 1px) var(--hs-lh,28px));line-height:var(--hs-lh,28px);font:inherit;font-size:calc(var(--hs-lh,28px) * .62);padding:0 4px;min-height:calc(var(--hs-lh,28px) * 2);color:#1d3d8f}
.hs-big{--hs-lh:40px} .hs-big .hs-lined{font-family:"Comic Sans MS","Comic Neue",system-ui,sans-serif}
.hs-ink{position:relative;border:1px dashed ${PALETTE.gray};border-radius:6px;background:#fff;touch-action:none}
.hs-ink canvas{display:block;width:100%;height:100%;touch-action:none;cursor:crosshair}
.hs-ink.lined{background:repeating-linear-gradient(#fff 0 39px,${PALETTE.line} 39px 40px)}
.hs-ink.grid{background:#fff linear-gradient(${PALETTE.line} 1px,transparent 1px) 0 0/20px 20px,linear-gradient(90deg,${PALETTE.line} 1px,transparent 1px) 0 0/20px 20px}
.hs-choices label{display:inline-flex;align-items:center;gap:6px;margin:4px 14px 4px 0;padding:4px 10px;border-radius:999px;border:1px solid #ddd;background:#fff;cursor:pointer}
.hs-choices label.right{border-color:${PALETTE.green};background:#e5f2e1} .hs-choices label.wrong{border-color:${PALETTE.rose};background:#fbe7e7}
.hs-match{display:grid;grid-template-columns:1fr 2fr;gap:6px 14px;align-items:center}
.hs-match select{font:inherit;padding:2px 6px}
.hs-tip{font-size:.85em;color:${PALETTE.gray}}
.hs-visual{background:#fff;border-radius:8px;display:block;max-width:100%}
.hs-book .hs-section{margin:10px 0 16px} .hs-book .hs-section p{margin:.3em 0}
.hs-book mark{border-radius:3px;padding:0 1px;cursor:pointer} .hs-book mark[data-note]::after{content:"\\270E";font-size:.7em;vertical-align:super;margin-left:1px}
.hs-hl-yellow{background:#ffe97a} .hs-hl-green{background:#bfe8b0} .hs-hl-pink{background:#ffc6d6} .hs-hl-blue{background:#bfe0ff}
.hs-pop{position:absolute;z-index:50;background:#fff;border-radius:10px;box-shadow:0 4px 18px #0004;padding:6px;display:flex;gap:6px;align-items:center}
.hs-sticky{background:#fff3a8;border-radius:4px;padding:6px 8px;margin:6px 0;box-shadow:0 1px 3px #0003;font-size:.92em;white-space:pre-wrap}
.hs-song .hs-line{padding:3px 8px;border-radius:6px;transition:background .2s} .hs-song .hs-line.now{background:${PALETTE.amber};font-weight:700}
.hs-chat{max-height:220px;overflow:auto;background:#fff;border-radius:8px;padding:6px 10px}
.hs-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px}
.hs-col{background:#fff;border-radius:8px;padding:8px;min-height:80px}
.hs-card{background:${PALETTE.paper};border:1px solid #e6dcc6;border-radius:8px;padding:6px 8px;margin:5px 0}
.hs-pill{display:inline-block;font-size:.78em;padding:1px 8px;border-radius:999px;background:${PALETTE.cream};border:1px solid #e0d3b8;margin-left:4px}
@media print{.hs-bar,.hs-btn,.hs-tip{display:none!important}.hs-panel{box-shadow:none;background:#fff}.hs-page{box-shadow:none;page-break-after:always}}
`;

/** Add the study tools' stylesheet to the document once. */
export function ensureStudyStyle(doc: Document = document) {
  if (doc.getElementById("homoleen-study-style")) return;
  const s = doc.createElement("style");
  s.id = "homoleen-study-style";
  s.textContent = CSS;
  doc.head.appendChild(s);
}

/** Make a panel element inside host, styled, and return it with a close function. */
export function openPanel(host: HTMLElement, className = ""): { root: HTMLDivElement; close: () => void } {
  ensureStudyStyle(host.ownerDocument);
  const root = host.ownerDocument.createElement("div");
  root.className = `hs-panel ${className}`.trim();
  host.appendChild(root);
  return { root, close: () => root.remove() };
}
