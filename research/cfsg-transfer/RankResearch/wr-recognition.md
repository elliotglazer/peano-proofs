# Wreathed recognition and the two catalogue indices

## 1. Exact input and conclusion

Let $q=p^f$ for an odd prime $p$ and $f\ge1$. Let $\delta\in\{1,-1\}$ and set
\[
 J_+=\operatorname{GL}_2(q),\qquad J_-=\operatorname{GU}_2(q),
\]
where $J_-$ is the full isometry group of a nonsingular Hermitian plane. Let $D$ be the scalar subgroup of odd order $d\mid q-\delta$ in $J_\delta$. Suppose $G$ is finite nonabelian simple and contains an involution $z$ with
\[
             H=C_G(z)\simeq J_\delta/D,\qquad
             [G:H]=q^2(q^2+\delta q+1).
 \tag{1}
\]
Then
\[
 \begin{array}{c|c|c|c|c}
 \delta&G&d&\text{catalogue tag}&\text{index}\\ \hline
 +1& \operatorname{PSL}_3(q)&(3,q-1)&2&(0,2,p,f)\\
 -1& \operatorname{PSU}_3(q)&(3,q+1)&2&(1,2,p,f)
 \end{array}
 \tag{2}
\]
with the same prime and exponent as in (1). Here $(a,b)$ in the scalar column denotes the greatest common divisor. For the wreathed case take $\delta q\equiv1\bmod4$. Neither the recognition nor the catalogue comparison needs this restriction.

In fact the index in (1) is odd and $H$ contains a Sylow $2$-subgroup of $G$. The given involution $z$ is the unique central involution of $H$. All others in $H$ are conjugate there, by the odd scalar kernel and the eigenbasis argument of [the unitary proof, Section 1](wr-unitary.md) or [the linear proof, Section 1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/LinearPlane.md). If $z$ were isolated from its other conjugates in $H$, the [isolated-involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) would put it in the center of $G$, since the normal odd core is trivial. Thus $z$ fuses with the noncentral class of $H$. Every involution is conjugate into $H$, proving global conjugacy. When this is supplied already by [the local fusion argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md), this invocation of the theorem in $G$ is unnecessary.

The order is
\[
                     |G|=q^3(q^2-1)(q^3-\delta)/d
 \tag{3}
\]
since $|H|=q(q^2-1)(q-\delta)/d$. The proof below does not replace the index in (1) by an assertion with an unknown extra integer factor.

## 2. From the local wreathed results to (1)

Use the notation of [the degree calculation](wc-degrees.md) and [the two-cover argument](ws-cover.md). Rename the generator of the Sylow center in the latter note to avoid conflict with the integer $d$. Put $O=O_{2'}(H)$, $m=(q-\delta)_2\ge4$, $k=(q-\delta)/m$, $h=\delta q\equiv1\bmod4$, and $e=[O:C_O(y)]$ for a noncentral involution $y\in H$. The index formula there is
\[
                   [G:H]=e^2 q^2(h^2+h+1).
 \tag{4}
\]
The choice of sign matters since $h^2+h+1=q^2+\delta q+1$.

**Direct route through the character calculation.** [The wreathed centralizer theorem](ws-centralizer.md) supplies (1). Specifically [the joint field argument](ws-field.md) removes the odd field factor $\Gamma$. Then [the even-column theorem](wc-even.md), [the fixed-space bound](wc-fixed.md) and [the odd-core inertia argument](wc-inertia.md) yield $O\le Z(H)$ cyclic of order $a\mid k$, $e=1$ and $H\simeq J_\delta/C_{k/a}$. This gives (1) immediately from (4). In particular (2) determines $a=k/(3,q-\delta)$. This route needs no prior normal component, no scalar confinement and no use of a smaller wreathed identification. It depends on the proof of $\Gamma=1$ as well as the local and character data stated in those notes. For $k=1$ the field quotient is trivial by the odd geometric divisor argument in [the small torus calculation](wo-small.md).

**Alternative through a normal component.** The following implications remain useful as separate interfaces.

* If $k=1$, [the small torus calculation](wo-small.md) gives trivial field quotient and $O=1$. Thus $H=J_\delta$, $e=1$ and $d=1$. This branch includes $q=3,5,7,9$ and does not require perfection of $\operatorname{SL}_2(3)$ or the central extension calculation at $q=9$.
* If $k>1$, the inputs to [the layer argument](ws-layer.md) include the condition
\[
                 L_i\le \pi_i(C_{H_i}(O_i))
 \tag{C}
\]
at one involution, where $\pi_i:H_i\to H_i/O_i$ and $L_i$ is the determinant-one plane image. Under that condition and the character and smaller-section inputs stated there, it removes the field quotient. [The confinement proof](wo-confinement.md) gives $(e,[G:H])=1$, so (4) forces $e=1$. The local results then give cyclic central $O$ of order $a\mid k$, with $H\simeq J_\delta/C_{k/a}$. This supplies (1) with $d=k/a$. In particular (2) implies $a=k/(3,q-\delta)$.

For the last identification, the odd scalar group of $J_\delta$ has order $k$ and is a direct factor. Indeed the inverse image of the determinant Sylow $2$-subgroup intersects it trivially since odd scalar squaring is bijective. Multiplying by odd scalars corrects the odd part of every determinant. Thus the other factor is $J_\delta/C_k$, and a central direct factor of order $a\mid k$ gives exactly the stated quotient. In either model $O$ is exactly the odd scalar image. Its image under the map to $\operatorname{PGL}_2(q)$ is a normal odd subgroup in a doubly transitive group of even degree $q+1$. The normal subgroup's orbits are a block system, so they cannot be transitive by oddness and must be singletons. The projective action is faithful, proving the assertion. In particular the centralizer type in (1), if given separately, already ensures $e=1$.

The two-cover result used in the alternative large-torus argument asks for recognition of a **smaller** simple wreathed section. Its stated order bound is $|G|/2$. The proof from (1) here does not invoke that result, any smaller wreathed classification or any compatibility of character twists. Condition (C) is an upstream premise only on this alternative route.

## 3. Positive sign

Here is the argument of [LinearPlane](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/LinearPlane.md), with the group orders, the field construction and the small parameters made explicit. It uses only the assumptions of (1) and global conjugacy of involutions.

### Root groups

Take $z_0=z$, $z_1$ the image of $\operatorname{diag}(1,-1)$, $z_2=z_0z_1$, $E=\langle z_0,z_1\rangle$, $H_i=C_G(z_i)$ and $T=C_G(E)$. The involutions in $H_i$ lift uniquely to involutions since a square in $D$ can be corrected by a unique scalar in $D$. It follows that $T$ is the diagonal group modulo $D$ in each of the three eigenbases. Swaps in $H_i$ induce the three transpositions on $E^\#$, so $N_G(E)/T$ is the symmetric group of order six. We have
\[
    |T|=(q-1)^2/d,\quad |H_i|=q(q+1)|T|,\quad
    |G|=q^3(q+1)(q^2+q+1)|T| .
 \tag{5}
\]
In $H_i$ denote the upper and lower translation groups by $U_{jk},U_{kj}$ for the two remaining indices $j,k$. Start with one root group and transport by $N_G(E)$ acting on the ordered indices. This is well-defined since $T$ normalizes it, and the swap interchanges opposite root groups. The whole labeling can also be reversed. The groups have order $q$. The group $T$ acts by all nonzero field multipliers, and $z_j,z_k$ invert $U_{jk}$ while $z_i$ centralizes it. Every nontrivial $E$-invariant $p$-subgroup of $H_i$ belongs to one of the two groups. In fact on the projective line it lies in translations at a unique fixed point, by Sylow conjugacy and uniqueness of the fixed point for each nonidentity translation. The point must be fixed by $E$, hence a coordinate point. The normalizer of each root group in $H_i$ is its product with $T$. By elimination the two root groups and $T$ generate $H_i$.

For any $E$-invariant $p$-subgroup $R$ of $G$,
\[
                         |R|=\prod_i |C_R(z_i)|.
 \tag{6}
\]
In the general formula the right side is divided by $|C_R(E)|^2$, here one because $T$ is a $p'$-group. Prove that formula by descent on the order, using the nonzero subgroup killed by $p$ in the center at each nontrivial step. The orders of all these fixed groups multiply over the step since a fixed coset of odd size has a fixed representative under the acting $2$-group. On an elementary abelian factor decompose into the four simultaneous sign spaces of the two generators, using $(1\pm z_i)/2$. The trivial sign contributes three times to the fixed dimensions, and each other sign once.

### Existence and orientation of a commuting pair

Take $U=U_{01}$, $C=C_G(U)$, $N=N_G(U)$. The centralizer of $U$ in $H_2$ is $U Z(H_2)$, as follows from the translation action and the diagonal multiplier. It has a unique involution $z_2$. A Sylow $2$-subgroup of $C$ containing $z_2$ must have central involution $z_2$, so lies in this centralizer and is cyclic. All involutions in $C$ are therefore conjugate there and
\[
         N=C(N\cap H_2),\qquad [N:C]=q-1 .
\]
Indeed correct the conjugate of $z_2$ by a member of $C$ and then use the normalizer in $H_2$. By (5) a Sylow $p$-subgroup of $G$ containing $U$ is strictly larger than $U$, so normalizer growth gives $|C|_p=|N|_p>q$.

By [I, c02:burnside](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/02-solvable.tex) a cyclic Sylow $2$-subgroup gives a characteristic normal odd complement, since the induced normalizer automorphisms have odd order and the cyclic $2$-group automorphisms have $2$-power order. Choose an $E$-stable Sylow $p$-subgroup $R$ of that complement by the odd number of choices. It is Sylow in $C$, contains the central $U$ and has $C_R(z_2)=U$. By (6) a different fixed group is nonidentity. It lies in a root group of a different unordered pair. As $T$ normalizes $C$ and acts transitively on nonzero elements in the latter root group, that entire root group centralizes $U$.

Two consecutive arrows cannot commute. If $U_{01}$ and $U_{12}$ commute, permutations give pairwise commuting root groups in each triple $01,12,20$ and $10,21,02$. The products $P_+,P_-$ are elementary abelian of order $q^3$ since the three different nontrivial sign types have direct sum. They intersect trivially by (6) since the opposite groups at each index intersect trivially. Thus the conjugation orbit of $P_-$ under $P_+$ has size $q^3$, since a $p$-element normalizing a Sylow $p$-subgroup lies in it. But the inverse image in $N_G(E)$ of the cyclic subgroup of order three normalizes $P_+$ and meets it trivially. Indeed $P_+\cap N_G(E)$ centralizes $E$ by mutual normalization and belongs to the $p'$-group $T$. Thus the number of Sylow subgroups is at most
\[
                \frac{(q+1)(q^2+q+1)}3 < q^3 .
\]
The difference after multiplication by three is $2q^3-2q^2-2q-1>0$ for $q\ge3$. This argument also excludes $p=3$, where the proposed normalizer order already has excessive $3$-part. Hence the commuting pair has common start or common end. Reverse the labeling if necessary and conjugate to obtain
\[
              A_i=U_{ij}\times U_{ik}
\]
of order $q^2$, inverted by $z_i$.

### The point stabilizers

Put $A=A_0$. Its centralizer has odd order, since an involution centralizing $A$ would have a centralizer of $p$-part at least $q^2$, impossible by (5). In fact $|C_G(A)|_p=q^2$. Otherwise an $E$-stable Sylow $p$-subgroup there, obtained by oddness, contains $A$ and has $z_1$- and $z_2$-fixed groups of order $q$ already in $A$. By (6) it gives a nontrivial $z_0$-fixed subgroup centralizing $A$. As before $T$ supplies an entire $U_{12}$ or $U_{21}$ centralizing $A$, contradicting the consecutive-arrow exclusion.

Every $N_G(A)$-conjugate of $z_0$ acts by inversion on $A$, and is conjugate to $z_0$ by the odd $C_G(A)$ by Sylow conjugacy in $C_G(A)\langle z_0\rangle$. Hence
\[
                N_G(A)=C_G(A)\bigl(N_G(A)\cap H_0\bigr).
\]
By normalizer growth the intersection on the right has order divisible by $p$. It contains the full unordered coordinate-pair stabilizer in $H_0$, namely $T$ extended by a swap. If the pair and every image are equal or disjoint, the same holds between any two images, so the orbit has length one or $(q+1)/2$, since $T$ is transitive on the other $q-1$ points. Neither length times $2|T|$ is divisible by $p$. Thus some image meets the pair in one point. Composing on both sides by swaps as needed gives a matrix fixing one coordinate point and moving the other. Correct its diagonal by $T$ to get a nontrivial translation. Conjugating by $T$ and the swap gives both root groups, proving $H_0\le N_G(A)$.

Consequently
\[
      M_i=A_i\rtimes H_i,\quad [G:M_i]=n=q^2+q+1,\quad
      H_i\cap M_j=U_{jk}T\quad(i,j,k\text{ distinct}).
 \tag{7}
\]
The intersection $A_i\cap H_i$ is trivial by inversion. For the last formula take the centralizer of $z_i$ in the two $z_i$-invariant factors of $M_j$.

### The plane

Act on the $n$ left cosets of $M_0$, faithfully by simplicity. Let $P_0$ be its base point and define $P_i$ by any element in $N_G(E)$ taking $z_0$ to $z_i$. This is well-defined since the stabilizer of $z_0$ lies in $M_0$. Its point stabilizers $M_i$ are distinct by (7). The $H_0$-orbit of $P_1$ has length $q+1$ by (7), and consists of $z_0$-fixed points. The $A_0$-orbit through $P_1$ has length $q$, since $U_{02}$ fixes $P_1$ and $U_{01}\cap M_1=1$ by (7) in $H_2$. The latter uses $U_{01}\cap U_{10}T=1$, from upper and lower triangular matrices. On any such $A_0$-orbit based at a $z_0$-fixed point the action of $z_0$ is inversion on an abelian quotient of odd order, hence has only one fixed point. The $q+1$ orbits through the $H_0$-translates are therefore disjoint, each of length $q$, and exhaust the remaining $n-1$ points. This proves double transitivity.

Transport $A_0$ to each point $P$ as $A(P)$ by normality in $M_0$. For $P\ne Q$ put
\[
                       PQ=\{P\}\cup A(P)Q .
\]
This is symmetric. At $P_0,P_1$ both expressions have length $q+1$ and equal the $H_2$-orbit of $P_0$, since $H_2$ contains the swap taking $P_0$ to $P_1$ as well as $U_{01},U_{10}$, and $U_{02},U_{12}$ fix $P_1,P_0$ respectively. Apply double transitivity. Replacing $Q$ by another point of $PQ$ different from $P$ leaves the line unchanged, and symmetry gives uniqueness for every pair on it. Each point lies on $q+1$ lines. Thus there are $n$ lines and each meets $1+(q+1)q=n$ lines including itself. The three $P_i$ are noncollinear, since $P_1 P_2$ is the $H_0$-orbit of $P_1$ and excludes $P_0$. A fourth point outside the three joining lines exists by $3q<n$. This gives a projective plane on which $G$ acts by collineations. Each $U_{ij}$ preserves every line through $P_i$ setwise and fixes $P_iP_k$ pointwise, the latter since it fixes $P_k$ and commutes with $A_i$.

### Field and group

Remove the line $\ell=P_1P_2$ and take $P_0$ as origin. Write $W_i=U_{i0}$ for $i=1,2$. Both groups fix $\ell$ pointwise. Their commutators preserve each line of direction $P_1$ because $W_1$ does so and $W_2$ permutes these lines. They also preserve each line of direction $P_2$. The intersections therefore give every affine point fixed, so the commutators are trivial. The same argument gives $W_1\cap W_2=1$. The two orbits of the origin are the affine axes $P_0P_i$ of size $q$, each with a regular action. They meet only at the origin, so the order-$q^2$ product $W=W_1\times W_2$ acts regularly on the affine plane. Label its points by this additive group.

An element of $W$ carrying the origin onto a line of direction $D$ through the origin preserves that line, since it fixes $D$. As $W$ is transitive abelian it preserves each parallel line as well. This also proves each affine line is a coset of the subgroup represented by the parallel line through the origin. Conversely a collineation fixing $\ell$ pointwise and preserving every line of direction $D$ equals the translation in $W$ with the same image of the origin. After cancelling this translation it fixes the origin. Every point off the line through the origin of direction $D$ is fixed as the intersection of its line to the origin and its line of direction $D$. For a point on that remaining line, join it to an off-line point. This joining line is preserved because its off-line point and its direction are fixed. Taking its intersection with the remaining line proves the assertion. This characterization shows $H_0$, preserving $\ell$ and fixing the origin, normalizes $W$ and acts additively.

In the given plane coordinates of $H_0$ choose the upper group as $U_{12}$, and write $u(a),l(b)$ for upper and lower elementary matrices. They act on $W_1\oplus W_2$ by
\[
        \begin{pmatrix}1&B_a\\0&1\end{pmatrix},\qquad
        \begin{pmatrix}1&0\\C_b&1\end{pmatrix}.
\]
Indeed $u(a)$ centralizes $W_1$ by the commuting pair and acts trivially modulo $W_1$ since it preserves each line of direction $P_1$. Interchange the indices for the second assertion. The families of additive maps are additive in $a,b$. The element
\[
              w(a)=u(a)l(-a^{-1})u(a)
                   =\begin{pmatrix}0&a\\-a^{-1}&0\end{pmatrix},
               \qquad a\ne0 ,
\]
swaps the two indices, so the diagonal blocks of its action vanish. Multiplying the three matrices gives $B_a C_{-a^{-1}}=-1$ and off-diagonal entries $B_a,-B_a^{-1}$. Use $B_1$ to identify the two summands. Then $w(a)w(1)^{-1}=\operatorname{diag}(a,a^{-1})$ acts by $\operatorname{diag}(B_a,B_a^{-1})$. Thus $B_{ac}=B_a B_c$, with the zero case immediate, and $B_1=1$ after identification. The resulting $F=\mathbf F_q$-vector space on a summand has dimension one, seen by applying all $B_a$ to a single nonzero vector. The $q$ images of the second axis by $u(a)$ have directions $(a,1)$. These and $(1,0)$ give every direction. Since affine lines are cosets, the completed plane is exactly the projective plane of $F^3$.

For any incident center and axis, the group of collineations fixing the axis pointwise and preserving each line through the center has order $q$ and consists of determinant-one projectivities. Indeed take the axis to infinity by a linear basis choice and use the translation uniqueness just proved. The $q$ ordinary translations in the chosen direction are determinant-one matrices in projective coordinates and realize all allowed images of the origin. Conjugation by a basis change preserves determinant one. Each $U_{ij}$ gives a full such group, and double transitivity gives all incident pairs by mapping two points of a line. These conjugate groups generate $G$ by simplicity. They include all elementary shears, which generate the special linear image by elimination using signed swaps and $w(a)w(1)^{-1}$ on coordinate pairs. Thus $G$ is the full special linear projective image.

Counting ordered bases of $F^3$ and dividing by $q-1$ for the determinant gives $|\operatorname{SL}_3(q)|=q^3(q^2-1)(q^3-1)$. A matrix fixing every line preserves the three coordinate lines and the lines of pairwise sums, so is scalar. The scalar cube roots in $F^\times$ have order $(3,q-1)$. Comparing (3) proves the positive row of (2).

## 4. Negative sign

Use [the unitary action theorem](wr-unitary.md), whose hypotheses are exactly (1) and involution conjugacy. It gives the Sylow $p$ action of degree $q^3+1$ and the full translation structure needed for [the coordinate argument](wr-coordinates.md). In particular there is a projective action of the special isometry group of
\[
             J_\lambda=\begin{pmatrix}
              0&0&\kappa\\0&1&0\\-\kappa&0&0
             \end{pmatrix},\qquad
             \kappa=(2\lambda)^{-1},\qquad \bar\lambda=-\lambda\ne0 ,
\]
over $K=\mathbf F_{q^2}$, with $\bar b=b^q$. Both directions of generation are proved there, so (3) yields $d=(3,q+1)$ even when $3$ divides $q+1$ more than once. The action theorem uses the isolated-involution theorem in proper subgroups and the strong-embedding theorem of volume II only for centralizers of nonidentity odd scalars. When confinement $C_G(c)\le H$ for $c\in O^\#$ is already supplied by [the upstream proof](wo-confinement.md), its Section 3 can be replaced by this fact, since any even-order scalar has $z$ as a power. For $k=1$ there are no such odd scalars.

## 5. Catalogue comparison

We use the [version 2 catalogue equations at the pinned commit](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4103-L4198) with the tag and row conventions of [II, e02:index](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/02-models.tex). The graph exponent is $1$ in the positive row and $2$ in the negative row. It is separate from the integer $d$ of (1). In both rows the type $A_2$ integral carrier has equations $\det g=1$ and reciprocal determinant coordinate one. The integral word calculation in [II, e02:integral](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/02-models.tex) takes place before reduction. For field points one can also see the two inclusions directly. The node letters and torus all have determinant one, giving that integral identity. Conversely each specialization of a word satisfies every integral word identity, and elementary generation in dimension three shows that every determinant-one matrix over a field arises this way even before imposing the graph equation. This comparison is independent of the characteristic-two model ranges elsewhere in that chapter.

In the positive case the fixed matrices are exactly the determinant-one matrices over $F$. For the negative case the catalogue uses, with indices $0,1,2$,
\[
        J_{ij}=(-1)^i[j=2-i],\qquad
        J=\begin{pmatrix}0&0&1\\0&-1&0\\1&0&0\end{pmatrix}.
\]
The endomorphism is $g\mapsto J(\bar g^{-1})^{\mathsf T}J^{-1}$ and its square acts by entrywise $q^2$-power. Since $J=J^{-1}=J^{\mathsf T}$, its fixed condition on $\operatorname{SL}_3(K)$ is $\bar g^{\mathsf T} J g=J$. Choose $b\in K^\times$ with $N(b)=-1$. For
\[
                      R=\operatorname{diag}(1,b,\kappa^{-1})
\]
one has $\bar R^{\mathsf T}J_\lambda R=J$ since $\bar\kappa=-\kappa$. Conjugation $g\mapsto R^{-1}gR$ takes the matrices of Section 4 to the required fixed matrices. In particular the middle sign is negative, and the parameter in the index is the exponent $f$ of the fixed field, even though the entries are in the quadratic field.

Any two tables for a field of size $Q$ are isomorphic over the prime field. Choose a multiplicative generator in the first, whose minimal polynomial over the prime field divides $t^Q-t$ and has degree the dimension of that field, since the generator spans it as an algebra. This polynomial has a root in the second field since $t^Q-t$ splits there. Evaluation on powers gives the isomorphism. The same proof works over an identified base field, and it commutes with all Frobenius powers. It uses [I, c03:finite](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/03-characters.tex) and finite polynomial division. In particular it does not import the characteristic-two description of the trace kernel.

Let $\widetilde G$ denote either catalogue fixed group and $S$ the scalar kernel of its action above. The actual output is $\widetilde G'/Z(\widetilde G')$. By [II, e02:quotient](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/02-models.tex) this maps isomorphically to $\widetilde G/S\simeq G$. Indeed the simple nonabelian quotient is perfect and centerless, giving $\widetilde G=\widetilde G' S$ and $Z(\widetilde G')=\widetilde G'\cap S$. This avoids any assumed universal covering statement. The untwisted rank-two exclusion is $q=2$ only, and the twisted rank-two minimum is $q=3$. Thus every parameter in (2) is allowed.

## 6. Arithmetic bounds for the implication

All operations in this implication range over explicit finite tables. For $n=|G|$, (1) gives $q\le n$, already from $|H|$. A prime, exponent, sign, divisor and local matrix identification if not supplied can be searched through $p,f,d\le n$ and maps on tables with at most $n^8$ plane matrices. Fields have size at most $n^2$ and the final three-dimensional matrices at most $n^{18}$ candidates. Quotients use least representatives. Each subgroup of a given table has a membership mask and subgroup generation needs at most the table size in strict enlargements. The fixed-group product (6) uses descent on the size of a $p$-group for a bounded statement on its tables and two commuting involution permutations. The other orbit, line, fixed-point and group-law tests are bounded by lists of subsets of the table or of the field plane, with finite products of representatives. The coordinate proof gives its separate degree and point bounds. For the witness in (2) one may enumerate all bijections of the two order-$n$ tables and retain a multiplication-preserving one, coding the list in the convention of [II, e02:index](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/Embedding/02-models.tex) and [I, Chapter 1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/01-arithmetic.tex).

These are primitive recursive bounds for the recognition step. On the alternative route the descending wreathed use is upstream. With fixed initial table it can be arranged by a list of its sections in increasing order, testing the model and isomorphism witnesses by the candidate bounds above at each size. No induction on an assertion of unbounded model existence is needed for the recognition argument.
