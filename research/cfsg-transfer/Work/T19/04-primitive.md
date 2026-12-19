# The minimal escaping actions

Keep [(1)–(6)](01-four.md). Let $H$ be minimal by inclusion among escaping subgroups, $P=O_2(H)$, $U=U_H$, $F=U/Z$, $u=vZ$. Write
$$
       D_0=H/P,\qquad W_0=T/P,\qquad B_0=(H\cap M)/P.
$$
The symbol $W_0$ is distinct from $W=C_U(V)$ used in [the nonabelian calculation](02-pair.md).

## 1. Primitivity

Every proper overgroup of $W_0$ in $D_0$ lies in $B_0$ by minimality, including $W_0$ itself. Thus $B_0$ is a unique maximal subgroup over $W_0$. The action on the orbit $\Delta=u^{D_0}$ is faithful by (5) and spanning. Its point stabilizer is $B_0$, so it is primitive. Every nontrivial normal subgroup $J$ gives $D_0=JW_0$ since otherwise $J\le B_0$ and belongs to its trivial core. Also $W_0>1$ by (6).

If a minimal nontrivial normal subgroup $J$ is abelian it is elementary abelian at an odd prime $p$ and has order $p^k$, where $k\le2$ by lifting Sylow groups over $P$ and using $H\le C$. The action of $J$ on $\Delta$ is transitive by $D_0=JW_0$, and is regular since the stabilizers in a transitive abelian group are equal. Thus $B_0=W_0$ acts faithfully on $J$. The action is irreducible by minimality of $J$. Consequently
$$
 D_0=J\rtimes W_0,\qquad W_0\hookrightarrow\mathrm{GL}_k(p),
 \qquad B_0=W_0,\qquad k\in\{1,2\}.                     \tag{16}
$$
In particular $W_0$ contains inversion on $J$. A central involution of $W_0$ has invariant positive and negative eigenspaces, so acts as $-1$. Every elementary abelian subgroup of $W_0$ has rank at most $k$ by simultaneous diagonalization over the odd field.

Otherwise $D_0$ has a unique minimal nontrivial normal subgroup, which is a product of one or two isomorphic nonabelian simple groups. The factors have an actual supplied $K_C$ test since $H\le C<G$. For the proof apply [Socle §1](../../B6/Socle.md#1-the-minimal-normal-subgroup) to the core-free group $D_0$ with no abelian normal subgroup. Its hypotheses here are exactly $D_0=JW_0$ for every nontrivial normal $J$ and elementary odd ranks at most two, the latter by the lifting just used. No odd core or extension of that socle is implicit in this application.

## 2. Odd elementary regular actions

Under (16), $F$ is a quotient of the binary permutation module on $J$, by taking the basis point $j$ to $u^j$. Over a splitting field in characteristic two the weights for $J$ therefore each have multiplicity at most one. Indeed with a primitive $p$th root $\zeta$, the vectors
$$
            \sum_{j\in J}\zeta^{\lambda(j)} e_j
                \quad (\lambda\in J^*)
$$
are a basis by character orthogonality, summing the geometric series on a line where the difference of two weights is nonzero. Their eigencharacters are distinct, so projecting by the same geometric sums separates all weight spaces in a quotient. The surviving weights are invariant under $W_0$ and squaring of characters. They span the dual over $\mathbf F_p$ by faithfulness. Call the number of surviving nonzero weights $d_*$. Then
$$
         d_*\le\dim F\le d_*+1,\qquad
                d_*\ge k\cdot\operatorname{ord}_p(2).    \tag{17}
$$
Indeed each nonzero weight has an orbit under doubling of size $\operatorname{ord}_p(2)$ in one line and at least $k$ lines are needed. Also $d_*$ is even by inversion. An involution of $W_0$ acts on surviving weight lines by permutation in this basis. Its displacement rank equals half the number of weights moved. This rank is unchanged by extension of scalars, by elementary reduction.

### 2a. When $U_C$ is abelian

Take $J_2\le W_0$ as in [(13)](03-distance.md). For rank one let $\tau$ be its generator. Choose a nonfixed weight, which exists by faithfulness. If $\tau$ takes its doubling orbit of size $f$ to a disjoint orbit it has displacement rank at least $f$. Thus $f\le2$, forcing $p=3$. Otherwise $\tau$ acts on that orbit by its unique shift of order two, so $p\mid 2^{f/2}+1$. Here $f/2\le2$ and $p=3$ or $5$. For rank two we must have $k=2$, and $J_2$ contains inversion by the full diagonal sign group in a simultaneous eigenbasis. Hence $d_*/2\le3$ and $f\le3$. For $f=3$ the negatives of the two independent doubling orbits are distinct additional orbits, requiring $d_*\ge12$. Therefore $p=3$ in this case.

For $k=2$ and $p=5$, necessarily $r=1$. In the weight calculation the moved orbit has length four and $\tau$ acts on it by negation. All other weights must be fixed, since the displacement rank is already two. There is a second independent line, on which $\tau$ acts trivially. Therefore the nonzero weights consist exactly of the two sets of four nonzero points on these two lines. They are permuted transitively by $W_0$ on the two lines, by irreducibility. This is a restriction on this exit, not an exclusion.

### 2b. When $U$ is nonabelian

From [(10)](02-pair.md) we have $1\le s\le k$, and $\dim F\le 2s+2$. If $k=1$, (17) and inversion give $p\in\{3,5\}$. For $p=5$ we must have $s=1$, $d_*=4=\dim F$, $e=1$, and $P=U$ extraspecial by (15). The quadratic form on $F$ is split, since $E/Z$ is a totally singular plane. Its isometry group has no element of order five. Indeed identify the form with determinant on the binary two by two matrices using dual hyperbolic pairs. The nine nonzero singular matrices are products of a nonzero column and row. Their sums are singular precisely for agreement of a coordinate, so an isometry acts on the three rows and three columns, possibly interchanging the two families. This action is faithful since the grid spans, and its order divides $2\cdot6^2$. This contradicts (5). Thus $p=3$, $W_0=C_2$, $D_0=S_3$. The orbit has size three, so $\dim F=3$, $e=0$.

If $k=2$, then $d_*\le6$ and the same inversion argument as for rank two above gives $p=3$. The nonzero weights come in pairs on distinct lines of $J^*$ over $\mathbf F_3$. There cannot be exactly three such lines, since a 2-group permuting three objects fixes one and $W_0$ is irreducible. Hence there are exactly two lines, $d_*=4$ and $W_0$ embeds in the signed permutation group on two letters, of order eight. Here $s=1$ or $2$, and $\dim F=4$ or $5$. In the case $\dim F=5$ the invariant quadratic form is nonsingular on the moving four-space. Indeed its polar radical there is invariant under $J$ and hence is a sum of weight spaces over the splitting field. They are transitive under $W_0$, since inversion interchanges the two weights on each line. The polar form is nonzero by noncommutativity and is zero against the fixed line by the odd averaging projection. Thus the moving four-space is nondegenerate. Its two independent weight pairs give perpendicular planes over the binary field. Both planes are anisotropic, since a 3-cycle permutes their three nonzero points and their forms are nondegenerate.

## 3. Finite computations in the proof

All minimality and normality tests in §1 are on subgroup masks in the original table or in its quotients. For the splitting calculation, factor $1+X+\cdots+X^{p-1}$ over the binary field by a smallest-degree nonconstant divisor and use the residue field modulo that irreducible divisor. The root is nonidentity of order $p$, so all $p$ roots occur there. The degree is at most $p-1$. Thus the weights, scalar extensions, order calculation modulo $p$ and diagonalizations require only bounded finite tests and operations of [§6](01-four.md). In the grid argument hyperbolic pairs are constructed by taking a basis of the singular plane, taking polar duals, then adding plane vectors to kill their squares and mutual pairing. No numerical representation table is assumed.
