# NPCs and the curriculum

## explainLesson(lesson, text, rot = 0)

Answers a student's question from the lesson's own data, so a teacher NPC can reply without calling an AI model.

- **Takes:** a `LessonDef`, the student's words, and a rotation number (pass a counter so repeated questions get different points or examples).
- **Returns:** a reply string, or `null` when nothing in the lesson fits. On `null`, hand the question to the AI chat layer (the only time the API is used, per your design).
- **Matches, in order:** a glossary word in the question; confusion ("again", "lost", "don't get it") gives the next teaching point; "example" gives an example; "why" gives a reason; homework, video, test or quiz questions; thanks.

```ts
import { explainLesson, lessonById } from "./homoleen-curriculum";
const lesson = lessonById("g4-math-q3-l1")!;
const reply = explainLesson(lesson, studentText, npc.askCount++) ?? await askAiTeacher(lesson, studentText);
```

## Teaching a lesson

`lesson.script` is the teacher's performance, in order. Each step is one of:

- `{ say, mood, gesture }`: speak the line with that face and gesture (moods: neutral, smile, joy, frown, upset, frustrated, surprised, thinking, stern).
- `{ board: { side, title, lines } }`: write on the left or right board.
- `{ ask: true }`: pause for student answers.
- `{ read }`: point to a textbook page.

`lesson.quiz` gives the end-of-lesson check (`a` is the index of the right choice).

## Character parts and share codes

The four-slot part recipe, the age-based heights and head offset, and the 15-minute share codes belong to the NPC creator, not this repo. They live in homoleen-npc-share and the NPC creator kit (`npcs/creator-kit/` in the project files).
