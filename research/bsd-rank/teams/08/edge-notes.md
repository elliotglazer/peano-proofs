# Mathematical notes on the reverse five-adic graph

## Start with the character list

There are three different statements of perfection here.

1. Compact parabolic characters have the perfect alternating pairing at every exponent. The character list includes all classes on the independent cover. This works before any Hecke selection.
2. After killing the two reduced functions on the first input one obtains a perfect pairing between \(T\) and the slope quotient \(G/Z\). For an input merely in \(Z\) the two parabolic component values need not have roots. This prevents using the end formula for that input.
3. The symmetric monodromy map \(J\) from slopes to their dual can have kernel. Its possible failure is precisely the constant-vector defect.

To test the distinction I wrote the following matrix in coordinates \(e_i-e_e\). The restricted dot product is \(I+\mathbf1\mathbf1^{\rm t}\) of size \(e-1\). All minors needed to reduce it to Smith form are units except the last factor \(e\). One can avoid Smith form by realizing the dual as \(R^e/R\mathbf1\). Then the kernel is the constants of zero sum, and sum modulo \(eR\) describes the entire cokernel. The resulting two defects are in perfect pairing even at a bad exponent. This gives the transfer argument directly by testing the first quotient and passing to the second by the adjoint.

A useful check on the prohibited lift occurs with \(D=1,p=11\) on the additional level-two cover. The three-cusp degree is \(d=1\), the edge count is five and the upper genus is four. Modulo five the constant vector of ones occurs as a slope and is in the dot kernel. Modulo twenty-five every constant vector of zero sum has all entries divisible by five. The reduction on those kernels has zero image. The original calculation in ML 28.3 avoids this by lifting an element in the kernel of the entire slope map. The distinction persists even when the lower component has genus zero.

For an independent test involving the deck ring take \(A=\mathbb F_5[C_5]\), \(t=\delta-1\). On \(A^2\) let \(D(x,y)=(ty,t^4x)\). It has image equal to kernel and that image lies in \(tA^2\). Doubling by its negative transpose on the contragredient dual gives the alternating example in `b08:edgedeck`. The reduction at \(t=0\) annihilates the old kernel image and the new kernel has dimension four. Thus even the exact selected sequence with zero lower part and a perfect coefficient pairing does not by itself license a reduced kernel identity. The example tests the algebraic inference only.

## Local calculation

Away from a node the second order is \(ml\). Evaluating a disk with first order \(mn\) gives the symbol of \((r,\bar g)\) using \(r^m=\bar f\). The factor \((-1)^{mnl}\) comes from reversing the order in each cross difference. At an edge the two boundary pairs of orders are \((a+n,b+ml)\) and \((-a,-b)\). The numerator evaluation has the same cross sign. The expansion of the second leading coefficient at the far end contributes the extra \(mal\). After subtraction the exponent is

\[
      mnl-(a+n)(b+ml)-ab-mal\equiv nb\bmod 2 .
\]

This is the sign in \(\prod(-u_i)^{-b n_i}\). The power of the component-root quotient is \(b\), with no divisibility condition on \(b\). Restricting \(g\) to \(Z\) would yield only orthogonality. Orthogonality and ambient perfection prove the counting squeeze, but evaluating against all slopes is still needed to identify the inertia action as the dot product.

For \(f=\tau(x)/x\) the two component roots may be chosen as one. With \(P=\prod a_i^{n_i}\) one has \(v(P)=-d/m\) at the node of width one. This follows from both valuation normalizations. The ratio \(P/\tau(P)\) reduces to \(\bar\zeta_m^d\) by multiplying \(P\) by \((p^{1/m})^d\). Missing the inverse would negate the entire row. The common orientation is harmless for the defect and annihilator statements. Individual unrelated orientations for different edges would spoil the constant-vector calculation.

## An alternative to the first precision increase

First I tried deducing \(T_r\)-equivariance solely from the old matrix \(\left(\begin{smallmatrix}1&W\\W&1\end{smallmatrix}\right)\). Its image can be proper at the requested precision. In the test \(W=6,p=11\), the matrix is singular modulo five, and its image has index five modulo 125. Nevertheless \(v_5((p+1)^2-(W+p/W)^2)=2\), which is enough for the existing argument using \(h+2\) and the slope-corrected lift. This test is a scalar model of the identities.

The shorter proof at \(r\) starts with the first inclusion when adding the \(r\)-line. The good lower charts show the relative degree of its residue field at \(U\) is \(r+1\), the full characteristic-zero degree. A lift of any relative residue basis is a valuation-orthogonal basis. For a unit the multiplication matrix has integral coefficients and reduces to multiplication by its residue. This proves norm compatibility without inverting \(r+1\). The example at residue characteristic seven and relative degree seven in `edge-checks.py` checks that no hidden division by this degree entered the determinant calculation.

The same proof works on both sides of the \(p\) change because the first pullback at \(p\) gives an isomorphism on the \(U\) residue fields. The second \(r\) pullback and its deck correction intertwine that identification. Composing yields the first coordinate of \(T_r\). The second follows by exchanging the branches using the corrected \(p\) involution. This establishes the required compatibility before the first selection. Applying the single-operation argument in ML 30.4 directly at \(r\) would also work once preservation of \(Z\) has been proved. The degree proof makes the dependence on field reduction explicit.

I retained the two-height argument for the quartic operator. There we only need its commutation with inertia, intertwining of the two old pullbacks, and lower corrected Frobenius compatibility on the preliminary selection at both exponents. The old intersection need not be invertible on the residue module. Compute the determinant on the unselected lower lattice, where nonvanishing follows from the equal-norm estimate. Projection of old preimages then handles selected parts. This works with one fixed deck quotient, and the integer \(c_0\) is chosen after that quotient. It is separate from the base-rank threshold used earlier to choose \(h\).

## Polynomial choices and the final test

Use all omissions needed for the selectors in the direct sum. This can be larger than the ordered chain of levels actually visited. The preliminary polynomial projection acts on source and both component targets. It kills the two defects since their common operator is \(r+1\). The later joint trace entries are words in a simultaneous algebra including the curve factor. Membership in individual Hecke algebras would not imply that the same words act at different levels.

At a reverse step, multiply a signed lift by \(X_\epsilon\). This gives a slope-zero element by the short product at \(p\) in the full residue field modulo powers. After lifting the polynomial and using the lower vanishing, lift each coefficient of an expression in the ideal power through the component surjection. Its difference from the desired element is in the full inertia image. Only now project to the remaining selection and sign, then reduce. The resulting row inclusion gives a monic determinant by the adjugate on a column of generators. Freeness over the scalar trace algebra would be an unnecessarily strong requirement.

The visible rank bound \(a\) counts generators over the jet ring and comes from the full bases. The exponent \(m=5^h\) used in the local symbol has no place in the determinant degree. When the residual Frobenius is scalar the trial point \(X_{12}=5,\mathcal N=0\) is enough. The other factors give \(r_5=1,20,30\) or a unit or valuation coordinate, and \(v_l=10\epsilon_l(l+1)\). The bound \(1+a(B_0+2+\sum_l(1+v_5(l+1)))\) makes the leading term visible while killing the entire tested inertia row. A free valuation parameter is supplied in the local presentation as in MI 48.3. Trial evaluation on the finite simultaneous action itself would be unjustified.

The terminal word is a second determinant. The proof in `teams/21/lifting-determinant.tex` for an image killed by \(I\) works for \(I^\mu\) after counting generators of \(I^\nu Z/I^{\nu+1}Z\) separately as in MI 24.1. This gives the factor \(g\sum_{\nu<\mu} q^\nu\) with \(q\) the number of ideal generators. A full augmentation means the variable ideal alone. On a rank-one module multiplication by five shows why only checking the residue augmentation could give a wrong leading-term conclusion.

## Integral arrows and the exceptional two-line calculation

F29 is a test for extending a generic map between given orders. With the character bound \(nE^{-1}\) integral, one uses \(P+v(n)\) digits to recover \(P\) and decide integrality. The tensor-and-interval calculation in `teams/21/lifting-precision.tex` uses at most one additional \(v(N)\) to form missing dual evaluations and the same allowance for the generic map test. Transporting an order to new generic labels does not provide this map between two already given orders. The proof of `b21l:interval` takes multiplication by three from its ambient order. Restriction to flat closures and passage to coset invariants justify the factorization even if generic sections alone would fail to extend.

F30 concerns the separate coefficient-three input. For \((r,l,s)=(1,5,3)\) the term \(-\theta^2 q\) has order five, and for \((3,3,1)\) the cube has order three. There is no cancellation. Both orders become zero after dividing by the value on the quotient, so the coefficient is a unit. The contradiction comes from the direct Frobenius test on the entire special algebra. At \(q=i\theta^s\) in `teams/21/lifting-counterexample.tex` the residue coefficient is \(-i\) in both cases. One can read the special ring as \(\mathbb F_9[t]/(t^9)\) with \(Y=i t^3\). In particular \(Y\) survives and every reduced point is blind to this distinction.

Finally the condition involving absence of signed zero records in MI 1.2 remains a separate input for the full-image case. The reverse graph supplies a conditional comparison using the actual companion. The PA proof obtains its companion data by the marked argument and separate residual input. No comparison here identifies arbitrary lists of good primes at distinct curves or removes an unresolved residual condition by changing coefficient precision.

