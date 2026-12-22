# The search for a bound below 470

## Arc selection

If an arc occurs on a unique pair of endpoints, the usual thinning argument keeps it with probability one half. When two such arcs cross, the same marginals can be attained while avoiding that crossing. A maximal matching implements this change simultaneously and leaves an independent set of single arcs. Conditional on all the other choices, a remaining arc has integral crossing cost. The journal coefficient $37/9$ differs from the nearest integer by $1/9$. Thus conditional optimization gives at least $1/18$ in expected score per remaining single arc. The distinction between a maximal matching and a maximum matching matters only for the convenience of the construction.

A lower bound for the number of singles is indispensable. A direct count of common neighbours did not help, since the endpoint pairs of arcs can be a small subset of all pairs with two common neighbours. Instead take the potential $(y-w)\cdot(y-x)$ for a unit incidence at $y$. Its sum with the potential at $x$ is exactly one. The sum over the four incidences of a double support is independent of $w$ and equals the squared length of the chord. The function $(1-\cos u)/u$ has a large value near $2.33$, motivating the tangent bound in §2.

## Choice of the penalty

For any threshold $R\ge1$, the excess of the two oriented potentials on $xy$ above $R$ sums to
\[
 \left(\frac{1+|r^2-s^2|}{2}-R\right)_+,
 \qquad r=|y-w|,\quad s=|x-w|.
\]
Both incidences occur at most twice in single arcs. Thus for a crossing gain $g$ per single, the penalty in the distance kernel is
\[
 \frac{g}{NR}\left(\frac{1+|r^2-s^2|}{2}-R\right)_+.
\]
The companion gain is $gn(m-\pi\kappa n)/(NR)$. The factor $n/N$ follows by bounding $(n/N)s$ instead of $s$, using $s\ge0$. This allows fixed coefficients through all orders. We used $R=3/2$, $g=2/9$, $N=86$, giving denominator 1161 in the article. The absolute value creates bends. At a point of subdivision choose a smooth branch attaining the minimum of the penalized kernel there and apply its upper Taylor estimate. Applying a two-sided Hessian bound across the bends directly would be unjustified.

## Numerical search

[fitbias.py](fitbias.py) fits affine coefficients on two adjoining meshes, with knots twice as far apart beyond two. The edge inequalities are imposed at grid pairs in the triangle domain. The one-variable tests are imposed for zero or one common neighbour, or jointly for complementary diagonals. Auxiliary variables bound squares of the scaled coefficients using a mesh of slopes. These sampled constraints are a way to locate coefficients. They do not establish bounds between samples.

The first fit is [fit32-2.txt](fit32-2.txt). The second pass [touch.py](touch.py) freezes the seven positive weights. It linearizes the pair constraints with quadratic error allowances on a small box, adding sampled constraints near the current worst values. The resulting [vector](touch1.txt) is stored as decimals. To search again in fresh files with NumPy and SciPy use these settings.

~~~python
import fitbias, touch
fitbias.solve(K=32, S=2, h=.25, M=470, angles=range(1,6),
              T=(0.,3.82), L0=(6.2,16.), limit=1.5, filename='fit-test.txt')
touch.run('fit-test.txt', 'refinement-test.txt', delta=.03)
~~~

A different solver may select a different optimum. Reproduction of the proof requires only the stored integer file. To reconstruct it from the saved second vector round each decimal times $10^7$ to the nearest integer with ties to even. The first seven entries are the weights. The next three become $\gamma,\beta,\eta$ in scaled units after subtracting 600, 900 and 0 respectively to leave room for the exact tests. The remaining entries give 65 near rows, 65 far rows and a special row. [controls.py](controls.py) reconstructs that file and checks every printed entry.

The earlier [16-knot-per-unit experiment](../limit470/PROJECT.md) retained only the two quadratic estimates and the independent arc rule. It misses exclusion of 470 even against the journal crossing bound. The present certificate excludes 470 but misses 469 by more than 54 in the final comparison. This shortfall is a limitation of the two particular certificates. It provides no example of a set realizing 469 pairs.
