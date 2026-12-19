# The unique local in the restricted even case

**Auxiliary target only.** Work in $I\Sigma_1$. Suppose the original table $G$ satisfies `GH74/E2/Basic` 11–19, `E2.Hyp`, and in addition the two conclusions supplied at `GH74/FinalAssemblyG` 77–82, namely $e(G)\le2$ and the characteristic-two test on entire two-locals containing a Sylow two-subgroup. If $T\in{\rm Syl}_2(G)$ belongs to just one maximal two-local, then $G$ has a catalogue answer.

All file references start at the [pinned CFSG tree](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG). In the unique case abbreviate `LocalAnalysis/QuasithinUnique` by U, its subdirectories `Constrained`, `Unconstrained` by C, D. The caller is `GH74/QTGen4/Assembly` 117–135, especially 129–130. The target source theorem is U/TopNative 463–471. I restrict it to the original group above. The call at `GH74/NoComponent` 51–59 instead retains full characteristic two and the connected graph and is covered by [T17 §3](../T17.md). The weaker characteristic hypothesis of the present section does not justify the use of Theorem U there. In particular it gives no characteristic-two conclusion at an arbitrary smaller involution centralizer.

## 1. A uniform bound on local quotients

Only the bound below and the conditional reduction in §2 are claimed here. The unrestricted unique case at this second caller is not a result of this note. The following bound uses just `E2.Hyp` and the component list of [T10](../T10.md). It is also available to the two other branches at this caller.

**Local bound.** There is an absolute standard integer $b$ such that
$$
           |X:O_2(X)|\le b
$$
for every section $X$ of every two-local. This includes every $X\le G$ with $O_2(X)\ne1$ by taking its full normalizer. The orders of the two-cores themselves are not assumed bounded.

Let $t$ be any involution and put $D_t=C_G(t)$. By `GH74/GLS/Types` 31–42, $O_{2'}(D_t)=1$. In particular passage to the quotient by this core is harmless. Use `GH74/E2/Components` 17–31 with its stated inputs, as in `GH74/AS16/E2/Skeleton` 20–26. The component assertion there uses only `E2.Hyp`, independently of the contradiction hypothesis at line 21 of the latter file. There is at most one component $L$, and it has one of the eleven shapes in `GH74/E2/Shapes` 18–46. Take $L=1$ if absent. Choose a fixed upper bound $l$ by taking twice the largest of the orders of all the fixed models displayed in those lines, including their alternatives. This covers both possible central extensions. All field parameters here are fixed.

Put $Q=O_2(D_t)$. Then $F^*(D_t)=QL$, since all odd normal nilpotent parts vanish. The ordinary generalized Fitting centralizer lemma gives $C_{D_t}(QL)\le Z(QL)\le Q$. Indeed the center is normal abelian and has trivial odd part. The action on $Q/\Phi(Q)$ has degree at most four over the binary field by `GH74/Defs` 12–17. The automorphisms acting trivially on that quotient form a two-group. They act freely on the set of ordered lifts of a given basis, since each such lift generates, and the number of lifts is a power of two. It follows that the joint action on $Q/\Phi(Q)$ and $L$ has a normal two-group as kernel. Put $a=|\mathrm{GL}_4(2)|$ and $c=a\,l!$. Thus $|D_t:Q|\le c$.

For $1\ne P$ a two-group set $N=N_G(P)$ and $C=C_G(P)$. Choose an involution $t\in P$. Then $C\le D_t$, so $C\cap O_2(D_t)\le O_2(C)$ and $|C:O_2(C)|\le c$. Write bars for the quotient by $O_2(C)$, normal in $N$. In $\bar N$ intersect the kernel on $P/\Phi(P)$ with the kernel on $\bar C$ by conjugation. This gives a normal subgroup $J$ of index at most $a\,c!$. Its image modulo $\bar C$ is a two-group by the basis-lift argument on $P$, since $N/C$ acts faithfully on $P$. Also $J\cap\bar C$ is central in $J$ and has order at most $c$. A Sylow two-subgroup $S$ of $J$ therefore satisfies $J=S(J\cap\bar C)$ and is normal, hence characteristic. Its preimage in $N$ is a normal two-subgroup. We may take $b=a\,c!\,c$. Intersect $O_2(N)$ with a subgroup and project to any quotient to get the asserted bound on sections.

The proof uses only finite automorphisms, subgroup masks, basis lifts and coset counts as in [General](../../../Transfer/General.md). The generalized Fitting centralizer lemma here has its ordinary finite proof by the centralizer of the Fitting subgroup and minimal normal subgroups. No count of possible orders of $P$ is involved.

## 2. Conditional use on the unconstrained branch

For any local section $X$, the layer $E=E(X)$ itself has bounded order. Its two-core is central since components commute with normal nilpotent subgroups, and $E$ is perfect. If $A=O_2(E)$, then $|E:A|\le b$ by §1. The transfer to $A$ vanishes by perfectness and is the $|E:A|$ power on $A$, by a finite traversal of the cosets. Since $A$ has at most four generators, $|E|\le b^5$. This also bounds the two-conjugate and longer component products without a field analysis.

Suppose the marked output of D/Assembly 39–76 has already been supplied. In the notation of D/Setting 31–58 it gives a subgroup $H=\langle S,K\rangle$ in $\Gamma_U$, $S\in{\rm Syl}_2(H)$, $K$ a component of $H$ and $x\in N_T(S)\setminus S$ with $x^2\in S$. Here $\Gamma_U$ is the source family U/Defs 44–67. Its members have nontrivial two-core, contain a witness pair of largest witness size and maximize their own two-part subject to these conditions. A supergroup with nontrivial two-core is still subject to the same bound on its two-part, since the witness pair is retained.

Put $K_0=\langle K^S\rangle\le E(H)$ and $R=C_S(K_0)$. By D/L2_5_5 72–135, $R\cap R^x=1$. Indeed this intersection is normal in $S$, is centralized by $K$ and is normalized by $x$ because $x^2\in S$. A nontrivial intersection would have normalizer containing $H$ and $\langle S,x\rangle$, violating the preceding maximum. Since $S/R$ acts faithfully on $K_0$,
$$
                 |S|\le |S:R|^2\le ((b^5)!)^2 .
$$
Take an involution $t\in Z(S)\cap O_2(H)$ by parity. It centralizes $K$ by the component centralizer property. Thus $C_G(t)\ge H$ and again $S$ is Sylow there. By §1,
$$
                 |C_G(t)|\le b\,((b^5)!)^2.
$$
Consequently [the order bound by counting products](../T19/Models.md) applies to the ambient group, already at D/Assembly 76. The proof is conditional on obtaining the marked output, including the difficult component selection in D/L2_5_3Main 321–375. This note does not supply that transfer or the other branches of U/Reduction 28–53. The localization at [T10 §9](../T10.md) is a separate route at the actual callers.
