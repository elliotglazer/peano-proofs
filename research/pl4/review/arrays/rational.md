# A real PL identification of finite complexes gives a rational one

## ARL4-R1. External observation

17 December 2026 UTC. This observation concerns ordinary finite complexes in real Euclidean spaces. It is separate from the number sentence and is not used in its proof. The rational convention is that of A7 `drafts/a7/pl4.tex`, SHA-256 `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175`, lines 496–502. The relevant conclusions are distinguished at 149–61 and 20943–49.

Realize each finite abstract complex by its coordinate vectors. By a real PL isomorphism here I mean a simplicial isomorphism between two finite geometric subdivisions with real vertex coordinates. Equivalently one may start with a homeomorphism affine on the simplices of a finite geometric subdivision. Its image simplices are nondegenerate and meet face to face by injectivity. Intersect that image complex with the original target simplices, triangulate the resulting convex cells by coning their already triangulated boundaries in increasing dimension, and pull back by the affine inverses. This gives subdivisions of the required type. We show that existence of such an isomorphism implies existence of one with rational subdivisions. The new map need not equal the given map.

Let \(T\) be a real subdivision of a finite complex \(K\). Move each vertex of \(T\) to a nearby rational point in the relative interior of its original carrier, so the set of positive barycentric indices is unchanged. This is possible by approximating all but one positive entry by positive rationals and using their complement to one for the last. Interpolate on each simplex of \(T\), obtaining \(F(x)=x+d(x)\). Every \(x\) retains its original carrier in \(K\), by taking the union of the supports of the vertices occurring with positive weights. In particular, on each original simplex, \(d_i(x)=0\) whenever \(x_i=0\), and \(\sum_i d_i(x)=0\).

Make \(d\) Lipschitz with constant \(<1/4\) in the maximum norm on each original simplex. Indeed on a simplex of \(T\) its Lipschitz constant is at most the maximum vertex displacement times the sum of the Lipschitz constants of the fixed affine barycentric functions there, finite by linear algebra. Take a common bound over the finite list and split segments at the simplex faces. This gives injectivity of \(F\) on each original simplex, hence globally by preservation of carriers.

For surjectivity work on one original simplex in its own coordinates. For each vector \(z\) let \(s(z)\) satisfy
\[
 \sum_i\max(z_i-s(z),0)=1,\qquad P_i(z)=\max(z_i-s(z),0).
\]
For fixed \(z\), the function \(t\mapsto\sum_i\max(z_i-t,0)\) is continuous, piecewise affine and strictly decreasing while positive, ranging from arbitrarily large values to zero. Thus \(s\) exists uniquely. It is monotone in each coordinate and adding a common constant translates \(s\) by that constant. These properties bound its Lipschitz constant by one, so \(P\) has constant at most two.

Given \(y\) in the simplex, iterate \(x\mapsto P(y-d(x))\) inside it. Consecutive distances decrease by a factor at most \(1/2\), so by summing the geometric bound the iterates are Cauchy. Real completeness and the closed simplex inequalities give a limit \(x\), fixed by continuity. Set \(s=s(y-d(x))\) and \(I=\{i:x_i>0\}\). Then
\[
 \sum_{i\in I}y_i=1+|I|s,\qquad 0\le y_j\le s\quad(j\notin I).
\]
The first equality uses \(d_j(x)=0\) off \(I\). It forces \(s\le0\), with equality if \(I\) is full. A missing index forces \(s\ge0\) by the second inequality. Thus \(s=0\) and \(y_j=0\) off \(I\). On \(I\) the fixed point condition gives \(x_i=y_i-d_i(x)\). Hence \(F(x)=y\).

Consequently the moved simplices cover every old simplex and remain nondegenerate with exactly the original common faces. They form a rational subdivision isomorphic to \(T\) as an abstract complex. Perform this construction separately on source and target and retain the same bijection on subdivision vertices. In particular exclusion of a rational PL identification with a simplex boundary excludes a real PL identification in the stated sense. This observation makes no claim about arbitrary homeomorphisms or smooth structures.
