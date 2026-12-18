# Career lessons spec

One full lesson per career unit, written to `curriculum/lessons/careers/<course-id>.json`
(a JSON array, one object per unit of that course, in unit order). Units and courses come from
`curriculum/careers.json`. Check with `node tools/careers/check-lessons.mjs [course-id]`.

Each lesson is a teacher-led session the NPC instructor can perform, in the same shape as the K-12
anchor lessons (`curriculum/lessons/grade-*.json`), plus the career-only fields at the end.

| Field | Rule |
| --- | --- |
| `id` | `<unit id>-lesson`, e.g. `career-welding-u3-lesson` |
| `subject` | `"careers"` |
| `course` | the course id, e.g. `career-welding` |
| `unit` | the unit id, e.g. `career-welding-u3` |
| `title` | the unit's topic as a lesson title |
| `blurb` | one sentence: what the learner can do after |
| `intro` | 2-3 warm sentences the instructor says to open |
| `points` | 4-6 accurate teaching points, one sentence each |
| `examples` | 2-4 worked, concrete examples (numbers, real situations, step by step) |
| `glossary` | 3-8 terms, each a short plain definition |
| `whys` | 2-3 sentences on why each practice matters |
| `script` | 8-12 steps. Each step is one of `{ "say": "...", "mood": "smile|joy|thinking|serious", "gesture": "wave|point|clap|nod" }` (mood/gesture optional), `{ "ask": true }` (learner answers), or `{ "board": { "side": "left|right", "title": "...", "lines": ["...", "..."] } }`. Needs at least one `board` and two `ask` steps. |
| `quiz` | 4-5 questions `{ "q": "...", "c": ["...", "...", "...", "..."], "a": <index of correct choice> }`, four choices each, one clearly right, answer positions varied |
| `practice` | `{ "game": "<name>", "how": "<2-3 sentences: what the learner does in the minigame/sim and how it is scored>" }` |
| `live` | one sentence: what the AI instructor watches or coaches on camera in this unit's live session |
| `doTask` | `{ "task": "<a real-world task the learner does and photographs or films>", "minutes": <15-90>, "adultPresent": <true if fire, blades, heat, tools, animals, chemicals or driving are involved> }` |
| `homework` | 1-2 sentences |
| `wrap` | one sentence summary |
| `credentialLink` | optional: which exam topic this unit prepares for, in words |

Content rules:
- Accurate, current, US-based facts. No invented statistics, prices, laws or exam details. When a rule
  differs by state, say so instead of picking one.
- Never say Homoleen certifies, licenses or qualifies anyone. Say what a real exam covers.
- Safety first for hands-on units: name the protective gear and the adult or instructor needed.
- Health, legal, financial and counseling units teach general knowledge and when to see a licensed
  professional; they never give personal medical, legal or investment advice.
- Family, marriage and counseling units: respectful, mutual, no partner obeys the other; counseling
  and family workshops are skills, not therapy, and each mentions the 988 Suicide & Crisis Lifeline
  where distress comes up.
- Plain words, warm voice, short sentences. Explorer-friendly where the course has the explorer band.
