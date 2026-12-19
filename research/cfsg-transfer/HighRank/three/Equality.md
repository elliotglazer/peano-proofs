# Equality in the comparison of two labels

Assume (1) of [Active](Active.md), and take $X,R,M,E$ of its §3. For this note suppose
$$
 E\le U,\qquad d_E(L)>r_2(L)\quad
                   (1\ne L\le T/R\ \text{elementary abelian}).       \tag{1}
$$
Here $d$ is fixed-space codimension. We need a strict integer inequality only. All labelled groups are transported by $X$ from the list at the original label, the labels being cosets of $M$ in $X$. When a chosen Sylow 3-subgroup is used, take one transporting element per label. The objects $H_i,T_i,U_i$ need not be determined by the label for arbitrary choices in the same coset. The maps
$$
      \pi_i:R\to\Sigma,\qquad R_i=R\cap U_i=\ker\pi_i
$$
are determined by the label since they are transported from projection through $H/KP$, an abelian quotient of $H$ containing the image of $M$. Here $R\le T_i$, and $R\cap U_i=R\cap K_i$ since $U_i=T_i\cap K_i$. The groups $H_i$ are distinct by $N_G(H)=H$.

## 1. A sharp comparison

For the original label $i$ suppress subscripts. We have $C_T(E)=R$ by (4) of Active, and $C_G(E)$ is prime to three. By (1), $E$ centralizes each $E^p$ for $p\in P$. Indeed $E^p\le U$ acts on $E$ with image of rank $d_{E^p}(E)$, and the inequality on $E$, if that rank is positive, contradicts the reverse inequality on $E^p$. Hence
$$
       W=\langle E^P\rangle\ \text{is elementary abelian},\qquad
         W A\le D=C_U(W)\le R_i,\qquad W\triangleleft U P T_1 .
$$
Use $F=[U,P]$ from Active. In this note write
$$
                         V=F/C_F(W).
$$
This is a binary $P\rtimes\Sigma$-module since $Z(F)\le A$ and $U=F C_U(P)$ with commuting factors. The action of $P$ on it has kernel exactly the kernel on $WA/A$. In fact the action on $V$ is trivial for an element $p\in P$ just when it fixes $U/D$, using $U=F C_U(P)$. Since $P$ centralizes $[W,U]\le\Phi(U)$, for all $w\in W,u\in U$ we have
$$
                   [w^p,u^p]=[w,u].
$$
If $p$ fixes $U/D$, this implies $[w^p,u]=[w,u]$, giving $w^pw^{-1}\in W\cap Z(U)\le A$. Conversely if $w^p w^{-1}\in A$ for all $w$, the same identity gives $[w,u^p]=[w,u]$ and hence $u^p u^{-1}\in D$. The common kernel in $P$ on $V$ and $A$ is trivial by oddness, since this kernel then acts trivially on $W$ and $C_G(E)$ is prime to three.

For a different label $j$ set
$$
 \begin{aligned}
        B&=R_i\cap R_j,\qquad S=\pi_i(R_j),\qquad h=r_2(S),\\
        I&=C_S(P/C_P(V)),\qquad g=r_2(I),\qquad f=h-g,\\
        a&=\dim\pi_j(A),\qquad d=\dim\pi_j(D),\\
        k&=\log_2 |R_i:D|,\qquad l=\log_2 |B:C_B(W)|.
 \end{aligned}
$$
The group $B$ is elementary abelian by (2) of Active. We have $|R_i:B|=|R_j:B|=2^h$. By [Code, §§3–4](Code.md),
$$
             a\ge g,\qquad k\ge \dim[V,S]\ge f .                    \tag{2}
$$
For the middle inequality, $[F,R_j]\le F\cap R$ since $R_j\le R$ and both $F,R$ are normal in $T$. Its projection into $V$ therefore has dimension at most $k$.

The displacement of $B$ on $W$ is strictly greater than $l$ if $l>0$. Indeed as in [Strict, §1](Strict.md), take a member $E^p$ moved by $B$ and pass to the kernel of $B$ on this member. The fixed space on $W$ increases by more than the drop in rank by (1) on $E^p$, since $B\le U\le T^p$. Iterate down to $C_B(W)$. But $B$ centralizes $AB$, whence
$$
                       l\le d_W(B)\le d-a .
$$
For the upper bound use $WB A\le DB$ and $|DB:AB|=2^{d-a}$. The order calculation now gives
$$
             f\le k=h-d+l\le h-a\le h-g=f .
$$
Thus $l=0$, $d=a=g$, and
$$
             D=A B,\qquad k=f=\dim[V,S].                           \tag{3}
$$
This conclusion also holds with the labels interchanged.

## 2. The centre images vanish

Reinstate subscripts. The image $\pi_i(A_j)$ lies in $I$. Indeed $A_j$ centralizes $B$ and normalizes $A_i$, so by (3) it acts trivially on $W_i A_i/A_i$. The kernel identity of §1 implies that it centralizes the induced group $P_i/C_{P_i}(V_i)$ there. To check this on lifts, $U_i$ acts trivially on $W_i A_i/A_i$ if $[W_i,U_i]\le A_i$. Even without this last containment, the image of $U_i$ on $W_i A_i/A_i$ is a normal 2-group in the image of $U_iP_iT_{1,i}$, and has trivial intersection with the image of $P_i$. Hence a lift $u t$ with $u\in U_i,t\in T_{1,i}$ acting trivially there forces $t$ to centralize the image of $P_i$. This proves the claim. By (3) in both directions the rank of $\pi_i(A_j)$ is $h-k=g$, since $k$ is unchanged by transport. Hence
$$
           \pi_i(A_j)=I,\qquad
            A_i\cap B\le C_{A_i}(I),\qquad
                    \dim A_i/(A_i\cap B)=g .                       \tag{4}
$$

Suppose $g>0$. Use the $I$-invariant triple $L$ of Code, §§1 and 3, in $P_i$. It contains $g$ independent sign axes with independent signs on $I$ generating a subgroup acting faithfully on $A_i$. We spell out the equality case for the fixed space of $I$ on $A_i$. Over $\mathbf F_4$ the occurring weights of $L$ have common pointwise stabilizer in $I$ trivial, by restriction to those axes. On an orbit of $2^b$ weights the fixed codimension is at least $(2^b-1)m$ for their common multiplicity $m$, since a fixed vector is determined by one component. The sum of the exponents $b$ is at least $g$ by faithfulness. By (4) equality holds everywhere. Thus there are exactly $g$ moving orbits, each of size two with multiplicity one and with independent orbit signs. All other spaces are fixed pointwise. The negative of a moving orbit must be the very same orbit, as otherwise two orbits have the same sign. The moving spaces therefore descend to $g$ binary planes on which $I$ acts by independent transpositions of the two ternary weights.

Consequently $[A_i,A_j]=[A_i,I]$ is a binary $g$-space spanned by one displacement line from each plane. Every nonzero vector supported on at most two of these lines has a nontrivial stabilizer in $L$, since the corresponding weights impose at most two ternary linear equations. There is at most one exceptional nonzero vector when $g=3$ and none for $g<3$. The same statement holds for the same commutator space at label $j$ with its own basis. There is therefore a nonzero member with a nontrivial stabilizer in both triples.

For the contradiction we need that one of these stabilizers contains a plane. Choose first a single basis vector at label $i$, with stabilizer of rank at least two in its triple. At $g=3$ at most one of the three choices is exceptional at label $j$, so we may also arrange nontrivial stabilizer at $j$. Local containment puts the centralizer of this vector in $H_i$, and its order-three stabilizer at $j$ contradicts strong embedding. We have proved $g=0$.

Combining (3) and (4) we obtain, at **every** pair of distinct labels,
$$
             R_i\cap R_j=D_i=D_j,\qquad |R_i:D_i|=2^h,
              \qquad \dim[V_i,\pi_i(R_j)]=h .                       \tag{5}
$$
In particular $D_i$ is the common $X$-invariant kernel $J=\bigcap_j R_j$, and $h$ is independent of the labels. All $A_i$ and $W_i$ lie in the elementary abelian group $J$. Moreover $J$ is normal in each $U_iP_iT_{1,i}$ by the formula $J=C_{U_i}(W_i)$.

## 3. Contradiction and scope

The nontrivial 2-group $J$ is normalized by $P_i$ and by $X$. By local containment, $N_G(J)\le H_i$, contrary to the escape of $X$. Thus (1) cannot hold. This final step uses just the common intersection, as in [Strict, §3](Strict.md). In particular one does not need $|R:R_i|=2^h$, any upper bound on the number of labels, or a condition on centralizers of individual involutions of $Z$.

The proof used the strict inequality for every nontrivial elementary subgroup of $T/R$ and the containment $E\le U$. At equality of displacement and elementary rank, the step ruling out $l>0$ in §1 fails. The next lemma is separate and will be used at that other endpoint in [Frattini, §3](Frattini.md).

## 4. A rank-two group with one top sign

We record a separate observation on 3-groups for the natural-action endpoint.

**Lemma.** Let $P_0$ be of elementary rank two, and let an involution $\beta$ act by inversion on $P_0/\Phi(P_0)$. Let $A'$ be a nonzero binary $P_0\rtimes\langle\beta\rangle$-module. Some nonzero member of $C_{A'}(\beta)$ has nontrivial stabilizer in $P_0$.

Suppose otherwise. Any nonidentity $\beta$-stable subgroup of $P_0$ has zero fixed space on $A'$, since a nonzero fixed space would contain a nonzero vector fixed by $\beta$. Choose a $\beta$-stable normal elementary plane $L_0$ in $P_0$ as follows. Take $\Omega_1$ of a $\beta$-invariant self-centralizing abelian normal subgroup if this has rank two. If it is cyclic, its subgroup of order three is central and $\beta$-stable. More generally, for any $\beta$-stable central line $L_1$, if there is no central plane, the proof of [Code, §1](Code.md) with $L_1$ in place of the normal plane and $C=P_0$ gives a $\beta$-stable normal elementary plane containing $L_1$. Indeed there is an order-three element outside $L_1$ by the rank assumption, and the construction gives a subgroup central modulo $L_1$. This also proves existence by beginning with any sign line in $\Omega_1 Z(P_0)$.

No occurring ternary weight of $L_0$ on $A'$ over $\mathbf F_4$ can vanish on a $\beta$-stable line. This remains true of every conjugate of such a line under $P_0$. Therefore the two signs on $L_0$ are distinct. Moreover $P_0$ centralizes $L_0$, since a nonidentity 3-subgroup of $\operatorname{GL}_2(3)$ fixes just one of the four lines and cycles the rest. In fact that fixed line would be $\beta$-stable by normality of the 3-subgroup under $\beta$, and the orbit of the other sign line would cover all remaining lines. This would exclude every weight.

Thus $L_0$ is central and contains all elements of order three by the rank bound. We give the argument excluding mixed signs in this situation. For any 3-group $P_*$ of elementary rank at most two with all elements killed by three central, put $D_*=\Omega_1(P_*)$, the subgroup of all such elements. The same centrality holds in $P_*/D_*$. In fact if $xD_*$ of order three had a proper centralizer there, take an element $bD_*$ normalizing that centralizer and outside it. Then $xD_*$ commutes with $x^bD_*$, since the first belongs to the centre of its centralizer. On the preimage of their elementary abelian join cubing is a homomorphism into $D_*$, by the class-two cube rule. Its kernel is exactly $D_*$. But $(x^b)^3=x^3$ by centrality, a contradiction. The same cube map embeds the full order-three layer of $P_*/D_*$ into $D_*$, so the rank bound also persists.

If the action on $P_*/\Phi(P_*)$ is inversion, the action on $D_*$ is inversion too. Induct on $|P_*|$. For $P_*/D_*$ noncyclic its central order-three layer has rank two by the odd rank-one lemma of [Graph, §3](../../B7/Graph.md). This layer embeds equivariantly by cubing onto $D_*$ and the top-sign premise passes to the quotient. For $P_*/D_*$ cyclic, $P_*$ is abelian and inversion on the top implies inversion throughout by coprime lifting, or the triviality of the fixed factor. This proves the assertion including the trivial quotient. Applied to $P_0$ it contradicts the two distinct signs on $L_0$ and proves the lemma.
