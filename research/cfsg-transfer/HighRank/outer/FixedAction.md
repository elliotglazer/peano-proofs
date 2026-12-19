# Perfect actions invisible on an involution centralizer

**Final scope.** Section 7 proves both (1) and (5) with all size comparisons removed. Sections 1–5 first give the version at a maximum to isolate which steps require the stronger argument.

## 1. A general theorem

Let $H$ be any finite group, let $v$ be an automorphism of order dividing two, and let a finite perfect group $D$ act on $H$, commuting with $v$. Write $O$ for the largest normal odd subgroup. Suppose that every nontrivial homomorphic image of $D$ has order at least $|H|$. We prove
$$
      [D,C_H(v)]\le O(C_H(v))
              \quad\Longrightarrow\quad [D,H]\le O(H).          \tag{1}
$$
In particular if $H$ is nonabelian simple then the action is trivial. Equality in the size comparison is allowed. The hypothesis only concerns images of the given actor. No upper bound or solvability result on $\operatorname{Out}(H)$ is used.

We use Part I, including solvability of odd groups, and the isolated involution theorem of [III.1](../../RankTwo/01-isolation.tex). Section 5 applies this to entry into the layer at a maximum, including the odd displacements in [Universal §2](../lifting/Universal.md).

Use right actions, $x^{de}=(x^d)^e$. We repeatedly use the following observation. If $D$ acts on a group and for a fixed $x$ all the elements $b_d=x^{-1}x^d$ belong to a subgroup on which $D$ acts trivially, then
$$
                         b_{de}=b_e b_d .
$$
Thus the inverses define a homomorphism. The same calculation works modulo an invariant normal subgroup of the target of the displacements, since $b_{de}=b_e b_d^e$. In particular if the target after projection has order less than $|H|$ these displacements are trivial after projection. The target need not be abelian.

Prove (1) by induction on $|H|$. The identity action of $v$ is immediate, as is $H=1$. If $O(H)\ne1$ pass to $H/O(H)$. Fixed elements lift since an involution acting on an odd fiber has a fixed point. The image of $O(C_H(v))$ is a normal odd subgroup in this new fixed group. The actor meets the same size test there and the quotient has odd core one. Thus induction proves the claim.

From now on $O(H)=1$, $H\ne1$, and
$$
                      V=C_H(v)<H,\qquad B=O(V).
$$

## 2. Adjusting the action on a Sylow subgroup

Inside $H\rtimes D$ we shall replace $D$ by a perfect subgroup $A$ of $VD$ having the following properties.

* Its projection onto $D$ is surjective with solvable kernel.
* It acts trivially on $V/B$.
* It centralizes pointwise a $v$-invariant Sylow $2$-subgroup $P$ of $H$.

All elements of $VD$ act by automorphisms commuting with $v$. Each nontrivial homomorphic image of such an $A$ has size at least $|H|$. Indeed dividing the image by the image of the solvable kernel gives a quotient of $D$. If that quotient were trivial the whole image would be solvable and perfect, hence trivial.

First choose $P_0$ Sylow at two in $V$. The group $D$ preserves $P_0 B$ by the premise of (1). Sylow conjugacy inside $P_0 B$ gives
$$
                        BD=B N_{BD}(P_0).
$$
The normalizer centralizes $P_0$, since it acts trivially on $V/B$ and $P_0\cap B=1$. Its terminal derived group maps onto $D$ by perfectness of $D$, with kernel inside the solvable $B$. Hence a group $A$ satisfying the first two properties centralizes the $v$-invariant $P_0$.

Suppose such an $A$ centralizes a $v$-invariant $2$-subgroup $P$ that is not Sylow in $H$. By normalizer growth in a larger $2$-group, $N_H(P)/P$ is even. This quotient has an odd number of involutions, so $v$ fixes an involution $xP$ in it. Thus
$$
          P_1=P\langle x\rangle,\qquad [P_1:P]=2,\qquad
          x^v=xp\quad(p\in P).
$$
For $a\in A$ put $b_a=x^{-1}x^a$. The elements $x,x^a$ induce the same map on $P$, since $A$ fixes $P$ pointwise. Consequently
$$
 b_a\in C_H(P),\qquad b_a^v=p^{-1}b_a p=b_a,\qquad
 b_a\in V .
$$
The displacement observation on $V/B$, of order strictly less than $|H|$, gives $b_a\in B$. Now put
$$
                     F=V\cap C_H(P),\qquad K=O(F).
$$
We have $b_a\in B\cap F\le K$ since the intersection is odd normal in $F$. The new group $K$ is normalized by $A$ and by $x$. Indeed $A$ preserves $F$, and for $y\in F$ we have $y^x\in C_H(P)$ and $(y^x)^v=y^{xp}=y^x$. Also $K$ centralizes $P$.

The subgroup $KA$ normalizes $P_1K$ and induces the identity on $P_1K/K$, by $b_a\in K$. Again Sylow conjugacy gives
$$
                      KA=K N_{KA}(P_1).
$$
This normalizer centralizes $P_1$, which intersects $K$ trivially. Its terminal derived subgroup $A_1$ projects onto $D$ with solvable kernel, since $(KA)\cap H=K(A\cap H)$ is solvable. Finally $KA$ has solvable image on $V/B$, since $A$ acts trivially there and $K$ is solvable. Hence $A_1$ acts trivially on $V/B$, even though the correcting subgroup $K$ need not lie in $B$. Replace $A,P$ by $A_1,P_1$. This strict enlargement terminates at a Sylow subgroup, proving all three properties.

Let $L$ now be the image of the final $A$ in $\operatorname{Aut}(H)$. Its nontrivial images have order at least $|H|$. If $L=1$ then $D$ acts by inner automorphisms induced by $V$, since $A\le VD$ maps onto $D$. This forces $D$ to act trivially as $|V|<|H|$. It is thus enough to show $L=1$. Recall that
$$
            [L,P]=1,\quad [L,v]=1,\quad [L,V]\le B.            \tag{2}
$$

## 3. A central involution

Suppose $Z(H)\ne1$. It has even order since $O(H)=1$. There is an involution $a\in Z(H)$ fixed by $v$ by parity, and it belongs to $P$ so is fixed by $L$. Set $H_0=H/\langle a\rangle$, and put $T=C_{H_0}(v)$. On $T$ the homomorphism
$$
                     x\langle a\rangle\mapsto x^{-1}x^v
                          \quad\text{into }\langle a\rangle
$$
is well-defined by centrality and has kernel $V_0=V/\langle a\rangle$. Consequently $L$ acts trivially on $T/V_0$, and also on $V_0/O(V_0)$ by (2). The odd core $O(V_0)$ is normal in $T$. For each element of $T$ the displacements under $L$ therefore land in $V_0$ and vanish modulo $O(V_0)$ by the observation in §1, since $|V_0|<|H|$. Thus $[L,T]\le O(T)$.

Induction on $H_0$ gives $[L,H_0]\le O(H_0)=1$. Indeed the preimage of $O(H_0)$ has central Sylow subgroup of order two and therefore a characteristic normal odd complement by transfer. That complement is normal in $H$, hence trivial. Now $[L,H]\le\langle a\rangle$ vanishes by the same displacement observation. This proves (1) in this case.

## 4. Isolation

We may now assume $Z(H)=1$. If $L\ne1$ then this nontrivial perfect group has even order by Part I. Take **an involution in the image** $d\in L$, and use the semidirect product
$$
                             Y=H\rtimes\langle d\rangle .
$$
We do not need to lift $d$ to an involution of $A$ or $D$. The subgroup $P\times\langle d\rangle$ is Sylow in $Y$ by (2). To prove that $d$ has no distinct commuting conjugate it suffices to exclude
$$
                      d^s=dz,\qquad s\in H,\quad 1\ne z\in P.   \tag{3}
$$
Indeed any commuting conjugate lies in $C_Y(d)$ and can be placed in that Sylow subgroup by conjugacy in $C_Y(d)$. Every conjugate of $d$ has a conjugator in $H$.

Choose a nonidentity involution $a\in Z(P)$ fixed by $v$, possible by parity since $v$ preserves $P$. Here $P\ne1$ by $O(H)=1$ and $H\ne1$. Under (3) we have $a^{s^{-1}}\in C_H(d)$. The group $P$ is Sylow in $C_H(d)$, so multiplying $s$ on the left by a member of $C_H(d)$ we may assume
$$
                         b=a^{s^{-1}}\in P
$$
without changing (3). Both $a,b$ are fixed by the entire $L$. Hence
$$
                         s^{-1}s^\lambda\in C_H(a)
                                  \qquad(\lambda\in L),        \tag{4}
$$
since $b^s=b^{s^\lambda}=a$.

The group $H_1=C_H(a)$ is proper since $Z(H)=1$, and is preserved by $v,L$. Its fixed group at $v$ is $V\cap H_1$, on which all $L$-displacements lie in $B\cap H_1\le O(V\cap H_1)$. By induction $[H_1,L]\le O(H_1)$. Apply the observation in §1 to (4) modulo $O(H_1)$, using $|H_1|<|H|$. It gives $s^{-1}s^\lambda\in O(H_1)$ for every $\lambda\in L$. But $s^{-1}s^d=z$ by (3) and $[P,d]=1$. This contradicts its nonidentity $2$-power order.

The involution $d$ is isolated in $Y$. Since $Y/H$ has order two, $O(Y)=1$. Part III.1 makes $d$ central, impossible for a nonidentity element of the faithful action $L$. This proves (1).

## 5. Entry into the layer without an outer hypothesis

Let $X$ be finite with $O(X)=1$, $v$ an involution in $X$, and put
$$
         C=C_X(v),\quad R=O(C),\quad Q=O_2(X),\quad E=E(X).
$$
Here $E$ is the product of all components of $X$. Suppose $J\le C$ is perfect, its image in $C/R$ is a component and every nontrivial image of $J$ has size at least $m$. For each component $L$ of $X$ write $S_L=L/Z(L)$. We have
$$
        \bigl(|S_L|\le m\ \text{for every }L\bigr)
                  \quad\Longrightarrow\quad J\le E.           \tag{5}
$$
It also suffices that for each $L$ with $|S_L|>m$ every homomorphism $J\longrightarrow\operatorname{Out}(S_L)$ is trivial. This latter version handles simultaneous large and small host rows before one has any maximality.

We give the reduction, retaining the preliminary elementary arguments of [Universal §2](../lifting/Universal.md). In $C/R$ the component centralizes the image of the normal $2$-subgroup $C_Q(v)$, so $[J,C_Q(v)]=1$ by the odd kernel. Thus $[J,Q]=1$ by the commuting automorphism lemma of [Components §3.1](../../B5/Components.md), applied to each odd-order element of $J$. They generate since the quotient by the group they generate is a perfect $2$-group. The same conclusion follows directly from (1) on $H=Q$ **if** $|Q|\le m$, but we do not assume that bound. For the component and central-product calculations use Components §1.

The image of $C_E(v)$ is normal in $C/R$. The given component lies inside it or centralizes it. In the first case $J\le ER$ implies $J\le E$ by perfectness and odd solvability. In the second case
$$
                           [C_E(v),J]\le R.                   \tag{6}
$$
Each odd-order $j\in J$ normalizes each component $L$ of $X$. To see this let $\bar x$ be an involution in $S_L$, choosing it fixed by $v$ if $v$ normalizes $L$, possible by parity. Choose a lift $x$. If $v$ interchanges $L,L^v$ and $j$ moves $L$, then it sends that pair to a disjoint pair since it commutes with $v$ and has odd order. Use $w=xx^v\in C_E(v)$. If $v$ preserves $L$ but $j$ moves it, then $x^v=xc$ for $c\in Z(L)\le Q$, and use $w=x(x^j)^{-1}$, fixed by $v$ since $c^j=c$. The three factors $L,L^j,L^{j^2}$ are distinct in the latter case. In either case $w^{-1}w^j$ projects to an involution in the $L$-coordinate of $E/Z(E)$, impossible by (6). Thus $J$ normalizes each $L$.

For an interchanged pair $L,L^v$, $J$ normalizes the diagonal $\Delta=\{xx^v:x\in L\}$. By (6) we have $[\Delta,J]\le R\cap\Delta\le Z(\Delta)$, since the intersection is odd normal in the quasisimple $\Delta$. Perfectness of $\Delta$ means that $J$ centralizes it. Projection gives trivial action on both simple coordinates.

Suppose next that $v$ normalizes $L$ and $|S_L|\le m$. Put $S=S_L$, let $T=C_S(v)$, and let $T_0$ be the image of $C_L(v)$. Then
$$
              T_0\triangleleft T,\qquad [T,J]\le T_0,\qquad
              [T_0,J]\le O(T_0)\le O(T).                      \tag{7}
$$
Indeed on the preimage of $T$ in $L$ the displacement $x\mapsto x^{-1}x^v$ is a homomorphism to $Z(L)$. The fixed subgroup is its kernel, and $J$ acts trivially on the target by $Z(L)\le Q$. This gives the first two assertions. For the third use (6) and the image of $R\cap C_L(v)$, an odd normal subgroup in $T_0$. If $T=S$ then $v$ fixes $L$ by perfectness, $T=T_0$ and $J$ acts trivially. Otherwise the displacements of any element of $T$ by $J$, modulo $O(T_0)$, give the inverse homomorphism of §1 into $T_0/O(T_0)$ whose order is strictly less than $m$. Thus $[T,J]\le O(T)$, and (1) on $S$ proves that $[S,J]=1$. The order comparison was with the **simple quotient**, even if the covering center makes $|L|>m$.

For each remaining component the additional hypothesis in the mixed version gives inner action. In all cases we have inner action on every simple coordinate, hence on the corresponding quasisimple group since a central displacement on a perfect group is trivial. Products of the inner representatives act trivially on $Q$. Consequently
$$
                      J\le E C_X(QE)\le QE
$$
by the elementary self-centralizer lemma in Components §3.1. Perfectness gives $J\le E$, proving (5).

In [Universal §2](../lifting/Universal.md) the hypotheses on $J$ hold by its (3), using $m$ the maximal simple quotient order among components of all involution centralizers modulo odd core. Indeed a nontrivial image is perfect, and after dividing by the image of the odd kernel it remains nontrivial by solvability. Thus (5) replaces the entire outer hypothesis in that passage. It also applies at [Selection §1](../lifting/Selection.md) to a genuine component of $C$ of simple quotient order $m$, by projecting through $R$. In [NaturalSections §3](../lifting/NaturalSections.md), use the mixed version with $m$ the order of the source simple block. A residual host with $|S_L|<m$ cannot supply that composition factor and needs no outer test. For larger unbounded families the existing solvability tests suffice.

The argument concerns an actor satisfying (6). It makes no assertion about an arbitrary homomorphism into an outer group when the fixed-group premise is absent.

## 6. Uniformity

For (1) one may replace the initial actor by its image in the automorphism group before starting, since the image inherits the perfectness and size condition. On a table of size $n$ this costs at most $n^n$ possible maps. The adjusted groups in §2 live in one semidirect product of order at most $n^{n+1}$, with at most $n$ proper enlargements of the $2$-subgroup. Terminal derived groups and normalizers use the bounded subgroup searches of [I.1](../../OddOrder/01-arithmetic.tex). At each recursive call use the induced action on the smaller table, again with this bound in terms of its size. The induction can quantify over all tables up to the original order and all subgroups of their permutation groups, with the image-size test made by normal-subgroup masks. There are at most $\sum_{j\le n}j^{j^2}$ candidate tables. The group $Y$ in §4 has order $2|H|$ and the only appeal there is to the independent theorem of III.1. In (5) all further component, quotient, support and commutator calculations are on subgroups and sections of $X$. No unbounded minimization or classification assumption enters either argument.

## 7. Removing the size hypothesis entirely

**Strengthened theorem.** Assertion (1) holds for every finite perfect actor $D$. There is no requirement on the orders or types of any images of $D$. Similarly in (5), whenever $X$ has odd core one and $J\le C_X(v)$ is perfect with image a component modulo $O(C_X(v))$, we have $J\le E(X)$, with no additional comparison on the components of $X$.

Here are the changes to the proof, including all uses of size. The first observation and the test in the central quotient are due to the independent reviewer of §§1–4.

**Inversion of the displacements.** Suppose a perfect group $L$ acts on a group, $F$ is an $L$-invariant subgroup and $K$ normal in $F$ with $[F,L]\le K$. Let $x$ normalize $F,K$ and suppose $x^{-1}x^\lambda\in F$ for every $\lambda\in L$. If $x^{-2}(x^2)^\lambda\in K$ for all $\lambda$, then $x^{-1}x^\lambda\in K$ for all $\lambda$. Indeed put $b_\lambda=x^{-1}x^\lambda$. Modulo $K$ their inverses give a homomorphism of $L$ by §1, and
$$
                   (x b_\lambda)^2=x^2 b_\lambda^x b_\lambda
$$
says that $x$ inverts every element of its image in $F/K$. That image is therefore abelian, hence trivial. This also works if $x^2$ is fixed exactly, without needing $x^2\in F$.

**Sylow adjustment.** Induct on $|H|$ as before, now for all perfect actors simultaneously. Use the same initial choice and enlargement from §2. For the enlargement take $F=V\cap C_H(P)$ and $K=O(F)$ immediately after proving $b_a\in F$. Then $[F,A]\le F\cap B\le K$ and $x$ normalizes $F,K$ as shown there. Since $x^2\in P$ is fixed by $A$, the preceding inversion observation gives $b_a\in K$, precisely the inclusion needed for the adjustment. All corrected actors are still perfect and project onto the original one. If the final $A$ centralizes $H$, the original $D$ acts by inner automorphisms induced by $V$. Since $[V,D]\le B$, all such representatives lie in the preimage of $Z(V/B)$ inside $V$. This preimage is solvable by Part I and the perfect image is trivial.

**Central quotient.** In §3 use the observation with $F=V_0$, $K=O(V_0)$ for each $x\in T$. Here $T/V_0$ has order at most two, so $x^2\in V_0$ and $x^{-2}(x^2)^\lambda\in K$. This gives the induction hypothesis on $H_0$. The final displacements in $\langle a\rangle$ vanish by perfectness.

**Isolation with a maximal centralizer.** In §4 suppose (3) is possible. Among all such $z$ for the chosen $d$, maximize $|C_P(z)|$ and put
$$
                        T=C_P(z),\qquad Y_0=C_H(T).
$$
Then $T$ is Sylow at two in $C_H(d,z)$. Indeed a Sylow subgroup there containing $T$ can be conjugated into $P$ inside $C_H(d)$. It contains $z$, so the new conjugate of $z$ again occurs in (3), and its centralizer in $P$ contains the whole transported group. This proves the claim by maximality.

Every element of $T$ centralizes $dz=d^s$, hence $T^{s^{-1}}\le C_H(d)$. Multiply $s$ on the left by a member of $C_H(d)$ so that
$$
                      T^{s^{-1}}\le P.
$$
As $L$ fixes both $T$ and $T^{s^{-1}}$ pointwise, equation (4) now gives
$$
                       s^{-1}s^\lambda\in Y_0
                              \qquad(\lambda\in L).            \tag{8}
$$
Choose $a\in Z(P)$ of order two fixed by $v$ exactly as before. Since $a\in T$, $Y_0\le H_1=C_H(a)<H$. The group $Y_0$ is $L$-invariant. We do not need $v$ to preserve $T$ or $Y_0$. Induction applies to $H_1$ and implies
$$
               [Y_0,L]\le O(H_1)\cap Y_0\le O(Y_0).
$$
In particular $C_{Y_0}(d)$ maps onto $Y_0/O(Y_0)$ by odd fibers. Every $2$-subgroup $B_0$ of $C_{Y_0}(d)$ centralizes $T$ and $z\in T$, so $TB_0$ is a $2$-subgroup of $C_H(d,z)$. Thus $B_0\le T$ by the Sylow property and $B_0\le Z(T)$. Conversely $Z(T)\le C_{Y_0}(d)$. Surjectivity through the odd kernel proves that $Z(T)$ is Sylow in $Y_0$. It is central there by definition of $Y_0$, hence $Y_0$ is solvable by central Sylow transfer and Part I. The displacements (8) modulo $O(Y_0)$ give the inverses of a homomorphism into a solvable group, hence vanish by perfectness. This again contradicts $s^{-1}s^d=z\ne1$ and proves the strengthened (1).

**Layer consequence.** The only use of size in (7) before applying (1) can also be deleted. For $x\in T=C_S(v)$ choose a lift $y\in L$ with $y^v=yc$, $c\in Z(L)$. Then $c^v=c^{-1}$ and $y^2 c$ is fixed, so $x^2\in T_0$. Apply the inversion observation with $F=T_0$, $K=O(T_0)$ and the actor $J$. Indeed $T_0$ is normal in $T$ and (7) supplies both displacement premises. Thus $[T,J]\le O(T)$, and strengthened (1) gives trivial action on **every** simple coordinate preserved by $v$. The pair argument already gave this on the interchanged coordinates. In this branch $J$ centralizes $QE$, forcing $J\le QE$ and hence $J\le E$ as claimed.

For the uniform proof the same bounds in §6 apply, omitting the image-size test and adding a maximum over elements of $P$ satisfying (3). The nested induction still decreases only $|H|$. This gives the entry into the layer in Universal §2 and NaturalSections §3 for arbitrary finite groups. Maximality in Universal is still used **after** entry to prove full projection on each nontrivial simple coordinate.

## 8. A direct form for use in centralizers

There is a shorter layer argument once the strengthened action theorem is available. This useful simplification came from the independent review. It bypasses all the coordinate calculations in §5.

Let $X$ be finite with $O(X)=1$. Let $v$ be **any automorphism of order dividing two**, $C=C_X(v)$, $R=O(C)$. Suppose $J\le C$ is perfect and $JR/R$ is a component of $C/R$. For every normal $v$-invariant subgroup $Y$ of $X$ we have
$$
                     J\le Y\quad\text{or}\quad [J,Y]=1.       \tag{9}
$$
Indeed $C_Y(v)R/R$ is normal in $C/R$. If it contains the component, $J\le YR$ and $J\le Y$ by perfectness and odd solvability. Otherwise the component centralizes it, so
$$
                   [C_Y(v),J]\le R\cap Y\le O(C_Y(v)).
$$
Now $O(Y)=1$ by characteristicity in $Y$. Apply (1) in the unrestricted form of §7 with $H=Y$, the restricted automorphism and the conjugation action of $J$. This gives the second alternative.

Take $Y=O_2(X)E(X)$. Its centralizer in $X$ lies in $Y$ by [Components §3.1](../../B5/Components.md), since $O(X)=1$. Thus either conclusion of (9) gives $J\le Y$, and perfectness gives
$$
                               J\le E(X).
$$
This suffices directly in Universal §2 and NaturalSections §3. The additional assertions there concerning the size, form and place of nontrivial projections still require their own arguments. In particular containment in the layer of $X$ does not by itself prove centrality of the odd kernel on $J$.
