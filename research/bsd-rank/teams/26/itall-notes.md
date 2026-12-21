# Research notes on the determinant synthesis

## A test for the spectral denominator

The word “augmented” can refer to adjoining the auxiliary primes to a level or to imposing every diamond generator equal to one. The latter interpretation loses control of the denominators on the full module. Let \(n=3^h\) and let T rotate \(n\) independent vectors. A splitting polynomial family satisfying
\[
\sum_\lambda p_\lambda=3^b,\qquad (T-\lambda)p_\lambda=0
\]
acts on each characteristic-zero eigenspace by the indicated scalar at its own character and zero elsewhere. Thus \(p_1\) has every entry \(3^b/n\). It needs \(b\ge h\) even after ramified coefficient extension, in units normalized by \(v(3)=1\). On the quotient by \(T-1\) the spectral equations are trivial with \(b=0\). The discrepancy grows with the deck order. This example suggested tracing the precise inputs to b04:istfinput and b05:ijden rather than relying on the informal level terminology.

The remedy does not enlarge the identifying primes. First fix h by the lower counts using the base rank bound m. With Q known, the full ordinary integral matrices have explicit, possibly much larger, ranks. The normalized operators commute with the fixed deck actions. Ordinary diagonalization and the discriminant of a separating linear combination give b on the full lattice. For \(d=h+b\), \(J=d+3\max(d,2)\), an active component contains a vector \(p_i x\) with some coordinate of order below d. Agreement on that vector through J forces the scalar specialization through \(J-d\), prior to computing any ramified line quotients. The sum of the images through d recovers the desired length h by multiplication by \(3^b\). This is the reason cancellation takes place on the free ordinary modules.

A second use of b is the signed transfer calculation. Here the kernel need not commute with arbitrary reduction. First retain \(v_3(p+1)\) extra digits and a further elementary divisor allowance to obtain vectors in the reduction of the integral kernel. To use the pairing matrix \(P_H\) write \(a=v_3(24\det P_H)\). On the kernel the central difference Z has square divisible at order \(J-a\). On each line its scalar has valuation at least \((J-a)/2\). Summing the polynomial projectors and canceling \(3^b\) shows that \(2(h+v_3(p+1)+b)+a\) digits suffice. This bound accounts for the two separate divisions even if \(p\equiv-1\bmod3\).

## A direct check on the row with negative invariant valuation

Put \(A=3a,\ B=b\), with both a and b units, \(d=v_3(\Delta)\ge6\). Then \(4a^3+b^2\equiv0\bmod27\). Take \(s\equiv-b\bmod3,\ s^2\equiv-a\bmod9\). Raising the latter congruence to the third power increases the accuracy by one digit. This gives \(b^2-4s^6\equiv0\bmod27\). The factor \(b+2s^3\) is a unit, so \(b-2s^3\equiv0\bmod27\) and \(f(s)\equiv0\bmod27\). The twist by minus three and the change \(x=9X-3s,\ y=27Y\) give the integral equation in b26v:rows, with unit \(c_4\) and discriminant order \(d-6\). For \(d>6\) the valuation coordinate therefore vanishes residually exactly when \(3\mid d\). The upper bound \(d\le3+3v_3(A)\) for integral \(j\) would exclude this whole branch. The two-term minimum argument works independently.

## What the final comparison fixes

A determinant on a proper subset of good primes could leave an extraneous common character if the omitted operator matrices were never compared. Here a rank argument on the fixed integral parabolic lattice is enough. Form the flattened good differences and their rank \(t-1\). For one additional column bound all entries by H. Choose an action through \(\operatorname{bits}(t!H^t)\). The simultaneous span congruence forces each t-rowed minor to be divisible by an integer larger than its absolute value. The new operator belongs to the old rational span. This implication for one additional prime universally quantifies over such primes after the same vector has been chosen. It requires neither an induction over an all-primes assertion nor one field containing every Frobenius element. The argument still applies to a good five that was excluded at the initial lifting stage.
