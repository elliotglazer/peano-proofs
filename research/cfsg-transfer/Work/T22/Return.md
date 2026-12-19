# 22.14. Returning to the original two-local at a single plane

Use [22.13](Radical.md), with the single natural plane of [22.12](Opposite.md). Write $K=O_{p'}(H)$, $Q=O_2(H)$ and $Y=N_H(U)$. In particular $E\le Q$. The subgroup $UPT_1$ of $Y$ induces $P\rtimes S$ over $U$.

**Proposition 22.14.** Assume $UR/R$ consists of translations, allowing a field group in $T/R$. Then the hypotheses of 22.12 are impossible.

The proof will also give two implications when $UR/R$ contains field operators. The arguments in §§2 and 5 use only the particular assumptions stated there.

## 1. Finding an opposite translate

First
$$
                  V=\langle E^Y\rangle\le Q
                  \quad\text{is elementary}.
$$
Indeed if $E^h$, $h\in Y$, does not commute with $E$, the reciprocal translation actions are full as in 22.12 §1. That proof applies to any element normalizing $U$, up to its use of odd order. Here the group $F$ there equals $U$ by the absence of field operators in $UR/R$. If $R\cap U$ is elementary, the two-axis square calculation makes it one of just two maximal elementary subgroups of $U$. Its orbit under $Y$ has odd length, since $T\le Y$ normalizes it and is Sylow there. It cannot move to the other choice under $h$. Thus $R\cap U$ is not elementary. Now 22.12 §§2–5 apply without further reference to the order of $h$ and give the same contradiction. This proves the assertion.

Put $A=\Omega_1 Z(U)$ and $W=AV$. Since $A\le Z(Q)$, $W$ is elementary. We have $[W,U]\le A$ by the translations at $E$ and transport by $Y$. On $W$, $P$ is faithful since $p\nmid |C_G(E)|$. On the sum of simple $UPT_1$-factors it is still faithful by triangularity, while $U$ acts trivially. Hence $C_T(W)\le U$ by faithfulness of $S$ on $P$, and $C_T(W)\le R$ since $E\le W$.

Use the graph of [22.10 §4](Layers.md) with vertices for $X,Y$ and edges for $T$. Take nearest $Y$-vertices with noncommuting $W$-groups. Such a pair exists since otherwise the nontrivial elementary join would be normalized by $P$ and $X$, contradicting containment. Along a shortest path both groups reach the opposite end edge. At each intermediate $X$-vertex the passing group commutes with its $E$ by the preceding $Y$-vertex and so lies in $R$. At an intermediate $Y$-vertex it commutes with its $W$ and hence lies in $U$. Both subgroups lie in all incident edge groups. Therefore at the endpoints $i,j$ we have $W_i\le T_j$, $W_j\le T_i$.

If the $H$-labels differ, [22.10 §§2–3](Layers.md) give $[W_i,W_j]=1$. Explicitly use $W$ here in place of the second central layer called $V$ there. Those two sections need only $A\le W$, $[W,U]\le A$, $W$ elementary and normal in $UPT_1$, faithfulness of $P$ on $W$ and of $S$ on $P$, and $P/C_P(A)$ cyclic with $r_p(C_P(A))\ge2$. These are all available by [22.7](Kernel.md) and the preceding paragraphs. In particular the strict cost hypothesis in 22.10 is not needed in this comparison.

Thus the two $H$-labels agree. Both $W$-groups lie in the same $Q$, with the $A$-groups in its center. Some pair of plane generators must fail to commute. Since strong embedding gives $N_G(H)=H$, transporting back we obtain
$$
                      B=E^h,\quad h\in H,\qquad [E,B]\ne1 .         \tag{1}
$$
Here $h$ need not normalize $U$.

## 2. The common two-core calculation

For this section suppose (1) and $E\le Q$, allowing field operators in $UR/R$. At each projective point the image of the corresponding $Q$ consists of translations by the normal $2$-subgroup observation of 22.13 §1. Thus $E,B$ normalize each other in $Q$ and
$$
               [E,B]=\Delta=\Delta^h,\qquad E\cap B=\Delta .
$$
A nonzero translation displaces onto the full line and centralizes precisely that line. Applying this on both sides gives full reciprocal projections and the intersection assertion.

Use the projective points as labels $i$, writing $Q_i=O_2(H_i)$ and $B_i$ for all transports of $B$ at $i$. Put
$$
     L_i=R\cap Q_i,\qquad J=\bigcap_i L_i,\qquad
     R^+=\langle L_i:i\rangle,\qquad O=\langle B^X\rangle .
$$
As $Q$ acts by translations on both planes and $Q\le T\cap T^h$, we have
$$
        Q_i=L_i B_i,\quad [R,B_i]\le L_i,\quad
         [L_i,B_i]\le\Delta_i,\qquad E\le J.
$$
Consequently [22.12 §§2–4](Opposite.md) apply with these $L_i$ in place of the subgroups $R\cap K_i$ there. The changes are that **no** rank bound on $L_i/J$ is taken from $S$, and that a field argument below will be made on $R/(R\cap U_i)$ instead. Here are the precise conclusions used.

* $J$ is elementary, and $R^+/J$ is the direct sum of two opposite axes $D_i=L_i/J$, $D_j=L_j/J$ for any $i\ne j$. Under $O$ it is a sum of natural $k$-planes. The torus at two chosen axes acts on them by inverse scalars.
* $[J,O]\le E$, $[J,R^+]\le E$ and $Q_i'=\Delta_i$. In particular $\Delta\triangleleft H$. Commutation gives an $O$-invariant alternating binary bilinear map on $R^+/J$ into $J/E$, vanishing on each axis. In the two opposite axis coordinates this map is balanced over $k$. Indeed the torus sends $(x,y)$ to $(tx,t^{-1}y)$ for every $t\ne0$, which gives balance by replacing $y$ by $ty$.
* $J_0=C_J(R^+)$ lies in $Z(R)$. The commutator embeds $J/J_0$ into $\operatorname{Hom}_{\mathrm{SL}_2(k)}(R^+/J,E)$, identified by restriction to either axis with its $k$-linear dual. Also $O$ acts on $J_0$ through $\mathrm{SL}_2(k)$ and $\dim J_0/E\le f$, with $J_0=E$ if $f=1$.

These conclusions include the possibility of zero axes. They only use the arguments through the cocycle computation of 22.12 §4, omitting the projection bound, its consequences on field sizes and the final estimate on $U$.

Write $N_i=R\cap K_i=R\cap U_i$. If $UR/R$ has a nonidentity field part, we immediately have $R^+\le N_i$. At one label $i$ choose another $j$ and adjust an element of $U_i$ by $B_i$ to induce a pure field operator in these coordinates. Commute it with a lift in $O$ of a two-point torus member moved by the operator. The commutator belongs to $O\cap K_i$ since $O$ is normal in $X$ and $K_i$ normal in $H_i$. Its action on $D_j$ is a nonidentity scalar. Since $J\le N_i$ and the differences with $L_j$ lie in $N_i$, this gives $L_j\le N_i$. As $L_i\le N_i$ we obtain the claim. In this case skip to §5.

## 3. A centralizer test in the common intersection

Return to the case where $UR/R$ has no field part. For the original point $i$, we have
$$
       z\in J\setminus\Delta_i\quad\Longrightarrow\quad
                         C_X(z)\not\le H_i .                        \tag{2}
$$
If $z\notin J_0$, the map from §2 associated with $z$ is nonzero, hence onto the natural plane. Thus $[z,R^+]=E$. Every element of $O$ moves $z$ by an element of $E$ and can be adjusted by $R^+$ to fix $z$, so (2) follows. For $z\in E\setminus\Delta_i$ take the translations at its own different line.

Suppose $z\in J_0\setminus E$, so $q>2$. Take $i$ as the upper axis, and another axis as lower. Write $z=z_0+(x,y)$ with $z_0$ the unique torus-fixed representative modulo $E$. By the cocycle computation of 22.12 §4, upper translations $u(t)$ send this vector to
$$
                   z_0+(x+ty+\sqrt t\,a,\ y)
$$
for a fixed $a\ne0$. The interchange of the axes fixes $z_0$ since it normalizes the torus and fixes $J_0/E$, so lower translations have the corresponding formula with coordinates exchanged. If $x\ne0$, taking lower parameter $(a/x)^2$ gives a nonidentity lower translation fixing $z$. Otherwise first make $x$ nonzero by an upper translation, possible since $q>2$ and $a\ne0$. Conjugating back still gives an escaping element. This proves (2).

## 4. Projection of an opposite subgroup

Work at $i$ and suppress its subscript on $U,H,K,\Delta$. Choose an opposite $j$ and put
$$
       B_* = L_j U/U\le S,\qquad c=r_2(B_*),\qquad
       N=(L_j\cap U)/J\le D_j .
$$
This is an elementary group of rank $c\le3$ by [22.1](Sectional.md), and $N$ has binary codimension $c$ in $D_j$. We prove $c=0$.

The space $V=\langle E^Y\rangle$ of §1 satisfies
$$
      E\le V\le L_i,\qquad [V,U]\le\Delta,\qquad
      [V,L_j]\le V\cap J .
$$
Indeed $V$ is abelian, $\Delta=Q'$ is normal in $H$, and the last assertion uses the normality of $L_i,L_j$ in $R$ with intersection $J$. Moreover $M\le Y$ since $U=N_iQ$ by full translations, so $M$ preserves this product. Thus the image of $V$ on $D_i$ is a $k$-space by the torus action.

On $\Delta\oplus V/\Delta$, $P\rtimes S$ acts with $P$ faithful by odd order. Since $B_*$ fixes $\Delta$ pointwise, [22.6 §1](Active.md) on the dual gives
$$
          mc\le\dim [V/\Delta,B_*]
                 \le\dim (V\cap J)/\Delta\le c+2f .                \tag{3}
$$
For the last bound, $V\cap J$ centralizes $L_j\cap U$ since the differences lie in both $\Delta$ and $\Delta_j$ by $L_j'\le\Delta_j$. Thus its image in $J/J_0$ consists of $k$-linear functionals killing $N$, a space of binary dimension at most $c$. The other two costs are $\dim J_0/E\le f$ and $\dim E/\Delta=f$. If $f=1$, $J_0=E$ gives the sharper bound $c+1$, hence $c\le1$.

Suppose $c>0$. If $N$ spans $D_j$ over $k$, the balanced commutator of §2 gives $[V,L_j]\le E$. Indeed the map vanishes on the image of $V$ paired with $N$ since $[V,U]\le\Delta$. The image of $V$ on $D_i$ is a $k$-space, so balance gives vanishing on its pairing with the full $k$-span of $N$. In this event apply [22.10 §2](Layers.md) to each generator $v$ of $V$ from a single binary weight summand of a $B_*$-invariant elementary triple in $P$, and to $x\in L_j$. The commutator $[v,x]$ is centralized by a $p$-element of $H$. No member of $E\setminus\Delta$ has this property, since it lies in a controlled line at a different label. Thus $[V,L_j]\le\Delta$, contradicting (3).

Hence the $k$-span of $N$ has positive codimension. It has codimension exactly one since $c\le3$ for $f\ge2$ and $c\le1$ for $f=1$. We claim $[V,L_j]\le J_0$. For $x\in L_j$ and $v\in V$, the element $z=[v,x]$ centralizes $x$ since
$$
                   [v,x,x]=[v,x^2]\in\Delta\cap\Delta_j=1 .
$$
Here $V$ is elementary, $x^2\in J\le U$, and $z\in J\le L_j$. The functional of $z$ on $D_j$ therefore vanishes on $xJ$ and on $N$. Whenever $xJ$ lies outside the $k$-span of $N$ this gives $z\in J_0$. Such $x$ generate $L_j$ and $J_0$ is normal in $R$, proving the claim.

Now $c\ge f$ and $mc\le2f$ by (3) with $J_0$ in place of $J$. The case $f=1$ is impossible since $J_0=E$. Thus $m=2$, $p=5$, $c=f\in\{2,3\}$, and equality holds in the dual weight bound. In particular $P$ centralizes $\Delta$ since $5$ divides neither of the two linear orders in these dimensions.

Choose a $B_*$-invariant elementary triple $F\le P$ on which $B_*$ acts faithfully by 22.1. On $V/\Delta$ this triple is faithful. Apply the orbit proof of 22.6 §1 to its weights on the dual. A moving orbit of length $2^h$ costs at least $2^h-1$ times its multiplicity, and has at least two Frobenius translates including itself. The sum of the $h$ over representatives of the Frobenius classes is at least $c$. Equality at $2c$ requires every moving orbit to have size two and exactly two Frobenius translates including itself. Since doubling has order four modulo five, such an orbit consists of a weight and its negative. The same orbit statements hold on $V/\Delta$ and on $V$, since $\Delta$ is fixed by $F$.

For $v$ in any single binary weight summand of $V$ for $F$ and $x\in L_j$, write $x=tu$, $t\in T_1$, $u\in U$. Both $v$ and $v^t$ are fixed by a common plane in $F$, since the two weights agree up to sign, with the zero weight allowed. Also $[v^t,u]\in\Delta$ is fixed by that plane. Therefore $[v,x]$ is centralized by a plane in $H$. It belongs to $J_0$, so (2) and containment require $[v,x]\in\Delta$. These vectors generate all the commutators in question. Again (3) is contradicted, proving $c=0$.

## 5. Transport with the common subgroup

We now have $R^+\le N_i$ at the original point, by §4 or the field argument of §2. Hence
$$
                N_i=R\cap U\triangleleft X
$$
since $[R,O]\le R^+$ and $X=OT$. This last step uses only $E\le U$, $E\le\Omega_1 Z(R)$, $N_i\triangleleft X$, the given single-plane action, $P$ normalizing $U$, and a plane in $P$ normalizing $\Delta$ whose translates of $E$ commute with $E$. For §4 these follow from §1 and $\Delta=Q'$. For the field option they follow from 22.12 and $\Delta=Q'$.

Here is the transport for this smaller ambient group, in the notation $N=N_i$. By a largest subgroup of a $2$-group we mean an elementary subgroup of maximum order in it. For each largest $D\le U$,
$$
                       (D\cap N)E
$$
is largest in $U$ and lies in $N$. Indeed the action of $D$ on $E$ has fixed codimension at least its rank in $T/R$, while $E$ centralizes $N$. Comparison of orders gives equality. By the single-plane calculation of 22.12 §1 its action is either zero or all translations. In particular all largest subgroups of $N$ are largest in $U$.

Write $J_N,J_U$ for the joins of these two families. If $J_N=J_U$, then $X$ and $P$ normalize a common nontrivial $2$-group, impossible. Thus some largest $D\le U$ has full translation action. For every such $D$ we have
$$
        [\Omega_1 Z(J_N),D]\le\Delta
$$
since this central subgroup is contained in every largest subgroup of $N$, in particular $(D\cap N)E$. Put $O_*=\langle J_U^X\rangle$. The same bound transported gives $[\Omega_1 Z(J_N),O_*]\le E$, and $X=O_*T$ by the core argument.

Let $a$ range over the indicated plane in $P$. Put $E'=E^a$. Then $E'\le N$ since it centralizes $E$. A largest subgroup of $N$ contains $E$, and its $a$-translate is largest in $U$. Replacing the latter as above shows $E'\le J_N$. We claim $[E',J_N]=1$. Otherwise some largest subgroup of $N$ has full translation action on $E'$ by transport under $a$. Thus $[E',J_N]=\Delta^a=\Delta$.

Choose $g\in X$ taking $\Delta$ to another line, and $b$ in a largest $D\le U$ inducing a nonzero translation. Put $E''=(E')^g\le J_N$, $D_0=(D\cap N)E$. The lines
$$
                  [E'',J_N]=\Delta^g,\qquad
                  [(E'')^b,J_N]=\Delta^{gb}
$$
are distinct, as $b$ fixes only the original point. Therefore $E''$ and $(E'')^b$ commute, since each commutator lies in both lines. They have the same centralizer $D_1$ in $D_0$ as $[D_0,b]\le E\le Z(J_N)$. The action of $D_0$ on $E''$ is either zero or full translations. Indeed $D_0^{g^{-1}}$ is largest in $N$, hence largest in $U$, and $a$ normalizes $U$. In the zero case $D_0 E''$ equals $D_0$ by maximality. In the full case $|D_0:D_1|=q$ and $E''\cap D_0=\Delta^g$ since $E\le D_0$, so $D_1E''$ is largest. Thus in both cases $D_1E''$ is largest and centralized by $(E'')^b$, giving $(E'')^b\le D_1 E''$. Consequently
$$
             \Delta^{gb}=[(E'')^b,J_N]
$$
needs only to be tested against $D_0$ in the full case. There $[(E'')^b,D_0]\le [E'',D_0]=\Delta^g$, impossible. In the zero case $E''\le D_0$ gives $[E'',b]\le E\le Z(J_N)$, equally impossible. This proves the claim.

We have shown $E'\le\Omega_1 Z(J_N)$ for every member of the plane. Their join contains $E$ and is normalized by $O_*$ by the displacement bound. It is normalized by the plane as well. Containment puts $O_*$ in $H$, contradicting $X=O_*T$. This finishes the proof.

## Checks and transfer

The subgroup in §5 is a normal subgroup of $X$ only after the projection calculation, and largest subgroups there are taken in $U$ and $N$, without assuming they are largest in $T$. The transport is a single-plane specialization of [T §1](../T26/Transport.md). The graph, binary weights, scalar spans, power maps and tests of maximal dimension use finite enumerations and row reduction on the original carriers and the bounded field extensions of 22.4. The upper bound $c\le3$ uses the actual elementary subgroup of $S$ rather than a Frattini quotient.
