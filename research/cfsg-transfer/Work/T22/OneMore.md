# 22.8. A quadratic subgroup of cost exactly one above its rank

Use [22.7](Kernel.md), with its hypothesis on the normalized $p$-subgroup, and [22.4](Inactive.md) with [I](../T26/Cubic.md). Thus $p\ge5$, $P$ has elementary rank three, $S=T/U$ acts faithfully on $P$ in the lifted configuration $Y=UPT_1$, $P_0=C_P(A)$ has elementary rank at least two, and $P/P_0$ is cyclic. Here $A=\Omega_1 Z(U)$, $Z=\Omega_1 Z(T)$, $X$ is a minimal escape over $T$ in a proper $2$-local, $R=O_2(X)$, and
$$
               E=\langle Z^X\rangle\le U,\quad C_T(E)=R,\quad
                D=UR/R\triangleleft T/R .
$$
Every nonidentity member of $A$ is controlled by the plane centralizing $A$. In particular $C_G(E)$ has order prime to $p$. Indeed $C_G(E)\le H\cap H^x$ for each $x\in X$ by control at $Z$ and $Z^x$, and $X$ escapes $H$.

**Theorem 22.8.** Assume the strict displacement condition
$$
        d_E(B)>r_2(B)\qquad(1\ne B\le T/R\text{ elementary}).        \tag{1}
$$
Then $E$ is a nontrivial simple binary $X/R$-module. There is an elementary subgroup $B\le D$ of rank $b$ with
$$
 \begin{gathered}
     b\ge r_2(B\cap Z(D))\ge m,\qquad
          m=\min\{j>0:2^j\equiv\pm1\bmod p\}\ge2,\\
                    [E,B,B]=1,\qquad d_E(B)=b+1 .                  \tag{2}
 \end{gathered}
$$
This conclusion is stronger than a cost at most rank plus three. In particular it requires a plane central in $D$ in the same quadratic subgroup. It does not require normality of $B$ in $D$ or of $D$ in $X\cap H$.

## 1. The elementary orbit and a minimal subgroup

The group
$$
                             V=A\langle E^P\rangle
$$
is elementary and normal in $Y$. In fact each $E^a$ is normal in $U$ and contained in $U$. Two such groups normalize each other. If they did not commute, the fixed codimension in each would strictly exceed the rank of the other modulo its centralizer there by (1). These ranks are precisely the two codimensions in reverse order. The translates therefore commute, and the normality follows from the normalization of $E,P$ by $T_1$. The group $P$ acts faithfully on $V$ by the $p'$-centralizer of $E$.

Use hats for images acting on $V$. The graded action on the direct sum of simple $Y$-factors is trivial on $U$, and faithful on $P$ since the kernel acts triangularly. Thus $C_T(V)\le U$ by the faithful action of $S$ on $P$, and $C_T(V)\le R$ since $E\le V$. There is an induced projection $\pi:\widehat T\to S$ with kernel $\widehat U$. For every elementary $L\le\widehat T$ we have
$$
                       d_V(L)\ge m\,r_2(\pi L)                       \tag{3}
$$
by [22.6 §1](Active.md) on that graded action. The displacement on $V$ is at least the sum of those on a composition series.

The actions of $\widehat U$ on $E^a$ give epimorphisms $\rho_a:\widehat U\to D$, using transport by $a^{-1}$, with trivial common kernel. Write $\rho=\rho_1$. For elementary $B_0\le\widehat U$, take any succession of strict kernel drops, restricting at each step to the kernel on one more $E^a$, until the group is trivial. If there are $t$ steps, then
$$
                        d_V(B_0)\ge r_2(B_0)+t .                    \tag{4}
$$
Indeed a rank drop $v$ gives a gain in the common fixed space at least the cost on that $E^a$, at least $v+1$ by (1). This applies in any order, including steps on arbitrary specified labels.

For an elementary subgroup acting on $V$ write its excess for the fixed codimension minus its rank. By comparison with $(J_0\cap R)E$, (1) puts every largest elementary $J_0$ of $T$ in $R$. Thus $J(T)=J(R)$ is normal in $X$. Some largest $J_0$ leaves $U$, since otherwise $J(T)=J(U)$ is normalized by $P$ as well, contrary to containment. Comparing with $C_{J_0}(V)V$ gives a nonidentity elementary image in $\widehat R$ of nonpositive excess.

Choose a **nonidentity** elementary $L\le\widehat R$ of minimum excess, then of minimum order. Write
$$
            B_0=L\cap\widehat U,\quad S'= \pi L,\quad
            k=r_2(S'),\quad u=r_2(B_0),\quad F=C_V(L).
$$
Then $1\le k\le3$ by (4) and [22.1](Sectional.md), and $u>0$ by (3). In particular $d_V(L)\le u+k$.

We record two consequences of the minimum choice.

1. **Quadraticity.** We have $[V,L,L]=1$. Otherwise choose $v$ with $[v,L]\not\le F$, and let $L_0$ stabilize $v+F$. For $l\in L$, $v^l-v$ is fixed by $L_0$, by commutation and $[v,L_0]\le F$. Thus the orbit of $v+F$ has size at most $|C_V(L_0):F|$. In fact its differences span a proper subspace of $V/F$. The image of $v$ is outside the span of these differences since its cyclic $L$-submodule in $V/F$ has nonzero coinvariants by the fixed-vector argument on the dual. Hence $r_2(L/L_0)<\dim V/F\le r_2(L)$, so $L_0$ is nonidentity and proper. But $d_V(L_0)-r_2(L_0)\le d_V(L)-r_2(L)$ by the orbit bound, impossible.
2. Put $C=\Omega_1 Z(\widehat U)$ and $C_2=\{c\in C:[c,L,L]=1\}$, using conjugation. Then
   $$
                             [C_2,L]\le B_0 .                        \tag{5}
   $$
   Indeed $L^c$ commutes with $L$ for $c\in C_2$ and lies in $\widehat R$ since $R$ is normal in $T$. Also $L^c\cap L\ge B_0\ne1$ because $c$ centralizes $\widehat U$. The sum of the fixed spaces of $L,L^c$ lies in the fixed space of their intersection, so
   $$
            d_V(LL^c)+d_V(L\cap L^c)\le d_V(L)+d_V(L^c).
   $$
   The ranks have equal sums. Both groups on the left therefore minimize the excess, forcing $L\cap L^c=L$. This gives (5).

## 2. Detection on the center

The actions of $P$ and $S'$ on $C$ extend to $P\rtimes S'$ since inner actions of $\widehat U$ are trivial there. The map $\rho:C\to\Omega_1 Z(D)$ is fixed pointwise as a map by $S'$, since the lifts in $L$ centralize $E$. The maps $\rho_a$ on $C$ are its $P$-translates and jointly injective.

Set $S_0=C_{S'}(P/P_0)$. We claim
$$
                               C_{S_0}(C)=1 .                        \tag{6}
$$
Here is the adaptation of [CentralCosts §1](../../HighRank/three/CentralCosts.md). Take $K=C_{S_0}(C)$ and $P'=[P,K]\le P_0$. Then $P'$ is normal in $P$ by the commutator identity, and $[P',K]=P'$ by coprime action. It fixes $C$, hence all of $Z(\widehat U)$ by induction on order using squares and oddness.

Let $Z_i$ be the upper central series of $\widehat U$. If $P'$ fixes $Z_i$, the kernel on $Z_{i+1}$ of $\rho$ modulo $Z(D)$ is $P'$-invariant. Indeed membership is tested by $\rho([v,w])=1$ for all $w\in\widehat U$, and these commutators lie in $Z_i$. The kernel is also preserved by $\widehat U$ and by the $T_1$ lifts of $K$. On the quotient these lifts act as operators from $\widehat U$, since the corresponding members of $L$ centralize $E$. This operator group is a $2$-group normalized by $P'$, so $[P',K]=P'$ acts trivially on that quotient by oddness. Thus $\rho([Z_{i+1},P'])\le Z(D)$, also at every $\rho_a$ by normality in $P$. The joint injectivity gives $[Z_{i+1},P']\le Z(\widehat U)$, fixed by $P'$, so this commutator vanishes by coprime action. This proves by induction that $P'$ centralizes $\widehat U$.

If $[V,P']$ were nonzero, it would have a nonzero $U$-fixed vector by this commutation. That vector would lie in $A$ and be fixed by $P'\le P_0$, contrary to coprime decomposition. Thus $P'=1$ by faithfulness on $V$, proving (6).

We specify the sign choices used below. Refine the upper central series of $P$ to $S'$-invariant steps of order $p$, using the elementary power layers and simultaneous signs. At each step choose a lift $a$ of a generator with a prescribed sign character $\alpha$ of $S'$. For the trivial sign take a fixed lift by parity. For a nontrivial sign lift first fixed by its kernel, then take a difference under a negative member. This is inverted by the negative member, fixed by the kernel and nonzero at that step by oddness. The resulting list generates $P$ and permits cyclic transversals in either order at each successive step. We use additive binary characters, with value one denoting inversion.

If $s\in S_0$ is nonidentity, it acts nontrivially on $C$ by (6). In fact
$$
                               [C_2,s]\ne1 .                         \tag{7}
$$
Otherwise take one of the sign lifts $a$ inverted by $s$ and acting nontrivially on $C$. Such a lift exists because an $s$ centralizing every acting lift would act on $C$ commuting with $P$, and would then fix all $\rho_a$, hence $C$. Diagonalize $a$ over a splitting field. In a nontrivial weight take a nonzero vector fixed by the positive kernel of its sign on $S'$, using the fixed-vector property. Its translate by $s$ is on the opposite weight. On the span of those two vectors the action of $S'$ factors through the sign, so all second differences vanish and $s$ moves the first vector. Scalar extension commutes with the linear equations defining $C_2$, proving (7).

## 3. The possible moving cyclic quotient

We prove $S'=S_0$. Otherwise $S_0$ is a hyperplane, since $P/P_0$ is cyclic and $S'$ elementary. On $A$ a member of $S'$ inverting the nontrivial cyclic quotient costs at least $m$, by (2) of 22.6. Since $A\le C_V(B_0)$, comparison with (4) gives
$$
       u+k\ge d_V(L)\ge d_V(B_0)+d_A(L)\ge u+1+m.
$$
Thus $k=3,m=2$ and equality holds throughout. In particular every succession of kernel drops for $B_0$ has just one step. At every $a$, $\rho_a|_{B_0}$ is therefore either injective or zero.

Also $C_V(B_0)=F+A$. On $A$ all of $S_0$ acts trivially. Indeed take any negative element of $S'$ on $P/P_0$. The full displacement cost on $A$ is just two, accounted for by its inversion on one orbit of the nonzero cyclic weights and their inverse and Frobenius translates. More explicitly the cyclic weights have $p$-power orders. A nonzero weight has at least $2m=4$ members under doubling and negation by reduction to order $p$. It follows that the moving weight spaces in this orbit have multiplicity one, and no other nonzero weight can occur. The positive kernel fixes each of those spaces pointwise by the odd order of its scalar group. The zero-weight space has zero cost by equality. Hence the preimage of $S_0$ in $L$ centralizes $C_V(B_0)$.

For every sign lift $a$ of §2 choose $1\ne s\in S_0$ fixing it, since $r_2(S_0)=2$. Then $\rho_a([C_2,s])=1$ by the $S'$-equivariance of the family of maps and $\rho$ being fixed. By (5) and (7), $\rho_a$ is not injective on $B_0$, so is zero there. Thus $E^a\le C_V(B_0)$ and the preimage of $S_0$ in $L$ fixes $E^a$.

In fact $S_0$ fixes every sign lift $a$ in $P$. If some $s\in S_0$ inverts $a$, a lift in $L$ sends $E^a$ to $E^{a^{-1}}$, since it differs from the $T_1$ lift by a member of $\widehat U$, which preserves each label. Thus $E^a=E^{a^{-1}}$ and $a$ normalizes $E$ by odd order. On $E$ the actions of $a$ and $a^{-1}$ then agree modulo the action of $U$. Indeed the lift in $L$ fixes $E$ pointwise and the representative in $T_1$ differing from it by an operator from $U$ inverts $a$. As $a$ normalizes $U$, its square acts through this $2$-group, so $a$ centralizes $E$. This contradicts $p\nmid |C_G(E)|$ for nonidentity $a$. Consequently $S_0$ fixes all generators of $P$, impossible. We have proved $S'=S_0$.

## 4. Separating the signs at their last nontrivial layers

The issue here is that the center of $D$ may be noncyclic. We require independent labels for $k$ kernel drops even when several central directions occur at one label.

Use the $U$-central filtration of $E$,
$$
       E_0=0,\qquad E_{h+1}=\{e\in E:[e,U]\le E_h\},
       \qquad V_h=\sum_{a\in P} E_h^a .
$$
It exhausts $E$ by fixed vectors, and $V_h$ is $Y$-invariant by transport. The target $V_1\le A$ is fixed pointwise by $L$. In fact $E_1=E\cap A$ is fixed by $L$, and on $A$ the action of $L$ commutes with that of $P$ since $S'=S_0$. Thus it fixes all $E_1^a$.

Write $C(h)=C_C(V_h)$, descending from $C(0)=C$ to $1$, since $C$ also fixes $A$. For each $h>0$ we have a $P\rtimes S'$-equivariant embedding
$$
     C(h-1)/C(h)\longrightarrow
                  \operatorname{Hom}(V_h/V_{h-1},V_1)              \tag{8}
$$
by taking differences. Indeed a $c\in C(h-1)$ fixes $V_{h-1}$ and commutes with $\widehat U$. On each $E_h^a$ its differences are therefore fixed by $U$ and lie in $E_1^a$. Since $C$ fixes $V_1$, the map is linear on the indicated quotient. The image action of $S'$ on the right is quadratic, by §1 on the source space $V_h/V_{h-1}$ and the trivial action on the target $V_1$. For the dual action use inversion and commutation of the generators of $S'$.

Let $K_h=C_{S'}(C(h))$, ascending from $1$ by (6) to $S'$. At each strict increase the sign lifts $a$ of §2 which move the map $\rho|_{C(h-1)}$ and are negative for some member of $K_h$ have characters spanning the dual of $K_h/K_{h-1}$ on restriction. Indeed any lift moving that map has character trivial on $K_{h-1}$. Otherwise it would be inverted by a member centralizing $C(h-1)$ and thus act trivially there. If $s\in K_h$ fixes all the lifts moving that map, then it fixes the orbit of the map under $P$ pointwise. To check this use the successive cyclic transversals of §2. At a step whose lift fixes the map use its powers first, which adds no new orbit points. Otherwise use the powers last, which preserves the pointwise assertion by commutation with $s$. The orbit maps are jointly injective on $C(h-1)$, so $s\in K_{h-1}$ as claimed.

Choose a basis at each step, obtaining $k$ lifts $a_i$ with independent sign characters $\alpha_i$ on $S'$ by triangularity. At the step $h$ of $\alpha_i$ put
$$
                       D_i=[C(h-1),a_i].
$$
Since $a_i$ is inverted by some member of $K_h$, it acts trivially on $C(h)$. Thus $D_i$ embeds into (8) by coprime decomposition. It is $S'$-invariant and $S'$ acts quadratically there. In fact the kernel of $\alpha_i$ acts trivially on $D_i$. In each nonzero $a_i$-weight space an operator in this kernel preserves the space, whereas a negative operator exchanges it with the opposite space. Applying first the former difference and then the latter would be nonzero if the former were nonzero. This contradicts quadraticity.

Let $s_i$ be the dual basis in $S'$ and put $J_i=[D_i,s_i]$. Then $D_i\le C_2$ and $J_i\le B_0$ by (5). We have
$$
       r_2(J_i)\ge m,\qquad
       \rho_{a_i}(J_i)\ne1,\qquad \rho_{a_j}(J_i)=1\ (j\ne i).       \tag{9}
$$
Indeed $D_i$ is nonzero as $a_i$ moves $\rho$ on $C(h-1)$. On its nonzero weights $s_i$ exchanges the opposite spaces, giving the dimension bound by Frobenius. Also $D_i=J_i+J_i^{a_i^{-1}}$ by the two complementary graphs of the inversion and its translate. Since $\rho(J_i)=1$ but $\rho(D_i)\ne1$, the second assertion follows. For $j\ne i$ use that $s_i$ fixes $a_j$ and fixes $\rho$.

## 5. Accounting for all the excess

By (9), starting the kernel comparison for $B_0$ on the $k$ indicated labels gives $k$ consecutive nonzero drops in any order. Equations (4) and $d_V(B_0)\le d_V(L)\le u+k$ leave no further drop and force equality at each step. In particular $\rho_{a_i}$ is injective on $J_i$, since a nonidentity kernel there would survive all $k$ drops. Taking the $i$th label first gives
$$
                 B=\rho_{a_i}(B_0)\le D,\qquad d_E(B)=r_2(B)+1 .
$$
It acts quadratically by quadraticity of $L$ on $V$. Moreover $B\cap Z(D)$ contains $\rho_{a_i}(J_i)$ as $J_i\le C$, giving (2).

Finally M1 applied to $B$ shows that $E$ has just one nontrivial simple factor, since $2b>b+1$ at $b\ge2$. There is no nonzero $X$-fixed vector by control in $Z$ and no trivial quotient by the odd orbit sum of [22.4 §5](Inactive.md). Thus $E$ is simple.

## Bounds

The choice of $L$ and all subsequent kernels are searches in explicitly given finite groups acting on a subspace of an elementary subgroup of $G$. All group images have at most $|G|$ elements, and their subgroups are given by masks. Each filtration has at most $|G|$ strict steps. The sign lists, coset adjustments, equations for centralizers and linear maps and the sum over the odd orbit are bounded by the finite-table constructions of 22.2 and 22.4. For a cyclic lift of order $p^a$ one may use a splitting field of size $2^f$ with $f\le p^a\le |G|$ by the elementary unit-group bound. No global ranking of unbounded derivations is needed.
