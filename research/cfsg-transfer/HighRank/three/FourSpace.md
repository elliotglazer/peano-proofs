# The isolated regular four-space

Use [RegularSigns](RegularSigns.md). We exclude the remaining case there,
$$
                S=C_2^2,\qquad A_*\cong \mathbf F_2[S].
$$
Consequently in the strong elementary setting
$$
      r_2(\Sigma)=3,\qquad I=1,\qquad A_*=A,\qquad U_*=U.             \tag{1}
$$
We first prove a small primitive-group test for reuse.

## 1. A central involution with fixed displacement

Use the hypotheses of [Primitive, §§1–4](Primitive.md) on the escaping $X$, including strong embedding at three and $C_X(R)\le R$, but **without** an offender. Put $Y_0=X/R$ and $W=T/R$. There is no involution
$$
       b\in Z(W)\cap W',\qquad
       d_D(b)\le2,\qquad [D,b]\le C_D(W)                             \tag{2}
$$
on a faithful binary $Y_0$-module $D$.

Indeed $W$ is nonabelian by (2). The pre-displacement alternatives of [ExcessRows, §1](ExcessRows.md) apply with the nonabelian subgroup there taken to be all of $W$. In the solvable case $W$ acts irreducibly and faithfully on a Frattini plane at an odd prime $p$ other than three. Its central involution acts by the negative identity, since a nontrivial splitting into two lines would make $W$ abelian. The displacement is at least four by [CentralCosts, §4](CentralCosts.md). The bound there is valid for all $p\ge5$, as the nonlinear case costs at least $(p-1)\operatorname{ord}_p(2)/2$ and two distinct orbits of linear labels under doubling and inversion cost at least two each.

For the nonsolvable alternatives apply [ExcessRows, §§1–4](ExcessRows.md) to the subgroup $\langle b\rangle$ of rank one. Here are the precise relevant bounds. Displacement one would be an offender and give the cyclic or elementary Sylow quotient by [CentralStrict, §1](CentralStrict.md), impossible. Thus the needed small-excess inequality is $1<d_D(b)=2\le3$. The groups of order prime to three from the Suzuki row have displacement at least six by the primitive-prime argument there. In odd dimension two the pre-displacement tests give exponent one or two. At exponent two even a field involution costs at least four. At exponent one the split multiplier estimate, the test at seventeen, and the two-overgroup tests leave only the full projective linear group at seven, since the inner groups at thirteen and nineteen have abelian Sylow. In even dimension two strong embedding forces odd field exponent and abelian Sylow. The even unitary row is excluded by the common torus at three. The odd dimension-three rows cost at least four even on outside involutions, and the even linear dimension-three row costs at least twice the field exponent on an inner involution and three times on an outside one, with exponent at least three. The stated pre-displacement exclusions remove the remaining rows. These bounds in ExcessRows use just the unique overgroup, the odd rank restrictions and the module kernel condition, valid here by faithfulness.

It remains that $Y_0=\operatorname{PGL}_2(7)$. Write $Y_1=\operatorname{PSL}_2(7)$. We give an elementary graph proof to avoid a classification of the small modules. The inner involutions form a single class of size $21$, with centralizer in $Y_0$ dihedral of order $16$. Indeed their determinant-one lifts have square $-1$ by Cayley–Hamilton, and all have the same irreducible quadratic polynomial since $-1$ is nonsquare. The projective centralizer consists of the field multiplications on the quadratic extension modulo scalars and their coset by field conjugation, according as the lift is preserved or negated. This gives the cyclic eight and inversion. Since $|Y_0|=336$ the count follows. A generator of the eight is outer by its nonsquare norm, so there are four inner reflections. In particular at any inner involution $x$ its centralizer $W_x$ is a Sylow two, and permutes the four other commuting inner involutions transitively. Our $b$ is inner because $Y_0/Y_1$ is abelian, so $W_b=W$.

The commuting graph on the $21$ points is connected. Each component has degree four, and its edges partition into triangles by taking the product of commuting distinct involutions. Thus a component size $v$ satisfies $3\mid2v$, is at least five, and divides $21$ by transitivity. Hence $v=21$.

Pass to a simple composition factor $D_1$ on which $b$ acts nontrivially. Such a factor exists since otherwise $b$ belongs to the normal 2-subgroup acting trivially on all factors, and $O_2(Y_0)=1$. The displacement of $b$ there is still centralized by $W$, by lifting to a submodule before taking the factor. Put $D_x=[D_1,x]$ for each inner involution. For all neighbors $y$ of $x$ the intersection $D_x\cap D_y$ is the same, since $W_x$ is transitive on them and fixes $D_x$ pointwise. Reversing an edge and using connectivity shows that this intersection is globally the same subspace. It is invariant under $Y_0$ and proper since $x$ is a nontrivial involution on $D_1$. Thus it is zero. For commuting distinct $x,y$ the product of the two difference operators is zero, and their sum is the difference operator of $xy$. Since the two images are disjoint,
$$
                 C_{D_1}(xy)=C_{D_1}(x)\cap C_{D_1}(y).
$$
All three spaces have the same dimension by conjugacy, so the two kernels agree. Connectivity again gives a globally invariant nonzero proper subspace, impossible. This proves the test.

## 2. The four-space lies in the normal 2-subgroup

Return to the notation of RegularSigns and suppose (1) there holds. Thus $Z$ has order two and $A_2$ consists of the affine functions on the binary plane $S$. In particular $\dim A_2=3$. By the first paragraph of RegularSigns, §3, $A_2\le R$, without any restriction on the multiplicity.

We have $A_*\le U'$. Indeed $U'\ne1$ by [Lifts, §3](Lifts.md) and is normal in $T$, so contains $Z$. The $P$-translates of $Z$ span $A_*$. To check this on the invariant elementary triple of RegularSigns, §2, there is a single orbit of four individual weights, all of multiplicity one. A nonzero fixed vector of $S$ has nonzero component at every one, so the action of the triple generates all four spaces after scalar extension. Thus $A_*\le U'$ by $P$-invariance of $U'$.

If $A_*$ is not contained in $R$, take $a\in A_*\setminus R$. Its image $b$ in $W=T/R$ is central since $[A_*,T]\le A_2$, and lies in $W'$ by the preceding paragraph. Also $\sigma(R)\ne1$, as otherwise $R\le U_*$ would give $A_*\le C_X(R)\le R$. Hence $[A_2,R]=Z$ by the affine functions, giving $Z\le\Phi(R)$. On the faithful binary $X/R$-module $R/\Phi(R)$, the displacement of $b$ is then contained in the image of $A_2$, of dimension at most two and fixed by $T$. Faithfulness follows by the same Frattini test as in RegularSigns, §3. This contradicts §1.

Therefore
$$
             A_*\le R,\qquad V_*=\langle A_*^X\rangle\le U_*
                    \text{ is elementary},
$$
by the reciprocal strict comparison of RegularSigns, §3. Put $V_2=\langle A_2^X\rangle\le V_*$. We have $[V_*,R]\le V_2$, $[V_2,R]\le Z$, and $X$ fixes $Z$ pointwise.

## 3. Every affine direction detects escape

For each $a\in A_2\setminus Z$,
$$
                       C_G(\langle a,Z\rangle)\le H.                 \tag{3}
$$
Indeed $\langle a,Z\rangle=[A_*,s]$ for the unique nonzero $s\in S$ killed by the linear part of $a$, since both spaces are the functions constant on cosets of $\langle s\rangle$. Use [NormalPlane, (1)](NormalPlane.md).

Take $L$ as in RegularSigns, (2). Then $\sigma(R)=S$. Otherwise a nonconstant affine function $a$ vanishes in its linear part on $\sigma(R)$. Thus $\langle a,Z\rangle\le\Omega_1 Z(R)$. The span $D$ of its $X$-translates is a binary $X/R$-module with action kernel in $M$ by (3), and hence in the core. Comparison with $(L\cap R)D$ gives $d_D(L)\le j$ for $j=r_2(LR/R)>0$. By RegularSigns, §1 this forces $LR=T$, contrary to the deficient projection since $L\le U_*$.

## 4. Second differences as alternating forms

Let $F_1\le (R/\Phi(R))^*$ be the plane of functionals given by $\sigma|_R$, and choose a basis $\ell_1,\ell_2$. On a binary four-space of functions on $S$ all third differences vanish and the second difference is the leading quadratic coefficient times the alternating determinant. Thus, identifying $Z$ with the binary field, the map
$$
      V_*\longrightarrow \operatorname{Alt}^2(R/\Phi(R)),\qquad
                   v\longmapsto ((r,t)\mapsto [[v,r],t])
$$
is well defined, linear and $X$-equivariant. This follows on $A_*$ from the formula for the function $x_1x_2$ and vanishing on affine functions, then on each translate since $X$ centralizes $Z$. The translates span $V_*$, which is abelian. Its image $D$ is an $X/R$-module generated by the translates of the nonzero form
$$
                       d_1=\ell_1\wedge\ell_2 ,
$$
and is a quotient of $V_*/V_2$. If $X$ acts on $D$ through a 2-group, it fixes $d_1$ since $T$ fixes it. Thus $X$ preserves the plane $F_1$ of contractions of this form. Since $T$ fixes this plane pointwise, the kernel on $F_1$ contains $T$ and is normal in $X$. It is all of $X$ since a proper normal subgroup containing $T$ would lie in the core of $M$. Hence $[R,X]\le R\cap U_*$, excluded by RegularSigns, §5.

We may therefore apply the displacement bound $j$ to $D$. Write $B_0=L\cap R$ and $k=r_2(B_0/C_{B_0}(V_*))$. Then
$$
       k+j\ \ge\ d_{V_*}(L)\
           \ge\ d_{V_2}(L)+d_D(L)\ \ge\ k+j .                        \tag{4}
$$
The left inequality is the usual comparison with $C_L(V_*)V_*$. For the right inequality, the commutator pairing of $V_2$ with $B_0$ into $Z$ has rank $k$. Indeed the paired functionals from $A_2$ give all of $F_1$, and those from each translate give the corresponding plane of functionals. Their common kernel on $B_0$ is exactly its centralizer on $V_*$ because the regular action detects every nonzero direction. Thus $d_{V_2}(B_0)=k$.

## 5. Distinct contractions exceed the dimension

Equality in (4) gives
$$
     C_{V_2}(L)=C_{V_2}(B_0),\qquad LR=T,\qquad
                X/R=\operatorname{SL}_2(q),\quad q=2^j ,
$$
where the last conclusions use the offender on $D$ and [CentralStrict, §1](CentralStrict.md) as in RegularSigns. In particular $M=N_X(T)$ is the point stabilizer on $q+1$ labels. Transport $A_*,A_2,F_1,d_1$ across these labels. This is well defined since $M$ preserves $U_*$ and the abelian projection on $T$, and it normalizes $R$. Use the index $1$ for the original label and write $F_i,d_i$ for the transported planes and forms.

For any $i\ne1$, $B_0$ projects onto the full $S$ at label $i$. Otherwise some nonconstant affine vector at that label is fixed by $B_0$ and thus by $L$ by (4). Since $L$ centralizes $Z$ this would give $L\le H_i$ by (3), impossible since $L$ projects onto the translations at $1$ and moves $i$. As $B_0$ kills $F_1$ by evaluation, but evaluates with full rank on $F_i$, we have $F_1\cap F_i=0$. Transporting by $X$ gives pairwise disjointness off zero of the planes $F_i$.

Restrict the first argument of the alternating forms to the image of $B_0$ in $R/\Phi(R)$. On each $d_i$ with $i\ne1$ the resulting linear map from this image to $(R/\Phi(R))^*$ has full image $F_i$. Thus the restrictions give $q$ **distinct nonzero** maps. Their span has dimension at least $j+1$ since $q=2^j$. But this restriction on $D$ vanishes on the image of $C_{V_*}(B_0)$ by the second commutator formula. We get
$$
                  d_{V_*}(B_0)\ \ge\ d_{V_2}(B_0)+(j+1)=k+j+1,
$$
contradicting (4). This proves (1).

### Checks

* The computation on $R/\Phi(R)$ in §2 is the only place the primitive test of §1 is required. The later module of alternating forms needs just the ordinary offender theorem of Primitive.
* In (4) the $k$ dimensions come from the first differences of the affine vectors, and the $j$ dimensions from a quotient on which every such vector vanishes. The final bound uses all the distinct other labels, including the two at $q=2$.
* No action on the top of the nonabelian $R$ is taken to be a restriction of $\sigma$ without passing to the binary quotient. Each $\sigma_i|_R$ is independently a homomorphism with elementary abelian target, so all its coordinates vanish on $\Phi(R)$.
