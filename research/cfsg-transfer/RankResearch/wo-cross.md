# Wreathed Sylow groups. An odd Sylow subgroup away from the defining characteristic

We prove a local component assertion one prime at a time. Its use for the field quotient is given in [the field argument](wo-field.md). The idea of comparing two normalizers of Thompson centers is from the Alperin–Brauer–Gorenstein argument, as seen in the pinned [local setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ABGTheoremB/Setting.lean) and [the two competing Sylow normalizers](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ABGTheoremB/V2.lean). Here we need only a centralizer conclusion. We obtain it by keeping one subgroup over an $r$-core and one explicit torus in view, including when $r$ divides the field degree. No identification of the field quotient with the trivial group is assumed.

## 1. Statement

Use [the wreathed two-cover assertion](ws-cover.md) and its hypotheses. Let $S=B\rtimes\langle t\rangle$, $B=C_m^2$, $E=\Omega_1(B)=\langle z,y\rangle$, where $z$ is the central involution of $S$ and $m\ge4$. For every involution $i$ write $H_i=C_G(i)$, $O_i=O_{2'}(H_i)$ and $\pi_i:H_i\to H_i/O_i$. Write $H=H_z$, $O=O_z$, $\pi=\pi_z$. Assume $q=p^f>9$, $h=\delta q\equiv1\bmod4$, $m=(q-\delta)_2$, $k=(q-\delta)/m$. Use
$$
         H/O=Y\rtimes\Gamma,\qquad
         Y=J/C_k,\qquad L\cong\operatorname{SL}_2(q)
$$
with $J$ the linear or unitary plane group, as detailed in [the plane model](w-local.md). The group $\Gamma$ is an odd cyclic group of field automorphisms. Write $Z=Z(Y)$ for its scalar 2-group. By [the normal-subgroup observation](wo-quadratic.md#1-two-kinds-of-quotients) a normal subgroup of $Y\rtimes\Gamma_0$ for $\Gamma_0\le\Gamma$ either contains $L$ or lies in $Z$.

**Theorem.** If $r\ne p$ is an odd prime and $P\in\operatorname{Syl}_r(O)$, then
$$
                            \pi(C_H(P))\ge L .
\tag{1}
$$
The theorem uses the odd-order theorem, [isolated involutions](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md), the abelian Sylow exclusion for perfect groups, and the two-cover assertion. In particular it includes the smaller-section hypotheses used to prove that assertion.

Suppose (1) fails. This failure is independent of the choice of $P$ by conjugacy in $O$. Necessarily $P\ne1$. Write $d(T)$ for the intersection of the abelian subgroups of largest order in an $r$-group $T$. We will find two Sylow $r$-subgroups $T$ of $G$ for which $N_G(d(T))$ is respectively nonsolvable and solvable. The groups must be conjugate, giving the contradiction.

We use the following elementary observation in both constructions. In a nonempty family of subgroups $X$ of $G$, suppose each $X$ admits $T\in\operatorname{Syl}_r(X)$ with $N_G(d(T))$ again in the family. Choose $X$ of largest $r$-part of its order. Then $T$ is Sylow in $G$. Otherwise its normalizer in a larger $r$-subgroup is larger and normalizes $d(T)$ by characteristicity, contradicting maximality. In our two constructions $T\ne1$ throughout, so these normalizers are proper by simplicity.

## 2. The family covering the plane group

Fix an $S$-invariant Sylow $r$-subgroup $P$ of $O$, which exists by odd size of the Sylow set. We shall be free to choose a particular such $P$ in §5. Consider the proper subgroups $X<G$ with
$$
 S,P\le X,\qquad O_{2'}(X)\ne1,\qquad \pi(C_X(z))\ge Y .
\tag{2}
$$
One is $H$ itself. Put $R=O_{2'}(X)$. The involution $z$ is isolated in $X$. Another commuting conjugate would give a second covered layer by conjugation, contrary to the two-cover assertion. Hence $X=R C_X(z)$ by the isolated involution theorem, using conjugacy of the involution lifts in $\langle z\rangle R$. This implies
$$
       C_R(z)=O\cap X,\qquad X/R\cong Y\rtimes\Gamma_0
                                  \quad(\Gamma_0\le\Gamma).
\tag{3}
$$
Indeed the odd normal subgroup $C_R(z)$ of $C_X(z)$ has trivial image by the normal-subgroup observation. Conversely $O\cap X$ is normal in $C_X(z)$, and its image in $X/R$ is therefore normal and odd. In particular $P\le R$.

Put $U=O_{r'}(R)$ and use bars modulo $U$. Since $\bar R$ is solvable of odd order with trivial $r'$-core, its Fitting subgroup $V=O_r(\bar R)$ is self-centralizing in $\bar R$. We claim that
$$
                  C_{\bar X}(V)\bar R/\bar R\le Z .
\tag{4}
$$
Let $D=C_{\bar X}(V)$. It is normal and $[D,\bar R]\le D\cap\bar R=Z(V)$, central in $D$. It follows that $D'$ centralizes $\bar R$. Indeed the difference of each member of $D$ under conjugation by a fixed element of $\bar R$ gives a homomorphism into the central subgroup $Z(V)$.

If (4) failed, $D'$ would still project onto a subgroup containing $L$, by perfection. Take its preimage in $X$. Each coset of its intersection with $R$ in this preimage is $z$-stable since $zR$ is central in $X/R$, and has odd size. Hence it has a representative $x$ centralizing $z$. Then $x\in C_X(z)$ acts trivially on $C_R(z)$ modulo $C_U(z)$. In particular $P^x\le P C_U(z)$, and a further adjustment in $C_U(z)$ sends $P^x$ to $P$. This changes neither the image under $\pi$ nor the action modulo $U$. Since $P$ injects modulo $U$, the adjusted element centralizes $P$, contradicting failure of (1). This proves (4).

The subgroup $D$ is abelian, since $D\cap\bar R=Z(V)$ is central in it and $D/(D\cap\bar R)$ is cyclic by (4). Thus $D=Z(V)\times D_2$ with $D_2$ a normal 2-group. In fact
$$
                         O_{r'}(\bar X)=D_2 .
$$
The left side centralizes $V$ by coprime normality, hence lies in $D_2$, and the reverse containment is immediate. In particular, with $W=O_{r'}(X)$ we have $W/U=D_2$. In $X/W$ the image of $V$ is self-centralizing since $[\bar x,V]\le D_2$ implies $[\bar x,V]\le D_2\cap V=1$. Thus $X/W$ satisfies (4) of [the quadratic note](wo-quadratic.md) because its $r$-core contains the image of $V$.

Choose an $S$-invariant Sylow $r$-subgroup $T_0$ of $R$ containing $P$, and extend it to $T\in\operatorname{Syl}_r(X)$. For the invariant extension, take an $S$-invariant $r$-subgroup maximal among those containing $P$. Unless it is Sylow, the quotient of its normalizer by it has nontrivial $r$-part and has an $S$-invariant Sylow subgroup by odd size. Its preimage contradicts maximality. This argument will be used again.

By [the quadratic action and normalizer formula](wo-quadratic.md), $W d(T)\triangleleft X$ and $X=W N_X(d(T))$. The image of $W d(T)$ modulo $R$ is solvable and normal, so lies in $Z$ by §1. Thus $d(T)\le R$. In particular
$$
                   d(T)=T_0\cap W d(T)
$$
since $T_0=T\cap R$ and $W$ has order prime to $r$. Consequently $S$ normalizes $d(T)$. Also $W=U(W\cap S)$ since $W/U$ is a 2-group and $S$ is Sylow at two in $X$. Hence $X=U N_X(d(T))$. Each $z$-fixed coset modulo $U$ has a $z$-fixed representative in $N_X(d(T))$, by the odd size of its intersection with this normalizer. It follows that $C_{N_X(d(T))}(z)$ still maps onto $\pi(C_X(z))$, since $C_U(z)\le O$. The full normalizer $N_G(d(T))$ contains $P\le T$ and $S$, and its odd core contains $d(T)\ne1$. It is in (2). This closes the first family.

## 3. A torus criterion for the other family

Put $C=C_G(E)$ and $K=O_{2'}(C)$. Let $A_i=C_{O_i}(E)$ for $i\in E^\#$. By [the centralizer lift](ws-cover.md#1-recovering-a-full-base-from-two-layers),
$$
 C=K\rtimes B,\qquad
 K/A_i=T_i\rtimes\Gamma,\qquad |T_i|=k,
\tag{5}
$$
where $T_i$ is the cyclic odd part of the diagonal torus in $Y_i$. We use $T_i$ for a subgroup in the quotient. To see the indicated action and splitting, take the projective involution over the prime field with a trace-zero matrix of square $-I$ in rational projective coordinates. Its eigenlines are rational for $\delta=1$ and exchanged by the field involution for $\delta=-1$. Every odd field subgroup fixes this projective involution, and, on a diagonal-coordinate involution lift, a field element of odd order cannot interchange the two involution lifts differing by the central involution. More explicitly the canonical field subgroup fixes the scalar 2-group, so acts by translations on any such central 2-fiber and hence trivially there. It therefore supplies an odd field complement. On the eigenvalue ratio of an element of $T_i$, the generator corresponding to $x\mapsto x^b$, $q=b^g$, $g=|\Gamma|$, acts by exponent $\delta b$ up to reversal of the generator. In the nonsplit case the two eigenlines interchange under the $b$-power map, causing the minus sign. Equivalently this is the calculation in [the field-action note](ws-layer.md#3-field-actions), which depends only on the plane quotient for this exponent.

For $g=1$ let $T_i^0=T_i$. For $g>1$ let $T_i^0=[T_i,\Gamma]$. Write $\gamma_i:K\to\Gamma$ for the natural projection and $K_0=\bigcap_{i\in E^\#}\ker\gamma_i$, which is normal in $N_G(E)$ by equivariance of the field kernels. Equivalently the kernel is the inverse image of the plane subgroup, generated by the 2-elements of $H_i/O_i$. We have
$$
 T_i^0\le \pi_i(K_0),\qquad
 n=m|T_i^0|=
 \begin{cases}
   q-\delta & g=1,\\
   m(q-\delta)/(b-\delta)& g>1 .
 \end{cases}
\tag{6}
$$
For $g>1$ use $K'\le K_0$ and the image of $K'$ in (5). The formula follows from $|C_{T_i}(\Gamma)|=(b-\delta)/m$, since $(q-\delta)/(b-\delta)$ is odd. In both cases
$$
                      n>3(\sqrt q-1),\qquad n>5 .
\tag{7}
$$
For $g=1$ use $q>9$. For $g>1$ use $g\ge3$ and $n\ge4(q-1)/(q^{1/3}+1)$. These inequalities are equivalently comparisons of positive integers after clearing powers.

We need the following subgroup observation. A subgroup of $\operatorname{PGL}_2(q)$ containing a subgroup of the diagonal projective torus of order $n$ as in (7) and an element interchanging its two eigenlines either preserves that pair or contains $\operatorname{PSL}_2(q)$. The torus may be split or nonsplit.

Let $F$ denote the subgroup under test. Count fixed points on the projective line over the quadratic extension. Every nonidentity element fixes two points except a nonidentity unipotent, which fixes one rational point. If $p\nmid |F|$, each point stabilizer is cyclic by injection into the multiplier group. For the orbits with stabilizer orders $a_j>1$, counting fixed points gives
$$
                     \sum_j(1-1/a_j)=2-2/|F|.
$$
Two orbits give a common fixed pair. With three orbits the smallest order must be two and the second at most three. The case of second order three forces the largest order at most five, impossible by the given torus. Thus the orders are $2,2,|F|/2$. The two points with stabilizer of order greater than two form a preserved pair and are exactly the two fixed by our torus. No other orbit counts are possible.

If $p\mid |F|$, a Sylow $p$-subgroup is the translation subgroup in a rational point stabilizer. Indeed it fixes a rational point by orbit counting and the multiplier group is prime to $p$. All points with stabilizer divisible by $p$ form a single orbit, by taking Sylow groups containing the nontrivial unipotents. Write $c$ for its length and $s d$ for a point stabilizer order, $s>1$ the translation order and $d$ the multiplier order. There is no common fixed point of $F$ because of the torus and the swap. Thus $c>1$. If $s=q$ then full translations at two different points generate the special projective group. Otherwise the multipliers preserve a nonzero proper additive subgroup and the subfield they generate is proper. Hence $d\le\sqrt q-1$.

The number of nonidentity unipotents is $c(s-1)$. Subtracting the stabilizer contributions at the $c$ points, the total contribution of all other orbits divided by $|F|=csd$ equals
$$
                      1-\frac{s-2}{sd}-\frac{2}{csd}<1 .
$$
Thus at most one further orbit has nontrivial stabilizers. If it exists their common order is $sd/(s-2+2/c)\le3d$ since $s\ge3$. A cyclic prime-to-$p$ subgroup fixing a point of the original orbit has order at most $d$. Considering either fixed point of the given torus now contradicts (7). This proves the observation.

## 4. Solvability forced by the torus and the three involutions

Consider a proper subgroup $X<G$ satisfying
$$
 S\le X,\quad O_{2'}(X)\ne1,\quad
 N_X(E)\text{ induces }S_3,\quad
                  \pi(C_X(E))\ge T_z^0 .
\tag{8}
$$
We show that $X$ is solvable and, for $R=O_{2'}(X)$, that
$$
       C_X(z)/C_R(z)\cong S,\qquad
       BR/R\triangleleft X/R,\qquad X/BR\cong S_3 .
\tag{9}
$$

Apply §3 to the projective image of $\pi(C_X(z))\cap Y$. It contains the diagonal subgroup of order $n$ by (6), using the projective image of $B$ for the 2-part. The swap comes from $t\in S$. If this projective subgroup contained the simple projective group, the preimage in $\pi(C_X(z))$ would contain $L$. Indeed the full inverse image in $Y$ of the simple projective group is $LZ$, and a subgroup projecting onto it modulo $Z$ contains $L$ by taking commutators. Conjugating by $N_X(E)$ would give two covers, impossible. Thus the projective subgroup preserves the diagonal pair. Its full semilinear normalizer also preserves the pair, since every projective element there of order greater than two in the given subgroup fixes exactly that pair individually. Here the projective subgroup contains the element of order $n>5$, and outside the rotation torus all members of the pair stabilizer have projective order two.

Consequently $\pi(C_X(z))$ normalizes $\pi(E)$. Indeed on the projective plane the involution fixing the two lines individually is unique. A conjugate of its involution lift must be one of the two lifts differing by the central involution, since the kernel is cyclic of 2-power order and central. In the full normalizer of $\pi(E)$ the centralizer has index two, and has a normal odd complement to the 2-group $\pi(B)$ by (5). That complement is characteristic in the centralizer and therefore normal in the normalizer. Since $C_X(z)$ contains $S$, taking preimages shows
$$
                         C_X(z)=O_{2'}(C_X(z))S .
\tag{10}
$$

The fusion calculation [for wreathed Sylow groups, §§1 and 3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) applies to $X$ as far as the list of possible contributors. Apart from the base $B$, the only possible extra fusion comes from the subgroup $V=\langle Z(S),y,t\rangle$ or its $S$-conjugates. Since its center is $Z(S)$, its normalizer in $X$ lies in $C_X(z)$. Its intersection with the odd normal complement in (10) centralizes $V$, by taking the commutator in the intersection of the two coprime groups. Hence the induced automorphism group is a 2-group, giving no extra fusion by the normalizer list. Therefore the map $S\to S/B$ is constant under fusion in $X$. Transfer to this quotient restricts to the odd index power on $S$. We obtain a subgroup $X_0$ of index two with Sylow 2-subgroup $B$.

For clarity, a finite group with Sylow subgroup $B=C_m^2$ at two, $m\ge4$, is solvable. In its derived series, as long as the current term contains $B$, the action of its normalizer on $B$ has odd order and embeds in $\operatorname{Aut}(\Omega_1(B))$ since the reduction kernel is a 2-group. If trivial, the current term has a normal odd complement by transfer, so is solvable by the odd-order theorem. Otherwise the action has order three, acts freely on nonzero members of $B$ and gives $B$ in the next derived group. A perfect term with this Sylow group is impossible by [the abelian Sylow calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/AbelianSylow.md). Its proof uses perfectness alone, first to obtain nontrivial fusion on $B$, then to exclude nonprincipal linear characters in its degree bound. All the intervening section, support and class-product arguments hold for any finite group with this Sylow subgroup. This proves solvability of $X_0$ and $X$.

Pass now to $\bar X=X/R$. Its nonidentity Fitting subgroup is $F=O_2(\bar X)$, contained in $\bar S$ and self-centralizing by solvability. The normalizer of $E$ in $X$ can be adjusted by $C_X(E)$ to normalize $B$, by Sylow conjugacy there. Thus $N_{\bar X}(\bar B)$ induces the full permutation group on the three involutions of $\bar B$. If $F$ contains any member of $\bar S\setminus\bar B$, commuting this member with $\bar B$ puts the full antidiagonal of order $m$ into $F$. A conjugate under $N_{\bar X}(\bar B)$ has a different involution and the two groups generate $\bar B$. This makes $F=\bar S$, impossible since then the automorphisms of the wreathed group $\bar S$ would include the action of order three. Its automorphism group is a 2-group by the [same fusion calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md#3-case-w).

We conclude $F\le\bar B$, whence $\bar B\le C_{\bar X}(F)\le F$ and equality holds. The action of $\bar X/\bar B$ on $\bar B$ is faithful. Its order has 2-part two and its action on the three involutions is onto $S_3$. As reduction has 2-group kernel, $\bar X/\bar B\cong S_3$. In particular $C_{\bar X}(\bar z)=\bar S$, since a point stabilizer in this permutation group has order two. This proves (9).

## 5. A subgroup on which the four-group acts nontrivially

Choose $A\in\operatorname{Syl}_r(K_0)$ normalized by $S$, possible since $S$ normalizes $E$ and the Sylow set in $K_0$ has odd size. Choose $P\in\operatorname{Syl}_r(O)$ normalized by both $A$ and $S$. Extend the $S$-invariant $r$-subgroup $A$ to an $S$-invariant Sylow subgroup of the odd group $OA$ by the normalizer argument in §2. Its intersection with $O$ is the required $P$.

Write
$$
 U=O_{r'}(O),\qquad V=O_r(O/U),\qquad
 T=P\cap\{\text{preimage of }V\text{ in }O\}.
$$
The map $T\to V$ is an isomorphism, as $P$ maps to a Sylow subgroup of $O/U$ and injects. Also $T$ is normalized by $A,S$. Applying (4) with $X=H$, $R=O$ shows that the centralizer of $V$ in $H/U$ projects into $Z$. In particular $y$ acts nontrivially on $V$, since $\pi(y)$ is a noncentral involution. We shall use the same bound on the kernel of the action on
$$
                              W=V/\Phi(V).
$$
Indeed the kernel on the Frattini quotient modulo the centralizer of $V$ is an $r$-group. Its image in $(H/O)/Z$ is a normal $r$-group, trivial by the normal-subgroup observation of §1.

We first rule out $A=1$. In that case the $r$-part of $K$ injects on each Sylow subgroup into $K/K_0$, an abelian group of exponent dividing $g=|\Gamma|$. On $C_T(y)\le O\cap K$ one of the three field projections is already trivial. Hence $C_T(y)$ embeds in two cyclic groups of order $g$. Lifting fixed cosets through the Frattini subgroup by odd size gives
$$
                          \dim_{\mathbf F_r} C_W(y)\le2 .
\tag{11}
$$
If this dimension were zero then $y$ would act as the scalar $-1$ on $W$. The commutators of $y$ with $H$ would lie in the kernel, contrary to the noncentral projective image of $\pi(y)$. Thus $r\mid g$, so $q=p^f\ge p^r$.

Here is an elementary size test excluding (11) in that range. Choose one of the projective torus orders $(q-1)/2,(q+1)/2$ prime to $r$, denoted $u$. A generator of this torus in $\operatorname{PSL}_2(q)$ is a product of two projective involutions in the simple group. In the split case use a determinant-one signed swap. In the nonsplit case the quadratic field conjugation inverts the norm-one torus, and composing it with multiplication by a scalar of norm $-1$ gives determinant one and square $-I$. These projective involutions are conjugate to the image of $y$. Indeed $\pi(y)$ has determinant $-1$, a square in the cyclic determinant group because $4\mid m$, and all projective involutions of square determinant form one class under the projective linear group by their trace-zero representatives. Lift the two conjugates by taking actual $H$-conjugates $y_1,y_2$ of $y$.

On $W$, $y_1 y_2$ differs from the identity by rank at most four, because each $y_i+1$ has rank at most two. Its order is a multiple of $u$, by the kernel bound for $W$. Its prime-to-$r$ part is a semisimple operator inverted by $y_1$ and still has order a multiple of $u$. This operator has at most four nonidentity eigenvalues with multiplicities, since taking powers cannot increase the rank of the difference. Its order is at most $r^2+1$. To see this, the eigenvalues are stable under both inversion and $r$th powers. A Frobenius orbit of length three cannot pair with an inverse orbit in four places or be self-inverse, as an involution commuting with a three-cycle on its support is trivial there. An orbit of length four must be self-inverse, with inversion the square of Frobenius, giving order dividing $r^2+1$. Otherwise all eigenvalues have orders dividing $r^2-1$. This proves the bound. But
$$
                u\ge(q-1)/2\ge(p^r-1)/2>r^2+1 .
$$
For $r=3$ use $p\ge5$ since $r\ne p$, and for $r\ge5$ use $p\ge3$ and induction from $r=5$. We have proved $A\ne1$.

Define the $S$-invariant $r$-group
$$
                              D=A C_T(A).
\tag{12}
$$
It is contained in $H$ and normalized by $A$. The group $E$ acts nontrivially on it. Indeed $A$ and $E$ act by commuting actions on $T$, and if $E$ fixed $C_T(A)$ pointwise it would fix $T$ by the commuting-actions lemma of [Volume I, Chapter 4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/04-uniqueness.tex). This contradicts the action of $y$ on $V$.

The same commuting-actions lemma gives the crucial implication
$$
         w\in C_K(D),\quad r\nmid |w|
                    \quad\Longrightarrow\quad \pi(w)=1 .
\tag{13}
$$
Here $|w|$ is element order. In fact $w$ acts on $V$, centralizes the action of $A$ and fixes $C_V(A)$ pointwise, since $T\to V$ is an $A$-equivariant isomorphism. Thus $w$ fixes $V$ pointwise, so $\pi(w)\in Z$ by (4). As $K$ is odd this is trivial. The argument does not require that $w$ normalize $T$.

## 6. The family with all three transpositions

Consider the subgroups in (8) with the extra condition
$$
                                      D\le X.
\tag{14}
$$
The normalizer $N_G(A)$ is proper and has nontrivial odd core since $A\ne1$. It contains $S,D$. Each element of $N_G(E)$ can be adjusted by $K_0$ to normalize $A$, by Sylow conjugacy. Thus its normalizer of $E$ acts by $S_3$. For the torus requirement we must also control the image of the adjustment. In fact
$$
                          \pi(N_K(A))\ge T_z^0 .
\tag{15}
$$
To prove this take $c\in K_0$ projecting to a desired element of $T_z^0$ by (6). The image of $K_0$ modulo $K_0\cap A_z$ is cyclic since $K_0$ kills the field map. In particular the images of $A$ and $A^c$ in this quotient coincide. They are Sylow in the preimage of that common subgroup. They are conjugate there, and the conjugating element may be taken in $K_0\cap A_z$ by factoring off $A$. This proves (15), hence nonemptiness of (8),(14).

We will in fact keep the stronger condition
$$
                       \pi\big(N_{K\cap X}(D)\big)\ge T_z^0 .
\tag{16}
$$
This holds initially as well. For $c\in N_K(A)$ from (15), $T$ and $T^c$ are Sylow subgroups of the preimage of $V$ in $O$, both normalized by $A,E$. They are conjugate by $U=O_{r'}(O)$. Their transporter in $U$ is a coset of order prime to $r$, invariant under both $A,E$. It has an $A$-fixed member by orbit counting. The $A$-fixed part is then a coset in $C_U(A)$ of odd size, invariant under $E$, so it has an $E$-fixed member. This corrects $c$ inside $K\cap O$ to normalize both $A$ and $T$, and hence $D$, without changing the projection. It proves (16) for $X=N_G(A)$.

Take any proper $X$ satisfying (8),(14),(16). Write $R=O_{2'}(X)$ and $W=O_{r'}(X)$. By (9) we have $D\le R$ since $D$ has odd order and centralizes $z$. Also $W$ is odd. If $W$ were even, $W\cap S$ would be a nontrivial normal subgroup of $S$ and would contain its central involution $z$. Normality and the action of $N_X(E)$ then put all of $E$ in $W$. But $[E,D]\le W\cap D=1$ since $E$ normalizes $D$, contrary to §5.

As in §2 choose an $S$-invariant Sylow $r$-subgroup $T_0$ of $R$ containing $D$, and extend to $T_1\in\operatorname{Syl}_r(X)$. Apply [the solvable-quotient case of the normalizer formula](wo-quadratic.md) using (9). In particular this step includes $r=3$ even though the Sylow 2-subgroup is nonabelian. We have
$$
                   W d(T_1)\triangleleft X,\qquad X=W N_X(d(T_1)).
$$
The normal subgroup $W d(T_1)$ is odd, so lies in $R$, and $d(T_1)=T_0\cap W d(T_1)$ is $S$-invariant. Thus $X'=N_G(d(T_1))$ contains $S$ and contains $D\le T_1$. It is proper with nontrivial odd core.

For $c\in N_X(E)$ the groups $d(T_1)^c,d(T_1)$ are both Sylow subgroups of $W d(T_1)$ normalized by $E$. Their transporter in $W$ is nonempty and has odd size. It has an $E$-fixed member, giving the same action on $E$ inside $X'$. Hence $N_{X'}(E)$ still induces $S_3$.

Finally take $c\in N_{K\cap X}(D)$ in (16). The same transporter in $W$ is now invariant under $D$ as well, since $D$ normalizes $d(T_1)$ and $c$ normalizes $D$. Its order is prime to $r$, so its $D$-fixed part is nonempty, and is an $E$-invariant coset of odd size because $E$ normalizes $D$. Thus we can make the adjustment by
$$
                            w\in C_W(E)\cap C_W(D).
$$
We have $w\in K$ since $W$ is odd, and $\pi(w)=1$ by (13). The adjusted element is in $N_{K\cap X'}(D)$ with the prescribed unchanged projection. This proves (16) again and also the torus condition of (8).

We have closed the second family. Its members are solvable by §4, while every member of the first family is nonsolvable by (2). The maximality argument of §1 now gives the contradiction and proves (1).

## 7. Checks on descent and parity

The two-cover assertion is applied to subgroups of $G$ with nontrivial odd core in §§2 and 4. Its smaller simple wreathed input is the only induction on wreathed groups used here. The transfer in §4 and the isolated involution assertion in §2 are independent of the field elimination. All uses of solvability for a group of odd order are supplied by Volume I.

There are two different normal subgroups denoted by $W$ in the normalizer steps. In §2 the $r'$-core can have an even part, and we arrange $S$-invariance before discarding that part. In §6 oddness of the $r'$-core follows from the action on (12). The transporter correcting a torus representative in §6 must centralize (12), which is why (16) is stronger than mere torus coverage. Finally no step assumes $r\nmid|\Gamma|$. The choice of $K_0$ and the estimate (11) handle precisely the possible loss of its $r$-part.

All maximal choices are on subgroups of the initial group. The subfield comparisons and the elementary weights in the quadratic lemma use finite vector spaces and cyclic groups. The only equations over a field extension in (11) are eigenvalue-orbit comparisons for at most four nonidentity roots. This supplies the same bounded finite calculations as in the first two volumes.
