# Soluble linear images, projective classes and affine transporters

Independent mathematical application check, 19 December 2026. This note concerns P1 of the [graph inventory](../INVENTORY.md). The problem is to find all elements of a permutation group $H\le S_s$ taking one vector to another under the given affine action on $V=\mathbb F_p^d$. The prime satisfies $p\le s$ and the **linear image** $G$ is soluble. In particular the kernel of the action on vectors may be nonsoluble. The answer in a left action is empty or $xH_v$ with a representative and generators for the stabilizer of the source $v$.

I found no unresolved step in this application. In addition, the [supplementary proof](AffineAudit.tex) gives an elementary improvement of the estimates for the same algorithm. The index needed to split into $b$ summands is at most $b^8$ and the number of affine calls, including the root, is at most $2d^9-1$ for $d>0$. This estimate counts recursive calls, each of which can include other polynomial work.

## AA1. Versions and dependencies

SHA-256 identifies the texts inspected. The supplemental corollary can follow Proposition pr:affine without replacing its proof. The estimates below also check the original larger bounds.

| File | Location | SHA-256 |
| --- | --- | --- |
| [Assembled theorem](../graph.tex) | Statement, arithmetic framework and closing argument | 583bf1e66dc6c146327f86c89b22aa12d9fc17bf698b1eb1dd06453cd0cffd81 |
| [Primitives](../Sections/Primitives.tex) | 120–145 and 147–517 | f299e686643665b22c3d84d3d41104aa72fb3b05dfb9a816369614320e1ffb59 |
| [G3](../Sections/G3.tex) | 176–205 and 397–606 | 753f317aed7017c3631727892a1e9beadf2f9cc3935e5041d45e412653d459d2 |
| [G4](../Sections/G4.tex) | 337–362 | 6a79b938d5104197d29a1f6f77b842f7105f27cd6ad3d1fd1df915769b8dab7d |
| [G5](../Sections/G5.tex) | 11–95 and 301–365 | 28fdbe010ae8d5682525eab04a382275f28cfaf765be7784cefd9a5446fd7c63 |
| [Additional corollary](AffineAudit.tex) | Complete proof, supplied with this note | d52554b330f2c050b63a88e008110a22413283cac9e01c98730666cb699630ce |

Earlier checks include [Review 5](Review5.md) §§R5.4–R5.8, [Review 3](Review3.md) §3 and the displacement calculations in [G3 notes](G3.md). This note adds the tighter order and cost proof, a second scalar-kernel algorithm and explicit tests for a perfect subgroup acting trivially and a moving decomposition.

I used the following source definitions at revision e8619b6f6d1ec3be87b79aa1de09359e856e51aa to check the application of the mathematical algorithms. There is no premise about acceptance by a checker.

* [Assembly/FinalContracts 37–42](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Assembly/FinalContracts.lean#L37-L42) includes the vector stabilizer. [Cited/AlgoLinear 117–159](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Cited/AlgoLinear.lean#L117-L159) specifies the range hypothesis, the input images and the output in the permutation cover. Taking translations zero and the same vector twice recovers exactly this task, after generator compression.
* [Impl/LinAffineCallerSpec 28–105](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinAffineCallerSpec.lean#L28-L105) requires positive cyclic moduli, the cocycle identity and soluble linear range with all prime divisors at most $\max(s,2)$. When $s<2$ or the generating list is empty the acting group is trivial. Compare the input vectors in these cases.
* [Impl/TermGlue 244–267](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermGlue.lean#L244-L267) gives the hypotheses on the profile stabilizer and transporter. [Impl/TermGlueLabPCall 11–50](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermGlueLabPCall.lean#L11-L50) specifies the quotient criterion in the label calculation. The two applications are checked separately below.

## AA2. Computing in a soluble image

A subgroup represented on the $s$ letters is always kept by permutations, with their linear or affine images alongside them. A word representing a new permutation can be evaluated on those images as the straight-line instructions are produced. If a recursive child returns a permutation whose matrices in the parent coordinates are needed, sift it in the **parent** generators and evaluate the resulting program there. This uses G5 39–78. It avoids carrying a chain of expanded words through calls.

Normal closure and passage to the derived subgroup commute with a surjective homomorphism. The images of the conjugates generate the first image, and all commutators lift for the second. For the step of Primitives 297–307, take any subgroup on the letters mapping onto $C_0$. Test whether the matrices of generators of each successive derived group belong to $S=G\cap L^\times$. This is a span test in the known field algebra $L$. As long as the answer is negative the soluble image at that step is nontrivial and strictly decreases at the next step. Thus at most $s^2$ derived steps suffice. The last negative image modulo $S$ is abelian, nontrivial and normal in $G/S$. Taking its $r$-primary part and its last nonzero subgroup of $r$-power multiples gives an elementary abelian group $U$. These operations are characteristic. One can take the largest prime-to-$r$ divisor of $s!$ as the exponent killing the other components. Testing the resulting generators modulo the scalars suffices.

Here is an adverse test for replacing the image by its presenting group. Take the disjoint action of $A_5$ and the order-ten group of maps $x\mapsto\pm x+t$ on two sets of five letters. Use just the second action on $\mathbb F_5$. The first factor is perfect. Indeed the commutator of $(12)(45)$ and $(23)(45)$ is a three-cycle, and relabelling gives every three-cycle. These generate the alternating group by pairing transpositions. In particular the derived series in the permutation group never reaches the identity. The transporter from $1$ to $3$ contains translation by two, and the source stabilizer is the product of the first factor with the reflection group generated by $x\mapsto2-x$. Dropping the kernel of the translation map would lose the entire first factor.

## AA3. The projective computation

At an abelian normal subgroup $A\le G$ the span algebra is commutative. If its nilpotent ideal $J$ is nonzero, $JV\ne0$ by faithful matrix representation and $JV\ne V$ by nilpotence. If the algebra is a product of fields, the elements fixed under $p$-th power form a product of copies of $\mathbb F_p$, with all primitive idempotents among them. Splitting successively for a basis of this fixed space separates those idempotents. Each refinement has at most $d$ nonempty spaces. A nontrivial orbit sum is invariant. In the transitive case take a maximal proper invariant partition and its primitive quotient. The quotient is soluble and its kernel in $H$ is found by the orbit of the **ordered** block list. Its index has the primitive permutation bound.

In the field case $C=C_G(L)$ centralizes $S$. Thus for the generators of $U$ the commutator test is independent of scalar representatives. When there is a nonidentity value, the powers of that value identify the pairing with an alternating form over $\mathbb F_r$. With a redundant list $u_1,\ldots,u_a$ use the surjection $\pi:\mathbb F_r^a\to U$. The nullspace of the computed matrix is exactly $\pi^{-1}(\operatorname{rad} U)$. A null vector represents zero precisely when the corresponding lifted product lies in $L^\times$. This tests dependence without projective matrix group recognition. A nonscalar radical lift and its conjugates generate an abelian subgroup centralizing $A$ because the preimage of the radical is abelian and normal. The same argument applies to the preimage of a totally isotropic invariant subspace. Each restart strictly enlarges the **image** of $A$.

With zero radical the chosen lifts of distinct classes are simultaneous eigenvectors under conjugation in $\operatorname{End}_L V$. Different classes have different eigenvalue lists by nondegeneracy. Applying a conjugation minus one eigenvalue to a shortest dependence proves independence. Hence $|U|\le d^2$. The columns of the commutator matrix give additive coordinates on $U$ once a basis for their span is chosen. Enumeration, formation of all orbits, and the minimum nonzero orbit-span test are polynomial. A proper invariant subspace of a minimal orbit span would give a smaller span by taking any one nonzero vector in it. This proves the irreducibility of the selected $W$ for the whole $G$, even when it was found inside a proper normal $C_0$.

For a good isotropic space of dimension $k$, the commuting lifts have split separable equations over $L$. Pairing with $W$ gives all $r^k$ translations on the joint eigenvalue indices, since a linear functional on the isotropic space extends to $W$ and the form identifies $W$ with its dual. Starting at one eigenspace therefore produces every other, with equal dimensions. The fixed-space splitting above works for the algebra generated by these matrices and $L$. It requires no enumeration of $L^\times$. If $g$ fixes the chosen classes, its field automorphism takes every $r$-th root of unity to the same power, and each lift is conjugated to a scalar multiple of itself. Thus the induced permutation on indices has the form $j\mapsto a j+c$ with a common $a\ne0$. The field automorphism group does not contribute a separate index factor.

For the exceptional plane with $r=2$, every lift of a nonzero class has nonsquare scalar square. Centralizing a chosen pair inside $C$ has index at most $6\cdot2^2$ because the ordered class pair has at most six images and each prescribed square allows at most two lifts over a class. The result is normal in $G$ since it centralizes the whole inverse image of the invariant plane inside $C$. A second such plane found there commutes with the first, and the product of the selected two lifts has square in $(L^\times)^2$. A companion from the first plane conjugates the product to its negative. As $p\ne2$, the two distinct eigenspaces occur and have equal dimensions. Fixing the two planes pointwise on classes has index at most $6^2$ in the full group. This subgroup can at most swap the two spaces. Thus the ordered pair has orbit at most $72$ in the full group, irrespective of $[G:C]$.

### A moving decomposition over a proper field extension

Let $L=\mathbb F_4$, let $\zeta^2+\zeta+1=0$ and index an $L$-basis by $\mathbb Z/3$. Put
$$
 X e_j=\zeta^j e_j,\qquad Y e_j=e_{j+1},\qquad
 T e_j=\sum_i\zeta^{ij}e_i,\qquad F(v)=v^{(2)}
$$
where $F$ squares the individual entries. These are linear over $\mathbb F_2$. The relation $XY=\zeta YX$ gives a group of order $27$ on the products $\zeta^a X^bY^c$. The identities $TX=Y^{-1}T$, $TY=XT$, $T^2e_j=e_{-j}$ and $FTF^{-1}=T^{-1}$ show that adjoining $T,F$ preserves solubility. The group acts faithfully by permutations of the $63$ nonzero vectors. The scalar group $\langle\zeta I\rangle$ is normal and generates $L$ as an algebra. The two projective classes of $X,Y$ span the nondegenerate plane. Conjugation by $T$ on the plane has characteristic polynomial $t^2+1$, irreducible over $\mathbb F_3$.

The three coordinate lines of $X$ are taken by $T$ to lines with no zero coordinate. In particular that chosen decomposition is not invariant under the entire group. Even its setwise stabilizer contains $Y$, which rotates all three lines. Searching the orbit of the ordered tuple gives the required subgroup preserving every summand. This example also shows why conjugation on scalar values has to allow a field automorphism.

## AA4. A scalar kernel and a simultaneous lift

For a scalar subgroup $B$ write $\lambda:B\to L^\times$ for its linear part. The scalar image is cyclic. The prime-power part of the order of a generator for each prime $q$ is at most $s$. Indeed the generator lifts to a permutation, whose order is a least common multiple of cycle lengths. For $q\le s$ prime, take
$$
 E_q=\prod_{\substack{1\le i\le s\\q\nmid i}}i .
$$
This contains every needed prime power for other primes and is coprime to $q$. Thus on any subgroup $\lambda^{E_q}$ has image of order at most $s$. This proves the small-orbit claim in Primitives 430–443. For each new condition maintain the coset of solutions of the previous conditions, pull back the scalar by its representative, and solve the new condition on the remaining subgroup. The intersection of these kernels is $\ker\lambda$.

A second calculation gives an explicit kernel presentation. It avoids successive subgroup restrictions and is useful when lifts will be requested repeatedly. From the input generators $g_i$ of $B$ take, for each $q$, one $h_q=g_i^{E_q}$ whose scalar has largest order among those powers. Compute the orders by at most $s$ powers. In a cyclic $q$-group an element of maximum order among a generating set generates the group. Hence the orders $m_q$ obtained this way are the exact primary orders. Ignore order one and form
$$
 h=\prod_q h_q,\qquad M=\prod_q m_q,\qquad z_0=\lambda(h).
$$
The lifts need not commute. Their scalar images commute and have relatively prime orders. In particular $z_0$ has order $M$ and generates the whole image. To lift a nonzero proposed scalar $z$, solve
$$
  (z_0^{E_q})^{a_q}=z^{E_q},\qquad 0\le a_q<m_q
$$
by enumeration, rejecting any missing value. Combine the exponents by the Chinese remainder algorithm to $0\le a<M$, with $a=0$ when $M=1$. Test $z_0^a=z$ and return $h^a$ on success. This last check also covers omitted primes in the proposed target. Apply the calculation to every $\lambda(g_i)$ to obtain exponents $a_i$. Then
$$
 \ker\lambda=\langle h^M,\ g_i h^{-a_i}\text{ for all }i\rangle^B ,
$$
where the superscript denotes normal closure. The displayed generators map to one. In the quotient by their normal closure all $g_i$ are powers of $h$ and $h^M=1$. This quotient has order at most $M$ and maps onto the cyclic image of order $M$, proving equality. All exponents have $O(1+s\log_2(s+1))$ bits. Powering, the congruence calculations and G5 normal closure are polynomial. No large scalar orbit is used.

For $N=\ker\lambda$ the translations form the additive image $U_0=t(N)$, hence the $\mathbb F_p$-span of the generator translations. Conjugation gives stability under $\lambda(B)$ and then under $L_0=\mathbb F_p[\lambda(B)]$. On $V/U_0$ the affine action factors through the scalar image. With a nonidentity scalar the equation $(1-\lambda)v=t$ gives a unique fixed class for that element. Commutation makes it common. For a nonzero source relative to this origin, the map from $L_0$ to the quotient given by multiplying this vector is injective. Solve for the target scalar by elimination and use the lift test. A zero source can map only to zero. A trivial scalar image fixes every class.

For any transporter of classes, multiplying it on the left by an element of $N$ realizes the needed correction on vectors. Solve for this translation in the generator span and lift the coefficients by powers. Correct likewise each generator of the stabilizer $D$ of the source class. These corrected elements map onto $D/N$. The actual source stabilizer has kernel $\ker(t|_N)$ in that projection, obtained by setting translation coordinates to zero successively. Each image has order at most $p$. This proves that the full stabilizer in the permutation cover is recovered, including the perfect factor in the example of AA2.

## AA5. The two row applications and the side of the coset

For a left action, the solution in a coset $uB$ is $u$ times the answer in $B$ after pulling back the target by $u^{-1}$. In an invariant quotient, after this pullback, the source-class stabilizer acts affinely on its fibre. On an invariant direct sum each coordinate projection is equivariant for the corresponding affine action. Pulling back the target after each success retains the previous constraints. For nonempty answers $x_iD_i$ the subgroup generated by the $D_i$ and $x_1^{-1}x_i$ fixes the source. All solutions lie in its translate by $x_1$. This proves the combination rule. Passing from $xD$ for the action $v\mapsto v^{g^{-1}}$ back to the right action gives $Dx^{-1}=x^{-1}(xDx^{-1})$.

For G3 438–502 let $Z$ be the subgroup fixing the objects, $P/Z$ soluble and $[A,A]\le Z\le A$. The subgroups $B_T$ stabilizing target pieces contain $Z$ and are normal in $A$. The quotient
$$
   \left(\bigoplus_T A/B_T\right)/\mathrm{diag}(A)
$$
is abelian. In the group preserving the target up to independent $A$-moves, conjugation identifies the corresponding $B_T$ and preserves the diagonal. Moving each target piece to its new representative gives the stated offset by the law $(T^{a})^g=(T^g)^{g^{-1}ag}$. Thus the rule is affine on the entire quotient. In fact $A$ itself fixes these **classes**. Conjugation by an element of $A$ is trivial on each summand and the displacement is diagonal. This proves the soluble-image condition even with a nonsoluble $Z$. In the two-color restriction of G5 333–348 the group $AH_x$ lies in the preceding acting group, and $A\cap H_x$ contains the previous kernel. Its quotient is soluble by restriction followed by quotient.

Here are explicit lift formulas if using the target pieces for all the corrections. Write $B\tau$ for the right-action profile transporter, $P'=\tau^{-1}B\tau$ for the target-profile group and $Dh\subseteq P'$ for the displacement transporter to zero after applying $\tau$. Then $A\le D$. For the identity $d_0$ and generators $d_i$ of $D$ choose $a_i\in A$ so that
$$
                   g_i=\tau d_i h a_i
$$
maps the source multiset exactly to the target. The target stabilizer is
$$
             \left\langle \bigcap_T B_T,\ g_0^{-1}g_i\right\rangle .
$$
Indeed this subgroup fixes the target, and modulo $A$ its image is $h^{-1}Dh/A$. Every target automorphism appended to $g_0$ must map to that image. The kernel in $A$ is precisely the displayed intersection because distinct pieces lie in distinct $A$-orbits. The source stabilizer is its conjugate by $g_0$ on the left and $g_0^{-1}$ on the right. This spells out which side retains the intersection in G3 494–497.

For G3 504–587 the section $V=U/U_*$ is abelian by the common-coordinate commutator. Inner automorphisms of $U$ act trivially on $V$. The image on $V/V_1$ and the optional sign coordinate is soluble since the linear part factors through a subgroup of $R/U$. The offset at a product is the sum of the later offset and the earlier offset acted on by the later group element, by the two lift identities at G3 524–536. When a type repeats, exchanging two matches removes the parity constraint without changing the displacement criterion. For distinct types retain the sign coordinate. The class map from point permutations reverses products, so for a label answer $h_0\langle u_i\rangle$ the differences of corrected point lifts $a_0^{-1}a_i$ map to the classes of $h_0u_i h_0^{-1}$, as required for the source stabilizer.

In both applications the primes divide products of permutation orders and possibly two. In positive cover degree $f\ge2$ they are at most $f$. In the trivial cases apply the equality test above. For a cyclic summand of order $c$, the characteristic filtration step from $a$ times the group to $pa$ times the group has rank one over $\mathbb F_p$ precisely if $p$ divides $c/\gcd(a,c)$. Use the class of $a$ as generator there. This keeps the original cyclic presentations and bounds all layer dimensions and the number of steps by the bit length of the section order. Each layer uses the previous source-class stabilizer. The linear parts are induced on a subquotient, and homogenizing by one extra coordinate adds only a translation kernel to the linear image. The two-copy swap test adds an extension by a group of order two. These changes preserve solubility.

## AA6. Amortization, uniformity and additional result

In the original proof the centralizer indices are estimated by $(|Y/A|r)^u$ when $|Y/A|=r^u$. The stronger [calculation](AffineAudit.tex) uses symplectic bases because the current centralizer fixes the scalar values exactly. At a later stage the full group may act by field automorphisms, which is why the orbit estimate separately retains the common power on the roots. The linear order bound applies to the image acting irreducibly on $W$, with no assumption of irreducibility on the original $V$. For odd $r$ irreducibility forces the kernel of the $r$-th-power obstruction to be all of $W$. For $r=2$, when $k=1,2$ one fixes only the ordered classes of the chosen lifts. Conjugation then merely permutes their joint spaces by translations. The remaining cases use the order bound and the two-plane argument of AA3. The integer inequalities in the supplement use only finite basis counts, binary logarithm floors and the binomial formula.

For $d>0$ no recursive child has dimension zero. The two dimensions in the invariant-subspace case sum to $d$. In the equal-summand case the original proof uses $b^{58}$ cosets and at most $b$ child calls per coset. This bounds the sum of sixtieth powers by $d^{60}$ and proves the original estimate by levels. With the new bound $b^8$ the same sum of **ninth** powers is at most $d^9$. Summing the sharper inductive charge $2e^9-1$ on child dimensions $e$ pays the node as well. A single child is strictly smaller, so no loss of one per level remains. Scalar trials are all local. Stabilizer searches and coset representatives are formed on polynomial-size orbits with compressed generators on the original $s$ letters. This verifies the fixed polynomial input into G4 337–362 and G5 357–365. The global graph bound is unchanged.

All computations of the group algorithm use fixed finite loops, Gaussian elimination or the permutation procedures from G5. For the induction proof one may tabulate consistent images on the at most $s!$ permutations of the cover, compare outputs to the actual transporter set, and use lower-dimensional checked executions for all compressed generator lists and vector pairs in advance. The larger verification tables have primitive recursive bounds and are never enumerated during the polynomial algorithm. The two examples in this note are hand calculations testing hypotheses. There is no essential external computation.

This is a check of the affine, projective and cost arguments and their two local applications in the assembled proof. It does not reverify the classification transfer, the entire string recursion or the integer normal-form proof. The sharper corollary and the cyclic-kernel alternative are optional. No other revision is needed for P1 in the cited texts.

