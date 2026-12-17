# PG analysis · a direct quadratic argument

Edited derivation for [quadratic](../quadratic.tex). It uses only the arithmetic law conventions of R37 §0. Its additional input is the elementary finite character calculation in `pb:quadratic` of R38, which can also be obtained by averaging one difference. Here the entries on unordered pairs are symmetric, with no diagonal specified.

## Testing with two sets of columns

Let \(F(X)\) be the product of all phases supported in \(X\), and let \(A,B\) be disjoint infinite pools of sites. Finite integer combinations of columns on distinct rows test the supremum \(D\) of the orders of disjoint rectangular column groups. On occurrence of any particular test its invariant projection has positive value almost surely on that occurrence. Placement averages on \(A,B\) converge to the same projection. Thus almost surely every successful lower test can be realized on these pools. The conclusion holds for all prescribed countably many splittings and cofinite subpools at once. The word “prescribed” matters for this assertion.

On \(D=\infty\), take uniform independent subsets \(S,S'\) of the first \(m\) columns and a Følner-distributed row count \(k\) independent of the array and the column choices. For any invariant test \(Y\) of modulus at most one, shift \(k\) by \(|S|\) before squaring the tested mean. With \(m\) fixed the error tends to zero. Cauchy in \(Y\) leaves
\[
 \mathbb E F(S)\overline{F(S')}\prod_{i\in A_k}
 e\Big(\sum_{j\in S}a_{ij}-\sum_{j\in S'}a_{ij}\Big).
\]
Row-only sampling shows that the limit is bounded in modulus by the probability of equal column sums. Indeed a unit sequence \(g_i\) has empirical mean \(b\) and the invariant projection of its \(k\)-fold product is \(b^k\). The Følner limit is the event \(b=1\), which entails all entries are one because \(1-\Re g_i\ge0\).

The largest atom of a subset sum tends to zero for the relevant column lists. If infinitely many different elements occur, iteratively avoid the finitely many differences of old subset sums to get \(l\) columns with all subset sums different, so each point has probability at most \(2^{-l}\). Otherwise some element has infinite order and repeats arbitrarily often almost surely by exchangeability. On \(l\) of these columns the largest mass is \(2^{-l}\binom l{\lfloor l/2\rfloor}\). The even subsequence is the product of factors \(1-1/(2j)\), tending to zero by grouping \(j\) in successive powers of two. Further independent summands cannot increase the maximal point mass. This proves the claim after the first count limit, by bounded convergence in \(m\). Without repetition one exceptional infinite-order column can leave collision probability \(1/2\) indefinitely. See PG-M8.

## Filling the diagonal without choosing a model in advance

For finite \(D\), \(G\) is the column group on rows \(A\) from columns \(B\), \(H=\widehat G\) and \(u_i\in H\) evaluates at row \(i\in A\). The \(u_i\) off any finite list still separate \(G\), since deletion preserves the order. They generate \(H\) by finite character extension and separation. To insert column \(i\) from \(A\), remove row \(i\) and adjoin that column. The order remains \(D\), so it lifts uniquely to \(g_i\in G\). For a list of coefficients with \(\sum c_i u_i=0\), test \(\sum c_i g_i\) on a row \(j\) outside the support. By symmetry the result is \((\sum c_i u_i)(g_j)=0\). The unused evaluations separate the group. This gives a well-defined map \(T:H\to G\), onto because a further infinite split of \(A\) already exhibits \(D\) different column combinations. The equal orders give an isomorphism. This produces a symmetric perfect \(B'(x,y)=x(Ty)\). The negative test in PG-M7 shows why deleting the row first requires an order comparison.

To lift the pairing, adjoin each generator of relative order \(r\), with a choice \(\theta\) satisfying
\[
 r\theta=P_0(rx)-\binom r2 B'(x,x).
\]
The resulting function on the old group plus a free integer generator has the pulled-back polar. Its value on \((-rx,r)\) is
\(P_0(-rx)+P_0(rx)-B'(rx,rx)=0\), so it descends. This is valid in even order, where a primitive may require phases of order larger than the group itself.

After factoring off \(P_0\), let \(b_i=W_i e(-P_0(u_i))\). Expand \(e(P_0)\) in finite characters. Each singleton sequence \(b_i e(\chi(u_i))\) has limiting product mean zero unless identically one. At most one character works because the labels generate. In that case \(P=P_0-\chi\) has the same polar and the limiting product mean is its uniform phase mean. Averaging the difference first over the base point gives squared modulus \(1/D\) by orthogonality. A perfect pairing alone need not give a nonzero mean if the singleton residual fails this character test.

## Returning to the original law

The labels on \(A\) are first made using an ordering of \(B\), so they need only be equivariant for permutations of \(A\). On a nonzero part the relations \(\sum c_i u_i=0\) are exactly the equalities \(\sum c_i a_{ij}=0\) for every \(j\) off the finite support. This follows from perfection and cofinite generation. Thus the quotient of the free integer list by these relations is an intrinsic finite group. Number it by first distinct representatives. The off-diagonal form fixes the polar everywhere by cofinite generation, and singleton phases fix the normalized quadratic. Its isomorphism class is invariant. Choose a uniform identification with a fixed numbered model of that class. The choice is finite and gives an exchangeable extension. Passing from \(A\) to the original array is legitimate because restriction has the same law and invariant expectations are given by the same placement limits.

For the block conclusion use character tests on a fixed tuple of sums. Under any product component the label law generates \(H\), since a positive mass supported in one fixed proper subgroup would trap the entire list there with positive probability. At a nontrivial character in coordinate \(i\) the expectation of the product is multiplied by \(b_i\ne1\) on translating that count by one. The difference tends to zero by the joint Følner assumption. Integrate the bounded tests and invert finitely many characters. This step uses no independence between block lengths beyond the stated joint translation hypothesis.
