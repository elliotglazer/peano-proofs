# The two extraspecial groups and their exact sections

Assume [Charts](Charts.md) and [Fusion](Fusion.md). We use $a^g=g^{-1}ag$ for group elements and the action by left conjugation for matrix representations, so the action of $g$ on the vector of $a$ is the vector of $a^{g^{-1}}$. Commutators are $[a,b]=a^{-1}b^{-1}ab$. The argument below gives a common proof of the pair and section interfaces of [RootPairs](../../HighRank/large/RootPairs.md), [SpinPairs](../../HighRank/large/SpinPairs.md), [CubicPairs](../../HighRank/large/CubicPairs.md) and [Transitions](../../HighRank/large/Transitions.md).

## 1. Ordered chains

Take roots satisfying

$$
        x\sim y\sim z\sim d,\qquad [x,z]=y,\qquad [d,y]=z .
 \tag{1}
$$

Here $\sim$ denotes an edge of the graph in Fusion. At fixed $y,z$ these conditions require opposite vectors for $x,z$ at $y$ and $d,y$ at $z$. Thus there are $2^w$ choices at each end, independently, by [Charts §2](Charts.md) with both lifts. Put

$$
 T=\langle y,z\rangle,\quad K=Q_y\cap Q_z,\quad
 C=C_G(y,z),\quad A=C_{Q_y}(z),\quad B=C_{Q_z}(y),\quad R=AB,
 \qquad J=C_G(x,y,z,d),\quad P=J\cap R .
$$

The two-core action of [Commuting §1](../../HighRank/large/Commuting.md) gives $K$ elementary of rank $w+1$, $A,B$ normal in $C$ of order $2^{2w}$, and $C/R=H$ where $H$ is the point quotient of [ExceptionalPoints §4](ExceptionalPoints.md). This quotient acts on $K/T$ as the tangent residue space and on $R/K$ as two dual copies by the extraspecial pairings. These have no nonzero fixed vectors by the rank orbits. Also $H$ has trivial center. Indeed on the point module each rank-one vector has stabilizer fixing just its line.

* For binary matrices use the stabilizers of each tensor factor. For Hermitian matrices the shears with arbitrary first row off the diagonal under congruence first force the lower block to be zero, then the off-diagonal column to vanish by the trace pairing.
* For bivectors the block groups on the first pair and the remaining four positions leave no fixed component on the mixed block or the remaining exterior square by elementary additions.
* For the 27 positions the block even orthogonal group forces zero in the ten-space. Then the spin additions of [ExceptionalPoints (3)](ExceptionalPoints.md) force zero spin coordinate.

The rank-one vectors span, so every invertible module endomorphism commuting with these groups is the identity. The dual conclusion follows by transposition. We will use this fact twice.

The group $B$ acts on the choices of vectors of $x$ as the regular point group and fixes the vectors of $d$, and $A$ acts in reverse. The two lift choices are toggled independently by $z,y$. Thus $R$ is transitive, all chains are conjugate, $J/P=H$ and $P=C_K(x,d)$ by regularity on the two vector sets. Since $|R|=2^{3w-1}$ and $P\cap T=1$, the map $P\to K/T$ is an isomorphism of elementary groups of rank $w-1$.

The two transpositions of $T^\#$ induced by $x,d$ normalize $C$ and act trivially on $C/R$ because commutators with $C$ lie in $A,B$ respectively. Hence $(xd)^3\in C$ maps into $Z(H)=1$. Since $J$ centralizes this element, the fixed-vector tests on $R/K,K/T$ put it in $T$. The three-cycle $xd$ has no nonzero fixed vector there. Therefore $|xd|=3$. This uses the central image of the cube before inferring anything about its commutation with the ends.

Let $p$ be the vector of $y$ at $x$ and $S=C_G(x,d)$. We have

$$
     \pi_x(J)=(\Gamma_x)_p,\qquad \pi_x(P)=D_p,\qquad S\cap Q_x=1.
 \tag{2}
$$

For a member of $J\cap Q_x$ the action at $y$ lies in the point group at $x$ and fixes the opposite $z$, so it lies in $Q_y$ by freeness, hence in $P$. The intersection of the three cores is $\langle y\rangle$ by the complementary tangent spaces at $y$. Since $y$ does not commute with $d$, the member is trivial. Orders give the two images in (2). A nontrivial intersection $S\cap Q_x$ would miss $x$ and give a nonzero $D_p$-invariant space on $V_x$, containing $p$ by parity and the unique fixed line. Neither lift of $p$ commutes with $d$. Indeed $y$ does not, and $yxd$ has order three since $xd$ cycles $T^\#$ whose product is one. This proves (2).

## 2. A third centralizer

We prove that $S$ moves $p$, which by primitivity in [Charts §3](Charts.md) gives $\pi_x(S)=\Gamma_x$. In $V_y$ let $v,u$ be the vectors of $z,x$ respectively. The projection of $P$ is precisely $X_v\cap u^\perp$ by the isomorphism with $K/T$ and commutation with $x$. Choose $a\in P$ projecting to a rank-one residue $a'$ there. Then $a$ is a root, and $y,z\in Q_a$ by mutuality.

In $M_a$ the images $\bar x,\bar d$ of $x,d$ are marked elements at $y,z$. For $\bar x$ its addition parameter on $(Q_y\cap Q_a)/\langle y,a\rangle$ is commutation with $x$ in $Q_y$, nonzero by testing $z$. At $y$ this is the nonzero perpendicular fiber parameter of $u$ at $a'$, rank one by Charts §2. The ranks agree since both sides see the same class residues, with all four lifts present for each such residue by the two toggles. The evaluation counts of Charts §3 distinguish the three dual ranks. The same proof uses $y$ to test the parameter of $\bar d$. On the plane of $y,z$ in $V_a$ the two elements act by distinct transpositions.

Put $g=xd$, $U=C_{V_a}(\bar g)$ and $D_0=C_{Q_a}(g)$. The space $U$ is nonsingular for the polar pairing by odd averaging, and $D_0$ maps onto it since order three cannot exchange two lifts. We need the following row-specific data.

| Chart | $\dim U$ | $\dim U_0$ for $U_0=(P\cap Q_a)/\langle a\rangle$ | A subgroup of $J_a=C_J(a)$ acting on $U_0$ through |
|---|---:|---:|---|
| binary determinant | 8 | 4 | $\mathrm{GL}_2(2)\times\mathrm{GL}_2(2)$ on the two summands |
| Hermitian | 8 | 4 | $\mathrm{SL}_2(4)$ on its natural binary restriction or dual |
| Pfaffian | 16 | 8 | $\mathrm{GL}_2(2)\times\mathrm{GL}_4(2)$ on the mixed tensor block |
| 45 triples | 32 | 16 | the even orthogonal group in dimension ten on a half-spin module |

In all rows $\bar x,\bar d$ fix $U$ pointwise, $U_0$ has no nonzero $J_a$-fixed vector, and some odd-order element centralizing both $\bar x,\bar d$ moves the vector of $y$ in $V_a$. We verify these facts.

* In [RootPairs §§3–5](../../HighRank/large/RootPairs.md) the two transvections on the six-space act as the natural two-space $B_1$ of $S_3$ and fix a complementary four-space $B_2$. The two cross evaluations are nonzero since otherwise the product is unipotent, and in the unitary case normalize the pairing of centers to one. On the exterior cube the fixed part for the product is $\bigwedge^3 B_2\oplus(\bigwedge^2 B_1\otimes B_2)$ and is fixed by both. The moving part $B_1\otimes\bigwedge^2 B_2$ has no fixed vectors under the odd-order elements of $\mathrm{SL}_4(2)$ or $\mathrm{SU}_4(2)$ on $B_2$. For the first use elementary additions and perfection, for the second use determinant-one diagonal phases in orthonormal coordinates. The binary form spans on scalar extension. To compute $U_0$ use the chart at $y$ with $a'$ given by entry $11$. The shears supported on both three-spaces corresponding to $v,a'$ have parameter precisely the lower two-by-two block since the three-spaces meet in the two unaltered positions. Indeed a difference must have image in both spaces and kill both, and these conditions suffice. Equality up to a scalar in the unitary quotient is actual equality on unipotents. By [SharedSelection (1)](SharedSelection.md) the annihilator is the first row and column. This five-space represents $P\cap Q_a$ in $K/T$ since $y,z\in Q_a$. Modulo entry $11$ the two off-diagonal pairs, conjugate in the Hermitian case, give the stated actions.
* In [SpinPairs §§2–3](../../HighRank/large/SpinPairs.md) the two shear planes pair nonsingularly. For natural differences $B_1,B_2$ a singular cross pairing gives $B_1B_2B_1=B_2B_1B_2=0$ since a two-by-two matrix times the alternating swap form times its transpose vanishes at determinant zero. Then the product is unipotent. Thus use the first two insertions for one plane and corresponding deletions for the other. On those positions the empty and full products form a moving pair, and the individual letters tensored with the required residual parity give the sixteen fixed dimensions. On the moving part the residual even orthogonal group on eight coordinates has no nonzero fixed vector. Pair insertions and pair deletions require at most one absent and at most one present position. The group is perfect by the plane-shear commutators. At $y$ take $a'$ to be the product of the last four insertions. The common natural shears for $v,a'$ are supported on exactly those four positions, so the annihilator is the nine-space with last four-by-four block zero. Removing the first pair leaves the mixed eight-space in the table.
* In [CubicPairs §§2–4](../../HighRank/large/CubicPairs.md) the two root involutions can be taken to the highest and opposite letters $X_\theta,X_{-\theta}$ of the 56-space. First move one to $X_\theta$. The triangular cell of a conjugator for the second has positive factors centralizing this highest letter, so it remains to consider a second root letter. Unless opposite, the two letters have product order dividing four by the root sum relation. The 32 degree-zero positions $\lambda_J$ of [CubicFusion §2](../../HighRank/large/CubicFusion.md) are fixed by both, and the other 24 form twelve moving pairs. On these last positions the degree-zero root group has no fixed vector by the unique source for each nonempty shift, and is perfect by decomposing each root through a third index. At $y$ take $v$ at $\omega$ and $a'$ at the dual of the first weight $t$ of the 27-space in [Freudenthal §3](../../HighRank/large/Freudenthal.md). The common tangent quotient has positions $t$ and the sixteen spin positions since the weight pairing with another dual coordinate is $(b,t)+1/6$, equal to $1/2$ just at those sixteen. Removing $t$ gives the half-spin action as stated.

The point stabilizers used in the table lift to $J_a$ since $P\to K/T$ is equivariant and bijective. No row has a nonzero fixed vector on $U_0$, by the natural linear action in the first three rows and paired insertions and deletions on five positions in the last. For each residual perfect group used above the odd-order elements generate it. The quotient by their normal closure has 2-power order by taking powers and Cauchy's theorem and hence is trivial. The vector of $y$ is nonzero in the moving part because its three translates sum to zero. This proves all the assertions following the table.

## 3. The central sign

The action of $x$ on $D_0$ is a functional on $U$ with values in $\langle a\rangle$, invariant under $J_a$. It vanishes on $U_0$ **directly**, since $P$ centralizes $x$. The elementary subgroup $P\cap Q_a$ makes $U_0$ totally singular. The dimensions in the table show that $U_0$ is its own perpendicular in $U$. By duality a $J_a$-invariant functional vanishing there would give a $J_a$-fixed vector in $U_0$. Thus the functional is zero. Both $x,d$ centralize $D_0$ elementwise.

Lift the odd-order moving element of §2 to $b\in M_a$ centralizing $g$ by Sylow conjugacy inside $Q_a\langle g\rangle$. Adjustment by $Q_a$ restores $g$ itself since its two generators have distinct images. Take a power congruent to one modulo the projected order killing the 2-part of the lift. Then $x^{-1}x^b\in D_0$, since both $x,x^b$ invert $g$ and have the same projection. They centralize $D_0$, so the element is in $Z(D_0)=\langle a\rangle$ by nonsingularity of $U$. Since $b$ fixes $a$ and has odd order it fixes $x$, hence $d$. Yet $y^b\ne y$ and $y^b\in Q_a$ excludes $yx$ since $\bar x\ne1$. Therefore $b\in S$ moves $p$. We have proved

$$
        S\simeq\Gamma_x,\qquad M_x=Q_x\rtimes S .
 \tag{3}
$$

For fixed $x$ call an end $d$ in (1) opposite. Transitivity on chains gives transitivity on these ends, and (2)–(3) make $Q_x$ regular on them. Fix one such $d$. Its common stabilizer $S$ acts transitively on the intermediate pairs $y,z$ with stabilizer $J$. By (2) they are indexed bijectively by the class vectors $p$ at $x$. Denote these roots by $y_p,z_p$. With $n=xdx=dxd$ one has $z_p=y_p^n$, and

$$
          [y_p,z_p]=1,\qquad x^{z_p}=xy_p,\qquad d^{y_p}=dz_p .
 \tag{4}
$$

The sections are equivariant under $S$ since $S$ centralizes $n$.

## 4. Mixed commutators and generation

For $p\perp q$, the commutator $s_{pq}=[y_p,z_q]$ centralizes $x,d$ by (4) and the pairwise commutations of the $y$'s and of the $z$'s at such a pair. It belongs to $Q_{y_q}$ since $z_q$ belongs to that group and $y_p$ normalizes it. The map

$$
 C_{Q_x}(y_q)\to D_q,\qquad h\mapsto \pi_x(h^{z_q})
$$

is defined since $h$ centralizes $xy_q$, and its projection is that of $[h,z_q]$. Its kernel is $Q_x\cap Q_{xy_q}=Q_x\cap Q_{y_q}$ since toggling $y_q$ by $x$ in $Q_x$ preserves this intersection containing its center. It induces an isomorphism $q^\perp/X_q\to D_q$ by order, equivariant under $S_q$. Evaluation by the pairing is another such isomorphism. The commuting-ring calculation of §1 gives

$$
                 \pi_x(s_{pq})=(p,-)|_{X_q/\langle q\rangle}\in D_q.
 \tag{5}
$$

For pairing one the chain $y_p,x,y_q,z_q$ satisfies (1), so $|y_pz_q|=3$. The word $y_p z_q y_p$ sends $x$ to $y_q$, and toggles in $Q_x$ reach both lifts of every neighbor. By [Fusion](Fusion.md) the group $\langle Q_x,Q_d\rangle$ therefore reaches every root by transporting the assertion along edges. It contains $x$ and hence all roots, so is $G$ by simplicity.

## 5. Comparing the central bits

Suppose the other table has an extraspecial group $Q'$ of center $\langle x'\rangle$, quotient $V$ with the same pairing, and a subgroup $S'$ normalizing it and meeting it trivially. Let $y'_p$ be lifts and $z'_p$ elements satisfying (4) for the first two equations, and (5) with commutators in $S'$ acting as indicated. Require actual commutation when $p\in X_q$. These are the conditions of [Transitions §3](../../HighRank/large/Transitions.md). Then $x\mapsto x'$, $y_p\mapsto y'_p$ give an isomorphism $Q_x\to Q'$ equivariant under all pairs of actions agreeing on the indexed sections.

Indeed when $p_i\perp t$ and $\sum_i p_i=0$, the bit in $\prod_i y_{p_i}=x^\epsilon$ is recovered from

$$
 \epsilon t=\sum_i\left(\prod_{h<i}\pi_x(s_{p_h t})\right)p_i .
 \tag{6}
$$

Conjugate by $z_t$ and move all $S$ terms to the right. Their product is trivial since it lies in $Q_x\cap S$. The quotient vector is as displayed with the prefix acting by left conjugation, giving the same bit in the other table as $t\ne0$. Also if $p,q,p+q$ are class vectors then $p,q\in X_{p+q}$ by the common incidence criterion in Charts §2. Hence $y_py_q$ commutes with $z_{p+q}$ and must be $y_{p+q}$ since the other lift does not commute by (4). This also holds in the comparison table.

Choose dual class vectors $t,u$ and a basis of class vectors in $(X_t\cap u^\perp)\oplus(X_u\cap t^\perp)$ by the rank-one spanning in Charts. Appending $t,u$ gives a basis of $V$. The commutators give the common pairing and (6) compares all squares. Ordered binary exponents with the central bit give unique normal forms in each extraspecial group, hence an isomorphism on those basis lifts. Using (6) for the basis expansions in each of $t^\perp,u^\perp$ compares every section value there. If $p$ pairs to one with both, the nonidentity member of $D_p$ sending $t$ to $u$ gives the nonzero functional $(t+u,-)$ on the tangent residues. Choose a rank-one residue with value one and a lift $r\in X_p$ perpendicular to $t$ by adding $p$ if needed. Then $p+r$ is a class vector perpendicular to $u$, and the exact product rule compares the lift of $p$. This proves the assertion.

All words, sections, lifts and stabilizers here are finite lists selected by bounded table tests. The choice of an odd-order lift needs only Sylow conjugacy and a power bounded by the order of its finite cyclic group. No extension splitting or central quotient recognition is assumed.

