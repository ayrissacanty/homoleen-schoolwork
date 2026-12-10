# What's still open

The four core subjects are complete for every grade K-12 (`npm run check` passes). These larger pieces are left on purpose.

| Item | What's missing | Size |
| --- | --- | --- |
| Gap module lessons | Done: all 18 modules are written, 24 lessons each, with a pre-check and checkpoint (`curriculum/lessons/gap-<module>.json`). M4 condenses the seven-unit middle school math gap course into 24 sessions; the longer scope map stays as the reference for extra time. Rebuild with `python3 tools/gap/build-gap.py . tools/gap/*.py` (every module file each time). | Done |
| Placement probes | Science and social studies need a 15-item probe each (gap map section 8). | Small |
| Electives by grade | Art, music, computer science, life skills and careers exist as lesson sets (`curriculum/electives.json`), not as grade-by-grade courses. The K-12 plan's choice 10 (arts, health and PE, world languages, computer science) is still open. | Medium |
| Teacher scripts in Drive | The 97 K-12 class scripts (PDFs in Google Drive, Homeschool AlleyWay channel) were not read into this repo. | Medium |
| Accelerated STEM pathway | Algebra I in grade 8 and the STEM syllabus courses are not wired in; the syllabus still has open choices. | Medium |
| Lesson pictures | Every lesson has a picture (`homoleen-visuals.ts`), and about a quarter of daily lessons have one drawn right from an example; the rest show a concept web. Reading and social studies examples that are plain sentences have no picture yet. `videos` stay empty. | Medium |
| Synced groups | Study groups work on one device (family profiles). Players on other devices need a `GroupStore` on the campus live-play backend. | Small |
| Labs | Imported lessons keep their `lab` references, but the lab games themselves live in unify-academy-complete (`labs.ts`, which needs three.js). | Medium |
