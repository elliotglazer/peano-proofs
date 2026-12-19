# Fixed cells for the eleven remaining Lie indices

We take the actual charts and endomorphisms of [v2 §23](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). Write $F$ for the chosen endomorphism, $L,U,T,B$ for the split matrix group and its triangular subgroups in [RootMatrices](RootMatrices.md). Take $H=L^F$ and write $U_0=U^F$, $T_0=T^F$, $B_0=B^F$. We will use $H'$ even when its equality to $H$ has not been proved. The input is that $S=H'/Z(H')$ is nonabelian simple.

The following establishes the finite data for [OrbitFlags](OrbitFlags.md). Subgroup superscripts denote fixed points for the indicated endomorphism. We write $ {}^g Y=gYg^{-1}$ for conjugation.

## 1. The root permutation and torus

The saturation in [IntegralSaturation](IntegralSaturation.md) places every given carrier point in the split group over a bounded extension. The defining maps on words have a power equal to the entrywise $q^d$-power, with $d=1,2,3$ as appropriate. Work over a common finite field including $\mathbb F_{q^d}$ and the extensions used there. The map on the split group is bijective since that power is bijective. A fixed matrix has entries in $\mathbb F_{q^d}$. Thus the fixed matrix group just specified agrees with the one used to define the index. No assertion that each split factor of a fixed product is fixed will be used without a unique factorization.

For the seven ordinary rows the map on signed simple letters is
$$
        x_{\pm i}(u)\longmapsto x_{\pm\sigma i}(u^q).
$$
Here $\sigma$ is identity, the $E_6$ symmetry exchanging $0,5$ and $2,4$, or the $D_4$ cycle of the three exterior nodes. For the four half rows put $p=2$ or $3$, $\theta=p^a$, $q=p\theta^2$. The map on a short node has exponent $p\theta$, on a long node exponent $\theta$, with $\sigma$ reversing the list. These statements use precisely the signed letters in v2. For the half rows the quotient representation check of v2 §23 supplies this input, including the 26-dimensional array. For the graph-twisted 54-row the change of summand and the parity on the weight labels cancel the change of arrow sign. In all rows the same formulas hold on $h_i(u)$, by applying the map to the three-letter expressions, and $n_i$ goes to $n_{\sigma i}$.

It follows that the positive and negative roots are separately permuted. In the ordinary case permute the coordinates. In the half case the linear operator on simple roots sending a short one to its reversed long one and a long one to $p$ times its reversed short one intertwines the simple reflections by the Cartan entries. Use the primitive positive multiple on each image ray, keeping the sign of the root. This induces the required permutation, also denoted $\sigma$. By conjugating simple letters the map on an arbitrary root parameter has the same exponent as on a simple of that length, up to a sign. The signs need not be chosen in advance. A two-cycle of signs is consistent with the specified square of the endomorphism.

The torus coordinates are independent by [RootMatrices §3](RootMatrices.md). On an ordinary orbit of $d_0$ nodes they are the successive $q$-powers of a parameter in $\mathbb F_{q^{d_0}}^\times$. In a half pair $s,l$ of short and long nodes they are
$$
       h_s(t)h_l(t^{p\theta}),\qquad t\in\mathbb F_q^\times .
$$
In particular $T_0$ is abelian of order prime to $p$ and $B_0=U_0T_0$ by uniqueness.

## 2. The relative steps

The induced action on the reflection group sends $s_i$ to $s_{\sigma i}$. For each orbit $D$ of simple nodes let $r_D$ be the longest element on that subsystem. It is fixed by $\sigma$. Call its use one relative step. These steps generate the fixed reflection group $W^\sigma$. Indeed a nonidentity fixed $w$ has some right descent, by the reduced-word argument in [RootMatrices §1](RootMatrices.md). It sends every simple in that orbit to a negative root. Hence it sends every positive root of the subsystem to a negative one. Right multiplication by $r_D$ decreases the absolute length by $|\Phi_D^+|$, as one sees from the crossings of a reduced word for $r_D$. Repeat. Reversing the process gives each $w$ as a product of relative steps in which the absolute lengths add. The absolute longest element $w_*$ is fixed as well.

We need fixed matrix representatives. Ordinary node orbits in these seven rows have pairwise nonadjacent nodes. Their $n_i$ commute by the root calculation, so their product works. For a half orbit start with a product $n$ representing $r_D$ using only its two nodes. The image has the form $F(n)=n c$ with $c$ in the two-coordinate torus, by deletion on that subsystem. To obtain $F(nz)=nz$ solve $z/F(z)=c$. In short and long coordinates $z=(x,y)$ the equations are
$$
     x=c_s y^\theta,\qquad y=c_l x^{p\theta}.
$$
Substitution gives a nonzero $(q-1)$st root problem. Enlarge the field to split that polynomial if necessary. The resulting matrix is fixed, hence already has its entries in the required finite field. This argument also covers $q=2$. Use products of these representatives for fixed $w$, denoting them $n_w$. Two fixed choices for the same $w$ differ by $T_0$.

For any fixed $w$, the two root lists in (3) of [RootMatrices](RootMatrices.md) are stable. The uniqueness there gives the entire fixed double coset
$$
       B_0 n_w B_0=U_{I(w)}^F n_w B_0,\qquad
       (U_0)_{n_wB_0}=U_{\Phi^+\setminus I(w)}^F.           \tag{4}
$$
A cell with nonfixed $w$ contains no fixed point by disjointness. The fixed cells exhaust $H$. The product of cells along a relative word with additive absolute lengths is exactly its cell, since in the split group the product is in that cell, and the fixed product contains the representative and is closed under both $B_0$ actions.

Put $X_D=U_{\Phi_D^+}^F$. Along a relative step from $w$ to $w r_D$ with additive absolute lengths, the stabilizer in (4) decreases by a normal subgroup step of index $Q_D=|X_D|$, with quotient $X_D$ and torus action changed by $n_w$. Indeed after conjugating by $n_w^{-1}$ the projection of [RootMatrices §5](RootMatrices.md) has a stable section, so it remains onto fixed points. This also proves the factorization of a stabilizer along the remaining steps as a product of conjugates of the corresponding $X_D$. At $w_*$ the stabilizer is trivial. Consequently the cell sizes in $H/B_0$ are the products of the $Q_D$ along the words just described. All nontrivial sizes are divisible by $p$, by the calculations below, so $U_0$ is a Sylow $p$-subgroup and fixes just the base point.

Write $X_D^-$ for the negative counterpart. It is conjugate to $X_D$ by $n_{r_D}$. Each nonidentity element of $X_D^-$ is in the relative cell of $r_D$. Indeed in the split group it belongs to a cell for the subsystem $D$ by multiplying the simple letters there. Any negative subsystem root is obtained from a simple there by the height reduction. Within that subsystem the only fixed Weyl elements are $1,r_D$, since a right descent propagates over the whole orbit. The identity cell is excluded by the lower unitriangular form. This proves the assertion, in particular in the rank-one half cases.

## 3. The relative root groups

In an ordinary orbit, all positive simples in $D$ commute. Their coordinates in $X_D$ are the successive powers of one additive parameter in $\mathbb F_{q^{|D|}}$. Thus $Q_D=q^{|D|}$. Its own torus orbit acts by all squares in that field's multiplicative group, since no two nodes there are adjacent. The same description applies to the half $F_4$ orbit of the two outside nodes, except that the two parameters are $u,u^{2\theta}$ for the short and long nodes. Here $Q_D=q$, with all squares of $\mathbb F_q^\times$ acting on $u$.

It remains to compute the half orbits of adjacent nodes. Write $s,l$ also for the short and long simple roots. For $p=2$ the positive roots are paired as follows. For $p=3$ use the second line.
$$
\begin{array}{c|ccc}
2&(s,l)&(s+l,\,2s+l)&\\
3&(s,l)&(s+l,\,3s+l)&(2s+l,\,3s+2l).
\end{array}
$$
These are the short and long pairs in the order indicated by §1. They give an $F$-stable normal filtration inside the positive subsystem group by keeping successive tails of this list. Removing the simple pair gives the nonsimple subgroup, normal by collection. At $p=3$ the last pair alone gives the intersection of the subgroup on heights at least three with its $F$-image, hence is normal too. The layers are additive pairs of coordinates. In fact the two roots of each nonsimple pair have no positive combination using both which is a root, and on the first pair the higher terms have been discarded.

Taking fixed points gives an additive copy of $\mathbb F_q$ in each layer, measured on the short coordinate. For precision, within this calculation use the split groups over $\mathbb F_q$. This suffices since $F^2$ is entrywise $q$-power and the unique split coordinates are rational over the matrix field. On a pair the induced map is $(u,v)\mapsto (f^{-1}(v),f(u))$ with $f$ an additive bijection, including its sign. The image of $1-F$ equals the kernel of $1+F$ by solving on the first coordinate. In lifting a fixed element through one additive layer, a lift $g$ satisfies $F(g)=g n$ in the extension with $n+F(n)=0$. Multiplying $g$ on the right by $y$ with $y-F(y)=n$ makes it fixed. Apply this successively. In particular there are $q^2$ elements for the double edge and $q^3$ for the triple edge.

The scalars on successive short coordinates are $t^e$ for the following exponents, by pairing the indicated root with the two torus coordinates of §1.
$$
\begin{array}{c|rrr}
2 & 2-2\theta & 2\theta &\\
3 & 2-3\theta & -1+3\theta & 1 .
\end{array}                                                \tag{5}
$$
For $p=2$, $q>2$, each exponent is coprime to $q-1$, since $(2\theta)^2=2q$ and the common divisor with $2-2\theta$ would divide $4-2q\equiv 2\pmod{q-1}$. For $p=3$ the first exponent is coprime to $q-1$ by the same calculation with $4-3q$, and the second has gcd at most two by $1-3q$. Here $q\equiv3\pmod4$, so even on the subgroup of squares each of the three images has order $(q-1)/2$.

At $p=3$ we will use that the group of order $q^3$ is nonabelian. In the split group, modulo height at least three the commutator of the two simple root letters has $s+l$ coordinate $\pm uv$ at parameters $u,v$. To verify the unit coefficient, conjugate the short derivative $E_s$ by $n_l$. The root string has just the two terms $E_s,[E_l,E_s]$ since $C_{sl}=-1$. Equation (1) of [RootMatrices](RootMatrices.md) gives $[F_l,[E_l,E_s]]=E_s$, so the three exponentials send $E_s$ to $[E_l,E_s]$. This is a primitive matrix on the $s+l$ line. The degree-two term in the matrix commutator is the indicated bracket. Two fixed lifts with parameters $u,v$ on the first coordinate therefore have commutator coefficient
$$
            \pm(u v^{3\theta}-v u^{3\theta}).
$$
Taking $u=1$ and $v$ outside the roots of $X^{3\theta}-X$ works since $a\ge1$ and $3\theta<q$. Any elementary abelian quotient therefore has dimension at most two irreducible layers when the three layers are irreducible for the acting torus. This loss of one layer matters in the order comparison.

## 4. Passing to the derived group, with two small rows reserved

Except in the half $F_4$ row at $q=2$ and the triality row at $q=2$, we have
$$
 U_0\le H',\qquad H=H'B_0,\qquad T_0^2\le H'.               \tag{6}
$$
We prove these assertions without using simplicity of $H$ or naming its abelianization.

For each $X_D$ in §3 a nontrivial scalar on an additive field layer makes the differences with that torus element cover the layer. Starting at the last layer and going upwards shows $X_D\le H'$ whenever such a scalar is available on every layer. Equation (5) gives this on the adjacent half orbits at $q>2$. The square scalars suffice on ordinary orbits of parameter field size greater than three. At $q=3$ the remaining singleton nodes have a neighbor acting by an odd Cartan entry, with parameter $-1$ at that neighbor. In $ {}^2E_6$ the fixed nodes 1 and 3 are neighbors. In triality at $q=3$ the outer orbit acts on the central node by the inverse norm, onto $\mathbb F_3^\times$ by cyclicity. For the half outer pair at $q>2$ all nonzero scalars occur.

At $q=2$ in the untwisted remaining rows $F_4,E_6,E_7,E_8$, every simple has an adjacent simple of the same length. So do the two singleton nodes in $ {}^2E_6$. Their two positive letters have commutator $x_{i+j}(\pm uv)$, writing $i+j$ for the sum of the corresponding simple roots. Indeed the bracket has unit coefficient by the two-term calculation of §3. There is no further positive root on these nodes beyond the two simples and their sum. Conjugation by the corresponding $n_j$ carries the sum to the first simple, giving the whole simple direction in $H'$. The ordinary orbits of size at least two have already been treated. In every case the conjugate factorization at the end of §2 gives $U_0\le H'$.

For each $D$, a nonidentity element of $X_D^-$ lies in $H'$ by conjugation. By §2 its double coset is the one for $r_D$. Thus $H'B_0$ contains a representative for each relative step and is all of $H$. In the ordinary cases the products of positive and negative simple letters give all orbit tori by the rank-one formulas, componentwise on commuting nodes, so even $T_0\le H'$. In the half cases the absolute longest reflection acts as minus identity. For $F_4$ this follows from the signed permutations of §1 of [RootMatrices](RootMatrices.md). For the double and triple edges the half turns are $(s_s s_l)^2$ and $(s_s s_l)^3$, respectively, by the two Cartan rows. A fixed representative therefore inverts $T_0$ and its commutators give $T_0^2$. This proves (6).

The action of $H'$ on $H/B_0$ is transitive. A central element of $H'$ must fix the base point since it commutes with $U_0$, whose fixed point is unique. By transitivity it fixes every point, so lies also in the opposite triangular subgroup and hence in $T_0$. Passage to $S=H'/Z(H')$ therefore retains the point set and the full subgroup $U_0$. From simplicity of $S$ this action is faithful. Its point stabilizer is the normalizer of $U_0$, since $U_0$ is normal there and has just one fixed point. The orbits of this stabilizer coincide with the $U_0$-orbits in (4). The reduced cell products continue to hold as relations on the point set. Indeed each orbital at the base point is unchanged and both actions are transitive, so the translated relations are identical.

## 5. The outer-action bound in these rows

Apply [OrbitFlags §§2–3](OrbitFlags.md) with the Sylow subgroup $U_0$ in $S$. For precision, that calculation only uses the stated cell and stabilizer facts in the simple group. We have just transported them from $H$ to $S$ even where we did not assert $H'=H$. On the successive stabilizer quotients, the available torus is $T_0\cap H'$ acting by conjugation, transported by $n_w$ which normalizes this intersection. Its central subgroup killed on descent acts trivially.

For a parameter field $K$ of size $Q$, a scalar of order greater than $\sqrt Q-1$ generates $K$ over its prime field. A proper subfield has square size at most $Q$ by the vector space degree. The squares have order $(Q-1)/\gcd(2,Q-1)>\sqrt Q-1$. A trivial scalar on a prime field also gives one irreducible line. The layers in §3 are therefore irreducible, including after restriction to the available torus by (5) and (6). Every irreducible layer has scalar algebra the corresponding parameter field. On the two adjacent half edges, the multiplicity of any one type in an elementary abelian quotient is at most two. For the triple edge use the nontrivial commutator at the end of §3. To see the precise implication, intersect the quotient kernel with the tail groups of the filtration. Since it contains a nonidentity commutator, at least one nonzero torus-invariant projection into an irreducible layer is lost. The other layers still have total multiplicity at most two.

The only nonscalar linear groups left by the flag test are thus bounded by $\operatorname{GL}_2(q)$ on the half rows. Their order is less than $q^4$. The point set has size strictly greater than $|U_0|$ by the longest cell and the base point, and $|S|>|U_0|^2$. Here $|U_0|\ge q^2$, giving the required strict inequality. The permutations of types within a layer have degree at most two.

Finally consider the costs of preserving the relative steps. In ordinary untwisted rank $r$ all step sizes equal $q$ and exactly $r$ cells have that size. For $2\le r\le8$ we have $r!<2^{2r}\le |U_0|^2$ by the eight small integers. In $ {}^2E_6$ there are two steps each of sizes $q,q^2$. A cell of size $q^2$ can also arise from two different singleton steps in succession, so there are at most four such cells. In triality the two sizes are $q,q^3$, with no longer word giving these sizes since the singleton cannot be repeated consecutively. In half $F_4$ the two sizes are $q,q^2$ with the same observation. The remaining rank-one half cases have just one nontrivial cell. These factorials are all strictly below $|S|$, giving (O) outside the two reserved rows.

## 6. The Tits and triality rows at two

The Tits index takes the derived group of the indicated fixed point group. We do not assign the ambient triangular decomposition to its derived group. All cells in the next argument refer first to $H$.

Use the following data, where $A$ and $C$ denote the two relative steps and $m$ the number of relative steps to the opposite cell.
   
| row | $A$ | $C$ | $Q_A$ | $Q_C$ | $m$ | $\lvert T_0\rvert$ | $\lvert U_0\rvert$ |
|---|---|---|---:|---:|---:|---:|---:|
| half $F_4$, $q=2$ | outside two | inside two | 2 | 4 | 8 | 1 | $2^{12}$ |
| triality, $q=2$ | central | outside three | 2 | 8 | 6 | 7 | $2^{12}$ |

The two size columns and the torus column follow from §§1–3. For the first row use the four orthonormal coordinates of [RootMatrices §1](RootMatrices.md). Here $A=s_0 s_3$ and $C=(s_1s_2)^2$. The latter negates coordinates three and four. Direct reflection gives
$$
          (AC)^2(x,y,z,w)=(-z,-w,x,y),
$$
so $(AC)^4=-1$. Its displayed word has absolute length $4(2+4)=24$, the number of positive roots. For triality use the central simple coefficient $c$ and the sum $d$ of the three outside coefficients. The operation $AC$ sends $(c,d)$ to $(2c-d,3c-d)$ and negates the differences of outside coefficients. Its cube is minus identity. The absolute length $3(1+3)=12$ is again the number of positive roots. For this count take the $D_4$ simples $e_1-e_2,e_2-e_3,e_3-e_4,e_3+e_4$ with central node the second of the four. Their reflections give even signed permutations, with roots the 24 signed sums of two distinct coordinate vectors. In both rows alternating words up to $m$ therefore have additive absolute lengths, including the reversed word since the half turn is an involution. These are all relative elements, since the steps are involutions, their product has order $m$ and they generate by §2. This also gives the last column by (4).

Write $Y=H'$, $D=Y\cap U_0$ and $h=[H:Y]$. In the triality row the additive group of order eight is in $Y$ by the square-scalar argument. Its negative counterpart is conjugate to it, so the torus of order seven, obtained from their coordinatewise rank-one words, is in $Y$ too. In the other row the torus is trivial. Thus always $T_0\le Y$.

In both rows the image of $U_0$ in $H/Y$ is generated by the images of $X_A,X_C$. Indeed use the factorization at the end of §2, in which conjugation does not affect the abelian image. This image is all of $H/Y$. Each negative relative group has the same image as the corresponding positive one and contains an element of the associated step cell. Together with $B_0$ such elements generate $H$. Consequently
$$
 H=Y U_0,\qquad [U_0:D]=h,\qquad
 h\le8\ \text{in the first row},\quad h\le2\ \text{in the second}.       \tag{7}
$$
Here the first bound uses only the product $2\cdot4$, and the second uses the vanished orbit of order eight. No external value for $h$ is needed.

Take $\Omega=H/B_0$ with transitive group $Y$. For an alternating prefix $w$ of relative length at most $m-2$, its stabilizer $U_w$ in $U_0$ projects onto $H/Y$. Indeed extend the prefix to an alternating word for the opposite cell. The remaining steps contain both types. The successive sections in §2 exhibit in $U_w$ actual conjugates of both relative groups. Hence $U_0=D U_w$, so this entire cell is a single $D$-orbit. The two longer levels have $D$-orbit sizes at least the respective cell sizes divided by $h$. For every point the index in $D$ of its stabilizer is at least the index in $U_0$ divided by $[U_0:D]$. At level $m-1$ these lower bounds are at least $2^{10}/8$ and $2^9/2$, respectively. At level $m$ they are larger still.

In particular $D$ fixes exactly the base point. As in §4, $Z(Y)$ fixes every point, lies in $B_0$ and in the opposite subgroup, hence is contained in $T_0$. Thus $D$ embeds in $S=Y/Z(Y)$ as a Sylow 2-subgroup, $\Omega$ is the faithful coset action with point stabilizer $B_1=N_S(D)$, and $B_1/D$ is cyclic of order one or seven. The two step orbits are individually preserved by every automorphism of $S$ stabilizing $D$, since each is the only $D$-orbit of its size. Indeed an alternating product of length two has size $Q_A Q_C>\max(Q_A,Q_C)$, with the last two levels already checked separately. Each of the step orbits is also a full $B_1$-orbit. Their translated two-point relations are precisely the $H$-relations, since $Y$ is transitive and the sets of partners of the base point coincide. Products along the alternating words preserve the relations and hence the individual $D$-orbits up to relative length $m-2$. Moreover these first two relations generate a connected graph, because the ambient cells exhaust $\Omega$ and are obtained by composing the step relations. Thus their double cosets with $B_1$ generate $S$. This argument does not require the last two levels to stay unsplit.

Apply [OrbitFlags §2](OrbitFlags.md) with Sylow group $D$, the preserved prefix orbits through $m-2$ and the additional last step to zero in $D/\Phi(D)$. The stabilizer indices for the prefix chain in $D$ have successive ratios $Q_A$ or $Q_C$, by the equality of those orbit sizes with the ambient ones. The last stabilizer has order $Q_A Q_C/h$, at most 16, by (7). Thus every factor in the vector-space flag has dimension at most four. These stabilizers are invariant under the common torus $T_0$, since the representatives normalize that torus, and the action of $B_1$ on the Frattini quotient factors through its cyclic quotient of order one or seven. Both induced automorphism-group terms in §2 are consequently abelian. The remaining simple sections have orders below $2^{16}$ by the linear bound. On the other hand
$$
       |S|\ \ge\ |D|\,|\Omega|\ >\ (2^{12}/8)2^{12}=2^{21}.
$$
This proves (O) for the two reserved rows as well.

## 7. Arithmetic and dependencies

The only input about the half endomorphisms peculiar to their matrix models is their action on signed letters and their square, part of the finite graph-of-quotient calculation in v2 §23. The rest uses the exact weight and coefficient rows, the integral saturation argument, field linear algebra, Sylow conjugacy and the elementary section test. Across all rows the number of absolute steps is at most 120. The common field for the representatives of §2 can be obtained by adjoining roots of at most eight polynomials of degree at most $q-1$ and the splitting fields already specified in [IntegralSaturation](IntegralSaturation.md). Fixed matrices descend by the prescribed power of $F$. The additive fixed-lift calculations in §3 consist of at most three layers and can be performed entirely in matrices over $\mathbb F_q$. Conjugations, intersections and the sequences of cells take place in finite tables, or the bounded extensions just described. The displayed order comparisons and the bound on $q$ in the index theorem of v2 make the construction uniform in the certified simple input. In particular there is no induction on an assertion of classification or on an unbounded family of matrix identities.
