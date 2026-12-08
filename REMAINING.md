# What's still open

The four core subjects are complete for every grade K-12 (`npm run check` passes). These larger pieces are left on purpose.

| Item | What's missing | Size |
| --- | --- | --- |
| Gap module lessons | M1, M2, M3, M5 and E1 are written: 24 lessons each, with a pre-check and checkpoint (`curriculum/lessons/gap-<module>.json`). M4 is the existing middle school math gap course, which still needs converting to this format. E2 to E5, S1 to S4 and SS1 to SS4 have no lessons yet. Build with `python3 tools/gap/build-gap.py . tools/gap/*.py` (every module file each time). | Medium per module |
| Placement probes | Science and social studies need a 15-item probe each (gap map section 8). | Small |
| Electives by grade | Art, music, computer science, life skills and careers exist as lesson sets (`curriculum/electives.json`), not as grade-by-grade courses. The K-12 plan's choice 10 (arts, health and PE, world languages, computer science) is still open. | Medium |
| Teacher scripts in Drive | The 97 K-12 class scripts (PDFs in Google Drive, Homeschool AlleyWay channel) were not read into this repo. | Medium |
| Accelerated STEM pathway | Algebra I in grade 8 and the STEM syllabus courses are not wired in; the syllabus still has open choices. | Medium |
| Study mode | The README's desk/study UI state and save format are not built; `homoleen-browser.ts` is the starting point and saves go through `profileKey()`. | Medium |
| Lesson images and video | `pics` and `videos` are empty on new lessons; campus figures (`sources/campus/textbook_fig.js`) are only linked from imported campus lessons. | Medium |
| Labs | Imported lessons keep their `lab` references, but the lab games themselves live in unify-academy-complete (`labs.ts`, which needs three.js). | Medium |
