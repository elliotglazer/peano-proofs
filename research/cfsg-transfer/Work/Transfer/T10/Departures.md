# Two special odd arguments and a rank-three lemma

References use [Axiom Math, CFSG](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG) at `a41915e0ff87cecea74bdae2913db9b498a39c90`. Paths omit `CFSG/` and `.lean`. The first two cases occur in the special odd argument retained in [T10, sections 9 and 11](../T10.md). There, short file names refer to `GH74/GLS/C3/Layer1/`.

## Case 27

For GLS no. 6, Chapter 9, Proposition 6.15 and Lemma 8.13, use the exceptional exclusion under `C3Hyp` and `Th2Std` in `Th2P812` 12–14. Keep $K/O(K)\simeq A_7$ with $O$ denoting the odd core. The witness in `Th2A7ExcNc` 24–38 has its own Sylow 2-subgroups $T'$ of $C_G(x)$ and $S'$ of $G$. Here $T'<S'=\langle T',a\rangle$, $T'=P\times aPa^{-1}$ with $P=T'\cap K\simeq D_8$, and the kernel $Q'=T'\cap C_x(K)$ of the action on $K/O(K)$ is cyclic of order four (`GH74/GLS/Basic` 122–123).

Conjugation by $a$ interchanges $x$ and the central involution $z$ of $P$. If $Q'\le aPa^{-1}$, the conjugacy $x\sim zx$ contradicts $S'\le C_G(zx)$ by Sylow orders (`Th2A7ExcAlphaSetup` 19–43, `Th2A7ExcAlpha` 12–57). Otherwise an involution $s\in aPa^{-1}$ gives $e=zs$ acting as a transposition on the quotient, with $e\sim xz$ and $Z(S')=\langle xz\rangle$ (`Th2A7BetaSetup` 455, 564, 665). Thus a Sylow 2-subgroup $R$ of $C_G(e)$ has centre $\langle e\rangle$. The component calculation gives $J\triangleleft C_G(e)$ with $J/O(J)$ centreless of even order. Then $1\ne R\cap J\triangleleft R$ meets $Z(R)$, forcing $e\in J$ and hence $e\in O(J)$, impossible (`Th2A7BetaFinal` 53–163, `Th2A7BetaKGroup` 67–172).

All conjugacy and kernel tests are on finite tables. Keep the component facts and [multiplier input](../T16.md) at `GH74/FinalAssemblyDeep35` 106 and `GH74/FinalAssemblyDeep13` 591, 638–642. Only after the exclusion do `Th2P615` 197–211 and `Th2P812` 23–35 obtain the fourgroup and rank conclusions for the original $T\cap C_x(K)$.

## Case 62

In place of GLS no. 6, Chapter 9, Lemma 4.15 (4G), work in $C=C_G(v)$ itself. For $v\in E\le S\in\operatorname{Syl}_2(C)$, $E$ elementary of order eight, the fusion hypotheses in `Th2P412GoldData` 65–90 make $A=E/\langle v\rangle$ strongly closed in $\bar S$ in $C/\langle v\rangle$, with its three involutions conjugate. Use [Goldschmidt](../T05.md) and separately [N11a,b](../T05/Callers.md#4-auxiliary-statements-about-the-sylow-subgroup) in `Th2P412GoldX` 92–108. Write $D$ for the normal closure of $A$.

* If $A$ is normal modulo a normal odd subgroup, lift through the central kernel $\langle v\rangle$. The preimage of that odd subgroup has central Sylow two-subgroup and lies in $\langle v\rangle O(C)$.
* If $\bar S\cap D=A$, the preimage of $D$ has abelian Sylow subgroup $E$. The fusion of $u$ with $uv$ for $u\in E\setminus\langle v\rangle$ gives containment of this preimage in $EO(C)$ by `Th2P412GoldC` 211–235.
* In the last case $|\bar S\cap D|\ge64$ and every involution there belongs to $A$. Since $|S|\le128$, this covers $\bar S$, contradicting the given involution in $S\setminus E$.

Thus $EO(C)\triangleleft C$ (`Th2P412GoldC` 75–249). The stronger claim $E\triangleleft C$ is unnecessary. For Proposition 4.12(a) keep the unique central involution of $S$, $|C_S(E)|\le16$ and the separate disconnected-product result `GH74/Uniqueness/Statements` 99–103 to infer solubility (`Th2P412GoldData` 92–112, `Th2P412GoldCv` 536–607). For Lemma 8.9 the alternating configuration in degrees 9–11 with $C_G(x)\le M$ gives this control at an $M$-conjugate of $v$ and yields $C\le M$ (`Th2P412GoldCv` 381–526, 609–616). These are finite subgroup and quotient tests with the [uniqueness inductions](../T10.md) retained at `GH74/FinalAssemblyDeep13` 598–602, 637–642, 647–653.

## Case 73

For Aschbacher, *Finite groups of rank 3. II*, (3.15), take paths in `RankThree/PartTwo/Sec15/`. Set $R=O_2(X)=F^*(X)$, $L=O^2(X)$, $W=\Omega_1Z(R)$, and $B=LR/R$. For maximal elementary abelian 3-subgroup $A$ and maximal $A$-invariant 2-subgroup $S$, `SimsBaumannCases` 13–42 specifies two alternatives. Either $S$ has a nonidentity characteristic subgroup $D$ normal in $X$, or $L$ is an $\mathcal L$-block in $X$. In particular `Ronan153BigChar` 78–85 uses (3.16) to exclude the second branch. See also `F153Main` 33 and `Gagen155BigHostClosed` 129.

The proof in `SimsBaumannMain` 20–62 avoids the purported uniform intermediate subgroup. For $B$ isomorphic to $A_7$, $L_2(4)$ or a quasisimple triple cover of $A_6$, use [C.1.24](../T19/Shared.md) when $[W,L]\ne1$, retaining $S\le LR$ in degree six. The nonquasisimple triple gives $S=R$. The centralizing alternative gives $\Omega_1 Z(S)\triangleleft X$ using $SLR\triangleleft X$ (`SimsBaumannAlt` 17–35, `SimsBaumannC124` 23–59, `SimsBaumannOmegaZ` 16–70).

For $B=L_2(2^n)$, even $n\ge4$, split on $S\cap LR$. If Sylow in $LR$, then $S$ is Sylow in $SLR$. In the absence of $D$ as above apply [local factorization](../T21/Modules.md) there and identify the block as $L$ (`SimsBaumannL2Sylow` 513–537). The catalogue input follows from the explicit series with factors $R,B,X/LR$, the outer two being 2-groups.

Otherwise $S\cap LR=R$. Centralization of $W$ by $L$ works as before, and $J(S)\le R$ gives the characteristic subgroup directly. In the remaining case an involution outside $LR$ fixes a subspace of codimension at most one in $W$. Its image $t$ centralizes an element of order three in $B$. Products of the involution with its conjugates have twelfth power centralizing $W$, hence trivial twelfth power modulo $R$ since $C_X(W)\le R$. The split torus calculation forces $t$ to act by an inner automorphism, impossible since $C_{X/R}(B)=1$ (`SimsBaumannL2Triv` 172–179, 272–372, `SimsBaumannTransvection` 174–190, `SimsBaumannL2Torus` 347–386, 418–480). These tests use subgroups of $X$, the finite space $W$ and $2\times 2$ matrices over a field of size at most $|B|$.
