# Angular extraction, review of 17 December 2026

This is the proof record for [the sparse multiplicity theorem](../modules/angular.tex) and both of its interpolation corollaries. The theorem is independent of any unproved obstruction for abc. Its group is the product of Witt units with at most one additional scalar torus. It works with genuine polynomial coefficients, including when the coefficient field is finite.

## Reviewed versions

| Artifact | SHA-256 |
|---|---|
| [First proof](../drafts/angular-01.tex) | `2a94c32b3ce676749c052722a796e91d3f70d641beacc3c8baa2f201d08e7002` |
| [Second proof](../drafts/angular-02.tex) | `3d61bb9edcdfba97eb6856d49d2aad1489a2d36e6a0bca0b4d67f8d5ca86c1d7` |
| [Checked proof](../modules/angular.tex) | `ffc498c5d21ca5d548dbd2a3844825e42d7beae9235153b97fb64994112cc4fd` |
| [Typesetting wrapper](angular.tex) | `de1fa5b2931a4ba321fd8fa277857c112084430486cd7f66c165fa26801ff3a4` |

The change to draft 02 uses \(\chi_I\) as the characteristic vector of an exterior set. The final change spells out the point in the order estimate, corrects emphasis, and adds the positive-slot corollary. A local run of `tectonic -C --keep-logs angular.tex` from this directory with an existing cache produced an eight-page document with no unresolved labels or overfull boxes. Typesetting has no role in certifying the theorem.

## T3-A01. Quantifiers

The estimates are uniform in integral \(s,D,M,N,d,p,u\) in the displayed ranges of the theorem. In particular \(P=p^{s-1}\) changes with \(p\), \(M\) and \(D\) may both change with it, and the bounds for \(N\) involve \(p\) only through \(D/M\). With \(D/P,M/P\) and \(d\) fixed, \(N\) can be selected before taking \(p\equiv1\bmod N\) arbitrarily large. A claim that such primes are available is separate from the theorem. Only the supplied prime and the stated congruence are used.

The order is additive Witt increment order. For multiplication by a constant unit \(g\), each slot of \(g\Xi\) is weighted homogeneous in \(\Xi\), and the same holds for \(g^{-1}\Xi\). Thus the equivalent multiplicative test is \(Z=g(1+\Xi)\). It would be incorrect to use ordinary componentwise increments for this equivalence. After two multiplicative tests, the new additive increment is \(\Xi+\Xi'+\Xi\Xi'\), with slot \(j\) of order at least \(p^j\) in the joint increment. This is the specific estimate needed for the coefficient operators and for product closure (A).

## T3-A02. Finite algebra

The normalization argument uses a unique highest power in a relation after the triangular high-power change, so also works when the quotient has nilpotents. The finite module multiplication matrices are used after localization over the base polynomial subring. Powers of coordinates of inseparable points are taken before choosing the separating element. A denominator clearing for the finite generic equations suffices for all relations at later specializations. In detail, after raising a relation to the common \(p^b\)-th power, all variables can be eliminated by polynomial representatives in the separating element, and division by its monic minimal polynomial has zero remainder. This works over the ring with just those finitely many denominators inverted. The exceptional set loses a base dimension. This gives an arithmetic induction on the number of independent parameters. One can work in fields given by finite towers of root adjunctions over rational function fields. The tuple equality tests, dependence on constant coefficients, and arithmetic predicates for relations require no set of all ideals as an object.

The product argument needs the product of *irreducible* closures, including the product with itself. If a nonzero element of the tensor product is written with independent second factors, some first coefficient is a nonzero function. For two such elements one common specialization avoids a nonzero coefficient in each, by avoiding the zero of their product. Both specializations are nonzero in a domain. Thus their product is nonzero. Successive product closures starting with a positive-dimensional irreducible closure through 1 have strictly increasing dimension until equality. Once equality holds the set is closed under multiplication. The proof only uses powers and translations of characters, so no theorem classifying linear algebraic groups is required.

## T3-A03. Isolated lengths

The local length calculation uses the elementary lower bound
\[
  \#\{a:\sum_{j<l}p^ja_j<m\}
   \ \ge\ \binom{m+l-1}l/\prod_{j<l}p^j
   \ \ge\ m^l/(l!\prod_{j<l}p^j).
\]
Divide each ordinary exponent by its own weight, with at most \(\prod_j p^j\) preimages, to verify the first inequality. Fixing \(Y\) at the point gives a further quotient, which is why the length bound has this direction even without any derivative in \(Y\).

The isolated-point lemma uses arbitrary linear combinations over an infinite algebraic closure, avoiding finitely many proper subspaces. For a point at the origin the ideal after localization contains powers of all variables. In the exactness argument on the powers, an exterior basis vector with exterior set \(I\) at fixed multidegree \(u\) is present precisely when \(u_i\ge m\) for every \(i\in I\). The Koszul contraction changes the power of a monomial by exactly \(m\) in a used variable. The concatenated argument first removes the largest exterior degree in the original \(n\) generators. A cycle of degree \(>n\) has positive exterior degree in the powers there. After adjoining \(n\) zero generators, wedging with all of them exhibits every positive homology class of the original generators in degree \(>n\), with a splitting by projection. This proves the syzygy assertion used to cancel the deformation parameter. Finite truncation suffices because a proposed scalar dependence has a finite least \(t\)-order. The syzygy construction uses at most \(n+1\) sweeps in exterior degree at each cancellation and finitely many shifts of monomial powers in each sweep. One can increase the input \(X\)-precision by \(2mn(n+1)\) per cancellation plus the final power needed to annihilate the maximal ideal in the quotient.

After the power substitution the total degree is at most \(2Dd\). The free-extension factor is \(D d^l\prod_{j<l}p^j\), with multiplicities even for zero coordinates or inseparable powers. Consequently (B) gives \(2^{l+1} l! d(D/m)^l\), rather than an extra power of \(p\). The case without \(Y\) gives \(l!(D/m)^l\). This checks the two different exponents in the count.

## T3-A04. Multiplicative alternatives

If \(F\) has order at least \(R\) on the finite subgroup, \(\partial_\alpha F\) vanishes on \(V_r\) for \(\mathrm{wt}(\alpha)\le R-r\). The weaker conclusion of order at least \(R-r\) suffices. Translating a defining polynomial of \(V_{2r}\) by a point of \(V_r\) therefore gives a defining polynomial for \(V_r\), since the whole subgroup orbit of the point is in \(V_r\). This proves \(V_r V_r\subseteq V_{2r}\). In the nonconstant base case, all unipotent components die under \(p^l\)-th powers. The base torus character relation lattice is saturated by irreducibility and the presence of 1. In the constant base case, for \(w\in I_j\) with \(j\ge1\), \(p\ge3\), the next possible slot in \((1+w)^p-1\) comes from \(pw\). Terms with \(2\le i<p\) go into \(I_{1+2j}\subseteq I_{j+2}\) and \(w^p\in I_{pj}\subseteq I_{j+2}\). Thus repeated powering reaches a nonconstant last slot. Setting the last increment to zero and taking the arbitrary last center \(v=-C(\Xi)\) explicitly removes the Witt carry before reducing the length. The substitution never decreases increment order on the retained coefficients. Ordinary substitution \(v=0\) would fail to remove that carry.

Every passage to a new product closure uses at most \(b_0=2^{s+1}\lfloor M/A_s\rfloor\) order. After length reductions and the extra cyclic-subgroup argument there are at most \(s+1\) such losses. The choices give \((s+2)b_0\le M/2\), and the remaining order is at least \(sP\). In particular the initial and subsequent isolated tests always have the required order at least \(m\).

## T3-A05. The slope and the short list

With \(a>0,b\ne0\), equality of Laurent degrees and the residue classes force \(a(w-u)=-bj\) and \(w-u\equiv j\bmod N\). A term in the same \(j=0\) part could cancel only at the identical monomial. The nonzero canceling term has \(1\le j\le d\), hence \(a\le d\). On \(Y=1\) the orbit size is the prime-to-\(p\) part \(b'\) of \(|b|\) by coprimality. The one-variable bound gives \(b'\le R_s\). The congruence \(p\equiv1\bmod N\) now makes \((a+\operatorname{sgn}(b)b')j\) a multiple of \(N\). Its absolute value is less than \(N\) by the chosen inequality. This yields \(a=b'=1\) and \(w-u=p^r j\). The endpoint condition is used exactly in \(p^r j<P\). At \(s=1\) this is impossible at once. At larger length only \(r<s-1\) is left.

In the short-list argument \(B_l^p\) is the image of the Frobenius on the truncated ring and is a copy of the shorter ring with variables replaced by their \(p\)-th powers. The low-digit basis in the ambient ring has \(p^{l-1}\) elements. The prospective independent family has \(|E|(K+1)p^{l-2}\le p^{l-1}\). Modulo the maximal ideal of the shorter ring, replacing the positive increment variables below the last by translated slots is triangular with zero constant at the origin. After setting those slots zero, every remaining lower positive increment has zero constant in the base variable. Differentiating the ghost equation over the integers before reduction and integrating only through degree \(p-1\) yields \(-\log(1+x)\). The sign and the truncation are both essential. The ordinary derivative evaluation minor in (C) has order \(|E|(K+1)\le p\), so all factorials needed end at \(p-1\). Selecting zero low positive digits and zero last exponent retains the desired coefficient. After \(r+1\) selections the remaining polynomial is homogeneous of one weight. It has zero value at \([1]\) and hence zero pure coefficient. Dropped highest variables can be restored as unused slots in the short-list test since the order in the surviving coordinates is unchanged.

## T3-A06. Interpolation and the boundary obstruction

On a monomial of weight \(w\) the grid factor is \(t^{u-w}\). The forbidden exponents \(N-d,\ldots,N-1\) correspond to \(w-u=1,\ldots,d\bmod N\) with this sign. At exponent zero the chosen functional agrees on the entire \(w\equiv u\) space with extraction of the desired coefficient. The positive-slot corollary uses the exact disjoint-support identity \([z]+(0,V_1,\ldots,V_{s-1})=(z,V_1,\ldots,V_{s-1})\). Its bound on \(N\) covers the loss from \(M-b\ge M/2\). The \(P\) choices of \(u\) supply distinct integers for the pure exponents once \(\beta\) is fixed. Distinct \(\beta\)'s supply different positive coordinates. This gives the full claimed family without assuming that the interpolating functional is unique.

The endpoint requirement cannot be dropped uniformly. For \(h=\lceil M/P\rceil\), \(d\ge h\) and \(u+hP\le D\), take
\[
                     F= Z_0^u(1-Z_0^P)^h .
\]
It has the requisite residue classes when \(p\equiv1\bmod N\), order at least \(M\) at \([1]\), and pure coefficient \(1\). More directly any interpolating functional annihilates \((1-tT_0^P)^h T_0^u\) on the grid. Multiplying its polynomial by these \(t\)-factors, the result has degree \(<N\) and hence vanishes at zero. This prevents extraction of the indicated lower coefficient. There is no implication yet that a prescribed joint decoder on a larger physical packet satisfies the weight cutoff of the positive-slot corollary.

