# Plan: course documentation build (2026-12-11)

Source of truth: `.agent/notes/syllabus-research.md` (verbatim copy of the syllabus research). Decks are
written by other agents; this plan covers everything else.

1. `Livros/BOOKS.md` from `pdfinfo`/`pdffonts` (image-only scans flagged).
2. `Labs/qlib/` skeleton (C++20, header-only BS + Greeks, CTest test: parity + FD Greeks); build with
   cmake + MinGW g++, run ctest, delete the build dir. `Labs/requirements.txt`.
3. `rules/01_*`–`16_*` (fixed slugs), `rules/99_course_program.md`, adapt `rules/00_estilo_avaliacao.md`.
4. `Labs/README.md` + `Labs/lab-NN-<slug>/README.md` (goal, data + URL, tasks, numeric target, deliverable).
5. `Aula/COURSE.md`, `Map/class-plan.md`, `Map/books-index.md`, `Map/study-guide.md`, `README.md`.

Chapter numbers only as given (verified) in the syllabus file or checked from a TOC; otherwise by title.
