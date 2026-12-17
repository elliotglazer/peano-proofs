# AR3-X13. Upper tests on a large common set of masks

17 December 2026 UTC. This records the last obstruction under consideration. The [geometric price rules](../../../four/modules/tensor.tex) at 5511c3a957a4ad453d96f00637b19272c952b4d14ca93857776e559cb827072d and [four-site test](../../../four/modules/test.tex) at 711b0f72a40259fedfdda2379b11ce75d08f4889dd62949811f3f706150b0c49 give the hypotheses of this conditional calculation. The only price properties used are local restrictions, addition on products, price of equal diagonals on three sites, and price of an identity wire. No assertion that every possible transport uses these masks is intended.

Suppose \(R\) is invertible of size \(D\) and the two address maps \(\alpha,\delta\) have equal fibres onto sets of sizes \(a,b\), respectively. Let
\[
 W_R =\sum_{x,y} R_{yx}
       e_{\alpha(x)}^A e_x^L e_y^M e_{\delta(y)}^{T_0},
 \qquad P=|AL|\log a+|LM|\log D+|MT_0|\log b.
\]
The products of basis vectors denote tensor products. Even for a dense Fourier matrix,
\[
 \mathcal H(W_R)\le P-\frac12
    \max\left\{(|AL|+|LM|-|AM|)\log a,\ 
      (|LM|+|MT_0|-|LT_0|)\log b\right\}.
\]
Indeed at \(A=L\) the duplicate mask can be added or removed locally while retaining \(x\). After erasure undo the invertible matrix on that merged site, giving a full diagonal on \(y\) between \(L,M\) and a copy of \(\delta(y)\) at \(T_0\). Equal fibres identify this with an independent wire of size \(D/b\) between \(L,M\) times a three-site diagonal of size \(b\) at \(L,M,T_0\). Its exact price is
\[
 |LM|\log(D/b)+\tfrac12(|LM|+|MT_0|+|LT_0|)\log b.
\]
Moving the duplicate mask back costs at most \(|AL|\log a\), which gives the second deficit. Merging \(M,T_0\) instead gives the first. These are two upper bounds, so one subtracts their maximum, with no claim that the two savings add.

At the four-level positions \(A=(-1,0), L=(0,t), M=(\lambda,t), T_0=(\lambda+G,0)\) for \(0<t\le1\), \(G\ge1\), the first triangle excess is
\(d(1)-d(1+\lambda)\), \(d(x)=\sqrt{x^2+t^2}-x\).
Since \(-d'(x)=t^2/(\sqrt{x^2+t^2}(\sqrt{x^2+t^2}+x))\ge t^2/(4x^2)\) for \(x\ge1\), that deficit is at least \(t^2\lambda\log a/(8(1+\lambda))\). The price gain per unit log length of a word is \(e=(d(1)+d(G))/2\le t^2/2\). Thus the deficit is at least \(e\lambda\log a/(4(1+\lambda))\). One cannot simply use independent public directions on exponentially many axes and expect a fixed loss of at most \(O(eX)\) against this reference when \(\log a\) itself is exponentially large in \(X\) and \(\lambda\) fixed.

There is a caveat on the other side of the comparison. For the stack at \(M\) of the \(W_{R_i}\), one can start with the same diagonal of size \(a\) at \(A,L,M\) and the independent fibre wire. At \(M\) retain whatever output indices are needed and use one map on the copy of \(x\) to generate \(i,y,\delta(y)\) with coefficient \((R_i)_{yx}\). Send \(\delta(y)\) to \(T_0\) by its single wire. This pays the first improved reference also for the stack, so the upper test alone is no general impossibility. The analogous removal of the other deficit would need a choice at \(L\) for a label available at \(M\).

Other proposals left unfinished include letting only the \(i\)-th of many independent blocks move in helper \(i\), upper triangular interpolation only on the tested position, and a common syndrome of all addresses while storing the other coordinates at a single site. For a defect at a single block with others unchanged, subtracting \((I-1)G(z_*)\) from \(\sum_j G(z_j)\) indeed recovers \(G(z_i)\) when \(I\) is the block count. Issuing the test as a direct sum would still expose the index \(j\) at both outside sites. No economical common realization or proof of the necessary rank bounds was found. These notes identify the obstruction at the stopping point.
