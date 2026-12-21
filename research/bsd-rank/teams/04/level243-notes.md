# Conductor exponent five at three

## Local arithmetic

For a normalized equation \(y^2=x^3+Ax+3g\) with \(v_3(A)\ge3,\ 3\nmid g\), take \(\delta^3=3g,\ \pi^4=3,\ \theta=\delta/\pi\). Thus \(\theta^{12}=3g^4\). Write \(\nu(\theta)=1\), and allow finite unramified changes of constants. The coefficient Frobenius \(\phi\) fixes \(\pi,\delta\). Use \(\tau\pi=i\pi,\ \tau\delta=\delta,\ \sigma\pi=\pi,\ \sigma\delta=\zeta\delta\) with \(\zeta=(-1+i\pi^2)/2\).

Two cubic fields enter. The field for good reduction uses \(\delta\). The unipotent field of \(V=E[3]\) uses \(\beta=(-\Delta)^2/3^9\). Indeed \(\beta\equiv3\cdot4g^4\bmod27\), so \(\beta/\delta^3\) represents the unit class 4. The distinction matters. Killing the unipotent action in the field for good reduction would invalidate the last fixed-line argument. In the residual cubic take \((1+x)^3=4\), approximate \(x\) by \(z\theta^4\) and divide the error by \(\theta^5\). Its order is \(1/3\), with conjugate difference of order 1. The jump is \(2/3\). The ramified additive character instead uses \((1+x)^3=\zeta\), an approximation to orders 2 and 4, and the reciprocal of the error times \(\theta^5\). Its jump is \(4/3\). Both computations use the first uncancelled term \(-3x\).

Take the root \(\alpha\) close to \(-\delta\), of error order at least 20. Center there and scale by \(\theta^5\). The cubic reduces to \(Y^2=X^3+X\). With \(T=-X/Y\), \(\tau T=-iT\), and \(\sigma\) translates \(X\) by \(b=-i\bar g\) on the reduction. Subtract the translate by \(-b\) from that by \(b\). The parameter of the difference is \(-bT^3\). Thus on the entire special group, using transport of coordinates,
\[
 \tau^2=[-1],\qquad 1+\sigma+\sigma^2=0,\qquad
 \sigma-\sigma^{-1}=[\bar g]\tau\mathfrak f,\qquad
 \mathfrak f(z)=(\phi^{-1}z)^3.
\]
This forces \(\sigma=1\) on the tangent space. On a whole special order triviality of \(\sigma\) is equivalent to vanishing of the cubes of all augmentation functions. The same condition on the dual rules out a nonzero symmetric additive carry even when every coordinate cube on the original group vanishes.

The motivation for retaining the Frobenius equation on both orders comes from [Breuil, Conrad, Diamond and Taylor, On the modularity of elliptic curves over Q, Wild 3-adic exercises](https://math.stanford.edu/~conrad/papers/tswfinal.pdf), introduction pp. 3–4, §§4.6–4.7 and §9.6, especially Theorems 4.6.1, 4.7.5 and Corollary 4.6.4. The finite-order argument here derives the needed claims from coordinates and elementary divisors. It makes no arithmetic transfer assumption about those theorems.

## Why the two-line classification needs a longer tower

The line orders on the residual kernel and quotient have minima \(m,n\in\{1,3,5\}\). At minimum \(r\) use the actual formal law
\[
 F_r(T,U)=(T+U)/(1+cTU),\qquad c=-3/\theta^{2r}.
\]
It restricts to the desired group on \(0,\pm\theta^r\). In a kernel torsor over a line with parameter \(Y\) of minimum \(l\), choose an odd tame eigenparameter \(t\). Write \(s=\nu(t(\widehat Q))\) for a lift of the quotient generator. The addition error on the quotient can involve only \(Y^2Y'\) and \(YY'^2\). Tripling gives \(\nu([3]_rt(\widehat Q))\ge3l\) and the normalized cubic relation gives \(3s\ge l\) when \(s<r\). A finite table to order 48 suffices, even after division by \(c\) and tame averaging. The cubic relation in the text is only asserted modulo \(\theta^{30}\).

For the representation \(V\), the actual lift of \(\sigma\) fixing the residual radical gives a difference of order \(m\). It follows that \(m\ge n\), with nonzero special shear at equality. Equal minima five give zero cubes, contradicting that shear. Duality excludes equal minima one. The curve has equal minima three by the Newton polygon and its one-generator special algebra. Three additional pairs remain possible by these inequalities. Claiming uniqueness for arbitrary orders on \(V\) at this stage would leave a gap.

For fixed pairs prove full faithfulness by first testing every generic splitting between two lines. For a split section with \(s<l\) the possible triples \((r,l,s)\) and their exclusions are

| Triple | Exclusion |
| --- | --- |
| \((5,5,1)\) | \(12-2r+3s<3l\) |
| \((3,5,1)\) | \(3s<l\) |
| \((3,3,1)\) | nonzero coordinate cube despite trivial \(\sigma\) |
| \((1,5,3)\) | nonzero dual cube despite trivial \(\sigma\) |

The second case appeared on enumerating the weights in both orientations of the two characters. It is easy to miss when only the filtration in the order of the original curve is considered. Inductively split longer generic sections by removing a kernel line, or by splitting over the first quotient line and passing to its quotient. Apply this to a graph in a product to extend any generic map. A generic simple subgroup is then a section at the first filtration step containing it, which proves exactness for stable subquotients. In unequal pairs the special \(\sigma\) on \(V\) is trivial, so either sign is permissible on its dual.

To deal with arbitrary residue fields, first close each character line with its coefficient action. All nonzero points have the same minimum. Divide coordinates by the corresponding power of \(\theta\) on the points and reduce. The rows are linear over the prime field and stable as a row space under cubing. Uniqueness of reduced echelon form descends that row space to the prime field. No nonzero point lies in the common kernel, so the row rank equals the prime-field dimension. The pulled-back coordinates generate the tensor product of the simple orders by reduction and nilpotence.

For \(m>n\) a lower-left extension has either an impossible \(2/3\) jump or a nonzero \(\sigma\)-difference of order \(n\) forced to have strictly higher order. A ramified diagonal perturbation would give a minimum-five self-extension on the kernel or on the dual quotient, contradicting the \(4/3\) jump and the tripling bound. An unramified perturbation would make the Kummer argument an unramified cubic norm, impossible by valuation. Thus top-digit differences over \(k[z]/z^d\) can be triangularized with unchanged diagonals. A reference triangular lift having an order is needed here. Reuse the scalar entries of the extension matrix at length \(d-1\), with zero next digit, by products, pullbacks and pushouts. Then take the difference as a subquotient of the two ordered modules.

Each such triangular block in characteristic three has trivial special \(\sigma\). Two consecutive blocks with the same unequal pair would imply \(0=(\sigma-1)^2=-[3]\sigma\). Yet multiplication by three identifies the blocks generically and therefore integrally by full faithfulness. On successive uniformizer layers the two minima only decrease and each has at most one change. At precision \(D\ge3e\max(h,2)\) there is an interval long enough to retain \(3^h\) and to exclude the unequal cases. This conclusion concerns a subquotient of the long tower, so it does not assume an initial module admits a unique model at all precisions.

## Equal pair and the missing cubic coefficient

Restricting the torsor too soon to the quotient line gives only the order bound nine on the addition error. That falls short of the fifteen needed for Hensel correction. Keep the entire quotient \(V\) and compute
\[
 f(Y)=[3]t=k_1Y+k_3Y^3+k_5Y^5+k_7Y^7.
\]
The relation \(Y^9\in\theta^6 C\) and oddness give \(\nu(k_1)\ge12\). Modulo \(\theta^6\) the tripling series is a unit times the ninth power, so \(f\) is a homomorphism. Differentiation gives \(\nu(k_5),\nu(k_7)\ge6\). The tame weight allows order two for \(k_3\).

Write \(\Phi(T)=\zeta^5 T+BT^3+\cdots\) for \(\sigma\) on the curve and \(\sigma t=\Phi(t+_F l(Y))\) on the torsor. The linear coefficient of \(l\) vanishes on reduction because both \(t,Y\) survive on the tangent space. Consequently \([3]l\in\theta^9 C\). Transport the expression for \(f\) and compare the \(Y^3\) coefficient modulo \(\theta^9\), including the contribution of \(B^3Y^9\). For \(L=-8a_2\) and \(D\) the ninth coefficient of tripling, this yields
\[
 (\sigma k_3)(1-B^3L/D)\equiv\zeta^5 k_3\pmod{\theta^9}.
\]
Write \(h_0=\zeta-1\). At order two the left side divided by \(k_3\) is \(1+3h_0\) modulo \(\theta^7\), whereas the right side is \(1+5h_0\). Hence \(\nu(k_3)\ge6\). On the minimum-three line this gives order fifteen for \(f\). Correct by \(aY\) via a separable cubic residue equation followed by linear corrections, and retract to the nearest torsion parameters. The inertia over \(K\) fixes a lift of the residual line, so normality gives the upper triangular condition. The two-dimensional Kummer class space loses the original class by a diagonal basis change, leaving at most one parameter.

## Two different precision losses

The auxiliary prime list is chosen for the final jet precision \(h\), after bounding the ranks without the extra levels. The following two increases use that very same list.

1. Simultaneously diagonalize the normalized good and deck operators over a number field on the full integral parabolic lattice. The common projector denominator is \(3^b\), computed at these actual levels. Put \(d=h+b,\ B=3\max(d,2),\ J=d+B\). A projector active modulo \(3^d\) has an image with some coordinate of order below \(d\). Every relation on the full selected module at precision \(J\) then evaluates to zero modulo \(3^B\) on that tuple. Recover the two-dimensional representation over this scalar quotient by matrix units. After applying the equal-pair theorem, the integral projectors sum to \(3^b\), yielding the desired subquotient at \(h\). Diagonalizing the auxiliary extractions or dividing directly on a lattice would be unjustified.
2. For the special identity at \(J\), the charts may require a further ramified field \(T/K\). For a layer of order \(n\), the generic evaluation determinant has order between zero and \(n v_T(n)\). The upper bound uses the dual order and character orthogonality. Thus at most this many arrows between successive isomorphic generic layers fail to be integral isomorphisms. Put \(d_T=v_T\det(\gamma u_j)\) for an integral basis of \(T/K\). A run of \(d_T+2\) layers suffices. Use the last layer to make the image of multiplication land on the new leaves, where special inertia acts trivially. To descend the remaining run, iterated tripling gains one uniformizer digit on conjugate tuples. After \(d_T\) steps they belong to the image of \(S\otimes_R A\) in the product over \(\gamma\), by the adjugate. On a saturated tripling image the coefficients of these expansions are invariant by uniqueness, yielding an invariant basis. Directly averaging over wild inertia would have denominators at three.

For the inverted quartic case at two, the degree-nine change of variable turns the last deck norm into translation by three. It kills all coefficients indexed by multiples of three. At the outside cusp \(u=w/3\) has order \(a/2\) on the first residue extension, and the next normalized radicand reduces to \(\bar u^4\), a noncube. This gives uniqueness of the next Fourier valuation and preserves the integral lattice under the allowed congruence subgroup. Completing primitive binary columns modulo 27 permits the word for \(y\) to be evaluated there. The enlarged independent level used for deleting exceptional primes can include the separator prime. The congruence on that separator uses only the original labels.

The sign in the leaf identity forces \(\nu=-\bar g\) on the normalized Fricke involution after all twists. The two cyclic filtrations in the character argument give both signs while retaining the old finite projections. All signed transfer pairings at the remaining primes are tested in the original ambient module before restriction. This avoids assuming either a perfect pairing on the new norm kernel or a unit denominator on a rational isotypic projector.
