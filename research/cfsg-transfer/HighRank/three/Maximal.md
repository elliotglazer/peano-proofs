# Maximal escape and an exact normalizer

Use [Descent, §§1–3](Descent.md). We can choose the escaping 2-local more carefully. This changes the normal subgroup in the smaller section into one with a prescribed full normalizer. It also identifies a case where all nontrivial normal 2-subgroups of the point stabilizer have the same normalizer.

## 1. The choice and the conclusion

Let $p$ be odd and $O_2(G)=1$. Suppose $M<G$, $Q=O_2(M)>1$, $M=N_G(Q)$. Use either of the following sets of hypotheses.

* The full $p$-rank is three, $M$ contains $A_G(P)$ for a Sylow $P$ of $G$, and some escaping 2-local contains a triple of $M$.
* The group $M$ is strongly $p$-embedded and some escaping 2-local contains a plane of $M$. No upper rank bound is required here.

Choose an escaping 2-local $X$ containing the required subgroup of $M$, maximizing $|O_2(X)|$. We may and do take $X=N_G(R)$ for $R=O_2(X)$. Indeed $N_G(R)$ contains $X$ and has 2-core at least $R$, so maximality gives equality. Set
$$
              B=X\cap M,\qquad K=O_{p'}(X),\quad J=X/K,
              \qquad B_0=B/K.
$$
By [Descent, §§3,7](Descent.md), $R\le K\le B$. Write $\pi:X\to J$ for the quotient map.

**Normalizer lemma.** If $R<D\le O_2(B)$ and $D\triangleleft B$, then
$$
       N_G(D)\le M,\quad N_X(D)=B,\qquad
                       N_J(\pi(D))=B_0.                                \tag{1}
$$
Indeed $N_G(D)$ contains $B$, hence the required triple or plane. Its 2-core has order at least $|D|>|R|$, so it cannot escape. This proves the first two assertions. Since $K\le B$, the group $D$ is normal in $KD$. We have $O_2(K)=R$ and $D\cap K=R$, since $D\cap K$ is normal in $K$. Consequently
$$
                          O_2(KD)=D.
$$
To check equality, the intersection of $O_2(KD)$ with $K$ lies in $R$, while its image in $KD/K$ has order at most $|D:R|$. Thus the normalizer of $KD$ normalizes $D$, proving the last assertion of (1). In particular
$$
   D_0=\pi(O_2(B))\ne1
   \quad\Longrightarrow\quad
   N_J(V)=B_0\quad\text{for every }1\ne V\triangleleft B_0,\ V\le D_0.  \tag{2}
$$
For (2) use the preimage of $V$ in $O_2(B)$, whose kernel is $R$.

If $Q\not\le R$, the group $N_Q(R)R$ is strictly larger than $R$ and normal in $B$. Hence $D_0\ne1$. The alternative $Q\le R$ again means $Q<R$.

## 2. A normal Sylow 2-subgroup

Now assume $Q\in\operatorname{Syl}_2(M)$. Then $R<Q$ and $U=N_Q(R)=O_2(B)$ is Sylow in $B$. Since $U$ is normal in $B$ and $K\le B$, we have $K\cap U=R$ so $K/R$ has odd order. It follows that
$$
                    1\ne D_0=U/R\in\operatorname{Syl}_2(B_0).
$$
By (1), $B_0=N_J(D_0)$. The normalizer condition puts $D_0$ in $\operatorname{Syl}_2(J)$ too, and $U\in\operatorname{Syl}_2(X)$. Thus $U$ is a Sylow 2-subgroup of $X$ whose normalizer is $B$. This assertion is local in $X$. It does not say that $U$ is Sylow in $G$.

Under the strong embedding hypotheses of §1, $J$ is almost simple with socle $L$, $p\mid |L|$, and $B_0$ is strongly $p$-embedded in $J$ by [Descent, §7](Descent.md). Put
$$
                 D_1=D_0\cap L,\qquad B_1=B_0\cap L .
$$
Then $D_1\in\operatorname{Syl}_2(L)$ is nontrivial by Odd Order, and normal in $B_0$. Applying (2) and intersecting with $L$ gives
$$
              N_L(D_1)=B_1,\qquad B_1\text{ strongly }p
                              \text{-embedded in }L.                   \tag{3}
$$
Indeed $L\not\le B_0$ since it is normal with order divisible by $p$. Also $B_0$ contains a Sylow $p$-subgroup of $J$, so $p\mid |B_1|$. The intersection condition then restricts to $L$. In particular an obstruction supported only by an outer involution is impossible. We need not know the automorphisms of any simple group to make this deduction.

More generally, if $D_0\cap L=1$ in the strong case with arbitrary $Q$, a nontrivial $D_0$ centralizes $B_0\cap L$ by normal intersection. For each $1\ne V\triangleleft B_0$ inside $D_0$, (2) gives
$$
                         C_L(V)=B_0\cap L.                             \tag{4}
$$
In particular when $D_0$ has order two, the subgroup on the right is the fixed group of that outer involution. It must have even order. Indeed a 2-group acting on $L$ fixes some Sylow 2-subgroup by oddness of their number, and its action on this nontrivial subgroup has a nontrivial fixed point.

## 3. Why the outer case matters

As a check on the size of the remaining catalogue calculation, [Parker and Stroth, §2, Proposition 2.5 and Corollary 2.11](https://arxiv.org/pdf/0901.0805#page=7) give exceptional pairs $(\mathrm{PSL}_3(4),3)$ and $(\mathrm{Fi}_{22},5)$ as possibilities for a nontrivial $p'$-core of a proper **1-generated** subgroup in an almost simple catalogue group of $p$-rank at least two. In those exceptional cases of the corollary that core is central of order two and the almost simple group extends its socle. This is a diagnostic comparison only. The theorem on catalogue groups employed there has not been transferred here.

To relate the diagnostic precisely to §1, let $T\in\operatorname{Syl}_p(B_0)$ in the strong case and $H=\langle N_J(V):1\ne V\le T\rangle$. Strong embedding puts $H\le B_0$, and $r_p(T)\ge2$. If $D_0\ne1$, it is normalized by $H$, and it lies in $H$ by coprime generation using a plane of $T$. Thus $1\ne D_0\le O_{p'}(H)$. No equality $H=B_0$ is needed for this implication. In the normal-Sylow situation, $D_0$ even contains a Sylow 2-subgroup of the nonabelian simple group $L$, of order greater than two. For the last assertion a cyclic Sylow 2-subgroup of order two would be central in its normalizer, and transfer would contradict perfection. Consequently the two exceptional *conclusions* about the size of the core cannot explain (3). It remains necessary to establish the corresponding universal input by an admissible proof or to evade it.

The next argument [at three](Three.md) does not use that diagnostic. In particular it excludes (3) when $p=3$ and $r_3(L)\le2$ by transfer, without an assumption about the rank of $J/L$.
