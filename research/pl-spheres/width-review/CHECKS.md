# Finite diagnostics for the width reading

These are original examples and independent arithmetic checks. They use Python 3.9.6 with the standard library only. Each check has an explicit failure condition active also under optimized execution. None is a premise for the universal theorem, and successful checks of individual examples imply no analytic existence statement. The general arguments are in [DEGREE](DEGREE.md), [TAILS](TAILS.md) and [SLOPE](SLOPE.md).

## WR-D1 · Signed simplicial models of simultaneous cuts

[Program](branches.py) and [output](branches.txt). I modeled a pinch by a simplicial map on an actual three-dimensional oriented cycle. Begin with the boundary of a four-simplex and split each tetrahedron once by coning its oriented boundary from a new vertex, leaving twenty tetrahedra. For the first $k$ of these tetrahedra in vertex order, $1\le k\le20$, insert a triangular-prism shell between the old boundary and an internal copy of the same sphere, with disjoint new vertices for each copy. This leaves a connected retained region with $k$ disjoint interior seams. The old filling on each seam is another shell followed by a cone on its inner boundary. The new filling is a cone on the seam. Algebraically, the prism operator on an ordered triangle is
\[
 P[v_0v_1v_2]=\sum_{i=0}^2(-1)^i
 [v_0^0\ldots v_i^0 v_i^1\ldots v_2^1] .
\]
The code checks the prism boundary identity with the two parametrizations of the ends and the induced edge order. With the outside at the bottom the oriented shell chain on a cycle $C$ is $-P(C)$.

The map is the identity on the retained part. Each far transverse section and all its filling vertices map to that branch's new pole. On a seam triangle in the inner shell only the $i=2$ simplex of the prism has nondegenerate image, and its negative orientation places the new pole first with positive sign. That is exactly the cone-chain image. The full old top cycle must therefore map to the new one, including every orientation. The test constructs both labeled simplicial complexes, checks signed boundaries, triangles of multiplicity two, link adjacency and Euler characteristic, dual graph connectivity, simpliciality of the map, matching seam boundaries, the oriented top cycle and multiplicity one of the nondegenerate preimage of each target facet. The old and new facet counts are $20+27k$ and $20+15k$.

All twenty tests passed. Reversing the target orientation negated the fundamental cycle. A simplicial constant map had zero image cycle in every case. Sending one entire tail to another branch's pole failed the simplex condition in each of the nineteen cases with another pole. These tests model the topological degree computation. The actual map in the manuscript is smooth and needs the separate metric proof of WR-03. The examples use ball tails, whereas the WR-03 proof uses constancy on the tails and allows nonball tails.

## WR-D2 · Bochner, stress, target curvature, logarithmic tails and contractions

[Program](stress_jets.py) and [output](stress_jets.txt). In normal frames take $X,Y$ from the seven vectors in the program, $A,B$ from its four-vector sublist and the trace-free Hessian $(A,B;B,-A)$. At $p=1001/1000,11/10$ and $\eta=1/8,1/10000$ let $G_0$ be the contraction of the trace-free Hessian against $du$. Solve $(I+lM/2)G=G_0$ by a two-by-two inverse, put $\tau=-l\,du(G)$ and add $\tau/2$ to each diagonal Hessian entry. Recompute the gradient from the full Hessian, the trace and the normalized divergence directly. Compare the weighted Bochner integrand to the four nonnegative terms in WR-07. This yields $64$, $1152$, $1920$ jets of ranks zero, one and two respectively, with $2432$ nonzero tensions. Replacing the positive $l$ in the logarithmic derivative of $b$ by $-l$ breaks the decomposition in $2672$ cases and makes the putative lower integrand negative in $104$ of them. Tests at the larger exponent concern the algebraic identities. The analytic proof only needs the sufficiently small fixed range.

For the same $X,Y$ and each diagonal curvature operator with entries in $\{-1,0,1\}$ compute the target trace and the curvature numerator via squared minors, without choosing image axes. All $1323$ cases obey the $3Hb$ lower estimate in WR-07. There are $533$ negative gaps, $22$ failures of a bound by $2Hb$, and $9$ cases realizing the adverse equality at $3Hb$. Here $H$ is a sectional bound and $b$ is the half-difference of squared singular values. The manuscript's constant uses the tensor norm and may of course be larger.

For the logarithmic tails of WR-08 the scalar data use $m=10$, $n=2^k$, $1\le k\le6$. On a set of measure $2^{-11n^2-k}$ let $1+e=2^{10n^2}$ and take $p=11/10$. The exact mass of the energy is between $1/(2n)$ and $1/n$ whereas its exponent derivative divided by $\log2$ is $10n$. The diagnostic clips this last integrand before the sign change and compares both multipliers. WR-08 gives smooth map examples for every sufficiently large even $m$ as well. These examples test an attempted inference of uniform logarithmic integrability.

Finally, in normalized cylinder coordinates take $729$ symmetric perturbation matrices $E$ with the six independent entries in $\{-1/400,0,1/400\}$. Exact positive leading principal minors verify $(99/100)I<I+E$. For each of three interpolation parameters use a squared contraction factor $(49/50)^2$ and check strict comparison to the old metric. Dropping the contraction slack permits detectable expansion along an individual coordinate in $513$ cases. This is a subset of possible failures of the weakened variant, since the negative control tests only the three coordinate directions. The general comparison in WR-03 handles mixed directions.

## WR-D3 · Versions, outputs and replay

[Assembly comparison](slices.py) and [output](slices.txt). For both [J1](../join/drafts/01/SHA256SUMS) and [J2](../join/drafts/02/SHA256SUMS) the program verifies every indexed body digest, verifies its source digest for each low or common chapter against the frozen A4 or core 04 source, and checks exact agreement of the four width bodies after terminal blank-line normalization. It checks for the two explicit derivative and dimension qualifications. Between J1 and J2 the only changed bodies are the opening text and the limits theorem. I inspected those changes and the low and core changes from the earlier snapshots separately. See [the reading guide](RESEARCH.md).

Run in this directory with a SHA-256 utility. Each comparison to recorded output must return zero.

~~~sh
export LC_ALL=C
shasum -a 256 -c INPUTS.sha256
shasum -a 256 -c SHA256SUMS
python3 --version
for program in branches stress_jets slices
do
    python3 -I -B "$program.py" | cmp - "$program.txt"
    python3 -I -B -O "$program.py" | cmp - "$program.txt"
done
~~~

The regular and optimized executions reproduced the listed outputs. All geometric and arithmetic conclusions have the explicit paper arguments above. The code uses no numerical solver or external analytic implementation.
