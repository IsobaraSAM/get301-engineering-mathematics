# GET 301 build, verification report (2026-12-18)

Deliverable: /var/minis/shared/projects/get301/doc/get301.pdf
70 pages, A4, 1,513,796 bytes, sha256 aa18a5f39622ab05 (the timestamp inside a rebuild changes the hash; the page content is the same).
Source: doc/get301.tex, assembled from head.tex and body.tex, ch2.tex to
ch7.tex, end.tex by `cat`; figures in doc/figures, generator in
doc/scripts/make_figures.py.

## Automated gate (course_build.py check)

PASS. Compile clean (tectonic 0.17.0, no TeX error lines, no undefined
references), no dash separators, no placeholders, no template fields, every
Example has Solution, Check and Final answer in that order, only the two
allowed tcolorboxes, one accent colour definition, no accent on body text,
13 raster figures referenced and all 13 embedded, no unresolved ??, no
first-person sentence start, no overfull boxes (0 in the final log; 16
underfull warnings remain, all inside narrow table columns).

## Structure

Front matter: title page, table of contents, preface and conventions.

1. Matrices, Determinants and Linear Systems
2. Analytical and Solid Geometry
3. Eigenvalues and Eigenvectors
4. Coordinate Transformation
5. Functions of Several Variables
6. Applications to Design, Analysis and Optimisation
Appendix A. Practice Examination Questions
Appendix B. Units, Angles and Conversions
Appendix C. Video and Reference Sources

## Where the content comes from

- Chapters 1 to 4 follow the four uploaded lecture PDFs, page by page (see
  STAGE1_INVENTORY.md and STAGE2_TOPIC_MAP.md). Every worked example in
  those PDFs is included and checked.
- Chapter 4 section on the Jacobian and the integration examples extend the
  coordinate material with the docx notes.
- Chapters 5 and 6 follow the docx typed notes (functions of several
  variables; applications to design, analysis and optimisation).
- The eight video sources listed in Appendix C are from the monid lane
  (SOURCES.md); every URL and title is as returned by monid.
- Extra depth added where the PDFs were thin: distance from a point to a
  line and to a plane, direction cosines, diagonalisation of symmetric
  matrices, invariants, repeated and complex eigenvalues, Cramer's rule.

## Arithmetic verification

Every worked example in the book has a Check paragraph that recomputes the
result by a second route, and the source examples were also recomputed in
checks/check_source_examples.py with numpy: 34 checks OK, 2 flagged. Both
flags are errors in the original handwritten notes and are corrected in the
book:

1. Geometry page 2: notes write P(-4, 4) then use x1 = -1. The book uses
   P(-1, 4), which gives the stated midpoint (1, 1).
2. Linear algebra page 12: the adjoint entry (3, 3) is written 10; the
   cofactor is -10 and the book uses -10 (as page 13 of the notes does).
3. Eigenvalues page 11: the transcript read (1, 2/2, -1); the page image
   shows 3/2, and the book uses (2, 3, -2) for lambda = 3.
4. Coordinate transformation page 7: example 6 stops at x = 4 sin(pi/6)
   cos(pi/3); the book finishes it as (1, sqrt3, 2 sqrt3).

Every second method named in a Check is one of: direct substitution back
into the defining equation; trace and determinant invariants for
eigenvalues; reverse coordinate conversion; completing the square for
quadratic optima; AM-GM for the power maximum; direct substitution of t for
the chain rule; a second determinant expansion; or multiplication back to
the identity matrix.

## Printed-values registry

doc/scripts/check_printed_values.py holds a get301 registry of 19 literal
answers (150, 45, 122, 94, 66, 113.10, 5.196, 53.13, 33.69, 3.535, 54.74,
19.80, 4.4, 1250, 68, 5.66, 19, 11, 36). All 19 found in the compiled PDF.

## What is still open, outside the PDF

1. The 705 page reference PDF named in the brief is not on the device, so
   the systematic page mapping of that book was not done.
2. No past question paper was uploaded. Appendix A is a practice set built
   from the lecture assignments, tutorial questions and the docx exercises,
   not a claimed past paper. A web search for GET 301 papers returned
   Indian university papers and a UNIOSUN practice site; no Nigerian past
   paper file was verified.
3. The docx uses the physics convention (rho, phi, theta) with phi polar,
   while the lecture PDFs use theta polar. The book follows the lecture
   PDFs and states the difference in a Remark at the end of Chapter 4.
