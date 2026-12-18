# AGENT.md, read this before touching GET 301

Handoff written at the end of the build session, 2026-12-18. Everything stated
here was verified in that session; where something is open it says so.

## What this project is

A study document for GET 301 Engineering Mathematics III, built from four
handwritten lecture sets and a set of typed notes. Repository:
`https://github.com/IsobaraSAM/get301-engineering-mathematics`.
Working copy on the phone: `/var/minis/shared/projects/get301/repo/get301`.

Accent colour: deep teal `1F4747`. The document is independent study notes, not
an official publication, and the title page says so.

## Current state

- PDF `GET301_Engineering_Mathematics.pdf`, 70 pages, 13 figures.
- Gate: `course_build.py check GET301_Engineering_Mathematics.tex` PASS.
- Printed values: 19 of 19 registered answers found.
- Canonical source is `GET301_Engineering_Mathematics.tex` at the repository
  root. Edit that file directly. The chapter parts under
  `/var/minis/shared/projects/get301/doc/source-parts/` are an archive, not a
  build input; do not regenerate the canonical file from them.

## Build commands

```sh
python3 scripts/make_figures.py
python3 /var/minis/skills/futia/scripts/course_build.py check GET301_Engineering_Mathematics.tex
python3 scripts/check_printed_values.py GET301_Engineering_Mathematics.pdf get301
```

## Structure

1. Matrices, Determinants and Linear Systems
2. Analytical and Solid Geometry
3. Eigenvalues and Eigenvectors
4. Coordinate Transformation
5. Functions of Several Variables
6. Applications to Design, Analysis and Optimisation
Appendix A. Practice Examination Questions
Appendix B. Units, Angles and Conversions
Appendix C. Video and Reference Sources

## Traps, each measured on this device

1. The scaffold's title-page TikZ corner brackets use `--`, which the dash gate
   flags even though it is code. The brackets were removed; do not restore them
   without rewriting the paths without `--`.
2. A long `\chapter` title overfulls at `\Huge`. Break it with `\\`.
3. Every `\begin{example}` must contain `\Solution`, `\Verify` and
   `\begin{finalanswer}` in that order before the next example, or the gate
   fails. This applies in the appendix too.
4. Do not write a hyphen between separate math spans, as in `$3$-$4$-$5$`; the
   dash gate reads it as a spaced separator. Write `$3,4,5$`.
5. p-column tables overfull easily. `\small` plus split displays fixed them.
6. Tectonic's bundle is already cached on this phone; compiles take seconds.
   The skill's 10 to 15 minute warning applies only to a rebuilt rootfs.
7. The GitHub token lives only in the app environment as `GH_TOKEN`. Never write
   it to a file, the repo or the PDF.

## Content rules

1. No production commentary inside the PDF: no source-not-found, no missing,
   no placeholder, no editorial bracket. A gap in the source material is
   reported to the owner in chat, not written into the book.
2. Every numeric result gets a second, independent check stated in the Check
   paragraph.
3. Every diagram counts only after it has been looked at in the rendered PDF.
4. No filled colour boxes, one accent colour, accent never on body text.
5. No institutional branding; the title page states the notes are independent.

## Open items

- The 705 page reference PDF named in the original brief is not on the device.
  Its page mapping is undone.
- No past paper was uploaded. Appendix A is a practice set from the assignments
  and tutorial questions, not a claimed past examination.
- Sixteen underfull box warnings remain inside narrow table columns. There are
  no overfull boxes. They are cosmetic.
- The docx notes use the physics spherical convention (phi polar); the book
  follows the lecture convention (theta polar) and states the difference in a
  Remark at the end of Chapter 4.