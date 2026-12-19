# B8 at a binary witness, the uniform reduction

Use the [v2 index and witness tests](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L586), [characteristic two type](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L1005-L1022) and the [local rank definition](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L1093-L1105). Write \(C(G)\) for existence of an accepting answer and \(C_0(G)\) for an answer at a tag at most two. A 2-local is \(N_G(P)\) for \(P\) a nontrivial 2-subgroup, and \(e_p\) is the maximum elementary \(p\)-rank in any such normalizer.

## 1. The nonclosed theorem

Let \(G\) be nonabelian simple of characteristic two type and \(x\) an involution. Assume

1. \(M=C_G(x)\) is maximal among 2-locals and its elementary 3-rank is \(e_3\).
2. \(Q=O_2(M)\) is extraspecial of order \(2^{1+2w}\), \(w\ge5\).
3. \(x^G\cap Q\ne\{x\}\).

Put \(B=(2^{488})!\). Then in \(I\Sigma _1\)
\[
 \boxed{\quad C_0(G)\qquad\text{or}\qquad |G|\le B .\quad}               \tag{1}
\]
More precisely, with \(e_3\ge4\) the first alternative is supplied explicitly by the orthogonal entries
\[
                   (4,(w+4)/2,2,1),\quad (5,(w+4)/2,2,1)
\]
according to sign, or the second alternative has one of the seven rows below. Without the lower bound on \(e_3\) an additional width-six grid case may instead be retained on the bounded side. No assumption on certificates for proper sections occurs here.

Write \(V=Q/\langle x\rangle\), \(\Gamma=M/Q\), and use the class vectors \(\mathcal O\) of [Opposites](Opposites.md). For a class vector \(v\) with lift \(y\) the point subgroup \(D_v\) is the image in \(\Gamma\) of \(C_{Q_y}(x)\). A shared \(t\) is a nonidentity member of at least two of these point subgroups. Put \(I_t=\{v:t\in D_v\}\), \(W_t=(t-1)V\), \(m=\dim W_t\) and \(R=\langle D_v:v\in I_t\rangle\), with kernel \(N\) on \(W_t\) in the rows below.

| \(w\) | \(m\) | \(k=w-m\) | \(R/N\) | upper group for \(C_\Gamma(t)/R\) |
|---:|---:|---:|---|---|
| 10 | 6 | 4 | \(\Omega^-_6(2)\) | \(S_3\) |
| 10 | 6 | 4 | \(\Omega^+_6(2)\) | \(S_3\) |
| 12 | 8 | 4 | \(\Omega^+_8(2)\) | \(1\) |
| 16 | 8 | 8 | \(\Omega^-_8(2)\) | \(S_3\) |
| 16 | 8 | 8 | \(\Omega^+_8(2)\) | \(S_3\) |
| 18 | 10 | 8 | \(\Omega^+_{10}(2)\) | \(1\) |
| 28 | 12 | 16 | \(\Omega^+_{12}(2)\) | \(1\) |

Here \(N\) is extraspecial of plus type and order \(2^{1+2k}\), \(C_\Gamma(N)=\langle t\rangle\) and \(N_\Gamma(N)=C_\Gamma(t)\). The last column means that the quotient embeds in the indicated group. The rows only assert the existence of the indicated local data and need not be mutually exclusive for different choices of the shared involution.

### Proof

By characteristic two type \(C_M(Q)\le Q\), and \(Z(Q)=\langle x\rangle\). The action of \(\Gamma\) on \(V\) is faithful. An automorphism of \(Q\) acting trivially on \(V\) changes lifts by a linear functional with values in \(\langle x\rangle\), realized by inner conjugation by nonsingularity of the commutator pairing. The kernel in \(M\) is therefore \(Q C_M(Q)=Q\). In particular
\[
                       |M|\le 2^{1+2w+4w^2}.                            \tag{2}
\]
Also \(x\) is central in a Sylow 2-subgroup of \(G\). For \(S\in\operatorname{Syl}_2(M)\), the center of \(S\) centralizes \(Q\) so lies in \(Z(Q)\). Hence \(Z(S)=\langle x\rangle\), and \(N_G(S)\le M\) forces \(S\) to be Sylow in \(G\).

Here are the steps supplying the sharper information.

* [Irreducible](Irreducible.md), using [Commuting](Commuting.md), [Seven](Seven.md) and [PlaneProducts](PlaneProducts.md), gives irreducibility of the actual module. [Tensor](Tensor.md), [Natural](Natural.md), [Cube](Cube.md), [NoPlane](NoPlane.md), [Orbits](Orbits.md) and [Maximal](Maximal.md) give maximal singular \(X_v\), the alternating trilinear forms and the cubic displacement test. [Pure](Pure.md), [Triples](Triples.md) and [Shears](Shears.md) use the maximal local 3-rank at \(M\) and give one orbit, \(w\ge6\), and radical-free third polarization at every point. The lower bound \(e_3\ge4\) is unnecessary for these steps.
* [Overlap](Overlap.md) and [Shared](Shared.md) give the possible actions attached to a shared involution. [Lift](Lift.md), [Lagrangian](Lagrangian.md) and [LinearExclusion](LinearExclusion.md) prove that at least one has \(\langle I_t\rangle=W_t\). Fix such a \(t\). By [Opposites](Opposites.md), \(w\) is even. Its proof uses the self-centralizing 2-core at a possibly different class of involutions.
* If \(m=w\), use [Full](Full.md), then [TensorProduct](TensorProduct.md) at \(w\ge8\) and [Six](Six.md) at \(w=6\). The exceptional 1,701-point option is impossible by Opposites §4. The actual tensor action leads to an ambient \(\Omega(E)\) in dimension \(w+4\) by [Polar](Polar.md) and [OrthogonalClosure](OrthogonalClosure.md). The group \(G\) embeds faithfully in its action on the reconstructed space, with image precisely this orthogonal group. The two [SpinModels](SpinModels.md) calculations supply the specified indices, giving \(C_0(G)\).
* If \(m<w\), [Clifford](Clifford.md) eliminates the two exceptional actions on fifteen points. The plus grid in dimension four goes to [Grid](Grid.md) and [Labels](Labels.md), and yields either some full-rank occurrence as above or \(w=6\). In the latter case (2) already gives \(|M|\le2^{157}\), and [GridSix](GridSix.md) excludes the two residual configurations if \(e_3\ge4\).
* In all other cases use Clifford and [Symplectic](Symplectic.md), followed by [Movement](Movement.md) and [PureSpinors](PureSpinors.md). Of the nine rows, both symplectic ones have odd width. For the remaining seven, [SharedCentralizer](SharedCentralizer.md) proves the entries and \(|M|<2^{244}\). These are actual centralizer bounds without any odd-core quotient.

Apply [Fixed F4](../transfer/Fixed.md) to \(x\). It supplies a faithful action of the simple \(G\) in degree at most \(|M|^2\), hence \(|G|\le B\). This proves (1).

### Uniformity

The marked spaces in the argument are subquotients and finite linear constructions on the group tables. In particular subsets and relations can be coded by truth tables, and terms in the subgroup and module chains are obtained by adjoining elements with a strict increase in size. Formation of all intersections, ranks, class sets, radicals and induced maps uses primitive recursive lists with the direct checks of [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex). A shortest path in any of the graphs has length below its number of vertices. Searches for contradictory minimal configurations range over those lists. The odd-order and isolated-involution arguments where invoked use the paper proofs in Parts I and III, including [III, Chapter 1](../../RankTwo/01-isolation.tex). The orthogonal end step uses v2's uniform integral equation theorem, not a specialization at each fixed dimension. It compares both directions of the group isomorphism. The proof above performs no induction on the truth of a classification statement for a smaller proper section.

## 2. The precise finite obligation

For the assembled route let \(\Psi(G,x,t)\) be the conjunction of the three assumptions in §1, simplicity and characteristic two type, \(e_3\ge4\), and one of the seven displayed rows with its definitions and the extra information about \(N\) below the table. The tests include \(t\) shared, \(\langle I_t\rangle=W_t\), and \(m<w\). One may add that no shared element has \(\langle I_t\rangle=W_t\) and \(m=w\), by trying the full-rank branch first. Equivalently one can delete \(t\) and its conditions altogether, retaining the possible widths \(10,12,16,18,28\), provided an ordinary proof handles that larger set of tables.

The following **single closed requirement** suffices.
\[
    \text{For each table }G\text{ of order at most }B
    \text{ and markings }x,t,\qquad \Psi(G,x,t)\Longrightarrow C(G).
                                                                    \tag{3}
\]
Require the full answer, including every word derivation for any presentation used. In the restricted route through [SourceRoute §1](../../B8/SourceRoute.md), \(\Delta_0(3)\) may be added to \(\Psi\) as it is tested and carried forward there. No existence of accepting prior certificates for sections is a coordinate of \(\Psi\). This is important because word proofs attached to the sections have no a priori bound in the order of a table. The tests on centralizers, fixed spaces, actions and embeddings in the table are all finite enumeration or isomorphism checks on given finite domains.

**If** an ordinary argument proves (3), then [Fixed F1 and F5](../transfer/Fixed.md) applied to the list of all tables with these finite markings prove (3) in \(I\Sigma_1\). A raw numerical code of a table of bounded order is first located in the fixed list by comparing decoded entries. In particular no bound on arbitrary relabellings or a redundant input code is assumed. Combining this with §1 gives the full nonclosed conclusion for the assembled route. In [Fixed F8](../transfer/Fixed.md) the immediate unbounded input \(C_0(G)\lor |G|\le B\) can already be used without (3). F8 has separate hypotheses on the smaller sections and on the final finite answers.

The status of possible ordinary inputs for (3) is tracked in [Published](Published.md). Neither the existence of the finite list nor the source names alone prove (3).

## 3. Other branches and source boundary

The [pinned recognition setting](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L18-L33) starts with \(e(G)\ge4\), a maximal 2-local at the involution, a 2-core of symplectic type and a subgroup realizing \(e_3\). The implication \(e_3\ge4\) does not follow formally from \(e(G)\ge4\). On the [rank-retaining route](../../B8/SourceRoute.md) it is supplied by the prime selected in the preceding reduction. This note has deliberately separated the one use of that lower bound in the nonclosed branch.

The earlier B8 notes supply further paper arguments. Their inputs deserve separate checks if combined with (1).

* [HigherCenter](../../B8/HigherCenter.md) and [CenterFour](../../B8/CenterFour.md) concern the two nonextraspecial cases. The width bound for an extraspecial core is in [Width](../../B8/Width.md). In particular \(w\ge4\) under their stated hypotheses.
* At width four, (2) gives \(|M|\le 2^{73}\) directly, so the order clause of (1) holds. The earlier [Recognition](../../B8/Recognition.md) and [Certificate](../../B8/Certificate.md) route to the fixed Conway row uses concrete calculations. The uniform reduction here needs no new assertion about those calculations. To avoid them completely in the unbounded proof one must retain width four in the final bounded test.
* At \(w\ge5\) with \(x^G\cap Q=\{x\}\) the earlier [WeakUnitary](../../B8/WeakUnitary.md) derives the unitary action used by [UnitRanks](../../B8/UnitRanks.md) and [UnitGraph](../../B8/UnitGraph.md). The earlier file with SHA-256 **BB0ADC69DF66566BE5D5BE3E22867B6387A04427E2CD1F4396BAC91C5737ED08** has its final section inserted in the theorem statement. Read lines 1–4, line 27 to the end, then lines 6–26. Its displayed assumption (1) is exactly weak closure in \(Q\). The proposed conclusion is tag two at \((1,w+1,2,1)\), with the matrix comparison in UnitGraph §6. None of these weak-closure arguments was used in the nonclosed theorem.

The old [SourceRoute §3](../../B8/SourceRoute.md) referred to a missing file named RankFilters.md. It is absent from the received B8 folder and the B8 history checked by the team. We make no appeal to that file. The use of local 3-rank in Pure, the elimination of the 1,701-point and odd-width cases here, and the direct spin table comparison are actual replacement arguments for this route. The global pretrichotomy, weak-core exclusion and standard-type steps of SourceRoute §§1, 2, 4 remain separate from this reduction.

## 4. Records

The main new terminal inputs have these SHA-256 values.

| File | Digest |
|---|---|
| LinearExclusion.md | C34A40DF140033F228F3C5ECCB7FB423495965F4A9015360D8BE275500641D77 |
| GridSix.md | B7727A98189036939BE63410690523A56BDC4D30B2B15457279DE4715454F898 |
| Opposites.md | 20D3A13D8146C4742283C7C11F1AABD79500E000F069178D387352A88DBD8D2A |
| OrthogonalClosure.md | CF8212922FF954B62C7CA8FFCC78BC42162DFBA7854B1C9657F38A61B6196C43 |
| SpinModels.md | 491CE9EE4E8F06CD261A9E4EB3D0D1E14844A5FD960BAFD2D5C0AD2BA22A3568 |
| SharedCentralizer.md | A9AB43DCC31B88A4F5B0E0CCFBC5BC9C05B6625C1584D23B89FF4054DEF7BA0B |
| Symplectic.md | 7AC70AF39A9656E75FDF39459056102E15002D612F420B733D83AC9642C796DD |
| Fixed.md, through F8 | 741B2CB0F02A196CA4E26E5808790736F76DEDBD79FDDFCB6475AE77FC8F8050 |
