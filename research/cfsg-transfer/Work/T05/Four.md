# T05.F. A central four

Here $A\le Z(P)$ has order four. As in [T05.R](Reduction.md) suppose $G$ simple nonabelian, $P$ nonabelian, no strong embedding, and S for elementary subgroups on strictly smaller simple sections. We prove the alternative (R) there. This proof uses the fixed-plane calculation from [FourKernels](../../HighRank/lifting/FourKernels.md), the spread argument of [FourSpread](../../HighRank/lifting/FourSpread.md) and a normalizer calculation as in [ClosedEight](../../HighRank/outer/ClosedEight.md). A mixed involution in §7 replaces the generation test on a projective line.

## 1. Local alternatives

Use $N,C,L,H_x,U_x,X_x$ as in T05.R. Then $L$ is cyclic of order three by III.1 and oddness. There is an involution of $P-A$. Otherwise the $2$-rank is two and [III.2](../../RankTwo/02-shapes.tex#L623) gives the four Sylow types. The nonabelian dihedral, semidihedral and wreathed groups have no central four (in the wreath product the center is the cyclic diagonal). The unitary exception has strong embedding by [III.3](../../RankTwo/03-exception.tex#L760).

For any $A\le H<G$, put $X=H/O(H)$. By [N1](NormalClosure.md), either $A\triangleleft X$ or there is a unique moving component $J$, simple, containing $A$ and normal in $X$. The possibilities are $\mathrm{PSU}_3(4)$ and $\mathrm{PSL}_2(s)$ with $s\ge5$, $s\equiv3,5\bmod 8$ odd by VI.1.3. Call the projective case with $s>5$ active. In every case except the active case
$$
 O(C_X(a))=O(C_X(A))=1\qquad(a\in A^\#).
 \tag{1}
$$
Indeed an odd normal subgroup in either centralizer centralizes $O_2(X)$ and all nonmoving components, since $A$ centralizes them. For $\mathrm{PSL}_2(5)$ the automorphism group centralizing an inner involution is a $2$-group by the eigenline-pair calculation in [III.8](../../RankTwo/08-four-recognition.tex), with trivial field group. For the unitary row the centralizer in $J$ has a normal Sylow subgroup $Q$ at the unique point of $a$, by II.2. This $Q$ is normal in either indicated centralizer in $X$ by uniqueness inside the corresponding centralizer in $J$. So the odd subgroup centralizes $Q$, and is trivial on $J$ by the root automorphism calculation of T05.N §3. Apply (3) there.

In the active case $X=J C_X(A)$ since the odd automizer of $A$ is already supplied by $J$ and N1 holds. Take the four over the prime field, possible since $s$ has odd field degree, so the prime has the same residue modulo eight. Field automorphisms fix it. The centralizer of the four in $\mathrm{PGL}_2(s)$ is the four itself. An element centralizing one involution preserves its eigenline pair, and commuting with the second, which switches that pair, leaves just two diagonal ratios and their products with the switch. Hence the induced action on $J$ lies in the inner group extended by field automorphisms by III.8. For an active involution $x$ centralizing $A$ (meaning $X_x$ active) write
$$
 \phi_x:H_x\longrightarrow\operatorname{Aut}(J_x)
$$
for this action using left conjugation. A $2$-subgroup through $A$ in $H_x$ acts by inner elements of $A$ by T05.N §3. For $x\in P-A$ active, this gives
$$
 C_P(x)=A\times \ker(\phi_x|_{C_P(x)}),\qquad \phi_x(x)=1 .
 \tag{2}
$$
A three-cycle on $A^\#$ lifts from $J_x$ to $N\cap H_x$ by adjustment over $U_x$.

For $a\in A^\#$ no component can move at $a$ since it would contain the central $a$ and have trivial center. Hence
$$
 H_a=U_a C,\qquad U_a\cap C=V=O(C).
 \tag{3}
$$
Indeed the lift of the normalizer of $A$ gives the product, as the stabilizer of $a$ in $L$ is trivial. A normal odd subgroup of $C$ maps to one in the quotient $H_a/U_a$.

## 2. One coset and the small-centralizer alternative

For any involution $t\in P-A$ put $C_t^0=C_C(t)$, $V_t=O(C_t^0)$. For $x\in tA$ this centralizer is independent of $x$, and for $a\in A^\#$ put $T=C_{U_a}(x)$. Then
$$
 C_{H_a}(x)=T C_t^0,\qquad O(C_{H_a}(x))=T V_t .
$$
In fact $C_t^0$ covers the centralizer of $x$ in $C/V$ by lifting over $V$, using (3), and $C_V(t)\le V_t$. The normal odd kernel of the map to $C_{X_x}(a)$ is $C_{U_x}(a)$. Thus
$$
 C_{U_x}(a)=
 \begin{cases}
 T V_t &\text{if }x\text{ is inactive},\\
 \ker(\phi_x|_{T V_t})&\text{if }x\text{ is active}.
 \end{cases}
 \tag{4}
$$
The first line uses (1). In the second, the kernel has odd image normal under the image of $C_t^0$, which is $C_{X_x}(A)$ by simultaneous lifting, and centralizes $J_x$. Thus it has odd normal image in $X_x=J_x C_{X_x}(A)$ and this image is trivial.

If some coset $tA$ has no active member, on $A\times\langle t\rangle$ use the odd values $U_a V_t$ at $a\in A^\#$ and $U_x$ at $x\in tA$. They are invariant under the eight, with fixed groups agreeing across the parts by (4). On two points of $A^\#$ the common fixed group is $V V_t$ by (3). For $x,xa$ compare both with $a$, since on the group at $a$ their actions agree, and on the group at $x$ the action of $xa$ is that of $a$. Apply I.11.3 on the eight. Thus $U=\langle U_a:a\in A^\#\rangle$ is odd, and $M=U N$ gives (R) by (3) and simplicity.

Henceforth assume every such coset has an active member. We show that at least one active $y$ belongs with $A$ to an elementary subgroup of order sixteen in $P$.

Suppose otherwise. For each active $y$ the complement $Q$ in (2) has unique involution $y$. We have $C_P(y)<P$, since equality would make $A$ a direct factor and [T05.T §1](Three.md) would produce a strongly closed complement isomorphic to $Q$ with a unique involution, impossible by III.1. If $|Q|>2$, $y$ is a square and the unique involution in the subgroup generated by squares of $C_P(y)$, hence characteristic in the centralizer. Normalizer growth in $P$ contradicts this. Therefore $Q=\langle y\rangle$, and centrality of $A$ and the active representatives give
$$
 C_P(x)=A\langle x\rangle\qquad(x\in P-A,\ x^2=1).
 \tag{5}
$$

Put $E=A\langle y\rangle$. The group induced by $N_G(E)$ on $E$ preserves $A$ by strong closure. Its kernel on $A$ consists of translations on $yA$, and is nontrivial by $N_P(E)>C_P(E)=E$. The lifted three-cycle makes this the full group of order four, and the whole image has order twelve. The $2$-part of $C_G(E)$ is eight by conjugating a Sylow through $E$ into $P$ and applying (5) there. Thus a Sylow subgroup of $N_G(E)$ has order $32$. Conjugate it into $P$ (renaming $E,y$), so $S=N_P(E)$ has order $32$. The rotation fixing $y$ may be adjusted through $C_G(E)$ to normalize $S$ since $S C_G(E)$ is normal in $N_G(E)$. Take the odd part $\alpha$ of the result.

The map $S/E\to A$, $sE\mapsto[y,s]$, is an isomorphism equivariant for $\alpha$. For $s\in S-E$ its square belongs to $E$ and is fixed by $s$, hence belongs to $A$. Thus $S/A$ is elementary. Take an $\alpha$-invariant complement to $\langle yA\rangle$ by odd averaging and identify it with $A=\mathbf F_4$ via the commutator. The square map in coordinates $(d,e)\in\mathbf F_4\oplus\mathbf F_2$ is
$$
 (d,e)\longmapsto d(\delta+e).
$$
Indeed the alternating polarization on the complement vanishes since its exterior square is a fixed line and the target has no fixed vector. Hence the square there is linear and commutes with all scalars, while the mixed term is the commutator. The case $\delta=0$ gives an elementary sixteen, impossible by (5). If $\delta\notin\mathbf F_2$, all involutions of $S$ are in $E$, characteristic there. Thus $N_P(S)\le N_P(E)=S$, so $P=S$. The coordinate $e$ detects every conjugate of $y$ in $P$, impossible by transfer to $G$ at $y$ since coset two-cycles contribute zero and there are oddly many fixed cosets. This calculation applies to every such eight having normalizer order $32$ in $P$.

For $\delta=1$ the preimage $T_0$ of $e=0$ is abelian of order sixteen and is precisely $A$ together with elements of order four in $S$. Its square map identifies $T_0/A$ with $A$. Every involution of $S-A$ inverts $T_0$ since $yt$ is an involution for each $t\in T_0$. Put $H=N_P(T_0)$. Every involution $x\in H-A$ fixes $T_0/A$ by squares and hence $T_0\langle x\rangle\le N_P(A\langle x\rangle)$. Both have order $32$ by (5) and the bound of four shears. By the preceding calculation this group also has $\delta=1$, with the same intrinsic $T_0$ since it already contains the twelve elements of order four there. Thus $x$ inverts $T_0$. For $g\in N_P(H)$ take $x=y^g$ and use $S^g=T_0\langle x\rangle$ to deduce $T_0^g=T_0$. This gives $g\in H$, hence $H=P$. The action of $P$ on $T_0$ fixes $A$ and $T_0/A$ pointwise and has image in the elementary group $\operatorname{Hom}(T_0/A,A)$ of shears. Every conjugate of $y$ in $P$ induces the same nonidentity inversion. A functional nonzero there gives the same transfer contradiction. This establishes the claimed sixteen.

## 3. The possible planes in a sixteen

Choose an active $u$ and the elementary sixteen $F$ through $A,u$. By (2) write $F=A\times B$ with $B=F\cap\ker\phi_u$. For every active $x\in F-A$ put $B_x=F\cap\ker\phi_x$, a complementary plane containing $x$.

For $z\in B_x^\#-\{x\}$ the common centralizer $H=C_G(x,z)$ maps onto $C_{X_x}(z)$ and $C_{X_z}(x)$ by odd lifting. Its normal closure $D=\langle A^H\rangle$ maps onto $J_x$ on the first side since $z$ centralizes $J_x$ and $A\le J_x\triangleleft X_x$. Thus $D/O(D)\simeq J_x$. On the other side the image cannot be $A$, a soluble subgroup, or a subgroup of order at most $60$, since $|J_x|>60$ and the kernel on $D$ is odd. If $A$ moves a component there, the image belongs to that component, in the fixed group of the action of $x$ on it. A nontrivial action on a projective component is inner by an involution and has soluble fixed group.

For the unitary possibility, an automorphism fixing $A$ pointwise acts, after a root correction, by a norm-one scalar or this scalar followed by field conjugation $\tau$ on the root plane. Here and later we use the following direct argument from [UnitaryLines §1](../../HighRank/lifting/UnitaryLines.md). After fixing a second point, the additive map on the plane preserves the norm by squares, hence is linear over the small field by polarization and nondegeneracy. A norm-one scalar correction makes it fix $1$, then trace and norm determine its value on a second basis vector up to conjugation. These corrections are realized by unitary projectivities and field conjugation. The remaining map is trivial by T05.N §3. An inner root involution has soluble centralizer. Otherwise after scalar conjugation the involution has form $U(s,h)\tau$ in the coordinates of II.2 with $s=\bar s$ and $h+\bar h=s^2$. Since
$$
 U(v,w)^{-1}\overline{U(v,w)}=U(v+\bar v,\bar v^2),
$$
choosing $\bar v=\sqrt h$ and $w+\bar w=v\bar v$ conjugates it to $\tau$. The fixed isotropic points are the five on the end plane, so its fixed subgroup preserves that plane. The determinant-one unitary plane stabilizer modulo scalars is $\mathrm{SL}_2(4)\times C_5$. Indeed the two-dimensional special group on the hyperbolic ends consists of the determinant-one matrices over $\mathbf F_4$ by the unitary inverse formula, and the remaining norm-one scalar on that plane is compensated on its perpendicular line (squaring is bijective on the odd scalar group). Field conjugation inverts this cyclic factor and fixes the special group, giving order $60$ for the fixed subgroup.

Thus $z$ must be active with $x$ acting trivially on $J_z$. Both groups identify by $D/O(D)$ preserving $A$ and the actions of $H$, and $B_z=B_x$ since both contain $x,z$. The identifications around a plane are the same since each pair of distinct generating points gives its full centralizer. Distinct planes on this list intersect trivially. A second plane is the graph of an isomorphism $B\to A$. The rotation in $J_u$ acting on $A$ and fixing $B$ lifts to $N_G(F)$ by adjustment over $U_u$ matching $F$. Rotating this graph gives three distinct additional planes which, with $B$, cover $F-A$. Thus the set $\mathcal B$ of these planes has size one or four.

## 4. Extending actions and comparing kernels

For $B'\in\mathcal B$ denote by $J(B')$ the identified group. For $x\in F^\#$ and $b\in B'^\#$ the maps $\phi_b$ on $C_{U_x}(b)$ agree on their common fixed group and are $B'$-invariant by §3. Apply VI.9.2 on this four to get
$$
 f_{x,B'}:U_x\to\operatorname{Aut}(J(B')),\quad
 [U_x,B']\le\ker f_{x,B'},\qquad
 f_x=\prod_{B'\in\mathcal B} f_{x,B'},\quad Y_x=\ker f_x .
$$
Here the product is into the direct product. The maps are $F$-equivariant by uniqueness, with action through the projection $F\to A$ along the corresponding $B'$. If $x\in B'$ the coordinate vanishes by taking $b=x$. For $g\in H_x$ fixing one nonzero $b\in B'$, the coordinate is equivariant under $g$ with action $\phi_b(g)$ by $U_x=[U_x,b]C_{U_x}(b)$. Hence $g$ preserves $Y_x$ if it fixes a nonzero vector of each plane. Also $f_x=f_z$ on $U_x\cap U_z$ by four generation using $B'$ separately in each coordinate.

Fix $t\in F-A$. Each $B'$ has a unique member $b_{B'}$ in $tA$. On $V_t$ define
$$
 f_t^0=\prod_{B'}\phi_{b_{B'}}|_{V_t},\qquad V_t^*=\ker f_t^0.
$$
Its values are fixed by $F$ since $V_t\le C$ and the $F$ action in each coordinate is by $A$. Its restriction to $V_t\cap U_x$ agrees with $f_x$ by the choice of $b_{B'}$. We claim for $a\in A^\#$ and $x\in tA$
$$
 C_{Y_x}(a)=C_{Y_a}(x)V_t^* .
 \tag{6}
$$

Use $T=C_{U_a}(x)$ as in §2. For $h=pv\in C_{U_x}(a)$ with $p\in T$, $v\in V_t$, we have
$$
 f_x(h)=f_a(p)f_t^0(v).
 \tag{7}
$$
The right side defines a homomorphism on $T V_t$. Indeed agreement on the intersection gives well-definedness, and equivariance follows coordinate by coordinate from $V_t$ normalizing $T$ and fixing each $b_{B'}$. To compare with $f_x$ use four generation on the odd $B'$-invariant $C_{U_x}(a)$ in that coordinate. For an element fixed by $b\in B'^\#$ choose both factors fixed by $b$ by parity on the odd fiber of decompositions. Then $\phi_b$ supplies the value on $p$, and on $v$ its value agrees with $\phi_{b_{B'}}$ by §3. This proves (7).

If (7) is trivial then $f_a(p)$ is $F$-fixed, so it has a lift $p_0\in C_{U_a}(F)$ by parity. By (3), $p_0\in C_V(t)\le V_t$. Hence $p p_0^{-1}\in C_{Y_a}(x)$ and $p_0 v\in V_t^*$. Conversely these factors lie in $C_{U_x}(a)$ by (4), since in the active case the coordinate at $B_x$ is the action at $x$. Equation (7) proves (6).

## 5. Odd completion on each eight

For $t\in F-A$ use on $A\langle t\rangle$ the odd groups
$$
 Y_a V_t^*\quad(a\in A^\#),\qquad Y_x\quad(x\in tA).
$$
They are well-defined and invariant under the eight since $C_t^0$ normalizes each $Y_a$ by §4 and $V_t^*$ is $F$-invariant. The fixed groups across the two parts agree by (6). The groups $C_{Y_a}(A)=V\cap Y_a$ are independent of $a$ by (3) and equality of maps on intersections, giving balance on $A^\#$. In these products $V_t^*$ centralizes $A$, so taking the indicated fixed subgroups just takes fixed points on $Y_a$. For $x,xa$ compare both with $a$ as in §2. By I.11.3 the completion $W(t)$ is odd, and generation by $A$ gives
$$
 D_0=\langle Y_a:a\in A^\#\rangle,\qquad W(t)=D_0 V_t^*,\qquad D_0\triangleleft W(t).
 \tag{8}
$$
In particular $D_0$ is independent of $t$, and $A$ acts trivially on $W(t)/D_0$.

We prove $D_0\triangleleft U$ for $U=\langle U_a:a\in A^\#\rangle$. Fix $h\in C_{U_a}(B')$ for $B'\in\mathcal B$. For $v\in B'^\#$ use (8) with $t=v$. Then
$$
 [Y_v,a]\le C_{D_0}(v)\le Y_v.
$$
The first inclusion follows from $A$ acting trivially on the quotient in (8), the second from the centralizer equality in I.11.3. The element $h$ preserves $Y_v$, since it centralizes $\langle B',a\rangle$ which meets every other plane nontrivially. It therefore preserves $[Y_v,a]$ and
$$
 [C_{Y_v}(a),h]\le Y_v\cap U_a\le Y_a\cap C_G(v)
$$
by normality of $U_a$ in $H_a$ and equality on intersections. Decomposing $Y_v=[Y_v,a]C_{Y_v}(a)$ gives $[Y_v,h]\le C_{D_0}(v)$, so $h$ normalizes $C_{D_0}(v)$. Four generation under $B'$ gives normalization of $D_0$.

These elements and $Y_a$ generate $U_a$. To see this let $Z=f_a(U_a)$ and choose $a'\in A^\#-\{a\}$. Each component of $Z$ is the image of $C_{U_a}(b)$ for $b\in B'^\#$, by the displacement formula. It centralizes $a$ on $J(B')$ and is odd. By §1 it lies in the odd rotation subgroup of the projective involution centralizer extended by the field group. Indeed it lies in the torus normalizer extended by the field group fixing the four over the prime field, and the quotient by the torus and fields has order two. The element $a'$ inverts the rotations and centralizes those field elements. Thus $[Z,a']$ lies in the product of odd cyclic rotation groups. The fixed subgroup $C_Z(a')$ is fixed by all of $F$, since the action in each coordinate is by $A$ and $a$ already acts trivially. This gives $[Z,F]=[Z,a']$ using $Z=[Z,a']C_Z(a')$ and invariance of the former subgroup under $F$.

On each nontrivial rotation coordinate the sign has kernel $\langle B',a\rangle$. These hyperplanes are distinct since a three-space cannot contain disjoint planes. Averaging on the odd abelian $[Z,F]$ over each such hyperplane therefore isolates the corresponding coordinate, killing every other one by inversion. The fixed lifts come from $C_{U_a}(B')$ by parity, and those of $C_Z(a')$ already come from $C_{U_a}(F)$. This proves generation and $D_0\triangleleft U$.

## 6. The spread cannot generate the ambient group

If $U=G$, simplicity forces $D_0=1$, so each $f_a$ for $a\in A^\#$ is injective. A single plane $B$ would centralize all $U_a$ by the displacement property, impossible. Thus there are four planes covering $F-A$. For $B'\in\mathcal B$ let $T_{a,B'}$ be the subgroup of $[U_a,A]$ supported on that coordinate alone. By §5
$$
 [U_a,A]=\prod_{B'\in\mathcal B}T_{a,B'}
$$
is abelian with the indicated signs, since $[Z,A]=[Z,a']$. Every factor is nontrivial. For $b\in B'^\#$ lift a nonidentity odd rotation of $C_{J_b}(a)$ through $U_b$ into $H_a\cap H_b$. Such rotations exist since $(s-\epsilon)/4>1$ where $\epsilon=1$ or $-1$ according to $s\bmod4$. The commutator with $a'$ lies in $C_{U_a}(b)$ by (3) and still acts nontrivially on $J_b$ by inversion and oddness. A second commutator puts it in $[U_a,A]$, and coordinate isolation proves the assertion.

Choose distinct $a,a'\in A^\#$ and distinct $B',B''\in\mathcal B$, with $h\in T_{a,B'}$, $k\in T_{a',B''}$. The two hyperplanes $\langle B',a\rangle,\langle B'',a'\rangle$ meet in a plane disjoint from $A$ which intersects each of $B',B''$ in a line. Its third nonzero vector $x$ lies in another active plane, and centralizes $h,k$. Both act trivially on the coordinate $B_x$. By (4) both lie in $U_x$. Their images under $f_x$ have disjoint supports by the intersection property, so $[h,k]\in Y_x\le W(x)=V_x^*\le C$ by (8). Hence $a$ fixes $[h,k]$. Since it centralizes $h$ and inverts $k$,
$$
 [h,k]=[h,k^{-1}]=([h,k]^{-1})^{k^{-1}}.
$$
The element $k$ of odd order cannot induce a nontrivial inversion and the commutator lies in the odd group $U_x$. Thus it is trivial.

For each plane put $D_{B'}=\langle T_{a,B'}:a\in A^\#\rangle$. These four groups are nontrivial and commute pairwise. Their product is generated by all $[U_a,A]$ and normalized by $V$ since $V\le U_a\cap C$ for every $a$. But $U_a=[U_a,A]V$ by (3). Thus the product is normal in $U=G$, hence equals $G$, impossible since each factor would then be normal. This proves $U<G$.

## 7. Conclusion

The group $M=U N$ is proper, since $N$ preserves $U$ and $N<G$, and $H_a\le M$ by (3). Apply §1 to $M/O(M)$. If inactive, every $U_a$ maps trivially by (1) since $H_a$ maps onto the corresponding centralizer. Thus $U\le O(M)$ and $A O(M)$ is normal, giving (R). If active, the action of $P$ on that projective factor gives a retraction onto $A$ by (2)'s argument. Apply [T05.T §4](Three.md) in its four-group version. A strongly closed complement comes from averaging, mixed odd cores are in $M$ by four generation, and all required transporters are in the $H_a$. The resulting contradiction rules out the active case.

The rank-two argument never completes three values on a four by an assumption of balance alone. Each application of I.11.3 used an actual eight. The ambient groups at involutions and at the final proper $M$ have smaller order than $G$, so their moving simple quotients are within the induction in T05.R. In a table of order $m$, the supplementary plane lists use sixteen vectors, the Sylow normalizer test uses a subgroup of order $32$ whenever reached, and all action extensions use at most four targets of order at most $m^m$. The remaining chains and operations have the bounds of T05.N and T05.R.
