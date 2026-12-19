# Natural block recognition at every odd field size

## 1. The statement

Let $J=S(V)$ be the projective simple quotient of an odd classical group in natural dimension $h\ge32$ over parameter $q=p^f$. Include the linear, unitary, symplectic and both odd and even dimensional orthogonal spaces. The unitary matrix field has order $q^2$. Let $S$ be a nonabelian simple group. Suppose it is alternating, has an indexed Lie witness, or satisfies the residual test in §5. For an automorphism $\alpha$ of $S$ of order dividing two we have the following version of [NaturalSections §§1–2](../lifting/NaturalSections.md).

* For an alternating or indexed Lie witness, $\operatorname{Out}(S)$ has no section isomorphic to $J$. No outer test is needed on residual groups for the transport below.
* If $J$ is a composition factor of $C_S(\alpha)$, then $S$ is odd classical in characteristic $p$. The factor is a natural block of [TypeAFactors §3](TypeAFactors.md) in exactly the family, dimension and parameter of $J$. For the identity action take the whole simple group. The ambient dimension is at least $h$ and the parameter is one of $q,\sqrt q,q^2$.

The induced identifications are natural projective semilinear identifications, allowing duality for the linear case. The transport statements of NaturalSections §§3–4 hold in this range. Use [FixedAction §§5,7](FixedAction.md) for the entry into the layer in NaturalSections §3, so the second conclusion alone suffices there. This replaces [LongField §2](../lifting/LongField.md) without its lower bound on $q$.

We first prove a separate rank estimate. A section always allows a subgroup followed by a quotient. We write $\rho_\ell(X)$ for the largest rank of any elementary abelian $\ell$-section of $X$. This is monotone under taking sections. If $P$ is a Sylow $\ell$-subgroup of $X$ then $\rho_\ell(X)=\rho_\ell(P)$, by taking a Sylow subgroup in an upper term and projecting it. A subgroup of a direct product of $r$ cyclic $\ell$-groups has elementary abelian sections of rank at most $r$, by successively intersecting and projecting away one coordinate.

## 2. A rank bound from an extension of the split group

For every indexed exceptional or half row in matrix characteristic $u$ we claim
$$
       \ell\ne u\quad\Longrightarrow\quad
       \rho_\ell(S)\le r+v_\ell(|W|)\le
       \begin{cases}27&\ell=2,\\13&\ell\text{ odd},\end{cases}       \tag{1}
$$
where $r\le8$ and $W$ are the **absolute** rank and reflection group of its split letters. This includes the small derived groups. It does not require an order formula for the twisted group or a list of its torus normalizers.

First $W\le\operatorname{GL}_r(\mathbf Z)$ on the root lattice by [RootMatrices §1](RootMatrices.md). For a prime $b$ the kernel of reduction modulo $b$ has no torsion of prime order $\ell\ne b$. Indeed if $I+b^j A$, $j\ge1$, has some entry of $A$ nonzero modulo $b$, its $\ell$th power differs from $I$ modulo $b^{j+1}$ by the nonzero matrix $b^j\ell A$. Apply this to the Sylow $\ell$-subgroup of $W$. At $\ell=2$ reduce modulo three and at odd $\ell$ modulo two, adjoining trivial coordinates to reach dimension eight. Hence
$$
 \begin{split}
 v_2(|W|)&\le \sum_{j=1}^8 v_2(3^j-1)=1+3+1+4+1+3+1+5=19,\\
 v_\ell(|W|)&\le v_\ell(1\cdot3\cdot7\cdot15\cdot31\cdot63\cdot127\cdot255)
                 \le5 \qquad(\ell\text{ odd}).
 \end{split}
$$
The bounds use the linear group orders by counting bases.

By [IntegralSaturation](IntegralSaturation.md) and [FixedCells §1](FixedCells.md) the group $S$ is a section of the split matrix group over some common finite field of size $w_0$ in characteristic $u$. A further field extension preserves that inclusion of the split groups by keeping the same letter words. Choose one of size $w$ with
$$
                        w\equiv1\pmod{\ell^{20}} .
$$
For instance use extension degree equal to the multiplicative order of $w_0$ modulo $\ell^{20}$, at most $\ell^{20}$. In particular this is allowed when $\ell$ is the defining prime of the **source** $J$ but not the host.

By the unique split cells of [RootMatrices §§3–5](RootMatrices.md), or [FixedCells §2](FixedCells.md) with trivial diagram action, the split group has order
$$
                w^{|\Phi^+|}(w-1)^r\sum_{\sigma\in W}w^{|I(\sigma)|}.
$$
Its split torus has order $(w-1)^r$ with the $r$ independent cyclic coordinates of those papers. The sum is congruent to $|W|$ modulo $\ell^{20}$ and therefore has valuation exactly $v_\ell(|W|)$. In a Sylow group $P$ containing the $\ell$-part $A$ of this torus we obtain
$$
                             [P:A]=\ell^{v_\ell(|W|)} .
$$
For $Y\le P$ and any surjection onto an elementary abelian group, the image of $Y\cap A$ has rank at most $r$ and index at most $[Y:Y\cap A]\le[P:A]$. This proves (1) without assuming $A$ normal in $P$.

## 3. The sections that distinguish the large blocks

For $J$ in §1 we have
$$
                    \rho_2(J)\ge28,\qquad \rho_p(J)>2h.        \tag{2}
$$
We include the construction to account for all central quotients.

Each space has at least seven disjoint four-dimensional ordinary or hyperbolic summands. In the linear, unitary and symplectic cases a summand supplies two commuting copies of $\operatorname{SL}_2(q)$ on orthogonal or separate pairs. The unitary plane copy is the determinant-one action on a hyperbolic pair with alternating form multiplied by a nonzero trace-zero scalar, giving a Hermitian form. In orthogonal type identify the hyperbolic four-space with two-by-two matrices of norm determinant. Use left multiplication and inverse right multiplication by determinant-one matrices. These are in the derived isometry group also at $q=3$. For instance conjugation by $\operatorname{diag}(-1,1)$ on the matrix algebra is an isometry inverting each upper and lower unipotent on each of the two acting groups, and every such unipotent is a square. The two actions commute and intersection of their images is central.

Each copy of $\operatorname{SL}_2(q)$ contains a quaternion group of order eight. Explicitly use
$$
                  \begin{pmatrix}0&1\\-1&0\end{pmatrix},
                  \qquad\begin{pmatrix}a&b\\ b&-a\end{pmatrix},
                  \qquad a^2+b^2=-1 ,
$$
where two sets of $(q+1)/2$ squares or translated negatives of squares meet. These matrices anticommute and square to $-I$. The product of the fourteen quaternion groups projects to $J$ with kernel contained in the product of their centers. Indeed on each pair the action of any element mapping to an ambient scalar is scalar, and on the determinant four-space a left-right product acting as scalar has both multipliers scalar, by applying first to the identity matrix and then to every matrix. Hence the elementary quotient by the fourteen centers is still a section of $J$, giving $28$.

For the other estimate put $d=\lfloor(h-2)/2\rfloor$. In the linear group use rectangular matrices on two disjoint sets of $d$ positions. In a formed space use $d$ hyperbolic pairs and shears with upper right block $M$, the diagonal blocks identity. Take skew-symmetric matrices over the parameter field with zero diagonal for unitary or orthogonal spaces, and symmetric matrices for the alternating form. The orthogonal shears preserving the norm are in the derived group by conjugating a single two-index shear by a sign on one hyperbolic pair and taking commutators. The entries survive projective projection. We obtain an elementary abelian group of rank at least
$$
                   d(d-1)/2\ \ge\ (h-3)(h-5)/8>2h .
$$
In particular $d\ge15$ and the rank is at least 105. This second construction also works in characteristic two for classical blocks of dimension at least 32, with the orthogonal shears alternating. There they are the two-index operations in [B5 Orthogonal §1](../../B5/Orthogonal.md), equivalently commutators using a third index in the elementary linear group on the positive coordinates. In odd orthogonal dimension in characteristic two use the symplectic quotient on dimension one less, with at least $d$ pairs.

By (1) an exceptional or half row cannot have $J$ even as a section. Use $\ell=2$ in odd host characteristic, and $\ell=p$ in characteristic two.

For a matrix group of degree $e$ outside characteristic $\ell$,
$$
               \rho_\ell\le e+v_\ell(e!)\le2e.                 \tag{3}
$$
Indeed on a Sylow subgroup the monomial argument of [TorusRank §1](../lifting/TorusRank.md) gives a diagonal kernel on $e$ lines and a permutation quotient, so the index calculation of §2 applies. For $e\le15$ the bound is at most $15+v_2(15!)=26$. This excludes any small classical host or small natural block of these dimensions, using $\ell=2$ or $\ell=p$ as before. For an odd-dimensional orthogonal block in characteristic two represented by its symplectic quotient one can use the smaller degree.

For the remaining classical hosts the nonsolvable composition factors of the fixed groups arise from the natural blocks of [TypeAFactors §3](TypeAFactors.md) and [EvenFactors §§2–4](EvenFactors.md). Suppose a block of dimension $e\ge16$ has projective simple group isomorphic to $J$. If its characteristic $u$ differs from $p$, (2)–(3) first imply $e>h$. Thus $e\ge32$ and the reverse argument gives $h>e$. This contradiction covers all changes of characteristic.

## 4. The equality comparisons

For alternating hosts of degree at least eight the nonabelian composition factors of the fixed groups can only be alternating, by [B5 Alternating §1](../../B5/Alternating.md) and the action on spare letters and on transposition pairs. If $J=A_j$, [LargeAlternating §2](../lifting/LargeAlternating.md) gives $j\le8h$ for $j\ge16$ since $J$ is a section of the natural matrix group. On the other hand
$$
                  j/(p-1)\ \ge\ v_p(j!)\ \ge\ fh(h-2)/4
$$
by the defining-prime orders of TypeAFactors §2. This forces $j\ge15h$, covering also the small degrees. Smaller alternating hosts are excluded by order. The outer assertion in §1 holds for the alternating and indexed Lie witnesses by the solvable descriptions used in [NaturalSections §1](../lifting/NaturalSections.md) and [LargeAlternating §3](../lifting/LargeAlternating.md), with the degrees below eight covered even by the bound $(8!)^{16}$ on their automorphism orders.

We are left with two classical types in the same odd characteristic, both in dimension at least sixteen. Their parameters agree by the order of the center of a Sylow subgroup at $p$, proved in TypeAFactors §2. Use the defining-prime exponents over this parameter
$$
     a(a-1)/2,\qquad r^2,\qquad r(r-1)
$$
in linear or unitary dimension $a$, symplectic dimension $2r$ or odd orthogonal dimension $2r+1$, and even orthogonal dimension $2r$, respectively.

If a linear or unitary group equals a group of one of the other three types, then $a\ge23$. Indeed if $a<32$ the other dimension is at least 32 and $r\ge16$, so the exponent is at least $240>22\cdot21/2$. Equality of exponents also gives $r\le3a/4$, since $(3a/4)(3a/4-1)>a(a-1)/2$ for $a>4$. But after dividing the orders by the square of their common defining-prime part, the first is at least $q^{a-1}/(2a)$ and the second at most $4q^r$. For the sharper first bound use the scalar divisor at most $a$ and $\prod_{j=2}^a(1-q^{-j})>1/2$ directly in TypeAFactors (2). This contradicts
$$
               3^{a-1-r}\ge3^{\lceil a/4\rceil-1}>8a .
$$
For the final inequality start at $23,24,25,26$ and multiply by three in steps of four.

The remaining comparisons in [NaturalSections §2](../lifting/NaturalSections.md) apply. In detail the exponent determines $a$ in type A, and the pre-scalar ratio of unitary to linear orders lies strictly between $1$ and $1+1/(q-1)$ by TypeAFactors §5, too small for the ratio of the scalar divisors. The integer $r(r-1)$ is strictly between two successive squares. At the same even orthogonal dimension the two signs differ in order by TypeAFactors §2. To distinguish the odd orthogonal and symplectic groups of rank $r$ count conjugates of a Sylow center at $p$. The orthogonal count on singular planes has extra factor $(q^{2r-2}-1)/(q^2-1)>1$ over the symplectic count on lines by NaturalSections §2. All isomorphisms of the resulting common simple group have the stated natural form by the automorphism results used there, with the dimensions above triality. This proves §1 for all unbounded rows.

## 5. What is needed on residual groups

For a residual nonabelian simple $S$ the exact test for this application is that no fixed group of an automorphism of order dividing two has composition factor $J$. The following are sufficient even uniformly over all $h\ge32$ and all odd $q$.

It suffices that $|S|\le2^{740}$. Indeed [ClassicalCharts (4)](ClassicalCharts.md) gives
$$
              |J|\ge q^{h(h-1)/2}/16\ge3^{496}/16>2^{740}.
$$
Here only the order calculation in TypeAFactors §2 is used. Its constant is valid already at $32$, by the product bound and the orthogonal index and scalar divisors of product at most eight. For the linear and unitary case $q^{h^2-1}/(2h)$ is larger.

For the separate stronger outer assertion, which is unnecessary here, $|S|\le2^{740}$ and generation by two elements suffice, since $|\operatorname{Aut}(S)|\le |S|^2$ and $|\operatorname{Inn}(S)|=|S|$. For actual presentation rows the two-generator calculations of [the row map](README.md) give this second input conditional on the specified finite relations. No order bound on those rows follows merely from the number of generators.
Without any generator information the simpler bound $|S|\le2^{27}$ suffices by subgroup growth and the bound $|\operatorname{Aut}(S)|\le2^{27^2}$. Neither this stronger numerical bound nor a generator hypothesis is required in §6.

## 6. Application to lifting and recognition

With the fixed-group test on the residual rows for all source dimensions at least 32, the lift in [LongField §§3–5](../lifting/LongField.md) holds for all odd parameters. To make the change precise, use the smaller frames of §3 of that paper with sign summands of dimensions four or eight, on components of dimension at least 64. The individual eigenspaces have dimension at least 32, so §1 here supplies exactly the comparisons used on them. The joint spaces have dimension at least eight. The common eight and diagonal comparisons use these same dimensions. At a commuting involution, a component of dimension at least 128 supplies a fixed special block of dimension at least 64. The new parameters under extension or descent are still odd prime powers and hence at least three. Thus the transport conclusion (4) there holds without the hypotheses $q\ge Q^4$ and $q\ge Q$ on the two sides. In its last proper-normalizer argument the dimension is initially at least 136 and the continuing dimensions at least $136-8=128$, so the same argument applies with no parameter loss to track. In particular if a component at $X_t$ has dimension at least 136 then every odd classical component there of dimension at least 64 has a quasisimple canonical lift centralizing $U_t$.

Consequently the conclusions of [ClassicalCharts](ClassicalCharts.md) and [ClassicalMaximum](ClassicalMaximum.md) hold for
$$
                            n\ge160,\qquad q\ge3\text{ odd} ,
$$
under the proper-section witnesses of §1. For clarity, the hypotheses allow all nonabelian simple sections of proper subgroups to be alternating, to have indexed Lie witnesses, or to have order at most $2^{740}$, with no further conditions in that last case. Use FixedAction §§5,7 also in the initial selection of ClassicalMaximum. The initial lift is at dimension at least 160. At a support-sixteen sign the complementary lifts have dimension at least $n-16\ge144$. In the final normalizer calculation the dimensions of the compared blocks are at least $n/2-16\ge64$. The comparisons of norms, primitive divisors and signs in those papers already use just $q\ge3$. No size condition on the ambient field is left.

For the arithmetic bounds, in (1) the auxiliary extension degree is at most $\ell^{20}$ over the common finite field already bounded by IntegralSaturation. The primes needed there are two or $p$, with $p\le |J|$. One may list extension fields and matrices directly in the power bounds of Part I. The reflection action is by integral matrices of bounded rank on a fixed finite list of roots, and the reductions are on these matrices. The group, section, subnormality and composition-factor operations elsewhere are the searches of NaturalSections and LongField. Thus the argument uses finite calculations and induction in the sense of [I.1](../../OddOrder/01-arithmetic.tex).
