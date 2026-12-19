# Correction to the balance implication for Sylow order eight

Use [EightBalancedCorrected](EightBalancedCorrected.md), SHA-256
`FDBACF4A686F95DC1EAB39C4C6DBFD900571843BA8112C59DBF223ACFB817F1A`.
The [original](EightBalanced.md) is preserved at SHA-256
`2C8357F9624EF214397C4778E4DA4F090C2DBC86A1FC2E45E5831F8874D45DC7`.
The hypotheses and assertions (1)–(4) are unchanged.

**Finding.** In §3 the equality $U_t=C_O(t)$ means that
$U_t$ is a fixed subgroup of the odd core $O$ of an overgroup.
It does not justify treating $O/U_t$ as a group. The two
sentences using this quotient in the original argument for
inversion and the following appeal to a subgroup of that
quotient are withdrawn.

**Replacement.** At $j\ne t$ use the image $A=\pi_j(C_O(j))$.
The kernel $C_O(j)\cap U_j$ is odd and normal in the domain.
Every fiber over a $t$-fixed point is invariant and has odd
cardinality. Thus $C_A(\bar t)=\pi_j(C_{U_t}(j))=1$ by
balance. Bijectivity of displacement gives inversion and
commutativity exactly on $A$. There is no assertion about
the action on a quotient by $C_O(t)$.

**Recheck of §3.** The action of $N_G(E)$ has order 21 and
any proper overgroup of $H_t$ fixes $t$ modulo its odd core,
by [RankOneEight §4](../lifting/RankOneEight.md), SHA-256
`F82E5F0C5DA9544B7D58FDAFA194D70C9D3DAD10914558CA2F73CA1FA6A5D45B`.
Only the Sylow four, nonsolvability, fusion, II.12 and III.1
are used here. The corrected §3 spells out the extension to
$q=5$. The group $A$ has trivial field projection by inversion,
and its odd order kills the central order-two projection.
Its defining-prime subgroup would force the Sylow four into a
point stabilizer with cyclic Sylow $2$-subgroups. Otherwise
its common torus is normalized by the linear involution
centralizer. At five the torus normalizer has order at most
six. For $q\ge11$ the odd part $(q-\epsilon)/4>1$ of the
rotation group lies in that torus and forces the involution
to lie there too, contradicting inversion. These are all
the permitted parameters. Hence (4) follows.

**Recheck of §4.** Balance and OddSpan give $C_W(i)=U_i$,
so (4) puts every such $O$ inside $W$ by four-group
generation. The transitive normalizer verifies the meeting
hypothesis of §2 on all nontrivial characteristic prime-power
subgroups of $W$. At $L=N_G(T)$ the final fixed lifting uses
the kernel $N_W(T)\cap O$, normal in $N_W(T)$. This gives the
strict enlargement of the maximal $H_t$-invariant $R$ as
claimed. No normalization of $U_t$ by $W$ or $O$ occurs.

**Consumers.** [EightBalance §§1,2,8](../lifting/EightBalance.md),
examined at SHA-256
`50D95587ABFC07F57FDF9140FC7B21C68A073A74975104DD85BA0AB96BFCF8D4`,
uses only (1), by contraposition to produce a nonzero
ordered-pair image, and explicitly needs the case $q=5$.
The image is normal odd in the corresponding fixed group by
normality of $U_i$ in $H_i$ and matching involution lifts.
The proof of torus intersection there uses no normality in
an overgroup. [AbelianGuide](../lifting/AbelianGuide.md)
and [AbelianReview](../projective/AbelianReview.md) use the
same implication. No change to the subsequent statements
or bounds is required. The new lifting step searches finite
fibers of size at most $|G|$.
