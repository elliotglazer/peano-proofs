# Peano proofs

Research on what can be proved in first-order Peano arithmetic (PA). The distinction between a paper argument for PA provability and a checked derivation in PA is part of the status of each result.

## Polynomial Szemerédi

**Multidimensional Szemerédi is a theorem.** [Gowers (2007)](https://annals.math.princeton.edu/2007/166-3/p07) gives a finitary proof with explicit bounds for the linear theorem of Furstenberg–Katznelson. [Bergelson–Leibman (1996), Theorems A and B](https://people.math.osu.edu/leibman.1/papers/psz.pdf) establish the general multidimensional zero-constant-term polynomial theorem. The [universal-shift reduction](research/polynomial-szemeredi-pa.md#1-finite-formulations-and-reductions) gives a classical bound on the first positive recurrence time depending only on degree, number of shifts and density, not on the coefficients or modulus. This includes moment corners at every positive density. The new [uniform PA argument](research/polynomial-szemeredi-uniform.md) treats rank, degree and number of shifts as variables in a single sentence. It is an informal proof under review.

| Material | Status |
| --- | --- |
| [Uniform multidimensional proof](research/polynomial-szemeredi-uniform.md) | Proposes a uniform PA proof for polynomial shifts in finite abelian groups and integer boxes. Sections 1–4 give the directional cube argument. Section 7 gives a [fixed jump bound](research/polynomial-szemeredi-uniform.md#a-fixed-bound-on-the-tables) for the conditional expectations and kernel projections. No practical numerical bound or machine-checked derivation is claimed. |
| [Main research checkpoint](research/polynomial-szemeredi-pa.md) | Gives interval/cyclic reductions, coefficient-uniform two-point recurrence, and a paper-level scalar PA argument via ACA₀ conservativity, not fully audited or machine-checked. The moment-corner and rough-modulus examples study the limits of particular counting estimates. |
| [Finite parity argument](research/polynomial-szemeredi-parity-termination.md) | Gives a paper argument for termination and for a bounded-time, coefficient- and modulus-uniform two-shift quadratic result at densities strictly above `10852/21705`. The explicit bound from this certificate is limited to that density range. |
| [Literal parity certificate](research/quadratic-parity-7235.json) | The 7,235 terms were re-expanded exactly. There are 10,300 distinct monomials before mod 2 reduction; the origin occurs three times and is the only term with odd multiplicity. This verifies the algebraic identity, not the full recurrence or PA argument. |

Replay the certificate with Python 3 and no external dependencies:

```sh
python3 scripts/verify_quadratic_parity.py
```

## Other PA research from the handoff

The December 11 research handoff records these workstreams. The December 12 notes give informal arguments. They remain subject to mathematical review. None of the uniform PA results has a machine-checked derivation.

| Workstream | Material and status |
| --- | --- |
| #308, Smith–Toda | [Informal proof](research/308-smith-toda.md) for finite attaching maps with MU Hurewicz certificates at all sufficiently large odd primes for each height. It builds on [version 5](research/Smith-Toda-ACA0-candidate.md). The [power-to-detector guide](research/308-smith-toda.md#how-the-power-reaches-the-detector) tracks the norm, the homotopies in the cone comparison, and cancellation after reduction. These steps and the program calculus in §§2–4 remain under review. No explicit cutoff or unconditional TREE bound is claimed. |
| #172, finite Euclidean Ramsey | [Informal proof](research/172-euclidean-ramsey.md) for algebraic inputs, with a separate formulation using a finitely presented relation ideal for real configurations. [Earlier candidate](research/euclidean-ramsey-algebraic-pa.md). The separate [real-space Lean solution](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/EuclideanRamsey/Main.lean#L69) is not a PA derivation of this route. |
| #164, finite sums and products | [Informal proof](research/164-finite-sums-products.md) for one color on all nonempty subset sums and products, with prescribed divisibility and separation. The [inverse argument in §6](research/164-finite-sums-products.md#the-inverse-theorem-and-its-arithmetic-content) details the order of the direction, period and correlation bounds. It still merits independent scrutiny. |
| #314, chromatic Smith | [Informal proof and chapter guide](research/314-chromatic-smith.md) of optimal loss equal to cyclic length, for all primes and heights. [Finite tests and upper bound](research/314/tests.md), [smash nilpotence](research/314/nilpotence.md), [finite character calculation](research/314/layers.md), [sharpness and simultaneous witnesses](research/314/gluing.md). D.10 gives the finite-stage homology comparison and the two induction predicates. G.7–G.11 compare finite joins and separate weak from actual vanishing. These arguments remain open to review. |
| #316, Curtis's conjecture | [Informal proof](research/316-curtis.md) for the positive-stem stable Hurewicz image at two. Sections 9–11 describe the finite detection test and the framed Arf interpretation. The separate upper cutoff from Hill–Hopkins–Ravenel is outside this argument. |

The Smith–Toda v5 draft is preserved byte for byte (163,439 bytes; SHA-256 `cba7dbd3d3419096e13be19cb8c59000681ad8e597e4ba4ab8fba66b93ede392`).

The two mod-3 height-zero fixtures have the same reduced Betti numbers. The [winding-three fixture](research/smith-toda-fixtures/winding-3-mod-3.json) has a nonzero Bockstein (2); the [winding-nine fixture](research/smith-toda-fixtures/winding-9-mod-3.json) has zero. Replay both with Python 3 and no dependencies:

```sh
python3 scripts/check_height_zero.py
```

To regenerate the checked-in JSON, run the script with `--export DIR` pointed at a separate directory. These fixtures test the Bockstein criterion at height zero, not the higher operations or the uniform existence argument.

For #316, [the dual bar calculation](scripts/check_curtis_detector.py) checks the dimension and nonzero pairing of the detector in stems 2, 6, 14, 30, 62 and 126. Section 9 of the [proof](research/316-curtis.md#a-second-calculation-of-the-detector) explains the reduction and gives the general argument. The check does not decide whether a stable class realizes the detector.

```sh
python3 scripts/check_curtis_detector.py
```

## Hadwiger–Nelson

**Start here.** For a supplied labelled certificate see [Theorems 1 and 2](research/hadwiger-nelson-quantitative.md). To run the three-dimensional example use `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --shared --replay research/hn-compass/sphere3-shared.json`. This checks the inputs and reproduces the graph description. The uniform transfer and its applications are informal research proofs.

[The planar graph bound](research/hadwiger-nelson-growth.md) is **fewer than $2\uparrow\uparrow12$ vertices** in (GN15)–(GN17). Use the [fixed tower schedule, §1](research/hadwiger-nelson-plane-fixed.md), the [single list of protected sample circles](research/hadwiger-nelson-plane-protected.md) and the new estimate (GN1) for filling. A [single opposite pair](research/hadwiger-nelson-plane-opposite.md) gives a shorter optional five-cycle argument. The [schedule](scripts/check_hn_fixed.py), [circle](scripts/check_hn_protected.py), [opposite pair](scripts/check_hn_opposite.py) and [growth checks](scripts/check_hn_growth.py) include 450 exact four-edge paths.

### Transfer, bounds and applications

[Quantitative transfer from labelled Fourier certificates](research/hadwiger-nelson-quantitative.md) gives a candidate uniform ACA₀ proof of the [proposed theorem](research/hadwiger-nelson-finite-transfer.md) for $n,k\ge2$. The [planar appendix](research/hadwiger-nelson-planar.md) adapts Przybocki’s rotation estimates. Overlapping plane averages and a finite spherical quadrature give the signed multiplier inequality for every character. Equations (15)–(18) bound the graph and its algebraic coordinates. Section 7.4 gives rational five-colour coefficients directly from a dyadic schedule, conditional on the manuscript's geometric exclusion. These arguments are open to review.

[One graph for a prescribed error](research/hadwiger-nelson-universal.md) strengthens the bound. One graph per dimension and tolerance works simultaneously for every palette and all labelled certificates of sufficient normalised gap. Equation (U16) gives a finite two-sided estimate for the least periodic unit-conflict probability. A Cartesian power removes the weights and gives a proposed answer to the equality question of [Bourgeat et al.](https://arxiv.org/pdf/1501.02441#page=2).

[A fixed-height bound in every dimension](research/hadwiger-nelson-sparse.md) sharpens the size estimate. Write $E_0(x)=x$, $E_{j+1}(x)=2^{E_j(x)}$ and $X=65536+16n+\lceil ka/((k-1)g)\rceil$. The universal graph uses at most $E_9(X)$ vertices. The simpler induced graph on all real algebraic roots of degree and coefficient height at most $E_{11}(X)$ in each coordinate has at most $E_{12}(X+1)$ vertices. The proof uses finite random walks, empirical Fourier estimates and at most two layers of plane rotations.

[Only two coordinates need irrational numbers](research/hadwiger-nelson-slices.md). This version gives **at most $E_6(2^{56}\lceil\log_2 X\rceil^2)$ vertices in every dimension**. The last $n-2$ coordinates share a dyadic grid with fewer than $2^{24}n^{3/2}u^3$ levels, where $u=\lceil ka/((k-1)g)\rceil$. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --slices` for the [six-colour exclusion](research/hn-compass/sphere3-slices.json). A [smaller example on three levels](research/hn-compass/spatial4-slices.json) has nine vertices and excludes four colours.

[Matching power sums](research/hadwiger-nelson-powers.md) reduces the two-coordinate bound to **$E_5(X^{2^{22}})$ vertices and coordinate degrees** and $E_6(X^{2^{22}})$ for heights and isolating data. Equations (A3)–(A5) give the finite congruence estimate. Equations (A10)–(A14) handle all possible scales of the recovered length with one list of tests. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --powers` for the [smaller specification](research/hn-compass/sphere3-powers.json) and [the tests](scripts/test_hn_powers.py) for the finite identities.

[Branching the reference tests](research/hadwiger-nelson-branches.md) gives **$E_4(Z)$ vertices, degree at most $E_3(Z)$ and heights and isolating data at most $E_4(Z)$**, where $Z=X^{2^{22}}$. The construction uses the full product of the boxes on a tree. The character determines only which vertex of that tree witnesses the estimate. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --shared` for the [three-dimensional specification](research/hn-compass/sphere3-shared.json). The [tests](scripts/test_hn_branches.py) also cover the simpler `--branches` form and its [expanded four-colour obstruction](research/hn-compass/spatial4-branches.json).

[Two chord arguments](research/hadwiger-nelson-chords.md) give **at most $E_3(X^{1024})$ vertices**, with degrees at most $E_2(X^{1024})$ and heights and isolating data at most $E_3(X^{1024})$. A polynomial line test and one positive definite function replace the arithmetic gates and energy estimates in the planar lemma. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --chords` for the [six-colour obstruction](research/hn-compass/sphere3-chords.json). The [tests](scripts/test_hn_chords.py) also include an [enumerated four-colour obstruction](research/hn-compass/spatial4-chords.json). Section 7 reduces the planar vertex bound below to $2\uparrow\uparrow11$.

[Straightedge and compass coordinates](research/hadwiger-nelson-compass.md) suffice throughout, even for input sites in arbitrary algebraic fields. Put $Y=2^{56}\lceil\log_2 X\rceil^2$. Equations (K14) and (K2) give an induced graph with at most $E_6(Y)$ vertices for even $n$ and $E_7(Y)$ for odd $n$. The same bounds apply to coordinate degrees. Section 7 transfers any finite real obstruction using only its edge count and dimension. Run `python3 scripts/hn_compass.py research/hn-radial/sphere3.json --parallel` for the [three-dimensional specification](research/hn-compass/sphere3-parallel.json). The [examples](research/hn-compass) include three short coordinate programs and their [exact tests](scripts/test_hn_compass.py).

[The radial certificate checker](research/hadwiger-nelson-compiler.md) checks signed labelled inequalities, the compact Fourier interval and the entire tail. It returns an exact symbolic graph on real algebraic coordinates bounded by (G2). Try `python3 scripts/hn_transfer.py research/hn-radial/sphere3.json` for the two marked tetrahedra. The [four inputs and saved graph specifications](research/hn-radial) are covered by [regression tests](scripts/test_hn_transfer.py).

[Querying the graph](research/hadwiger-nelson-root-grid.md) explains how to check individual algebraic points and exact unit edges without evaluating the tower. The [point checker](scripts/hn_root_grid.py) recovers induced graphs on seven, nine and fourteen vertices in dimensions two, three and four. Their chromatic numbers are four, five and seven.

[Searching for the finite input](research/hadwiger-nelson-search.md) gives rational two-sided bounds on the least periodic conflict and a single diagonal construction of independent Borel sets covering almost all of space when the search never succeeds. The search extends to countably many algebraic distances. This separates termination from a bound on the first successful scale.

[One unweighted shell](research/hadwiger-nelson-shell.md) replaces any supplied gap by the same simple labelled test on a rational grid. For five colours in the plane, (B6)–(B12) use only an upper bound on the raw depth to specify the test and the exact unit-distance graph. The choice $L=2\uparrow\uparrow32$ is conditional on Przybocki’s geometric exclusion and planning estimates. The [checker](scripts/check_hn_shell.py) verifies scalar bounds and writes the general grid formula for any accepted radial input.

[A five-colour obstruction with one colouring throughout](research/hadwiger-nelson-plane.md) gives a second route to (B8). Its explicit primitive recursive gap uses six approximation requests, with cell reservations before the last angular tests. The [angular separation argument](research/hadwiger-nelson-plane-angular.md) and [annulus proof](research/hadwiger-nelson-plane-annulus.md) adapt Przybocki's geometry. The [scalar](scripts/check_hn_plane.py), [angular](scripts/check_hn_plane_angular.py), [annular](scripts/check_hn_annulus.py) and [last graph](scripts/check_hn_five.py) calculations are reproducible. This informal proof has a larger bound than the conditional one above. The geometric and analytic arguments remain under review.

[Comparing antipodal directions](research/hadwiger-nelson-antipodes.md) removes the occurrence hypothesis and the reservation step. Equation (AA12) treats the small determinant as the directions approach opposite rays. A [packing bound](research/hadwiger-nelson-packing.md) controls the number of exceptional balls before their radius is fixed. The [walk and scalar checks](scripts/check_hn_antipodes.py) include all 100 six-step words and 256 comparisons of the surviving words.

[Simultaneous scales for the planar obstruction](research/hadwiger-nelson-plane-simultaneous.md) give **fewer than $2\uparrow\uparrow10$ vertices**, combining (SM1)–(SM16) with the two-chord construction (CC24). Coordinate degrees are below $2\uparrow\uparrow9$. The proof uses a common reduced word on loops for all scales. Each target then uses a scale at which its own label has a good local estimate. The [checks](scripts/check_hn_simultaneous.py) cover the numerical margins and conditional moment inequalities. The geometric argument is an informal draft.

[Compiling rational near-unit diagrams](research/hadwiger-nelson-shell.md#5-compiling-finite-near-unit-diagrams) gives a labelled certificate and a straightedge and compass graph even when the input has no unit pairs. The [three sample layouts](research/hn-near) also admit short exact reconstructions. Try `python3 scripts/hn_near.py research/hn-near/bipyramid.json --recover-height 128`.

[Two exact three-dimensional examples](research/hadwiger-nelson-three.md) supply six-colour obstructions. The smaller one uses two marked tetrahedra over $\mathbb Q(\sqrt2)$ and has both margins at least $1/1000$. Run [the integer checker](scripts/check_hn_three.py) with `python3 scripts/check_hn_three.py`. It verifies both inputs. The resulting graphs are specified by the construction and are too large to enumerate.

[A quantitative seven-colour obstruction in three-space](research/hadwiger-nelson-eight.md) goes one step further. A [four-scale argument on the sphere](research/hadwiger-nelson-sphere.md) and a finite sum over spatial radii adapt [Pelleriti’s estimates](https://lemmata.iol.berlin/three-space-coloring). Equations (E1)–(E2) give a proposed explicit lower bound on average unit conflict. Equations (U18)–(U19) convert it back to rational labelled matrices. The resulting graph needs at least eight colours. The [scalar checks](scripts/check_hn_scales.py) verify constants, leaving the geometry and analysis as paper arguments.

[The nine-colour application in three-space](research/hadwiger-nelson-nine.md) gives an informal quantitative proof of [Pelleriti’s lower bound](https://lemmata.iol.berlin/three-space-nine). It specifies a finite graph by a primitive recursive bound. The [spatial reduction](research/hadwiger-nelson-spatial.md) and [spherical tests](research/hadwiger-nelson-rainbow.md) leave a five-colour problem on the sphere. The [pencil and annulus argument](research/hadwiger-nelson-pencils.md) gives an explicit gap via the [angular estimates](research/hadwiger-nelson-angular.md) and [sector obstruction](research/hadwiger-nelson-sectors.md). The geometric and topological steps remain under review. The [template](scripts/check_hn_nine.py), [spatial](scripts/check_hn_spatial.py), [pencil](scripts/check_hn_pencils.py) and [angular](scripts/check_hn_angular.py) checks cover the finite cases and selected numerical inequalities.

[The exact witness checker](research/hadwiger-nelson-witness.md) takes a finite lattice sampler with a rational Gram certificate and exports the induced algebraic graph. The four [worked inputs](research/hn-certificates) include a seven-vertex planar graph and a 15-vertex example requiring labelled tests. Run [the regression tests](scripts/test_hn_witness.py) with `python3 scripts/test_hn_witness.py -v`.

[A red unit pair or seven blue points](research/hadwiger-nelson-strip.md) applies the same transfer to different constraints on the two labels. It gives a finite forcing radius for the Hoff–Hu–Liu strip. Run [the strip checker](scripts/check_hn_strip.py) with `python3 scripts/check_hn_strip.py`.

[Widely separated distances](research/hadwiger-nelson-lacunary.md) gives a proposed uniform finite construction for the [Erdős #706](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/706.lean) benchmark. The distances $1,244,\ldots,244^{r-1}$ give a planar graph needing more than $3^r$ colours. In three dimensions the powers of $40$ give more than $5^r$. The [rational checker](scripts/check_hn_lacunary.py) checks the scalar estimates for these and seven other parameter choices.

## Provenance

The original Szemerédi materials came from the December 11 checkpoint. The main note includes the December 12 source delta on moment-corner resonances and a clarification of the theorem’s classical status and its separate PA proof audit. The [rough-modulus update](https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/verification/public/revisions.md#entry-5d0a8267cbad1) is preserved. The parity note and JSON are unchanged from the original import.
