# Writing daily lessons

Every unit runs 8 teaching weeks of 5 class days = 40 days. Four days are checkpoints, so each unit has **36 daily lessons**:

| Week | Days that are lessons | Checkpoint days |
| --- | --- | --- |
| 1 | 2, 3, 4, 5 | day 1: pre-check |
| 2, 3 | 1-5 | |
| 4 | 1, 2, 3, 4 | day 5: mid-unit check |
| 5, 6, 7 | 1-5 | |
| 8 | 1, 2, 3 | day 4: review, day 5: end-of-unit assessment |

36 lessons a unit, 144 a year per subject, is the usual load for a course that meets every school day (about 180 days, less diagnostic, benchmark and assessment days), which is how the K-12 plan schedules every subject.

## File

`curriculum/lessons/daily/g<grade>-<subject>.json` (grade `k`, `1` ... `12`; subject `math`, `ela`, `science`, `history`): a JSON array of the 144 lessons for that grade and subject, 36 per unit, in calendar order. Write it with a node or python script so the JSON is valid.

## One lesson

```json
{
  "id": "g3-math-q2-w2d3",
  "subject": "math", "grade": "3", "grades": "3", "band": 1,
  "unit": "g3-math-q2", "week": 2, "day": 3,
  "standards": ["3.OA.5"],
  "title": "The commutative property: turn it around",
  "blurb": "Why 4 x 6 and 6 x 4 make the same product.",
  "intro": "Warm-up the teacher reads out, 1-2 sentences.",
  "points": ["3-5 teaching points"],
  "examples": ["2-3 worked examples"],
  "practice": "The independent or group task for the day.",
  "wrap": "1-2 sentence summary.",
  "homework": "One short task (K-2 may say 'Share with a grown-up: ...').",
  "glossary": { "term": "definition (2-5 words)" },
  "whys": ["1-3 short reasons"],
  "pics": [], "videos": [],
  "script": [
    { "say": "...", "mood": "smile", "gesture": "wave" },
    { "board": { "side": "left", "title": "...", "lines": ["...", "..."] } },
    { "ask": true }
  ],
  "quiz": [ { "q": "Exit ticket question", "c": ["choice", "choice", "choice"], "a": 0 } ],
  "source": "homoleen-schoolwork daily"
}
```

Rules:
- `id` is `<unit id>-w<week>d<day>`; `week` and `day` follow the table above, so a unit has exactly these 36 ids.
- The lessons of a week teach that week's line of the unit's `weekPlan` (in `curriculum/grades/grade-<g>.json`), in a sensible day-by-day order, and together cover the unit's objectives and standards. `standards` lists the codes the lesson teaches (a subset of the unit's).
- Script: 5-8 steps, at least 1 board step and 1 ask step. Moods: neutral, smile, joy, thinking, surprised, stern. Gestures: wave, point, clap.
- Quiz: 2-3 exit-ticket questions; `a` is the index of the right choice. Check every answer key, number, date and fact.
- Write for the grade: short sentences and concrete objects in K-2, worked steps in 3-8, course-level depth in 9-12.
- Original text only; no copied passages from published books.
