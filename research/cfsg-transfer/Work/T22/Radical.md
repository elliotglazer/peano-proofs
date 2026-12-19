# 22.13. The natural plane lies in the two-core

Keep the data and single natural plane hypothesis of [22.12](Opposite.md), including $p\ge5$, the faithful action of $S=T/U$ on $P$ of elementary rank three, and the permitted field group $\Gamma$. Put
$$
                 Q=O_2(H),\qquad Y=UPT_1,\qquad
            D=UR/R,\qquad m=\min\{j>0:2^j\equiv\pm1\bmod p\}.
$$

**Theorem 22.13.** $E\le Q$.

This proof does not require that any translate of $E$ fail to commute with it. In particular it applies before any comparison of two $H$-labels outside the projective line. The proof also works for larger elementary rank if the same hypotheses on $Y$ and the primitive action are available.

## 1. An elementary radical in the contrary case

The image of $Q$ in $M/C$ is a normal $2$-subgroup, since $Q\le T\le M$ and $M\le H$. Hence it acts by translations. Indeed after factoring out the translations the odd torus is normal with faithful field action, so a normal $2$-subgroup centralizes it and is trivial. This includes $q=2$, when there is no field group.

Suppose $E\not\le Q$. Then
$$
               [E,\Omega_1 Z(Q)]\ne1 .
$$
In fact $[E,Q]\le\Delta$. If $E$ centralizes $\Omega_1Z(Q)$, either $Q$ centralizes $E$ and $E\le Q$ by characteristic two, or $[E,Q]=\Delta\le Z(Q)$. In the latter case $E$ acts trivially on $Q/Z(Q)$ as well. The kernel in $H$ of both actions on $Q/Z(Q)$ and $\Omega_1 Z(Q)$ is a normal $2$-group. Any odd-prime-order member fixes the whole center by its power layers, hence fixes $Q$ by the central differences and odd order. Then it lies in $C_H(Q)\le Q$, impossible. Thus again $E\le Q$.

By torus conjugation, the image of $\Omega_1 Z(Q)$ on $E$ is therefore the entire translation group. Select an elementary subgroup $B\le\Omega_1 Z(Q)$ mapping isomorphically to it. Use the projective points $i$ and the associated $H_i$ from 22.12. With $Q_i=O_2(H_i)$ put
$$
       L_i=R\cap Q_i,\quad Q_i=L_i B_i,\qquad
       R^+=\langle L_i:i\rangle,\qquad O=\langle B^X\rangle ,
$$
where $B_i$ runs over the transported choices at $i$. Each $Q_i$ is well defined by normality under the point stabilizer, and lies in the corresponding $T_i$. We have
$$
              \Delta_i\le L_i,\qquad [R,B_i]\le L_i,\qquad
                           [L_i,B_i]=1 .
$$
The first inclusion follows since the translation displacements of $E$ are in $Q_i\cap E$ and $E\le R$. Thus $E\le R^+$.

## 2. The natural copies

Here $\bigcap_i L_i=1$ because the intersection is normal in $X$ and centralized by $O$. A nontrivial intersection would contain a nonidentity member of $\Omega_1 Z(T)$, placing $O$ in $H$ by control, impossible since $O$ projects onto $\mathrm{SL}_2(q)$.

The two-axis calculation of [22.12 §§2–3](Opposite.md) applies to the $L_i$ directly with trivial intersection. Its inputs are normality of each in $R$, the two commutator assertions just displayed, and transitivity of opposite translations. For clarity, a common member of two axes is fixed by lifts at both points so belongs to all axes. Thus different axes commute by normality. Differences of a member of one axis under opposite lifts are commuting elements of order at most two since the lifts are involutions fixing their own axis. Squares are therefore fixed by both sets of lifts and vanish. The two axes generate all the others by invariance under the opposite lifts. Shear uniqueness and the block equations in 22.12 §3 now give
$$
             R^+=L_i\oplus L_j\quad(i\ne j),\qquad
                     d=\dim_{\mathbf F_2} L_i\ge f,\qquad f\mid d ,
$$
with $R^+$ elementary and a sum of $d/f$ natural $k$-planes under $O$, for $k=\mathbf F_q$. In particular each $Q_i=L_iB_i$ is elementary.

Since $[R,O]\le R^+$, the action of $R$ on $R^+$ commutes with $O$. Thus
$$
              C_* = C_R(R^+) = C_R(L_i)\triangleleft X               \tag{1}
$$
for each $i$, by taking all translates of one axis. It contains $R^+$. As $[C_*,B_i]\le L_i\le Z(C_*)$ and $L_i$ is elementary, the lifts $B_i$ centralize $\Phi(C_*)$. The same normal subgroup and control argument forces $\Phi(C_*)=1$, so $C_*$ is elementary.

## 3. Projecting an opposite axis

Work at the original point $i$, with $U,Q,Y$ there. Fix any opposite $j$. Put
$$
             c=\dim L_j/(L_j\cap U).
$$
We claim $c=0$.

First suppose $D$ has a nontrivial field part. Since the translations lift to $B\le Q$, some $u\in U$ induces a pure nonidentity field operator, choosing $j$ as the other coordinate line. In $O$ take a lift of a torus element fixing $i,j$ and moved by this field operator. Its commutator with $u$ is in $O\cap K$, where $K=O_{p'}(H)$, and induces a nonidentity torus member. This uses normality of $O$ in $X$, and of $K$ in $H$ containing $u$ and the torus lift in $M$. On $L_j$ this commutator acts as a nonidentity field scalar by §2. Thus its differences with $L_j$ fill $L_j$ and lie in $R\cap K\le U$.

Now suppose $D$ has no field part. Since $U=(R\cap U)B$, the action of $U$ on $Q/L_i$ is trivial. Put $Q_1=[Q,U]\le L_i$. We use a composition series of the binary $Y$-module $Q$ refining $Q_1$. The sum of the simple factors is faithful on $P$ since $Q$ is elementary with $C_H(Q)\le Q$ and the kernel on all factors acts by a $2$-group. The subgroup $U$ acts trivially on the factors by normality and fixed vectors. Thus the resulting action of $P\rtimes S$ is faithful on $S$ as well. On this sum the image of $L_j$ has fixed codimension at least $mc$, by the elementary weight bound of [22.6 §1](Active.md). This sum has fixed codimension at most the codimension on $Q$ itself, at most $f$ since $L_j$ fixes $L_i$ pointwise. Consequently
$$
                               mc\le f .                              \tag{2}
$$
If $c>0$, then $Q_1\ne L_i$ since $L_j$ fixes both $L_i$ and $Q/L_i$. But $Q_1$ contains the $k$-span of $L_j\cap U$ on the opposite axis $L_i$ via the shear identification. Indeed $[L_j\cap U,B]$ gives precisely all the scalar multiples under that identification. A proper $k$-subspace loses at least $f$ binary dimensions, so $c\ge f$, contradicting (2) as $m\ge2$. This proves the claim in either case.

## 4. The normal elementary group

We have $R^+\le U$. Now $L_i$ is invariant under $Y$. In fact $L_i$ is normal in $T$ and is the only $U$-invariant subspace of $Q$ of its dimension. For $v\in Q\setminus L_i$ the displacement $[v,L_j]$ fills $L_i$ by its nonzero translation parameter. A $U$-invariant subspace containing $v$ therefore properly contains $L_i$. Since $Y$ normalizes both $U,Q$, the assertion follows.

The action of $C_*$ on $Q$ fixes $L_i$ and $Q/L_i$ pointwise. Taking the simple $Y$-factors refining $L_i$ and using the same faithfulness argument as in §3 gives $C_*\le U$. Moreover
$$
                         C_U(L_i)=C_* B .
$$
Indeed a field action is detected on $\Delta_i\le L_i$, and the translations lift to $B$, which centralizes $L_i$. Apply (1) to what remains.

If $d>f$, then $C_*$ is the unique elementary subgroup of maximum order in $C_*B$. Any elementary subgroup outside it loses at least $d$ dimensions in its intersection with $C_*$ since a nonzero translation has displacement rank $d$ on $R^+$. It gains at most $f$ on projection.

If $d=f$, we have $L_i=\Delta_i$, $R^+=E$ and $C_*=R$. Also $C_R(B)=\Delta_i$ since $R$ centralizes $L_i$ and $C_H(Q)\le Q$. For a largest subgroup outside $R$ equality in the dimension comparison would require full projection onto the translations. Its intersection with $R$ would therefore lie in $\Delta_i$. Thus $R$ is still unique unless $\dim R=2f$. In that last case $R=E$, and modulo $\Delta_i$ the square of a lift with coordinates $x$ in $E/\Delta_i$ and $t$ in $B$ is $xt\in\Delta_i$. Hence the only maximal elementary subgroups are $E$ and $Q$. Every member of $Y$ normalizes $Q$, so it also preserves the other choice.

In all cases $C_*$ is normalized by $Y$ and $X$. This contradicts containment since it is a nonidentity $2$-group and $Y$ contains a $p$-plane of $H$. This proves the theorem.

## Checks and transfer

The rank in (2) is for an elementary subgroup of $S$, obtained from the actual elementary axis $L_j$. The graded comparison is only made after specifying a $Y$-invariant subspace. In particular §3 does not presume that $P$ preserves $L_i$. The order tests, composition series, scalar spans and centralizers are bounded by finite subgroup and subspace enumerations as in 22.12.
