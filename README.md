# GET 301 Engineering Mathematics III

A study document covering the four lecture sets of GET 301 Engineering
Mathematics III, rebuilt into one worked, checked course book: linear algebra
and linear systems, analytical and solid geometry, eigenvalues and
eigenvectors, and coordinate transformation, with two closing chapters on
functions of several variables and on design, analysis and optimisation.

[Read the study guide (PDF)](GET301_Engineering_Mathematics.pdf) · [Editable LaTeX source](GET301_Engineering_Mathematics.tex)

## What is inside

- 70 A4 pages. The page count follows the material, not a target.
- Sixty worked examples, every one with a full solution, an independent second
  check and a boxed final answer.
- Six chapters, each opening with theory, then worked examples, then a formula
  sheet with a formula guide, an In-Betweens page of small facts, and a
  flashcard revision pass.
- Thirteen hand-drawn style figures: the determinant as an area, the line
  through two points, a circle, a cuboid, a cone, eigenvectors acting on the
  plane, level curves, a cost curve, a power curve, and the Cartesian, polar,
  cylindrical and spherical systems.
- Appendix A: practice examination questions with worked solutions.
- Appendix B: units, angles and conversions.
- Appendix C: the video and reference sources used.

Chapter map:

1. Matrices, Determinants and Linear Systems
2. Analytical and Solid Geometry
3. Eigenvalues and Eigenvectors
4. Coordinate Transformation
5. Functions of Several Variables
6. Applications to Design, Analysis and Optimisation

## Rebuild and check

With Tectonic, Python 3, matplotlib and poppler installed, run from the
repository root:

```sh
python3 scripts/make_figures.py
python3 /var/minis/skills/futia/scripts/course_build.py check GET301_Engineering_Mathematics.tex
python3 scripts/check_printed_values.py GET301_Engineering_Mathematics.pdf get301
```

The first command regenerates the thirteen figures into `figures/`. The second
compiles with Tectonic and runs the delivery gate: no dash separators, no
placeholder text, every Example carrying Solution, Check and Final answer in
order, every referenced figure embedded, no unresolved references, no overfull
boxes. The third checks that the nineteen registered numeric answers are
present in the compiled text.

Expected output ends with:

```
PASS, compile clean, no dashes, no placeholders, no boilerplate,
      references resolved, 13 figure(s) embedded
All 19 registered values for 'get301' found in GET301_Engineering_Mathematics.pdf.
```

The PDF in this repository is the built artifact, so it can be read without
rebuilding.

## Source and scope

Written for GET 301 Engineering Mathematics III, a 300 level engineering
mathematics course. The course material is four handwritten lecture sets, which
were transcribed page by page and rebuilt into the chapters above, plus a set of
typed notes for the two closing chapters. Every worked example from the lecture
sets is included and checked.

The document is independent study notes, not an official course publication.
The practice questions in Appendix A are drawn from the lecture assignments,
the tutorial questions and the typed notes, not from a past examination paper.
Numerical inputs in the optimisation examples are teaching values.

## Checks that were run

- Every worked example in the source lectures recomputed independently with
  numpy; two errors in the handwritten notes were found and corrected in the
  book (a midpoint endpoint and an adjoint sign), and an unfinished spherical
  conversion was completed.
- Every worked example in the book has a Check paragraph that reaches the same
  result by a different route: substitution back, trace and determinant
  invariants, reverse coordinate conversion, completing the square, AM-GM, or a
  second determinant expansion.

See `docs/VERIFICATION.md` for the full report.