# Complementary components in odd classical dimension

## 1. The result

Write $T(V)$ for the special linear, special unitary, symplectic or derived orthogonal group on a natural space $V$ of dimension $n$ over an odd parameter $q=p^f$. The unitary matrix field has order $q^2$. Put $S(V)=T(V)/Z(T(V))$. Write $H_i=C_G(i)$, $U_i=O_{2'}(H_i)$, $\pi_i:H_i\to X_i=H_i/U_i$ for involutions $i$ of a finite nonabelian simple group $G$.

**Theorem.** Suppose $M_t$ is a normal quasisimple subgroup of $X_t$ at one involution $t$, with
$$
          M_t/Z(M_t)=S(V),\qquad r_2(C_{X_t}(M_t))=1.         \tag{1}
$$
Use either of the following ranges.

* For $4\mid\ell$, $\ell\ge4096$, take $n\ge256\ell+24$. Every nonabelian simple section of a proper subgroup is alternating, has an indexed Lie witness or has order at most $2^{\ell/8}$. The fixed-factor test of [NaturalSections §5](../lifting/NaturalSections.md) suffices on the residual rows instead.
* For an integer $B\ge8!$ put $Q=2+(512!)^2+512^{1024}+B!$. Take $n\ge160$, $q\ge Q^8$. Every nonabelian simple section of a proper subgroup is alternating, has an indexed Lie witness or has order at most $B$. One can instead require on the residual rows the corresponding tests of [LongField §2](../lifting/LongField.md).

Assume further that for each sign $r$ of support sixteen at $t$, as in §2, the simple quotient of **every component of $X_r$** has order at most $|S(V)|$. For instance this holds if $|S(V)|$ is maximal among the simple quotient orders at all involutions of $G$.

Then for a space $D$ of the same kind over the same parameter, of positive dimension $c\le16$,
$$
                         G\cong S(V\oplus D).                  \tag{2}
$$
The sum is perpendicular for a form and $D$ is nondegenerate there. Under the isomorphism $t$ acts as the sign on $D$. One has $c\le2$ for all four families, and $c=2$ in symplectic type. In every case the displayed projective sign necessarily belongs to $S(V\oplus D)$.

This argument uses [ClassicalPairs](ClassicalPairs.md), [ClassicalAssembly](ClassicalAssembly.md) and [ClassicalRecognition](ClassicalRecognition.md). It gives an alternative to the preliminary small-support reduction of [TypeAFusion](TypeAFusion.md) through [TypeAJoin](TypeAJoin.md) in the two ranges above. All dimensions used in a transport of large natural blocks will be at least $n/2-16$ and all field parameters used there at least $\sqrt q$. Thus NaturalSections or LongField §2 supplies the natural identifications. At $t$ and subsequently whenever an odd classical component in the same parameter has dimension at least $n-16$, [ClassicalLift §1](../lifting/ClassicalLift.md) or LongField §1 gives its actual quasisimple lift centralizing the odd kernel. In these threshold assertions the initial component at $t$ may have center.

## 2. Specifying signs without a multiplier table

The terminal derived subgroup $K$ over $M_t$ in $H_t$ is normal quasisimple, centralizes $U_t$, and maps onto $M_t$ with central odd kernel. An involution of $M_t$ therefore has a unique involution lift through $U_t$, since it has a lift in $K$ and the odd kernel accounts for every conjugacy correction. The image of $t$ in the centralizer in (1) is its unique involution since it is central there.

A block is given with a complement, always perpendicular for a form. An inclusion of blocks respects both parts, so the smaller complement contains the larger complement. We call blocks disjoint when each lies in the other's complement. Write $V_R$ for the specified complement of $R$ in $V$. A formed block used for a small sign will be hyperbolic. In linear type just take ordinary coordinates. Denote by $K_P$ the terminal derived preimage in $K$ of the special matrix group on a block $P$ of dimension at least eight, acting trivially on the complement. These are perfect central extensions of the indicated special images. Indeed the special groups are perfect and simple modulo scalars by [TypeAFactors §2](TypeAFactors.md). Under a perfect central extension, preimages of central elements are central by displacement on the perfect group. A perfect subgroup covering any prescribed perfect subgroup is its terminal derived preimage, since the rest of the preimage is central. This also gives transitivity under restriction to nested blocks and commutation for disjoint blocks. The notation will apply to other quasisimple covers with a specified projective quotient.

On a hyperbolic four-space take the copy of $\operatorname{SL}_2(q)$ acting on the two positive vectors and by inverse transpose on their partners. For unitary spaces use the ground field on these vectors. In orthogonal type this subgroup lies in the derived isometry group by embedding in the corresponding perfect special three-dimensional group on three positive positions, adjoining a spare hyperbolic pair. On an ordinary linear four-space use two disjoint special coordinate pairs. These two-dimensional groups are faithful on passage to the ambient projective quotient since the complements are nonzero. Generate in $M_t$ by the unique $p$-elements over their $p$-elements. We obtain isomorphic copies by [FourAxes §1](FourAxes.md), whose transfer proof includes $q=3$. For disjoint four-spaces the lifted groups commute by uniqueness of the $p$-lifts. Their central involutions are commutators of quaternion pairs. On each four-space we have thereby constructed a specific involution over its sign.

Use the products on two or four disjoint four-spaces for signs of support eight or sixteen. Use their unique involution lifts in $K$. A sign belongs to every $K_P$ on a containing block of dimension at least eight. For example its matrix lies in the special group there and it is the 2-part of a product of commutators in the perfect lift. The arguments of the commutators may be lifted into $K_P$ and central discrepancies disappear. Here and below the 2-part of an element means the factor of 2-power order in its cyclic group, with the remaining factor odd.

In this proof a support-sixteen sign means **any** element obtained by this prescription on an adapted basis. It is unnecessary to identify all such lifts on a fixed sixteen-space with one another. They form one $K$-conjugacy class. Indeed on the sixteen-space send one prescribed ordered basis to the other, and extend on the complement by a basis change or an isometry. Adjust determinant on the complement in the linear and unitary cases and correct both determinant and spinor sign there in the orthogonal case, by the reflections in [FixedGeneration §3](FixedGeneration.md). The same statements hold at support eight. The class is preserved by $H_t$ by the natural semilinear descriptions, including linear duality. In a formed space a similitude on the ordered hyperbolic basis can be corrected by rescaling all partners by the inverse multiplier without changing the rank-one subgroups. The field change preserves the ground field. Carrying quaternion commutators to these new subgroups gives the prescribed lifts. When a decomposition is dualized in linear type use its dual basis.

These prescriptions also apply in a quasisimple cover $A$ with a possibly larger odd center. Divide first by the odd part of the center, and then take unique involution lifts. An isomorphism comparison of projective simple coordinates that is semilinear or dual carries the prescribed signs in ordinary subblocks by the same calculation: lift the quaternion arguments into a common perfect group mapping to the two images. Their differences from the prescribed representatives on each side are central, so the commutators are exact. Taking a 2-part commutes with both projections. This rule compares a sign in a proper subblock of an ordinary large special block, with no permission to change it by a scalar on the large block.

## 3. A dimension bound

Put $b=n-16$. Suppose $C_S(\alpha)$ has a composition factor isomorphic to $S(V_R)$ for a hyperbolic or linear sixteen-block $R$, where $S$ is a simple component quotient as in §1, $|\alpha|\le2$ and $|S|\le|S(V)|$. Then $S=S(W)$ of the same matrix family and parameter, and the action on $W$ is the identity or a split sign on a complement of $V_R$ with
$$
                        b\le\dim W\le n .                      \tag{3}
$$
For a formed space this complement is nondegenerate. In the orthogonal case this assertion specifies the actual type of the large fixed block, leaving the complement's form to be determined.

Indeed the natural tests in §1 give the fixed block of exactly the stated type and the fixed-group table in [TypeAFactors §3](TypeAFactors.md). For a natural space of dimension $h$ over parameter $k$ the orders in that paper give, in the present large dimensions,
$$
 \begin{array}{c|cc}
       &\text{lower bound}&\text{upper bound}\\ \hline
 A,{}^2 A & k^{h^2-1}/(2h)& k^{h^2}\\
 \text{symplectic or orthogonal}
          & k^{h(h-1)/2}/16 & 4 k^{h(h+1)/2}.
 \end{array}                                                 \tag{4}
$$
For the second row one can use exponent $h(h+1)/2$ on both sides for the symplectic group, and $h(h-1)/2$ on both sides for the orthogonal group. To check the constant, write the ordinary order as the corresponding power times the product of factors $1\pm k^{-j}$. These are between $1/2$ and $2$ in the large dimensions by the geometric series, before the determinant, spinor and scalar divisors of product at most eight.

For a source of type A, every occurrence outside an ordinary eigenspace or identity is in a linear group over $q^2$ of dimension $b$, in type A over $\sqrt q$ of dimension $2b$, or in a formed symplectic or orthogonal group over $q$ of dimension $2b$. The order is at least $q^{2b^2-b-2}/(16b)$. For a symplectic or orthogonal source the other possibilities are a linear or unitary host of dimension $b$ at $q$, a formed host at $q^2$ of dimension $b$, or a formed host at $\sqrt q$ of dimension $2b$. These give at least $q^{b(b-1)-2}/(16b)$. Both lower bounds exceed the corresponding upper bound in (4) at $n=b+16$, since $b\ge144$ and $q\ge3$. For example the exponent gaps exceed $2b$ already at $144$ and increase faster than $2b$. The only possible split nondegenerate row for a formed source retains the family of its form. Within that family (4) with the sharpened exponents shows that an additional dimension beyond $n$ is too large, even allowing different orthogonal signs. This proves (3).

## 4. The two possibilities at a sign

Fix a support-sixteen sign $r$ on $R$ at $t$. Put $F=H_r\cap H_t$. The two maps
$$
                     F\to C_{X_t}(r),\qquad F\to C_{X_r}(t)   \tag{5}
$$
are onto with odd kernel by Sylow conjugacy. The subgroup $K_{V_R}$ lies in $F$ by central displacement on this perfect group. It is normal there since the two blocks of $r$ have different dimensions. Its image in $C_{X_r}(t)$ is a component and is the terminal derived preimage of its image modulo the odd core there, since that core centralizes a component and is solvable.

By NaturalSections §3, with LongField §2 in the second range, the component is on one orbit of $t$ on the components of $X_r$. An interchanged pair has simple quotient $S(V_R)$ on each member. On a single supporting component §3 gives the space $W$ and ordinary $b$-block, the action of $t$ having complementary support $c\le16$, possibly zero at this stage. The orbit is the only one of its simple label. Indeed at $t$ the nonabelian composition factors of (5) come from the two special blocks, the outer quotient being solvable, except for factors of subgroups of $C_{X_t}(M_t)$. No section of this last group contains both a four and a quaternion group of order eight. Its Sylow 2-subgroups are cyclic or generalized quaternion by [II.1](../../Embedding/01-reduction.tex), and their sections are cyclic, dihedral or generalized quaternion. Yet a further orbit of the same label would supply another fixed special block of dimension at least $b/2$ and parameter at least $\sqrt q$, with both these subgroups. Use the positive and inverse partner operations on four hyperbolic pairs with spare coordinates, or ordinary coordinates for a linear block. Its order also exceeds the order of the sixteen-block quotient by (4), even at $b=144$. Such a block contributes an independent factor since the fixed blocks on different orbits are components with commuting images and central intersections. This proves uniqueness.

The supporting components lift through $U_r$ by §1. In the single case write $L_r$ for the lift. It is quasisimple and normal in $H_r$. With a choice of identification of the large block of $W$ with $V_R$ we have
$$
                             (L_r)_{V_R}=K_{V_R}.             \tag{6}
$$
In the paired case denote the lifts by $L_r^\pm$ with unordered labels. They commute, $t$ interchanges them, $H_r$ preserves the pair, and
$$
                      K_{V_R}=\{xx^t:x\in L_r^+\}.            \tag{7}
$$
Here all equalities are of actual subgroups. Indeed the groups on the left of (6) or the right of (7) are perfect lifts of the specified component in $C_{X_r}(t)$. In (6) the involution $t$ fixes this perfect lift by central displacement since $U_r$ centralizes $L_r$. In (7) the diagonal is perfect and fixed since the two components commute. Each lift centralizes the kernel of the second map of (5). It is therefore the terminal derived preimage under that map by odd-order solvability, and equals $K_{V_R}$ by perfectness and centrality of its kernel.

Choose the coordinate identifications in (6)–(7) to agree on the projective simple quotient of the common group, using the semilinear or linear dual comparison of NaturalSections §2. In (6) choose an extra space $D$ at one sign using the actual complement of the $b$-block. Transport the form as well, allowing one scalar multiplier and the field change of the identification on the $b$-block, so that the whole space becomes $V_R\oplus D$. This is possible by pulling back the form on the complement by the same field change and dividing by the common multiplier. No independently prescribed discriminant on $D$ is required. Use $K$-conjugacy to transport this choice to every sign. The case, the extra space in the single case, and the component labels are constant over the class. The subblock restrictions of (6)–(7) now agree by perfectness, and disjoint support-sixteen signs are transported by §2. In particular in (7) a sign $s$ disjoint from $r$ has the form $zz^t$ with $z$ an actual supported involution in $L_r^+$. Indeed the quaternion commutators can be computed in the diagonal by taking their arguments as $xx^t$. Their products are the matched signs by §2.

## 5. A sign common to two conjugate involutions

We exclude $c=0$ in (6). By [III.1](../../RankTwo/01-isolation.tex) there exists $x\in H_t\cap t^G$ different from $t$. Its action on $S(V)$ is nontrivial, since the kernel on this quotient is the group in (1) by perfectness and the four $\langle t,x\rangle$ survives the odd kernel. Transport $K$ to $K_x$ by conjugation. In this paragraph the subscript $x$ denotes the endpoint, as opposed to a vector block.

In $H_x\cap H_t$ choose the actual perfect lift $B$ in $K$ on a largest natural fixed block for $x$ on $S(V)$, as in TypeAFactors §3. Its dimension $d$ is at least $n/2$ and its parameter at least $\sqrt q$. It is a component of the intersection. In fact it is a component of $C_K(x)$, by the fixed table, displacement, and lifting the perfect special group through a central kernel. This latter group $C_K(x)$ is normal in the intersection. At $x$ the image of $B$ acts by inner automorphisms on $M_x$ since the outer image is solvable. Its action is nontrivial by the four and quaternion test of §4, since this simple label cannot be a section of the kernel there. It centralizes the action of $t$. Its image on the simple coordinate is subnormal in the fixed group there, using the map to $C_{X_x}(t)$ in the analogue of (5). More explicitly the full image on the simple coordinate lies between the inner action of the derived fixed group and its automorphism normalizer. Intersect a subnormal chain with the inner fixed group. The image of $C_{M_x}(t)$ contains the derived fixed group by central displacement. A perfect subnormal subgroup over a single simple label therefore projects onto exactly one special block by the commuting-block argument of NaturalSections §3.

In fact $B$ is the actual lift in $K_x$ on that block. Its image in $X_x$ lies in $M_x$ since it lies in $M_x C_{X_x}(M_x)$ and the projection modulo $M_x$ would otherwise have its simple label as a section of the rank-one kernel. Thus $B\le K_x U_x$ and perfectness puts it in $K_x$ since the quotient is odd. Its image on the projective space is the indicated special subgroup, and perfectness gives equality with the terminal derived lift. These arguments allow a choice between two blocks of equal dimension.

The common block has exactly the same natural type, dimension and field parameter at both ends by NaturalSections §§1–2 or LongField §2. In particular its embedding doubles dimensions at both ends or at neither. To check this assertion, for a linear or unitary host the doubled row has field parameter $q^2$ and dimension $n/2$. For a symplectic or orthogonal host the doubled rows are linear or unitary in half dimension at $q$, or of the host form family in half dimension at $q^2$. The other rows in each case have a different family or parameter. Write $e=2$ or $1$ for the respective dimension factor.

Choose two disjoint summands of dimension $8/e$ in the common block, hyperbolic for every form. Their ambient eight-spaces are hyperbolic if the ambient space has a form. This follows by keeping a totally isotropic half-space in scalar extension or restriction, or taking the two dual subspaces in a paired representation. In scalar restriction of a Hermitian form to a bilinear form use the trace description of NaturalSections §4. For the linear source in a doubled dual representation use the subspace and its dual. Let $z$ be the ordinary sign on the first summand inside the block, lifted to $B$ by the product of quaternion commutators specified below. The sign lies in the special group by the paired operations of §2, since $8/e$ is divisible by four. Choose $g\in B$ acting by an exchange from the first summand to the second. One may correct determinants and spinor signs on spare coordinates.

The displacement
$$
                               r=z^{-1}z^g                    \tag{8}
$$
is a prescribed support-sixteen sign at both ends. To check this with possible central ambiguity, on either ambient projective quotient the operation of $z$ is exactly the first eight-space sign. A map from $B$ to the projective group of the common block could a priori allow scalars on that block. Compute $z$ as the specified product of quaternion commutators on the block, lifting their arguments to $B$. By semilinear comparison such discrepancies on the block disappear in the commutators, giving the exact ordinary matrix sign in each ambient quotient. In $K$ the resulting $z$ may still differ by an arbitrary central element from the prescribed support-eight lift. This difference cancels in (8), since $g\in K$. The same applies in $K_x$. Two disjoint such support-eight lifts commute and their product is one of the prescribed support-sixteen signs. This proves the assertion in the actual groups without choosing a preferred lift of an orthogonal involution.

Thus $t\sim_{H_r}x$, by moving $t$ to $x$ and correcting the sign by the $K_x$-conjugacy of §2. In the single case $c=0$ would make $t$ centralize $L_r=K_{V_R}$, and hence $x$ centralize it too. This is impossible. In a split case the removed coordinates were inside the larger fixed block and both eigenspaces still occur on $V_R$. In a doubled case the quadratic algebra or paired action remains on that complement. In the field and polarity cases the field change or the dual action restricts with the same type. Each gives a nontrivial projective automorphism on the complementary simple group by the natural automorphism descriptions in the indicated dimensions. This excludes $c=0$.

## 6. Finite scope

All signs use finitely many prescribed matrix operations in at most two natural representations at a time. The large natural spaces in (5) are supplied by the proper-section tests. The choice of $D$ is a pullback on at most sixteen dimensions and can be made by basis and scalar searches in the given fields. Conjugating, taking terminal derived subgroups, and the lifting and subnormal chain tests are finite operations as in [I.1](../../OddOrder/01-arithmetic.tex). In particular (8) uses no induction on projective covers or choice of a universal central extension.
