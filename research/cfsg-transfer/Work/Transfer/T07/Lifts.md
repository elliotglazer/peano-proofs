# Fixed lifts and equality at an unbalanced component

**Claim and domain.** In the Foote comparison of [T06, F2–F3](../T06/Foote.md), let \(G\) be nonabelian simple with the proper-section hypothesis, \(H\le G\), \(a,b\) commuting involutions of \(H\), \(C=C_H(b)\), and \(Y\) a 2-component of \(C\). Write \(O=O_{2'}\). At CC/FooteLitGeneral 19–29 we can test the image of \(O(C_C(a))\) in an actual almost simple intermediate group even for a nonsplit cover. This gives the required commutator bound on all the core-free rows at once. At CC/FooteTopExclusionGSFamily 137–169 a separate dihedral transfer test gives the equality of orders on the rank-two family. CC denotes CFSG/LocalAnalysis/ComponentClassification at revision a41915e0ff87cecea74bdae2913db9b498a39c90.

## 1. Odd normal image across a central 2-kernel

Put \(W=O(C_C(a))\), which contains \(O(C_H(a))\cap C\). By FooteLitLBalance 193–206, \(W\) normalizes \(Y\). If \(a\) moves \(Y\), or acts trivially on \(Q=Y/O(Y)\), that result already gives \([W,Y]\le O(Y)\le O(C)\). Otherwise let \(Z=Z(Q)\), \(S=Q/Z\), and let \(\alpha,A\) be the actions of \(a,W\) on \(Q\). Here \(Q\) is perfect and \(Z\) is a 2-group since \(O(Q)=1\). The map \(\operatorname{Aut}(Q)\to\operatorname{Aut}(S)\) is injective. The displacement of an element of its kernel is a homomorphism from \(Q\) to \(Z\), hence trivial by perfection. Identify the images by this map and put
\[
 I=\operatorname{Inn}(S),\qquad X=I A\langle\alpha\rangle,\qquad D=C_I(\alpha).
\]
Then
\[
                         A\le O(C_X(\alpha)).
\]

Indeed \(A\) has odd order and commutes with \(\alpha\). Each fixed element of \(Q\) has a fixed lift in \(Y\) by parity of the fiber. Thus \(K\), the image of \(C_Q(\alpha)\) in \(I\), normalizes \(A\). Moreover \(A\) fixes \(C_Z(\alpha)\) pointwise. For such a central element lift it fixed to \(y\in Y\). For \(w\in W\), the commutator of \(w\) and \(y\) lies in \(W\cap Y\) and has image in \(Z\), hence has trivial image. These are exactly the two tests in Foote5CoreL34 102–169.

In fact \(A\) fixes all of \(Z\). The homomorphism \(z\mapsto\prod_{\beta\in A}\beta(z)\) kills \([Z,A]\) and is injective on \(C_Z(A)\) by oddness. A nontrivial \([Z,A]\) would contain a nonidentity fixed point of \(\alpha\) by parity, which is impossible.

For \(d\in D\) take any lift \(u\) in \(Q\), so \(\alpha(u)=uz\) for \(z\in Z\). Conjugation by \(u\) preserves \(C_Q(\alpha)\), giving \(K\triangleleft D\). For every \(\beta\in A\) the element \(u^{-1}\beta(u)\) is fixed, since \(\beta(z)=z\). Hence \([D,A]\le K\). Now \(C_X(\alpha)=D A\langle\alpha\rangle\) by factoring off the last two terms. It follows that
\[
                 A\triangleleft KA\triangleleft C_X(\alpha).
\]
So \(A\le O(KA)\le O(C_X(\alpha))\). The proof allows \(K<D\). It requires neither lifting arbitrary automorphisms of \(S\) nor a complement to \(I\).

Here \(F^*(X)=I\) by Foote5CoreLoc 15–64. The simple section \(S\) has its given model since \(C<G\), even for \(H=G\). Thus whenever the model excludes an odd core for every such \(X\), we have \([W,Y]\le O(C)\). This covers both Foote5CoreEven 13–35 branches, including every exceptional multiplier there, and the corresponding sporadic core-free cases. Use [Models M1–M6](Models.md) with the actual \(X\). We need no induction at size \(|X|\), which can exceed \(|G|\) but is at most \(|S|!\).

**The exceptional linear row.** For \(S=\mathrm{PSL}_3(4)\) use the fixed permutation frame of Foote5L34Core 173–214. In that frame \(I\) is the designated simple subgroup of \(R\). Change the frame by the indicated conjugator, preserving the entire image \(X\). For the first three involution representatives \(D\) is a 2-group or nonabelian simple, so \(O(C_X(\alpha))\cap I\le O(D)=1\). The odd part of \([R:I]\) is three, giving abelian \(A\).

For the fourth representative \(r_4\), \(D=C_4\) in the source notation, of order 72 with \(|D''|=9\). Write \(B=O(C_X(\alpha))\). Then \(B\cap I\le D''\) since the latter is a normal Sylow 3-subgroup. If \(x\in A\setminus I\) then \(x^{945}=1\) by \(|R|=2^8\cdot945\). For every \(s\in D\) both \(t=s^{-1}xsx^{-1}\) and \(x^{-1}txt^{-1}\) lie in \(B\cap I\). This contradicts precisely the fixed test Foote5L34Unitary 38–64. Thus \(A\le D''\) is abelian. See Foote5L34Group 24–99 and Foote5L34Core 88–171. This yields \([[W,W],Y]\le O(C)\) without enumerating variable covers. The other unbalanced rows retain the separate tests of T06 F2.

## 2. Rank two in the Foote family

Here is a direct proof of FooteLitOuterTools 106–120 at FooteLitFooteF 85–100. Let \(Q=Y/O(Y)\) be quasisimple with \(S=Q/Z\) either \(A_7\) or \(\mathrm{PSL}_2(q)\) for odd prime powers \(q\ge5\), and \(r_2(Y)\ge2\). Then \(Z=1\).

Both simple models have one class of involutions and dihedral Sylow 2-subgroups, allowing the four-group. In \(A_7\) use double transpositions and the copy of \(S_4\) with parity corrected on a spare pair. For the linear groups, involutions have determinant-one lifts of trace zero and square \(-1\). The matrix centralizer has all determinants by the split torus or the quadratic norm, so conjugacy holds in the special group. Choose \(\epsilon=\pm1\) with \(4\mid q-\epsilon\). The torus of projective order \((q-\epsilon)/2\) has an inverting involution, given in the split case by the determinant-one signed exchange and in the nonsplit case by field conjugation times a scalar of norm \(-1\). Its dihedral extension has the full 2-part of \(q(q^2-1)/2\).

Take \(P\in\operatorname{Syl}_2(Q)\). Then \(Z\le P'\). Indeed the transfer \(Q\to P/P'\) is trivial by perfection and sends \(z\in Z\) to \(z^{[Q:P]}P'\), with odd exponent. This is just the product of coset corrections, using at most \(|Q|\) representatives. Write \(P=\langle u,v,Z\rangle\) with \(u,v\) lifting two generating reflections of \(P/Z\). Both squares are central, so conjugation by either generator inverts their commutator. Hence \(P'\) is cyclic generated by this commutator, and \(Z\le P'\) has order at most two.

If \(Z\ne1\), a four-group in \(Y\) embeds in \(Q\) and supplies a noncentral involution. All lifts to \(Q\) of involutions of \(S\) must now be involutions, by conjugacy and \(|Z|=2\). In particular \(u^2=v^2=1\). If \(uvZ\) has order \(m\), then \((uv)^{m/2}\) is also an involution. Thus \(P'=\langle(uv)^2\rangle\) has order \(m/2\), exactly the order of \((P/Z)'\), contradicting \(1\ne Z\le P'\). This also handles \(q=9\) and \(A_7\) without a multiplier assumption.

Consequently the given projective isomorphisms on the rank-two Foote family are isomorphisms modulo \(O\) by the quotient maps themselves. At a weak step with distinct points the new member is in the family by pointed maximality. At the same point FooteTopExclusionGSFamily 107–115 gives equality of the subgroups. This justifies its lines 144–161 before the rank comparison.

## 3. Equal order elsewhere

For the maximal triple the stable case of UnbalancingLocalCorrespondence 56–83 bounds the order of the common fixed layer modulo its odd core first by the order of its image in \(M/O(M)\), then by \(|M/O(M)|\). Equality makes the map onto. In the exchanged case (85–116, 193–240), the two factors \(U,U^a\) in the centralizer modulo its odd core have central intersection \(E\) of 2-power order. The diagonal \(u\mapsto uu^a\) has kernel \(\{d\in E:d^a=d^{-1}\}\). A nontrivial \(E\) has an \(a\)-fixed involution, so equality forces \(E=1\). Even then the exchanged orbit remains a separate case in UGSChainEqualOrderComposition 123–174.

The Schreier wrapper UGSChainOrbitFixedLayer 195–219 calls 84–193. The layer inclusion at 174 is inside \(C_G(e)<G\) for the noncentral replacement involution. Hence [T06 Balance B1](../T06/Balance.md) suffices, including the full numerator there. This applies also at GrSLitTypeStep 67–133. For the full linear cover, GrSLitL34FactsGMStep 15–39 first transports the simple type or enters the strict proper fixed case. In the first branch the bound \(16\cdot20160\) uses the two explicit central generators of exponent dividing four in GrSLitL34FactsGMBound 17–55. In the other branch GrSLitL34FactsGMFixed 100–121 maps the given fixed component onto its image with odd kernel, retaining both quotients, and uses the model of \((M/O(M))/Z(M/O(M))\) from the proper centralizer. The separate fixed-component exclusions apply as in [T06 §6c](../T06.md). Neither order equality nor the Schreier premise assigns a model to an unidentified group.

## 4. The two auxiliary simple tables

At GSThmB82Sec 192–214, 253–264 one can strengthen the simple alternative to a *specified isomorphism* with the initial group. When the marked subgroup \(B_0\) is trivial, its centralizer is \(G\). The 2-component in that centralizer is \(G\) by simplicity. Thus the source of the section map is all of \(G\), and the surjection has nontrivial target by the marked involution. Its kernel is trivial. Transport the unbalanced mark along that map. For \(B_0\ne1\) the other disjunct supplies actual section answers. In particular GSThmB81FinalE6 28–52 can test \(F^*\) at equality without using a K-group hypothesis on \(G\).

For GSThmB5bLemma513 117–145 keep the additional section map of [T06 §6a](../T06.md) with GSThmB5bSection 16–28. Here the two isomorphisms on odd-core quotients are conditional. The old \(K/O(K)\simeq A_7\) and the deduced \(J/O(J)\simeq A_5\) give both center tests at lines 134–140 *before* calling the auxiliary result. GSThmB5aSecData 193–209 and GSThmB58SubSec 277–285 build the required ambient via subgroups and quotients, and GSThmB58ReChoice 39–47 retains that ambient. If its \(F^*\) has order \(|G|\), all subgroup inclusions are equalities and every kernel is trivial. Compose those particular maps to transport the original mark. The two local isomorphisms by themselves would give no such identification of the ambient.
