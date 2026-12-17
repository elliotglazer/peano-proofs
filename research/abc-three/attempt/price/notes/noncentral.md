# Tests with noncentral motions and ordinary powers

17 December 2026 UTC. These notes continue [the angular construction](frequencies.md) and [the original scale comparison](starting-point.md). They give obstructions in specified models. They do not rule out three exponentiations by the other proposed methods.

## T3-P21. A side convention in extracting a first-row shift

Write a block upper unitriangular mask with \(l\) top rows as
\[
          g=\begin{pmatrix}I_l&r\\0&A\end{pmatrix}.
\]
The tail \(A\) has size \(s\). A top row has step \(w\) in tail column \(w\). The normal form removes a right factor
\[
       h=\begin{pmatrix}I_l&v\\0&H\end{pmatrix}
\]
whose step-\(w\) entries are in the Witt ideal \(I_w\). Here \(I_s=0\). The top rows of \(N(g)\) are \((r-v)H^{-1}\), and their last column is exactly the last column of \(rH^{-1}\), since every contribution from \(vH^{-1}\) has step \(s\) and lies in \(I_s\). The lower normal form is \(A H^{-1}\). These formulas do not assume a canonical choice of lift on lower rows.

Let \(E\) be the row map putting the first tail coordinate into the first top row, with all other entries zero. Let
\[
    Y(b)=\exp\!\left(b\,s!\sum_{j=1}^{s-1} E_{j,j+1}\right)
\]
in the tail, and take \(P=(I_l,\Delta E Y(b),Y(b))\) in this block notation. Thus \(P\) is a first-step motion followed by a tail pulse. Let \(\Xi=(I_l,R,C)\) be an increment at the right. In a **left** translate \(P g\Xi\), the lower block is \(Y(b)A C\) and the top rows are
\[
             R+rC+\Delta E Y(b)A C.
\]
If a known row combination \(c\) satisfies \(c_1=1\) and \(cr=0\), the last entry of the same combination of the normalized rows equals
\[
       (cRH^{-1})_s+\Delta\,(Y(b) A C H^{-1})_{1,s}.
\]
For the zero increment the first term vanishes. In arbitrary increments its Witt slot \(j\) has order at least \(p^j\), since it is linear in the Witt row \(R\) with polynomial coefficients, and each monomial in the slot has degree \(p^j\) in the slots of that row alone. The factor multiplying \(\Delta\) is observed in the lower normal form. There is no requirement that its base vanish at \(b=0\).

In a **right** translate \(gP\Xi\), the corresponding blocks before normalization are \(A Y(b)C\) and
\[
                    R+(r+\Delta E)Y(b)C.
\]
Now the multiplier of \(\Delta\) in the same calculation is
\[
         (Y(b)C H^{-1})_{1,s}
                    =(A^{-1}N(A Y(b)C))_{1,s}.
\]
After setting the increment to zero the base is
\((s!b)^{s-1}/(s-1)!\), even for \(A\) with generic nonzero last-column entries. Indeed \(H\) has identity base. Thus this pivot vanishes at \(b=0\) for \(s>1\). More fundamentally \(gP\) at \(b=0\) differs from \(g\) only by a right first-step shift, so the high slots of that shift lie in the discarded subgroup. A reconstruction argument requiring the left formula cannot be justified by the right-increment line lemma. This test also precedes any requirement to contract a translated box while preserving a common output mask. Central translations used in the earlier four-level argument have neither side issue.

## T3-P22. Why the radial theorem has insufficient scope on one unrestricted test space

Write \(T\) for one auxiliary Witt unit. For the parameters in [the proof and checks](../checks/angular.md) an activation at \(t^N=1\) may be supplied by a low jet at \([t^{-1}]\). If the scalar transport is polynomial of degree at most \(d\), exact extrapolation at zero is available for tag polynomials of degree below \(N-d\). This can be done after taking the product when the scalar and vector choices are made on the same grid. The bound on \(d\) must include the whole product.

Take a scalar test space including the powers \(T_0^{u+jP}\) for \(0\le j\le h\), \(h=\lceil M/P\rceil\le d\), and suppose a polynomial family of such activations is specified on this space. At every grid point the linear combination
\[
       T_0^u \sum_{j=0}^h \binom{h}{j}(-t)^j T_0^{jP}
\]
is annihilated, since \(1-tT_0^P\) has order at least \(P\) there by \(p\equiv1\bmod N\). The pairing is of degree less than \(N\) in \(t\). At zero the term \(T_0^u\) must therefore be annihilated too. This applies even if no Fourier symmetry was imposed on the proposed activations. Multiplying individual test monomials by functions equal to 1 through order \(M-1\) at the helper nodes preserves this obstruction on the same space. On a properly restricted family of joint tests, the required list of powers may be absent. One would have to check that restriction before using this argument.

## T3-P23. A determinant test for cyclotomic label compression

The following version permits a number field, scalar tags with Laurent exponents, and arbitrary coefficient choices. Let \(v>1\) be an integer and use \(T\) distinct roots \(\xi\) of \(X^T-1\) in a number field \(K\). Suppose \(P_1,\ldots,P_d\) are Laurent polynomials in \(x,b\) over \(K\), with algebraic integer coefficients. Assume
\[
 \begin{split}
    \max_i\|P_i\|_1&\le e^{h_1},\\
    \max_{i,\xi}|P_i(v\xi,\xi)|&\le e^{h_2}
 \end{split}
\]
at every complex embedding. Here \(h_1,h_2\ge0\), and \(\|\,\|_1\) denotes the sum of the absolute coefficients. Suppose their linear span over \(K\) contains all \(1,x,\ldots,x^{T-1}\) as polynomial identities. Then
\[
          \frac{T(T-1)}{2}\log v\ \le\
                 d h_1+T h_2+\log(d!) .
\]

Indeed remove dependent polynomials and keep the letter \(d\) for their new count. Use \(d\) coefficient positions on which the square matrix \(C\) of the independent polynomials is nonsingular, with one row per polynomial. Such positions include the \(T\) distinguished powers. Otherwise some \(x^j\) in the span vanishes at every retained coefficient. Order the columns with those \(T\) first. Write \(E\) for the \(d\) by \(T\) evaluation matrix on the pairs \((v\xi,\xi)\). The first \(T\) rows of \(C^{-1}E\) give the evaluation matrix of \(x^j\), so the determinant of \(C\) times the latter determinant equals the determinant obtained by replacing the first \(T\) columns of \(C\) by \(E\). This uses the product by \(C^{-1}\) on the left and expansion in the untouched unit columns. The distinguished determinant has absolute value \(v^{T(T-1)/2}T^{T/2}\) at every infinite embedding, by orthogonality of the roots of unity. Some embedding has \(|\det C|\ge1\), since it is a nonzero algebraic integer. The replacement determinant there has absolute value at most \(d!\exp((d-T)h_1+Th_2)\), proving even a slightly stronger inequality. Equivalently common denominators can be cleared in advance and counted in the two heights. If the initial bound is on values at a full grid of roots of unity rather than coefficients, it gives the same coefficient maximum by averaging with the inverse characters when all exponents in the support are distinct modulo the grid orders. The argument only needs that maximum.

For instance \(x=A^k\), \(b=\eta^k\), \(A=\eta v^{1/k}\) give precisely the pairs above when \(\eta\) runs through roots of order \(kT\). The simple basis \(A^r b^j\) with \(0\le r<k,0\le j<T\) distinguishes the \(kT\) branches at the target with small height. Its values alone do not supply arbitrary powers \(A^j\) on a grid with \(A,b\) independent. Adding the polynomials \((A^k-vb)A^j\) is attractive since they vanish at the target. An unrestricted recovery of all the powers from a short list of such rows is subject to the determinant bound. To apply the bound in the variables \(A,b\) directly, apply the very same column replacement with the \(kT\) powers \(1,A,\ldots,A^{kT-1}\) and points \((\eta v^{1/k},\eta^k)\). The left side then becomes \((kT)(kT-1)\log v/(2k)\). In particular if \(h_1\le \epsilon T\log v\), \(h_2\le T\log v/10\) and \(\log(d!)\le kT^2\log v/10\), then \(d\ge kT/(5\epsilon)\) for \(kT\ge 6\). This is an obstruction to the full list of powers. It does not establish that every viable packet test needs that list.

## T3-P24. Critical values and one radix

There is a different restriction on a proposed one-variable radix. Suppose \(P\in\mathbf Z[X]\) has degree \(k\ge2\), coefficient maximum at most \(e^h\), and a root \(\alpha\) of \(P(X)-v\) with vanishing derivative, where \(v\) is an integer of absolute value \(>1\). Let \(d\) be the degree of \(\alpha\). Then
\[
           d\log|v|\le \log((2k)!)
                         +2k(h+\log(2k)).
\]
For the polynomial \(R(Y)=\operatorname{Res}_X(P'(X),P(X)-Y)\), the determinant of the Sylvester matrix of size \(2k-1\), every coefficient has absolute value at most \((2k)!(2k e^h)^{2k}\) by expansion. Over a splitting field, evaluation at each of the \(d\) conjugates of \(\alpha\) gives a linear form killing the image of the Sylvester map at \(Y=v\). These forms are independent by polynomial interpolation. Thus \(R\) has a factor \((Y-v)^d\), by using a constant row change and extracting one factor per zero row. Also \(R\ne0\). Indeed over the rational-function field \(P'\) and \(P-Y\) are coprime by the factorization of \(P'\) over algebraic numbers, which makes the Sylvester map injective by divisibility and the degree cuts. Monic division by \((Y-v)^d\) gives an integral nonzero quotient. The lowest nonzero coefficient of \(R\) is therefore an integer of absolute value at least \(|v|^d\). This proves the estimate.

The purpose of asking for a critical point was to make a formal derivative vanish in the [Taylor lift calculation](polynomial-masks.md). The estimate explains a conflict with obtaining many algebraic target branches when all radix polynomial coefficients are much shorter than the target. It does not require the higher-order critical point one might want there, since vanishing of the first derivative suffices.

