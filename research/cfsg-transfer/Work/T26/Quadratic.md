# Quadratic action one above the rank

This is the nonabelian primitive part of the alternative obtained in [T22, 22.8](../T22/OneMore.md). We use the following abstract inputs to allow applications at other local ranks. Write $X,R,M,C,Y,W,Y_*$ as in [N](Normalizer.md) and [M1](Module.md). Here $r_3(X)\le3$. Let $E$ be a nontrivial simple binary module of $X$ with action kernel contained in $C$. We assume the nonabelian description of [VisibleKernel, equation (2)](../../HighRank/large/VisibleKernel.md) on this module. Thus $Y_*=X/C$ embeds into the automorphisms of its socle $N=\prod N_i$ with isomorphic nonabelian simple factors, and the action image has the commuting perfect odd central lifts of these factors. This part is an input, since the original proof with displacement at most rank would not itself suffice for a cost of rank plus one.

Suppose $D\triangleleft W$ and $D$ is a Sylow 2-subgroup of a normal subgroup $D_M$ of the image of $M$ in $Y_*$. In the application $D=UR/R$ in $W$, and one takes the image of $M\cap O_{p'}(H)$ in $Y_*$. The Sylow assertion follows since $U=T\cap O_{p'}(H)$ is Sylow at two in that intersection, and the image of $W$ in $Y_*$ is isomorphic to $W$. Assume further

$$
 \begin{aligned}
    d_E(J)&>r_2(J) &&(1\ne J\le W\text{ elementary}),\\
    B&\le D \text{ elementary},\qquad j=r_2(B),\qquad
        r_2(B\cap Z(D))\ge2,\\
     [E,B,B]&=1,\qquad d_E(B)=j+1 .
 \end{aligned}
\tag{1}
$$

The individual row proofs below preserve the [catalogue input boundary of M1](Module.md). We need no classification of all near-minimal binary modules.

## 1. A full-cost involution

For $b\in B$ of fixed codimension $j+1$,

$$
          C_E(b)=C_E(B),\qquad C_{\widehat Y}(b)\le N_{\widehat Y}(B)
\tag{2}
$$

where $\widehat Y$ denotes the image on $E$. Indeed the full subgroup of $\widehat Y$ acting trivially on both $C_E(B)$ and its quotient in $E$ is elementary abelian by the block matrices. It contains $B$ by quadraticity, and has rank at most $j$ by strictness in (1), since any elementary group in the image is conjugate into the image of $W$ by Sylow conjugacy. Thus it equals $B$ and the assertion follows.

Suppose $B$ preserves the factor $N_i$ and its projection $B_i$ to $\operatorname{Aut}(N_i)$ contains the nonidentity inner involution $b_i$ induced by such a $b$. Then

$$
                    B_i\cap N_i\triangleleft C_{N_i}(b_i).
\tag{3}
$$

Indeed $b$ acts on the perfect lift of $N_i$ by the inner involutory lift, since the possible discrepancy is a homomorphism from a perfect group into its center. Every preimage in this lift of an element centralizing $b_i$ is fixed by $b$. The central discrepancy has odd order and its square is one since $b$ is an involution fixing the center. Use (2) and project. The intersection is already in the centralizer by abelianness of $B_i$.

We also note that $D\cap N$ contains the projection of any intersection $D_M\cap N$ with a Sylow 2-subgroup in $W$, by $D\in\operatorname{Syl}_2(D_M)$ and $D\le W$. In particular if $D_M$ contains the inner Sylow in one factor then $D$ contains that Sylow.

## 2. Odd and sporadic rows using the inner displacement tests

Use the exclusions independent of displacement in [Cubic §3](Cubic.md). For a row treated there by [StrongCosts](../../HighRank/large/StrongCosts.md), choose any orbit of factors with nontrivial action. Its kernel in $B$ must be trivial, since otherwise strictness on the kernel and the strict orbit cost on its fixed space would total at least $j+2$. The fixed-space filtration and the induced automorphism comparison are exactly those used in Cubic §3.

If the orbit has size $2^a\ge2$ then the bounds $2^a l$ against rank at most $h+a$, $2^{a-1}l$ against $o+a$ for a nontrivial outer-only kernel, and $2^{a-1}l$ against $a$ in the purely permuting case all exceed the rank by at least two. Here $h,o$ bound elementary automorphism and outer ranks, and $l$ is the inner cost from the cited tests. Indeed $l\ge4$, $l>h$ and $l>2o$ suffice, and for the small symplectic case $l=4,h\le5,o\le1$ suffice as well. Thus $B$ stabilizes each factor and projects faithfully to any active one.

We give the checks on the remaining singleton comparisons, including the places where an integer margin of one would not suffice.

### Sporadic groups and Suzuki groups

The only sporadic positions needing a module test are $0,5,7,14$, in the numbering of [StrongSporadic](../../HighRank/large/StrongSporadic.md). At $0,5$ the ranks are at most two and three and inner costs at least four and nine, with no outer action. At $14$ the computed 87 involutions in the Sylow group give inner rank at most six, since $2^7-1=127$. The outer bound one therefore gives $j\le7$ and inner cost at least nine. An inner member necessarily occurs since $j\ge2$.

At $7$ we have $j\le5$ with inner rank at most four and outer rank at most one. Inner cost at least six forces $j=5$, so the inner intersection has rank four and every nonidentity member of it has full cost. But by (3) this intersection is a normal elementary subgroup of the involution centralizer, in its 2-core. The core in [JankoThree §§2–3](../../HighRank/transfer/JankoThree.md) has only eleven involutions, fewer than fifteen. This excludes $7$.

For the Suzuki groups the stronger bounds in [G §3](Gap.md) give cost at least twice the rank also for singleton orbits, impossible at $j\ge2$.

### Odd linear and unitary groups

Use [StrongOddA §§1–4](../../HighRank/large/StrongOddA.md). In the linear row the rank bound is at most eight and the outer bound at most three. A cost of at least twelve for inner involutions suffices for both inner and outer cases by the halved estimate for outer involutions. At $n=q=3$ the bounds are three and one, with inner cost at least four. Thus $j=3$, and (3) would give a normal elementary subgroup of rank at least two in the centralizer of $\operatorname{diag}(-1,-1,1)$ in $\mathrm{SL}_3(3)$. This centralizer is $\mathrm{GL}_2(3)$, which has no such subgroup. Indeed any elementary plane has a nonscalar involution with two different eigenlines, whose conjugates do not all commute.

At $n=4,q=5$, the rank bounds are five and two. Any projective linear involution costs at least six, including a possible diagonal outer component. In fact in the nonsplit case use the determinant-adjusted conjugation on one quadratic line in StrongOddA §2. The product with the conjugate is a nontrivial split inner involution, of cost at least twelve. In the split case interchange two basis vectors in opposite eigenspaces, correcting the determinant by a diagonal operation. Again the product is a split inner involution of cost at least twelve. These products on the module belong to the perfect lift by the commutator calculation, and taking an odd power to get the involutory lift does not increase rank. The graph quotient has order at most two, so a projective linear member occurs. Thus $j=5$ would be necessary. The inner intersection has rank at least three and includes a nonidentity split involution. Indeed the square class of the scalar square of a representative is a homomorphism on a projectively commuting elementary group. The commutator of two such matrices is $\pm I$, since their squares are scalar, and $-1$ is a square here. Its kernel consists of split involutions and identity. The split inner cost of twelve is impossible.

In the unitary rows the bounds are $h\le7$, $o\le2$, with inner cost at least eight. The outer-only case is impossible by the halved cost. The only possible equality is $j=7$, $n=7$, $q=5$ by the displaced-weight estimates and the table of ranks. The two eigenspaces of an inner involution are nondegenerate and of different sizes. Its projective centralizer contains the special unitary groups of the eigenspaces. The normal elementary subgroup of rank at least five required by (3) must preserve the two eigenspaces. Its projection to each projective unitary group of dimension at least two is trivial. Indeed that projection is normalized by the projective special unitary subgroup, so its commutator with that subgroup lies in the intersection, a normal 2-subgroup of the special projective group. The latter has none by the elementary simplicity calculation for the indexed classical charts, including $\mathrm{PSU}_2(5)=\mathrm{PSL}_2(5)$. The centralizer of the special subgroup in the projectivities is trivial. This also follows by commuting with the determinant-one diagonal norm-one scalings and the determinant-adjusted coordinate permutations in an orthonormal basis, lifting projective commutation by perfectness. Thus only scalars on the two spaces remain, of projective elementary rank at most one, impossible.

### Symplectic, orthogonal and exceptional odd groups

Use [StrongOddForms](../../HighRank/large/StrongOddForms.md). The orthogonal translation estimate exceeds eighteen for $q\ge5$ and $n=7,8$ in its final two dimensions, enough against $h,o\le8$. For symplectic groups at $q\ge7$ use $h\le6,o\le2,l\ge9$. At five write the dimension as $2r$, $r=2,3$. Here $h\le r+2$, $o\le1$. A nonidentity inner element occurs and costs at least four. If its representative squares to $-I$ it costs at least six. When every inner representative has square $I$, the lifts commute by squaring products and simultaneous eigenspaces are pairwise orthogonal symplectic spaces. There are at most $r$ such spaces, so the projective inner rank is at most $r-1$.

For $r=2$, $j=3,4$ would thus require the cost six, impossible. For $r=3$ we sharpen both estimates directly. For square $I$ take a Lagrangian with one line in each hyperbolic pair, using an orthogonal splitting into pairs of the two eigenspaces. On it the involution has signs of multiplicities one and two. For square $-I$ take one entire eigen-Lagrangian with scalar $\alpha$, $\alpha^2=-1$. In either case the opposite Lagrangian is invariant as well. Use the symmetric three-by-three upper block and $\mathrm{GL}_3(5)$ instead of the two-by-two block of StrongOddForms §2. Its preimage is abelian by the identical independent-vector scaling argument there, and taking differences by a Levi scalar whose square differs from one gives its invariant additive lift. For rank $h_0=1,2,3$ the orbit consists of all symmetric forms of that rank and one discriminant type. For rank one this gives $(125-1)/2=62$ forms, at most $(5+25-2)/2=14$ fixed by the mixed signs. For rank two there are 31 possible radical lines with at least $5(5-1)^2/2=40$ forms per line by the two-space calculation there. For rank three take diagonal forms of the prescribed type with three nonzero entries and conjugate by all upper unitriangular matrices. These forms are distinct by triangular elimination and number $4^3\cdot5^3/2=4000$. Under the mixed signs a fixed symmetric matrix belongs to the four-dimensional block diagonal space, of size $625$. Under the scalar none is fixed except zero. In all cases opposite pairs of moved weights cost more than six, sufficient.

For [StrongOddExceptional](../../HighRank/large/StrongOddExceptional.md) the half row and split $G_2$ at $q\ge5$ have ample margin. In triality $h\le6,o\le2,l\ge7$ and in split $G_2(3)$ the bounds are five, one and six. In both cases only full rank $j=h$ could survive and the inner intersection would have rank at least four. Take an inner involution in it and use (3). By the single class calculations of StrongOddExceptional §§3–4 we may take the common central involution of the central product of two determinant-one line groups in [OddActors §4](../../HighRank/large/OddActors.md). This central product has 2-part half the whole inner 2-part. Its intersection with the indicated normal elementary subgroup has rank at least three by the order comparison in the involution centralizer. But any normal elementary subgroup of the central product lies in its common center. Commuting it with either determinant-one factor gives a subgroup in that factor of exponent at most two, hence in its center since the only involution of the factor is $-I$. The two projections to the centerless projective groups must therefore be trivial. This is impossible.

These exclusions did not require a separate bound on the number of factors in the product. The remaining alternating and projective line cases and the other even groups are dealt with in [the continuation](QuadraticRows.md).
