# GET 301 source register, monid lanes

## How the monid lane ran, 2026-12-18

`monid --version` 0.2.0, logged in as isobarasam. `monid balance` returns $0.00 USD, so
every call went to the free tier of the sft provider (`/free/youtube/search` and
`/free/youtube/transcript`, $0/call, 50 per hour, 200 per day shared across the sft free
endpoints). All 10 searches and 22 of 23 transcripts succeeded on the first attempt;
one transcript returned provider error 503 (rowWM-MijXU). Raw JSON in this folder:
`search_01.json` to `search_10.json` (8 videos each, 80 videos), `tr_<videoId>.json`
(time stamped segments plus full text).

Not used for this pass, because the balance is $0 and they charge per call:
mrscraper /youtube/transcript $0.0005, scrapecreators /youtube/video-transcript
$0.00188, anyapi /youtube.video_transcript $0.00047 to $0.0096, serpapi $0.015.
All would need the wallet topped up.

## Searches run

| File | Query |
|---|---|
| search_01 | matrices determinants inverse engineering mathematics lecture |
| search_02 | solving simultaneous linear equations matrix inverse method |
| search_03 | eigenvalues and eigenvectors 3x3 matrix worked example |
| search_04 | analytical geometry distance midpoint slope equation of line |
| search_05 | solid geometry volume cone cylinder sphere 3D distance |
| search_06 | coordinate transformation cartesian polar cylindrical spherical |
| search_07 | functions of several variables partial derivatives engineering |
| search_08 | applications of matrices in engineering |
| search_09 | inverse of 3x3 matrix cofactor adjoint method |
| search_10 | dot product cross product vectors engineering mathematics |

## Videos shortlisted and transcribed (by topic)

### A. Matrices, determinants, inverse

| Video id | Title, channel | Views (monid) | Duration | What the transcript shows |
|---|---|---|---|---|
| Fg7_mv3izR0 | Inverse of a 3x3 Matrix, The Organic Chemistry Tutor | 3,334,378 | 921 s | Solves the inverse with an augmented matrix [A I] and elementary row operations, which is the independent second method the cofactor route in the notes lacks |
| 3ROzG6n4yMc | Determinant of 3x3 Matrices, 2x2 Matrix, The Organic Chemistry Tutor | 1,968,591 | 617 s | Cofactor expansion along the first row, the same sign pattern the notes use |
| YvjkPF6C_LI | Finding the Inverse of a 3 x 3 Matrix using Determinants and Cofactors, Patrick J | 2,243,797 | 406 s | Cofactors, adjoint, divide by determinant, slow pace |
| P3l7gGeHXC8 | Find Inverse for 3x3 matrix using Adjoint Method, Nomboria Channel | 277,221 | 597 s | Adjoint method only, close to the notes' method |
| hu6B1d3vvqU | Solving a 3 x 3 System of Equations Using the Inverse, Patrick J | 1,120,560 | 541 s | Sets up AX = B, computes det, finds the inverse by cofactors, multiplies out |
| B9Z2e9LSuNw | Matrix inversion method, Civil learning online | 1,389,018 | 767 s | Matrix inversion method for simultaneous equations, exam style |
| rowWM-MijXU | The Applications of Matrices, Zach Star | 3,235,198 | 1516 s | Transcript call returned 503, not yet read |

### B. Eigenvalues and eigenvectors

| Video id | Title, channel | Views | Duration | What the transcript shows |
|---|---|---|---|---|
| qa9fI6qvUQY | 3 x 3 eigenvalues and eigenvectors, Prime Newtons | 696,117 | 749 s | Pure computation: det(A - lambda I) = 0, factor the characteristic polynomial, back substitute for each eigenvector |
| miWJw3m-rkw | Eigenvalues and Eigenvectors of a 3x3 Matrix (lesson 15), SkanCity Academy | 700,078 | 1870 s | Full lesson, same 3x3 order as the notes |
| 11dNghWC4HI | Eigenvalues of a 3x3 matrix, Khan Academy | 1,115,420 | 848 s | Characteristic polynomial explained with meaning, not only procedure |

### C. Analytical and solid geometry

| Video id | Title, channel | Views | Duration | What the transcript shows |
|---|---|---|---|---|
| pzDfd8NXRXk | Midpoint Formula, The Organic Chemistry Tutor | 966,817 | 672 s | Midpoint as average of the coordinates, several examples |
| LF4VXFy78Nw | Distance and Midpoint Between Two Points, MATH TEACHER GON | 247,086 | 686 s | Distance and midpoint side by side |
| qJwecTgce6c | Math Antics, Volume | 7,559,785 | 756 s | Volume of cuboids, cylinders, cones, spheres from first principles |
| 6ArZQFFKDHY | Volume of a Cone, MathHelp.com | 840,665 | 164 s | One third of the cylinder, worked example |
| iyfl7RE07CU | Volume of a Cube, Square Box, Rectangle, Cylinder, Whats Up Dude | 307,422 | 163 s | Basic volume formulae in one short clip |

### D. Coordinate transformation

| Video id | Title, channel | Views | Duration | What the transcript shows |
|---|---|---|---|---|
| _7Gt3Lla1pk | Rectangular, cylindrical, and spherical coordinates, bprp calculus basics | 348,270 | 954 s | Builds each conversion from the 3D picture, rectangular to cylindrical first |
| aSdaT62ndYE | Polar Coordinates Basic Introduction, The Organic Chemistry Tutor | 2,123,560 | 1349 s | Plotting polar points by concentric circles, conversion to rectangular |
| FLQXW6G9P8I | Cartesian, Polar, Cylindrical, and Spherical Coordinates, Christopher Lum | 77,738 | 3251 s | Long lecture covering all four systems and their relations |

### E. Functions of several variables and vectors (docx topics)

| Video id | Title, channel | Views | Duration | What the transcript shows |
|---|---|---|---|---|
| JAf_aSIJryg | Partial Derivatives, The Organic Chemistry Tutor | 2,938,746 | 3633 s | Partial derivative with respect to x treats every other variable as a constant |
| eTp5wq-cSXY | Partial Differentiation Example and Solution, Dr Gajendra Purohit | 2,611,611 | 1049 s | Ordinary against partial differentiation, in Hindi |
| uWZqqba8Awk | Total Derivative, Excellence Academy | 22,791 | 945 s | Total differentiation chain rule form |
| LyGKycYT2v0 | Dot products and duality, 3Blue1Brown | 3,509,481 | 852 s | Dot product as projection |
| eu6i7WJeinw | Cross products, 3Blue1Brown | 2,516,255 | 534 s | Cross product as area and direction |

## Still to do in the research lane

- Read the Zach Star transcript when the 503 clears.
- Search for Nigerian university past questions for GET 301 (the PQ proof step of the
  FUTIA workflow); monid search endpoints for documents are not free, so this may go
  through the web lanes instead.
