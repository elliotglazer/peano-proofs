# A fixed hyperplane in the primitive action

We give a variant of [Primitive](Primitive.md) in which one extra dimension of displacement is allowed. It will handle the kernel of an inversion action in the remaining case of [OneLine](OneLine.md). Binary modules may have trivial composition factors.

## 1. Statement

Use $X,T,R,M,C,Y,W,D,\bar Y$ of [Primitive, §1](Primitive.md), including the bounds on odd ranks, cyclic Sylow at three and the proper-section catalogue. Use all its hypotheses **except** (1) there. Let $V$ be a binary $Y$-module with action kernel contained in $D$. Suppose
$$
      B\triangleleft W,\qquad B\text{ elementary abelian of rank }k\ge3,
                   \qquad d_V(B)\le k+1.                             \tag{1}
$$
Then
$$
       Y=\operatorname{SL}_2(q)\rtimes\Gamma,\quad
       W=W_0\rtimes\Gamma,
                    \qquad q=2^n,\quad n\ge3 .
$$
Here $W_0$ is the translation group and $\Gamma$ is a cyclic 2-group of field automorphisms, possibly trivial. If $3\nmid|M|$ then $n$ is odd and $\Gamma=1$. In every case
$$
                      (V^*)^M=(V^*)^X.                              \tag{2}
$$
In particular a hyperplane of $V$ preserved by $M$ must be preserved by $X$.

## 2. Rechecking the catalogue with (1)

The core and primitive-socle computations in [Primitive, §§2–3](Primitive.md) apply before the offender tests. If the socle has an elementary abelian minimal normal subgroup, $W$ acts faithfully and irreducibly on an odd-characteristic space of dimension at most two. This contradicts the three independent commuting signs from $B$. Thus $\bar Y$ has socle a product of one or two isomorphic nonabelian simple factors, lifted to a perfect central extension by $D$. Any factor has cyclic Sylow at three, since this holds in $X$ and hence in all subgroups and quotients thereof. If its order is divisible by three there is only one factor. If it is prime to three, $Y$ itself has order prime to three, since the odd central kernel has no three by [Socle, §3](../../B6/Socle.md), and the quotient over the perfect subgroup is a 2-group. The image on $V$ then has order prime to three and trivial 2-core. For the latter, a normal 2-subgroup would map trivially to $\bar Y$ by its socle structure, and the remaining kernel is odd. By [ThreePrime](ThreePrime.md) and [Binary](Binary.md) we get $d_V(B)\ge2k$, impossible.

We specify the uses of the existing catalogue calculations to ensure that the strict offender bound is never imported. In the following references to the [Unique, §4 table](../quasithin/Unique.md), we retain the odd sectional-rank, sign, irreducible action and paired overgroup tests. Their proofs use precisely the hypotheses above the displacement test, as checked in [Lie-review, L1–2](../quasithin/Lie-review.md). These remove the higher linear and unitary dimensions, the classical rows 2–5 except $B_2$ at even $q$, the integral rows 6–12 including their even rank-two cases, the odd Ree groups and both last rows. The needed references in that audit are L5–6 for the classical exclusions and L11–14 for the exceptional rows. In particular the even $G_2$, triality, last twisted row and Tits cases use incompatible proper overgroups of a Sylow group, not a lower bound on the binary displacement. For $B_2$ at even $q$ the symplectic model in [Classical, §4](../../B6/Classical.md) contains two commuting determinant-one groups on the orthogonal pair of alternating planes. Each contains the matrix of order three with rows $(0,1),(1,1)$, ruling out cyclic Sylow at three. In the alternating tag the two disjoint three-cycles already remove every degree at least six, and $A_5=\operatorname{SL}_2(4)$.

For the sporadic indices take the tests of [Sporadic-review, S2–5 and S7–9](../quasithin/Sporadic-review.md), all independent of displacement. In S6 [SmallActors, §§2–3](../../B6/SmallActors.md) proves all automorphisms inner and 2-rank at most two in the $M_{11}$ row. In the $J_1$ row it proves all automorphisms inner, 2-rank at most three and displacement at least nine on each involution in the stated action. These bounds apply also to the lifts in $Y$ with kernel on $V$ contained in $D$. Neither row permits (1).

Here are the remaining small dimensions.

* For $\operatorname{PSL}_2(p^f)$ with odd $p$, [OddLinear, §§1–2](../../B6/OddLinear.md) gives $f\le2$ and elementary rank at most two in the projective linear subgroup of the automorphism group. Thus $f=2$, $k=3$, and $B$ contains a projective linear involution. Then $q=p^2$ and that involution inverts an element of order $(q+1)/2$ on the module, in the sense of the lift calculation there. By their (43), $(q+1)/2<32$. The value nine has noncyclic Sylow at three. At $25$ the inverted order thirteen costs at least six in displacement. At $49$ the inverted order 25 costs at least ten, since a primitive eigenvalue occurs and the order of two modulo 25 is twenty ($2^{10}=-1$, $2^4\ne1$). These costs exceed $k+1=4$.
* In the linear and unitary dimension-three rows at odd $q$ only prime fields remain by the elementary parameter test of [Classical, §3](../../B6/Classical.md). At three the noncyclic unipotent Sylow rules them out. For $p\ge5$ the rank bounds of [OddThree](../../B6/OddThree.md) give $k=3$ and an inner involution in $B$. Its displacement is at least $(p^2-1)/2$ or $(p-1)^2/2$ respectively, by §§1,4 there. Both exceed four.
* In the same dimension at $q=2^n$, use [EvenThree, §§1–4](../../B6/EvenThree.md). Write $\epsilon=1,-1$ respectively. If $3\mid q-\epsilon$, the order-three diagonal subgroup modulo scalars and a coordinate three-cycle give an elementary abelian group of order nine. Explicitly the diagonal tuples of third roots with product one have order nine, include the three scalar tuples and are normalized by the cycle. Its image of order three acts trivially on their quotient of order three and is not in that quotient. So in the linear row $n$ is odd and in the unitary row $n$ is even.
* In the even linear case $n\ge3$ ($q=2$ is omitted, or use the degree-seven linear identification in EvenThree). The group $W$ contains a graph component by the two overgroups in [EvenThree, §2](../../B6/EvenThree.md). The inner Sylow group $U_0$ is upper unitriangular. The quotient $W/U_0$ has order two since the diagonal outer group is odd and $n$ is odd. The subgroup $B\cap U_0$ is nontrivial and is normal in $W$. It is therefore contained in $Z(U_0)$ of order $q$. Indeed it lies in one of the two elementary groups cut out by the first or second adjacent entry vanishing, since their union contains every involution. The graph component interchanges those groups. Thus $k\le n+1$. Every nontrivial inner involution has displacement at least $2n$ by (44) of EvenThree and the dual constituents there. This exceeds $n+2$.
* In the even unitary case $W$ lies in $U_0\rtimes\Gamma'_2$ where the latter factor is the 2-part of the field group on the quadratic extension. The involutions in $U_0$ lie in $Z(U_0)$ of order $q$. If $B$ contains an outside involution $e$, its effect on $U_0/Z(U_0)$ is $x\mapsto x^q$. In particular $[U_0,e]\not\le Z(U_0)$, impossible as $B$ is normal in $W$ and $B\cap U_0\le Z(U_0)$. Thus $k\le n$ and the displacement of any nonidentity member of $B$ is at least $2n$ by [ThreeModules, §4](../../B6/ThreeModules.md), again impossible.

## 3. The hyperplane

Only the even two-dimensional group remains. By [Socle, §§3–4](../../B6/Socle.md) the odd central kernel is trivial and $Y,W$ have the asserted forms. The case $q=4$ has elementary rank at most two since the outside field component fixes only two translations, so $n\ge3$. The extended point stabilizer contains $W$, hence its inverse image is contained in $M$. Since $Y$ acts doubly transitively on the line this stabilizer is maximal, and equality follows. If $3\nmid|M|$, the torus of order $q-1$ gives $n$ odd, as asserted.

For an $M$-fixed vector $\lambda\in V^*$ there is a $Y$-equivariant map from the permutation module on the projective line sending one basis vector to $\lambda$ and its translates to their corresponding translates. This module splits as constants plus augmentation, since $q+1$ is odd. The augmentation module is simple already on the determinant-one subgroup. Indeed the translations have just a one-dimensional fixed space in the augmentation module, the sum of the vectors at the $q$ affine points. Every nonzero submodule contains this line by the 2-group fixed-vector argument. Its translates span by subtracting two such sums to obtain each difference of two basis vectors. This is the characteristic-two version of the argument in [wr-borel, §2](../../RankResearch/wr-borel.md).

If $\lambda$ is moved by $Y$, the augmentation module thus embeds in $V^*$. Dualizing gives a quotient of $V$ isomorphic to augmentation, since that summand is nonsingular for the dot product. Let $j=r_2(B\cap W_0)\ge k-1\ge2$. On the affine points this subgroup has $q/2^j$ orbits. Thus the fixed-space codimension on augmentation is $q-q/2^j$. The codimension on $V$ for $B$ is at least this large. But
$$
          q-q/2^j\ge 3\cdot2^{n-2}>n+2\ge k+1
$$
since $n\ge3$ and $k\le n+1$. This proves (2).

## 4. Application to the index-two kernel

Use the hypotheses and notation of [IndexTwo](IndexTwo.md). By [OneLine](OneLine.md) we have $A=\Omega_1 Z(T)$. The group $P$ centralizes $A$, since $t$ fixes $A$ and $[P,t]=P$. Thus $N_G(A)\le H$ and $T$ is Sylow in $G$. Choose any $X$ minimal outside $H$ over $T$ inside a maximal escaping 2-local, possible by [Primitive, §4](Primitive.md). Put
$$
        R=O_2(X),\qquad E=\langle A^X\rangle\le\Omega_1 Z(R).
$$
The inclusion follows since $A$ centralizes $R$ and $C_X(R)\le R$. The group $X$ acts on $E$ with kernel contained in $C=\operatorname{core}_X(X\cap H)$, since $N_G(A)\le H$. Thus $T/R$ acts faithfully.

**Claim.** $E\le U$.

Suppose $e\in E\setminus U$. Then $T=RU$ and $E_0=E\cap U$ is a hyperplane of $E$, normalized by $M=X\cap H$ since $U=T\cap K$. Every $E_0^p$ for $p\in P$ is an elementary abelian normal subgroup of $U$. We show for some $p\in P$ that
$$
                B=E_0^p R/R\triangleleft T/R
$$
satisfies (1) on $E$. Normality follows already from $T=RU$.

Work on $V_0=U/\Phi(U)$, where $e$ has the action of $t$. The image of $E_0$ contains $[V_0,e]$ since $[U,e]\le E_0$. On extending to $\mathbf F_4$ choose three independent weights of $\Omega_1(P)$ in $V_0$, as in [IndexTwo, (3)](IndexTwo.md). Choose $p\in\Omega_1(P)$ with all three values nonidentity by independence. In each pair of inverse weight spaces take a nonzero vector $v$ of the first weight. Then $v+v^e\in[V_0,e]$ and its $p$-translate is moved by $e$, because the two scalars are distinct. These three displacements are independent since they occur in different pairs. By equality of dimensions under extension of scalars we obtain
$$
                |E_0^p:C_{E_0^p}(e)|\ge8,\qquad k=r_2(B)\ge3,
$$
the latter since $R$ centralizes $E$.

Conjugation by $t$ preserves $E_0$ and interchanges $E_0^p$ with $E_0^{p^{-1}}$. Subsequent conjugation by $p$ therefore interchanges $E_0$ and $E_0^p$ as subgroups. Consequently
$$
     d_E(B)\le1+d_{E_0}(E_0^p)
              =1+d_{E_0^p}(E_0)\le1+k,
$$
again because $R$ centralizes $E_0$. Here both subgroups act by conjugation on each other by their normality in $U$. We have proved (1). But the hyperplane $E_0$ is $M$-invariant, so (2) makes it $X$-invariant. As $A\le E_0$ and $A$ generates $E$ by $X$-conjugation, this contradicts $E_0<E$. This proves the claim.

## 5. Checks

No claim concerning the largest elementary subgroups of $T$ entered §4. In particular the containment $J_T\le U$ is unnecessary. The symmetry on the two subgroups uses a $t$ normalizing $P$, whereas the involution $e$ need agree with $t$ only in its action on the Frattini quotient. A rank-two $P$ would not give three independent weights. Numerically, at $q=8$ and $j=2$ the affine-orbit computation gives codimension six, already exceeding the upper bound five. At $q=4$ the orbit estimate alone would not suffice with that upper bound, which explains the separate elementary rank check.

The catalogue arguments used here are the actual displacement inequalities or rank and overgroup exclusions linked in §2. No classification of near extremal binary modules is assumed. The augmentation substitutions, hyperplanes and fixed-space tests are all on finite spaces, with the same bounds as in [Primitive](Primitive.md) and the linked computations.
