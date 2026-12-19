# Exceptional rows in the alternating centralizer test

## 1. Claim and two size tests

Let $J$ be one of the eleven exceptional or half-row simple groups of [FixedCells](FixedCells.md), and let $\tau$ have order two in $\operatorname{Aut}(J)$. Put $C=C_J(\tau)$ and $O=O_{2'}(C)$. The following data are impossible for **either** $s=8$ or $s=9$.

* $C$ contains $A\simeq A_s$.
* $C/O$ is $A_s$ or $S_s$ if $\tau$ is outer, and $\langle\bar\tau\rangle\times A_s$ or $\langle\bar\tau\rangle\times S_s$ if $\tau$ is inner.

Thus in [Nine, §1](../standard/Nine.md) one can discard these indices without using the conjugacies between $\tau$ and $\tau a$. Use $r_2$ for the maximal dimension of an elementary abelian 2-subgroup. The hypotheses give
$$
 \begin{array}{c|ccc}
 & |C|_2\ \text{at most}&r_2(C)\ \text{at most}& O_2(C)\ \text{contained in}\\ \hline
 \text{outer}&128&4&1\\
 \text{inner}&256&5&\langle\tau\rangle .
 \end{array}                                                    \tag{1}
$$
Indeed an elementary abelian group acting faithfully on at most nine letters has rank at most four. It embeds in the product of its transitive images, which have ranks $a$ on orbits of size $2^a$, with $a\le 2^{a-1}$ for $a>0$. A normal 2-subgroup of $S_s$ intersects $A_s$ trivially and then centralizes it, so is trivial. The odd kernel does not affect the 2-subgroup bounds. In the inner case the normal 2-subgroup contains $\tau$ and has order at most two.

For an odd defining prime $p$, every $p$-subgroup of $C$ meeting $O$ trivially has order at most $p^4$, since $v_3(9!)=4$ and $v_p(9!)\le1$ for $p\ge5$. A convenient sufficient test for such trivial intersection is inclusion in the fixed connected subsystem of [OddGeometry, §§2–4](OddGeometry.md), including the full system with a different field map. Its intersection with $O$ is a normal odd subgroup and lies in the subsystem torus, of order prime to $p$. A central quotient by geometric central elements does not affect this test.

For the small subsystem arguments, $A_s$ admits no nontrivial homomorphism to $\operatorname{PGL}_2(k)$ in odd characteristic. Indeed it contains the translation group of eight letters, elementary abelian of rank three, whereas a projective involution fixes two distinct lines over an extension. Its centralizer preserves the pair, with cyclic finite diagonal subgroups and quotient of order at most two. Any nontrivial homomorphism of $A_s$ would be injective.

## 2. Even characteristic

Write $q=2^f$. The Tits group and triality at two are immediate. The ambient group in each case has order the product of the torus size, the longest cell size and the number of chambers. By [FixedCells, §6](FixedCells.md) the number of chambers for step sizes $a,b$ and even relative length $m$ is
$$
                (1+a)(1+b)\sum_{j=0}^{m/2-1}(ab)^j .
$$
This counts the two alternating words at each intermediate length. At $(a,b,m)=(2,4,8)$ the sum is $1+8+64+512\equiv4\pmod7$ and neither $3\cdot5$ nor the torus size one nor $2^{12}$ is divisible by seven. At $(2,8,6)$ the sum is $1+16+256\equiv3\pmod5$, and neither $3\cdot9$ nor the torus size seven nor $2^{12}$ is divisible by five. Both exclusions already hold before passage to a section.

In the other even rows the simple chamber group is the full induced group $M$ of [Radical](Radical.md). If $\tau$ is inner, begin the radical iteration of Radical §5 at $\langle\tau\rangle$ and call its terminal subgroup $P$. It is invariant under $C$ and contains $\tau$, so $C_P(\tau)\le O_2(C)=\langle\tau\rangle$. A larger $P$ would give a larger normalizer of $\langle\tau\rangle$ in $P$ by normalizer growth, and that normalizer is its centralizer. Hence $P=\langle\tau\rangle$. Now Radical §3 gives $C\le P$, impossible. For the remaining even half rows there is no outer involution by [Crossing, §4](Crossing.md).

Assume from now on that $\tau$ is outer in an ordinary even row. It fixes a chamber since the number of chambers is odd. Take it to be the base chamber, and write $\tau=u a$ with $u\in U$ in the positive group and $a$ fixing the standard opposed pair. This uses the regular action on the opposite chambers. The signed root-block transport of Crossing §§1–3 applies to $a$.

### Two elementary abelian tests

For both ordinary $E_6$ rows take all positive roots with coefficient at node 3 at least two. The simple list has arms $0,2$ and $5,4$ and the single neighbor 1 at node 3. No root has coefficient greater than three there. Indeed the dual vector to node 3 has simple coordinates $(2,3,4,6,4,2)$ and squared length six. Pairing with a root of squared length two gives the bound $\sqrt{12}<4$. Consequently the product of the indicated groups is elementary abelian and normal in the positive group by the degree rule. It is preserved by $a$, since every permitted relabeling preserves node 3 and the support condition. For the folded group take the fixed blocks, all relative labels being fixed by $a$. Each orbit of $d$ absolute roots contributes exactly $q^d$, by the commuting-orbit description of [FixedCells, §§2–3](FixedCells.md).

There are at least eleven directions. Take the highest root $\delta=(1,2,2,3,2,1)$, then $\delta-a_1$, and from $\delta-a_1-a_3$ subtract independently one choice from each of
$$
                 0,\ a_2,\ a_2+a_0
            \qquad\text{and}\qquad
                 0,\ a_4,\ a_4+a_5 .
$$
The displayed vectors have squared length two, or follow successively by reflections with pairing one. The set is stable under the diagram interchange. Thus $\tau$ preserves an elementary abelian subgroup of rank at least $11f$. The square of $\tau-1$ on its vectors is zero, so the fixed rank is at least six, contradicting (1).

For triality with $q\ge4$ take the roots of height at least three. With $c$ the central simple root and $a,b,d$ the three outer ones, these include $c$ plus any two of $a,b,d$, the sum of the four simples and that sum plus $c$. The largest height is five by the $D_4$ root list. The same argument gives fixed rank at least $5f/2\ge5$, again impossible.

### The other untwisted rows

These are $G_2,F_4,E_7,E_8$. If $a$ preserves the labels its parameters on the signed simples have the form $z\mapsto b_i z^{2^e}$ with a common exponent modulo $f$ and reciprocal scalars on opposite letters. For the reciprocal rule use the rank-one exchange identity as in [OddCoordinates, §2](OddCoordinates.md). The same proof works in characteristic two, when the squares fill the scalar group. The Cartan determinants are $1,1,2,1$, so the scalars are realized by a finite torus element by the adjugate formula and the odd order of the units. The label-preserving exponent is a homomorphism modulo $f$ on the full label-preserving group, since the stabilizer of the opposed pair maps onto its outer image with torus kernel. Thus $e=f/2$ and $f$ is even, for an outer involution.

A relabeling is possible only for $F_4$ by Crossing §§1–3. The short and long exponents are $b+1,b$ modulo $f$ and $2b+1\equiv0\pmod f$ by the square of the action. Hence $f$ is odd, $b=(f-1)/2$ modulo $f$. This action on the signed simples is the half-row endomorphism of FixedCells §1 up to scalars, again realized by the finite torus. This includes $f=1$.

In both cases we have written the action on the split finite group as $P=\operatorname{Int}(d)\Phi$, with $d$ in that group and $\Phi^2=\operatorname{Fr}_q$ on the geometric group. The square is $\operatorname{Fr}_q$ for $P$ also. In fact $d\Phi(d)$ is in the center of the finite group, trivial by the Cartan determinants in characteristic two. The signed letters generate the full fixed group by the rank-one torus words and cells. The Lang lemma of [OddGeometry, opening](OddGeometry.md) for $\Phi$ now conjugates $P$ to $\Phi$ by an inner geometric operation. The conjugation commutes with $\operatorname{Fr}_q$ since the squares agree. Hence the fixed group for $\Phi$ supplies a subgroup of $C$.

In the relabeling case the fixed positive group alone has order $q^{12}$ by the half-row cells. For the field case it has order $(2^{f/2})^N$ with $N$ the positive root count. In $F_4,E_7,E_8$ this is at least $2^{24}$. For $G_2$ it exceeds $128$ unless $f=2$. Then $C$ is exactly the fixed split group over two, of order $2^6(2^6-1)(2^2-1)$ by the two alternating cell paths of length six. There is no factor five. This completes the even rows.


## 3. Ordinary odd rows apart from a diagram action of $E_6$

Write $q=p^f$. For half $G_2$ the rank-one cells give $q^3(q-1)(q^3+1)$ before passage to a section. Here $q=3^{2b+1}$ is two or three modulo five, so this excludes $A_s$ already.

### Reversing a multiple edge

In the ordinary rows the parameter analysis of [OddCoordinates, §2](OddCoordinates.md) gives all the required actions apart from possible label reversal in $F_4,G_2$. As before correct to a stabilizer of an opposed pair by an inner operation. Transport of each absolute root group is by the permutation of root rays induced by the isometry on unit simple directions. This follows by conjugating simple letters by reflection representatives.

In $F_4$ take the short and long simples $s_0,l$ on the middle edge. Reversal would interchange $s_0+l,2s_0+l$. The groups at $s_0,s_0+l$ have nonidentity commutator, with coefficient $\pm2$ on their sum by the double string. The groups at their images $l,2s_0+l$ commute, since no positive mixed degree is a root. For $G_2$ reversal sends $s_0,2s_0+l$ to $l,3s_0+2l$. Again the images commute, whereas the first pair has coefficient $\pm3$ on its sum. The two constants follow from the divided-string calculation of [Crossing, §3](Crossing.md) at the last step of the string. This excludes reversal except in $G_2$ at $p=3$.

In that remaining case the exponents $a,b$ on the short and long simple parameters of a reversing opposed-pair stabilizer satisfy $a=b+1\bmod f$. Indeed the commutator of the simple letters of parameters $u,v$ has coefficients $\pm uv,\pm u^3v$ at $s_0+l,3s_0+l$ respectively. These are the first interior vector and the far endpoint in the divided string through $l$. They can be read directly from the terms linear in $v$ of conjugation by $x_{s_0}(u)$, since both degrees have $l$-coefficient one. No product of other commutator terms contributes to either. The two roots are exchanged by reversal, and the exponent on the first is $a$ by Weyl transport. Compare the latter coordinate of the transported commutator with that obtained using the transported simple letters. Varying $v$ gives $3^a\equiv3^{b+1}\pmod{q-1}$. The square of the opposed-pair action is inner if it represents an involution modulo the inner group, so $a+b=0\bmod f$. Thus $f$ is odd. For $q=3^f$ with $f$ odd neither $q^6-1$ nor $q^2-1$ is divisible by five. The order formula from §2 rules out $A_s$.

### Field and inner-diagonal actions

When the exponent modulo $f$ is nonzero use [OddFour, §3](OddFour.md), including a possible graph label in split $E_6$. The fixed group contains the image of the full fixed system over $q_0$ with $q_0^2=q$, including the diagram-field maps there. Its positive group has order $q_0^N$ for the absolute positive count $N\ge6$ by the fixed cells. It meets $O$ trivially by §1. This is impossible.

If $\tau$ is inner-diagonal use [OddFour, §1](OddFour.md) and [OddGeometry, §§2–3](OddGeometry.md). There is a torus representative with one negative simple sign, at a node whose highest-root coefficient is one or two. In its connected geometric centralizer the root subsystem $\Psi$ contains the full subsystem obtained by deleting that node. Its rational positive subgroup has order
$$
                           q^{|\Psi^+|}.
$$
For precision, in the positive radical use the filtration by subsystem height. In each quotient parameters are additive, and $F_1$ acts on their root orbits by the $q$-power and nonzero scalars. An orbit of size $d$ contributes $q^d$. A fixed point of a quotient lifts to a fixed point by Lang on the deeper subgroup, which is closed, irreducible by collected coordinates, and invariant under $F_1$. This proves the count also when orbits contain adjacent simple nodes. The positive subgroup meets $O$ trivially by §1. In each $E$ row there are already at least five surviving simple nodes. In $F_4$ the two allowable nodes are the two ends, and deletion leaves a chain of three simples with the two adjacent sums as well. All these cases contradict the $p$-part bound.

For $G_2$ the surviving roots are two orthogonal pairs, as in [OddRee, §1](OddRee.md). For triality the negative node must be the central one by OddFour §1. Among the $D_4$ roots the surviving positives are the three exterior simples and the highest root. They are mutually orthogonal, and no sum or difference of two is a root. In both situations the connected geometric centralizer $\mathbf D$ is the product of the torus and commuting rank-one groups in the indicated directions. The rank-one groups generate the torus over the geometric field, since the coroots span the rational root space and the full-rank monomial equations are solvable. The commuting claim follows by the degree rule, including for the two opposite signs.

In these two small subsystems $A$ has trivial image in the component quotient. Indeed the lift of $A$ centralizes the chosen torus representative $t$ exactly, since conjugation can change it only by a central factor and the resulting homomorphism from the perfect group $A$ to the center is trivial. Comparison of Bruhat factors puts the order of $C_{\mathbf G}(t)/\mathbf D$ at most the order of the Weyl group, at most $12$ or $2^3\cdot4!=192$ respectively. The geometric central kernel lies in $\mathbf D$. Thus the image of $A$ lies in the image of $\mathbf D$ modulo the center. Each rank-one group acts projectively on its two-dimensional space, and the product of the projections of $\mathbf D$ to these projective groups has central kernel. In detail, any relation among the commuting factors projects in each to a central element of that factor by commuting it with the factor. The geometric center is killed as well. By §1 every projection of $A$ is trivial, impossible for a nonabelian simple subgroup.

The only remaining possibility is a geometric inner action times the diagram involution in $E_6$. This includes the exponent $f$ in the twisted row, since on fixed points $\operatorname{Fr}_q$ then agrees with the diagram map. No additional case occurs in triality, where the field exponents divisible by $f$ have order dividing three.


## 4. Odd $E_6$ with diagram label

Let $\mathbf G,\mathbf B,\mathbf T,\mathbf U$ be the geometric split matrix groups of [OddGeometry](OddGeometry.md). Use the doubled array in [OddCoordinates, §1](OddCoordinates.md), so $\sigma$ is the indicated diagram involution, and $F$ is $\operatorname{Fr}_q$ or $\sigma\operatorname{Fr}_q$. It suffices to consider an automorphism induced by
$$
                           P=\operatorname{Int}(d)\sigma
$$
on $J=\mathbf G^F/Z(\mathbf G^F)$. By the full-root interpolation of OddCoordinates §3, $d\sigma(d)$ is central and $F(d)$ differs from $d$ by a central factor. The latter follows also by comparing the actions on the fixed group, since the images are fixed modulo the geometric center. We give the conjugacy and descent argument explicitly.

### 4.1. A twisted triangular representative

Every $d$ is of the form $g b\sigma(g)^{-1}$ with $b\in\mathbf B$ over an extension. For closedness of this set repeat [OddGeometry, §1](OddGeometry.md) with the action $x\mapsto r^{-1}x\sigma(r)$ on the tested matrix, where $r$ varies in a simple rank-one subgroup. Changing a completion changes the tested value by twisted conjugation by an upper triangular matrix. The set of allowed values is invariant under this change, first for $\mathbf B$ and thereafter because each saturation is a saturation by a minimal parabolic containing $\mathbf B$. This gives a closed set by [IntegralSaturation, §§1–3](IntegralSaturation.md).

Here is a direct density check. Take split rational points over a large field of size $Q$ of the same characteristic. Call $t\in\mathbf T(\mathbb F_Q)$ good if no root is trivial on $t\sigma(t)$. Each excluded equation has a nonzero monomial exponent vector, since $\sigma$ preserves positive roots and $\beta+\sigma\beta\ne0$ for every root. Holding all but a coordinate with nonzero exponent fixed bounds the fraction excluded by that absolute exponent divided by $Q-1$. Thus at least half the torus is good for large $Q$.

The image of
$$
              (g,t)\longmapsto g t\sigma(g)^{-1}
$$
on these finite points has size at least $|\mathbf G(\mathbb F_Q)|/(2|W|)$. Indeed equality of two images implies that $g^{-1}g'$ transports $t'\sigma(t')$ to $t\sigma(t)$. Their connected centralizers are $\mathbf T$ by [OddGeometry, §2](OddGeometry.md). Thus $g^{-1}g'$ lies in its normalizer. There are at most $|W|\cdot|\mathbf T(\mathbb F_Q)|$ such choices and $t'$ is then determined.

A proper closed subset cannot contain this image for all sufficiently large $Q$. The longest cell has parameters consisting of the two full positive lists and the torus, and all shorter cells together have at most $|W|/Q$ times its size. The longest cell is dense by irreducibility, since it is open by the following matrix calculation. In the weight basis ordered by a regular positive functional, the products in $\mathbf U^-\mathbf T\mathbf U$ have all leading principal minors nonzero. For a different cell in the opposite triangular decomposition at least one minor is zero. A signed weight permutation moving some weight space across an initial weight interval has a zero leading minor at such an interval boundary. Choose the functional separating all distinct weights. A nonidentity Weyl permutation moves a weight, and the lower and upper triangular multipliers preserve vanishing at that boundary. The zero-weight multiplicity, if present, is kept in one block. Translating by the longest representative gives the open longest cell. The signed weight-basis convention can be reversed together with the two triangular groups without affecting the test.

A nonzero defining equation on the longest cell now becomes a nonzero polynomial on its parameters after clearing Laurent denominators. The finite-field zero bound gives a fraction tending to zero on the cell, contradicting the preceding lower bound. More precisely, for total degree $D$ the fraction is at most $D/(Q-1)$ by induction on the number of parameters. This proves the twisted triangular assertion.

Apply it to the present $P$. Its square is identity as an operation on $\mathbf G$. Once its representative is in $\mathbf B\sigma$, that representative has order prime to $p$. Indeed its square lies in the geometric center, of order dividing three and prime to $p$, and $p$ is odd. Work over one finite extension and use Hall conjugacy in the solvable group $\mathbf B(\mathbb F_Q)\rtimes\langle\sigma\rangle$, with normal $p$-subgroup $\mathbf U(\mathbb F_Q)$. We can conjugate the representative into $\mathbf T\sigma$. A conjugation from $\mathbf B$ suffices since $\sigma$ normalizes the target complement.

### 4.2. The signs and their stabilizer

Write the new operation as $\operatorname{Int}(t)\sigma$. The two simple values at nodes $1,3$ are signs, and the values on each of the two pairs of interchanged nodes are reciprocal. Twisted conjugation by a torus element can make all four paired values one. Indeed one prescribes the ratio of its two values on each pair, solving for a torus element by the Cartan monomial equations. Multiplying $t$ by a central element does not change the operation. As the Cartan determinant is three, the chosen sign list is realized by a unique element of $\mathbf T[2]$, fixed by $\sigma$ and $F$. Use it for $t$ and put $\tau_0=\operatorname{Int}(t)\sigma$.

Write
$$
       e=s_0s_5,\qquad f_0=s_2s_4,\qquad g=s_3,\qquad h=s_1
$$
for the generators of $W^\sigma$ from [FixedCells, §2](FixedCells.md). Here $s_j$ is a simple reflection. Use the same-letter representatives where appropriate, taking the products of the pinned rank-one representatives. These are $\sigma$-fixed. On the two singleton signs, $e,f_0$ act trivially and $g,h$ each multiply the neighboring singleton sign by their own, keeping their own sign. This follows from the Cartan rows. The assertion remains true on all lists of reciprocal paired values because paired factors cancel at a fixed node. The resulting action maps onto $S_3$ on the three nonzero binary sign vectors, the binary zero vector denoting $(+,+)$. Its kernel is generated by the conjugates of $e,f_0$, since killing their normal closure leaves two involutions of product order dividing three. Up to the same conjugation and torus adjustment we may therefore arrange that the singleton signs are both positive or only the sign at node 1 is negative.

Denote by $W_0$ the stabilizer of this sign vector. In the first case it is all $W^\sigma$. In the second it has index three and is generated by the conjugates just described and $g$. In both cases
$$
                           |W_0|_2\ge32.                       \tag{2}
$$
To check the bound, the four projected simple normals $(a_0+a_5)/2,(a_2+a_4)/2,a_3,a_1$ have the same Gram matrix as the four vectors below in orthonormal coordinates $b_j$.
$$
   (b_1-b_2-b_3-b_4)/2,\qquad b_4,\qquad b_3-b_4,\qquad b_2-b_3.
$$
On the invariant space the four generators are reflections in these vectors. The last three give all signed permutations of the last three coordinates. In particular the reflection in $(b_1+b_2+b_3+b_4)/2$ is available. Its normal is sent to $b_1$ by reflection in the first displayed normal. Thus independent sign changes on all four coordinates and all permutations of the last three occur, giving a subgroup of order $16\cdot6$ in this image.

### 4.3. Fixed representatives and connectedness

Every generator just given for $W_0$ has a representative fixed by $\tau_0$ **and** $F$ and belonging to the subgroup generated by the positive and negative $\tau_0$-fixed unipotents. For the singleton generators used this follows directly from their positive sign. For a conjugate of a paired reflection the directions are $\beta,\sigma\beta$, a commuting orthogonal pair by conjugating the original pair by a $\sigma$-fixed representative. Choose the signed parameters by this same conjugation so that $\sigma$ swaps the two with no extra scalar. Write $c=\beta(t)=(\sigma\beta)(t)=\pm1$. The two letters at parameters $u,cu$ form a fixed product, for either positive or negative directions. In the split case take $u=1$. In the twisted case take $u\ne0$ with $u^q=cu$ in the quadratic field, possible by cyclicity. The negative parameters $-u^{-1},-(cu)^{-1}$ have the same properties. The pair of three-letter Weyl words gives the required representative. Products of these representatives work for every $w\in W_0$.

We next prove that the geometric fixed subgroup $\mathbf D=\mathbf G^{\tau_0}$ is connected. In the unique Bruhat expression $u n_w t' v$ for a fixed element the Weyl index must be in $W^\sigma$. Begin with a $\sigma$-fixed representative there. Comparison of torus factors gives
$$
                     w^{-1}(t)t^{-1}=t'\sigma(t')^{-1}.
$$
Both singleton root characters vanish on the right in the sense that their values are one. Therefore $w\in W_0$. Replacing the representative by a $\tau_0$-fixed one as constructed above, the two unipotent factors and the remaining torus element are individually fixed by uniqueness. It follows that $\mathbf D$ is generated by $\mathbf T^\sigma$ and the two opposite fixed unipotent groups. The first is the independent four-coordinate torus in simple-coroot coordinates. Each fixed unipotent group has a product chart of affine lines through the identity. Indeed collect roots in orbit blocks with the two members of an interchanged orbit adjacent. They commute by the fixed longest-word decomposition into images of commuting simple orbits in [FixedCells, §2](FixedCells.md). A singleton is either free or zero, and a pair has one parameter with its other determined by a nonzero scalar. This proves connectedness, even irreducibility. The preceding Bruhat proof bounds the number of required factors by the lengths of representatives and the finite root lists.

### 4.4. Descending the conjugation

By §4.1–§4.2 there is a geometric $x$ with $P=\operatorname{Int}(x)\tau_0\operatorname{Int}(x)^{-1}$. The operation $P$ commutes with $F$ because $F(d)d^{-1}$ is central. Thus $x^{-1}F(x)$ is fixed by $\tau_0$ modulo the center. In $E_6$ the diagram map inverts the center. Directly, in simple-coroot coordinates solve the six Cartan equations for trivial character values. The central subgroup consists of the vectors
$$
                    (z,1,z^2,1,z,z^2),\qquad z^3=1 .
$$
The diagram reverses the two arms and hence inverts this list. As squaring is bijective on the center, a central multiple $d_0$ of $x^{-1}F(x)$ is literally fixed by $\tau_0$. Apply Lang to $\mathbf D$ to find $y\in\mathbf D$ with $d_0=y^{-1}F(y)$. The hypotheses hold by §4.3 and because $F^2$ is a field power. Now $xy^{-1}$ is $F$-fixed modulo the center and gives the same conjugacy as $x$. It induces an automorphism of $J$. This proves that the standard fixed representatives computed above apply to the original finite centralizer.

The fixed representatives normalize $(\mathbf T^\sigma)^F$, of order $(q-1)^4$ for both field maps. In the fixed group they give at least $|W_0|$ Weyl cosets, more precisely a subgroup mapping onto $W_0$ with torus kernel containing $(\mathbf T^\sigma)^F$. The central quotient has odd kernel. By (2) we obtain
$$
                         |C|_2\ \ge\ 2^4\cdot32=512,
$$
contradicting (1). This finishes the last row.

## 5. Finite scope

The preceding arguments use the charts and hypotheses of the indicated papers. No table of involution centralizers or classification of outer automorphisms is imported. The even-characteristic lower bounds use additive spaces on subsets of at most 120 positive directions. In §4.1 one can take the maximum Laurent degree after the finite eliminations of [IntegralSaturation](IntegralSaturation.md) and substitution of the longest cell. Choose a finite extension with $Q-1$ larger than twice the sum of the root-coordinate bounds in the goodness tests, and with
$$
              D/(Q-1)+|W|/Q<1/(2|W|).
$$
All bounds are primitive recursive in the displayed finite data. If closedness failed, one of the finitely many equations would be nonzero on the longest cell, giving this very contradiction. This uses polynomial identities on bounded extension grids in the sense of the geometric lemmas cited at the start of OddGeometry. The Cartan, reflection and sign computations concern rank at most eight. Lang is used only on the stated connected groups with a specified field power, within the constructible-matrix argument of v2. The test applies at the certified indices themselves, including a central quotient and the small fixed-group exceptions as treated in §2.


## 6. The five-, six- and seven-letter tests

The statement in §1 holds unchanged for **every $5\le s\le7$** under the same centralizer quotient alternatives and a subgroup $A\simeq A_s$. The exceptional outer automorphisms of $A_6$ cause no issue, since the given options in the test refer to the actual groups $A_s$ and $S_s$.

The estimates (1) remain valid and are stronger in these degrees. The absence of a normal 2-subgroup in $S_s$ still follows from simplicity of $A_s$ and trivial centralizer. In all three degrees $5$ divides $|A_s|$. Thus every order exclusion using five still applies, including triality at two. The only order exclusion using seven alone in §2 was the Tits group. Here is an independent argument for that group.

Use the chamber group $M$ of [Polygon, §3](Polygon.md). We have $\operatorname{Aut}(J)=M$ and $[M:J]\le8$ by [FixedCells, §6](FixedCells.md). Starting at $\langle\tau\rangle$ in **$M$**, iterate the 2-cores of the normalizers until reaching the nontrivial radical subgroup $P$ of [Radical, §§1–2](Radical.md). All terms are invariant under $C_J(\tau)$, so
$$
                  C_{P\cap J}(\tau)\le O_2(C_J(\tau)).
$$
If $\tau$ is outer, the right side is trivial and the involution acting on $P\cap J$ then forces $P\cap J=1$. If it is inner, the right side is $\langle\tau\rangle$, so $P\cap J=\langle\tau\rangle$ by the normalizer condition as in §2. Hence $|P|\le16$. But $P$ is conjugate to the positive radical of a proper parabolic in $M$. In relative rank two its quotient out of the full positive group has order one, two or four. Indeed the projection retaining only the chosen proper set of simple orbits has precisely that radical for kernel by the degree rule. Its image is trivial or a single step group, of size at most four. Thus $|P|\ge2^{12}/4$, a contradiction.

In odd characteristic the positive-group arguments of §§3–4 remain valid. For the two inner-diagonal cases in §3 previously excluded by a projective degree test, use the smaller factorials instead. The positive fixed subgroup has order $q^2$ in $G_2$ and $q^4$ in triality from the two and four positive directions listed there. It meets $O$ trivially by §1. For $5\le s\le7$ the odd part at a single prime has size at most $3^2$ if $p=3$, and at most $p$ if $p\ge5$. The only possible equality is $G_2(3)$, whose order $3^6(3^6-1)(3^2-1)$ has no factor five. This proves the three further exclusions, again without any prescribed conjugacy of products with double transpositions.

## 7. Enlarged tests at seven and eight letters

For $s=7,8$ one can replace **both** hypotheses of §1 by
$$
               C^{(\infty)}=A\simeq A_s,\qquad
               |O_2(C)|\le4,\qquad |C|_2\le8|A_s|_2.         \tag{3}
$$
Here $C^{(\infty)}$ is the terminal derived group. In particular the upper bound on $|C|_2$ is $64$ or $512$. We show that the same exceptional rows are impossible. We do not infer the previous quotient alternatives from (3).

### Even fields

The divisibility exclusions for the Tits row and triality at two in §2 still apply. For the remaining inner involutions use the same $C$-invariant radical $P$ as in §2. Then $C_P(\tau)\le O_2(C)$, since $P$ is $C$-invariant. Its order is at most four, so its automorphism group is solvable and the perfect $A$ centralizes it. Every odd-order element of $A$ commutes with $\tau$ and acts on $P$, hence centralizes $P$ by the fixed-point argument of [Toral §1](Toral.md#the-case-with-a-normal-2-subgroup) with $h=\tau$. The odd elements generate $A$, so $A\le C_J(P)\le P$ by Radical §3, impossible.

For outer involutions the preceding proof for the untwisted $G_2,F_4,E_7,E_8$ still works. For $G_2$ at $f\ge4$ the fixed positive group has order at least $2^{12}$, and at $f=2$ the fixed group has no factor five. We need a stronger estimate only for the two $E_6$ rows and the remaining triality case.

Here is a positive-group estimate useful also for an involution with a unipotent correction. Suppose $\tau$ acts on a finite 2-group $U$ preserving a central filtration, with elementary abelian successive terms $V_j$ on which it induces $\tau_j$. Then
$$
            |C_U(\tau)|\ \ge\
                   \prod_j |(\tau_j-1)V_j| .                  \tag{4}
$$
Indeed there are $|U|/|C_U(\tau)|$ distinct elements $u^{-1}u^\tau$, each inverted by $\tau$. Count all the inverted elements successively in the filtered quotients, starting at the trivial group. At a central elementary layer any two inverted lifts of the same element differ by an element fixed by $\tau_j$. Thus the count is at most $\prod_j|C_{V_j}(\tau_j)|$, proving (4).

Apply (4) to the absolute-height filtration of the positive group at the fixed chamber. The inner correction from $U$ has trivial action on all layers. In an ordinary folded row each root orbit of length $d$ on a given layer gives one additive parameter of size $2^{df}$ by FixedCells. The exponents on these orbits follow from [Crossing §§1–2](Crossing.md) by transport via relative Weyl words. The absolute root orbits are exactly the blocks so transported by the fixed longest-word decomposition. Scalar multipliers do not affect the following bounds. On a parameter of size $2^l$, a scalar times the field involution has at most $2^{l/2}$ fixed elements, by taking ratios with any one nonzero solution.

In triality the nontrivial outer involution has exponent $3f/2$ modulo $3f$ on the triple orbits and $f/2$ modulo $f$ on the singleton orbits. Indeed the exponent kernel in the outer group is odd by Crossing, and the exponents restrict to the same power on the smaller field. Thus $f$ is even. All twelve absolute positive roots contribute in (4), giving $|C|_2\ge 2^{6f}\ge2^{12}$.

For split $E_6$ with no graph interchange the same calculation applies to the field involution on every root group. Even the eleven roots in §2 suffice, giving $|C|_2\ge 2^{11f/2}$ with $f\ge2$. In the graph case each interchanged root pair contributes $2^f$ to (4), with or without field action, since the two parameter maps are inverse. In twisted $E_6$ the exponent on paired orbits is $f$ modulo $2f$ by the odd-kernel test of Crossing, so each of these orbits likewise contributes at least $2^f$.

There are at least ten interchanged pairs. The three positives on the arm $\{0,2\}$ and their opposites under diagram interchange give three pairs. For six more take coefficient one at node 3, include or omit its neighbor 1, and include unequal lengths $0,1,2$ of the two long arms starting at the center. Each such connected subtree with coefficients one is a root by successively adjoining a single neighbor of pairing minus one. The six pairs use coefficient one at node 3. A tenth pair is given by $\delta-a_1-a_3-a_2$ and $\delta-a_1-a_3-a_4$ in §2. Consequently $|C|_2\ge 2^{10}$ in both cases. This contradicts (3).

### Odd fields

Write $D=C_C(A)$, which is solvable since $C/A$ is solvable and $D\cap A=1$. The odd core $O$ of $C$ centralizes $A$ and equals $O(D)$. In $D/O$ the Fitting subgroup is a 2-group of order at most eight by (3), and self-centralizing by solvability. The odd part of its automorphism group divides $3\cdot7$. In fact on the Frattini quotient the rank is at most three, and the automorphism kernel is a 2-group. For the latter assertion the kernel acts freely on tuples of lifts of one basis, whose number is a power of two, since each such tuple generates. Thus $|D/O|_{\mathrm{odd}}$ divides $21$. Also $C/D$ embeds in $\operatorname{Aut}(A)\simeq S_s$ by [III, Lemma r10:seven](../../RankTwo/10-structure.tex) and [Alternating §1](../balance/Alternating.md). We obtain for odd primes
$$
              |C/O|_3\le3^3,\quad |C/O|_7\le7^2,\quad
              |C/O|_p\le p\quad(p\ne3,7).
$$
The positive-subgroup exclusions in §3 for at least five surviving directions and for triality with four directions therefore hold. In $G_2$ every projection of $A$ to a rank-one projective factor is trivial as well. For $s=7$ or 8 a three-cycle commutes with the nonabelian alternating group on the remaining letters. But in a projective linear group of dimension two the centralizer of an element of order three is abelian. For a semisimple element use the two eigenlines which cannot be interchanged, and for a unipotent element use the translations at its fixed point. This proves the needed projective exclusion. The remaining $G_2$ and half-row exclusions by five still hold.

Finally the lower bound in §4.2 improves to $|W_0|_2\ge128$. Indeed in addition to the signed permutations already obtained, reflect $b_2+b_3$ in $(b_1-b_2-b_3-b_4)/2$ to get $b_1-b_4$. Conjugating the reflection therefore gives the transposition of coordinates one and four. Thus the projected group contains all signed permutations of four coordinates, of order $16\cdot24$. The stabilizer in question has odd index one or three. The estimate in §4.4 now gives $|C|_2\ge2048$, again impossible. All added calculations are bounded by the original root lists, finite group tables and Part I field arithmetic.
