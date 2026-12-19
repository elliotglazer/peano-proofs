# Displacement and short orbits on the elementary odd group

All dimensions in a fixed codimension $d_A(B)$ are binary. Let $P$ be elementary abelian of rank $r\ge4$ at an odd prime $p$. Let $S$ be a 2-group acting on $P$, and let $A\ne0$ be a binary module for $P\rtimes S$. Assume

$$
 S\text{ acts faithfully on }P/C_P(A).
\tag{1}
$$

In particular $S$ acts faithfully on the set of occurring weights of $P$, since their common kernel is $C_P(A)$. It also acts faithfully on $P$. The actions on $P$ and on $A$ are allowed to arise by different quotient maps from subgroups acting on a larger group. We only need the indicated compatibility.

A nonzero binary subspace of $A$ will be called controlled if it is normalized by a plane of $P$. Under the [local hypothesis](PROJECT.md) its full normalizer, hence also its centralizer, belongs to $H$ when $A$ is the actual subgroup in $H$ with this action of $P$. The same works in each conjugate. We use three facts.

**W1.** For $p\ge5$, $d_A(B)\ge 2r_2(B)$ for every elementary $B\le S$. In equality, including $B=1$, $C_A(B)$ contains a nonzero vector centralized by a plane of $P$.

**W2.** For every involution $b\in S$, $[A,b]$ contains a nonzero subspace centralized by a plane. If some weight $\lambda$ and $\lambda^b$ are linearly independent over $\mathbf F_p$, we can take the dimension at least $f=\operatorname{ord}_p(2)$.

**W3.** Suppose $b,t\in S$ and the mixed displacement $(t-1)(b-1)$ on right modules has nonzero restriction to the weight $\lambda$ after scalar extension. Unless the three differences from $\lambda$ among

$$
                 \lambda,\quad \lambda^t,\quad\lambda^b,\quad\lambda^{tb}
\tag{2}
$$

span a space of dimension at least $r-1$ over $\mathbf F_p$, the binary image $[A,t,b]$ contains a controlled subspace. In particular the exceptional configuration is possible only for $r=4$, with the four weights affinely independent.

## Proof

Work over $k=\mathbf F_{2^f}$, fixing a primitive $p$th root of unity there. Commuting diagonalizable matrices give individual weight spaces $A_\lambda$ indexed by linear forms on $P$. The Frobenius automorphism on scalars sends $A_\lambda$ to $A_{2\lambda}$. Whenever a subspace constructed below is not defined over the binary field, add its Frobenius translates and descend. Indeed the unique reduced echelon basis of a Frobenius-invariant subspace has entries fixed by squaring, so is binary. This also preserves dimension and commutes with taking the kernel or image of a binary linear map.

On a $B$-orbit of weights of size $2^a$, a $B$-fixed vector is determined by its component on one member. The fixed codimension on their sum is at least $2^a-1$. For $a>0$ a scalar multiple of a nonzero weight in its own orbit can only be that weight or its negative, by the exponent of $B$. Therefore each such orbit has at least $f/\gcd(2,f)$ distinct Frobenius translates. For $p\ge5$ this number is at least two, as $f\ge3$. Take one orbit per Frobenius class. On it the permutation image of $B$ has rank $a$ by abelianness. These permutation representations together are faithful by (1), so the sum of the $a$ is at least $r_2(B)$. This proves W1 by $2^a-1\ge a$.

In equality every moving orbit has size two, since the last inequality is strict for $a>1$. On any orbit of size one or two the group $B$ has a nonzero fixed vector on the sum of its weight spaces, by the fixed-vector property of a 2-group. This sum and all its Frobenius translates are centralized by a plane, by killing at most two linear forms on $P$. Descent proves the last assertion of W1. This fixed-space argument itself works at $p=3$ whenever at least one orbit has size one or two.

For W2 use a weight moved by $b$, supplied by (1). The image under $b-1$ of $A_\lambda$ is nonzero since the two components lie in different spaces. Their direct sum and its Frobenius translates are again centralized by a plane. With linearly independent weights the $f$ conjugate pairs are disjoint as sets of weights. This gives the dimension assertion.

For W3 take the image of $A_\lambda$ under $(t-1)(b-1)$. It lies in the sum on (2). A plane on which all four linear forms agree acts by scalars on that sum, so normalizes the image. It also acts by scalars separately on each Frobenius translate of the sum. The plane exists when the rank of the differences is at most $r-2$. Adding Frobenius translates of the image and descending proves W3. We use normalization here, not pointwise centralization. In particular the exceptional configuration at $r=4$ is defined by **affine** independence, and may have linear rank three. $\square$
