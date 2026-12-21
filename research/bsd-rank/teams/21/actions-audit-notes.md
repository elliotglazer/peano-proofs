# Protocol A research notes on the construction of the actions

## Problem held fixed

The global comparison consumes actions on actual lattices, including levels where no initial characteristic-zero system has yet been produced. I separated four questions. How is a divisor class attached to a graph character? Which residue fields and branches occur at a prime dividing a comparison level? How is a simultaneous eigenvalue system obtained with the required lower conductor? Can all auxiliary and local computations use numerical induction in one order of choice? The proof fragments answer the parts listed in actions-audit-review.md. All numbering below uses that review's pins. Prior notes and fragments have been left unchanged.

## A common polygon before any character calculation

The finite normal field in MI 15.5 already has an algebraic construction. The more delicate operation is matching each algebraic class to the *right* character on the graph. MI 15.3 allows a terminating search with a short verification. It would be convenient to have an explicit primitive recursive bound, particularly for later operations that ask for this matching at a variable coefficient exponent. Naively, the endpoints of every path could be close to the unknown zero set. A path on the fundamental domain can also run through a zero on the chosen sheet.

A common base point high in the cusp solves the endpoint problem, provided the test there sees every sheet. Compute the norm in the marked field, a polynomial in the modular invariant. For any nonzero input that polynomial is nonzero. For a whole array one can multiply the norms. Clear by a positive integer large enough that the leading modulus is at least two. The high cusp test for dominant leading term then gives a single point \(iY\) at which the norm has modulus at least one. It has the same value after inversion and translation.

The size of the disk centered at \(iY\) is the key geometry. The lowest endpoint is at height \(1/Y\), so the radius \(Y-1/(2Y)\) contains it with margin. Three larger nested disks of the same form cost only another factor eight on the minimum height. The larger disk bounds \(\log |F|\), the next one bounds the zero count, and a third delivers a lower estimate after removing those zeros. For the normalized disk factors, their boundary moduli are \(R/|\alpha|\). The real part of the residual logarithm is therefore bounded above by \(\log M\). Fourier coefficients give an absolute bound on the smaller disk without requiring a lower estimate for the logarithm on the boundary. This step is the local content of MI 14.3 and uses no Artin pole assertion.

For each move I tried to find a path working by two-dimensional box subdivision. This introduces unnecessary connectivity and finite-separation questions about clusters of zeros. Parallel segments suffice. Offset the middle segment by one of \(0,4\delta,\ldots,4N\delta\), \(N\) the zero bound. Each zero obstructs at most one offset. The two short connectors are safe by the first derivative bound at the endpoints. A coarse enough lower estimate
\[
 M^{-8Y^2}(\delta/(2Y))^N
\]
is positive and computable even if no root separation is supplied. The actual test uses only rational samples of \(F\). The proof can ask for the finite zero list in the analytic theory and conserve the implication that some numerical sample test succeeds. This is stronger than a separate existential search for the lengths of all the polygons.

A Schreier word might have large entries in its partial products. Instead of quadrature near the real axis, pull the integral back piece by piece by the prefixes. Each integrand is then one of the translates of \(f'/mf\) on the original short polygons. The common norm sees it. To meet the original certificate format, one can also replace every transformed arc by short chords in disks of nonvanishing. Bounds for this conversion and for exponential evaluation are in the character fragment. They use crude explicit binomial and factorial inequalities. The distinction between a basis of algebraic classes and a basis of graph characters matters here. Arbitrarily pairing the two lists would preserve their cardinalities while losing the Hecke commutations.

## Two-component reduction at a moving prime

The generic equation for the cyclic correspondence modulo \(p\) splits into \(Y=X^p\) and \(Y^p=X\). This alone does not decide which residue intersections are genuine annuli in the normalization. I looked for a test before using any global actions. Write the correction polynomial \(\Psi-(Y-X^p)(Y^p-X)=pR\). The first-order motion of the long branch is
\[
  G(X)=-\bar R(X,X^p)/(X^{p^2}-X).
\]
If \(X=L(t)\), the normalized derivative of the long branch reduces to \(X^{p-1}+G'=(tL')^{p-1}\). This expression suggested using the Legendre Hasse polynomial directly. One could quote a theta identity to compute it, but that would introduce a new modular-form identity and choices about its arithmetic transfer.

The abscissa row \(u/(1-u)^2\) averaged over translations gives the cyclic quotient identity. With the two-isogeny and the half point of the kernel it gives the exact duplication
\[
 X=4s/(1+s)^2,\qquad L(t^2)=s^2 .
\]
The correct branch of the square root follows from the two constant Fourier rows at \(1/4,1/2\). The binomial recurrence for the polynomial \(H\) of degree \((p-1)/2\) first gives the hypergeometric differential equation. Transform it in the two variables \(s^2\) and \(4s/(1+s)^2\). The resulting polynomials have degrees at most \(p-1\) and common constant one. The recurrence uniquely determines the first \(p\) coefficients. This proves the transformation law in characteristic \(p\) using only those coefficients. The degree cutoff matters because no division by \(p\) is available at the next step. Consequently
\[
 \left(\frac{tL'}{L(1-L)}\right)^{p-1}H(L)^2
\]
is invariant under \(t\mapsto t^2\). Minimal exponent, or induction through each prefix, makes this expression one. Clearing the rational denominators in \(X\) gives the finite identity used in the paper. The double poles show simultaneously that every Hasse root lies in \(\mathbb F_{p^2}\) and that the critical value has order one there.

There was a separate issue at each remaining intersection. The first correction vanishes there, so the critical value might vanish exactly or have order greater than one. A high-order nonzero critical value would be fatal to a count based only on the first correction. I used the unramified projection away from cusps in characteristic zero. Over \(uv=c\) with nonzero \(c\), the derivative \(\Psi_Y\) has no zero on the residue disk. To get a finite inverse up to a scalar, quotient by \((\Psi,\Psi_Y)\). This quotient is finite-dimensional by the resultant. For each root choose a coordinate missing the disk and multiply the corresponding linear factors. Their product vanishes on the finite zero set, so its power bounded by the quotient dimension is zero in the quotient, by triangularization. Clearing denominators and inverting the factors on the entire disk gives the required scalar multiple. This avoids treating pointwise nonvanishing on an open annulus as an effective bound.

In the inverse coordinates \(uX_u-vX_v\), the positive linear term is a unit. All the negative coefficients vanish modulo \(p\), but the coefficient at \(v^p\) has order exactly one, since differentiation multiplies a unit by \(p\). If \(q=v_p(c)>1\), the radius
\[
       v_p(v)=\max_{1\le i\le p}\frac{q-v_p(b_i)}{i+1}
\]
is interior. It ties the two lowest terms of opposite Laurent signs. A leading Laurent polynomial multiplying another to a scalar must be a monomial, impossible here. This proves that every other crossing separates into disks. The test only needs the first \(p\) negative coefficients, with orders capped at \(q\). Ascertain the exact critical value by the algebraic simple-system algorithm before using that cap. The calculation does not assume the desired graph has the required number of edges.

## Full basis at a prime of the level

For the central and ordinary comparison the surviving \(p\)-torsion label requires both abscissa and sign. Counting the distinct reduced points misses the inseparable length. The signed affine algebra has generic dimension \(p(p-1)\), with \(p-1\) geometric points and local multiplicity \(p\) at each. A single disk solves the field problem. At a root \(a\) of the Hasse polynomial the equation for a nonzero \(p\)-torsion parameter \(W\) solves simply for \(X\), with
\[
    X-a=-(c_{p^2}(a)/A'(a))\,W^{p(p-1)}+\cdots .
\]
Ratios with the order-three reference ordinate are intrinsic to the full grid, even if the individual ordinate is not globally defined. Thus \(Z=y_*W\) belongs to the signed algebra and has order one on this disk. The first \(p(p-1)\) powers have distinct orders modulo the base ramification index. This makes the map from the algebra into the Laurent field injective, proving that the whole algebra is a field. It also gives uniqueness of the branch above each such disk. No independent extension of an abstract valuation to that field is needed.

The characteristic-zero determinant must also be identified on the particular formal branch. A label count by itself would leave the possibility of repeated determinants. The graded equation
\[
        c(uv^p-u^pv)-c'Z_0^{\operatorname{ord}\delta}=0
\]
is Eisenstein at \(u\) in the uniformizer symbol. This yields a domain over each finite constant extension. The horizontal coordinate varies on a smooth central disk. If it were constant, the variable torsion point would have to be in a fixed finite set. Thus the generic ordered-basis algebra acts through one of its field factors. The pairing is constant on this factor, and one may evaluate it on an algebraic lift of the Hasse center, taking a new translating point to avoid the pairing denominators if needed. The ordered bases there realize all \(p-1\) possible pairings on the \(p-1\) branches. The correspondence of branches with pairings follows before considering reciprocity or the descent.

For bounded Laurent series I also checked the endpoint minimum issue. Compact subannuli do not by themselves provide a bound at an endpoint. An algebraic multiple \(FG=P(z)\) first bounds both normalizations. After removing interior factors the product has one leading monomial at every interior radius. Its two factors therefore each have one at the middle. The affine order lines of these two terms sum identically to the product line. Any strict improvement at either endpoint would be witnessed by a single coefficient with an integral gap at least one in uniformizer units. Choose a rational radius near that endpoint, depending on this witness, and the gap persists. This contradicts finite Laurent multiplication at that one radius. The proof uses the putative bad coefficient to compute a contradiction. The algorithm never enumerates the endpoint series looking for a minimum.

## Starting the ordinary systems

MI 51.7 uses the lattice generated by the translates of the supplied form. The warning about dividing the content of a vector in an arbitrary sublattice is correct. There is a shorter route because MI 2.4 already computes the *full* integral short-prefix lattice with integral left inverse. Use the nonzero reduction of the given series in that lattice, which is guaranteed by its first coefficient. The bound \(B=\lfloor[\mathrm{SL}_2:\Gamma_0(L)]/6\rfloor\) and the left inverse \(Y\) give a basis
\[
          H_i=\sum_{n\le B}Y_{in}T_n .
\]
Matrices of these operators use only the integral basis rows through \(B^2\). One triangularization and one finite product contradiction give a common characteristic-zero character matching the residue character on the whole basis. Reduce the zero matrix on the original lattice. A triangularizing flag over a splitting field can have denominators at the chosen prime. Reducing that flag would not justify the argument.

After changing the level one needs the *same* prescribed traces, including all primes that have not been tested yet. A polynomial relation among good Hecke columns on candidate levels alone does not give the relation on arbitrary target scalars. Include one source level carrying the actual system. The common depletion and subsequent extraction \(U_d\) recover the polynomial simultaneously. For instance a coefficient supported entirely on primes in the exclusion set disappears under depletion. Extracting its supported part before deletion recovers it as the first coefficient. This is why mere restriction of a relation from the depleted space is insufficient.

The conductor level \(C\) is a suitable residual source. At each tame order-three prime different from three the contribution is two, so lowering its square by one exponent retains that prime in the support. At three I recomputed the inertia filtration from the two cubic representatives. Their nonidentity cubic differences on a uniformizer have orders two and four, respectively. This gives conductor exponents three and five. In the inverted quartic calculation at two the order-four character has conductor four over the unramified base, whereas the twisted lines have conductor three. The last nontrivial filtration subgroup therefore cannot cancel in the reverse twist. Each original line has conductor four. The resulting exponent eight is required in the actual level comparison.

## Companion calculation

At a moving new prime there are two distinct changes. Removing just one copy from \(p^2\) uses the three-power Kummer system, the central graph and the two axis norms. Removing the last copy from \(p\) uses the five-power comparison and the two-component graph. The latter need not have the free pairing of the former. The companion itself must be the equation used in the prescribed five-torsion identification. Recover its own rank test from the canonical form before applying that identification.

The source principle gives a useful simplification. Include the top \(N^*=P^2N(D)\) carrying the exact deleted series of the companion. Every subsequent ordinary kernel on \(J\), even on the finite reduction, now has all good eigenvalues. The full unselected action paired with the curve coordinate has normalized good columns by MI 51.1. Their additive span gives the trace identity for each element of the joint group on this *entire* kernel. Equivalently one could use an extra prime in each conjugacy class to prove the identity, but those primes do not have to be added to the kernel equations. Thus no height chosen from the minors of a stack can depend on an enlargement of that same stack for the verification of the Galois identity.

At the nodal five test it is essential to keep the common-constant residue coordinate after the two component classes have vanished. The action of \(w_5\Phi(F)\) on that remaining character group is \(-5\). It comes from orientation reversal, the inverse support permutation of pullback, and the fifth power on the values. The sign projector therefore preserves the restricted tuple, without an injectivity assertion on the restriction. At three the ordered-pair stabilizer two is a unit and the quintic stabilizer twelve is not. The latter was kept in all annihilator identities. At five both are units, but the signed comparison composite thirty then loses a digit. For the cubic seed there can be another digit of content in the image of a primitive vector. The entry bound includes both. The quintic character has a signed system before passage to the ordered-pair image, so its good equations are transported from the original vector before division, rather than deduced using ordinary Hecke relations on a nonordinary level.

## The single finite tower

For a fixed group ring \(A_t\) a common power \(W!\) always works by cardinality. The natural smaller alternative uses the residue rank. On residue vector spaces take \(u|\mathrm{GL}_u(k)|\), where \(u\) bounds the free ranks. Residual idempotence only controls the radical. Modulo \(\ell\), the remaining differences have nilpotence exponent \(b=1+\sum_i(\ell^{h_i}-1)\). Raising the candidate to \(\ell^{\lceil\log_\ell b\rceil}\) removes that error. Each subsequent \(\ell\)-power gains a coefficient digit until height \(T\). The test file records counterexamples to omitting the last two kinds of powers.

The deck quotient is fixed before increasing the coefficient exponent. It is necessary to keep the actual cyclic relation there. For example \(C_3\) gives \(3X+3X^2+X^3=0\) for \(X=\tau-1\). It vanishes at the requested jet of length one but need not vanish at a higher degree. After projecting the vertex and cusp defects, the free-edge argument identifies augmentation over the fixed group. The powers above intertwine the reductions without any claim that all intermediate images are free.

At a moving prime in the reverse comparison I replaced the valuation of the determinant of \(B=(p+1)^2-t_p^2\) by the largest order of a Smith divisor. Equality of norms on the lower period lattice rules out the two extremal eigenvalues, so \(B\) is nonsingular even before selection. This gives an explicit bound \(2R\operatorname{bits}(p+1)\) on the loss, \(R\) the lower parabolic rank. The maximum Smith order is exact for the scalar containment in the image of \(B\). The old pair can have a larger image than that lower bound. The scalar experiments show why the two notions of loss have to be distinguished.

There are three different scales in the final local tests. The identifying-prime exponent fixes the deck quotient. The local interval and spectral estimates on its untruncated lattice set the coefficient height. The splitting field and evaluation determinants then determine the digit depth for order calculations. In particular the determinant valuation of MI 34.1, or the different exponent used for the sharper estimate below, must belong to the fixed chart extension. Substituting an invariant of a torsion splitting field at the unknown height would create a circular inequality with no bound. All three scales can be chosen in the stated order, with one table at the largest required height, and with separate local hypotheses for the specified marked submodules.

## A smaller orbit test for the wild chart

I first recomputed the ramification of MI 9.1 to check whether its interpolation cost was sharp. With \(E=U(\pi)\), \(F=E(\zeta_9)\), the group over \(F\) is \(C_9^2\times C_3\), with thirteen cyclic cubic quotients and thirty-six cyclic degree-nine quotients. This is a different group from \(\operatorname{Gal}(T/K)\), though the two have the same order. In the degree-nine cases \(x^9=\pi^a2^b(1+3i)^{3c}\), \(M=E(x^3)\), the bicyclic computation gives
\[
  c(F(x)/F)-c(FM/F)=3c(E(x)/M)+6(c(M/E)-10).
\]
If three does not divide \(a\), the contribution is 138. Otherwise by replacing the generator by a unit power one can take \(b=1\) and write \(a=3k\). In \(E((-2)^{1/3})\) put \(1+y=(-2)^{1/3}\) so \(y^3=-3(1+y+y^2)\) and \(v_M(y)=4\). Up to a cube, the final cubic radicand is
\[
  (1+y)(1+y+y^2)^{-k}(1+3i)^c.
\]
It differs from one in order four for \(k=0,2\), and in order eight for \(k=1\). This yields contributions 66 and 42 and the absolute numbers \(4470\) over \(F\), \(3498\) over \(K\). I then found the same exact calculation in teams/16/local-audit-proof.tex, b16:la3498. The new insert only needs a weaker bound. Every cubic over \(W\) has different exponent at most \(3v_W(3)+2\), by the three distinct orders in the derivative of an Eisenstein polynomial. Thus a cubic contribution over \(F\) is at most 22 and a degree-nine contribution at most 138. The resulting bound \(13\cdot22+36\cdot138-243\cdot4=4282\) suffices. This avoids the detailed unit cases in the proof of the improvement.

The full conjugate-basis determinant has order \(425007\) here. Inverting the matrix on arbitrary values costs the different exponent \(3498\). The original MI 9.2 bound 7452 is larger. After the first special tripling, the agreements through seven further triplings reach \(2187\). Full interpolation with the exact different would still require one more step, reaching \(5103\). I tried to interpolate values on all conjugates more efficiently by trace averaging, but a single Lagrange column has leading coefficient \(1/P'(u)\). The loss on arbitrary tuples cannot be improved. Averaging a semilinear error before dividing by a nonunit also gives no satisfactory bound at this precision.

The change that works is to test the specific obstruction to an invariant basis. Let \(S/R\) be totally ramified of degree \(e=p^a\), and suppose its orbit tuples are approximately interpolable through \(r\) digits. The trace sums already give invariant integral columns spanning generically. If an invariant vector first vanishes at some intermediate order \(0<\alpha<e\), divide it by \(u^\alpha\), take a unit coordinate, and normalize that coordinate. Its semilinear orbit must be
\[
                    (u/\gamma u)^\alpha .
\]
This is much more restrictive than an arbitrary tuple of residues. Put \(n=p^{v_p(\alpha)}\le e/p\). A divided difference at just \(n+1\) conjugates has negative order \(-n\) on this function. After replacing each conjugate \(x_i\) by \(y_i=x_i/u\), the remaining unit reduces to \((-1)^n\binom{n+\alpha-1}{n}\), nonzero by the power of \(p\) chosen. In contrast every integral polynomial has integral divided differences, even on very close arguments.

To control the precision sensitivity choose one representative in every coset of a subgroup of order \(p\) inside the last ramification group, then one extra element. Each congruence class of order \(k\) has at most \(|H_k|/p\) other selected members at distance of order at least \(k\). Thus the cost of any divided difference on any subset is at most \(\lfloor c/(p-1)\rfloor\). The obstruction is excluded with that many digits. The invariant-column elimination then divides by base uniformizers only, until the reduction spans. This proves exact descent of the lattice. To compute operations one may return to the full Vandermonde inverse at the end, since the invariant basis proves existence of exact integral solutions. No extra loss for approximate invariance is incurred on such an exact input.

For the chart field there are at most 82 points in the obstruction test and even the coarse bound gives a sufficient precision \(2141<2187\). Thus eight triplings suffice from the weak hypothesis of MI 9.3, without assuming trivial action on the full initial special interval. On the fixed base \(j\) one takes \(t=\lceil8/j\rceil\) and a run of \(t+1\) layers. In particular when \(j=8\) this requires a pair. The direct and dual tests still require the special leaf identity, saturation of the top layer and the intersection argument. A rank-one cyclic example shows that an arbitrary further reduction of the partial interpolation threshold would fail. I have no optimality assertion for eight triplings on the actual chart field.
