# Returning through odd quadratic groups and the eight-space

## 1. Reduction

This finishes [OrthoSmall](OrthoSmall.md). We have the assembled degree $m=n+c\ge18$. Let $y$ be an involution of $T$ and take the largest fixed block as in [Return §1](Return.md). Its dimension $d\ge9$. It is quadratic, or type A on a paired or skew-adjoint action with dimension factor two. We keep the ordinary support-four signs of that note and set $k=4/e$, so a quadratic block with $k=2$ has parameter $v=q^2$. The residual dimension $d-k$ is at least five in the quadratic case. Its group is perfect and simple modulo scalars even in degrees five and six by [Quadratic §2](Quadratic.md), [ThinReturn §1](ThinReturn.md) and [NarrowReturn §4](NarrowReturn.md). Hence Return §§1–3 prove
$$
                          U_y\le T,\qquad \bar B\le F.
$$
Use its notation $R=S(A)$ and $F_*=F/Z(F)$. As before $F_*$ has the whole section $R$, and the residual label is a fixed component modulo the odd core at a nontrivial inner involution.

The type A case uses [PlaneReturn §§1–2](PlaneReturn.md) at $d\ge9$, including the extra kernel condition in the nine-space case. The valuation of $R$ is at least 36 there. For quadratic labels we treat separately the following rows.

* If $e=2$, the whole valuation is at least 32. For $d\ge11$ use [Blocks](Blocks.md) at $d-2\ge9$ and [T07, SmallFixed](../T07/SmallFixed.md) with the whole label of dimension $d$. For $d=9,10$ use §2 below for alternating and classical indices and [T07, LowInner I8](../T07/LowInner.md) for the exceptional and half comparisons. The parameter $v$ is square in both of these cases.
* If $e=1$ and $d\ge13$ use Blocks on the residual degree at least nine and SmallFixed again. If $d=12$ use §2 and LowInner I8 on the degree-eight residual. In all these cases the whole valuation exceeds twenty.
* If $e=1$ and $d=9,10,11$, the action must be ordinary split and we use §4.

Outside the degree-eight comparison all direct cases give $\bar B=F$ by the commutator calculation of Return §5. In particular $d-k>2k$ there. We treat the possible triality ambiguity in §3.

## 2. Residual degree seven over a square or eight

For a quadratic fixed label $R_0$ of degree seven over an odd square, or degree eight over any odd parameter $v=p^f$, consider the fixed label test in a simple host. We only need an inner involution. For alternating and classical hosts we claim the same result as Blocks §§3–4 except that the isomorphism of the projective eight-space can use a triality automorphism.

The sectional 2-rank of $R_0$ is at least six. Take one split four-space and the two even signs on an orthogonal ternary space, as in Blocks §5. We record explicitly a mark excluding any even or alternating host by [MarkedAction §2](../../HighRank/outer/MarkedAction.md). If the component over $R_0$ has a nontrivial center, use its central involution as in [T06, Six O2](../T06/Six.md). Otherwise at $v\ge5$ take the sign on a split four-space. It belongs to either of the two perfect plane factors on the determinant model there. These are subnormal in the centralizer of that sign, allowing interchange of two four-dimensional eigenspaces since the subgroup preserving each has index at most two. The plane factors act faithfully on the four-space with the given central sign, and projection is faithful on this block since its complement is nonzero. At $v=3$ the degree is eight. As in Six O2, take the sign on a nonsplit six-space of square determinant, completing by a nonsplit or a split plane to the required type. It belongs to the perfect six-space subgroup and the two dimensions differ. In each case lift the sign through the odd kernel as in Six O2. It lies in the required canonical lift by odd index. Thus the stated exclusions hold.

For an odd classical host of another characteristic $u$ use a section $\operatorname{PSL}_2(v^2)$ of $R_0$ by the Hermitian determinant model on four coordinates, with complement chosen for the required type. This forces every contributing natural degree $a$ to be at least $(v^2-1)/2$ as in Blocks §3. When $v\ge5$ this gives $a\ge12$. The elementary sectional rank in characteristic $u$ of the resulting simple classical block is strictly greater than ten, contrary to
$$
                    \rho_u(R_0)\le8+\lfloor8/u\rfloor\le10.
$$
Indeed the linear, unitary and symplectic groups have the full rectangular, skew-Hermitian or symmetric shears. In quadratic type six hyperbolic pairs give at least fifteen. For five pairs in a nonsplit twelve-space take the alternating shears of dimension ten together with the line operations $T_{e_1}(az)$ for $z$ a fixed nonsingular vector of the residual plane and $a$ in the field. They commute with the shears since these fix $e_1,z$, and intersect them trivially by their action on $z$. Thus rank at least eleven also holds there.

At $v=3$ the odd prime valuations other than at three are at most two, by the factors
$$
                3^2-1,\quad 3^4-1,\quad 3^6-1,\quad 3^4\pm1.
$$
On the other hand sectional 2-rank at least six forces contributing degree at least four in the other families and at least six if quadratic by Blocks (2). Their defining valuations are at least four, a contradiction. Here and in the same-characteristic comparison use the elementary extension to both quadratic six-spaces of ThinReturn §1. The fixed group of an inner action is read directly on the ordinary space by the splitting or quadratic-algebra alternatives. No inner element requires an outer diagram adjustment.

Thus the characteristic is $p$. Use the common Sylow center as in Blocks §4 and compare the powers 9 and 12. The quadratic seven-space is distinguished from symplectic degree six by the Sylow-center conjugacy count at rank three. The two eight-space signs have different simple orders. These are the required natural labels, and the canonical lifts in the fixed group are quasisimple by the block description and the central kernel in LocalTransfer (3). No assumption about the automorphism of the eight-space is included in this conclusion.

## 3. Comparing through the ordinary eight-space

There are two cases. We have $d=10,k=2,v=q^2$ or $d=12,k=4,v=q$. The fixed residual label just found is quadratic of degree eight. Thus an inner action on $F_*$ has either an ordinary quadratic eigenspace of that size over $v$, or a self-adjoint quadratic extension on a space of degree sixteen over $\sqrt v$. The latter is impossible.

For $d=12$ its order would be at most $4v^{60}$, whereas $|R|\ge v^{66}/16$. For $d=10$ put $w=\sqrt v$. The residual type is that of the ten-space since a hyperbolic pair was removed. A split extension eight-space traces to a split sixteen-space by its totally singular half-space. This ambient order lacks a prime of order sixteen on $w$ dividing $w^8+1$, whereas the ten-space order contains $v^8-1=w^{16}-1$. If the residual is nonsplit then $R$ is minus type of degree ten and contains the factor $v^5+1=w^{10}+1$ before powers of two are removed. A prime of order twenty on $w$ exists by [Pairs §3](Pairs.md) and divides that factor. Neither quadratic order of degree sixteen contains it. This proves the exclusion for both types.

For two commuting good lifts $r,s$ on disjoint $k$-spaces in $A$, use the perfect preimage $B_s$ of Return §3. Its map to the **ordinary** $\Omega_8^\epsilon(v)$ on the residual eight-space in $A$ is onto with odd kernel. Indeed the support is proper in $A$, and the ordinary group still embeds projectively on the assembled space since the deleted summand is fixed pointwise and nonzero. In the doubled case its full scalar extension action is faithful on that residual representation for the same reason. Both $Z(J)$ and the earlier kernel of the preimage are odd. On projecting $B_s$ through $X_y$ to $F_*$ its image is also an ordinary $\Omega_8^\epsilon(v)$, by §2 and the preceding paragraph. Odd normal subgroups there are trivial since its center has order at most two. The second map therefore factors through the first and induces an isomorphism of the ordinary groups by their equal orders. This is more information than an arbitrary identification of the projective simple groups.

We show directly that the image of $r$ under this isomorphism has precisely the required support. In the ordinary eight-space its centralizer has defining-prime part $v^6$ for support two and $v^4$ for support four, from the two orthogonal factors, with only powers of two lost by restriction to the derived isometry group. The involution is noncentral. Its image must be an ordinary sign with negative eigenspace of even degree by determinant. Consequently at $k=4$ it still has degree four, and the determinant of that four-space is square by the spinor sign. It is therefore split.

At $k=2$ only support two or six is possible. In the original ordinary group take three equal-norm perpendicular lines on a split four-space, with the prescribed two-space on the first two. This is possible since $-1$ is square over $v$. The three signs negating two of the lines are conjugate, since their permutation cycle belongs to the derived group by the two equal reflection norms. The product of two signs is the third. If their images all had support six the first two would be negatives of signs of support two, and their product would have support at most four by intersection of their complementary fixed spaces after removing both scalar negatives. This is impossible. Thus the support is two, again split since its determinant is square and $-1$ is square.

This argument handles all changes of identification that actually lift to the two ordinary groups. It requires no choice of a triality representative or a triality-equivariant choice of sign. The same reasoning applies with $r,s$ interchanged. Hence the fixed residual block of degree eight in $F_*$ is complementary to the indicated support $k$. The dimension is $8+k=d$ and the type is that of $A$, so $|F_*|=|R|$ and $\bar B=F$.

## 4. Small ordinary split cases

Let $d=9,10,11$ and $e=1$. The opposite block has degree $d'\ge7$, and if $d=9,10$ we have $d'\ge8$. Use the four on three hyperbolic pairs in the opposite block as in [ShortReturn §4](ShortReturn.md). They exist even at the minimum degrees. Its nonidentity elements are all good. As in [PlaneReturn §3](PlaneReturn.md), either some element of the four acts trivially on $F_*$ and gives $\bar B=F$, or there is a direct product section over the two blocks, before any quasisimplicity assumption on their canonical preimages.

In the second case the two valuations add to more than twenty. In fact for $d=9$ both blocks have degree nine. At ten and eleven even the smallest possible opposite degrees give the required inequality. The fixed label at any element of the opposite four is the whole label of degree $d$. Use Blocks §§3–4 and [T07, LowInner I8](../T07/LowInner.md) with this product, or just the whole section at eleven. This yields the actual quasisimple fixed lifts in a classical host. Finish by the simultaneous preimage and odd generation of ShortReturn §4. In particular no identification of the opposite eight-space under triality is needed. Only the presence of its three support-four signs and its whole simple quotient is used.

## 5. Ambient conclusion

The last conjugation in Return §6 compares whole blocks of degree at least nine. Thus the possible triality issue of §3 does not reappear. Use the opposite-block comparison of ShortReturn §5. We have $H_y\le T$ for every involution of $T$, and Return §7 and [Indices](Indices.md) prove both conclusions of OrthoSmall §1.

The only additional order tests are the displayed products, prime searches at exponents sixteen and twenty covered by Pairs and the fixed-dimension two- and four-space counts. The comparisons on the eight-space use two ordinary images of a supplied finite subgroup with the indicated odd kernel, not a search for central covers. The bounded arguments of Return and OrthoSmall apply unchanged.
