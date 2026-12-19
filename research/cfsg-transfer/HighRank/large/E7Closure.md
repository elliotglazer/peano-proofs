# The width-sixteen ambient group is the 56-dimensional matrix entry

Assume the width-sixteen row of [Bridge](Bridge.md) left by [Sixteen](Sixteen.md), with [HalfSpin](HalfSpin.md), [SpinFusion](SpinFusion.md) and [SpinPairs](SpinPairs.md). Use the [v2 integral array](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4198-L4273) of dimension 56. Let \(\widetilde G\) be the entire fixed matrix group for the square Frobenius on that entry.

**Theorem.** There is an isomorphism \(\widetilde G\simeq G\), taking a highest-root letter at parameter one to the given involution \(x\). In particular the tag-two output is \((7,0,2,1)\).

## 1. Roots and matrices

Use orthonormal coordinates \(\epsilon_1,\ldots,\epsilon_6\) together with an orthogonal vector \(\theta\) of square length two. For \(I\subseteq\{1,\ldots,6\}\) of even size define
\[
            \lambda_I=\sum_{i\in I}\epsilon_i-
                                      \tfrac12\sum_{i=1}^6\epsilon_i ,
            \qquad \beta_I^\pm=\lambda_I\pm\tfrac12\theta .
\]
The list of roots, in degrees given by inner product with \(\theta\), is
\[
 \begin{array}{c|l}
       \pm2 & \pm\theta\\
       \pm1 & \beta_I^\pm\quad(|I|\text{ even})\\
       0 & \pm\epsilon_i\pm\epsilon_j,\quad i<j .
 \end{array}                                                           \tag{1}
\]
Use the simple roots \(\epsilon_i-\epsilon_{i+1}\), in order at nodes \(6,5,4,3,1\), together with \(\epsilon_5+\epsilon_6\) at node \(2\), and \(\delta=\beta_\varnothing^+\) at node \(0\). Their pairings give the v2 diagram. The six degree-zero simple reflections generate all permutations and even changes of coordinate signs, so obtain the whole zero-degree system and all \(\beta_I^+\) from the listed simples. Reflection in \(\delta\) interchanges \(\theta\) and \(\beta_{\{1,\ldots,6\}}^+\), and pairs \(\delta\) with \(\beta_I^+\) by \(2-|I|/2\). Thus triples of cases \(|I|=2,4,6\) give a degree-zero root by subtraction, a fixed root, or \(\theta\) by addition. The sums \(\epsilon_i+\epsilon_j\) are paired to \(-1\) with \(\delta\) and go to \(\beta_{\{i,j\}}^+\), while coordinate differences are fixed. These checks and negation verify the entire list. Degree equals the coefficient of \(\delta\), so all positive-degree roots are positive, and the positive zero-degree roots are the differences and sums with first index smaller and its coefficient positive.

Write \(X_\alpha\) for the absolute letter of parameter one. By [RootMatrices §§1–5](../outer/RootMatrices.md) and [IntegralSaturation §3](../outer/IntegralSaturation.md), followed by [FixedCells §§1–2](../outer/FixedCells.md), the full fixed group has the disjoint triangular cells \(B_0 n_w B_0\). Its triangular group \(B_0\) consists of the collected positive root letters with binary parameters, with no torus. Indeed the simple torus parameters are fixed units in the binary field. All Weyl representatives can be taken as products of the \(X_\alpha X_{-\alpha}X_\alpha\). These act by the weight permutations in the 56-row, so give a copy of the Weyl group by spanning of the weights. Only the carrier and triangular-coordinate conclusions of the cited arguments are in use.

The v2 minuscule matrix acts at parameter one by adding the arrow of weight shift \(\alpha\) exactly when the pairing is \(-1\). This rule holds for all roots by the permutation action. For distinct nonopposite roots the commutator at pairing \(-1\) is \(X_{\alpha+\gamma}\), and at nonnegative pairing the letters commute. The direct arrow proof of [E6Matrices §1.1](E6Matrices.md) works here by testing the final arrow instead of a length estimate. At pairing \(-1\), a two-step path first by \(\alpha\) requires initial pairings \((-1,0)\). The resulting pairing with \(\alpha\) is zero, so a third alternating step is impossible. The two orders together give exactly the arrows at the sum. At zero pairing the tests are independent, and at one neither order works.

## 2. Parabolics and the natural half-spin coordinates

Let \(\widetilde Q,\widetilde Q^-,\widetilde L\) be generated respectively by the positive-degree, negative-degree and degree-zero letters. The first two are normalized by the last by the commutator formula. They meet it trivially by grading of the weights, as in E6Matrices §2. Put \(\widetilde x=X_\theta,\ \widetilde d=X_{-\theta},\ \widetilde n=X_\theta X_{-\theta} X_\theta\). The last matrix centralizes \(\widetilde L\) and takes \(X_{\beta_I^+}\) to \(X_{\beta_I^-}\).

By triangular collection the order of \(\widetilde Q\) is \(2^{33}\). The only nontrivial commutators between degree-one letters are those of complementary index sets, equal to \(\widetilde x\). Thus \(\widetilde Q\) is extraspecial, with quotient identified with \(\bigwedge^{\rm even} A\) by the individual monomials \(e_I\) on a six-space \(A\), pairing complements. This is the pairing of the actual space \(V_x\) in HalfSpin, by the dualities in its four graded coordinates.

The actions on this quotient of the three kinds of degree-zero roots are exactly
\[
 \begin{array}{c|l}
      \epsilon_i-\epsilon_j & 1+c(e_i)c(f_j)\\
      \epsilon_i+\epsilon_j & 1+c(e_i)c(e_j)\\
      -\epsilon_i-\epsilon_j & 1+c(f_i)c(f_j)
 \end{array}                                                           \tag{2}
\]
where \(e_i,f_i\) are insertion and deletion coordinates for the natural hyperbolic space \(N=A\oplus A^*\). Indeed the parameter of a degree-one letter gains the shifted letter just when the sum is a root in (1). These are respectively replacement, pair insertion and pair deletion on its index set. Hence the image is precisely the \(\Gamma_x=\Omega(N)\) of HalfSpin.

The action of \(\widetilde L\) on the quotient is faithful. Apply the triangular reduction of RootMatrices §5 within the degree-zero subsystem. The corresponding positive matrices on the even monomial space are upper unitriangular for decreasing order of the weights \(\lambda_I\) by a regular linear functional positive on the degree-zero simple roots. Each Weyl representative acts as the indicated signed coordinate permutation on these weights. This follows from applying the three successive elementary operations (2), which exchange the two ends of each available weight string. The action of the coordinate group on these weights is faithful, since they span the six-dimensional space by subtracting pairs of weights and using the coordinate sums and differences. Thus an element acting trivially must belong to the positive subgroup by triangular intersection. That subgroup has order \(2^{30}\) by the thirty positive degree-zero roots. Its image has the same order. Indeed in the natural action it contains the upper unitriangular six-by-six matrices on \(A\) with dual action on \(A^*\), of order \(2^{15}\), and all alternating upper shears, of order \(2^{15}\), with trivial intersection. Use the faithful correspondence between natural and half-spin actions from HalfSpin §4. This proves faithfulness of \(\widetilde L\).

## 3. Comparing the lifts

Let \(q=e_1\cdots e_6\), the volume in the even exterior space. Use \(X_{\beta_{\{1,\ldots,6\}}^+}\) as \(\widetilde y_q\), and transport to every pure spinor by \(\widetilde L\). The stabilizer of \(q\) consists of the full linear group on \(A\) with dual action and the alternating upper shears by HalfSpin §5. The corresponding generators in the first two rows of (2) all commute with the chosen lift by the root sum test. This defines an equivariant section. On any monomial \(e_I\) it gives \(X_{\beta_I^+}\), by the even sign changes of the degree-zero Weyl group. Write \(\widetilde z_p=\widetilde y_p^{\widetilde n}\) for the opposite section.

The lift relations of SpinPairs §4 agree with the matrix ones. In detail \(X_\theta\) gains \(X_{\beta_I^+}\) on conjugation by \(X_{\beta_I^-}\). The two equal-index letters of degrees one and minus one commute since \(2\lambda_I\) is not a root. Transport gives the equal-label and end-root formulas. For a perpendicular pair take the second point to \(q\) and the first to \(p=e_I\), possible by HalfSpin §5. Here \(|I|=2,4,6\). In the last two cases \(p\in X_q\), and the two opposite-degree letters commute. In the first case their commutator is \(X_{\epsilon_i+\epsilon_j}\) where \(I=\{i,j\}\). Its action is exactly the point group element with degree-two parameter \(p\) by (2), and that parameter is \((p,-)|_{X_q/\langle q\rangle}\) by the complementary-index pairing. These are all the mixed tests of [Transitions §3](Transitions.md).

It follows from SpinPairs §4 and that comparison that there are isomorphisms
\[
           \phi_+:\widetilde Q\rtimes\widetilde L\to Q_x\rtimes S,\qquad
           \phi_-:\widetilde Q^-\rtimes\widetilde L\to Q_d\rtimes S,
                   \qquad S=C_G(x,d).
\]
They agree on the common subgroup and match the sections and end roots. Conjugation by \(\widetilde z_q\) on \(C_{\widetilde Q\widetilde L}(\widetilde y_q)\) agrees with conjugation by \(z_q\) under \(\phi_+\). Indeed the commuting lifts in \(\widetilde Q\) above the pure vectors perpendicular to \(q\), together with \(\widetilde x\), generate the core part by the common hyperplane basis in SpinPairs. The stabilizer in \(\widetilde L\) of \(q\) fixes the lift and its opposite. This proves the assertion by the mixed formulas. Conjugate by \(\widetilde n,n\) to obtain the analogous statement in the other parabolic. The assertions hold for any pure \(q\).

## 4. Passing to the full group

There is only one simple root outside the common degree-zero subsystem, namely \(\delta=\beta_\varnothing^+\). Its representative interchanges the two opposite letters \(\widetilde y_p,\widetilde z_q\) with \(p=1\) the empty product, \(q\) the volume. The lifts \(y_p,z_q\) are opposite by SpinPairs §4, so their product has order three and their two three-letter interchange words agree. Every other positive root group centralizes \(\widetilde x,\widetilde y_q\). This holds for degree zero by (2) and the positive list, and for degree one by the complementary-index rule. Likewise every negative group except the one at \(-\delta\) centralizes \(\widetilde d,\widetilde z_p\). In fact the negative degree-zero letters are the reverse replacements and the pair deletions, which fix the empty index with its lift.

These facts verify the entire conjugation test of [E6Closure §1](E6Closure.md) here. Explicitly in the interchange word \(\widetilde y_p\widetilde z_q\widetilde y_p\) the first conjugation of an ordinary positive group other than \(\delta\) still centralizes \(\widetilde y_q\), because \(\widetilde y_p\) adds \(\widetilde x\) to \(\widetilde y_q\). Thus the middle step is the transition from §3, and the outside steps are in the positive parabolic. The reverse expression works for negatives. All other simple representatives already belong to the common subgroup.

Now apply the joint-group argument of E6Closure §§2–4 with single-root orbits and trivial torus. For clarity its generators are the pairs \((X_\alpha,\phi_\pm(X_\alpha))\) with the matching degree choice. Both projections are onto by (1)–(2), the cells, and SpinPairs §4. The joint Weyl representatives act on the pairs as the matrix reflections. A Weyl word projecting trivially on the matrix side therefore centralizes all generators in the second projection and is trivial by \(Z(G)=1\). The graph of the triangular subgroup and these representatives give the joint Bruhat reduction. For one simple step collect its root first and pass all other positive roots across the representative. At a negative crossing use \(X_i n_i=X_{-i}X_i\) in the binary rank-one group, which follows also in the image from the two involutions with product of order three. This proves joint cell exhaustion. Disjointness in the matrices makes the first projection injective.

The resulting surjection to \(G\) has trivial kernel. In fact no nonidentity member of a negative root group maps into the triangular image. For strictly negative degree use \(Q_d\cap M_x=1\) by SpinPairs. For negative degree-zero roots use the lower unitriangular action at the monomials, with a nonzero arrow by (2), as opposed to the upper unitriangular action in the degree-zero positive subgroup. This test is on \(V_x\), where the positive-degree subgroup acts trivially. Thus a word in a nonidentity Weyl cell cannot be in the kernel, since its representative takes some positive root group to a negative one. The identity cell lies in the positive parabolic, where \(\phi_+\) is injective. This proves the isomorphism in the theorem.

The group \(G\) is nonabelian simple, so the operation of taking the derived subgroup and then its central quotient leaves this isomorphism type unchanged. This gives the claimed [v2 index](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L471-L505) and hence the ambient conclusion in the [width-sixteen implication](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L102-L117) for this row. The finite table and arithmetic observations of E6Closure §6 apply as well.

## 5. Checks and dependencies

The carrier comparison is for the dimension-56 integral entry at \(q=2\). Neither an adjoint matrix model nor a presentation with exceptional multiplier is used. In (1) there are \(2+64+60=126\) roots, and the thirty positive degree-zero parameters and thirty-three positive-degree parameters give the full 63 positive roots. The sign changes in the six-coordinate description act by permutations on the weight list in characteristic two. This is why the two Weyl actions in §4 need no additional torus correction.

Principal SHA-256 values are [SpinPairs](SpinPairs.md), **153F6CC6EAA47553EA0221E2F1FBB1F81ABEFFC502CC955F540F01063FEF1603**, [E6Closure](E6Closure.md), **2239D124231ED084F245616EB1B06D185FA231F2CCBF5BD6B75E1494DE76AAC9**, and the three matrix inputs listed in [E6Matrices §6](E6Matrices.md).
