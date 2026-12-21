# Checks and version history

## H83, 20 December 2026

This local snapshot received Protocol A tracked author verification.
The proof through H19 is incorporated in full. It uses the same four
Python files and the same output as H82. A separate replay of that
enumeration returned the same 50 cases, 3,044 positions and 168,998
boxes. This comparison covered execution of the existing program.
No independent review of the complete proof is claimed.

### Commands

Python 3.12.16 and Tectonic 0.17.0+20260731 were used. Run the following
in this directory, with a prepopulated local TeX cache for the build.

```sh
python3 -B mixed.py
python3 -B mixed_controls.py
python3 -B check_controls.py
python3 -B bessel83.py
tectonic --untrusted --only-cached --keep-logs --keep-intermediates manuscript.tex
```

**C09.** The first three commands reproduce C05–C07 and C03.
The components used by those checks have unchanged hashes. The
additional checker constructs the four lower polynomials of Lemma 8
from the two frequencies, the three Chebyshev polynomials and the
printed rational brackets. It uses exact fractions throughout.
It verifies the signs of the series remainders, the bounds on both
denominators, the energy at 1 and the tail estimate from 8 onwards.
The power basis is converted to Bernstein coefficients after mapping
each test interval to the unit interval. Every coefficient must be
positive or the two half intervals must both pass. Failure to settle
an interval after 24 bisections raises an error. The largest depth
used was three. The finite certificate is independent of numerical
optimization, sampled points and software for special functions.

**C10.** The controls compare direct evaluation with the interval
substitution and Bernstein formula, require rejection of a polynomial
that is positive at both endpoints and negative in the interior, and
check the reflection of the two-common-neighbour polynomial. The
output lines list terminal interval counts and maximum depths. The
last line compares the lower bound for \(S+2F\) with upper bounds
from both published crossing estimates.

```text
polynomial controls passed
c 0 (2, 1)
c 1 (3, 2)
c 2 (1, 0)
far (4, 3)
coefficient 2107/60 lower 292699/60 journal 14210/3 conference 4748
```

**C11.** The eleven-page document compiled successfully. The log had
no unresolved references, missing characters or overfull boxes.
The environment emitted the same fontconfig diagnostic as in C04.
The rendered pages were inspected. The following SHA-256 hashes,
together with the unchanged H82 hashes for the four other programs
and output.txt, bind the current checks.

```text
bd278b1cfc95831addd4d6dfef10c01ff8e12f8a87109a462e5c36bc24117ec2  manuscript.tex
a2efff4f7aac1717004ab67ab55e24384038e605990030fa08be445b7b84cd6b  manuscript.pdf
39e1c62ec12e28293e245e06ee5f93ce35921b3ad06dd9a99a20ca0f8a3c8441  bessel83.py
```

## H82, 20 December 2026

This is a local snapshot under Protocol A tracked author verification.
The author checked the assembled proof after the repairs in F07–F09.
The argument uses the same elementary four-colour repair and the
same published crossing theorem as H79. The new part excludes one
inter-cell bad edge among four bad edges and changes the parameters of
the averaging and crossing arguments. No independent peer review or
formal verification is claimed.

### Commands

Run from this directory with Python 3.12.16 and Tectonic
0.17.0+20260731. Use a populated TeX cache for the offline build.
The computation is single-threaded and took about five minutes here.

```sh
python3 -B mixed.py
python3 -B mixed_controls.py
python3 -B check_controls.py
tectonic --untrusted --only-cached --keep-logs --keep-intermediates manuscript.tex
```

**C05.** Run `mixed.py` with no arguments. It builds the candidates
from all three shapes using the same exhaustive construction as C01.
Every orbit of a marked edge under the graph and colour-pattern
automorphisms is tried. The program uses width \(1591/1609\) throughout
the calculation, overriding the default H79 width in the imported
module. It uses no candidate file. Additional requirements from
Lemma 7 are checked in connected graphs. A definite contradiction in
every closed child is necessary to exclude its parent. The new
depth limit is 110, and reaching it with an unresolved box raises an
error. The same rule applies when every edge interval is at most
one grid unit wide. The grid and standard-library assumptions are
as in C02.

**C06.** The original `output.txt` (see the [replay guide](../REPLAY.md)) contains the full successful run.
Each line before the last lists a zero-based candidate index, the
indices of its inter-cell edge if present, the number of witness
selections, the number of centre and colour assignments, the number
of boxes and the maximum bisection depth. Indices 0 through 39
correspond to a matching, 40 and 41 to a three-vertex path and two
isolated edges. The empty mark gives four matching cases with 516
positions and 1,400 boxes. The 44 other matching cases give 2,448
positions and 165,934 boxes. The last two cases give 80 positions
and 1,664 boxes. These numbers agree with Table 1.

```text
mixed check passed {'cases': 50, 'positions': 3044, 'boxes': 168998, 'depth': 39}
```

**C07.** The new regression checks enclose the exact coordinates of
two points on a unit circle in all 30 ordered distinct pairs of
triangular lattice directions, at three origins. Both completions
are tested, including coincident completions at tangency. The
checks exercise the two signs in the rotation formula, one known
common point and no known common point. A remote cell must be rejected.
These tests supplement the proof of enclosure in §6.5. They are not
a replacement for that proof. The numerical check substitutes the
new parameters in the two elementary integrals and in the two
crossing bounds. The printed rational upper bound is less than
\(1111/100000\) by cross-multiplication.

```text
circle control configurations 90
width 1591/1609 weight 3/2 probability upper bound 910126980933875863763/81929872495779840000000
m >= 451 n >= 82 degree sum lower bound 4576 crossing cap 1904 journal 17768/9 conference 17656/9
```

**C08.** The new nine-page PDF was compiled from the current source.
There were no missing characters, overfull boxes or unresolved
references in the log. The environment issued the same fontconfig
diagnostic as in C04. All nine rendered pages were inspected. The
source, PDF and evidence hashes below are SHA-256 values. A rebuild
can change PDF metadata.

```text
91ab5c947540fc35eee1771ef5e3e409ed1286eb7ce8aff98d9abdab6d23c3c7  manuscript.tex
2829dec93c8162a810ecef4ec865c9c166053ecb230d9d82ca852802c641878d  manuscript.pdf
6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4  verify.py
632d27c039499ac898d7127b1270f7a467fa534324ba97aa0d2387656f7a49ba  mixed.py
3d796205854852e9792308a94f5b56ff7e3c3260c188fab5a0712ad04bfaa57e  check_controls.py
462aa3aa4ef1fe5acb15aed3d42d07d748d7fb7f2706d4152e852073ac4613f0  mixed_controls.py
4d8a3f2cf09f5551a4c269e3f32cc5294a8b3193ba625cf6a8444efb707a3a82  output.txt
```

## H79, 20 December 2026

The author checked the argument against Protocol A edition 2. This
snapshot is local. A separate replay of the finite enumeration returned
the same 2098 boxes. This replay is a check of the computation only.
There is no claim of a formal or exhaustive independent verification.

### Commands

Run from this directory. Python 3.12.16 and Tectonic
0.17.0+20260731 were used. The Tectonic command assumes a previously
populated TeX cache.

```sh
python3 -B verify.py
python3 -B check_controls.py
tectonic --untrusted --only-cached --keep-logs --keep-intermediates manuscript.tex
```

**C01.** The checker constructs the marked graphs from the three path
shapes in the manuscript. The enumeration uses all path additions and
all compatible colour identifications. Equation (1) is applied by exact
rational elimination. It is legitimate to discard a colour requirement
in this test when it has an unconstrained possible witness. Such
discarding can only enlarge the set to be excluded.

**C02.** The cell bounds use integer intervals with closed endpoints
and outward rounding on the grid \(2^{-12}\mathbb Z\). Each call returns
success only on a contradiction or on success in both children. The
recursion limit causes an explicit error when reached with an unresolved
box. The finite computation relies on ordinary Python semantics for
unbounded integer arithmetic, exact fractions, iteration and integer
square root. No floating-point optimization, data file or graph solver
is trusted. The observed output follows.

```text
positions/boxes/depth (34, 129, 24, 68, 164, 81, 168, 82) 1 156 888 15
positions/boxes/depth (38, 129, 25, 68, 164, 81, 168, 82) 1 120 98 5
positions/boxes/depth (70, 33, 25, 132, 100, 18, 145, 72) 70 120 1080 2
positions/boxes/depth (70, 161, 25, 132, 100, 18, 145, 74) 4 120 32 0
same-cell check passed {'graphs': 4, 'boxes': 2098}
```

**C03.** The controls derive the rational upper bound directly from the
integrated expression, check the signs, lattice ranges and two published
crossing constants, and compare the vertex-cover generator against the
definition by deleting individual vertices. Negative tests include
\(K_4\), \(K_{2,3}\) and the impossible zero-length unit edge. The
checker also has to retain a feasible unit segment and all 129 tested
directions with independently enclosed coordinates. These controls are
not used to infer the universal angular estimate.

```text
Python 3.12.16
structural and negative controls passed
width 836/845 weight 2 probability upper bound 12607312655199313794102691/1075577041821315991335840000
m >= 427 n >= 79 degree sum lower bound 4250 crossing cap 1756 journal 16076/9 conference 15982/9
```

**C04.** The compiled PDF had eight pages. The log contained no
unresolved references, missing characters or overfull boxes. Rendered
page images were inspected. The environment emitted a fontconfig
configuration diagnostic, but the typeset document was generated.
The following SHA-256 values bind this evidence to its inputs. Later
snapshots preserve these entries.

```text
895b6390b38e9eb588e973f23849442a7e06568a36103318199fed015d74e4aa  manuscript.tex
5d78763298416b3358ab0be966ad735a5487b21bc7a1236ce8157906e596474f  manuscript.pdf
6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4  verify.py
3d796205854852e9792308a94f5b56ff7e3c3260c188fab5a0712ad04bfaa57e  check_controls.py
```
