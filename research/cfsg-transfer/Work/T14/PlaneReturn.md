# Returning with two sizes of good signs

## 1. The residual labels

We finish [Planes](Planes.md), so (7) of [Assembly](Assembly.md) holds for signs of support two and four. In either case the actual perfect complementary group in $J$ is normal in the sign centralizer in $Y$, as proved there and in Planes §6. Write $m=n+c$ for the assembled dimension, at least fourteen in A and sixteen in C. Work as in [Return §§1–3](Return.md) at any involution $y$ of $T$.

For the largest fixed natural block $A$ of $y_0$ put $d=\dim A$, $v$ its parameter, $R=S(A)$. Write $e$ for its ambient dimension factor. We have $d\ge7$ in type A and even $d\ge8$ if symplectic, or full degree at least fourteen for a quadratic polarity. Take
$$
               k=2\text{ for type A or C},\qquad
               k=4\text{ for a quadratic polarity}.
$$
Then the signs in Return §1 have ambient support $ek$ equal to two or four. In the only type A case with $d=7$ and $e=2$ the ambient group is of type A, so the fixed block is linear over the odd square parameter $q^2$. In the symplectic case $d=8,e=2$ the parameter is likewise $q^2$.

We detail the smaller classical tests supplementing [ThinReturn §1](ThinReturn.md). Consider a nontrivial inner involution in a classical or alternating $F_*$ with a fixed simple label $R_0$ as in that note. The extra tests are

| Fixed label | Whole section in the same $F_*$ |
|---|---|
| Linear degree five at $v=q^2$ | Linear degree seven at $v$ |
| A degree six | A degree eight |
| C degree six at $v=q^2$ | C degree eight at $v$ |
| A degree seven | Two type A groups of degree seven in direct product |

All fields are odd. In each case the conclusion of Blocks §§3–4 holds at $R_0$. Indeed the lower bounds for $v_p(|R_0|)$ are $20,15,18,21$ respectively, sufficient against $j\le3h+3$ for an alternating factor in natural degree $h$ as in ThinReturn. For the small alternating hosts even the smallest of these valuations is too large.

In degree five over a square, restrict the natural two-space from the quadratic extension of the parameter field to four linear coordinates. This gives $\operatorname{PSL}_2(v^2)$ as a section and hence the different-characteristic degree bound forty. In that five-space take two quaternion planes, and on each of them add a scalar of order four, correcting its determinant by a sign on the spare line. Kill the two central plane signs. The six directions remain independent since the scalar divisor in odd dimension removes no additional 2-element. Thus $\rho_2(R_0)\ge6$. In degree six use three quaternion planes and the section $\operatorname{PSL}_2(v^3)$ of ThinReturn §1. For C take the trace of the alternating determinant pairing. The same degree-thirteen lower bound applies also in the fourth row, already **on the fixed label**. Thus both ambient and contributing block have at least this degree in different characteristic.

For clarity, the simplicity and inner fixed-block arguments of [EvenFactors §§2,4](../../HighRank/outer/EvenFactors.md) apply here from degree thirteen instead of its stated sufficient cutoff sixteen. The operations for full groups need three distinct pairs and a further pair for correction on the complement of two prescribed singular lines. In degree at least thirteen there are at least six pairs in each formed case, taking even orthogonal degree at least fourteen and reading odd orthogonal through the symplectic action. The commutator and primitive-action arguments in its §2 therefore apply, including the argument over two. Its §4 decomposition for an inner involution $1+N$ uses $NV$, $\ker N/NV$ and their forms with only triangular kernels. It uses no minimum dimension, and no outer-automorphism assertion is needed. Thus on every contributing block we have the simple projective classical action. The same assertion at odd characteristic follows by the inner splitting calculation of Blocks §3. The lower bound fifteen on sectional rank in the new characteristic contradicts $\lfloor3h/2\rfloor\le10$ as in ThinReturn.

For the same characteristic the rank-six test and the six-dimensional calculation of ThinReturn §1 apply. After matching the Sylow centers the exponents for degrees five and six in A are 10 and 15, neither a square nor a product of consecutive integers. The usual scalar-divisor comparison of Blocks §4 works at these degrees. In C at degree six the exponent is nine. It is not a triangular number and the odd quadratic alternative of degree seven is excluded by the Sylow-center conjugacy count of Blocks §4 at rank three. All successful natural identifications are outside triality. Thus we have proved the extra tests, including the perfect-lift consequence of Blocks §6.

## 2. The direct argument

Use $B_0,B,\bar B,F,F_*$ as in Return. The projection and containment calculations of Return §§1–3 use only the support $ek$ of the chosen signs, whose complementary groups are now available at either size. The residual label of degree $d-k$ is simple modulo scalars in every case, with $d-k\ge5,6,10$ in A, C, quadratic type respectively. We obtain
$$
             U_y\le T,\qquad \bar B\le F,\qquad F_*=F/Z(F).
$$
The image of $B$ in $F_*$ contains the whole section $R$, with the odd-by-central kernel described in [ShortReturn §2](ShortReturn.md). The chosen sign induces a **nontrivial inner** involution on $F_*$ and its fixed group modulo the odd core has the residual component. Every literal position is excluded by $v_p(|R|)>20$ except possibly for a split C block of dimension eight, treated below.

Temporarily omit ordinary split A degree seven and ordinary split C degree eight. Use the following comparisons.

* In A at $d=7$ use §1, first row. At $d=8$ use its second row. In both cases apply [T07, LowInner I1–I4](../T07/LowInner.md) to the indicated residual and whole labels in an exceptional or half host. From $d=9$ use ThinReturn §1, ShortReturn §1 and Blocks respectively in the residual degrees seven, eight and above. The exceptional comparisons are [T07, SmallFixed S1–S4](../T07/SmallFixed.md) and [Fixed D1](../T07/Fixed.md). The extra kernel requirement at $d=9$ is supplied by the image of $B$ just described.
* For a symplectic $d=8$ the only remaining case is a self-adjoint quadratic extension over $q^2$. The ordinary $\operatorname{Sp}_8(v)$ acts by restriction of scalars, with exactly its scalar center lost in the assembled projective group. Indeed a scalar on the ambient $q$-space can only be one of the two signs. Since $Z(J)$ is odd, $B_0$ is over $R$ with odd kernel and so is $B$. For its image $P$ in $F_*$ we therefore have $P/I=R$ for an odd normal subgroup $I$, the image of this kernel. The kernel of the map from $B$ to $P$ is solvable and hence contained in the kernel to $R$. The involution giving the fixed label belongs to $P$ and maps to precisely a nonsingular plane sign of $R$. This verifies the full hypothesis of LowInner I1, third row, including the element in the given section. Thus use that test and §1 here.
* From symplectic $d=10$ the residual degree is at least eight. Use ShortReturn §1 and SmallFixed for eight, and Blocks and Fixed D1 for larger residuals. For the full-degree quadratic polarity use Blocks and SmallFixed at $d-4\ge10$ with whole degree at least fourteen, including the possible split sixteen-space.

The two-sign comparison of Return §5 now gives $\bar B=F$. In fact $d-k>2k$ in every case just treated. With $k=2$ the single quaternion commutator on the indicated plane gives the full ordinary sign, with the same scalar cancellation and odd-kernel comparison as there.

## 3. The equal split cases

We are left with the ordinary split blocks $d=7$ in A or $d=8$ in C. In either case the opposite block must have the same dimension by $d\ge m/2$ and the lower bound on $m$. Use $D_0,D,\bar D$ for its groups as in ShortReturn §4. We have $\bar D\le E(X_y)$ by the simultaneous projections there. Take a four $P'$ of support-four signs on the opposite block by taking the even products on three disjoint planes. As before, for $a\in (P')^\#$ there is a canonical lift $\bar B_a\le\bar B$ of the whole fixed label $R$ in $C_{X_y}(\bar a)$, on the supporting factor $F$. If any $\bar a$ acts trivially on $F_*$, this gives $\bar B=F$ immediately by the identity action on the whole component.

Suppose then all three actions are nontrivial. We establish a product section in $F_*$ **before** any assertion that $\bar B_a$ is quasisimple. Project $\langle\bar B,\bar D\rangle$ onto $F_*$ through the layer modulo its center. Both perfect images are nontrivial, the second because it contains the indicated inner actions. They each retain their simple quotient of the indicated degree, since proper normal subgroups of $B,D$ are solvable. Their mutual commutator lies in the image of
$$
                         \langle B,D\rangle\cap Q,
$$
an odd normal subgroup, since $B_0,D_0$ commute. After dividing by this image the two still have the original simple quotients and now commute. Their intersection is central on each, so mapping each to its simple quotient gives a surjection onto the direct product. This is the desired section.

It excludes every literal host since the two defining valuations add to at least 32. For exceptional and half groups use [T07, LowInner I1,I5](../T07/LowInner.md) at the whole fixed label and this direct product. For alternating and classical indices use §1, fourth row, in A and ShortReturn §1 in C. Consequently we now know that $F_*$ is classical and each $\bar B_a$ is the actual quasisimple fixed lift. The rest of ShortReturn §4 works directly. The simultaneous preimage over $C_G(y,P')$ fills each of these lifts, and $\overline{C_Q(y)}$ centralizes the common group by four generation. Thus $\bar B$ is this lift and commutes with $\bar D$. The latter has nontrivial perfect image on $F_*$, so each fixed embedding is ordinary, as a doubled block has solvable projective centralizer. The nonidentity projective split sign with these eigenspaces is unique, impossible for all three elements of a four. This proves $\bar B=F$ in the remaining cases.

## 4. Final conjugation and bounds

Use Return §6 with the smaller-degree order check of ShortReturn §5. In transferring the sign under $H_y$ compare precisely the $k$-space signs from §1. The conjugated block has the same $e$ and the resulting ambient support is the same $ek$. At either size the fusion assertion of Planes §6 places the conjugator in $T$. This proves $H_y\le T$ for every involution of $T$. Return §7 yields $T=G=J$ with $W=Q=1$, and [Indices](Indices.md) gives the accepting witness. This finishes both results of Planes §1.

For transfer the degree-five and degree-six arguments use auxiliary extensions of degree at most three over the coefficient fields, on at most six vector coordinates. The direct product section in §3 uses only products and projections on the indicated subgroup and central quotient tables. All involution-centralizer comparisons in this proof are at proper upper terms in $G$, including the host for the new LowInner test. No comparison between different proper sections is made from an equality of their orders alone.
