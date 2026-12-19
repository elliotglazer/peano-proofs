# Even field index for a simple projective component in characteristic two

**Theorem ED.** Let $G$ be finite nonabelian simple, $t$ an involution, $H=C_G(t)$ and $X=H/O_{2'}(H)$. Assume $L\triangleleft X$ is isomorphic to $\operatorname{PSL}_2(2^n)$, that $C=C_X(L)$ has two-rank one and that $[X:LC]$ is even. Then $n=2$.

Together with [EB](EvenAscent.md) this excludes all $n\ge3$ under the rank-one centralizer hypothesis. The hypotheses concern an actual simple normal subgroup in the quotient. No assertion about the center of an arbitrary quasisimple lift is used. The case $n=2$ requires separate work. The proof below uses [EC](EvenFieldAffine.md) and the terminal argument [EE](EvenTerminal.md). We write $x^g=g^{-1}xg$. We identify a two-group of $H$ with its image in $X$ but do not assume a splitting of the whole odd-kernel extension.

## 1. The elementary subgroup and its normalizer

Put $F=\mathbf F_q$, $q=2^n$. Recall that $L=\operatorname{SL}_2(q)$ acts doubly transitively on its projective line, and its points identify with its Sylow two-groups by taking their unique fixed points. Indeed the upper translations have order $q$, the two-part of the determinant-one group, and the full triangular group normalizes them. This action is faithful. Every automorphism of $L$ is induced by a semilinear transformation. To see this, act on the Sylow groups. An automorphism fixing them all centralizes the permutation image of $L$ in the sense that it induces no change in any of its permutations, hence is trivial. Compose with an inner automorphism to fix $\infty,0,1$, using the translations and all scalars. On $F$ the resulting permutation normalizes the translations and the multiplications by nonzero scalars. Since it fixes zero and one it is additive and multiplicative. Thus
$$
            X/LC\simeq\Gamma\le\operatorname{Gal}(F/\mathbf F_2).
$$
Write $f=|\Gamma|$, $d=f_2$. Assume $n>2$, so $n$ is even, $n\ge4$, and $r=2^{n/2}\ge4$.

Let $P$ be Sylow at two in $H$. In its image let $S$ be the Sylow group of $L$ and $B$ that of $C$ obtained by intersection. They generate the direct product $S B=P\cap LC$ in this notation. The group $B$ has unique involution $t$ since $t$ is central and the rank is one. The image of $P$ on $S$ is a field group of order $d$ up to scalar conjugation. Indeed $S$ identifies with the upper translations after choosing a point. Its normalizer in the semilinear group acts as multiplications and field maps on $S$. A Sylow two-group of this action is conjugate to the two-part of the field group.

The group
$$
                      E=\langle t\rangle S
$$
is the unique elementary subgroup of maximum rank in $P$. Within $S B$ all involutions lie there. Any elementary subgroup with field image has rank at most $n/2+2$, since its image has rank one and the nonidentity field involution fixes a subspace of dimension $n/2$ on $S$. This bound is strictly less than $n+1$. Also $C_P(E)=SB$.

The action $A$ of $N_G(E)$ on $E$ has stabilizer
$$
                      A_t=T\rtimes\Gamma,\qquad T=F^\times,       \tag{1}
$$
acting naturally on $S$. In $X$ the normalizer of the image of $S$ gives this action, by the scalar and Sylow descriptions above. It lifts through $H$ by Sylow conjugacy in the preimage of the image of $E$. Both $S$ and $\langle t\rangle$ are preserved there. Moreover
$$
                      t^G\cap E=t^{N_G(E)}.                      \tag{2}
$$
If $y=t^g\in E$, then $E$ lies in $C_G(y)$. Align $E^g$ with $E$ by conjugacy of Sylow groups there and uniqueness of the largest elementary subgroup.

If $|B|>2$, the two-part of $C_G(E)$ is represented by $S B$, since $C_G(E)\le H$ and every Sylow two-group of $H$ containing $E$ has this same centralizer size. In $S B$, the only involution which is a square is $t$. The group $B$ has an element of order four by the rank bound. Adjusting the members of $N_G(E)$ by $C_G(E)$ to preserve $S B$ shows they fix $t$.

We show that $t$ has a distinct conjugate in $E$. By [III.1, isolation](../../RankTwo/01-isolation.tex), it has a distinct commuting conjugate, which we may take in $P$. If this is outside $E$, it is an involution $u$ inducing a field involution on $L$. Then $C_L(u)$ in $X$ is a conjugate of $\operatorname{PSL}_2(r)$. In projective coordinates the semilinear involution has a fixed point since $q+1$ is odd, so it acts after conjugation as $x\mapsto a x^r+b$ with $a^{r+1}=1$. Scaling makes $a=1$ by cyclicity, and then $b\in\mathbf F_r$ can be removed by a translation since $x+x^r$ takes precisely those values. The fixed matrices have entries in the subfield. This fixed group is perfect. The two opposite translation groups generate it by elimination and each lies in its derived group by a nonidentity scalar.

Choose $s\in S$ with $a_0=[u,s]\ne1$. Then $a_0\in S$ centralizes $u$ and lies over $C_L(u)$. The map $C_H(u)\to C_X(\bar u)$ is onto by Sylow adjustment over the odd kernel on the inverse image of $\langle\bar u\rangle$, where bars mean images in $X$. The preimage of $C_L(u)$ inside $C_H(u)$ contains a perfect subgroup of odd index, by descending its derived series while keeping the perfect image. This subgroup contains $a_0$ and lies in $C_G(u)$. Conjugate $u$ to $t$. Now $a_0$ goes into a perfect subgroup of $H$, and its image in $X$ belongs to $LC$ since the field quotient is cyclic. By further conjugation in $H$ take that involution into $S B$, hence into $E$. Since $u^s=u a_0$ is also conjugate to $t$, and $a_0\ne1,u$, we obtain the required distinct conjugate in $E$. This proves
$$
                          |B|=2.
$$

In fact $C=\langle t\rangle$. The Sylow two-group of $C$ is central, so $C$ has a characteristic odd complement by transfer. This complement is normal in $X$ and therefore trivial. Consequently $|P|=2qd$ and $|C_G(E)|_2=|E|$.

## 2. The initial orbit and the field lift

By (1) the orbit of $t$ is either $tS$ or all of $E^\#$. Indeed $\{t\}\cup S^\#$ is impossible, since summing its vectors gives the nonfixed vector $t$. If the orbit were all, it would be odd and $P$ would be Sylow in $N_G(E)$, hence in $G$ by $E$ characteristic in $P$ and normalizer growth.

Choose $z\in P$ above a generator $\sigma:x\mapsto x^{2^{n/d}}$ of the field two-part, in the coordinates of §1. The element $z^d$ lies in $E$ with its $S$-part fixed by $\sigma$. We may adjust $z$ by $S$ so that
$$
                P=E\langle z\rangle,\qquad z^d=t^\epsilon,
                      \quad \epsilon\in\{0,1\}.                   \tag{3}
$$
Indeed the trace $1+\sigma+\cdots+\sigma^{d-1}$ maps onto the fixed field. Its values are fixed, it is linear over that field, and its defining polynomial is nonzero of degree strictly less than $q$. The image of $\sigma-1$ is the kernel of this trace, by orders. Thus $C_S(z)$ lies in $[P,P]$ since $d$ is even. But $t\notin[P,P]$ by $P/S$ abelian. If $P$ were Sylow in $G$ in the all-orbit case, $t$ and any nonzero member of $C_S(z)$ would be central in $P$ and conjugate in $G$, hence conjugate in $N_G(P)$ by Sylow adjustment. Their different derived-group membership forbids this.

It follows that $t^G\cap E=tS$. The differences of this affine coset give the invariant hyperplane $S$. Its affine action is faithful since $tS$ spans $E$. By EC the normalizer image consists of the translations followed by (1).

## 3. The ascent data

We write $V_0=1$, $D_0=\langle t\rangle$, and start with
$$
              D_1=E,\qquad V_1=S,\qquad P_1=P.
$$
At level $i\ge1$ the data will be as follows.

1. $P_i=D_i P$ is a two-group, $D_i\triangleleft P_i$, $D_i\cap P=E$ and $D_i=C_{P_i}(S)$. We have $C_{D_i}(t)=E$. The groups $D_i$ form an increasing chain, and for $i>1$, $P_i$ is Sylow in $N_G(D_{i-1})$.
2. $\Phi(D_i)=V_{i-1}$, $D_{i-1}=\langle t\rangle V_{i-1}$, and $t^{D_i}=tV_{i-1}$. In the binary space $D_i/V_{i-1}$ there is a hyperplane complementary to $t$, with preimage $V_i$ of order $q^i$. It contains $S$ and $V_{i-1}$.
3. $N_H(D_i)$ induces the full action (1) on $S$ and the action on $D_i/V_{i-1}$ factors through this action, fixing the vector $t$ and acting on $V_i/V_{i-1}$ by the same natural scalar-field module as on $S$. In particular $V_i\triangleleft P_i$.
4. For each $1\le j<i$, $V_j$ is abelian, inverted by $t$, with $V_j^2=V_{j-1}$ and subgroup of elements killed by two equal to $S$. Raising to $2^{j-1}$ induces an isomorphism $V_j/V_{j-1}\to S$. On $V_{i-1}/V_{i-1}^2$ for $i\ge2$ the commutator of $t$ with a member of $V_i$ gives an isomorphism
$$
             V_i/V_{i-1}\ \longrightarrow\
             V_{i-1}/V_{i-1}^2.                                  \tag{4}
$$
The action of $D_i$ on the target is trivial.

These assertions hold at level one. In item 3 the action on $S$ is defined since $S$ is the hyperplane singled out by $t^G\cap E$ and $E=C_{D_i}(t)$. Here and below $\Phi$ denotes squares and commutators.

Suppose $|N_G(D_i)|_2>|P_i|$. This holds at level one by §2. Use bars for $D_i/V_{i-1}$. Let $A$ be the normalizer image on this space. The preimage of the stabilizer of $\bar t$ in $N_G(D_i)$ is
$$
             D_i N_H(D_i)=N_G(D_i)\cap N_G(D_{i-1}),             \tag{5}
$$
by $t^{D_i}=tV_{i-1}$. Its two-part is represented by $P_i$, using item 1 for $i>1$ and $P$ for $i=1$. The image of the stabilizer is the group (1) on $\bar V_i$, by item 3. In particular the kernel of the action has two-part $|D_i|$.

The orbit of $\bar t$ has even size, so the scalar orbits and the vector sum as in §2 force it to be the affine coset $\bar t+\bar V_i$. Thus $V_i$ is normal in the full normalizer. By EC the image contains the translations. Choose $P_{i+1}$ Sylow in $N_G(D_i)$ containing $P_i$ and let $D_{i+1}$ be its intersection with the preimage of the translations. We have
$$
 \begin{gathered}
      [D_{i+1}:D_i]=q,\qquad P_{i+1}=D_{i+1}P,\qquad
      D_{i+1}\cap P=E,\\
      C_{D_{i+1}}(t)=E,\qquad  t^{D_{i+1}}=tV_i .
 \end{gathered}                                                   \tag{6}
$$
Indeed the two images on the affine space are the full translation group and the field two-part together with the translations. The intersection with $P$ acts trivially in its field action, giving $E$. The full centralizer in $P_{i+1}$ is $P$ since $P$ is Sylow in $H$. The last equality follows by containment and orders.

Every member of $tV_i$ is an involution. Thus $t$ inverts $V_i$ and $V_i$ is abelian. The subgroup killed by two is $C_{V_i}(t)=S$, giving $V_i^2=V_{i-1}$ by orders and containment. Successive squaring now gives the power isomorphism in item 4, since its range is exactly $V_1=S$ and squares in $V_i$ are killed by $2^{i-1}$. In particular $D_{i+1}$ centralizes $S$ by this isomorphism and its translation action, so $C_{P_{i+1}}(S)=D_{i+1}$.

The quotient $D_{i+1}/V_i$ is elementary. Any nontrivial square there would hit $tV_i$ since the quotient beyond this order-two kernel is the translation group. By (6) this would make $t$ a square in $D_{i+1}$, impossible since its centralizer there is $E$. This exclusion works even when $t$ is a square in the field extension (3). Conversely the commutators with $t$ cover $V_i$ by (6), proving $\Phi(D_{i+1})=V_i$.

Finally $N_H(D_{i+1})$ induces all of (1) on $S$. Given a lift in $N_H(D_i)$ of a prescribed action, the conjugated $D_{i+1}$ and the original one are Sylow in the preimage of the translation group. Correct the lift by the kernel of the action on $\bar D_i$ to preserve $D_{i+1}$, since the preimage is the product of that kernel with $D_{i+1}$. This kernel fixes $S$ by the power isomorphism. The corrected lift fixes $tV_{i-1}$, so adjust also by $D_i$ to fix $t$ itself. Conversely every member of $N_H(D_{i+1})$ preserves $D_i=\langle t\rangle\Phi(D_{i+1})$.

On $D_{i+1}/D_i$ the action is the natural one on translations, which identifies with $V_i/V_{i-1}$ by commutation with $t$. The kernel on $S$ therefore acts on $D_{i+1}/V_i$ only by shears into the line of $t$. These shears form an elementary two-group, and the kernel has Sylow group $E$ since $N_H(D_{i+1})$ contains $P$ and $C_P(S)=E$. As $E$ acts trivially here, the shears vanish. For the resulting action of (1), split off the line of $t$ by taking the image of the difference of a generating scalar from identity. This gives a complement invariant under (1), since the image equals the commutator space with the normal scalar group and the generating scalar acts without nonzero fixed points on the quotient. Denote its preimage by $V_{i+1}$. The translation identification proves (4) at the next step, finishing the induction.

## 4. Detecting $D_i$ inside $P_i$

For $i=2$ the group $V_2$ is abelian. Its commutator on $V_2/S$ has values in the central subgroup $S$ and is scalar-equivariant. On the natural binary field module the only equivariant bilinear maps into itself have the form
$$
                           (w,v)\mapsto c\sqrt{wv}               \tag{7}
$$
as proved by the monomial argument of [EC §3](EvenFieldAffine.md). None except zero is alternating.

We claim that for $i\ge2$ the group $D_i$ is characteristic in $P_i$, with the sole case reserved for EE being
$$
                   i=2,\qquad V_2\ \text{elementary abelian}.    \tag{8}
$$
To prove the claim we characterize $S$ as the identity together with the involutions $y$ in $P_i$ having
$$
                      [P_i:C_{P_i}(y)]\le d.                    \tag{9}
$$
All members of $S^\#$ do satisfy (9). A member of $P_i-D_i$ acts by a nontrivial field power on both $D_i/D_{i-1}$ and $V_{i-1}/V_{i-1}^2$ by the data. Both fixed groups have size at most $r$. Counting centralizers along these two sections gives index at least $r^2=q>d$. Inside $V_{i-1}$ the involutions belong to $S$.

For $y\in D_i-V_{i-1}$ consider the commutator on $D_i/V_{i-1}$ with values in $V_{i-1}/V_{i-1}^2$. This is a central bilinear commutator by the data. On the hyperplane it vanishes by (7), and between $t$ and the hyperplane it is the isomorphism (4). Hence if the coefficient of $t$ in $y$ is one, its centralizer has index at least $q$. This leaves an involution $y\in V_i-V_{i-1}$. For $i=2$ its scalar translates give involutions in every nonzero coset of $V_2/S$, implying (8) since $V_2$ is abelian and $S$ elementary.

For $i\ge3$ write $D=V_{i-1}$, additively, with $2D=V_{i-2}$. Squaring identifies $D/2D$ with $2D/4D$ by the successive power isomorphisms. For $b\in V_i$ the map
$$
                    x\longmapsto x^b-x\pmod{4D},\qquad x\in D
$$
has values in $2D/4D$ and factors through $D/2D$. It depends additively on $b$ modulo $D$, since the action on $2D/4D$ is trivial. Thus (4) and the squaring identification give an equivariant bilinear map on two natural scalar modules. It has form (7). At the proposed involution $y$ it is nonzero. In fact $v=[t,y]\in D$ is outside $2D$ by (4), and $y$ inverts $v$, so $v^y-v=-2v\ne0$ modulo $4D$. Therefore at this $y$ the map on $D/2D$ is bijective by (7). Again the centralizer index is at least $q$. This proves (9) characterizes $S$ in the claimed cases. Its centralizer $D_i$ in $P_i$ is characteristic as required.

## 5. Ending the ascent

At each strict step of §3 the order increases by the factor $q$. Consequently either (8) occurs, handled by [EE](EvenTerminal.md), or we reach $i\ge2$ with $P_i$ Sylow in $N_G(D_i)$ and $D_i$ characteristic in $P_i$. Then $P_i$ is Sylow in $G$ by normalizer growth. We exclude this latter case.

First, no member of $S$ is conjugate to $t$. Indeed it centralizes $D_i$, of order $2q^i>2qd$ for $i\ge2$. We next show
$$
                        t^G\cap V_i=\varnothing .                \tag{10}
$$
Any such $y$ is outside $V_{i-1}$ and centralizes $S$. Thus $\langle y,S\rangle$ has rank $n+1$, so it is a largest elementary group in $C_G(y)$. By (2) and §2 in the coordinates attached to $y$, the nonidentity elements there not conjugate to $t$ are precisely the punctured inner subgroup. Since $S^\#$ consists of such elements, $S$ is exactly that subgroup. It follows that
$$
                      |C_{D_i}(y)|\le |C_{C_G(y)}(S)|_2=2q .
$$
For the equality, the centralizer of the inner translations in $X$ has two-part $2q$, by the faithful scalar-field action and $C=\langle t\rangle$. The bound is attained by $\langle y,S\rangle$. Therefore $y^{D_i}=yV_{i-1}$ by orders, since the class lies in this Frattini coset. Every member of the coset is an involution. Scalar conjugation now proves this for all the nonzero cosets of $V_i/V_{i-1}$. Each inverts $V_{i-1}$. The product of members from two distinct such cosets also lies outside $V_{i-1}$, so both inverts and centralizes $V_{i-1}$. Hence $V_{i-1}$ has exponent two, forcing $i=2$. But $V_2$ would be elementary, the reserved case. This proves (10).

We check involutions outside $D_i$ explicitly. Their images modulo $D_i$ are necessarily that of $z^{d/2}$. Every such involution is $V_i$-conjugate to
$$
                         z^{d/2}t^a,\qquad a=0,1,                \tag{11}
$$
and existence requires $\epsilon=0$. In $P_i/V_i$ the images of $t,z$ commute with relation (3), giving the requirement. Starting at $V_i/V_{i-1}$ and working down the chain of $V_j$, remove a discrepancy with (11) in each successive elementary quotient. Each $V_j$ is normal in $P_i$, because the earlier ones are the iterated squares of $V_{i-1}$. At each step the operator of (11) on the quotient is the involution $h:x\mapsto x^r$ by item 3 and the power identifications. The discrepancy is fixed by $h$ since both elements are involutions, hence lies in the image of $h-1$ since $\ker(h-1)=\operatorname{im}(h-1)$. Conjugating by a representative removes it, proving the assertion.

The same calculation shows $|C_{V_i}(u)|=r^i$ for $u$ as in (11). A fixed element modulo a next lower term can always be corrected to be fixed modulo the following one, since its discrepancy lies in the same kernel, and there are $r$ choices for each lift. Thus
$$
                      |C_{P_i}(u)|\ge 2d r^i
$$
since $t,z$ commute with $u$. For $i>2$ this excludes $u\sim_G t$. For $i=2$, if $u\sim_G t$, then equality holds and $C_{P_2}(u)$ is Sylow in $C_G(u)$. Its largest elementary subgroup has rank $n+1$. Now $C_{D_2}(u)$ has order $2q$ by the preceding count and the factor $t$, and the quotient of $C_{P_2}(u)$ by it is cyclic. Thus that elementary group cuts $C_{D_2}(u)$ in a subgroup of order at least $q$. The latter subgroup intersects $C_{V_2}(u)$ in order at least $q/2>r$. It contains an involution of $V_2$ outside $S$, since $|C_S(u)|=r$. As in §4 this forces the reserved case. We have proved
$$
                     t^G\cap P_i\ \subseteq\ t V_i .             \tag{12}
$$

Transfer from this Sylow group gives the final contradiction. If $\epsilon=0$, map $P_i$ to a group of order two killing $V_i,z$ and detecting $t$. Every conjugate of $t$ in $P_i$ has the same nonzero value, so transfer at $t$ is nontrivial since there are an odd number of fixed cosets. If $\epsilon=1$, $P_i/V_i$ is cyclic of order $2d$ generated by $zV_i$ with $tV_i=z^d V_i$. Transfer to its quotient of order two at $z$ is again nontrivial. In the action of $z$ on the odd number of cosets each cycle has length $a$ a power of two dividing $2d$. A cycle contributes the image of a conjugate of $z^a$ lying in $P_i$. For $a\mid d$ its $(d/a)$-th power maps to $tV_i$ in the cyclic quotient by (12), so its exponent at $zV_i$ is $a$ times an odd number. For $a=2d$ the contribution is trivial. Precisely the one-cycles contribute nontrivially. Both conclusions contradict perfectness. This proves ED once EE is included.

## 6. Arithmetic scope

The field calculations use multiplication, Frobenius powers and kernels of binary matrices. The class and normalizer counts are over subgroups of the input table. The ascent uses $q^i\le |G|$ at every constructed level, so a complete attempted chain has length bounded by $|G|$. The proof of (11) makes at most one successive group correction at each of these levels. Selection of a Sylow group, a correcting conjugator or a generating scalar can be performed by bounded search. All ambient group arguments use the finite transfer and splitting statements in [Part I, Chapter 2](../../OddOrder/02-solvable.tex) and the isolation theorem of Part III. The additional Part III recognition used only in EE is specified there.
