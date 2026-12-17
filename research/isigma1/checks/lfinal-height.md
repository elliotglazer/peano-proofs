# Fixed dimension and the constant in Primitive Recursive Schanuel

Write \(D=2a+1\), \(F_1(x)=2^x\), and \(F_{j+1}(x)=F_j^{[x]}(1)\), with brackets denoting iteration. In the numerical assertion the same \(B\), selection of coordinates and matrix of short relations must work for every allowed polynomial. The two stronger margins are a lower bound \(2^{1-B}\) on the Taylor evaluations and an upper bound \(2^{-5B^2}\) on the orthogonal correction.

## What the current argument gives

The proposed uniform proof with \(\Sigma_1\) induction leaves its absolute constant unspecified. The iteration calculation gives the stronger margins with \(B\le H^{F_5(K_4(D+1))}\) for some standard integer \(K_4\). The reduction to primitive recursive arithmetic applies to the numerical sentence. Neither inference uses the earlier manuscript's assertion for a particular constant.

The finite-exception argument replaces this exponent by \(F_5(D^2)\) on \(D+H\ge L\) for some standard \(L\). Otherwise compactness gives a saturated countermodel with \(D+H\) infinite. Infinite \(D\) is excluded by \(K_4(D+1)<D^2\). For standard \(D\) one must still treat infinite height.

At fixed dimension, restrict each preceding induction assertion to infinite heights. At a step with standard \(X\) dominating the dimension, preceding exponent and \(2^{20}\), use \(C=F_2(X)\) and \(k=H^{\lfloor C/4\rfloor}\). The smaller height used in the induction remains infinite. In the separated case \(H\) can be a fixed positive power of \(k\). The proof therefore estimates the pivot minors, order and interpolation bounds, call heights and one-copy jet matrices by explicit powers of \(2H\). The widths are bounded by counting tensor factors on a single summand. Repeated divisibility tests add slots. The integral changes of basis on discarded coordinates retain their induced gauges. The surviving polynomial summand keeps its own length gauge. This distinction is needed for the final map to the scalar target.

The normalized joint kernel loss on one grade is at most \(2\alpha\) for a chosen standard \(\alpha>0\). The number of grades is bounded by an explicit standard \(G\) with \(2G\alpha<1\). This gives the strict rank contradiction without treating that loss as infinitesimal. There are only \(D+1\) steps at this fixed dimension.

## What remains for a named constant

For \(c(D;t)=F_8^{[t(D+1)]}(\max(D,t))\), even \(t=1\) dominates \(F_5(D^2)\). Hence a proof at a specified positive \(t\) requires only ordinary truth for the pairs \(D+H<L\). The exact dyadic grid test at the original height makes each such assertion a finite computation. Enumerating proofs of the tail bound and then testing the remaining pairs gives the proposed terminating procedure for the least \(t\). No value of \(L\) or least \(t\) has been computed.

The deduction for \(t=F_2(6)\) takes the ordinary numerical assertion of *Primitive Recursive Schanuel in Peano arithmetic*, §1 and Proposition 20.1, as input on those pairs. For the stronger margins one also needs its intermediate bounds \(\sqrt a\,e^{-k^2}\) on the projection at \(B=\lfloor k^{1/3}\rfloor\) and \(e^{-B/4}-2^{-2B}\) on the evaluation. The ordinary induction must retain the stronger projection bound in the branch invoking the preceding step. These exceptional instances have not been independently evaluated. This use of ordinary truth is external to the arithmetic proof.

## Possible refinements

Separate draft calculations propose \(F_4(K_3(D+1))\) and then \(F_3(K_2(D+1))\). The first requires elementary size bounds for a complete vertex of a chart calculation. The second also requires simultaneous projection by selected products and minors, a common calculation of all formal pivots before specialization, and a bound on an entire comparison list with its original grid radius. Verification should check that the output formulas omit temporary elimination data, that no calculated system for testing orders feeds a subsequent order test, and that every long error calculation uses numerical recurrences. The current \(F_5\) argument does not require either refinement.
