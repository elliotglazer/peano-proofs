# B3.20 · Recognizing the semidihedral group at $q=5$

**Theorem.** Under the assumptions of [B3.19](SemidihedralFiveLocal.md), $G\cong\operatorname{PSU}_3(5)$. Together B3.19 and this theorem prove the $q=5$ assertion by induction on order. The only smaller semidihedral group used in B3.19 arises by covering two copies of $\operatorname{SL}_2(5)$ and has the same parameter.

We first reconstruct the 126-point action. Then we compare the point stabilizer and the involution centralizer with the two explicit unitary subgroups on those points. A finite permutation test gives uniqueness of their joint action. The test is in [sd-five-recognize.mjs](sd-five-recognize.mjs), with additional checks on the whole 126,000-element group in [sd-five-model.mjs](sd-five-model.mjs).

## 1. An element of order five

Use $|G|=126000=16\cdot9\cdot125\cdot7$, $H=C_G(z)$ of order 240, $u\in H$ a nontrivial translation of order five and $t\in H$ of order three. We know $|C_G(t)|=36$ and there is an ordinary irreducible $\chi=-\widehat P$ with
\[
            \chi(1)=20,\quad \chi(z)=-4,\quad
               \chi(t)=2,\quad \chi(u)=-5 .
\]
All involutions of $G$ are conjugate. All elements of order five commuting with some involution are therefore conjugate to $u$, by the [local table](../B2/lowrank/sd-local.md). Call them special and put $U=\langle u\rangle$.

The centralizer of $u$ in $H$ is $U\times\langle z\rangle$. Its normalizer of $U$ is $U\rtimes X$, where $X=\langle x\rangle$ is cyclic of order eight, $x^4=z$, and $X$ acts on $U$ through its quotient of order four. Indeed modulo $z$ this is the translation normalizer in $\operatorname{PGL}_2(5)$, with the diagonal torus lifting to the cyclic group of order eight in [sd-local §1](../B2/lowrank/sd-local.md).

In $C_G(u)$ the subgroup $\langle z\rangle$ is Sylow at two. Otherwise a larger 2-group containing it has center meeting $C_H(u)$, hence $z$ is central in that larger group, impossible. Transfer gives a normal odd complement $J$ with $C_J(z)=U$. As $U$ is central, $z$ acts fixed-point-freely on $J/U$ by lifting fixed cosets of odd size. Thus $J/U$ is abelian and inverted by $z$. In particular $J$ is nilpotent of class at most two. Also $X$ normalizes $J$.

The 5-part of $J$ is at least 25 by the normalizer condition applied to $U$ inside a Sylow 5-subgroup, since the automorphism group of $U$ has order four. In the abelian quotient $J/U$ the 5-part cannot be cyclic. Indeed a cyclic group of order five or 25 admits no automorphism of order eight, whereas $x^4$ inverts this part. Thus the 5-part of $J/U$ is elementary abelian of order 25, acted on irreducibly by $x$ since invariant lines would have automorphism group of order four. The 7-part is trivial for the same reason, as is any cyclic 3-part. A 3-part of order nine would contain an element conjugate to $t$ by Sylow conjugacy, contradicting $5\nmid |C_G(t)|$. Consequently
\[
       P=J\text{ is Sylow at five},\qquad
       C_G(u)=P\rtimes\langle z\rangle,\qquad
       N_G(U)=P\rtimes X .
\tag{1}
\]
The last equality follows from the full action on $U$. The fifth-power map $P/U\to U$ is a homomorphism by the class-two product formula and $|U|=5$. It is trivial since $z$ inverts its domain and fixes its range. Thus $P$ has exponent five.

## 2. Conjugates of $P$ and intersections

If $P$ is nonabelian, then $Z(P)=P'=U$. For $v\in P\setminus U$, the $P$-conjugates of $v$ are precisely $vU$. Should $v$ be special, the entire subgroup $\langle U,v\rangle$ of order 25 would consist of the identity and special elements. The average of $\chi$ on it would be $(20-24\cdot5)/25=-4$, impossible. In this case $N_G(P)=N_G(U)$ by (1).

Suppose for now that $P$ is abelian. Any conjugate of $U$ lies in a unique Sylow 5-subgroup by (1). Then $N_G(P)$ contains $N_G(U)$ and the number of Sylow 5-subgroups divides 126 and is $1\bmod 5$. Besides 126 the possibilities are $1,6,21$. The first two contradict simplicity and the order bound for a faithful action on six letters.

For 21, put $D=N_G(P)$ of order 6000. Every involution $j\in D$ has $|C_P(j)|=1$ or five, since $|H|_5=5$. In the latter case its fixed group is a conjugate of $U$, and all such conjugates in $P$ are conjugate by $D$ by uniqueness of the corresponding Sylow group. The involutions with nontrivial fixed group thus form one $D$-class by (1), and $|C_D(z)|=40$ since the centralizer preserves $U=C_P(z)$ and equals $N_H(U)$. The other involutions, if present, invert $P$. Since $C_G(P)=P$ by (1), all of them have the same image in $D/P$ and form one $D$-class by Sylow conjugacy in the preimage of that order-two subgroup. Its centralizer has order $6000/125=48$, since the whole coset consists of involutions.

The number of fixed points of $z$ on $G/D$ is the sum of $|H|/|C_D(j)|$ over these $D$-classes. This follows by counting conjugators taking $z$ into $D$. It is therefore six or eleven. But $z=x^4$ fixes a number of points congruent to 21 modulo eight, since only the eight-cycles of $x$ contribute moved points. This excludes 21 and proves in all cases
\[
                  N_G(P)=N_G(U)=B,\qquad [G:B]=126 .
\tag{2}
\]
In the abelian case the only special elements of $P$ are now $U^\#$, since every conjugator taking $U$ into $P$ must normalize $P$.

We next show that distinct conjugates of $P$ intersect trivially. We will use the following small observation. If an odd group $C\le G$ has an abelian Sylow 5-subgroup $A$ central in its normalizer, it has a normal complement $R$ by transfer. Here $|R|\mid63$. The group $A$ centralizes $R$. Indeed for each of the primes three and seven a Sylow subgroup of $R$ is invariant under $A$, since the number of choices is prime to five. These Sylow subgroups have orders dividing nine and seven respectively and automorphism groups of order prime to five. Together they generate $R$.

Fix $v\in P\setminus U$. Its centralizer $C=C_G(v)$ is odd by nonspeciality. If $P$ is abelian, take $A=P$. We have $N_C(P)=P$ since no nonidentity power in $X$ fixes the nonzero vector $vU$ by $x^4$ acting as inversion. If $P$ is nonabelian then $A=C_P(v)=\langle U,v\rangle$ has order 25. It is Sylow in $C$, for otherwise $v$ is central in a Sylow 5-subgroup of $G$ and so special. The action of $N_C(A)$ on $A$ has odd order prime to five. It fixes $v$ and thus has order dividing 20 by counting bases in a plane over $\mathbf F_5$. Hence it is trivial. In either case the observation gives $C=A\times R$. Since $U\le A$, (1) forces $R=1$.

A second Sylow 5-subgroup containing $v$ now has the same centralizer of $v$ inside it by the two cases above. Thus it contains $U$, and $U$ is its distinguished line of special elements. Since $N_G(U)$ has a unique Sylow 5-subgroup, the two coincide. The same conclusion holds for a common special element directly from (1) and the determined special lines.

## 3. Forcing $P$ nonabelian

No element of order seven commutes with an element of order five by the centralizers just computed. A subgroup of order seven has odd centralizer since $7\nmid |H|$. Its normalizer thus has order prime to five with 2-part at most two, since its automorphism group has order six. The Sylow count is therefore 6000. Indeed the possible normalizer orders are $7\cdot 2^i3^j$ with $0\le i\le1$, $0\le j\le2$, and only 21 gives index $1\bmod7$. There are 36,000 elements of order seven.

The following contributions to $\sum_{g\in G}|\chi(g)|^2$ exhaust the norm.
\[
\begin{array}{c|r|r}
 \text{elements}&\text{number}&|\chi|^2\\\hline
 1&1&400\\
 z^G&525&16\\
 (zu)^G&12600&1\\
 (zt)^G&10500&4\\
 t^G&3500&4\\
 u^G&504&25\\
 \text{order seven}&36000&\text{average at least }1
\end{array}
\]
Here $zu,zt$ have centralizers of orders 10 and 12 since their involution powers are $z$, and the even values follow from [B3.19 §4](SemidihedralFiveLocal.md). For order seven, on each subgroup the seven weight multiplicities sum to 20 and their squared sum is at least $6\cdot 3^2+2^2=58$ by balancing. Thus the squared norm summed off the identity there is at least $7\cdot58-400=6$.

It follows that $\chi$ vanishes on $P\setminus U$. If $P$ were abelian, a linear character nontrivial on $U$ would have multiplicity $(20+5)/125$ on restriction, impossible. Thus
\[
                       Z(P)=P'=U,\qquad P/U\cong C_5^2 .
\tag{3}
\]
The action on the 126 conjugates of $P$ is faithful by simplicity. The group $P$ acts regularly on the other 125 points. Indeed a nonidentity element fixing another Sylow subgroup would lie in that subgroup by (2), contradicting the intersection property. Denote our base point by $\infty$. Since $X$ acts on the remaining odd set it fixes a point $0$. Identify that set with $P$ via the regular action based at $0$. Then $B$ acts by translations and the given conjugation action of $X$, and $G$ is doubly transitive.

## 4. A model for the two local actions

Construct the unitary model with antidiagonal Hermitian matrix of ones over
\[
      F=\mathbf F_5[\iota],\qquad \iota^2=2,\qquad
      \bar a=a^5,\qquad s=2+\iota.
\]
The element $s$ has order 24, as $s^6=2$ and $s^8\ne1$. Use the isotropic lines
\[
       \infty=\langle(1,0,0)\rangle,\qquad
       (a,b)=\langle(b,-\bar a,1)\rangle,\qquad
              b+\bar b=-a\bar a .
\]
These exhaust the lines by scaling the last coordinate, and there are $1+25\cdot5=126$. Write $0=(0,0)$. The following permutations lie in the image of $\operatorname{PSU}_3(5)$.
\[
\begin{aligned}
   t_{a,b}(c,d)&=(a+c,b+d-a\bar c),\\
   x(c,d)&=(s^{-3}c,2d),\\
   w(c,d)&=(-c/\bar d,1/d) \quad ((c,d)\ne0).
\end{aligned}
\tag{4}
\]
The first two fix $\infty$, and $w$ interchanges $0,\infty$. The matrices are the upper unitriangular matrices with top row $(1,a,b)$ and entry $-\bar a$ above the last diagonal entry, the diagonal matrix with entries $s,\bar s/s,1/\bar s$, and the antidiagonal matrix with entries $1,-1,1$. They preserve the form and have determinant one. The translations and $x$ give a group of order 1000 fixing $\infty$. Together with $w$ they act transitively, hence generate the whole permutation image of order 126000 by [the unitary order calculation](../B2/lowrank/sd-models.md). This also proves faithfulness.

Temporarily put bars on model subgroups to distinguish them from the unknown action. Set $\bar P$ equal to the translations, $\bar U$ equal to those with $a=0$, $\bar X=\langle x\rangle$ and $\bar B=\bar P\bar X$. The model centralizer $\bar H$ of $x^4$ has order 240 and is isomorphic to $Y$ of B3.19. Indeed the unitary group on the two-dimensional negative eigenspace gives the centralizer by [sd-models §1](../B2/lowrank/sd-models.md), and its special group embeds as $\operatorname{SL}_2(5)$ with index two. The involution $w$ is outside this special group since it is distinct from $x^4$. Its projective action is given by a trace-zero matrix of nonsquare determinant via the rational plane coordinates in that calculation. Such matrices are projectively conjugate by their quadratic characteristic polynomial after a scalar adjustment, giving the stated semidirect product. Also $\bar H\cap\bar B=\bar U\bar X$ by (4).

Identify $H$ with $\bar H$ taking $U$ to $\bar U$ and $X$ to $\bar X$, first by Sylow conjugacy at five and then at two in the normalizer of $\bar U$. Take as $x\in X$ the preimage of the indicated generator. The common subgroup is
\[
                          L=H\cap B=UX
\]
since $C_P(z)=U$. We claim the identification on $L$ extends to one $B\to\bar B$.

For details, on $V=P/U$ the commutator is a nondegenerate alternating form with values in $U$. Use additive notation on $V,U$. There is a unique representative of each coset inverted by $z$ since correcting a representative by a member of $U$ amounts to solving a square equation in $U$. Using these representatives, multiplication is
\[
            (v,a)(w,b)=(v+w,a+b+\tfrac12[v,w]).
\]
Indeed if $g,h$ are inverted representatives, then $(gh)^z=g^{-1}h^{-1}=(gh)^{-1}[g,h]$ with $[g,h]=g^{-1}h^{-1}gh$. This gives the displayed correction. The action of $x$ preserves the representatives, so is linear in the coordinates. Its determinant on $V$ equals its action on $U$ by the pairing.

The irreducible two-dimensional action of $x$ on $V$ has eigenvalues $\lambda,\lambda^5$ for a primitive eighth root in $F$. The determinant $\lambda^6$ selects a unique such unordered pair, since replacing $\lambda$ by $\lambda^5$ keeps that determinant and replacing it by $\lambda^{-1}$ changes the determinant of order four. Thus the matrix is similar to its model counterpart. Adjust any intertwining map by multiplication by a field scalar on the model plane to match the alternating forms with the prescribed identification of $U$. This is possible since the determinant of that multiplication is its norm, onto $\mathbf F_5^\times$. Formula (4) shows the same properties for $\bar P,\bar U$. The coordinate multiplication now proves the extension claim.

Use this isomorphism to identify the two point sets by taking $\infty,0$ to their model names and using the regular action of $P$. The two $B$-actions coincide. We keep the model notation $w$ for the explicit permutation and write $w'$ for the action in $G$ of its counterpart under the $H$-identification.

## 5. Matching the two actions

The involution $z$ fixes $\infty$ and the five points labeled by $U$. On these six points the two $H$-actions already coincide. They are transitive with stabilizer $L$ at $\infty$, and their intertwiner fixing $\infty$ fixes $0$ since it is the unique other $X$-fixed point. It fixes all five finite points there by $U$.

On the other 120 points $L$ is free, since no nonidentity member of $X$ fixes a nonzero vector on $P/U$. Thus every $H$-orbit has length 40, 80 or 120. The first two would give a point stabilizer divisible by three in a conjugate of $B$, impossible. The stabilizer is therefore generated by an involution other than $z$. These involutions are a single $H$-class. This applies in the model as well, hence the two actions are intertwined on the 120 points by some bijection. Extended by the identity on the other six points, it commutes with $L$ and gives
\[
                          w'=\sigma^{-1}w\sigma .
\]
All candidates are obtained by permuting the three regular $L$-orbits arbitrarily and choosing the image of one representative in each target orbit. This gives $6\cdot40^3=384000$ choices.

Here is the bounded check that every successful candidate has $w'=w$. Encode $a+b\iota$ by $a+5b$ with residues $0,\ldots,4$. Order the finite points of (4) lexicographically by the two codes, numbered $0,\ldots,124$, with $\infty$ numbered 125. The first points of the three regular orbits are 5, 30 and 40. Use $p$ numbered 5 and $t_p$ for translation by its label. The element
\[
                      f=w't_{w'(p)}^{-1}w't_p w'
\]
fixes $\infty$, hence lies in $B$. This follows by following $\infty$ through the five maps from right to left. Consequently $f=t_{f(0)}x^j$ for some $0\le j<8$.

| Test | Candidates |
|---|---:|
| All $L$-equivariant matches | 384000 |
| $t_{f(0)}^{-1}f(p)$ is in $Xp$ | 94860 |
| $f=t_{f(0)}x^j$ on all points, with $j$ determined by $p$ | 6 |
| $w'=w$ | 6 |

For replay, for each permutation of the three target orbits and each triple of target points fill the image of $l p_i$ with $l\sigma(p_i)$ for all $l\in L$ and representatives $p_i$. Form $w'$ and evaluate $f$ as above. The surviving image triples are
\[
 (5,30,40),\ (20,120,110),\ (90,45,50),\
 (60,105,75),\ (85,15,35),\ (65,10,115).
\]
[The script](sd-five-recognize.mjs) compares all 126 entries of $w'$ with $w$ and also repeats the stabilizer relation for every point outside the six. In particular the unknown faithful permutation group contains the explicit $\langle B,w\rangle$ of order 126000. It is exactly this group. The unitary catalogue bridge is in [B3](B3.md).

The auxiliary [model test](sd-five-model.mjs) constructs every permutation in $B$ and every $t_p w B$, checks multiplication by four generators at every point, and computes the ordinary columns modulo a splitting prime. It verifies the class counts, the degree-20 row and the 5-local orders above. This test is independent of the group-theoretic reductions. All finite searches after B3.19 have absolute bounds, and the exact permutation comparison itself uses only integers, lists of length 126 and the explicitly bounded iteration over matches.
