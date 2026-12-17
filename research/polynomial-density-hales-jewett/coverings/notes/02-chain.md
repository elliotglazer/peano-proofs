# A four-entry test sufficient for the three-letter theorem

Let \(X\) be a random Boolean chart on \(N\) sites with the
same mean \(\alpha>0\) at all words, as obtained from
restriction and passage to limits. Assume it has no three
successful endpoints on a common block and exterior.
Put \(x_i=(\beta^i,1^{N-i})\) with all proper pair bits
one, \(0\le i\le N\), and \(F_i=X(x_i)\).
For \(i<j\) take \(D_{ij}\) to be the response on changing
the singletons in \((i,j]\) to zero and also all proper
internal pairs there to zero. This can be read from either
\(x_i\) or \(x_j\). Thus pointwise
\[
                F_i F_j D_{ij}=0 .
\]
Whenever \(i<i'\le j<j'\), the four entries of the rectangle
\((D_{ab})_{a\in\{i,i'\},b\in\{j,j'\}}\) have exactly four
different projected class strings. This test is more
specific than general higher-arity independence.

## A quantitative sufficient condition

Suppose stationary charts with these means are available
in arbitrary dimensions and have the same laws under
plain ordered maps with any common exterior. For each
\(i<j\), \(\mathbb E F_i F_j\) has the same value \(p\),
by grouping \((i,j]\) to one block. Then \(p\ge\alpha^2\)
by the variance of \(\sum_i F_i\) at increasing dimensions.

Choose two successive groups of \(s\) indices each, separated
by a gap of at least one, and let
\(H_{ij}=D_{ij}-\alpha\) on the resulting rectangular grid.
By two applications of Cauchy--Schwarz, pointwise and then
in expectation,
\[
 \left|\mathbb E\,\mathbb E_{ij} F_i F_j H_{ij}\right|^4
 \le
 \mathbb E\,\mathbb E_{ii'jj'}
 H_{ij}H_{i'j}H_{ij'}H_{i'j'}.
\]
The left side is \((\alpha p)^4\ge\alpha^{12}\).
Collisions on the right have weight at most \(2/s\).
In the remaining cases use the ordered three nonempty
blocks \(I=(i,i']\), \(J=(i',j]\), \(K=(j,j']\) after
reordering each pair. Stationarity makes the right side
away from collisions the single centered fourth moment
specified by the table below. In particular this moment
is at least \(\alpha^{12}\) in any such avoiding law.
Arbitrarily small centered tests for this one diagram
among legal laws with the same marginal and stationarity
would suffice.

| entry | I | J | K | IJ | IK | JK |
|---|---|---|---|---|---|---|
| \(D_{ij}\) | 0 | 0 | 1 | 0 | 1 | 1 |
| \(D_{i'j}\) | \(\beta\) | 0 | 1 | 1 | 1 | 1 |
| \(D_{ij'}\) | 0 | 0 | 0 | 0 | 0 | 0 |
| \(D_{i'j'}\) | \(\beta\) | 0 | 0 | 1 | 1 | 0 |

## Limitations

Pairwise independence alone at this graph level has a concrete
obstruction. Take independent uniform binary labels \(Z_i\),
let \(F_i=1_{\{Z_i=1\}}\), \(D_{ij}=Z_i\mathbin{\mathrm{xor}}Z_j\).
The edge entries have mean \(1/2\), are pairwise independent
and independent separately of every vertex. Yet the displayed
forbidden product vanishes, and the centered rectangle has
mean \(1/16\). This is a graph obstruction only, without a
claim that it extends to legal full charts.

Taking \(K\) as a new block and \((I,J)\) as an old prefix
reveals why the pair assertion in ../arity/prefix.tex cannot
just be applied to the two columns. At the 0 setting of \(K\)
the two left settings use *different* crossings on \(I K\).
Even if crossings are auxiliary letters, two 0-side readings
at different auxiliary values are in the same class. One
must justify independence of their joint response. Making
the two readings coordinates of one lifted response by
allowing their crossings to depend on \(I\) also makes the
crossings to unused tail sites depend on \(I\). Then an
actual line changing \(I\) need not have a common exterior.
No such independence has been used in the calculation.
