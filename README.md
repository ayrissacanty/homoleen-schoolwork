# Homoleen Schoolwork

The educational layer for Homoleen World: a full K-12 curriculum, lessons with teacher scripts, gap courses, the school schedule, textbooks and family profiles, packaged so any agent or project can integrate it.

## What's in here

| Path | What it is |
| --- | --- |
| `curriculum/catalog.json` | The index. 13 grades, 208 units, standards, calendar, checkpoints, and the list of lesson files. |
| `curriculum/grades/grade-<g>.json` | One file per grade, K to 12. Each has 16 units (math, ELA, science, social studies, one per quarter), each with standards, "I can" objectives, an 8-week plan, pre-check / mid-unit / end-of-unit assessments, and its lessons. |
| `curriculum/lessons/grade-<g>.json` | One anchor lesson written for every unit (208 in all): intro, teaching points, examples, glossary, whys, a teacher script an NPC can perform, a quiz and homework. |
| `curriculum/lessons/daily/g<g>-<subject>.json` | The daily lessons: 36 per unit, 144 per grade and subject, 7,488 in all. Each unit's 40 class days (in `days` in the grade plan) are 36 lessons plus a pre-check, a mid-unit check, a review day and the end-of-unit assessment. Load them with `DailyLessons.load()` or `DailyLessons.forDay(grade, subject, week, day)`; they are fetched, not bundled. Spec: `tools/DAILY_LESSONS.md`. |
| `curriculum/lessons/imported.json` | 211 lessons brought in from your other projects, converted to the same format (see Sources). 170 of them are placed in grade units. |
| `curriculum/electives.json` | Life Skills, Careers, Art, Music, Computer Science, Geography and extra lessons that sit outside the four core subjects. |
| `curriculum/gap-modules.json` | The 18 K-12 gap modules (M1-M5, E1-E5, S1-S4, SS1-SS4) with placement rules and the unit each hands learners back to. |
| `curriculum/lessons/gap-<module>.json` | Gap module lessons: three sessions a week (30 to 50 minutes by module) for 8 weeks, 24 per module, each with a teacher script, the common mistake to listen for, practice and an exit ticket. The module entry in `gap-modules.json` holds its week plan, pre-check and checkpoint. Load them with `GapLessons.load("M3")` or `GapLessons.forSession("M3", week, session)`. Written so far: M1 (number foundations), M2 (multiplication and division), M3 (fractions and decimals), M5 (algebra bridge) and E1 (phonics and decoding). Source data and the generator are in `tools/gap/`. Spec: `tools/GAP_LESSONS.md`. |
| `curriculum/packs/` | Curriculum packs that ship with the app (`index.json` lists them). |
| `homoleen-curriculum.ts` | Core module: types, the whole curriculum, `lessonsForGrade`, `unitsFor`, `unitForWeek`, profiles, progress, `explainLesson`. |
| `homoleen-packs.ts` | Import packs (JSON or Markdown), electives, `gradeBook()` textbooks. |
| `homoleen-schedule.ts` | Bell schedule, school-year weeks, `whereToBe()` and `classPull()` for NPC crowds. |
| `homoleen-browser.ts` | A small curriculum browser with read-aloud, and `bindLessonAnchors()`. |
| `sources/` | The original files, unchanged, so the import can be rerun. |
| `tools/` | `import-sources.mjs`, `build-catalog.mjs`, `validate.mjs`. |

Standards are national: Common Core (math, ELA), NGSS (science), C3 (social studies). The year is 36 weeks in four 9-week quarters; weeks 9, 18 and 27 are review and benchmark weeks, week 36 is the end-of-year assessment. The grade 3 and 4 social studies units cover all the states, region by region, and each unit has students apply it to their own state.

## How to integrate

### 1. Add the repo

```bash
git clone https://github.com/ayrissacanty/homoleen-schoolwork.git
# or, inside an existing project:
git subtree add --prefix=schoolwork https://github.com/ayrissacanty/homoleen-schoolwork.git main
```

### 2. Load the curriculum

With a bundler (Vite, esbuild, webpack), import the module; it pulls in the JSON:

```ts
import { lessonsForGrade, unitsFor, unitForWeek } from "./schoolwork/homoleen-curriculum";
const thisWeek = unitForWeek("3", "math", 12); // grade 3 math, week 12 -> unit g3-math-q2
```

Without a bundler, fetch the JSON directly:

```js
const catalog = await fetch('schoolwork/curriculum/catalog.json').then(r => r.json());
const grade3 = await fetch('schoolwork/curriculum/grades/grade-3.json').then(r => r.json());
```

### 3. Wire lesson anchors

Tag campus objects with `data-lesson="<lesson id>"` (for example `data-lesson="g3-math-q2-l1"`), then:

```ts
import { bindLessonAnchors } from "./schoolwork/homoleen-browser";
bindLessonAnchors(document, (lesson) => activateLesson(lesson));
```

### 4. Bias NPC schedules

In the crowd loop, ask where each NPC student should be and how strongly to pull them there:

```ts
import { whereToBe, classPull } from "./schoolwork/homoleen-schedule";
const dest = whereToBe(npc.grade, hour, weekday, schoolWeek); // { kind: "class", subject: "math", unit, period }
npc.target = dest.kind === "class" ? roomFor(npc.grade, dest.subject) : npc.wanderTarget;
npc.urgency = classPull(hour);
```

### 5. Family profiles

```ts
import { Profiles, Progress } from "./schoolwork/homoleen-curriculum";
import { Packs } from "./schoolwork/homoleen-packs";
Profiles.use(familyMemberId); // saves go to homoleen:{profileId}:progress and homoleen:{profileId}:packs
Packs.reloadProfile();
```

Progress saved before profiles existed is kept for the `default` profile.

## Checking it

```bash
npm install
npm run check      # type-check + every grade, unit and lesson is complete
npm run import     # re-convert sources/ into curriculum/lessons/imported.json
npm run catalog    # rebuild catalog.json and electives.json from the grade files
```

## Sources

All lesson files were brought in from these projects and converted to one format:

- **K-12 Core Curriculum: Scope and Sequence** (Nov 21, 2026): the 208 units and their standards.
- **K-12 Gap Courses: Scope Map** (Dec 7, 2026): the 18 gap modules.
- **unify-academy-complete**: 126 curriculum seed lessons (K-2 to 9-12, six subjects), 6 full taught lessons, 24 catch-up lessons, and the pack and textbook code.
- **Homoleen campus** (homoleen-world copy): 55 lessons from the K-8 and high school course lists, the bell schedule and textbook figures.

## Open access for agents

Public repo, same policy as homoleen-npc-share: any agent may read and propose changes via pull request. See `REMAINING.md` for what is still open.
