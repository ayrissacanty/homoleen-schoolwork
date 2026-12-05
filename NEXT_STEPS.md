# Next steps for homoleen-curriculum.ts

Status as of Dec 5, 2026: a cloud run was started on the three tasks below. It was cancelled while it was still reading the repo, so it committed nothing. `homoleen-curriculum.ts` is unchanged from the four pushed chunks, and REMAINING.md and NPC.md do not exist yet.

## 1. Quick minimal fixes (not started)
- [ ] **Chunk seams.** Check the joins between the 4 pasted chunks for cut-off lines, duplicated lines, or unclosed brackets, braces, and template strings.
- [ ] **Syntax and type errors.** Run `npx tsc --noEmit homoleen-curriculum.ts` and fix only small errors like typos, missing commas, wrong quotes, and stray characters.
- [ ] **Duplicate declarations.** Remove any repeated `const`, `type`, or `function` that the chunk seams left behind.
- [ ] **Imports and exports.** Make sure every name that is used is imported or defined, and that the public API (for example `explainLesson`) is exported.
- [ ] **One commit per fix**, as requested. Don't change behaviour.

## 2. REMAINING.md (not written)
- [ ] Make a list of the larger issues the quick fixes intentionally leave alone, like refactors, missing features, and data gaps, without fixing them.
- [ ] For each one, add a short line saying what's wrong and roughly how big the job is.

## 3. NPC.md (not written)
- [ ] **explainLesson:** cover what it takes, what it returns, and how an NPC uses it to teach a lesson.
- [ ] **Four-slot part recipe:** explain the slots and how they map to Quaternius GLB parts, the CDC age-based heights, and the head offset.
- [ ] **Share-code format:** document the encoding and the 15-minute transfer-style expiry.
- [ ] **Loading and spawning a shared NPC:** walk through the steps from a share code to a spawned NPC, with a worked code example.

## Suggested order
First do the fixes, so the file compiles. Then write REMAINING.md, and then NPC.md, which should describe the fixed code.
