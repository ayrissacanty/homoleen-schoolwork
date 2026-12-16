// homoleen-groups.ts
// Study groups and project groups. Learners start or join a group, take roles, split a project into tasks on a
// board (to do / doing / done), message each other, keep shared notes and draw on a shared whiteboard. Study groups
// get flash cards and a quiz-each-other set from the lesson; project groups get a project brief from the unit.
//
// Elementary (K-5): a learner joins straight away only when the group is family or approved friends; anyone
// else waits until a parent approves in their notifications (her campus rule for elementary).
//
// Groups live on this device by default (shared by the family's profiles). For real players on other devices,
// hand in a store that syncs (for example the campus's Supabase live play) with setGroupStore().
import type { LessonDef, UnitDef } from "./homoleen-curriculum";
import { esc, loadShared, writeShared, openPanel, uid, bandOf } from "./homoleen-study-ui";
import { createInkPad, inkToolbar, type InkStroke } from "./homoleen-ink";

export type GroupKind = "study" | "project";
export type Role = "leader" | "recorder" | "timekeeper" | "presenter" | "researcher" | "artist" | "checker";
export const ROLES: Record<Role, string> = {
  leader: "keeps the team on track and makes sure everyone gets a turn",
  recorder: "writes down the team's ideas and answers",
  timekeeper: "watches the clock and the due dates",
  presenter: "shares the team's work with the class",
  researcher: "finds facts and checks sources",
  artist: "makes the pictures, poster or model",
  checker: "checks the work against the rubric before it's turned in",
};
export interface Learner { id: string; name: string; grade?: string }
export interface GroupMember extends Learner { role?: Role; status: "member" | "pending-parent"; joinedAt: number }
export interface GroupTask { id: string; title: string; assignee?: string; status: "todo" | "doing" | "done"; due?: string }
export interface GroupMessage { id: string; from: string; text: string; at: number }
export interface ProjectBrief { goal: string; choices: string[]; steps: string[]; checklist: string[] }
export interface Group {
  id: string; code: string; name: string; kind: GroupKind; subject?: string; grade?: string;
  band: ReturnType<typeof bandOf>; unit?: string; lessonId?: string; owner: string;
  members: GroupMember[]; tasks: GroupTask[]; messages: GroupMessage[]; notes: string; board: InkStroke[];
  brief?: ProjectBrief; createdAt: number; updatedAt: number;
}

/** Where groups are kept. The default keeps them on this device; a synced store lets players on other devices join. */
export interface GroupStore {
  list(): Promise<Group[]>;
  get(id: string): Promise<Group | undefined>;
  put(g: Group): Promise<void>;
  remove(id: string): Promise<void>;
  /** Optional: call back when another device changes a group. */
  subscribe?(f: (g: Group) => void): () => void;
}
export const LocalGroupStore: GroupStore = {
  async list() { return loadShared<Group[]>("groups", []); },
  async get(id) { return loadShared<Group[]>("groups", []).find((g) => g.id === id || g.code === id); },
  async put(g) { const all = loadShared<Group[]>("groups", []).filter((x) => x.id !== g.id); all.push(g); writeShared("groups", all); },
  async remove(id) { writeShared("groups", loadShared<Group[]>("groups", []).filter((x) => x.id !== id)); },
};
let store: GroupStore = LocalGroupStore;
export const setGroupStore = (s: GroupStore) => { store = s; };

/* ---------------- who may join without a grown-up ---------------- */
interface Circle { family: string[]; friends: [string, string][] }
const circle = () => loadShared<Circle>("circle", { family: [], friends: [] });
const isFriend = (a: string, b: string) => circle().friends.some(([x, y]) => (x === a && y === b) || (x === b && y === a));
/** Learners known to be one family (the campus family code sets this). */
const isFamily = (a: string, b: string) => { const f = circle().family; return f.includes(a) && f.includes(b); };
/** A K-5 learner may join without a parent only when every member is family or an approved friend. */
function joinsFreely(joiner: Learner, g: Group): boolean {
  if (bandOf(joiner.grade) !== "elementary") return true;
  return g.members.filter((m) => m.status === "member").every((m) => m.id === joiner.id || isFamily(m.id, joiner.id) || isFriend(m.id, joiner.id));
}

const SEND_GAP_MS = 2000;
const lastSent = new Map<string, number>();

async function change(id: string, f: (g: Group) => void): Promise<Group> {
  const g = await store.get(id);
  if (!g) throw new Error(`group ${id} not found`);
  f(g);
  g.updatedAt = Date.now();
  await store.put(g);
  return g;
}

export const Groups = {
  /** Set who is one family (ids of family members' learner profiles). */
  setFamily(ids: string[]) { const c = circle(); c.family = [...new Set(ids)]; writeShared("circle", c); },
  /** Record a parent-approved friendship, so these two can group up without asking again. */
  approveFriend(a: string, b: string) { const c = circle(); if (!isFriend(a, b)) c.friends.push([a, b]); writeShared("circle", c); },
  list: () => store.list(),
  get: (id: string) => store.get(id),
  async mine(learnerId: string) { return (await store.list()).filter((g) => g.members.some((m) => m.id === learnerId)); },
  async create(o: { name: string; kind: GroupKind; owner: Learner; subject?: string; grade?: string; unit?: UnitDef; lesson?: LessonDef }): Promise<Group> {
    const now = Date.now();
    const g: Group = {
      id: uid("grp"), code: Math.random().toString(36).slice(2, 8).toUpperCase(), name: o.name.trim() || "Our group", kind: o.kind,
      subject: o.subject ?? o.unit?.subject ?? o.lesson?.subject, grade: o.grade ?? o.owner.grade, band: bandOf(o.grade ?? o.owner.grade),
      unit: o.unit?.id ?? o.lesson?.unit, lessonId: o.lesson?.id, owner: o.owner.id,
      members: [{ ...o.owner, role: "leader", status: "member", joinedAt: now }], tasks: [], messages: [], notes: "", board: [],
      createdAt: now, updatedAt: now,
    };
    if (o.kind === "project") { g.brief = projectBrief(o.unit, o.lesson); g.tasks = g.brief.steps.map((s) => ({ id: uid("task"), title: s, status: "todo" })); }
    await store.put(g);
    return g;
  },
  /** Join by group id or its 6-letter code. Returns the member, whose status says if a parent must approve first. */
  async join(idOrCode: string, who: Learner): Promise<GroupMember> {
    let member!: GroupMember;
    const g0 = await store.get(idOrCode);
    if (!g0) throw new Error("No group with that code");
    await change(g0.id, (g) => {
      const had = g.members.find((m) => m.id === who.id);
      if (had) { member = had; return; }
      member = { ...who, status: joinsFreely(who, g) ? "member" : "pending-parent", joinedAt: Date.now() };
      g.members.push(member);
    });
    return member;
  },
  /** Requests waiting for a parent (show these in the parent's notifications; confirm with the parent PIN first). */
  async pendingApprovals(childIds?: string[]) {
    return (await store.list()).flatMap((g) => g.members.filter((m) => m.status === "pending-parent" && (!childIds || childIds.includes(m.id))).map((m) => ({ group: g, member: m })));
  },
  async approve(groupId: string, memberId: string) {
    return change(groupId, (g) => {
      const m = g.members.find((x) => x.id === memberId);
      if (!m) return;
      m.status = "member";
      for (const o of g.members) if (o.id !== memberId && o.status === "member") Groups.approveFriend(o.id, memberId);
    });
  },
  async decline(groupId: string, memberId: string) { return change(groupId, (g) => { g.members = g.members.filter((x) => !(x.id === memberId && x.status === "pending-parent")); }); },
  async leave(groupId: string, memberId: string) { return change(groupId, (g) => { g.members = g.members.filter((x) => x.id !== memberId); if (g.owner === memberId && g.members[0]) g.owner = g.members[0].id; }); },
  async setRole(groupId: string, memberId: string, role?: Role) { return change(groupId, (g) => { const m = g.members.find((x) => x.id === memberId); if (m) m.role = role; }); },
  async addTask(groupId: string, t: { title: string; assignee?: string; due?: string }) { return change(groupId, (g) => { g.tasks.push({ id: uid("task"), status: "todo", ...t }); }); },
  async moveTask(groupId: string, taskId: string, status: GroupTask["status"]) { return change(groupId, (g) => { const t = g.tasks.find((x) => x.id === taskId); if (t) t.status = status; }); },
  async assign(groupId: string, taskId: string, assignee?: string) { return change(groupId, (g) => { const t = g.tasks.find((x) => x.id === taskId); if (t) t.assignee = assignee; }); },
  async removeTask(groupId: string, taskId: string) { return change(groupId, (g) => { g.tasks = g.tasks.filter((x) => x.id !== taskId); }); },
  /** Send a group message (members only; one message every 2 seconds per sender). */
  async post(groupId: string, m: { from: string; text: string }) {
    const text = m.text.trim().slice(0, 500), now = Date.now();
    if (!text) return store.get(groupId);
    if (now - (lastSent.get(m.from) ?? 0) < SEND_GAP_MS) throw new Error("Slow down a little: one message every 2 seconds.");
    lastSent.set(m.from, now);
    return change(groupId, (g) => {
      if (!g.members.some((x) => x.id === m.from && x.status === "member")) throw new Error("Only group members can send messages.");
      g.messages.push({ id: uid("msg"), from: m.from, text, at: now });
      if (g.messages.length > 300) g.messages.splice(0, g.messages.length - 300);
    });
  },
  async setNotes(groupId: string, notes: string) { return change(groupId, (g) => { g.notes = notes; }); },
  async setBoard(groupId: string, board: InkStroke[]) { return change(groupId, (g) => { g.board = board; }); },
  async remove(groupId: string) { return store.remove(groupId); },
};

/* ---------------- what a group works on ---------------- */
/** A project brief from the unit's "I can" goals (or the lesson's points). */
export function projectBrief(unit?: UnitDef, lesson?: LessonDef): ProjectBrief {
  const topic = unit?.title ?? lesson?.title ?? "our topic";
  const goals = (unit?.objectives ?? lesson?.points ?? []).slice(0, 4);
  const elem = bandOf(unit?.grade ?? lesson?.grade) === "elementary";
  return {
    goal: `Show what your team knows about ${topic.toLowerCase()}.`,
    choices: elem
      ? ["Make a poster with pictures and labels", "Act out a short skit", "Build a model and tell about it", "Make up a song or chant"]
      : ["Make a slide talk (5 minutes)", "Build a model or demo and explain it", "Write and record a short explainer video or podcast", "Design an infographic or poster with sources"],
    steps: [
      "Pick roles: leader, recorder, timekeeper, presenter",
      "Choose how to show it (pick one idea above)",
      ...goals.map((g) => `Show this: ${g.replace(/^I can\s*/i, "we can ").replace(/\.$/, "")}`),
      elem ? "Practice showing it together" : "Gather facts and list your sources",
      "Check the work with the checklist",
      "Share it with the class",
    ],
    checklist: [
      ...goals.map((g) => g.replace(/\.$/, "")),
      "Everyone on the team did a part",
      elem ? "Our work is neat and easy to read" : "Facts are correct and sources are listed",
    ],
  };
}
/** Flash cards and quiz-each-other questions from the lessons a study group is reviewing. */
export function studySet(lessons: LessonDef[]) {
  const cards = lessons.flatMap((l) => Object.entries(l.glossary ?? {}).map(([front, back]) => ({ front, back, lesson: l.id })));
  const questions = lessons.flatMap((l) => (l.quiz ?? []).map((q) => ({ ...q, lesson: l.id })));
  const teachBack = lessons.map((l) => `Take turns: teach "${l.title}" to the group in one minute, using one example.`);
  return { cards, questions, teachBack };
}

/* ---------------- the group room ---------------- */
export interface GroupsContext {
  learner: Learner;
  lesson?: LessonDef;
  unit?: UnitDef;
  /** Lessons for the study set (defaults to the lesson). */
  studyLessons?: LessonDef[];
  /** Called before a parent approves a request; resolve true after the parent PIN is checked. */
  confirmParent?: () => Promise<boolean>;
}

/** Open the groups panel: your groups, start one, join with a code, and each group's room. */
export function openGroups(host: HTMLElement, ctx: GroupsContext): () => void {
  const { root, close } = openPanel(host);
  const doc = host.ownerDocument, me = ctx.learner;
  let unsub: (() => void) | undefined, padDestroy: (() => void) | undefined;
  const nameOf = (g: Group, id: string) => g.members.find((m) => m.id === id)?.name ?? id;
  const toast = (s: string) => { const t = root.querySelector("[data-toast]"); if (t) t.textContent = s; };

  async function home() {
    padDestroy?.(); padDestroy = undefined;
    const mine = await Groups.mine(me.id), pend = (await Groups.pendingApprovals()).filter((p) => p.group.members.some((m) => m.id === me.id && m.status === "member"));
    root.innerHTML = `<h2>👥 Study and project groups</h2><p class="hs-tip" data-toast></p>
      ${mine.length ? mine.map((g) => { const st = g.members.find((m) => m.id === me.id)!.status; return `<div class="hs-card"><strong>${esc(g.name)}</strong><span class="hs-pill">${g.kind === "study" ? "study group" : "project team"}</span>${g.subject ? `<span class="hs-pill">${esc(g.subject)}</span>` : ""}
        <span class="hs-pill">${g.members.filter((m) => m.status === "member").length} members</span> ${st === "pending-parent" ? `<span class="hs-tip">waiting for a grown-up to say yes</span>` : `<button class="hs-btn" data-open="${esc(g.id)}">Open</button>`}</div>`; }).join("") : `<p class="hs-tip">You're not in a group yet.</p>`}
      ${pend.length ? `<h3>Waiting for a grown-up</h3>${pend.map((p) => `<div class="hs-card">${esc(p.member.name)} wants to join <strong>${esc(p.group.name)}</strong> <button class="hs-btn" data-ok="${esc(p.group.id)}|${esc(p.member.id)}">Grown-up: approve</button> <button class="hs-btn" data-no="${esc(p.group.id)}|${esc(p.member.id)}">Decline</button></div>`).join("")}` : ""}
      <h3>Start a group</h3>
      <div class="hs-bar"><input data-name placeholder="Group name" aria-label="Group name" style="font:inherit;padding:4px 8px">
        <select data-kind aria-label="Kind of group" style="font:inherit"><option value="study">Study group</option><option value="project">Project team</option></select>
        <button class="hs-btn primary" data-create>Start</button></div>
      <h3>Join a group</h3>
      <div class="hs-bar"><input data-code placeholder="6-letter code" aria-label="Group code" style="font:inherit;padding:4px 8px;text-transform:uppercase;width:9em"><button class="hs-btn" data-join>Join</button></div>`;
    root.querySelectorAll<HTMLButtonElement>("[data-open]").forEach((b) => (b.onclick = () => room(b.dataset.open!)));
    root.querySelector<HTMLButtonElement>("[data-create]")!.onclick = async () => {
      const name = root.querySelector<HTMLInputElement>("[data-name]")!.value, kind = root.querySelector<HTMLSelectElement>("[data-kind]")!.value as GroupKind;
      const g = await Groups.create({ name, kind, owner: me, unit: ctx.unit, lesson: ctx.lesson });
      room(g.id);
    };
    root.querySelector<HTMLButtonElement>("[data-join]")!.onclick = async () => {
      try {
        const code = root.querySelector<HTMLInputElement>("[data-code]")!.value.trim().toUpperCase();
        const m = await Groups.join(code, me);
        if (m.status === "pending-parent") { await home(); toast("Asked a grown-up. You can join when they say yes."); }
        else { const g = await Groups.get(code); if (g) room(g.id); }
      } catch (e) { toast((e as Error).message); }
    };
    const decide = (attr: string, ok: boolean) => root.querySelectorAll<HTMLButtonElement>(`[${attr}]`).forEach((b) => (b.onclick = async () => {
      const [gid, mid] = b.getAttribute(attr)!.split("|");
      if (ok && ctx.confirmParent && !(await ctx.confirmParent())) return;
      ok ? await Groups.approve(gid, mid) : await Groups.decline(gid, mid);
      home();
    }));
    decide("data-ok", true); decide("data-no", false);
  }

  async function room(id: string) {
    padDestroy?.(); padDestroy = undefined; unsub?.();
    const g = await Groups.get(id);
    if (!g) return home();
    const set = studySet(ctx.studyLessons ?? (ctx.lesson ? [ctx.lesson] : []));
    const col = (st: GroupTask["status"], title: string) => `<div class="hs-col" data-col="${st}"><strong>${title}</strong>${g.tasks.filter((t) => t.status === st).map((t) => `<div class="hs-card">${esc(t.title)}<div class="hs-tip">${t.assignee ? "👤 " + esc(nameOf(g, t.assignee)) : `<a href="#" data-take="${t.id}">I'll do it</a>`}${st !== "done" ? ` · <a href="#" data-move="${t.id}|${st === "todo" ? "doing" : "done"}">${st === "todo" ? "start" : "done ✓"}</a>` : ""}</div></div>`).join("")}</div>`;
    root.innerHTML = `<div class="hs-bar"><button class="hs-btn" data-back>◀ Groups</button><h2 style="margin:0">${esc(g.name)}</h2><span class="hs-pill">code ${esc(g.code)}</span><span class="hs-tip" data-toast></span></div>
      <h3>Team</h3><div>${g.members.map((m) => `<span class="hs-pill">${esc(m.name)}${m.role ? " · " + m.role : ""}${m.status === "pending-parent" ? " · waiting for a grown-up" : ""}</span>`).join(" ")}</div>
      <div class="hs-bar">My role: <select data-role style="font:inherit"><option value="">choose…</option>${(Object.keys(ROLES) as Role[]).map((r) => `<option value="${r}" ${g.members.find((m) => m.id === me.id)?.role === r ? "selected" : ""}>${r}: ${ROLES[r]}</option>`).join("")}</select></div>
      ${g.brief ? `<h3>Project</h3><p><strong>${esc(g.brief.goal)}</strong></p><p>Pick one: ${g.brief.choices.map(esc).join(" · ")}</p><details><summary>Checklist before you share</summary><ul>${g.brief.checklist.map((c) => `<li>${esc(c)}</li>`).join("")}</ul></details>` : ""}
      ${g.kind === "study" && (set.cards.length || set.questions.length) ? `<h3>Study together</h3><div data-study></div>` : ""}
      <h3>Task board</h3><div class="hs-cols">${col("todo", "To do")}${col("doing", "Doing")}${col("done", "Done")}</div>
      <div class="hs-bar"><input data-task placeholder="Add a task" aria-label="New task" style="font:inherit;padding:4px 8px;flex:1"><button class="hs-btn" data-addtask>Add</button></div>
      <h3>Messages</h3><div class="hs-chat" data-chat>${g.messages.map((m) => `<div><strong>${esc(nameOf(g, m.from))}:</strong> ${esc(m.text)}</div>`).join("") || `<span class="hs-tip">Say hi to your team.</span>`}</div>
      <div class="hs-bar"><input data-msg placeholder="Message your team" aria-label="Message" style="font:inherit;padding:4px 8px;flex:1"><button class="hs-btn primary" data-send>Send</button></div>
      <h3>Shared notes</h3><textarea class="hs-lined" data-notes rows="4" aria-label="Shared notes">${esc(g.notes)}</textarea>
      <h3>Whiteboard</h3><div data-wbtools></div><div data-wb></div>
      <p><button class="hs-btn" data-leave>Leave group</button></p>`;
    const q = <T extends HTMLElement>(s: string) => root.querySelector<T>(s)!;
    q<HTMLButtonElement>("[data-back]").onclick = () => home();
    q<HTMLSelectElement>("[data-role]").onchange = async (e) => { await Groups.setRole(g.id, me.id, ((e.target as HTMLSelectElement).value || undefined) as Role | undefined); };
    root.querySelectorAll<HTMLAnchorElement>("[data-take]").forEach((a) => (a.onclick = async (e) => { e.preventDefault(); await Groups.assign(g.id, a.dataset.take!, me.id); room(g.id); }));
    root.querySelectorAll<HTMLAnchorElement>("[data-move]").forEach((a) => (a.onclick = async (e) => { e.preventDefault(); const [tid, st] = a.dataset.move!.split("|"); await Groups.moveTask(g.id, tid, st as GroupTask["status"]); room(g.id); }));
    q<HTMLButtonElement>("[data-addtask]").onclick = async () => { const v = q<HTMLInputElement>("[data-task]").value.trim(); if (v) { await Groups.addTask(g.id, { title: v }); room(g.id); } };
    const send = async () => { const inp = q<HTMLInputElement>("[data-msg]"); try { await Groups.post(g.id, { from: me.id, text: inp.value }); inp.value = ""; room(g.id); } catch (e) { toast((e as Error).message); } };
    q<HTMLButtonElement>("[data-send]").onclick = send;
    q<HTMLInputElement>("[data-msg]").onkeydown = (e) => { if (e.key === "Enter") send(); };
    let tm = 0;
    q<HTMLTextAreaElement>("[data-notes]").oninput = (e) => { clearTimeout(tm); const v = (e.target as HTMLTextAreaElement).value; tm = window.setTimeout(() => Groups.setNotes(g.id, v), 500); };
    q<HTMLButtonElement>("[data-leave]").onclick = async () => { await Groups.leave(g.id, me.id); home(); };
    const pad = createInkPad(q<HTMLElement>("[data-wb]"), { height: "260px", strokes: g.board, label: "Shared whiteboard", onChange: (st) => Groups.setBoard(g.id, st.slice()) });
    inkToolbar(q<HTMLElement>("[data-wbtools]"), () => [pad]);
    padDestroy = () => pad.destroy();
    const study = root.querySelector<HTMLElement>("[data-study]");
    if (study) studyPanel(study, set);
    const chat = q<HTMLElement>("[data-chat]"); chat.scrollTop = chat.scrollHeight;
    unsub = store.subscribe?.((ch) => { if (ch.id === g.id && !doc.activeElement?.matches("input,textarea")) room(g.id); });
  }

  function studyPanel(el: HTMLElement, set: ReturnType<typeof studySet>) {
    let i = 0, flipped = false;
    const draw = () => {
      const c = set.cards[i];
      el.innerHTML = `${c ? `<div class="hs-card" data-card style="font-size:1.3em;text-align:center;padding:24px;cursor:pointer" title="Tap to flip">${esc(flipped ? c.back : c.front)}</div>
        <div class="hs-bar"><button class="hs-btn" data-prevc>◀</button><span class="hs-tip">Card ${i + 1} of ${set.cards.length}: tap to flip</span><button class="hs-btn" data-nextc>▶</button></div>` : ""}
        ${set.questions.length ? `<details><summary>Quiz each other (${set.questions.length})</summary><ol>${set.questions.map((qq) => `<li>${esc(qq.q)}<details><summary class="hs-tip">answer</summary>${esc(qq.c[qq.a])}</details></li>`).join("")}</ol></details>` : ""}
        <p class="hs-tip">${esc(set.teachBack[0] ?? "")}</p>`;
      el.querySelector<HTMLElement>("[data-card]")?.addEventListener("click", () => { flipped = !flipped; draw(); });
      el.querySelector<HTMLButtonElement>("[data-prevc]")?.addEventListener("click", () => { i = (i - 1 + set.cards.length) % set.cards.length; flipped = false; draw(); });
      el.querySelector<HTMLButtonElement>("[data-nextc]")?.addEventListener("click", () => { i = (i + 1) % set.cards.length; flipped = false; draw(); });
    };
    draw();
  }

  home();
  return () => { unsub?.(); padDestroy?.(); close(); };
}
