# Ranks and outer actions for the remaining exceptional rows

Write $F$ for the simple indexed carrier, and $q$ for its field parameter. The rows treated here are
$$
      G_2,\quad {}^3D_4,\quad {}^2B_2,\quad {}^2G_2,\quad {}^2F_4
                                                        \tag{1}
$$
including the derived case at $q=2$ for the last row. The half double-edge label uses the $C_2$ matrix in v2. We prove the following small-index facts.

1. Every odd-prime Sylow subgroup in $\operatorname{Out}(F)$ is cyclic.
2. If $p\ge5$ is different from the defining characteristic, every Sylow $p$-subgroup of $F$ is abelian of rank at most two.
3. Under [Constrained](Constrained.md) at $p\ge5$, none of (1) can be the socle of $W$.

We use the matrices from [RootMatrices](../../HighRank/outer/RootMatrices.md) and their carrier identification and cells from [FixedCells](../../HighRank/outer/FixedCells.md). In particular $H$ is the subgroup fixed by the specified endomorphism $\psi$ on the split group, $F=H'/Z(H')$, and $T_0,U_0$ are the fixed torus and positive group. The letter $T$ without subscript is reserved for the application in §4.

## 1. Outer actions

We give details since solvability alone in [FullOuter](../../HighRank/outer/FullOuter.md) would not give the required conclusion.

First consider the two ordinary rows. At triality with $q=2$ one can remove the reservation in FixedCells §4 here. Let $b$ be the central simple root and $d$ the sum of the three exterior simples. Then $b+d$ is the image of $b$ under the product of the three exterior reflections, and $2b+d$ is its image under the central reflection. Both products have fixed representatives. The commutator of the nonidentity letters for $b,b+d$ is the letter for $2b+d$. Indeed their inner product is $-1$, the difference is absent and the simple two-term string in FixedCells §3 gives the unit bracket. There are no higher mixed roots by the squared norm. Thus the $b$ letter belongs to $H'$ by conjugation. The exterior step group belongs to $H'$ by its order-seven torus. This gives all the signed step groups and $H'=H$ by the ordinary rank-one and cell argument of FixedCells §4.

Use the ordered pair of opposed chambers in [Crossing §§1–2](../../HighRank/outer/Crossing.md), [OddCoordinates §2](../../HighRank/outer/OddCoordinates.md). The pair stabilizer in $\operatorname{Aut}(F)$ maps onto the outer group, with inner intersection the image of $T_0$. The subgroup preserving step labels has index dividing two. It acts on each of the two positive simple groups by a scalar times a field power. Indeed their additive parameter groups admit all square scalars from the respective rank-one tori, generating the scalar fields as algebras. The parameter fields have sizes $q,q$ for $G_2$ and $q,q^3$ in triality. The exponents agree on $\mathbf F_q$ by the leading mixed commutator comparison in the cited sections. In particular this holds at triality with $q=2$, since the gallery and transporter arguments there require only $H'=H$, the two step sizes and the cell products, and here there is no exponent to check on the smaller parameter. The joint field image is cyclic.

All pairs of positive scalars are realized by $T_0$. In $G_2$ the Cartan matrix has determinant one. In triality the map is
$$
        (s,t)\longmapsto (s^2/N(t),\,t^2/s),\qquad
         (s,t)\in\mathbf F_q^\times\times\mathbf F_{q^3}^\times .
$$
Here $N$ is the norm. Its kernel satisfies $t^2=s$, so $t\in\mathbf F_q$ by the odd degree, and $t^4=t^3$ gives $t=s=1$. Equal orders give surjectivity. An automorphism in the exponent kernel can thus be corrected by an inner member to centralize both positive groups.

We record why the correction suffices, also for use below. An ordered-pair stabilizer preserving labels fixes the standard apartment pointwise by the unique galleries of prescribed types to the opposite chamber. It preserves each positive and negative step group by the stabilizer and transporter descriptions of Crossing §1. On the panel of one step the positive group is regular on all chambers other than the base one, and the negative group acts faithfully there, being its conjugate by the step representative. More precisely, the negative group acts faithfully on the **whole panel**, with its fixed chamber the other standard chamber. Thus centralizing the positive group and fixing those two chambers makes the automorphism fix that panel pointwise and centralize the negative group too. The signed groups generate $F$ by the argument there. Consequently the type-preserving outer subgroup embeds in the cyclic field group. This proves the odd-prime assertion for the ordinary rows.

For the derived half $F_4$ at $q=2$, [Polygon §§1–3](../../HighRank/outer/Polygon.md) gives the automorphism group equal to the full fixed chamber group with index at most eight over $F$ and quotient an image of the positive 2-group. Hence the index is a 2-power. For the odd half $G_2$ row one can use only the positive groups in the proof of [OddRee §2](../../HighRank/outer/OddRee.md). Here are details avoiding an assertion about the index of $H'$ in $H$. In the rank-one action $H'$ contains $U_0$ and $T_0^2$ and is transitive, by FixedCells §4. Its chamber action modulo center and that of $F$ are identical. The first factor $U_0/U_0'$ has order $q$, with $T_0$ acting by the exponent $2-3\theta$ prime to $q-1$, where $q=3\theta^2$. The verification $U_0'=U_2$ on the three layers in OddRee §2 uses the two commutators at $s+l,2s+l$ and irreducibility for the **squares**, already sufficient by FixedCells §§3–5. The ordered-pair stabilizer maps onto the outer group by regularity on opposite chambers. The image of the inner pair stabilizer on $U_0/U_0'$ contains all squares and hence generates the field. The resulting semilinear image has cyclic field part and scalar quotient of order at most two modulo the inner torus.

For precision, the kernel in this last action is trivial. It centralizes the inner pair torus by faithfulness of the latter on the first layer. As in OddRee §2 its displacements into the second and then third layers are torus-equivariant additive maps from the first. The three types are distinct even **on squares**. To see this write $\theta=3^a$, $a\ge1$, $q=3^{2a+1}$. On a generator of the square torus the exponents, measured relative to a primitive field element, are
$$
              q+3-6\theta,\qquad 6\theta-2,\qquad 2
                           \pmod {q-1}.
$$
These come from doubling the three exponents of FixedCells (5). Multiplying by three modulo $q-1$ rotates the $2a+1$ ternary digits. The first number has two ones and $a-1$ twos, the second has two ones and $a$ twos, and the third has no ones. Thus no two are conjugate by field powers. An isomorphism of two layers would transport the scalar algebras, forcing precisely such a conjugacy. Both displacements vanish. An automorphism centralizing $U_0$ and fixing the ordered pair fixes all chambers by regularity, hence is identity. This proves the odd-prime assertion for this row.

Lastly suppose the half double-edge or half $F_4$ row has $q=2^{2a+1}>2$. Here $H=H'$ since $T_0$ is odd, by FixedCells §4. As in [Crossing §§1,4](../../HighRank/outer/Crossing.md) the ordered-pair stabilizer in $\operatorname{Aut}(F)$ preserves the step labels and the step groups. On an adjacent pair the step group $X$ of order $q^2$ has $X'$ of order $q$, the last additive layer. Indeed the leading commutator $u v^{2\theta}-v u^{2\theta}$ is nonzero for some $u,v$, and the layer is irreducible under the torus. Thus $X'=\Phi(X)$ by the elementary quotient. On each first parameter, including that of the additive outside group in half $F_4$, the pair stabilizer acts by a scalar times a field power.

For half $F_4$ the two field powers agree. In the numbering of RootMatrices, let the outside torus be
$$
                     T_A=\{h_3(t) h_0(t^{2\theta})\}.
$$
It equals $[T_0,n_A]$ where $n_A$ represents the outside step. Indeed the two reflections at $3,0$ only change those torus coordinates and invert $T_A$, of odd order. This subgroup is therefore preserved by the pair stabilizer, which preserves $n_A T_0$. We identify $T_0$ with its image since an element central in $H$ lies in this torus and must have trivial values on both linked pairs of simple coordinates. The Cartan determinant one forces identity. Now $T_A$ has multipliers $t^2,t^{-1}$ on the first parameters of the outside and inside steps respectively, by the Cartan rows at 3 and 2. Both characters are bijections onto the scalars. The field powers on both groups therefore give the same action on the parameter $t$ of this torus. This proves agreement.

In half $F_4$ the joint first-parameter scalars are all obtained from $T_0$. Indeed the two first parameters detect the two linked parameters as well, so have trivial common kernel, and $|T_0|=(q-1)^2$. In the double-edge case the first parameter has full scalar image by FixedCells (5). Correcting the common field kernel by this torus, we get an automorphism acting trivially on the positive Frattini quotients. The kernel on these quotients is a 2-group, since its action on the positive groups is faithful by the panel calculation above. To recall the elementary bound, automorphisms of a finite 2-group acting trivially on its Frattini quotient act freely on the tuples lifting any fixed basis, since each lift generates. The number of tuples is a 2-power. Thus in the outer group the cyclic field map has 2-group kernel, as required.

## 2. Split tori in cross characteristic

Let $p\ge5$ differ from the characteristic. Work over a finite common extension $k$ as in FixedCells §1, adjoining also the $p$-th roots of unity. Write $L_*$ for the split matrix group, $T_*$ for its split torus, and $W_*$ for its absolute Weyl group. In these rows
$$
                  p\nmid |W_*|.
$$
Indeed the rank-two choices are dihedral of order eight or twelve, and the $D_4$ group consists of even signed permutations on four coordinates. For $F_4$ the signed permutations lie in $W_*$ and the half-sign reflection carries a coordinate vector to a half-sign vector. Thus the orbit of a coordinate vector is all 24 short roots. Its stabilizer acts as signed permutations on the three other coordinates since the only perpendicular short roots are their six signs. This proves the asserted prime bound.

By [RootMatrices §5](../../HighRank/outer/RootMatrices.md) the index of the split triangular group in $L_*$ is
$$
                    \sum_{w\in W_*}|k|^{\ell(w)}
                        \equiv |W_*|\pmod p .
$$
Consequently $T_*$ contains a Sylow $p$-subgroup of $L_*$. This proves abelianness for the fixed group $H$, its subgroups and their quotients at the level of Sylow $p$-subgroups. The rank of such an abelian Sylow subgroup cannot increase under passage to a section, by the kernel and cokernel comparison for the $p$-power map. The rank-two absolute rows of (1) are therefore settled.

For the two absolute rank-four rows we give a joint torus argument. Suppose $E_0\le H$ is elementary of rank at least three and $g E_0 g^{-1}\le T_*$, with $g\in L_*$. The latter group $E_1$ consists of $p$-torsion and
$$
             \psi(t)=h t h^{-1}\quad(t\in E_1),\qquad
             h=\psi(g)g^{-1}.
$$
A single Weyl group element $w$ induces this conjugation on $E_1$. Write $h=u n_w b$ in the unique cell form of RootMatrices (3). In $\psi(t)h=ht$, uniqueness forces
$$
                  n_w^{-1}\psi(t)n_w\, b=b t .
$$
Indeed the left positive factor on the left side is $\psi(t)u\psi(t)^{-1}$ in the same inversion subgroup. Comparing triangular diagonals proves the assertion. Thus $w^{-1}\psi$ fixes $E_1$ pointwise on the four-dimensional $p$-torsion of $T_*$, identified with the coroot lattice modulo $p$ by the independent torus coordinates.

In triality this operator is $q w^{-1}\sigma$ with $\sigma$ the three-cycle of exterior nodes. The coroot Gram matrix, of determinant four, remains nonsingular. A three-space cannot be totally isotropic since its perpendicular has dimension one, so the similitude multiplier $q^2$ is one modulo $p$. Then $w^{-1}\sigma$ has an eigenspace of dimension at least three at $q^{-1}=\pm1$. The generated finite reflection and diagram group has order prime to $p$. Thus the element is semisimple and its remaining eigenvalue is also $\pm1$ by its determinant. Its square acts as identity modulo $p$, hence over the integers. For this last step an integer matrix of finite order $d$ prime to $p$ congruent to $I$ modulo $p^j$, $j\ge1$, is congruent to $I$ modulo $p^{j+1}$ by expanding the $d$-th power. Iterate up to a modulus larger than all entry differences.

But $\sigma$ normalizes $W_*$ and gives an element of order three modulo $W_*$. To see nonmembership, take central root $e_2-e_3$ and outer roots $e_1-e_2,e_3-e_4,e_3+e_4$. A signed permutation fixing the central root has permutation part preserving $\{2,3\}$, and the two outer roots with equal support must go to another such pair. A three-cycle cannot do this. This contradicts the square just found.

In the half $F_4$ case, $\psi$ acts by the reversal of coroot coordinates times the exponents of FixedCells §1. It is a similitude of multiplier $q=2\theta^2$. Indeed take the coroot Gram matrix on $(a_0,a_1,2a_2,2a_3)$ using the lengths of RootMatrices. The long-node coroots have squared length two and map to $\theta$ times short-node coroots of squared length four. Short-node coroots go to $2\theta$ times long-node coroots. The adjacent products $-1,-2,-2$ scale by that same multiplier after reversal. The determinant is a power of two, so the fixed three-space again forces $q\equiv1\bmod p$.

At this congruence already the fixed torus $T_0$ contains a Sylow $p$-subgroup of $H$. Indeed $U_0$ is a 2-group and the index of $U_0T_0$ is the sum of the 16 relative cell sizes by FixedCells §§2,6. Each is a product of $q$ and $q^2$ and hence is one modulo $p$. Since $T_0$ has two cyclic coordinates we obtain a contradiction. This completes the cross-characteristic assertion, including the smaller derived row by passing to a section.

## 3. Application when $p$ differs from the characteristic

Resume [Constrained §§1–4](Constrained.md) with $p\ge5$. Suppose the socle $F$ of $W=M/O_{p'}(M)$ has one of the indices (1). We have a subgroup $T$ of $W$ with plane $A=T'$, and with $C_T(A)$ of index $p$ containing an elementary triple $E$. There is an element of order $p$ outside $C_T(A)$, in the extraspecial group of Constrained §1.

By §1 above $T/(T\cap F)$ is cyclic. If $p$ differs from the characteristic, $T\cap F$ is abelian by §2. Thus
$$
                  A\le T\cap F\le C_T(A).
$$
In the cyclic quotient an order-$p$ element outside the unique maximal subgroup generates, so $T\cap F=C_T(A)$. The triple $E$ lies in $F$, contrary to §2.

## 4. Application in defining characteristic

If $p\ge5$ is the defining characteristic, only $G_2,{}^3D_4$ are at issue. Triality already contains an elementary subgroup of order $q^4$. Use the exterior step group of order $q^3$ and the highest-root group of order $q$ with root $2b+d$ of §1. These commute, since no sum with an exterior simple is a root, as seen by the pairings and squared lengths. They are independent by collection and inject projectively by the positive group assertion of FixedCells §4. This contradicts the rank of $W$.

In $G_2$ with $s,l$ short and long the directions $l,s+l,3s+2l$ commute pairwise by the six-root list. This forces $q=p$ by rank. The dihedral cells and torus of FixedCells give
$$
      |F|=p^6(p^2-1)(p^6-1),\qquad
      |F|_2=((p^2-1)_2)^2<p^4 ,
$$
since the chamber index is $(1+p)(1+p+\cdots+p^5)$, the two torus factors have order $p-1$, the center is trivial by the determinant-one Cartan matrix and $p^4+p^2+1$ is odd.

Write $V=RL/L$ in $W$, $V_1=V\cap F$. The group $T'$ centralizes $V_1$. Otherwise it acts nontrivially on $V_1/\Phi(V_1)$ by the Frattini kernel argument of §1, so this binary module has a nonabelian irreducible image of $T$ after extending scalars. Such a constituent has dimension at least $p$ by the weight argument of [Commutator §1](Commutator.md). Moreover its inequivalent Frobenius conjugates number at least $d=\operatorname{ord}_p(2)$. Indeed a preimage of an element central of order $p$ in the constituent image acts there by a primitive $p$-th root scalar. On the conjugates this scalar goes to its successive squares, and the original binary module contains all conjugates. These arguments use a splitting field with all $|T|$-th roots of unity, sufficient by the induction in [Classical §6](Classical.md). Thus $|V_1|\ge2^{pd}\ge(p+1)^p>p^4$, a contradiction.

Now $Z=\Omega_1Z(T)\le T'\cap F$ by Constrained §§1,4. Hence $[V,Z]\le V_1$ is fixed by $Z$, proving $[V,Z]=1$ by iteration through the order $p$. The first part of [Constrained §2](Constrained.md) gives $T\in\operatorname{Syl}_p(W)$ already from this centralization. Explicitly the nonidentity subgroup $[R,Z]=[Q,Z]$ is normalized by $X$ and $N_M(T)$, using $[L,Z]\le Q$, $[K,Z]\le R$ there. Its full normalizer is a triple escape, so the maximization of $|X|_p$ and normalizer growth in $M$ prove the Sylow assertion.

In particular $|T\cap F|=p^6$. But $T$ has a cyclic subgroup $Z(D)$ of index $p^3$ by Constrained §1, so $T\cap F$ contains a cyclic subgroup of order at least $p^3$. Every $p$-element of the 14-dimensional array in characteristic $p$ is unipotent of order at most $p^2$, since $p^2>14$. This final contradiction proves assertion 3.

## 5. Scope

The field in §2 is obtained by the explicit bound in [IntegralSaturation](../../HighRank/outer/IntegralSaturation.md) and adjoining the roots of a polynomial of degree $p$. The matrix exponents and the iteration from a congruence to an integer equality are bounded by the finite Weyl parameters or the supplied field and table sizes. The chamber and layer calculations in §1 are on the displayed finite tables, or on extensions bounded in FixedCells §7. The representation test in §4 may use degree at most $|T|^{|T|}$ over the prime field for adjoining the necessary roots, and all other constructions use subgroups or transports of the supplied tables. These are primitive recursive operations for $I\Sigma_1$. The only catalogue answer consumed in the application is for the simple socle of the quotient of the proper 2-local $M$.

Combining this result with [LargeExceptional](LargeExceptional.md), [Classical](Classical.md), [Sporadic](Sporadic.md) and [Constrained](Constrained.md) excludes the constrained maximizing triple escape at every selected $p\ge5$. This conclusion concerns the maximizing choice of $X$ specified there.
