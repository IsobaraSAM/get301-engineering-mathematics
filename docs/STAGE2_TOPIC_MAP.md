# GET 301, Stage 2 topic map

Page numbers are the page numbers written on the source sheets (and the index of the
per-page transcript files). "Depth" is what the source actually contains, not what the
syllabus implies. "Expand" is where the FUTIA three part framework (what it is, how it is
applied, calculations) has room to go deeper.

## A. GET 301 Engineering Mathematics III, Linear Algebra (17 pages)

| Id | Topic | Source pages | Depth in source | Expand |
|---|---|---|---|---|
| A1 | Matrix: definition, notation, order, element a_ij, number of elements | 1-2, 4-5 | Definition, examples, order examples | Meaning of m x n, matrix as a table and as a linear map, when two matrices are equal, why positions matter |
| A2 | Types of matrices | 2-4, 14 | Row, column, rectangular, square, zero, diagonal, identity, symmetric | Full classification in one table; symmetric and skew-symmetric; upper and lower triangular; transpose of each; scalar multiple and partition |
| A3 | Addition, subtraction, scalar multiplication | 5-6 | Rule plus one example each | Closure, commutativity, associativity, zero matrix, additive inverse, why conformability is required |
| A4 | Matrix multiplication | 7-8 | Conformability rule, general 2x3 by 3x2 form, two worked examples, AB != BA | Inner dimension rule, row by column recipe, powers of a matrix, identity as multiplicative unit, transpose of a product |
| A5 | Transpose | 8 | Definition and two examples | Properties (A^T)^T, (AB)^T = B^T A^T, symmetric and skew-symmetric |
| A6 | Determinant 2x2, 3x3, cofactors | 9-10 | Formula, cofactor signs, worked 3x3 = 150, exercise | Meaning as area and volume, expansion by any row, why sign checkerboard, minors, determinant zero and singularity |
| A7 | Properties of determinants | 10 | Five properties stated | Proof of |AB| = |A||B|, row operations effect, triangular determinant = product of diagonal |
| A8 | Adjoint of a matrix | 11-12 | Definition, cofactor matrix worked, adjoint = C transpose | The 2x2 adjoint shortcut, why A adj(A) = |A| I, cofactor sign mistakes |
| A9 | Inverse of a matrix, 2x2 and 3x3 | 12-14 | Formula, inverse 2x2 example, inverse 3x3 worked (det 45), five step method, two exercises | Existence condition det != 0, uniqueness, inverse of products, using row reduction as a second method, checking A A^-1 = I |
| A10 | Solution of simultaneous equations by matrix inverse | 15-17 | AX = B, X = A^-1 B, one 3x3 worked system (2, 3, -4), one 2x2 exercise | Geometric meaning of unique, no and infinite solutions; Cramer's rule as a check; Gaussian elimination comparison |
| A11 | Applications of matrices | 17 | Five listed | Computer graphics transformations (rotation, reflection, scaling), circuit mesh analysis, structural stiffness, economics, cryptography, population models |

## B. GET 301 Analytical and Solid Geometry (7 pages)

| Id | Topic | Source pages | Depth in source | Expand |
|---|---|---|---|---|
| B1 | Distance between two points in 2D | 1 | Formula and one example | Derivation from Pythagoras, distance as metric, locus of constant distance |
| B2 | Midpoint of a line segment | 1-2 | Formula and one example (with a coordinate slip in the source) | Derivation from averaging, section formula, centroid |
| B3 | Slope of a line | 2 | Formula and one example | Slope as rate of change, tan of inclination, parallel and perpendicular conditions |
| B4 | Equation of a line: point slope, two point | 3-4 | Two forms, one worked example each | General form, intercept form, parallel and perpendicular lines, distance from a point to a line |
| B5 | Equation of a circle | 4 | Standard form, one example | General form, completing the square, centre and radius, circle through three points |
| B6 | Collinearity of points | 4-5 | Definition by equal slopes, one example | Determinant (area) test, collinearity in 3D |
| B7 | Intersection of two lines | 5-6 | Substitution worked example | Parallel and coincident cases, determinant condition, intersection of three lines |
| B8 | Distance in 3D space | 6 | Formula and one example | Direction cosines, unit vector, distance from a point to a plane |
| B9 | Volume of a rectangular prism | 6 | Formula and one example | Surface area, diagonal of a cuboid |
| B10 | Volume of a right circular cone | 7 | Formula and one example | Cone from cylinder relation, frustum, sphere, cylinder, pyramid, hemisphere |

## C. Eigenvalues and Eigenvectors (11 pages)

| Id | Topic | Source pages | Depth in source | Expand |
|---|---|---|---|---|
| C1 | Ax = lambda x, trivial and non-trivial solutions | 1 | Definition, names (characteristic values, latent roots, characteristic vectors) | Geometric picture (stretching, reflecting, rotating vectors), why x = 0 is trivial |
| C2 | Derivation of (A - lambda I) x = 0 and the characteristic equation | 1-3 | Full algebraic derivation | Why the identity matrix appears, what the determinant zero condition means, degree n polynomial, sum and product of eigenvalues |
| C3 | 2x2 eigenvalue and eigenvector example | 3-6 | Full worked example [[5,3],[3,5]], lambda 2 and 8, eigenvectors (1,-1) and (1,1) | Trace and determinant shortcut, repeated eigenvalues, complex eigenvalues (rotation matrix) |
| C4 | 3x3 example | 7-11 | Full worked example [[1,2,1],[6,-1,0],[-1,-2,-1]], lambda 0, -4, 3, three eigenvectors | Cubic characteristic equation, choosing x1 = 1 and when that fails, normalising an eigenvector |
| C5 | Eigenvalues of symmetric matrices | none | Not in the PDF (the docx covers tensors) | Real eigenvalues, orthogonal eigenvectors, principal axes |
| C6 | Diagonalisation, invariants | none | Not in the PDF | Similarity, diagonal form, Cayley-Hamilton, trace = sum of eigenvalues, determinant = product |
| C7 | Engineering applications | none | Not in the PDF | Principal stresses, natural frequencies, stability, Markov chains, power iteration |
| C8 | Assignment | 11 | Three matrices, no answers | Worked solutions, check every eigenpair by multiplication |

## D. Coordinate Transformation (7 pages)

| Id | Topic | Source pages | Depth in source | Expand |
|---|---|---|---|---|
| D1 | Coordinate system, Cartesian 3D | 1 | Definition, diagram, distance formulas | Right handed system, octants, coordinate surfaces |
| D2 | Polar coordinates | 2 | Definition, diagram, conversion both ways | Why polar, area element, polar curves (cardioid, rose, spiral) |
| D3 | Cylindrical coordinates | 2-3 | Definition, diagram, conversion both ways | Constant surfaces (cylinder, half plane, plane), volume element |
| D4 | Spherical coordinates | 3-4 | Definition, diagram, theta as polar angle from +z, phi azimuthal, conversions | Physics convention (r, theta, phi) against mathematics convention, ranges of each angle |
| D5 | Conversion worked examples | 4-7 | Five complete examples and one incomplete (example 6, page 7) | Finish example 6 (sqrt 3, 3, 2 sqrt 3), quadrant care in arctan, common angle errors |
| D6 | Jacobian and volume elements | none | Not in the PDF (docx covers them) | Jacobian determinants, rho in cylindrical, r^2 sin theta in spherical |
| D7 | Multiple integration in these systems | none | Not in the PDF | Triple integrals over cylinders, cones, spheres |

## E. The docx, four typed expanded notes (1624 md lines)

| Id | Topic | Sections | Already expanded | Still open |
|---|---|---|---|---|
| E1 | Applications to design, analysis and optimisation | 3.0 to 13.0 | Differentiation, integration, ODEs, linear algebra, cost minimisation, power loss, max power transfer, constraints, review questions, assignment | Overlaps the optimisation work; it is not one of the four PDFs |
| E2 | Eigenvalues and eigenvectors of tensors | 3.0 to 20.0 | Scalars to tensors, principal values and directions, invariants, engineering applications, worked solutions | It is the tensor treatment of the PDF 3 material |
| E3 | Solid geometry: polar, cylindrical, spherical | 3.0 to 19.0 | Coordinate systems, Jacobian, multiple and triple integrals, formulae, review questions | Overlaps PDF 4 and extends it |
| E4 | Functions of several variables and surface variables | 2.1 to 21 | Limits, continuity, partial derivatives, total differential, gradient, directional derivative, tangent plane, normal, chain rule, solutions | Not present in any of the four PDFs |

## F. Coverage verdict

The four PDFs share the same course code, GET 301, and read as four different lecture
sets of one engineering mathematics course: linear algebra, analytic and solid geometry,
eigenvalue theory, coordinate transformations. Together they leave thin: derivation,
applications, worked practice, past questions. The docx is already an expanded treatment
of four topics, two of which (E2, E3) match the PDFs and two of which (E1, E4) do not.
