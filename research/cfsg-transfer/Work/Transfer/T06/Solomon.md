# T06. Local hypotheses in Solomon's disconnected case

References without a directory are under `LocalAnalysis/ComponentClassification`. The two calls are `CTUFrontierFlat` 1034–50 and `GS79bSec5/CanonicalRoute` 2080–84. At `CTUSol76HbOddLieLeaves` 65–88 and 21–63 the three local inputs y13–15 are combined with the following comparisons. For y13–15 themselves see [T07, Review](../T07/Review.md) Section 3.

Keep the `simpleAmbient` predicate of `Sol76T13Simple` 12–17. For a distinguished 2-component \(K\), properness is supplied by `Sol76T13BalancedProps` 12–15. Set
\[
 Q=K/O_{2'}(K),\qquad S=Q/Z(Q).
\]
The first group is quasisimple with trivial odd core. The composite \(K\to Q\to S\) gives the catalogue mark on the nonabelian simple \(S\) directly by `Sol76T13Balanced` 24–25,102–11. This applies, for instance, in `GSYard01Red` 444–58 and `GSYard03Red` 179–89. The distinction between \(Q\) and \(S\) matters for central squares.

## C1. Two-parts of involution centralizers

The input at `Sol76T13Balanced` 15–22 applies to any finite quasisimple \(Q\) with marked \(S\), even if \(O_{2'}(Q)\ne1\). Two distinct central involutions imply that \(Q\) has a noncentral involution. For **every** noncentral involution \(x\),
\[
  4\mid [C_Q(x):Z(Q)] .
\]

For the second assertion the inverse image of \(C_S(\bar x)\) maps by commutation with \(x\) to \(Z(Q)[2]\), with kernel \(C_Q(x)\). With at most one central involution, use `Sol76T13CenterTwo` 682–755, retaining the separate argument at \(v_2|C_S(\bar x)|=2\) when the center is even. The one-bit loss alone would be insufficient.

For a central four use `Sol76Hq4Final` 10–16 and `Sol76Hq4Main` 24–75. The multiplier maps **onto** \(Z(Q)\) by perfectness, so use the actual abelian structure in [T16](../T16.md) Sections 2–4, [T13, Multiplier](../T13/Multiplier.md) and `Sol76Hq4Row` 15–18,53–144. In a finite abelian group \(A\), \(|A[2]|=|A/2A|\), so this rank cannot increase on taking a quotient. The only Lie entries left are
\[
 L_3(4),\ U_6(2),\ \mathrm P\Omega^+_8(2),\ \mathrm{Sz}(8),\
 {}^2E_6(2),\quad
 \mathrm P\Omega^+_{2n}(q)\ (n\ge4\text{ even},\ q\text{ odd}).
\]
The alternating and sporadic bounds exclude a central four. The first five entries are fixed in `Sol76Hq4L34`, `Sol76Hq4U62`, `Sol76Hq4O82`, `Sol76Hq4Sz8` and `Sol76Hq4TwE6`. Here and below a fixed simple model bounds all its perfect central covers by the finite Hopf table of T16, so fixed calculations stay fixed even when the cover is initially an arbitrary labelled table.

In the variable entry use `Sol76Hq4Spin` 14–101. Pull back \(Q\to S\) to the split spin group. The kernel of projection to the latter is central. The splitting from T16 Section 4, including \(q=3,\ n\ge4\), maps the pair torus involution into \(Q\) with nonscalar natural action modulo the center. For the other assertion use `Sol76Hq4OrthLin` 111–255, `Sol76Hq4OrthCent` 95–348 and `Sol76Hq4OrthProj` 91–162. A natural representative \(g\) of \(\bar x\) has square \(I\) or \(-I\).

* For \(I\), take eight mutually orthogonal nonsingular eigenvectors. Within the two square classes of their norms, pair each of four distinct chosen vectors with a reference vector of its class. There is room to leave one unused vector, since reserving one reference in each occupied class leaves at least six. The four products of the corresponding reflections commute with \(g\) and lie in the derived orthogonal group by conjugacy of the two reflections in each pair. The chosen and unused vectors show independence modulo scalars.
* For \(-I\), take three orthogonal planes with orthogonal bases \(w_i,gw_i\), of equal norm within each pair. Use the three plane signs and \(g\) itself. A nonzero orthogonal complement detects scalars for products of signs, and \(g\) exchanges the two lines in each plane.

Thus \(16\mid |C_S(\bar x)|\). Since the multiplier gives \(|Z(Q)[2]|\le4\), the commutator map gives the assertion. All these frame choices are bounded by tuples of eight natural vectors and ordinary field operations. The center comparison is assembled at `Sol76T13CenterTwo` 757–76.

## C2. Rank two with central involution

In `Sol76R12Sp4` 279–89 assume \(Q\) quasisimple, \(O_{2'}(Q)=1\), \(S\) marked, \(r_2(Q)=2\) and \(z\in Z(Q)\) of order two. The comparison returns a finite field \(k\) of odd characteristic **and** an isomorphism \(S\simeq\mathrm{PSp}_4(k)\). Use `Sol76PclsFinal` 13–17 with `Sol76PclsMain` 66–224. Keep the tests on the cover.

* In the alternating family \(5\le m\le7\) gives rank at most one and \(m\ge8\) gives rank at least four by the eight-letter subgroup calculation, `Sol76PclsAlt` 29–42,59–144. In characteristic two the generic multiplier is odd. The twelve exceptional tests at lines 143–68 of `Sol76PclsMain` are fixed, including \(U_4(2)\) giving the required symplectic model in characteristic three. The sporadic cases at lines 170–200 are fixed too, including the separate cover tests for \(M_{12},J_2,\mathrm{Co}_1,\mathrm{Fi}_{22},\mathrm{Suz},\mathrm B\). Use T16 and [T29](../T29.md) on their respective models.
* In odd characteristic retain the given field for symplectic rank two. For \(\mathrm{PSL}_2\) the cover has rank at most one by `Sol76PclsLinear` 223–90. For all the other variable entries either the multiplier is odd or the following test works. Pull back \(Q\to S\) along the map from the natural simply connected group \(R\). Now \(Z(Q)\) is a 2-group. Split this central 2-extension as in T16 Section 4 and compose with the second projection to get \(R\to Q\).

  Two commuting involutions of \(R\) with independent images in \(S\) give, together with \(z\), rank at least three in \(Q\) (`Sol76PclsLift` 58–97). Take the pair signs on three coordinates in the linear and unitary cases, on three hyperbolic pairs in the symplectic case, and the commuting long-root torus signs on pairs \(01,12\) in a hyperbolic frame for the spin groups. Each nontrivial product acts with both signs. In \(E_7\) take torus coordinates \(0,2\) of the minimal model and retain the two center tests. These are the calculations of `Sol76PclsLinear` 63–96,168–221, `Sol76PclsUnitary` 78–137, `Sol76PclsSpin` 40–132 and `Sol76PclsE7` 20–77. The input field, natural dimension, fixed root templates and their central covers have the bounds of T30, T03 and T16. A pullback needs at most \(|R||Q|\) pairs.

For the rank-two central input continue as in `Sol76R12Sp4` 126–277. The lift from \(\mathrm{Sp}_4(k)\) is onto since the image times the center is \(Q\) and \(Q\) is perfect. The center comparison gives \(Z(Q)=\langle z\rangle\) and the lift is an isomorphism. With \(D=\mathrm{diag}(-1,1)\), take the images of
\[
 s=\begin{pmatrix}0&I\\-I&0\end{pmatrix},\qquad
 t=\mathrm{diag}(D,D).
\]
They commute, \(s^2=z,\ t^2=1\), and \(t\) is noncentral. This supplies the stated witnesses for the kernel argument in `CTUSol76HbOddLieLeaves` 29–34,73–78. For the distinct central-square application to y13 see T07, Review Section 3.

## C3. The involution odd-core comparison

The conclusion of `CTUSol76SigInvCore` 21–24 for \(L\) is
\[
  O_{2'}(C_H(\mathrm{conj}(x)))=1\qquad
  (\mathrm{Inn}(L)\le H\le\mathrm{Aut}(L),\ x\in L,\ x^2=1).
\]
Keep \(x=1\) and all overgroups \(H\), with the involution taken from the inner group. Via `CTUSol76SigL39Bal` 220–34, `CTUSol76SigInvA9` 517–22 and `CTUSol76SigInvJL` 62–149 use the specified \(J_1\) with its exact model equivalence, \(L_3(4)\) and \(A_9\). These are three fixed finite comparisons. For the linear case the inner element cannot lie in the outer unitary class, as checked at lines 127–34. The extra condition on the order of the center for \(A_9\) in `Sol76SigRestrict` 205–09 is retained in the disjunction there, though unnecessary for this implication.

The fourth alternative is the Bender family. Use `Goldschmidt/Steps/G3aBorel` 977–90 on the given model and `CTUSol76SigInvBender` 19–183. For \(x\ne1\), take \(T\in\mathrm{Syl}_2(L)\) containing \(x\). Then \(T\le C_L(x)\le N_L(T)\), and \(C_L(T)\le T\). Thus the odd core inside \(L\) centralizes \(T\) and is trivial.

For \(H\) as above its odd core in the indicated centralizer intersects \(\mathrm{Inn}(L)\) trivially, so centralizes the inner copy of \(C_L(x)\). An odd-order automorphism fixing \(T\) pointwise fixes every other Sylow 2-subgroup. Indeed, \(T\) acts regularly on these, so a permutation commuting with the action and of odd order is trivial. The conjugation action of \(L\) on the Sylows is faithful by simplicity, giving the identity automorphism. At \(x=1\) use simplicity and even order of \(L\), then \(C_H(\mathrm{Inn}(L))=1\). This is the passage of `CTUSol76SigInvCore` 76–176. All automorphisms are among permutations on \(|L|\) letters, with \(H\) a mask on this finite list.

## C4. Combining the local tests

Write Sg for the prefix `CTUSol76Sig` in this section. The reduction `CTUSol76HbOddLieLeaves` 35–63 has the following remaining inputs.

**Rank and centralizer tests.** SgBigCenter 140–71 asserts \(r_2(S)\ge3\) if \(|Z(Q)|\ge4\) with \(O_{2'}(Q)=1\). Otherwise the simple nonabelian \(S\) has rank two by odd order and the ordinary rank lower bound. On all six alternatives of [T04, RankTwo](../T04/RankTwo.md), the 2-part of the multiplier is at most two, by T16, the alternating multiplier and the fixed \(M_{11}\) calculation. This excludes the required 2-group center. For SgC1Rank2 34–49 with trivial center, `LocalAnalysis/RankTwoShapes/SingleInvolutionClass` 15–64 uses the dihedral, semidihedral, wreathed and unitary Sylow alternatives of T04 to conjugate any involution into the given four. The marked copy map transports both elements and conjugator. For nontrivial center apply C2. At `Sol76SigSpHolds` 12–16 and `Sol76SigSpC` 34–120,156–205, an involution in \(K\) lying in its action kernel has nontrivial central image by oddness, so C2 applies to the actual quotient \(Q\). Each noncentral involution of \(\mathrm{Sp}_4(k)\) has two complementary nondegenerate eigenspaces of dimension two. Symplectic bases conjugate it to \(t\) of C2, so give an element commuting with it and squaring to \(z\). For the central involution use \(s\) directly. A four in this group contains \(z\) by rank two, hence meets both involution classes.

**The two exits in SgWTrivial 137–52.** For the cover case `Sol76F316` 352–71 applies C1 and [T07](../T07.md) Section 3 to the indicated proper normalizer. For the single case \(W=w(B,V)\ne1\), \(B\) elementary of order eight, SgSingle 97–132 considers a 2-component \(M\) of \(N_G(W)\). If \(M=G\), simplicity makes \(W=G\). But SgFunctorG 245–56 gives odd order, while a distinguished component contains an involution. Thus \(M<G\) and the composite quotient of \(M\) supplies a fresh simple catalogue mark. The soluble signalizer theorem of [T02](../T02.md) Section 3 enters SgFunctorG with the four \(E\le B\cap K,\ V\le K'\), \(B\le C_G(V)\) in the specified action kernel and \(8\mid |B|\). The same conclusion supplies oddness in SgL38g 389–400. In particular signalizer completion is independent of y13–15.

SgSingleQ 214–62,342–65,449–665 transports to \(M/O_{2'}(M)\) with both marked subgroups. Keep the hypotheses of SgSingleFam 12–27. They are perfect of rank at least two, quasisimple modulo their odd cores and commute modulo **both** odd cores. For each involution of one, the other gives a 2-layer in its centralizer agreeing with the indicated 2-component modulo the centralizer's odd core. Use SgSingleDesc 17–89,143–263 and SgSingleFull 63–122. Both subgroups miss the ambient center, so their maps preserve involutions and rank. Retain normality of the image of the centralizer in the centralizer of the image. The commutator map to the center measures the possible difference.

Apply SgSingleAssembly 29–53 as follows.

* SgSingleAlt 201–66 uses the alternating group on the fixed letters of an involution. Keep five such letters to choose the double transposition in the other subgroup, then use its fixed letters for the reverse comparison. The commutator test runs on the specified permutation action. SgSingleChar2 21–63 excludes the 2-component of the involution centralizer directly in the even classical and exceptional models, including Suzuki and Ree–Tits, by the characteristic-two model tests of [T15](../T15.md) Section 5. For SgSingleSporadic 29–163 the simple model is fixed, with the Held and Rudvalis branches retained.
* In the odd Lie families SgSingleOddB 13–37 and 59–77 uses `CatLeafOddB` 269–289 for the fixed group of **inner** conjugation. See [T08, ModelInputs §5.2](../T08/ModelInputs.md). The argument of [T14 §7](../T14.md) starts with an ordinary component. This supplies quasisimplicity of the 2-components before SgSingleB 206–360 gives actual commuting quasisimple subgroups, each a component for every involution of the other. SgSingleClassical 16–46,68–84,93–223 transports the two fours and the component assertions by the indicated injections with normal image. The ordinary exclusions in the `LocalAnalysis/ComponentInitial/EscapingNotOdd…` files for the respective forms use the supplied matrices, their projective representatives and the quadratic extension for the unitary model. Keep the scalar test on each lift. At SgSingleExc 48–124 the small Ree case would give commuting fours with trivial intersection in a Sylow group of order eight.

* For the other odd exceptional cases retain a **single** conjugator for all components at each fixed involution. SgSingleExcToral 22–502 treats \(G_2,F_4,E_6,E_8\). In SgSingleExcOrbit 64–112,225–319,328–640 the \(E_7,{}^2E_6,{}^3D_4\) calculations use [T03, Twists](../T03/Twists.md) for the twist and sign lists. Weyl words act on the fixed finite root lists. In the matrix conjugation identity at 74–76 one can track each root and its scalar through a word by successive rank-one conjugations. The orbit comparisons ignore an \(\mathrm{SL}_2\) factor because its 2-rank is one in odd characteristic. For the remaining component the common simple root forces the same orbit at lines 279–86 and gives divisibility by the defining prime via the fixed root group. Comparing two separately chosen conjugate isomorphism types would not give equality of components.

  Thus for a four \(A\) of one subgroup the opposite component \(X\) is the unique component of rank at least two at every \(a\in A^\#\). It contains a subgroup of order the defining prime normalized by \(A\). The centralizers of those \(a\) normalize \(X\) and generate the simple model by SgSingleExcTools 96–196,313–42 and SgSingleExcRest 47–147. This contradicts \(X\ne1\) centralizing \(A\). These generation tests use subgroup closure on the finite fixed groups. Use [T03, Lang](../T03/Lang.md) for the fixed algebraic templates before returning to finite fields.
