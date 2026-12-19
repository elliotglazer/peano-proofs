# The possible central three in the binary calculation

**Proposition.** In the situation of [MS-binary-cost](MS-binary-cost.md), assume there is a critical plane pair. Then the unique noncentral chief factor $B$ in the group of distance-two generators is an ordinary six-symbol natural module, possibly in the second six-point action. In particular $\kappa$ acts trivially on it.

Retain the notation $A=W_a/N$, $\widetilde A=L_a Q_a/Q_a$, $\widetilde S=M_a/Q_a$. We suppose $\kappa$ acts nontrivially. Then $|\kappa|=3$ and we use the $\mathbf F_4$-vector structure of (64), writing $m$ for the dimension of $B$ in this structure. The action of $\widetilde A$ is faithful, because the kernel is contained in the scalar subgroup which acts faithfully. In particular $m\ge3$, since $|\mathrm{GL}_2(4)|=180<1080$. Every lift of a double transposition of order two is a transvection in this structure, by the difference rank bound of (63), which is at most three over $\mathbf F_2$.

The module $A$ is a direct sum
$$
           A=B\oplus C_A(\kappa),\qquad B=[A,\kappa],\qquad [C_A(\kappa),\widetilde A]=0.       \tag{68}
$$
Here we identify the noncentral factor with the actual summand. Indeed averaging over $\kappa$ gives an $\widetilde S$-equivariant idempotent. Its kernel has no trivial composition factor since the averaging operator vanishes on the whole kernel and would be the identity on a trivial factor. Uniqueness of the noncentral factor now gives the assertion, using perfection for the other summand. Write $\lambda:W_a\to B$ for the resulting projection.

## 1. Dimension three

For a diagonal or tangent plane let $s$ denote a lift in the opposite elementary group of a transposition and $t$ the lift of its double transposition. They commute. The hyperplane fixed by $t$ on $B$ is stable under the semilinear involution $s$. On an invariant $r$-space over $\mathbf F_4$ such an involution has a binary fixed space of dimension $r$. Indeed it has a fixed space of dimension at least $r$ by its square-zero difference over $\mathbf F_2$. This space and its multiple by a primitive cube root meet trivially, giving the reverse inequality. Thus the binary codimension of the common fixed space is $2m-(m-1)=m+1$. This excludes the tangent case by (63), and forces $m=3$ in the diagonal case. It also forces $|\pi_c(W_a)|=8$ in that case with $c$ as in (63), since the second index bound there is at most twice this order.

If only even planes occur, the fixed space of each such four-group has codimension one over $\mathbf F_4$ by (63). Three conjugates generate $\widetilde A$. Indeed the two four-groups on the matchings
$$
            12,34,56\qquad\text{and}\qquad 12,35,46
$$
generate the whole stabilizer in $A_6$ of the pair 12 in the projection, since they supply transpositions $(34),(56),(35),(46)$ on the four remaining letters. That stabilizer is maximal. Its orbits on pairs have lengths $1,6,8$, and a block containing the fixed pair would have size dividing fifteen. Add the even plane of the matching $13,24,56$, which moves this pair. These planes have unique Sylow lifts through the central odd kernel in $\widetilde A$. Their generated group therefore projects onto $A_6$ and is all of $\widetilde A$ by perfection. Intersecting their three fixed hyperplanes gives zero, proving $m\le3$. Thus in every case left we have $m=3$.

Since there is no tangent critical pair, the list of [MS-binary](MS-binary.md) §3 leaves just $P=E$ or $P=\langle E,w\rangle$. Here $E=\langle X_1,X_2,X_3\rangle$ is the group of the three transpositions on a matching. Indeed the other groups in that list contain neither a diagonal nor an even plane. Every critical image through a given incidence now lies in its indicated $E$, by the Sylow enumeration in MS-binary-cost §2.

## 2. Twenty-one projective points

On the projective plane of $B$, the group $A_6$ acts faithfully, since it is simple and a double transposition is a transvection. No point or line is invariant. For instance a proper $\widetilde A$-invariant subspace would give actions of $\widetilde A$ on two spaces of dimension at most two, necessarily trivial since every nontrivial image has order at least 360. This would make the action trivial by perfection.

There are 45 double transpositions in $A_6$, a single class, and their centers form an orbit $\mathcal Y$ of projective points. This orbit has length dividing 45, at most 21, and at least six by simplicity and the absence of an invariant point. The candidate nine would require a subgroup of order 40 in $A_6$. Its Sylow 5-subgroup would be normal since its number divides eight and is one modulo five. The normalizer of a 5-cycle subgroup in $S_6$ has order twenty, by choosing the image of one letter of the cycle and the automorphism of that cycle. Hence the length is fifteen. The same proof applies to the axes. Thus each center occurs three times and each axis occurs three times.

The six remaining projective points form an orbit on which $A_6$ induces the full alternating group, by order and simplicity. In particular no three of them are collinear. Otherwise triple transitivity would put all six on one line, which has only five points. Write $\widehat{\mathcal Y}$ for the 45 nonzero vectors over the fifteen points. These are a single orbit of $\widetilde A$ since the central scalars are present.

We need two consequences.

1. **Every nonzero vector of $C_B(E)$ lies in $\widehat{\mathcal Y}$.** Consider the three double transpositions of $E$. They lift to commuting transvections. Their centers are fixed by all three and preserved projectively by all of $E$. In fact a commuting transformation preserves the image of each difference, and commuting involutions with linear action fix all the vectors on a preserved one-space. If at least two centers are distinct, all three are distinct. This follows by permuting the matching blocks, since the even permutations of the six symbols induce the full $S_3$ on these blocks. The three centers belong to the common fixed space, of dimension at most two over $\mathbf F_4$. Each contributes a nonzero fixed vector for one odd involution of $E$ by the semilinear calculation in §1. These are all nonzero binary fixed vectors since the common fixed space under this additional involution has dimension at most two over $\mathbf F_2$.

   If the centers coincide, the axes cannot also coincide. Indeed a fourth commuting double transposition, for example $(13)(24)$ commuting with $(12)(34)$, has a lift commuting with the lift of that involution. This follows from the unique Sylow lift of their four-group. Two commuting transvections on the three-space have either the same center or the same axis. Each center lies in both axes, so distinct centers force equal axes. Having both data common to the original three would therefore contradict the number three for centers and for axes. Consequently the three transvections with common center have common fixed space equal to that center, proving the assertion also in this case.

2. **Every affine binary subspace of dimension three in $B$ meets $\widehat{\mathcal Y}$.** Otherwise its eight vectors give at least seven nonzero vectors above the other six projective points. Two distinct vectors $u,v$ would lie over the same point. Choose $w$ in the subspace over a different point. Then $u+v+w$ lies in the affine subspace, and represents a third point on the projective line through those two. This contradicts the preceding triple test.

## 3. Projected rank three is impossible

Consider the projection $f:A\to\pi_c(W_a)$ of (65) for any $c$ at distance $d-2$. Take the incidence at $a$ towards $c$, so $f$ kills its subgroup $J$. Then $F=f|_B$ is onto. Indeed $A$ is generated by the $\widetilde A$-conjugates of the image of $J$, and for $u$ from that image, $g\in\widetilde A$, (68) gives
$$
                 f(gu)=F(g\lambda(u))+F(\lambda(u)).                 \tag{69}
$$
We use the same notation for the projection on $A$ and its composite from $W_a$.

Suppose $f$ has binary rank three. Its image is then the whole transposition group of a matching at $c$ by the observations at the end of §1. In that group let $t_3$ be the product of all three transpositions. No **individual** generating group from a vertex at distance at most two from $a$ projects onto a group containing $t_3$, since a tangent plane has been excluded.

Choose one generator group $U_\delta$ at the incidence of $J$ whose image $D=\lambda(U_\delta)$ is nonzero. Such a group exists since the extra central piece in (61) belongs to $K=\Omega_1 Z(T)\le Z_{0,a}$ for every vertex through that incidence, and $J$ generates $W_a$ under $L_a$. The space $D$ is $T$-invariant. Choose a nonzero $v\in C_D(T)$ by the binary orbit count. Then $v\in\widehat{\mathcal Y}$ by §2, since $E\le P$. Lifting $v$ in $U_\delta$, equation (69) shows that the affine subspace
$$
                        F^{-1}\big(t_3+F(v)\big)
$$
misses the entire orbit $\widehat{\mathcal Y}$. Its binary dimension is three, a contradiction. Thus every such projection has rank at most two. This excludes the diagonal case by §1.

## 4. Rank two and the even plane

Only even planes remain, possibly together with root pairs. Thus $P=E$ by (67). Choose $c,b$ a critical plane pair and $a$ two steps before $b$ on the path from $c$. Then $\pi_c(W_a)$ contains the whole even plane supplied by $U_b$, and hence equals it by §3. Therefore every individual projected generating group is either zero or that entire four-group, since a root group would contain a transposition.

Move $b$ by $L_a$ to a vertex $\delta$ through the incidence at $a$ towards $c$. This is possible since $M_a=T L_a$. Put $D=\lambda(U_\delta)$. Then $D$ is fixed by $T$ since $P=E$ acts on its natural module by shears on a fixed plane. In detail $[U_\delta,T]\le\Omega_1 Z(T)$ by the lift lemma, as each displacement projects into that plane. Since $\Omega_1 Z(T)\le Z_{0,a}$ this proves the assertion. Thus $\dim_2 D\le2$ by §2. Equality holds by (69) since the transported $U_b$ gives rank two. The three nonzero vectors of $D$ belong to $\widehat{\mathcal Y}$ and give distinct projective points. Indeed an odd involution of $E$ acts semilinearly, so two distinct nonzero fixed vectors cannot differ by a scalar.

The stabilizers in $\widetilde A$ of these three vectors together generate $\widetilde A$. To see this, each projects onto the entire stabilizer of the corresponding projective point since the central scalars are available. This stabilizer is maximal of order 24. In fact a proper larger group would have index a proper divisor of fifteen, impossible by simplicity and order. The three projected stabilizers are distinct since a maximal subgroup here is self-normalizing and the fifteen points form one orbit. Generation now follows by perfection.

For each $g\in\widetilde A$ the map
$$
                   v\longmapsto F(gv)+F(v)\quad(v\in D)
$$
is either zero or bijective, by (69) and the individual group alternatives above. Multiplying $g$ on the right by a member of the stabilizer of a nonzero $v\in D$ preserves the value at $v$, hence preserves which alternative holds. The generation just proved forces the same alternative for every $g$. At the identity the map is zero, whereas the transport to $b$ is bijective. This contradiction finishes the proof.

## 5. Scope and checks

The only external group hypotheses are those in [MS-binary-cost](MS-binary-cost.md), SHA-256 BF328D799E0A7FE738DDFAF410373504AE3C7FBE5CAD277D5FE22FB16E772A9D. The argument compares the possible odd central action on the extra section in S52 of [S5Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S5Stmt.lean), blob 22d24ce025c79ee2e9ccd3b720e8f1ec143e02b2. No structure or existence theorem for a triple cover or for its representations is used.

Two points in the argument are sensitive to the lifting issue. A product of all three transpositions might be a sum of projected generators in §3, and is excluded only from each individual image. Also an odd involution need not act linearly over the four-element field, and this is precisely what restricts the fixed spaces and ensures distinct projective points in §4. The calculation uses the group and section tables as before, and only the projective points and lines of a three-space over the four-element field. There is no computational input. This result excludes a nontrivial action of $\kappa$ on $B$ only. It leaves the ordinary natural and second six-point actions.
