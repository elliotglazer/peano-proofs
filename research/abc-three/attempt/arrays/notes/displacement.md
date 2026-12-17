# The cost of correcting a displacement

17 December 2026 UTC. This tests a proposed replacement of the auxiliary prime repair in §6 of [the four-level manuscript](../../../four/modules/transport.tex), SHA-256 beginning 30ebe6d8. The conclusions are unconditional finite estimates given their explicit matrix hypotheses.

## AR3-D01. A characteristic-zero test

Let \(K\) be a number field with normalized absolute values and local weights \(n_v\) as in the Peano ERH article, §3. Write \(h(z)=\sum n_v\log^+|z|_v\) for an element and \(h_{\rm pr}(R)=\sum n_v\log \max |R_{ab}|_v\) for a nonzero array. For a finite list use \(h_+\) with the maximum also including 1. Such heights are unchanged in a finite extension as the weights over a place add to its old weight.

Let \(x_a(T)=A_a T+B_a\) and \(y_b(T)=C_b T+D_b\) be two lists of \(M\) affine forms over \(K\), and take an \(M\)-square matrix \(R\). Use the entrywise polynomial matrix
\[
  Z_j(T)_{ab}=R_{ab}(x_a(T)-y_b(T))^j .
\]
Fix \(j\ge1\), and suppose the leading coefficient matrix \((R_{ab}(A_a-C_b)^j)\) is invertible. For instance if \(R\) reduces to the identity at a finite place, all the slopes are integral there and \(A_a-C_a=1\), the leading matrix reduces to the identity there. The setting of particular interest is \(x_a(T)=u_a(T)+T-r,\ y_a(T)=u_a(T)\), with \(r\) rational and \(u_a\) the same list of offsets on both sides.

For \(\lambda\in K\) let \(U=Z_1(\lambda)\) have rank \(r_1\). Put \(L_0=h_+((A_a,B_a,C_b,D_b)_{a,b})\). We obtain
\[
 j(1-\Delta/M)h(\lambda)
    \le h_{\rm pr}(R)+\log M+j(L_0+\log 8),\quad
 \Delta=\min\{M,\tbinom{j+1}{2}r_1\}.
 \tag{D1}
\]
When the slopes \(A_a\) are constant in \(a\), one can replace the binomial coefficient by \(j\). When only the \(C_b\) are constant use the transpose.

## AR3-D02. Multiplicity and height

Write \(X=\operatorname{diag}(x_a(\lambda)), A=\operatorname{diag}(A_a)\). Every Taylor coefficient of \(Z_j(T)\) at \(\lambda\) of order \(h<j\) has columns in the span of the spaces
\[
                  X^a A^b\operatorname{im}U,\qquad a+b\le j-1 .
\]
Indeed its entries are \(\binom jh U_{ab}(x_a(\lambda)-y_b(\lambda))^{j-h-1}(A_a-C_b)^h\). Expanding the two powers gives precisely the indicated left multipliers and diagonal right multipliers. Thus all the columns together lie in a space of dimension at most \(\Delta\), including the improved estimate when \(A\) is scalar. On expanding the determinant in columns, at least \(M-\Delta\) columns in each nonzero summand must have order at least \(j\). The polynomial \(f=\det Z_j\) has degree \(jM\) by the leading coefficient hypothesis and is divisible by \((T-\lambda)^{j(M-\Delta)}\).

For completeness if \(f=(T-\lambda)^m g\ne0\) has degree \(D\), write \(\|\cdot\|_v\) for maximum coefficient norm. At \(|\lambda|_v\ge1\) divide the polynomials as series at zero using
\[
      (T-\lambda)^{-m}=(-\lambda)^{-m}
                 \sum_{h\ge0}\binom{m+h-1}{h}(T/\lambda)^h .
\]
For \(m>0\) one needs only \(h\le D-m\). The coefficient counts sum to \(\binom Dm\le 2^D\). For \(|\lambda|_v<1\) divide the reversed polynomial by \((1-\lambda T)^m\) instead. Thus
\[
     m\log^+|\lambda|_v+\log\|g\|_v
       \le \log\|f\|_v+{\bf1}_{v\mid\infty}D\log2 .
\]
This holds trivially for \(m=0\). By the product formula on any nonzero coefficient of \(g\), summing gives \(m h(\lambda)\le h_{\rm pr}(f)+D\log2\). At finite places expand \(f\) directly. At infinity each linear factor costs at most four times the local maximum of the coefficient list including 1, in the sum norm. The determinant costs at most \(M!\le M^M\) times the maximum product norm. Hence
\[
  h_{\rm pr}(f)\le M h_{\rm pr}(R)+M\log M+jM(L_0+\log4),
\]
which proves (D1). These arguments are number inductions on finite lists in the arithmetic interpretation. In particular the field degree does not multiply the right side.

## AR3-D03. Important correction and scope

An earlier candidate shortcut used just \(\operatorname{rank} Z_j(\lambda)\le r_j\) to claim multiplicity \(j(M-r_j)\) of the determinant. This is unjustified. Vanishing of a constant term gives order one. For example take \(j=2\), \(\lambda=0\), \(R=\left(\begin{smallmatrix}1&9/16\\1&1\end{smallmatrix}\right)\), \(x_1=2+T,\ x_2=3+T,\ y_1=1,\ y_2=0\). Then
\[
 \det Z_2(T)=(1+T)^2(3+T)^2-\tfrac9{16}(2+T)^4
\]
has constant term zero but linear coefficient 6. The corrected estimate uses the common span of **all** Taylor coefficients of orders below \(j\) as in AR3-D02. Constant slopes in this example do not contradict the corrected estimate because \(j r_1\ge M\).

For a grid with constant slopes and \(r_1/M\le 1/(2j)\), (D1) forces approximately \(j h(\lambda)/2\) of projective matrix height, up to the explicit grid and size costs. General affine slopes in this argument require \(r_1/M\le1/(j(j+1))\). Consequently ordinary scalar Cauchy interpolation on integer nodes with a single large algebraic displacement has a serious cost even after arbitrary common scaling, if rank one and grid size at least \(2j\). This is not a no-go theorem for the packet argument. The latter is a question of leakage on large spaces at varying residue primes. A small leakage fraction alone does not imply the stated characteristic-zero displacement rank. Nor is a difference of degree-one offsets available automatically in the center of a noncommutative group.

## AR3-D04. Products and residue reductions

For products of two equal-size transports suppose the intermediate offsets agree. Then the first displacement of \(RS\) between the outside lists is \(U_R S+R U_S\) by inserting the intermediate diagonal. Its rank is at most the sum of the two first ranks. For tensor products on independent addresses and sums of offsets, the first displacement is \(U_R\otimes S+R\otimes U_S\), so the normalized ranks are subadditive. In the second case the block congruence hypothesis can be checked on each factor; one must still check that the sum of diagonal slope differences stays nonzero at the selected place. The same span argument applies to the composite. If a fixed list of algebraic numbers gives rank at most \(r_1\) after reduction at one place over each of unboundedly many rational primes at which it is integral, all its \((r_1+1)\)-minors vanish over the number field. Indeed a nonzero minor can be cleared to a nonzero algebraic integer whose integer norm has only finitely many prime divisors. This transfer does not apply to matrices with dimensions or coefficients changing with the residue prime.

These calculations relied on the normalized product formula and residue-field arithmetic from [Peano ERH](../../../../../releases/v1.24.0/erh.tex), SHA-256 beginning 546f1e86, §3. Beyond those conventions every estimate is given here.
