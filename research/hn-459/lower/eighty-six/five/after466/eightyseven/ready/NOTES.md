# Three-point inequalities and the coefficient search

## From unit edges to all triples

The earlier distance estimates treated a unit edge together with a third point. In the first version I tested an ordinary Euclidean embedding alongside a circular Fourier embedding and angular frequencies one through five. A second estimate changed the choice of arcs. Those calculations gave 470 and 469 unit pairs at order 86. The latter missed exclusion of 469 by more than 54 in its final comparison.

The next trial allowed angular Fourier components in the test vector for each pair. The original radial chord is a special case of such a test vector. A further improvement used the error term in completing a square. For an antisymmetric vector field $V_{xy}$ on pairs, expansion gives

\[
 \sum_{\{x,y,z\}}\|V_{xy}+V_{yz}+V_{zx}\|^2
 =n\sum_{\{x,y\}}\|V_{xy}\|^2
  -\sum_x\Big\|\sum_{y\ne x}V_{xy}\Big\|^2.
\]

Retaining only triples with a unit side lost a substantial part of the left side. Assigning a lower estimate to each of the other triples suggested a more direct formulation. At a point $x$, expand the square of an angular moment over all other points, with a vector weight depending on each distance. The diagonal term depends only on pairs. Each remaining term is an inner product at two radii times the cosine of an integer multiple of the included angle. The three lengths determine this cosine. This gives the positivity lemma in the [article](order87.tex).

The special value at the unit radius allows a different weight on the actual unit neighbours. For triples with two or three unit sides the correction can be kept exactly and returned to the pair terms. A pair of codegree two has a complementary diagonal of known length. The sum of the two corrections is controlled even where the individual bounds would fail. Neither arc optimization nor a Bessel estimate enters the final proof.

## Semidefinite search

For fixed $k$ use a scalar basis of $r^k$ and $J_k(0.955jr)$, $j=1,\ldots,6$, on ordinary radii, supplemented by an independent coordinate for the unit symbol. Here $J_k$ is the ordinary Bessel function. Orthogonalize the sampled columns numerically and discard very small singular values. A positive semidefinite matrix in this basis determines all the inner products. The functions $A$ and $K$ in the paper are linear in that matrix. Holding $n=86$ fixed, maximize $3655\beta+468\eta$ subject to the sampled linear inequalities in the matrices, the two scalar parameters and the 34 nonnegative entries of $q$.

The initial grid contains chord lengths from evenly spaced angles, far lengths and the unit symbol. After solving, sample the triangle inequalities on finer grids, add violated constraints and repeat. The second search also looks at successively smaller neighbourhoods of nearly tight constraints. These probes locate candidate coefficients. Only the subsequent continuous tests prove the inequalities.

The original search programs and arrays are [ada2.py](ada2.py), [ada2.npz](ada2.npz), [ada3.py](ada3.py) and [ada3.npz](ada3.npz). Each NumPy archive stores the candidate vector and the sampled triangle and pair constraints. The second vector has length 350 and its associated constraints have 1352 triples and 153 diagonal parameters. The environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.16.3 and Clarabel 0.11.1. With one numerical thread the following calls describe the search.

~~~python
import ada2, ada3
opt = dict(B=7, K=10, H=12, J=32, mode="pow", g=0)
a = ada2.Shape(**opt)
a.run2("first-test.npz", loops=11, mesh=32, add=450)
b = ada3.Shape(**opt)
b.finish("first-test.npz", "second-test.npz", loops=7)
~~~

The final sampled excess over the journal crossing estimate was approximately 30.269. This left room to lower the two objective coefficients and still exceed the conference estimate.

## Exact coefficients

[extract.py](extract.py) takes the stored second vector. For each matrix it retains eigenvalues greater than $10^{-7}$ and takes a square-root factor. Divide the resulting ordinary vector by $r^k$ before interpolation. At zero use the limiting series. At the endpoints of each sixteenth take the values and first two derivatives in the local coordinate. The first three quintic Bernstein coefficients are $v_0$, $v_0+v'_0/5$, $v_0+2v'_0/5+v''_0/20$. The last three use the other endpoint and reverse orientation. Round the coefficients in units of $10^{-17}$. Round $q$ in units of $10^{-9}$ and take the stated rational $\beta,\eta$.

To compare the extraction in fresh output use

~~~python
from pathlib import Path
from extract import extract
extract(Path("ada3.npz"), Path("candidate-test.txt"))
~~~

The original environment reproduced [witness.txt](witness.txt) exactly from this archive. Other numerical libraries may choose different signs or bases in an eigenspace. Verification begins with the pinned integer file. There is no need to approximate a real optimum or bound the interpolation error relative to the search vector. The rational polynomials define the functions tested.

## Complementary diagonals

Separate interval minima on the two diagonals gave an inconclusive lower bound even at denominator 16384. The gradients oppose one another along the circle $r^2+s^2=4$. Subtracting the same multiple of the square on both intervals compensates this first-order change. Choosing the secant slope of the longer interval in the squared variable makes its adjusted computed endpoints equal. This gave strict margins already at denominator 8192.
