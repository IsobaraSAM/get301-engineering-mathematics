# GET 301, Stage 1 document inventory

Built 2026-12-18. Every fact below was read from the uploaded file itself.

## Uploaded files

| File | sha256 (first 16) | What it is | Size | Pages |
|---|---|---|---|---|
| shared-0eb5f9d0.pdf | 768f37aa19ae9e0f | GET 301 ENGINEERING MATHEMATICS III, Linear Algebra | 12.7 MB | 17 |
| shared-4f0844d5.pdf | 7de8c72de457d15d | GET 301 Analytical and Solid Geometry | 4.2 MB | 7 |
| shared-eb92e3f9.pdf | bc1cbcc931bc2f16 | Eigenvalues and Eigenvectors | 8.8 MB | 11 |
| shared-f5a49fd0.pdf | c08aee6d0353b8ec | Coordinate Transformation | 3.4 MB | 7 |
| shared-82bf3540.docx | 6bda0ebf4a39d876 | Four typed expanded lecture notes (see below) | 66 KB | 1624 md lines |
| Pasted_20261218-101452-8f7075cb.txt | b9184ae9fc329e69 | The FUTIA project brief, 19,017 B. The second paste (64b0e793) is byte identical. | | |

All four PDFs are CamScanner scans of handwritten lined-paper notes (one page image per
sheet, 2100 x 3000 px, plus a CamScanner logo image). They carry no text layer.

## How the reading was done (what markitdown returned)

- markitdown 0.0.2 on the docx: 55,545 chars, headings and bullets intact. Good.
- markitdown 0.0.2 on the four PDFs: 91 to 221 chars each, and every one of those chars is
  the word "CamScanner", once per page. The doc-to-markdown skill already warns PDFs are
  lossy; for a scanned handwritten PDF markitdown returns nothing but the watermark.
- pdftotext -layout on the same PDFs: 132 to 204 chars, same story.
- Recovery path used: pdftoppm -r 150 -> 42 page JPEGs, tesseract 5.5.0 -l eng --psm 6 on
  every page (handwriting OCR is poor), then a vision transcription of all 42 pages through
  minis-model-use (deepseek-v4.1-flash, image input) with a page-by-page prompt asking for
  Markdown, LaTeX for maths, nothing added. Output per page in evidence/ocr_pages/, joined
  per PDF as evidence/shared-<id>.ocr.md.
- Vision transcription is a reading aid, not a faithful facsimile. It dropped a few marks
  and misread three numbers that were checked against the page images (see gaps below).

## PDF 1. GET 301 ENGINEERING MATHEMATICS III (17 pages)

Title line on page 1: "Linear Algebra; Elements of Matrices, Determinants, Inverse of
Matrices, Theory of Linear Equations, Eigenvalues and Eigenvectors".

Page map:

| Page | Content |
|---|---|
| 1 | What is a matrix, general form a_ij, m x n order |
| 2 | Order examples, elements and a_ij, types 1 to 2 (row, column) |
| 3 | Types 3 to 7: rectangular, square, zero, diagonal, identity |
| 4 | Equal matrices, number of elements m x n, positions of elements |
| 5 | Properties of matrix elements, addition of matrices (example 13) |
| 6 | Subtraction, scalar multiplication, examples 15 and 16 |
| 7 | Multiplication of two matrices (conformability 2x3 by 3x2), worked example AB and prompt for BA |
| 8 | BA worked, AB != BA note, transpose with two examples |
| 9 | Determinant 2x2, determinant 3x3 expansion, cofactors, singular matrix |
| 10 | Determinant 3x3 example (=150), exercise, five properties of determinants |
| 11 | Adjoint of a square matrix, cofactor worked example (3x3) |
| 12 | Cofactor matrix C, C transpose as adjoint, inverse definition, inverse of 2x2 |
| 13 | Inverse 2x2 example, inverse 3x3 worked (det 45, adjoint), |
| 14 | Inverse 3x3 result, five-step derivation method, exercise, symmetric matrix |
| 15 | Solution of simultaneous equations AX = B, inverse matrix method, 3x3 example set up |
| 16 | Cofactors and adjoint for that system, X = A^-1 B |
| 17 | System solution (2, 3, -4), 2x2 exercise, five applications of matrices |

Depth judgment: definitions are clear but compressed. Each idea gets one example and no
discussion of why a rule holds (why |AB| = |A||B|, why the adjoint formula works, what a
singular matrix means geometrically, determinant as area or volume). No Gaussian
elimination, no Cramer's rule, no rank, no linear independence, no vector spaces beyond
the title line. The 3x3 inverse is by cofactors only, one example. Plenty of room to expand.

## PDF 2. GET 301 Analytical and Solid Geometry (7 pages)

| Page | Content |
|---|---|
| 1 | Geometry, analytical geometry, solid geometry definitions; 2D distance formula and example A(2,3) B(5,7) = 5; midpoint |
| 2 | Midpoint example P(-4,4) Q(3,-2) worked to (1,1); slope formula and example (1,2) (4,8) = 2 |
| 3 | Point-slope form and example y = 3x + 2; two-point form worked (2,1) (4,5) |
| 4 | Two-point finish y = 2x - 3; equation of a circle, example centre (2,-1) r = 3; collinearity of points, example |
| 5 | Collinearity finish; intersection of two lines, x + 2y = 5 and 3x - y = 1 by substitution |
| 6 | Intersection answer (1,2); solid geometry: 3D distance formula, example A(1,2,3) B(4,6,9) = sqrt 61; volume of a cuboid, 5 x 3 x 4 = 60 cm3 |
| 7 | Volume of a right circular cone, r = 3, h = 7, V = 66 cubic units |

Depth judgment: formula plus one example each, no derivation, no perpendicular and
parallel line conditions, no angle between lines, no conic sections beyond the circle, no
sphere, cylinder, pyramid or frustum, no surface area, no planes in 3D.

## PDF 3. Eigenvalues and Eigenvectors (11 pages)

| Page | Content |
|---|---|
| 1 | Ax = lambda x, trivial solution x = 0, eigenvalues (characteristic values, latent roots), eigenvectors (characteristic vectors), expansion to n equations |
| 2 | Rearranged system, matrix form, (A - lambda I)x = 0, unit matrix note, characteristic determinant, characteristic equation |
| 3 | Degree n polynomial remark; example 1: 2x2 [[5,3],[3,5]], set up equations |
| 4 | Characteristic equation lambda^2 - 10 lambda + 16 = 0, lambda = 2 and 8, eigenvector set up |
| 5 | Substitution lambda = 2 gives 3x1 + 3x2 = 0, lambda = 8 gives -3x1 + 3x2 = 0, x1 = 1 gives x2 = -1, first eigenvector |
| 6 | Eigenvector for lambda = 8 is (1, 1); conclusion; note on choice of x1 = 1 |
| 7 | Example 2: 3x3 [[1,2,1],[6,-1,0],[-1,-2,-1]], characteristic determinant, -lambda^3 - lambda^2 + 12 lambda = 0, lambda = 0, -4, 3 |
| 8 | Rewritten system, lambda = 0 equations, x1 = 1, x2 = 6, x3 = 13 |
| 9 | Eigenvector (1,6,-13); lambda = -4 equations, x2 = -2, x3 = -1 |
| 10 | Second eigenvector (1,-2,-1); lambda = 3 equations, x2 = 3/2, x3 = -1 |
| 11 | Third eigenvector (1, 3/2, -1); assignment: three matrices (2x2 and two 3x3) |

Depth judgment: the method is shown well, the meaning is not. No geometric picture of
what an eigenvector is, no discussion of repeated or complex eigenvalues, no symmetric
matrix shortcut, no Cayley-Hamilton, no diagonalisation, no applications. Assignment
matrices never solved in the notes.

## PDF 4. Coordinate Transformation (7 pages)

| Page | Content |
|---|---|
| 1 | Coordinate system definition; four types; Cartesian system, diagram; distance from origin and between two points |
| 2 | Polar coordinates, diagram, x = r cos theta, y = r sin theta, r and theta inverse; cylindrical definition, rho, phi, z |
| 3 | Cylindrical diagram, conversions; spherical definition r, theta, phi, diagram; spherical to Cartesian |
| 4 | Cartesian to spherical; example 1 polar (6, 5pi/6) to Cartesian (-5.196, 3); example 2 (6,8) to polar |
| 5 | Example 2 finish (10, 53.13 deg); example 3 cylindrical (5, pi/4, 3) to Cartesian; example 4 (6,4,5) to cylindrical starts |
| 6 | Example 4 finish (sqrt 52, 33.69 deg, 5); example 5 (3,3,3 sqrt 2) to spherical, (6, 45 deg, 45 deg) |
| 7 | Example 6 spherical (4, pi/6, pi/3) to Cartesian, started and not finished on the page |

Depth judgment: conversions only, no Jacobian, no volume elements, no integration, no
why the angles are defined the way they are, and example 6 stops mid substitution.

## DOCX. Four typed expanded notes (1624 md lines)

This is a typed, already-expanded set of four lecture notes. It is NOT a transcript of the
four PDFs. Its topics overlap two of them and add two the PDFs do not contain:

1. Applications to Design, Analysis and Optimization. Sections 3.0 to 13.0: engineering
   design, analysis, optimization, differentiation, integration, differential equations,
   linear algebra, optimization with derivatives (worked example on cost), electrical
   applications (power loss, max power transfer), mechanical and civil, design
   constraints, review questions, assignment, references.
2. Eigenvalues and Eigenvectors of Tensors. Sections 3.0 to 20.0: scalars, vectors,
   matrices, tensors, characteristic equation, 2x2 and 3x3 examples, symmetric tensors,
   principal values and directions, transformation and diagonalisation, invariants,
   engineering applications (stress, strain, vibration, electrical, power, thermal).
3. Solid Geometry: Polar, Cylindrical and Spherical Coordinates. Sections 3.0 to 19.0:
   3D Cartesian, polar, cylindrical, spherical, comparison table, Jacobian, multiple and
   triple integration in cylindrical and spherical, standard formulae, engineering
   applications, review questions, worked solutions, references.
4. Year Three Engineering Mathematics: Elements of Functions of Several Variables and
   Surface Variables. Sections 2.1 to 21: functions of two and three variables, domain,
   range, level curves, surface representations, limits and continuity, partial
   derivatives, total differential, gradient, directional derivative, tangent plane,
   normal, chain rule, worked solutions, assignment.

## Gaps and errors found while reading

Source errors (confirmed against the page image, and by recomputation in
checks/check_source_examples.py):

1. Geometry page 2: the midpoint example states P(-4, 4) then substitutes x1 = -1. With
   P(-1, 4) the answer (1, 1) is right; with P(-4, 4) the midpoint is (-0.5, 1).
2. Linear algebra page 12: the adjoint of the cofactor exercise is written with entry
   (3,3) = 10. The cofactor is -10 (page 13 has it right), and adj(A)*A = 45I only holds
   with -10.
3. Eigenvalues page 11: the third eigenvector is written (1, 2/2, -1) by the transcriber.
   The page image shows 3/2, which is the correct value for lambda = 3.

Incomplete or missing in the sources:

4. Coordinate transformation page 7: example 6, spherical to Cartesian for (4, pi/6,
   pi/3), stops after x = 4 sin(pi/6) cos(pi/3). The value is x = 1, y = sqrt 3,
   z = 2 sqrt 3 (checked: r = 4, theta = 30 deg, phi = 60 deg).
5. Linear algebra page 7: B times A is left as a question mark on the page. It is defined
   (3x1 times 2x3 gives a 3x3 matrix) and has not been done anywhere in the notes.
6. Eigenvalues: the three assignment matrices are given without answers.
7. Linear algebra: the exercise determinant and the two inverse exercises are given
   without answers.
8. No past question papers were uploaded, so the PQ proof step of the FUTIA workflow has
   nothing to start from.
9. The 705-page reference PDF named in the brief was not uploaded and is not on the
   device. Its systematic page-mapping has not been done.
10. The brief asks for one unified PDF over the four PDFs. The docx covers a different
    four (optimization, tensors, solid geometry, several variables). Whether the docx is
    part of this build or a sample from an earlier course is not stated anywhere in the
    uploads.
