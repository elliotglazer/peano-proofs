# Odd linear and unitary factors

Assume [StrongSolvable §1](StrongSolvable.md) and \(r_3(X)\le3\). Then the simple factors of [VisibleKernel](VisibleKernel.md) cannot be
\[
                   \mathrm{PSL}_n(q),\quad \mathrm{PSU}_n(q)
                    \qquad(n\ge3,\ q\text{ odd}).
\]
The projective lines have a separate argument in [StrongOddLine](StrongOddLine.md). We use the chart identifications and automorphism proofs cited in [OddActors §2](OddActors.md), in particular [Linear](../balance/Linear.md) and [Unitary](../balance/Unitary.md). This note does not suppose solvability of the maximal subgroup over the Sylow group or a lower bound of three on an offending rank.

## 1. Preliminary rank tests

For \(n\ge8\), four disjoint two-spaces give four commuting elements of order three with commuting lifts to a perfect central extension, by OddActors §§1–2. Here and below, to get the contradiction in \(X\) use [VisibleKernel §5](VisibleKernel.md). Its rank hypothesis holds by the diagonal determinant-one signs modulo scalars, of rank \(n-1\) for odd \(n\), \(n-2\) for even \(n\). The test uses the actual lift over the 3-part of the original kernel.

For \(q=3,\ n\ge4\), use the four-dimensional additive block and the vanishing commutator pairings of [InactiveOdd §2](InactiveOdd.md). At \(n=4\) the needed binary rank of four follows by tensoring two pairs of matrices
\[
              \begin{pmatrix}-1&0\\0&1\end{pmatrix},
              \qquad\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
on the two two-spaces. Each acts in one tensor coordinate alone. They preserve the identity Hermitian form, have determinant one on the four-space and commute modulo signs. No nonempty product in the four generators is scalar, by the underlying basis permutations followed by the diagonal signs. At \(n>4\) the rank follows already by the diagonal signs.

In the remaining range \(3\le n\le7\) use [StrongCosts](StrongCosts.md). The projective linear ranks are bounded by [OddActors (1)](OddActors.md), namely
\[
 \begin{array}{c|ccccc}
             n&3&4&5&6&7\\ \hline
             r_2(\mathrm{PGL}_n)&2&4&4&5&6 .
 \end{array}
\]
The unitary projectivities embed in the projective linear group over the quadratic field. In the linear row add at most two to the indicated bounds for a field and a graph action, and only one for \(q\) prime. The diagonal outer group is cyclic by determinant, so the outer elementary rank is at most three, at most two for \(q\) prime and at most one at \(n=q=3\). In the unitary row add just one for field action on the quadratic extension. Its diagonal outer group is likewise cyclic, giving outer elementary rank at most two.

The unitary case \(n=q=3\) has the two stable generating overgroups of [B6 OddThree §3](../../B6/OddThree.md), so [StrongEven §1](StrongEven.md) applies. For the other cases we now prove inner displacement bounds on **any** nontrivial binary module \(V\) for an odd perfect central lift \(D\) as in StrongCosts. In particular these bounds apply even when several factors occur.

## 2. Linear groups

Let \(t\) be the involutive lift in \(D\) of an inner involution. First suppose the square of a matrix representative is a square scalar. The involution is projectively a pair of opposite signs. From a line in the smaller eigenspace to the larger eigenspace of dimension \(r\ge2\), take the additive root group \(U\) of maps with these source and target coordinates, adding the identity. Thus \(U\cong\mathbf F_q^r\) and \(t\) acts by inversion.

The preimage of \(U\) in \(D\) is abelian. Its commutator pairing is biadditive, alternating, and invariant under determinant-one changes in the target. Each coordinate line pairs trivially with itself by a shear fixing that line and adding it to a different coordinate. For two different lines, negate the first one and the source, leaving the second one unchanged. This has determinant one, and on parameters negates precisely one of the two tested lines. Hence their pairing vanishes as well, by odd order.

In this abelian preimage the differences under \(t\) give a copy of \(U\). They project onto \(U\), are inverted by \(t\), and have trivial intersection with the central kernel. The lifted target special linear group normalizes this copy, since it centralizes \(t\) by uniqueness of its involutive lift. Its transitivity on the nonzero additive characters follows by identifying them with vectors in the dual over \(\mathbf F_q\) using the field trace. Over a binary splitting field all \(q^r-1\) nonzero weights occur by faithfulness modulo the centre. Interchange of opposite weights by \(t\) gives
\[
                            d_V(t)\ge (q^r-1)/2.                   \tag{1}
\]
For \(n=q=3\) this gives four, strictly greater than both rank thresholds of StrongCosts. For \(q\ge5\) it gives at least twelve.

If the square is a nonsquare scalar, the natural space is a sum of quadratic field lines, \(n\) even. On one field line apply field conjugation adjusted by a multiplication to have determinant one, using norm surjectivity. On the others apply the identity. The product of the projective involution with its conjugate by this operation gives opposite signs on the chosen line and its complement, since the square root of the nonsquare has trace zero. In \(D\) an odd power of the product is the corresponding involutive lift. Ranks cannot increase under powers and the rank of a product is at most the sum, giving
\[
                            d_V(t)\ge(q^{n-2}-1)/4 .
\]
Here \(q\ge5\), since \(n\ge4\). For \(n=4,q=5\) this gives six against thresholds five and four. For \(q\ge7\) or \(n\ge6\) it gives at least twelve. This completes the linear row by StrongCosts.

## 3. Unitary groups with nondegenerate eigenspaces

Write \(k=\mathbf F_{q^2}\), \(\bar a=a^q\), with \(q\ge5\). A unitary representative of the involution has square a norm-one scalar. Its square roots lie in \(k\), since \(2(q+1)\mid q^2-1\). If they have norm one the two eigenspaces are nondegenerate and perpendicular. Choose a hyperbolic plane in one and a nonsingular line in the other. In the resulting three-space \(t\) acts projectively as \(\operatorname{diag}(-1,1,-1)\) for an antidiagonal Hermitian form. This uses the ordinary diagonalization and norm calculation for finite fields.

We extend [B6 OddThree §4](../../B6/OddThree.md) from prime fields, allowing arbitrary odd central kernel. Use the lower triangular special unitary radical with entries
\[
              (21,32,31)=(x,-\bar x,z),\qquad
                     z+\bar z=-x\bar x .
\]
Write \(U\) for this group, \(Z\) for its centre, and use tildes for their preimages in \(D\). Here \(Z=U'\) is the trace-zero line with \(x=0\), and the commutator on first parameters is the determinant form \(\bar y x-\bar x y\), up to sign. We have \(U/Z=k\), with \(t\) acting by inversion. Diagonal elements
\[
                  \operatorname{diag}(a,\bar a/a,\bar a^{-1})
                      \qquad(a\in k^\times)
\]
provide all norm scalings of \(Z\), and for \(a\in\mathbf F_q^\times\) all ground-field scalings of \(U/Z\).

First \([\widetilde Z,\widetilde U]=1\). Indeed these commutators are central, hence trivial against \(\widetilde U'\) in the second entry. But \(\widetilde Z\) is the product of \(\widetilde U'\) and the central kernel, since \(Z=U'\). Thus the pairing factors through \(Z\times U/Z\), and \(t\) inverts it while fixing its values.

Now the commutator on \(\widetilde U\) induces a biadditive alternating map
\[
                  f:k\times k\longrightarrow\widetilde U'
\]
with values in an abelian group of exponent the field characteristic. We check that \(\widetilde U'\to Z\) is an isomorphism. The restriction of \(f\) to each \(\mathbf F_q\)-line takes values in the central kernel and is invariant under simultaneous multiplication by each member of \(\mathbf F_q^\times\). Such a restriction vanishes. For vectors \(x,y\) on the line and \(a\ne0,-1\) expand \(f((1+a)x,(1+a)y)=f(x,y)\), writing the target additively. This gives
\[
                  f(x,(1+a+a^{-1})y)=0,
\]
using \(f(ax,y)=f(x,a^{-1}y)\) on that line. Choose \(a\) outside the at most two roots of \(a^2+a+1\) and the two forbidden values. Such a choice exists also at five. This proves vanishing.

Polarizing \(f(v,av)=0\) gives \(f(av,w)=f(v,aw)\) for all \(a\in\mathbf F_q\). For a basis \(v,w\) of the two-space \(k\), every value of \(f\) therefore has the form \(f(v,cw)\) for a ground-field scalar \(c\), by taking the determinant of the coordinates. These values form a group of order at most \(q\). Since they generate \(\widetilde U'\) and map onto \(Z\) of order \(q\), this proves the isomorphism.

Every nonidentity character of \(\widetilde U'\) occurs on \(V\) over a splitting field, by norm scalings and faithfulness modulo the centre. Each such weight space is stable under \(\widetilde U,t\). Choose one ground-field line in \(U/Z\). Its preimage is abelian by the vanishing just proved. In that preimage the differences under \(t\) give a copy of the additive line by the same inversion argument as in §2. Here \(t\) fixes \(\widetilde Z\) pointwise since it fixes both the central kernel and \(\widetilde U'\cong Z\). On a given nontrivial weight space for \(\widetilde U'\), conjugating this additive line by \(\widetilde U\) multiplies its eigencharacters by all possible characters of the line. Indeed the commutator on the two-space is the nonsingular determinant, and multiplying a fixed nonzero additive functional by the \(q\) ground-field scalars gives all functionals. Thus all \(q\) eigencharacters occur. Interchanging opposite characters by \(t\) gives
\[
                             d_V(t)\ge(q-1)^2/2\ge8.               \tag{2}
\]
This exceeds both thresholds of StrongCosts in all the indicated dimensions.

## 4. Unitary groups with totally isotropic eigenspaces

If the two square roots have norm \(-1\), the eigenspaces are complementary totally isotropic spaces, so \(n\) is even. For \(q\ge7\) it suffices to interchange one hyperbolic pair of eigenvectors. Adjust the determinant of the interchange by scaling that pair by \(a,\bar a^{-1}\) for trace-zero \(a\ne0\). The product with the conjugate gives opposite signs on the plane and its complement. Thus the same power argument as in §2 and (2) give \(d_V(t)\ge(q-1)^2/4\ge9\).

For \(q=5\) choose two hyperbolic pairs on these eigenspaces. The upper rectangular group on the pairs, after multiplying its parameters by a trace-zero scalar, is the additive group of Hermitian two-by-two matrices over \(k\). The involution inverts it and the two-dimensional special linear group over \(k\) acts by
\[
                              B\mapsto gB\bar g^{\mathsf T}.
\]
The preimage in \(D\) of the rectangular group is abelian. To see this, take the central commutator pairing. A diagonal \(g=\operatorname{diag}(a,a^{-1})\) with \(a\) of order three fixes the diagonal parameters and acts without fixed points on the off-diagonal parameters. Hence they pair trivially across these spaces. A determinant-one interchange swaps the two diagonal units, so their pairing is zero, and their prime-field span is the whole diagonal space. Its conjugates under the shears span the entire Hermitian space. Thus the pairing vanishes.

As before the differences under \(t\) lift this group uniquely as an inverted subgroup. On the dual, the trace pairing \((B,C)\mapsto\operatorname{tr}(BC)\) is nonsingular over \(\mathbf F_5\). Hence the nonzero character orbits are the nonzero Hermitian congruence orbits, using inverse conjugate transpose for the action on the dual. Each has at least \(26\) members. For rank one this follows from transitivity on the \(26\) image lines. For rank two the stabilizer in \(\mathrm{SL}_2(25)\) is a special unitary group of order \(5(5^2-1)\), by diagonalization and the two-space order calculation. The orbit has order \(5(5^2+1)\). Thus \(t\) interchanges at least thirteen pairs of nonzero weights. Again StrongCosts applies.

These estimates use odd lifts only for the groups explicitly indicated. In particular the proof in §3 recovers the commutator subgroup of the lifted radical without asserting splitting of the whole special unitary group or a formula for its multiplier.
