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
| `curriculum/lessons/gap-<module>.json` | Gap module lessons: three sessions a week (30 to 50 minutes by module) for 8 weeks, 24 per module, each with a teacher script, the common mistake to listen for, practice and an exit ticket. The module entry in `gap-modules.json` holds its week plan, pre-check and checkpoint. Load them with `GapLessons.load("M3")` or `GapLessons.forSession("M3", week, session)`. All 18 modules are written: math M1-M5, ELA E1-E5, science S1-S4 and social studies SS1-SS4. Source data and the generator are in `tools/gap/`. Spec: `tools/GAP_LESSONS.md`. |
| `curriculum/packs/` | Curriculum packs that ship with the app (`index.json` lists them). |
| `homoleen-curriculum.ts` | Core module: types, the whole curriculum, `lessonsForGrade`, `unitsFor`, `unitForWeek`, profiles, progress, `explainLesson`. |
| `homoleen-packs.ts` | Import packs (JSON or Markdown), electives, `gradeBook()` textbooks. |
| `homoleen-schedule.ts` | Bell schedule, school-year weeks, `whereToBe()` and `classPull()` for NPC crowds. |
| `homoleen-homework.ts` | Homework tied to the textbook section and workbook page of every lesson, weekly assignments and a unit project for every unit, and the key details the teacher writes on the board for learners to copy (`noteCuesFor`, `scriptWithCues`). |
| `homoleen-pathways.ts` | Schedule choices (quarters, semesters, year-round, part-time), adult refreshers placement, and the ways to move up (steps, tests, testing out, grade placement). |
| `homoleen-browser.ts` | A small curriculum browser with read-aloud, `bindLessonAnchors()`, and the study tools on every lesson. |
| `homoleen-visuals.ts` | Pictures, diagrams and short animations for teaching examples, drawn in code from the lesson text (equal groups, arrays, ten frames, number lines, fractions, clocks, coordinate planes, base-ten blocks, bar graphs, word building, sound boxes, cycles, food chains, timelines, maps and more, with a concept web for every lesson). `visualsFor(lesson)`, `mountVisual()`. |
| `homoleen-projector.ts` | The classroom projector: `deckFor(lesson)` turns a lesson into slides (points, each example with its animation, practice, the K-5 song, exit ticket) and `Projector` plays them on a canvas the 3D classroom can use as the screen texture. `followScript(step)` keeps the screen in step with the NPC teacher's script. |
| `homoleen-workbook.ts` | A workbook page for every lesson, made from the lesson so they always match: warm-up, word match, try-it problems with the example's picture, practice, exit ticket, homework, reflection. Learners type on lines or write and draw with finger, stylus or mouse; saved per learner. |
| `homoleen-textbook.ts` | Textbook reader with highlights (4 colors), notes on highlights, sticky notes and pen marks, saved per learner and book; `dailyBook()` builds a textbook with a chapter per daily lesson, pictures included. |
| `homoleen-songs.ts`, `curriculum/songs/elementary.json` | 96 K-5 memory songs, one per unit, with new words to public-domain tunes, plus a call-and-response word chant for every K-5 lesson. Plays in the browser and lights up each line. Words are built by `tools/songs/build-songs.py`. |
| `homoleen-groups.ts` | Study groups and project teams: roles, task board, messages, shared notes and whiteboard, flash cards and quiz-each-other, a project brief from the unit. K-5 learners join outside family and approved friends only after a parent approves. Groups stay on the device unless the app passes a synced store with `setGroupStore()`. |
| `curriculum/careers.json`, `homoleen-careers.ts` | The career and life-skill schools: 50 courses in 11 campus schools (Aviation Academy, Bank and Business District, Tech Center, Health Sciences Campus, Culinary Institute, Farm and Animal Center, Energy and Trades Yard, Language House, Justice Center, Family and Community Center, Study and Research Library). Each course lists its age bands (explorer 10-13, teen 14-18, adult 19+), units of five lesson types (learn, practice, live session with a labeled AI instructor, do task with photo upload and sign-off, check at 80%), its minigames, and the real exam it prepares for, with `checked` marking credentials confirmed on the issuer's site on 2026-12-13. `coursesForAge()`, `StudyTimer` (pauses after 5 idle minutes), `submitDoTask()`/`signOffDoTask()`, `recordCheck()` (one retake within 2 weeks), `testOutOfCourse()`, `careerTranscript()` and `transcriptHtml()` (a printable hours transcript with a verification code). Homoleen gives a certificate and an hours transcript, never a license. Built by `tools/careers/build-careers.py`. |
| `homoleen-ink.ts`, `homoleen-study-ui.ts` | The shared writing surface and the study tools' styles and per-learner saves. |
| `sources/` | The original files, unchanged, so the import can be rerun. |
| `tools/` | `import-sources.mjs`, `build-catalog.mjs`, `validate.mjs`. |

Standards are national: Common Core (math, ELA), NGSS (science), C3 (social studies) and ACTFL's World-Readiness Standards (world language, written `WL.1.1` to `WL.5.2`). The year is 36 weeks in four 9-week quarters; weeks 9, 18 and 27 are review and benchmark weeks, week 36 is the end-of-year assessment. The grade 3 and 4 social studies units cover all the states, region by region, and each unit has students apply it to their own state. Grades 6 to 8 science is integrated: each year has Earth and space, life and physical science units, going deeper each year. Grades 7 to 12 add a world language, Spanish (Spanish I across grades 7 and 8, then Spanish II to V), taught in period 5; its daily lessons are `g<grade>-language.json`.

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

## Schedules and moving up

`homoleen-pathways.ts` lays the same units onto the calendar a family picks and tracks how a learner moves up.

- **Schedules:** `buildSchedule({ mode, grade })` returns every week with its kind (teaching, review, exam, intersession) and, for each class, the unit, the unit week and which lessons or checks fall on which weekday. `mode` is `"quarters"` (36 weeks, the default calendar), `"semesters"` (two 18-week halves, each with a review week and an exam week), `"year-round"` (four 9-week terms, each followed by a 3-week intersession) or `"part-time"`. Part-time takes `classes`, any mix of whole courses (`{ grade, subject }`) or single units (`{ unitId }`) from any grades, and `daysPerWeek` (1-5, default 3). `scheduleSummary(mode)` gives a plain-language description for parents, and `scheduleDates(schedule, startDate)` the Monday and Friday of every week.
- **Adult refreshers:** `placeByAge(age)` places a learner in a grade (age 5 is K). Anyone older than `MAX_SCHOOL_AGE` (18) goes to the Adult refreshers program in the GED building, which takes any class from any grade, part-time, in the adult sessions. `adultSchedule(classes, daysPerWeek)` builds that schedule.
- **Moving up:** the bar is `MASTERY` (80%). `recordLesson`, `recordCheck` (pre-check, mid-unit check, end-of-unit assessment), `recordCourseFinal` and `recordPlacement` save results per family profile under `profileKey("advancement")`; retakes keep the best score. A unit is complete when its 36 lessons are done and the end-of-unit assessment is 80%+; a mid-unit check under 80% suggests review but blocks nothing. Passing the end-of-unit assessment before finishing the lessons tests out of the unit, and a course final of 80%+ (or testing out of every unit) tests out of the class. A grade is done when every class is complete or tested out, or when the grade placement assessment is 80%+ in every core subject. Read progress with `unitStatus`, `courseStatus`, `gradeStatus`, `nextStep(grade, subject)` and `gradesCanMoveTo(grade)`.

## Study tools and the classroom screen

```ts
import { Projector, deckFor } from "./schoolwork/homoleen-projector";
const pj = new Projector(document.createElement("canvas"), { onFrame: () => (screenTex.needsUpdate = true) });
const screenTex = new THREE.CanvasTexture(pj.canvas); // put on the classroom projector screen mesh
pj.load(deckFor(lesson)).play();
// while the NPC teacher performs script step i:
pj.followScript(i);
```

Workbook, textbook, songs and groups open in any element: `openWorkbook(el, lesson)`, `openTextbook(el, await dailyBook("3", "math"))`, `openSong(el, songForLesson(lesson))`, `openGroups(el, { learner, lesson, confirmParent })`. Pass `confirmParent` so a parent PIN is checked before a K-5 group request is approved.

## Checking it

```bash
npm install
npm run check      # type-check, every grade, unit and lesson is complete, and the study tools run on every lesson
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

## Homework, assignments and notes

`homoleen-homework.ts` works these out from the curriculum, so every lesson has them without extra data:

- **Textbook and workbook:** each grade and subject has one textbook and one workbook. `textbookRef(lesson)` gives the chapter (the unit), the section (the lesson's place in the unit, 1-36; 0 is the chapter opener) and two pages. `workbookRef(lesson)` gives one workbook page per lesson, numbered through the year (1-144).
- **Homework:** `homeworkFor(lesson)` sends the learner to the textbook section, then to the workbook page for the lesson's own task. K-2 homework is done with a grown-up.
- **Assignments:** `assignmentsFor(unitId)` gives a weekly assignment for each of the unit's 8 weeks (that week's workbook pages) and the unit project, or a study guide where the unit ends in a test only.
- **Note cues:** `noteCuesFor(lesson)` picks the key details to copy: the lesson's words to know, then its teaching points. `scriptWithCues(lesson)` marks every board step `note: true`, adds a "Write this down" board before the closing question, and has the teacher give the homework at the end. The projector and board can show any step with `note: true` with a write-this-down mark.
