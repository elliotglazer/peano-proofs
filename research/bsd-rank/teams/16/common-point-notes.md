# Research notes on the common point comparison

These notes accompany Saturated restrictions (`teams/16/common-point-heights.tex`), Common elliptic references (`teams/16/common-point-proof.tex`) and The repeated tangent (`teams/16/common-point-transfer.tex`). The arithmetic examples are in `teams/16/common-point-checks.py`.

## Which overlap matters

The preceding b16:mixrank test handled centered cubic triples whose ordinary monomial frames were already identified. It needed very small weighted disagreement of their point lines. A separate minimization for each positive probe produces a center parallel to that probe. Even in the equality case of the expected rank bound those individual minimizers will generally have different centers. For the signed calculation the sum of the linear readings after averaging is sufficient. Use the actual rational point \(T=[k]\sum_i P_i\), with the common denominator understood. Its energy in units \(k^2\) is \(H_*=\sum_{ij}G_{ij}\), within \(1/64\) of \(r\). This supplies a single common center for all the positive probes. The individual mean coefficient errors are bounded by the Gram off-diagonal row sum, the mass error and the net error. There is no individual-orientation claim.

The remaining budget is \(m\), with \(w\nu-\Xi=m\) to small error. The positive system's unshifted cost is \(H_*\). Calling this the desired cheap reference already uses the result sought. I looked instead for a way to infer its energy from an arbitrary reference. There are two levels of comparison. One can recover a geometric group sum from a small joint kernel measurement if the reference is a genuine elliptic restriction. More generally one can use a comparison on the original section or on the actual critical target for an arbitrary rational subspace mixing the copies. The second comparison requires more overlap.

## Why the local test is a tangent

In the centered triple the constant column of the chord pencil in b16:mixchord is the gradient of the homogeneous cubic at the point. Its reduction at a smooth prime is primitive. The second quotient therefore cuts out precisely the tangent line in the three-dimensional section space modulo a power dividing the denominator. The point quotient also kills that line. Thus the actual kernel remembers one line in the original coordinates, with no Smith-basis choice. Its log height is \(6\widehat h(T)+O_E(1)\), by its divisor \(2[T]+[-2T]\).

For two primitive columns the intersection length modulo \(p^e\) is the minimum of \(e\) and the valuations of their two-row minors. If the columns are distinct, one nonzero minor pays the sum over all distinct primes. The same argument for a whole list chooses one unequal pair per position. It charges the combined local deficit just once. If the centers do not depend on the position, even a single joint reading greater than the height bound suffices.

A tempting alternative used only the valuations of the elementary divisors. The points \((3,\pm5)\) on \(y^2=x^3-2\) at 7 give identical elementary divisors through any prescribed denominator depth, with independent tangent reductions. Their joint kernel is zero. The same obstruction persists after increasing the jet multiplicity and making the excess global width arbitrarily small.

## A whole divisor has a cheap observable

For a packet \(D\) of degree \(d<n\) the logarithmic covolume of its saturated kernel in the \(n\) monomials is
\[
  (n-d)\sum_{P\in D}\widehat h(P)
       +\widehat h\Big(\sum_{P\in D}P\Big)+O_{E,n}(1).
\]
A lower bound from ordinary evaluation rows would miss the pairwise cancellation. The working proof instead uses the zeros of an integral kernel section. Its norm polynomial gives the sum of the half-abscissa heights to bounded error. With \(q=n-d\) remaining zeros their sum is prescribed, so their total height is at least the height of that sum divided by \(q\). A maximal minor and a finite cube supply a short nonzero section in every kernel sublattice. This proves the lower bound without an asymptotic lattice theorem.

For the upper bound a basis obtained by adjoining fixed fillers and one compensating point would pay the sum height \(q\) times. Divide the negative group sum by \(q\) just once over a finite extension, then add \(q\) bounded-height offsets of sum zero in each basis member. The cross terms cancel exactly. Choosing all but one of the offsets from the same list, compensating on the omitted entry, gives independent sections. The exterior product descends projectively.

On the enlarged diagonal the cokernel length at a good prime is exactly the sum of collision orders between different packets. The clean way to compute the saturation is to replace a cluster of nodes with one monic product in an integral parameter. Ordinary Taylor coefficients work through arbitrary multiplicity, including multiplicities at least the residue characteristic. Distinct residue classes and the order test for monomial sections imply surjectivity when the section allowance is strictly larger than the total number of conditions. Cutting the monic product into packet factors then costs precisely the pair resultants.

At the critical allowance there is an extra term. Delete one occurrence \(P\), use the primitive section with the other zeros and remaining zero \(R\), and divide its local series by the earlier factors. The last coefficient in the combined jet lattice has valuation the contact of \(P\) and \(R\). Their difference is the sum of the original points. This term can be large even with zero pair collisions. On \(y^2=x^3-2\) take \(P,-P,[19^a][3]P\) with \(P=(3,5)\). The three reductions are distinct and the extra index is \(1+a\) at 19.

Subtracting the enlarged observation from the critical target degree now leaves at least the height of the total group sum, up to a bounded error. This inequality is in the useful direction. The original concern about having only a lower bound on the observed length disappears if that lower bound is certified on the enlarged evaluation. The enlarged index itself is bounded above by the cross heights. One cannot silently move a lower observation from a critical to an enlarged diagonal.

## Recovery without selecting a center

For an arbitrary degree-\(N\) reference \(D\), the special section with divisor \((N-1)[T]+[-(N-1)T]\) is a single test. If it vanishes modulo \(p^u\) on every packet then every occurrence is close to one of those two zeros at depth at least \(u/N\). Consequently the group sum is congruent to an integer multiple of \([N]T\) at that depth, with multiplier in \(\{1,0,-1,\ldots,1-N\}\). A fixed finite sum of denominator heights pays all the congruences unless one of these identities is global. Full generic rank excludes multiplier zero.

For one point and one pair, also test the rational third zero of the pair's kernel line. The group sum is the difference of the first point and that zero. Only \(0,\pm1\) occur and the total price is at most \(9\widehat h(S(D))+6\widehat h([3]T)+9c_E\) in the unequal case. Thus a normalized joint reading greater than \(16(r+1)\) suffices for a constant energy reference. The ambient signed observation can be made much larger. The bound \(\sup g\le\sqrt\eta\) forces most pairs of mass points to be far apart. The product of the exponential moments is the integral of a hyperbolic cosine of their separation.

## Repetitions and the terminal test

For \(s\) copies as multiplicities, the packets are \(s[S]\) and \(s[S+R]+s[S-R]\). The cross index at \(p\) is \(s^2 e_p\), where \(e_p=\operatorname{ord}_p M\). In the quotient modulo \(t^s\) the inverse of the other monic factor has coefficient of degree \(j<s\) of valuation at least \(-(2s+j)e_p/2\). A depth \(\lceil(3s-1)e_p/2\rceil\) is enough, so duration after normalization remains bounded as \(s\) grows.

The important bound on a stacked map uses only the two second packets. If the centers differ by contact \(d<e_p/2\), all cross contacts between these packets have order \(d\). The combined jet lattice now has \(4s\) conditions on \(3s\) monomials. The evaluation to it is a split injection by the residue zero count. The next square map loses \(4s^2d\) by the two-factor calculation. At \(d\ge e_p/2\) the kernel of one second-packet projection gives the same upper bound. The height cost in degree units stays bounded. This works even when the aggregate separate losses are arbitrarily large.

At the upper split every subspace of the vanishing kernel has the negative degree estimate obtained from the short-section proof. Outside the kernel use nonpositive subdegrees and charge one directed rank for a possible full kernel plus one extra direction. For one excess monomial the pressure strike and directed coefficient are \(2\nu\). This proves the numerical endpoint of b27pt:budget in this example. It supplies no information about which other center gives the same local kernel.

## Matching actual arbitrary cuts

A larger improvement came from allowing every rational reference \(K\) on \(n\) triples. Let \(L=v\otimes\mathbb Q^n\) for the primitive tangent and \(h=\log\|v\|\). Every subspace of \(L\) pays at least \(h\) per rank. The two equations cutting out \(v\) can be chosen of log norm \(b=3\widehat h(T)+O_E(1)\), half the tangent cost. One equation is the primitive point row, the second is obtained by reducing a lattice basis against it.

Write \(u=\dim(K\cap L)\), \(d=\dim K\), and \(J_0\) for the weighted intersection of the reductions over total duration \(\mathcal B\). The rebate keeping the sum and intersection heights gives
\[
  0\le J_0-u\mathcal B\le H(K)-uh+(d-u)b .
\]
For the actual target slot the same estimate holds with \(b\) replaced by the maximal line degree of the quotient by the saturated tangent image. The quotient consists of point lines at \(T\) and \(-2T\). This follows since the tangent and the pair chord both contain \(-2T\). The upper bound cancels the large critical loss by monotonicity on the generic intersection and using the degree of only the target quotient.

At rank at most \(n\), a directed miss fraction \(\theta\) therefore costs at least \(nh(1-3\theta/2)\) to leading order, with an explicit finite-pool correction on the target. A construction realizes the coefficient \(3/2\). Of every three sacrificed tangent copies, put one whole triple back and leave the other two empty. The rank stays \(n\) while only two copies miss the tangent. Thus at budget \(m\) the leading least missed fraction is \(2(1-m/H_*)_+/3\). This handles arbitrary mixing of copies and gives a precise obstruction when \(m\le r-1\).

There is also an exact unconstrained minimum. Add a small price times the summed symmetric difference from the local tangent. The intersection estimate implies a lower bound \(nh\), attained by \(L\), and the excess controls generic rank distance. For scores in the interval \([0,1]\) the squared score distance has different marginal weights. Integrating the negative triangles near the two ends costs at most \(n(h^2+2c^2)/(4\alpha\mathcal B)\). With \(\alpha\mathcal B=1024k^2(r+1)^2\) this is less than \(1/50\) in the signed units. The resulting criterion at time \(1/(2048(r+1)^2)\) allows a high comparison flag close to the actual indicator.

## What still fails on the measured bars

The measured critical kernel in the source is exactly the repeated tangent, but the image of that line is zero on these bars. Its saturated generic image has full line length. In fact even the entire source with increased pole allowance intersects that saturated line only through depth \(\min(e_p,\operatorname{ord}_p Z_{[3]T})\). In the affine chart the old image is a graph over the second quotient. The defining row restricted to the saturated line is measured by the minors of the point rows of \(T,-2T\). The monic-product length computation shows the graph image persists at all larger allowances in common jet coordinates.

An enlargement of the source lattice with the same rational span must pay at least the missing length in log index to fill this line. At a strictly larger allowance the exact price can be attained by pulling the missing subgroup back through a complement to the generic kernel. This operation has a large degree cost. The separate period construction on additional stations has stronger hypotheses than this enlargement.

There remain two precise options. One can supply common receiver incidence on a stack in the sense of b16:cpstack, where the additional defect is the image of the difference of the two lifts modulo the sum of their vertical fibers. Alternatively one can supply the ordinary upper witness in b16:ctshort against a sufficiently close pool flag. The low amount \(m\) is still missing on that common comparison. The signed scalar construction, separate gains and terminal pressure do not imply it.
