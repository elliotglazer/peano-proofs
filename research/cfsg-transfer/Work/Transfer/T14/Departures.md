# Four changes in the local arguments

References use AxiomMath/CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90, under CFSG unless indicated. Write O for LocalAnalysis/OddStandard and R for RankThree/PartOne.

## Case 67

[Alternating recognition §§4–5](../T13.md) retains Solomon's outer case at degree ten on the bounded balanced domain. Here $C_G(z)=\langle z\rangle\times S_{10}$. Put $X=C_G(x)/\langle x\rangle$ for a lift $x$ of a transposition. When $z$ is not conjugate to $zx$, an element centralizing $\bar z$ in $X$ lifts to one centralizing $z$. Thus the alternating group $B$ on the eight fixed letters maps into $C_X(\bar z)$, is normal there, and has centralizer there exactly $\langle\bar z\rangle$. See O/AltStdSecDefs 14–19 and AltStdSecTwoRoot 239–383. Lines 384–396 obtain the known-section condition by properness and $O(X)=1$ from $O(C_G(x))=1$ and the central two-kernel.

O/AltStdSecDich 51 ff. follows the component orbit. The outcomes are central $\bar z$, two exchanged components with diagonal $B$, or an almost simple section. AltStdSecLookupEight 102–165 and AltStdSecTenSkel 116–157 isolate the symmetric, HS and $L_4(4)$ possibilities in the last case and separate the fusion branch. In the latter, O/SwapPartner/Combinator 25–33 splits the two configurations. For instance UMainCore 24–55 bounds the relevant centralizing two-subgroups by eight upstairs and four in the section by perfectness. For HS take the derived group $K$ of the full preimage of the normal simple subgroup with trivial centralizer in $X$. Then $C_G(K)\cap C_G(x)=\langle x\rangle$. AltStdSecTenStd 170–275, 295–309 proves standardness and the cyclic condition upstairs, using balance in $G$. No general inheritance of standardness or balance in $X$ is required. Eleven uses the separate nested-section argument of T13 §5.

## Case 70

O/AltStdSmall4ChainHolds 31–67 supplies the inner small case and outer small-nine case. [T13 §§4–5](../T13.md) already eliminates both before its bounded ten and eleven applications. For comparison, the replacement uses the following finite test. The two affine models start at order $2^{13}$. In the marked involution's centralizer the two-part is bounded by $256$, and a subgroup attaining it has exactly 87 involutions. An index-two subgroup avoiding the requisite conjugates forces even ambient index by extremal transfer. Normalizer elements with square in the previous group then give successive extensions of index two. At the last level all involutions with the required centralizer data are conjugate inside that level, contradicting the forced second class.

See O/AltStdSmall4TowerHyp 11–16, TowerMainSteps 78–105, 144–248 and TowerFactsMain 18–129, with the same AltStdSmall4 prefix. TowerMain 15–19 takes the two finite inputs from repository-root Certificates/Kernel/Tower/WrTower 294 and SlTower 220. This comparison uses their statements. No certificate replay or extra standard component is needed for the transfer.

## Case 80

[T22 §8](../T22.md) uses R/S12/Final 104–115. R/S11/FivePlus 37–116 obtains the stronger moving component from an invariant two-group. S12/Sec125Moved 108–145 passes upward to a maximal component $K$ in the distinguished family, retaining $[K,\langle c\rangle]=K\ne1$ by supplement transitivity. Assuming $N_G(E)\le N_G(\langle c\rangle)$, Sec125 32–81 uses (12.4) to force $K$ into the second stratum. The rival alternatives centralize $c$ or contradict $|E|\ge p^3$. KF/F128Plug 23–58 proves (12.8) separately by the two rank cases, producing a nontrivial action whose commutators lie on a fixed line.

Sec125 218–247 takes a representative of $p$-power order inducing that transvection. It fixes $c$ and normalizes $L$. For $Z(L)=\langle c\rangle$ of order five the contradiction applies on the **whole** $E$ by Sec12Three 257–300 and KF/Reduction123 47–54. In KF/R11Final 42–75, 130–138 and KF/SymCtx 205–223 the action would be a permutation of five coordinates of order dividing five. A five-cycle on the determinant-one exponent space over $\mathbb F_5$ fixes only the constant line in dimension four, hence moves dimension three. The maximality, powers and module calculations are finite, with the unitary field supplied by the model.

## Case 94

In CGT/PushingUpLit/CGT6 write $U(a)=(a-1)V$ on the binary module. EmbCbFinal 25–36 excludes both a unique lift and two distinct lifts arising from nonzero intersection, using the [alternating embedding input](../T13/Embedding.md). For distinct commuting conjugates the intersection therefore vanishes. Since $(a-1)U(b)\subseteq U(a)\cap U(b)$ each fixes the other's moved space pointwise.

For odd degree $m\ge7$ in EmbAltCaseA 381–560, a commuting partner acts on the natural vectors by a nonidentity involution. Two swaps would allow a commuting conjugate pairing the same four letters across the swaps. Pointwise fixation would make the four corresponding vectors sum to zero, contrary to EmbAltCAw 97 ff. A single swap gives moved order two, including fixation on the complementary fixed space. Lines 562–597 and EmbAltOT 248 ff. give odd product order or order two. These are bounded vector, subgroup and permutation tests in the embedding used by CGT6K1/Contract 40–42 and ContractCore 72–75. No dimension estimate for the full fixed space in a sum of moved spaces enters.
