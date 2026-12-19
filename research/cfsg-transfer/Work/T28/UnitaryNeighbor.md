# A unitary neighbor on the unique line

## H1. Claim and a powering test

In [I1](LinearInput.md) retain the first test at the chosen standard plane and replace the second by a neighbor with $J/Z(J)\simeq\mathrm{PSU}_m(Q)$ for $Q$ even, $m\ge3$, with nonabelian simple projective group. Then (21) follows. We assume (27), as the contrary already gives I1, and derive a contradiction. There is no divisibility restriction on $Q$.

We isolate a version of [S4](SymplecticNeighbor.md) for a power other than inversion. Let $S=J/Z(J)$ and suppose
$$
             K\le J,\qquad x\text{ induces an inner automorphism of }J.
$$
Identify inner actions with $S$. Suppose $B_1\le B$ is the kernel of the outer action with $B/B_1$ cyclic, and write $A$ for the elementary abelian image of $B_1$ in $S$. Thus $A$ contains the image of the determinant-one diagonal $p$-group $T_K\le B$ of $K$ and the nonidentity inner action of $x$. Assume the following.

* In the central extension $J$ the lifts of any commuting pair of order-$p$ elements of $S$ commute.
* There is a $\bar g\in S$ inducing the same power $a\ne1\bmod p$ on all of $A$. If $B_1<B$, it can be taken fixed by a representative $b\in B$ generating $B/B_1$.

These conditions contradict (27). Indeed lift $\bar g$ to $g\in J$ and take $v=gxg^{-1}x^{-1}$. As $x$ acts by conjugation by a lift of its inner image, the commutator is in $J$ and has order $p$. To verify this, the conjugated lift is its $a$th power times a central element, so the two lifts commute and have equal $p$th powers. The projected commutator is the nontrivial $(a-1)$st power of the inner image. The first condition gives centralization of $v$ by $B_1$, and $b$ also centralizes $v$ when needed, since it sends $g$ to a central multiple and fixes $x$. Moreover $v$ acts on $J$ as $x^{a-1}$, hence centralizes $K$. Adjoining $v$ to $B$ in the normalizer of a root group of $K$ gives $v\in C_B(K)=E$. Thus $gxg^{-1}\in E$ and (27) forces $g$ to preserve $\langle x\rangle$. Since $g$ fixes $y$, it normalizes $L$ and $K$.

The field and graph factors of $g$ on $L$ act together with exponent one on $\lambda$ by centralization of the exceptional scaling $y$. On $K$ they have the same factors. Thus the linear part must act projectively on $T_K$ as the scalar $a$ on the exponent space. As in S4 the linear part is monomial and a permutation would have to carry every $e_i-e_j$ to $a(e_i-e_j)$ modulo constants. For $k\ge4$ any unoccupied position kills the constant. At $k=4$ with disjoint supports the two opposite nonzero entries on one pair cannot be constant. At $k=3,p\ne3$ summing the entries kills the constant. In these cases one must preserve each unordered pair, so the permutation is the identity and $a=1$. At $k=p=3$ the central scalar of order three in $K$ has nontrivial image in $S$ by the commutator argument of S4 using the first condition. It is fixed by the action on $K$, contradicting the second condition. This proves the test.

## H2. Elementary unitary facts used for the fixed groups

Write $F=\mathbf F_{D^2}$, $\bar c=c^D$ for a power of two $D$. Hermitian forms are linear in the second variable. Use $\mathrm U_t(D)$ for the full isometry group, $\mathrm{SU}_t(D)$ for determinant one and prefix $\mathrm P$ for the projective image. We record the facts used in the exclusion, including for fixed fields and blocks.

For $t\ge3$ the group $\mathrm{PSU}_t(D)$ is simple and its special preimage perfect except at $(t,D)=(3,2)$. Here is a verification. The elementary groups $X_{ij},L_i,U_i$ of [Generators §5](../../B5/Generators.md) generate by the indicated elimination of an isotropic vector and its partner. These groups belong to the conjugates of the point radicals $R_f$ in [Unitary §1](../../HighRank/balance/Unitary.md), since each acts trivially on the three factors of the flag of its target isotropic line and its perpendicular. For perfection when there are two hyperbolic pairs, each short group $X_{ij}$ occurs in the derived group by conjugating in the determinant-one linear group on two isotropic coordinates with inverse adjoint on their mates. A diagonal with entries $a,a^{-1}$ acts by $a^2\ne1$ for some field unit $a$. Use changes of the signed pairs for every orientation. The commutator with the short group on $j,-i$ then gives every long parameter by the trace map. In odd dimension on at least two pairs the first parameter of $U_i$ admits a nontrivial scaling by the same linear diagonals, hence the derived subgroup covers these parameters and contains the already obtained long groups. In dimension three the diagonal with entries $\lambda,\lambda^{D-1},\lambda^{-D}$ in pair, middle, mate order scales the first parameter by $\lambda^{2-D}$, nonidentity for a generator $\lambda$ when $D>2$. Commuting elements covering the first parameters gives all long parameters by the trace calculation of Generators §5. These arguments treat every displayed generator.

For simplicity take the action on isotropic lines. It is faithful projectively and transitive by the coordinate argument of Unitary §1. A point stabilizer is transitive on nonperpendicular points by its radical, and on the other perpendicular points by matching hyperbolic pairs on a totally isotropic two-space. In the latter argument extend a basis of the two-space by dual partners, clearing mutual pairings by adding multiples of the original vectors and using the trace map to make partners isotropic. Correct determinant by scaling one hyperbolic pair with entries $a,\bar a^{-1}$, which preserve both distinguished lines and attain all norm-one determinants. For dimension three the perpendicular orbit is absent. Otherwise neither perpendicularity nor nonperpendicularity together with equality is transitive. Use a hyperbolic pair and an isotropic point on a second pair for the first assertion, and the lines of $e_1,e_2,f_1+f_2$ for the second. There is therefore no nontrivial invariant partition. A nontrivial normal subgroup is transitive, making the images of all point radicals equal in the quotient. They generate and are $2$-groups, giving a perfect $2$-group quotient, necessarily trivial.

The Sylow two-subgroup center has order $D$ by Unitary §1. Briefly, the point count is odd, the radical of a point stabilizer lies in a Sylow subgroup there, its pointwise centralizer in that stabilizer lies in the radical by faithfulness on the radical modulo center, and the center of the radical is the point transvection group of size $D$. The latter is centralized by the Sylow subgroup since its parameter scalings have odd order. In dimension two the special unitary group is $\mathrm{SL}_2(D)$ by comparing inverse and adjoint in a hyperbolic basis, with the same center count for a Sylow two-subgroup.

For order comparisons the number of vectors of norm one in dimension $i$ is
$$
                         D^{i-1}(D^i-(-1)^i).
$$
Indeed all nonzero norms occur equally often by norm scaling. If the preceding number is $c_{i-1}$, the count by the last coordinate is
$$
                  c_i=c_{i-1}+(D+1)(D^{2i-2}-c_{i-1}),
                     \qquad c_0=0.
$$
Orthonormal bases exist by norm scaling and orthogonal complements, so multiplying these counts and dividing by $D+1$ gives the order of the special group. The scalar subgroup has order $\gcd(t,D+1)$. Thus the Sylow order is $D^{t(t-1)/2}$. In dimension three at $D=2$ even the full unitary group has order $648$.

It follows that no projective simple factor of this kind is $\mathrm{PSL}_k(q)$ for $k\ge3,q\ge4$ even. The Sylow center and Sylow order would force $D=q$, $t=k$. The ratio of special unitary to special linear orders then satisfies
$$
   1<\prod_{\substack{3\le i\le k\\i\ {\rm odd}}}
                 \frac{q^i+1}{q^i-1}<1+\frac1{q-1}.
$$
For the upper estimate the reciprocal product is at least $1-\sum_{i=3}^k2/q^i>1-1/q$ by the finite geometric sum. Equality of projective orders would make the displayed product $\gcd(k,q+1)/\gcd(k,q-1)$, an impossibility since its denominator is at most $q-1$. The small groups of orders at most $648$ cannot even receive a nontrivial image of $K$ by A2 and $|\mathrm{PSL}_k(q)|\ge20160$.

## H3. Powers in unitary groups when $p\nmid D+1$

We prove the two properties needed in H1 for the unitary group over $F$ at a prime $p\nmid D+1$. A projective elementary abelian $p$-group in $\mathrm{PSU}_m(D)$ has a unique elementary lift to $\mathrm{SU}_m(D)$ by taking Sylow subgroups across the central $p'$-kernel. Moreover every order-$p$ member of $\mathrm{PGU}_m(D)$ has a unique order-$p$ lift in $\mathrm U_m(D)$, automatically of determinant one by the same divisibility. We show that simultaneous powering by
$$
                                  a=-D\bmod p
$$
on any elementary abelian $p$-group $A$ of isometries is induced by a special isometry, and that lifts of any two elements of its projective image commute in every central extension of the projective group.

Here are details of the decomposition and determinant correction. Split the characters over the field $F'$ of degree $h=\operatorname{ord}_p(D^2)$ over $F$. On the original space the nontrivial character spaces grouped in Frobenius orbits give modules over $F'$. To see this directly, in the split space take a basis of one eigenspace and transport by entrywise $D^2$-power to the other spaces of the orbit. The fixed vectors have coordinates $v,v^{D^2},\ldots,v^{D^{2(h-1)}}$ in these bases. They are parametrized by $v\in (F')^j$ when the multiplicity is $j$. These spaces together with the fixed part exhaust the original space by dimensions. The action on each is scalar multiplication by its character in $F'$.

Hermitian duality sends a character orbit to the orbit obtained by the power $-D$. Indeed the dual action on the conjugate dual is the inverse conjugate transpose. Hence the Hermitian form pairs only such orbits, by applying the form isomorphism with the conjugate dual and comparing the split characters. A pair of different orbits gives two totally isotropic modules in perfect duality. One self-dual orbit has $-D$ in the subgroup generated by $D^2$ modulo $p$, hence $h$ odd, since the square of $-D$ generates this group. On this orbit the adjoint operation on the scalar field $F'$ is its involution $c\mapsto c^{D^h}$. Indeed it extends $D$-conjugation on $F$ and inverts the character values, which generate $F'$ over $F$. The field involution has these properties since $(-D)^h=1\bmod p$.

On a self-dual orbit the form is the trace to $F$ of a nonsingular Hermitian form for this involution of $F'$. Explicitly, given the original form $H$ define $H'$ by
$$
          H(v,cw)=\operatorname{Tr}_{F'/F}(c H'(v,w))
                            \qquad(c\in F').
$$
The trace pairing is nondegenerate by the root bound for the nonzero trace polynomial and multiplication by nonzero scalars. The adjoint rule gives sesquilinearity and applying the involution under the trace gives the Hermitian identity. Nonsingularity follows from that of $H$. These arguments also describe the centralizer as the unitary group on this module. On a different-orbit pair the centralizer is the general linear group over $F'$ of the first summand acting by the dual on the second.

It follows that on each orthogonal summand separately, including a paired summand as one, the original action and the action powered by $-D$ are isometrically equivalent. The sets of character orbits with multiplicities agree, since the different-orbit pair is just exchanged. For a pair, match one module by an intertwining linear isomorphism and the other by its uniquely prescribed dual. On a self-dual orbit, identify the two modules using their common character and match their $F'$-Hermitian forms by orthonormal bases. These constructions give a unitary conjugator. Correct its determinant inside the centralizer on the summand. On a paired summand the determinants available are $c/\bar c$ for all $c\in F^\times$, by taking determinants on the first summand and using the norm from $F'$ to $F$, which is onto by cyclicity. On a self-dual summand they are norms to $F$ of the elements of order dividing $D^h+1$ in $(F')^\times$. This fills the norm-one group of $F$ since the norm exponent is
$$
                  \frac{D^h+1}{D+1}\,\frac{D^h-1}{D-1},
              \qquad \gcd\left(\frac{D^h-1}{D-1},D+1\right)=1 .
$$
The gcd follows by substituting $D=-1$ in the second factor for odd $h$. The determinant of a scalar multiplication is its norm by the conjugate-root calculation in Z2. The correction therefore works on each summand. Use identity on the fixed part.

The action of $A$ on each summand has cyclic image of order $p$ if nontrivial. Its separate extension by identity lies in the special group since $p\nmid D+1$. Each such cyclic generator can be powered by $-D$ independently by the preceding paragraph. For two separate generators the commutator of their lifts in any central extension of the projective group is central of order dividing $p$. Applying a lift of the separate powering to the first gives equality with the $(-D)$th power of that commutator. As $-D\ne1\bmod p$, it vanishes. The generators of a single cyclic group lift to an abelian group. This proves the asserted commutation for the whole elementary group.

## H4. Field descent

We use the automorphism calculation of [Unitary §§1–3](../../HighRank/balance/Unitary.md). On the simple projective groups there, the point radicals and their transvection centers recover the action on isotropic points. Normalizing the action on a hyperbolic pair recovers a field automorphism on the base field by conjugating a transvection by the pair torus. The norm and trace comparison on the radical forces one of the two extensions to $F$, giving the projective semilinear isometries and no further outer action. In particular the outer group is solvable, by the determinant and field quotients.

Suppose a projective semilinear isometry of order $p$ has nontrivial field part of order $p$ on $F$. Then $D=D_0^p$ and $F$ has fixed field of size $D_0^2$. Its isometric representative has $p$th power a fixed norm-one scalar. Divide by a norm-one scalar giving this norm to the fixed field, possible by the last calculation of H3 with $D_0,p$ in place of $D,h$. Thus the semilinear operator has order $p$. The fixed-basis argument of F4 applies. Its fixed space carries a nonsingular Hermitian form defined over the fixed field, since $D$-conjugation restricts there to $D_0$-conjugation. The projective isometries fixed by the semilinear operation are exactly the projective unitary group over the fixed field. Indeed normalize a nonzero entry of a fixed projective matrix to one, giving entries in that field. Its similitude multiplier then also belongs to the fixed base field and one can rescale there by norm surjectivity. The special unitary subgroup of the smaller field lies inside the original special group.

In particular when $p\nmid D+1$ the inner images of any elementary group of order-$p$ automorphisms are all projectively special, since the diagonal quotient has order prime to $p$. If a field generator as above centralizes those images, their unique order-$p$ isometric lifts are fixed, and H3 over the fixed field gives a special conjugator fixed by this field action. Its power $-D_0$ is $-D\bmod p$ by Fermat.

## H5. Locating $K$ and finishing the exclusion

We now use $D=Q$ and the given neighbor $J$. By Z2, $p\mid |S|$. The order-$p$ element lift needed in R3 is available. For $p\nmid Q+1$ use H3 and the commutator of lifts of the powered element and the conjugator as in H1. For $p\mid Q+1$ use the diagonal in an orthonormal basis with multipliers $\lambda',(\lambda')^{-1}$ on two positions, where $\lambda'$ has order $p$ in the norm-one group. A coordinate swap in the special group inverts it and it is noncentral since $m\ge3$. Again the commutator lifts give a noncentral element of order $p$. Thus the orbit and $p$-layer arguments of R3, H4 on outer actions, and R2 give
$$
                       K\le J,\qquad K\triangleleft C_J(x).
$$

If the action of $x$ has nonidentity field part, its projective linear fixed group is the one in H4. It contains the special projective group over the fixed field. The commutator lift of R2 places that perfect projective group in the image of $C_J(x)$, with the small exception already excluded by size in H2. The perfect image of $K$ lies in the special group by determinant and is normal in it. Simplicity gives equality, impossible by H2.

If $x$ acts projectively linearly and $p\nmid Q+1$, it acts by an inner automorphism. On $B$ the kernel of the field action is exactly the inner kernel in the sense of H1, since the diagonal factor has order prime to $p$. The powering and commuting requirements in H1 hold by H3 and the last paragraph of H4. This contradicts (27).

Finally suppose $p\mid Q+1$ and $x$ acts projectively linearly. An isometric representative $X$ has $X^p=\mu I$ for a norm-one scalar $\mu$. When $\mu$ has a $p$th root among these scalars rescale $X$ to have order $p$. Its eigenspaces are then nonsingular and mutually perpendicular since the eigenvalues have norm one. Its linear centralizer in the isometry group is a product of unitary groups over the same field. Otherwise $\mu$ has no $p$th root even in $\mathbf F_{Q^2}^\times$, since $p\nmid Q-1$ and the norm of such a root would have $p$th power one. By F4 the polynomial is irreducible of degree $p$. The field generated by $X$ is the field of size $Q^{2p}$, and the adjoint on it is the involution extending the given conjugation, since it sends $X$ to $X^{-1}$. The trace construction of H3 gives a Hermitian space of dimension $m/p$ over this field. The isometries centralizing $X$ are exactly its unitary group.

In either case projective centralizer elements displace $X$ by a scalar, giving an abelian quotient by the projective image of its linear centralizer. Thus the perfect image of $K$ lies in that latter image. In each unitary block the special group maps into the original projective fixed group, by determinant one also after restriction of scalars. Its perfect factors therefore lie in the image of $C_J(x)$ by the commutator lift. At least one projective block projection of $K$ is nontrivial, since the kernel of all such projections is abelian. Its image lies in the special projective group by determinant, is normal there, and the small cases are excluded by size. This again contradicts H2. All cases are excluded, proving H1.

The field and subgroup bounds of F9 and I7 apply. The degree $h$ of H3 is at most $p-1$. All forms, dual bases, determinants, norms and conjugations are finite arrays on the corresponding extension fields. The unitary order recurrence and comparisons in H2 involve integer products with at most $m$ factors or rational geometric sums. The descent uses powers through $p$, so the argument and the test of H1 are internally uniform in $I\Sigma_1$.
