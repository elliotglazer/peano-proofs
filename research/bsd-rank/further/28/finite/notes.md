# Local calculations for the restricted-induction growth theorem

Here MI denotes the determinant paper, ML the modularity paper, AH1 the restricted-induction ray paper, and RA the rank arithmetic paper. The numbered statements of MI are used below with the versions pinned in the review.

## Which curve and which prime

The input is a short integral equation with nonzero discriminant. Deleted primes are computed from this equation. Reducing to a primitive twist by taking the largest \(c\) with \(c^2\mid A\) and \(c^3\mid B\) and choosing the sign of the constant coefficient preserves the invariant. Zero coefficients are handled separately on the exceptional list. This canonical form can have a different list of deleted primes. MI 42.2 is needed going back as well as going forward.

Use the direct three comparison on the canonical form only in the seven direct rows with \(I_3\), absolute irreducibility after cyclotomic restriction. In the other rows \(I_5\) is supplied by the order twelve inertia image at three, and on failure of \(I_3\) in a direct row by ML 6.11. In particular one must still switch in an order twelve row even when \(I_3\) holds. The companion is made on the preliminary five-torsion and comparison is performed on its actual twist. Its canonical representative is used for the three test only. The order twelve calculation on the original input gives two distinct primitive third-root eigenvalues at five and an element interchanging their eigenlines. The projective inertia image is \(S_3\). Restricting to the field of fifth roots has no effect on this inertia, which is at three. This verifies the absolute irreducibility needed in the switched case even if the three row of the companion has changed.

One signed ray record would already contradict the numerical assertion of AH1 1.1. The implication is valid on the canonical companion as well. For a proper residual image MI 19.2 uses its own proper-image argument. For a full image one must compare the multiplicities of the degree six and degree four terms at a common disk. Merely locating their zeros does not imply this. The map from a failed MI record to an AH record forgets the extra identification and keeps the same ordered ray data. No estimate on the diameter of an unknown disk depending on a curve is necessary.

## Initial levels at three

Let the normalized orders of \(A_0,B_0,\Delta_0\) be \(a,c,d_0\). The normalization index is maximal subject to \(a\ge0,\ c\ge-1\). In particular \(a<2\) or \(c<2\). Away from \((1,0)\), \(d_0=\min(3a,3+2c)\). This follows by checking equality of these two numbers under the restriction on \(a,c\). For the exceptional pair cancellation can raise the order without bound. Do not apply the integral-invariant upper bound in the nodal cases. The following is the needed part of MI 44.3 after the possible switch. The symbols in the middle column are the three-parts of the ordinary start and first length comparison.

| Input on the selected equation | Pair | Restriction actually used |
| --- | --- | --- |
| \(a=0,c\ge0\), or \((1,0,6)\) | \(1,1\) | Good order after the indicated twist |
| \((1,0,d_0)\), \(d_0>6,\ 3\mid d_0\) | \(1,1\) | First change \(1\to3\) |
| Same with \(3\nmid d_0\) | \(3,3\) | Upper signed kernel throughout |
| \(a=1,c>1\), or \(a\ge1,c=0,d_0=3,b>1\) | \(1,9\) | Quartic order and specified line |
| \(a=1,c=0,d_0=4\) | \(3,81\) | Cubic row \(r=1\) |
| \(a=0,c=-1\) | \(1,81\) | Cubic row \(r=2\), connected dual and mixed comparison |
| \(v_3(j)=1\) | \(3,27\) | Kummer valuation prime to three |
| \(v_3(j)=7,\ 3^{-7}j\equiv1\bmod3\) | \(3,243\) | Marked order with the two tests |

For \(d_0\ge6\) in the exceptional pair write \(A_0=3u\). Choose \(s\equiv-B_0\bmod3\) with \(s^2\equiv-u\bmod9\). Then \(B_0^2-4s^6\equiv0\bmod27\) and \(B_0+2s^3\) is a unit. Hence
\[
 f(s)=B_0-2s^3+3s(s^2+u)\equiv0\bmod27 .
\]
Substituting \(x=9X-3s,\ y=27Y\) in the twist by \(-3\) gives
\[
 Y^2=X^3-sX^2+(s^2+u)X/3-f(s)/27 .
\]
The new \(c_4=-16u\) is a unit and the discriminant order is \(d_0-6\). Thus \(3\mid d_0\) is the residual zero-valuation test in the node. In that case one uses the exact crossing comparison of MI 32.6–7. One cannot impose a single flat condition on the full signed upper module and the lower module.

The first quartic row needs the twist shifting inertia exponents \(5,7\) to \(1,3\) modulo eight. The other uses the translated cubic with \(b>1\). The relevant line is chosen on the finite class list with order interval \(W/\pi^{16}W\), since a residual self-extension has order \(3^4\) and the quartic ring has \(v(3)=4\). This is a different quartic calculation from the quadratic restriction at five. In the \(27\) case \(v_3(j)=1\) forces \(a=1,c=0,d_0=5\). The translated parameter has order \(2/3\). The basis \(1,X,X^2/3\) subtracts two from the polynomial discriminant order seven. The resulting nonunit cubic class excludes an unramified diagonal variation by the norm test, since the valuation of a norm from an unramified cubic is divisible by three. The torsor calculation uses precision 36 there and 48 for the last row.

## Cubic descent and its dual

A finite group on a list of geometric points can have several integral models in these ramification ranges. Retaining a generic graph map without testing its integral extension would lose the nilpotent directions in precisely the two rows where the wild norm is used. In the direct diagram argument the Smith denominators of the evaluation matrix are bounded by \(n\) through the character table. Conversely one can certify that bound by solving \(EY=nI\) modulo \(\pi^{P+2v(n)}\). The unit determinant after division by \(n\) survives changing the preliminary lift. The loss \(v(|\Gamma|)\) is paid once to get equivariant columns by averaging. The tensor square costs \(2v(n)\). Exact Hopf identities then follow in the generic tensor products. A prescribed map given only on points needs its own pullback test. The graph and interval estimates of MI 6.1–2 still apply when starting from an earlier ambient model.

For descent after a finite unramified extension, invariance of the lattice is enough. Averaging by the reciprocal of the extension degree can fail when that degree is a multiple of three or five. The integral trace-dual basis recovers the coefficients without dividing by the degree. At \(81\) full semilinear descent is explicitly required by ML (6.33) and the preceding paragraph. At \(243\) the test includes the transports \(\tau,\sigma,\phi\). On enlarging unramified constants, \(z\mapsto(\phi^{-1}z)^3\) remains scalar linear in the residue algebra. This makes a bounded search possible on the normal chart base with its unramified splitting constants fixed before the auxiliary primes. Where only constituents are given at five one first obtains invariance from uniqueness of the extension by closing its graph against the conjugate, as in MI 13.1.

For \(r=2\) an order on the generic character dual constructed from a faithful column need not be the Cartier dual of the chosen order. It does imply a useful bound. Every unramified quotient of that generic dual is killed by three. For a connected order, if the least coordinate valuation at a point is \(u\ge1\), the linear term has order \(3+u\), all mixed quadratic terms have order at least \(3+2u\), and the cubic terms have order at least \(3u\). Thus after one tripling \(u\ge3\) unless the point vanishes. In that range the linear term dominates strictly and a nonzero point cannot have finite three-power order. A point of the quotient is tested over unramified constants so the initial inequality \(u\ge1\) holds in integral units.

The reduction onto special geometric points is surjective by the finite idempotent calculation. Apply the bound to the special points of the actual Cartier dual. Closing \(3M_j^*\) inside that dual now gives a connected subgroup. Indeed each of its generic points reduces to zero and its special points inject into the dual's special points. Dualizing produces a quotient with connected dual and generic group \(M_j/M_j[3]\). For the pre-jet free module this quotient is \(M_{j-1}\). Closing the generic image is important. Equality with the special image of multiplication by three need not be available. This shortens the extra height for this particular argument to one. The original \((m+1)h\) works unchanged.

For the \(r=2\) tangent the ambient bound is two. Imposing \(\beta=0\) gives bound one only on the actual kernel. The local algebra comparison still needs a nonzero direction on a lift modulo nine. MI 37.4 excludes its having \(\beta=0\). MI 37.7 supplies the mixed lift at height 38, allowing unramified coefficients also when \(\bar A=-1\). With the curve point through three digits the \(T^2\) term vanishes. After adapting the coordinates the mixed lift removes \(TY\). On \(Z_i=0\) a quadratic is chosen with \(TX\) coefficient \(c\ne0\) and \(Y^2\) coefficient \(e\ne0\). Its three-variable symmetric matrix has determinant \(-c^2 e/4\). This remains a unit in characteristic three. The local ideal needs only one generator for the image in question, even if there are additional relations in the full entry algebra. This gives \(e_3=1,\ g=2\cdot4^t\) as used by MI 38.3.

## The signed comparison at 243

Here \(v_3(j)=7\) gives \(a=3,c=1,d_0=5\). Write \(A_0=27u,\ B_0=3g\). Direct substitution gives
\[
  3^{-7}j=\frac{256u^3}{g^2+4\cdot3^4u^3}\equiv u\bmod3 .
\]
For the marker, \(2^{1+j_0}g\equiv\pm1\bmod9\) determines one \(j_0\in\{-1,0,1\}\). The cubes of units modulo nine are the two signs. Hence the marker is unchanged under a unit twist while the Fricke sign changes by that unit's residue. Read all signs after the twists. The chart gives \(\Theta(X,Y)=(iX,-Y)\). In the leaf coordinates \((Y,X)\) the difference of the two translates is \((-Y^3,iX^3)\) and the other operation is \((-Y^3,-iX^3)\). Inversion changes the second coordinate, giving the negative sign before projection. With \(\nu=-\bar g\) the final sign is \(-\nu=\bar g\) on the group and on its dual. Thus both tests used in excluding the extreme minima are present.

The chain of pairs has a sharper forbidden length. Only \((5,3),(3,3),(5,1),(3,1)\) occur and both coordinates are nonincreasing. The middle two are incomparable. The two-block argument rules out a run of \(2e\) for each unequal pair. If no equal pair occurs, there are at most \(6e-3\) layers. If it occurs for fewer than \(ed\) layers, there are at most \(4e+ed-3\). This yields the bound in the proof, and the existing budget \(3e\max(d,2)\) always dominates it.

For the two-line argument, do not discard the second term of \(q^3-\theta^{2r}q\). At \((1,5,3)\) the orders are nine and five. The special cube is nonzero from the relation. The vanishing follows separately from trivial special \(\sigma\) and the direct Frobenius identity. At \((3,3,1)\) the roles of the two terms exchange. This is a test on the coordinate algebra. All special geometric points can be zero even when the cube is nonzero.

The projector denominator must be taken on the full integral modules after choosing the auxiliary level. For a cyclic permutation of length \(3^h\) the invariant projector has denominator \(3^h\) there and acts as the identity on the augmentation quotient. For the actual list choose \(b\) there, then \(d=h+b,\ B=3\max(d,2),\ J=d+B\). If \(p_i\) are scaled projectors with sum \(3^b\), the image of the common map \(x\mapsto(p_i x)_i\) on \(H_d\) sums to \(3^bH_d\). Summing from the entire product of images can produce a larger group. At the common precision \(J\) the simultaneous span must retain the same coefficients on the selection and the residual trace coordinate. Without this one cannot read a scalar equation on each selected column.

## The actual switch at five

There are four normalized types at five. A negative invariant valuation gives the node after the common twist and scaling. When the invariant is integral, the minimal discriminant order below twelve is zero, removable six, or can be brought to four or eight by the shift by six when even. An odd order is three or nine. These are the good, cubic and quartic alternatives. A twist by five only occurs where five already divided the original discriminant.

For residual dimension two the first-order group has order 625. Thus the search for a lattice over the good, quadratic or cubic base uses \(W/\pi^{4e}W\) where \(e=1,2,3\). The good and cubic supersingular argument uses precision \(2e+3\), the quotient torsor corrections at most \(25(2e+3)\) layers, and splitting by nearest roots only after the depth exceeds \(e\). At layer zero the additive-polynomial correction can require a further residue splitting field. The field is taken in common for the finite list and pair comparisons. In the good ordinary and restricted quartic cases the indicator calculations on the order and dual give the connected line. For the quartic row the relevant twist is made on the quadratic base. Inertia there has an element with \(\omega=-1\), preserving the distinguished line. On full inertia the ratio after undoing the twist is \(\omega^3\). The missing quotient of order two has no additive character into characteristic five. MI 13.4 gives at most \(h^0_5(\operatorname{ad}^0 V)+1\) in these cases.

For the node the kernel of the valuation on \(H^1_5(\omega)/\langle c_0\rangle\) is defined precisely when \(c_0\) has zero valuation modulo five. In that case reserve one coordinate. The later inertia element must fix all lower good modules as well as read the companion, tangent and target valuations. It is insufficient to use an arbitrary element with the correct action on one Kummer generator, or to select the maximal unramified field before adjoining the comparison tables. The common field in the proof is constructed with all such tests, then one takes its unramified part. The smaller tangent bound of \(h^0_5\) applies to classes killing that entry. When the valuation residue is nonzero the entry is a unit and the smaller kernel is unnecessary.

The intermediate maps act on full free modules. Their images can be nonfree. At the levels \(d,25d,25d,5d\) in order, the operators are identity, \(\Xi\Xi'\), \(2L-M_B\), and \(r_{\rm full}(1-\epsilon w'_5)/2\). The first two nontrivial scalar identities on the images involve 30 and 20. Thus dividing to obtain an integral projector is invalid at five. In the cubic case use one spare digit in the correspondence and norm calculation, since a difference killed by 30 at the higher level vanishes at the requested level. For the free norm kernel over the fixed auxiliary cover take \(n=|Z(h)|\), \(b=2(1+6n v_5(n))\), \(D=bh\), then \(D+1\). The quotient by the norm kernel and the projector image are different operations. The quartic order is obtained only after taking the anti-invariant images on the vector fields. The nodal map annihilates the lower modules by the chosen inertia action and lands in the signed new kernel. The finite-height line calculation of MI 13.9 is used here.

A primitive integral companion vector on the enlarged test list gives the strict initial comparison. The cubic image can have content one in base-five digits, accounted for by the transpose identity, and this costs one more digit together with multiplication by 30. The entry costs are zero, at most two, one and \(v_5(-v_5(j'))\), respectively. Positivity at later levels is not an assumption. The transfer uses \(\mathcal R(C(X))\) first, followed by the target trace list at \(X\). In particular \(P_3(C(X)^\circ)\) alone is never treated as a five-torsion isomorphism of \(C(X)^\circ\) with the preliminary input.

## The numerical endpoint

The common comparison uses the full level and trivial twist to read a determinant. Cuspidal positivity intervenes on the period representation. One cannot infer positivity from an integral presentation of the Hecke matrices alone. The determinant omits five even at good reduction. The omitted factor for the actual equation is recovered by MI 24.6. On reinstating an original twist, one uses its own deleted set. If \(5\mid D(E)\), the factor stays deleted there.

For an independent normalization check, let \(r\ge4,\ k,b\ge0\). The required coefficient is the Taylor coefficient at four with factor \((-1)^k/k!\). The RA truncation stops at \(U=2^{2(k+b+3)}\), and the odd logarithm expansion has \(U(b+2U+10)\) terms. AH1 22.2 uses the same truncation and adds a comparison at \(m=2^{k+b+90}\). The three errors are bounded by \(2^{-b-2},2^{-b-2},2^{-b-16}\). Their sum is strictly below \(2^{-b}\). Since \(2^5\cdot3\mid D\), \(2^{18}3^5\prod_{p\mid D,\ p\ge5}p^2\) divides \(72D^3\). Periodicity at that level and vanishing of the cusp average therefore give exactly
\[
 \left|b_{k,b}\right|\le
 2^{4(r+4)^2} D^{3r-5} r^{-k}+2^{-b}.
\]
For the arithmetic transfer, failure of the cusp hypothesis is witnessed by a finite strict separation. The conserved sentence has, for each fixed input and requested inequality, an existential disjunction between such a failure witness and the rational inequality. This use does not conserve a statement asserting existence of a common analytic function.
