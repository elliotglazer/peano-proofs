# A bounded excess in the strict branch

Use the hypotheses of [TwoLayers](TwoLayers.md). Thus $P$ fixes $Z$ and $A$, $s=r_2(\Sigma)\in\{2,3\}$, and at any minimal escaping $X$ through $T$ we have
$$
       E=\langle Z^X\rangle\le U,\quad C_T(E)=R=O_2(X),\quad
                     D=UR/R .
$$
The displacement on $E$ is strict for every nonzero elementary subgroup of $T/R$ by [ClosePair](ClosePair.md). Write
$$
                      N=N_P(E).
$$

**Theorem.** There exists a nontrivial elementary subgroup $B\le D$ with
$$
                       d_E(B)\le r_2(B)+s .                          \tag{1}
$$
In fact the right side can always be replaced by $r_2(B)+s-1$. Also $N=1$ if $\operatorname{Aut}(D)$ is prime to three. No lift of $B$ to an elementary subgroup of $U$ is asserted.

## 1. An offender coming from the largest elementary groups

For this argument use
$$
                       W=\langle E^P\rangle
$$
**without** adjoining $A$. It is elementary and $Y=UPT_1$-invariant as in TwoLayers. The action of $P$ is faithful since $C_G(E)$ is prime to three. The induced action of $P\rtimes\Sigma$ on the sum of the simple $Y$-factors of $W$ is still faithful on $P$ by triangularity. Here $U$ acts trivially on the simple factors by the fixed-vector argument. Thus $C_T(W)\le U$ by faithfulness of $\Sigma$ on $P$. In fact $C_T(W)\le R\cap U$.

Write $\widehat T,\widehat R,\widehat U$ for the images of these groups on $W$. The image of $T$ still projects to $\Sigma$ with kernel $\widehat U$. For any elementary subgroup $L\le\widehat T$ define its excess $d_W(L)-r_2(L)$. We call a nontrivial subgroup with nonpositive excess an offender. If $1\ne B\le \widehat U$ is elementary then
$$
                  d_W(B)>r_2(B).                                     \tag{2}
$$
Indeed restrict to one $E^p$ with nontrivial current image, then pass to the kernel on that subgroup and repeat. The action of $\widehat U$ on $E^p$ factors through a copy of $D$, since $C_U(W)$ centralizes every $E^p$. A kernel drop of rank $k$ increases the common fixed space in $W$ by at least the fixed codimension on this $E^p$, which exceeds $k$. The same proof shows that if the excess on all nonzero elementary subgroups of $D$ is at least $a>0$, the excess in (2) is at least $a$ **per step**, for any choices of the successive $p$.

There is an offender in $\widehat R$. To see this, let $J(B)$ denote the join of the elementary abelian subgroups of largest order of a 2-group $B$. Each such largest group $L$ in $T$ lies in $R$ by comparison with $(L\cap R)E$ and strict displacement on $E$. Hence $J(T)=J(R)$ is normal in $X$. If all these largest groups lay also in $U$, then $J(T)=J(U)$ and its normalizer would contain both $P$ and $X$, contrary to local containment. Choose one $L\le R$ leaving $U$. Its image on $W$ is nontrivial and
$$
                     d_W(L)\le \log_2|L:C_L(W)|
$$
by comparison with $C_L(W)W$, using $L\cap W\le C_W(L)$. This proves the assertion.

## 2. A commuting conjugate

Choose an elementary subgroup $L$ of $\widehat R$ minimizing the excess, then of largest order among the minimizers. It is a nontrivial offender by §1. If $L^u$ centralizes $L$ for $u\in\widehat U$, then $L^u=L$. Indeed both groups lie in $\widehat R$ and
$$
             d_W(LL^u)+d_W(L\cap L^u)\le d_W(L)+d_W(L^u),
$$
because the sum of the two fixed spaces is contained in the fixed space of the intersection. Ranks on the two sides have equal sum, so $LL^u$ minimizes the excess too.

In fact
$$
                             B_0=L\cap\widehat U\ne1.                \tag{3}
$$
Otherwise $L$ centralizes $\widehat U$. If it did not, use the upper central series of $\widehat T$ and take $u\in\widehat U$ in the first term whose intersection with $\widehat U$ is not centralized by $L$, choosing $u$ moved by $L$. Then $[u,L]$ lies in the preceding intersection which is centralized by $L$. Hence $L^u$ commutes with $L$ and equals it by the preceding paragraph. But $[u,L]\le L\cap\widehat U=1$, impossible.

To see why centralization cannot hold, observe that the map from $P$ to the automorphism group of $\widehat U$ is injective. If $p$ centralizes that group, then $[W,p]$ is $\widehat U$-stable. A nonzero such space would have a nonzero $U$-fixed vector, hence in $A$, impossible since $p$ centralizes $A$. Use faithfulness on $W$. Now the image of $P$ in $\operatorname{Out}(\widehat U)$ is still faithful, since the inner automorphisms form a 2-group. The action of $\Sigma$ on this image is the original faithful action on $P$, because each lift differs by a member of $\widehat U$ from the operator of a lift in $T_1$. Thus an $L$ centralizing $\widehat U$ has trivial projection to $\Sigma$. Together with $B_0=1$ this forces $L=1$, impossible. This proves (3).

Put $S=\pi(L)$ and $k=r_2(S)$. By (2) we have $1\le k\le s$. Since
$$
           d_W(B_0)\le d_W(L)\le r_2(B_0)+k,                          \tag{4}
$$
the kernel-drop estimate of §1 proves (1).

## 3. The exact boundary

Suppose that on $D$ all nonzero elementary subgroups have excess at least $s$. Then $k=s$ in (4), equality holds throughout, and $C_W(L)=C_W(B_0)=F$, say. For any $p\in P$ with nontrivial $B_0$-action on $E^p$ we may start the estimate with this $p$. There can be no second drop. Hence $B_0$ acts faithfully on $E^p$, and
$$
                            W=F+E^p .                                 \tag{5}
$$
Indeed the fixed codimension on $E^p$ already equals that on $W$.

We have $E\le F$ since $L\le\widehat R$. If $p$ is inverted by a member of $\Sigma$ and $p\notin N$, then $E^p$ is not centralized by $L$. To check this, the projection of $L$ is all of $\Sigma$. A preimage in $R$ of the given member acts on the subgroups $E^p$ by the same permutation as its lift in $T_1$, because $U$ normalizes all of them and $T_1$ normalizes $E,P$. Thus $E^p$ would equal $E^{p^{-1}}$, forcing $p\in N$ by odd order. Since $C_W(L)=C_W(B_0)$, (5) holds for this $p$.

Pass to the binary module
$$
                         V=W/[W,U]
$$
of $P\rtimes\Sigma$. On this module $\Sigma$ does not act trivially. Otherwise $[P,\Sigma]=P$ would act trivially. This generation follows from absence of a trivial sign on $P/\Phi(P)$ as in [Lifts](Lifts.md). Then $W=E+[W,U]$ since the $E^p$ generate, and $E$ is $U$-invariant. A nonzero quotient $W/E$ has nonzero coinvariants by the fixed-vector argument on its dual. Thus $W=E$, putting $P$ and $X$ in $N_G(E)$ contrary to local containment.

The image of $F$ on $V$ lies in $C_V(\Sigma)$, as does the image of $E$. By (5), if $p$ spans a sign line of nontrivial character $\alpha$ for $\Sigma$ and $p\notin N$, then $\ker\alpha$ fixes all of $V$. Indeed it centralizes $p$ and fixes the two spaces used in (5) after projection. Two such lines with distinct nontrivial signs are impossible, since their kernels generate $\Sigma$.

Use the order-three layer of an invariant self-centralizing abelian normal subgroup of $P$ as in [Elementary, §1](Elementary.md). It contains $s$ independent sign axes with independent signs by faithfulness of $\Sigma$.

In fact $\pi(R)$ centralizes $N$. The group $N$ is $\Sigma$-invariant since $T_1$ normalizes $E$ and $P$. For $p\in N$ and $r=u t\in R$ with $u\in U$, $t\in T_1$, $p^r$ acts on $E$ exactly as $p$ does, since $r$ centralizes $E$. On the other hand $p^r$ differs from $p^t$ by an element of $U$. Thus $p$ and $p^t$ have the same action on $E$ modulo the image of $U$. The image of $N$ on $E$ is faithful by the $3'$-centralizer of $E$ and intersects the image of $U$ trivially. It follows that $p=p^t$.

Now $\pi(R)=\Sigma$ since $L\le\widehat R$ projects onto $\Sigma$. None of the $s$ sign axes described above can lie in $N$. Since $s\ge2$ we have the two forbidden lines, proving the sharpening.

Finally $N$ acts faithfully on $D=U/C_U(E)$. It normalizes both $U$ and $E$. As for $\widehat U$, if $p\in N$ centralizes $D$, then $[E,p]$ is $U$-invariant and has no nonzero $U$-fixed vector since $P$ fixes $A$. Thus $p$ centralizes $E$, forcing $p=1$. This proves the assertion about $\operatorname{Aut}(D)$.

### Checks

* The use of the upper central series is in $\widehat T$, with intersections taken in $\widehat U$. The chosen element need not belong to $\widehat R$. Normality of $\widehat R$ in $\widehat T$ keeps its conjugate subgroup inside the minimization.
* The top $W/[W,U]$ need not be faithful on $P$. Its only required property is that the action of $\Sigma$ on it is nontrivial. Using $W$ generated by the translates of $E$ without adjoining $A$ is important for this test.
* A subgroup of the image $\widehat U$ is used only through its action on the spaces $E^p$. A rank estimate on a general quotient of a 2-group, or an elementary lift of $L$, would be unjustified.
