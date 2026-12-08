# Writing gap module lessons

A gap module (`curriculum/gap-modules.json`) runs 8 weeks of three 40-minute sessions, so it has **24 lessons**. It sits in the intervention block and the extra period, not the grade calendar, so its lessons have no unit.

## Files

- `curriculum/lessons/gap-<module id>.json`: the module's 24 lessons in session order.
- The module's entry in `curriculum/gap-modules.json` gets `weeks`, `sessionsPerWeek`, `minutes`, `weekPlan` (one line a week), `preCheck` (5 to 8 items, each naming the lesson it places a learner into), `preCheckRule`, `checkpoint` (items and an 80% pass bar), `file` and `lessons` (the 24 ids).
- Source data lives in `tools/gap/<module>.py`; `python3 tools/gap/build-gap.py . tools/gap/m3.py tools/gap/e1.py` writes both files. Edit the source and rebuild rather than editing the JSON by hand.

## One lesson

The daily lesson format (`tools/DAILY_LESSONS.md`), with these differences:

- `id` is `gap-<module>-w<week>s<session>`, for example `gap-m3-w2s3`; `module`, `week` and `session` replace `unit` and `day`.
- `misconception`: the common wrong answer for the day and what the teacher says back. The script speaks it after the learners try.
- Script, built by the tool: hook, board with the teaching points, a worked example, the learners' turn, an ask, the answer, the misconception reply, the wrap.

`npm run check` checks every module that has lessons.
