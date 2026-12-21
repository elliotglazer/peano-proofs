# Working notes on separated elliptic section matrices

These are the derivations behind grids.tex. All dimensions refer to the common arithmetic objects, normalized by the base horizontal ranks. The generic scalar field contains the rationals. I distinguish reductions of the arithmetic maps from matrices over a literal residue field.

## The question at the critical mass

In motion.tex, b19v:criticaldirect compares a mixed evaluation to two split ones. Its useful feature is the determinant at a square map. The imposed profile has mass \(b\), and at width \(b\) the kernel need not be assigned an upper slope. The alternative b19v:onlyupper used forward pencils on the section itself to force injectivity. The remaining problem was having a single such map at the center while making the split changes arbitrarily short vertically and arbitrarily large horizontally.

A problem with using just the new width at each accuracy is that the kernel size need never be zero on the map whose degree is measured. One can replace the name of the middle by the image of a fixed matrix. The two ends of that matrix are ordinary grids. A second matrix at a different width has to interact with this fixed image. Counting their ranks separately would not suffice.

## Prices before inducing the point line

For a pencil with middle \(R_1^2\) and saturated kernel \(K\), write
\[
 a=d(K)-d(R_0),\qquad b'=d(R_2)-2d(R_1)+d(K).
\]
Both are nonnegative. The affine-center computation bounds \(a-b'\). It is possible that \(a=b'=1\) on lines of slopes \(0,1,2\) with the column on the first coordinate, the row on the second and both nonzero maps of unit positive loss. This is the issue identified also in 20/point-motion.tex. One needs a separate upper bound at one end. 

On the physical grade a strict row is available under 16/scaled.tex. I wanted a weaker input stable under passage back to the neutral tape. If \(A\) is the preimage of the terminal part at the critical width and \(B\) the discarded dual prefix, the price \(f(B)\) controls \(-d(A)\) by taking the quotient of the neutral tape and comparing to the prefix quotient. All subdegrees of \(A^2\) are nonpositive. Thus a generically onto row on the preimages has loss at most \(2f(B)\) for the middle prefix. Passing to the quotient by the packet annihilator can only decrease that loss. The large lower endpoint has disappeared from the estimate. The alternative calculation directly in the physical slot has the extra term \(d(S_2)\).

At span \(a=A/k^2\), packet depth \(d=\delta/k^2\), mass \(m=h\ell\) and terminal fraction \(\sigma\), the normalized extra term is at most
\[
 \frac{A\rho\bar\nu}{\sigma\delta}
                 (m+C h\log(2/\ell)).
\]
This goes to zero for \(h\) last. Division by the horizontal packet rank is legitimate when the comparison is tensored by the entire horizontal packet. The loss was multiplied by precisely that same rank. A price on a full containing ambient which lacks this multiplier has to be made small compared with \(m\sigma d e\), where \(e=\delta'/k^2\). That is a separate tolerance. The stronger mixed contact order \(k^2\sigma\delta\delta'\to\infty\) is retained.

I also tested how to avoid claiming local contact after passing through an angular saturation. On a full slot choose the preceding dual prefix \(B\) and a second cheap prefix \(F\) with disjoint support and a small unassigned strip. Use a very steep ramp for \(B\) and the negative ramp for \(F\). One common level for both would let their ages interfere. Instead choose two spaced levels inside one of many small disjoint intervals of scores. Some interval has mass at most the reciprocal of the count. With an inner mass bound \(\sigma_-\), choose the count after that bound. The missed fraction of the desired packet is at most \(1/(n\sigma_-)\). At fixed levels the age error and level mesh fit in the gap by increasing the steepness. Only the generic commuting mask test on the packet is used here.

For a subcut of the projected packet take the intersection with the image of \(F\), and lift it uniquely in \(F\). The isogeny defect of the lift is at most \(f(F)-f_B(\pi F)\). Submodularity then cancels \(f_B(\pi F)\) and leaves the two charges \(f(B)+f(F)\). This is the missing sign in an attempted direct lower bound obtained by subtracting the prefix price twice. The lower estimate on the lift uses contact before grading. Subtracting the two lower estimates from the full upper estimate also pays for the sum of all resulting local projection defects. This is useful when the good contact places vary with the multiple of the point.

On a receiving grade, the saturated kernel in the middle is an induced interval. Its preimage is the inverse image of the last bottom under the row, intersected with the middle top. The identity
\[
 d(I_D(J))=|J|d(D')+M(D)d(J)
\]
applies to that preimage minus the bottom just as it does to the three original terms. The base coefficient \(d(D')\) cancels in \(a\) and \(b'\) separately. Thus the displaced width can be large and there is no multiplication of an unspecified small rank error by that width.

The limit calculation has a trap even after the two loss estimates. An integral row gives \(d(K)\ge 2d(R_1)-d(R_2)\), the wrong direction for recovering the kernel. The upper comparison comes from b23:oneway. Every competing representative \(Z\) of the kernel in the middle has excess bounded by
\[
 n\Delta(K,Z)+N(R_0,n)+H(R_2,-n).
\]
Here the two tail terms control \(K\) and the quotient through the column and row at the representative index. Fix \(n\) while taking the rank limit, then increase \(n\). The zero-loss comparison applies only after this upper bound.

## How the matrix arises

Use rows \(x=L\lambda\), \(y=t\mu/(2L)\). The two generating coordinate pencils on \(x+y\) and \(x-y\) have steps \(D+\chi,D-\chi\) where \(D=2(x^2+y^2)\) and the rectangular entry of \(\chi\) is \(t\lambda\mu^{\mathsf T}\). The four products have split width \(2D\). They form a matrix \(P=a b^{\mathsf T}\), with the outgoing minus pencil first. This identity describes the actual sections. The measured matrix only uses the four products. Denominators can be cleared on one division level. For several independent axes use the product of matrices with \(2^r\) rows. The rank of this matrix on a section grid can be large. The formal rank-one identity between its entries should never be used to claim rank one on sections.

Write \(E:v^2=u^3+a_4 u+a_6\). On two copies the symmetrized product with scalar parameter \(T\) has coefficients
\[
 (uu'-a_4)^2-4a_6(u+u'),\quad
 2((u+u')(uu'+a_4)+2a_6),\quad (u-u')^2 .
\]
The symmetric product cancels the ordinate dependence. The skew part is present in the unsymmetrized matrix. The leading coordinate product vanishes to order two on each of the two graphs, giving the squared determinant in the last term with the same rigidification constant. Restrict the first two forms to the diagonal. They are coprime quartics by \(4f,f'^2\bmod f\) and the value at infinity. Dividing twice along the diagonal produces every biform of bidegree \((5,5)\) using the three coefficients. The first restriction has degree ten. After one division by the diagonal determinant it has degree eight. Both allow division by the quartics. At \((4,4)\), the second restriction would have degree six. There is an actual dimension obstruction there. Three spaces of dimension nine provide 27 coefficients, with at least three independent Koszul relations from the pairs of the three generators, leaving at most 24 for a target of dimension 25. The three generators are independent since the first two have independent diagonal restrictions and the third restricts to zero.

The bidegree-five calculation gives joint injectivity of the coefficient column by pure forward tests. In the reverse direction, a row of products of five ordinary coordinates on each axis covers the final width. Its last factors can be taken to be the entries of the four-product matrix. To invoke the row pencils one more backwards test is needed, which accounts for \(6u_L\) instead of \(5u_L\). Here \(u_L=2L^2\sum H_i\).

## Choosing a combination without splitting a local ring

An early idea was to choose many distinct \(T\) and use the directness of their kernels. This is false for a quadratic family, as each scalar root pair already gives two kernels through a line. A second attempted approach was to lose a factor at each multiplication. There is a sharp counting substitute. With a parameter polynomial of degree \(d\), use the products omitting exactly \(d\) of the \(N\) evaluations. As polynomials in the \(d+1\) coefficients they have the right number \(\binom Nd\) to be a basis in degree \(N-d\). Evaluation on the polynomial with exactly the omitted roots gives a diagonal test. Thus the column is jointly monic by the pure coefficient columns, and the \(i\)th kernel is supported in the coordinates whose omitted set contains \(i\). Filter the target by zeroing out coordinates in order. Each coordinate increment of the full image is charged at most \(d\) times. This proves \(\sum_i|\ker p_{t_i}|\le d|V|\) even for an additive length on modules without a direct complement. The example with one line for each two-element root set attains equality.

All scalar inverses in that argument are needed as arithmetic maps. On an arithmetic bundle multiplication by a fixed nonzero integer gives an integral generic isomorphism to itself, so there is zero loss and the inverse is integral. A literal matrix over a residue field need not have this property. Passing rational identities to a bar is via the integral functor. The fixed-denominator estimate on ordinary graphs is an alternative way to see the order of the choices.

## A fixed image and a second incoming width

Take the fixed image \(I(L)\) of \(P_{LL}\) and the enlarged image \(Z\) including the columns of \(P_{LK}\). A single extra row at \(K\) takes values in a split section of rank \(b+u_K\). The rectangular product relation forces the remaining coordinates in the kernel of that row to lie in the kernel of one small-defect product. Hence
\[
     |Z|\le b+u_K+2^r\epsilon .
\]
One combination \(a_L b_K\) has target kernel at most \(2\epsilon\). Multiply in the opposite order by \(a_K b_L\) and compare with the product of the two equal-parameter combinations. The shifted second combination acts at the translated split width. Its source need never be smaller than the initial one. Naturality and the lower split rank then give image rank at least \(b-u_K-2\epsilon\) on \(Z\). This controls the kernel on the original image before there is a proof that the extra columns are redundant.

To obtain the full source rank from the same matrices, precompose the extra columns with the row of all \(a_{L,p}b_{L,q}\) into the lower source at \(K\). It covers by the biform division. Interchange the two incoming factors and the result lands in the image of \(P_{LL}\). This proves the inclusion of the extra columns. Applying the two-combination argument on the source itself now gives the missing lower rank. The same proof handles actual local images when the split source rows and columns are supplied on the bars. This last assertion would not by itself pay for an archimedean or moving-place loss.

## A global lift using the adjugate

The key observation is that the opposite sign gives the transpose of the same two-by-two matrix. After signed permutations it is the adjugate. Thus there is a complex with differentials alternating between these two matrices. At the formal section level the composites are zero. The remaining question is whether every kernel element lifts with the correct lattice structure.

For an entry \(s=P_{ij}\) and the scalar matrix \(R\) supported at \((j,i)\), 
\[
             PR+R^\#P^\#=sI,\qquad RP+P^\#R^\#=sI.
\]
The identities give a contraction after multiplication by an entry, or by any combination of entries with section coefficients. By biform division this includes every monomial containing five pure factors on each axis. Localizing separately by \(x\) or \(y\) alone would miss the other five factors. I used faces with one or both coordinate sections on both axes.

At exponent \(m\) the augmented face row has lengths \(1,4,4,1\) in numbers of summands. It is exact by composing the pure pencil squares and eliminating first one coordinate and then the other. The transition \(m\to m+5\) multiplies each face by a monomial covered by the adjugate formula. A common contraction commuting with all face maps is unnecessary. The transition does commute with them. After three transitions from exponents \(5,10,15,20\), the third obstruction is in top face degree two. Lift it through the last face differential, correct the preceding obstruction by a horizontal boundary, lift again and correct the first lift. The resulting closed element in degree zero comes from the desired original bundle. The largest pure displacement on either axis is \(2\cdot20=40\). The least complex position relative to the center of the image is \(-5D\). This explains the specific finite box in b19g:adj. Every existential lift is through an actual cover, so the calculation proves strictness.

For several points first take the image of one two-by-two matrix at all required displacements of the other pairs. Each image is a kernel and a quotient. The first description gives left exactness of images on a short exact sequence of systems. The second gives surjectivity by lifting twice. This preserves the pure pencils of the remaining axes. Induction gives the strict image of the \(2^r\)-row matrix. The vertical margin is shared over the pairs and is bounded by \(5u_L\) on this test. No extension level per pair is necessary.

The lift permits a shorter generic argument. Use \(P_{LK}\) on the generating sum at \(K\). It kills the kernel of \(P_{KK}\) because multiplying by any entry of \(P_{KK}\) gives the crossed identity, and those entries are jointly monic. It lands inside \(I(L)\) by the row computation above. The actual cover onto \(I(K)\) now gives an integral comparison. With a third parameter \(J\), lift \(P_{KJ}z=P_{KK}y\) and apply the same argument to
\[
                  P_{LK}y-P_{LJ}z.
\]
The result vanishes. This is the composition identity, and taking \(J=L\) gives inverses. In the smaller presentation at \(K\), the evaluation kernel embeds into \(2^r\) copies of the upper split evaluation kernel. The cokernel is covered by \(2^r\) copies of the lower split evaluation cokernel. Both bounds tend to zero on the fixed evaluation by decreasing \(K\). Thus the generic proof on strict systems need not choose many scalar combinations. On one prescribed local interval I still use the two-root counting lemma on the target alone.

## Removing the scalar family

A sharper way to prove the local comparison is to use only the two columns of the matrix. I first tried to propagate a chosen subobject along a mixed pencil in the target. Taking the successive spans of its two images gives a concave length sequence by the Koszul relation. However, a mixed pencil on every such local interval would be an extra premise.

The observation is that the two columns of the same split matrix suffice. At the next application take two new columns, each acting on both current coordinates, and keep all output coordinates. Reversing the order of the two choices gives the same composite since the determinant vanishes. The two maps taken together are monic by the four-entry biform calculation. For an outgoing subobject of the saturated image, use the two projections as the very first pair, then take the columns of the transpose on each coordinate. The first commutation is exactly the determinant relation restricted from the ambient target. Thus the whole argument uses split maps.

For lengths \(b_j\) of the successively generated images, the monic column from the preceding object is in the kernel of the next row. This gives \(b_{j+2}\le 2b_{j+1}-b_j\). I initially used \(b_N\ge0\) to get \(b_1\ge (1-1/N)b_0\). The final monic pair also gives \(2b_N\ge b_{N-1}\). Include \(b_{N+1}=0\) and get \(b_1\ge Nb_0/(N+1)\). Equality is attained on vectors of lengths \(N+1-j\) by deleting either the first or last entry. The latter factor is the sharp one for the two-generator argument.

For each of \(r\) pairs the two projection images can be summed without losing any of the other pair equations. Write \(c=(N/(N+1))^r\). The final sum in a single copy of the target has length at least \(c\) times the original. Applied to the reduced critical image it lies inside the upper split image. With the target rank already computed this gives an error at most \(rDb/(N+1)\). It has no factor \(2^r\) in the error.

At unequal parameters use all \(n\) rows at \(K\) in the enlarged matrix. They detect the entire joint image by the rectangular identity and the four-entry tests on each pair. Projecting out the added rows therefore leaves a sum of size at most \((b+u_K)/c\). The columns from \(K\) already have evaluated rank at least \(c(b-u_K)\) by the incoming estimate. Subtract to get a kernel bound of \(2u_K+4rb/(N+1)\). Thus this proof gives an alternative even before using the three-lift argument. The original scalar proof remains useful when only the coefficient column of a higher-degree family is available.

## What the two signs determine

Let \(A(j)\) denote the mean degree of the two opposite images translated by \(jD\), and \(f(j)\) the split degree there. The two exact sequences from the alternating complex give
\[
        A(j-1)+A(j+1)=2f(j).
\]
The exact pure pencils on images at the small translated grid make \(A\) a polynomial of degree at most two on this progression. Consequently
\[
       A(0)=2f(0)-\tfrac12(f(1)+f(-1)).
\]
With a split degree equal to the vertical rank times the horizontal slope, the subtracted term is
\[
            (2L^2H)\frac{t^2G}{2L^2}=t^2HG .
\]
This gives the entire signed section contribution for rank one. For many pairs, averaging the signs independently subtracts the diagonal sum. On a profile of constant rank and affine split degree, the independent average leaves its original degree.

It was tempting to use the independent average for the full rank proof. A two-by-two determinant shows the problem. A multiple of \(\det M\) may be added to a square-affine polynomial without affecting the one-pair or independent-sign tests. It changes the common-sign average on \(\pm I\). A separate obstruction is the drift on the slot. Independent signs against one fixed phase generally cancel rather than all reinforcing the linear term. The actual application keeps one common sign and four orientations, with the external ordered probe tests.

For that application the growth bound is elementary on the split matrix. At the positive horizontal end every quotient has nonnegative degree because it is covered generically by neutral copies. At the negative end every subdegree is nonpositive by a generic embedding into neutral copies. The saturated image lies between a quotient of the negative sum and a subobject of the positive sum. This bounds its degree in absolute value by
\[
     2^r(b+u_L)\frac{t^2}{2L^2}\operatorname{tr}G
\]
for the entire ray at the same \(L\). Only the degree law on this ray has to be quadratic. On the product with the six other probes it suffices to extract the second coefficient of the common square-affine polynomial. The finite factorial bound in b19g:poly was included so the calculation does not require detecting exact zero coefficients in an arbitrary real table.

The oriented determinant gives \(\Re(w_{ij}\overline{s\eta_{ij}\bar s})\) on the ordered pair before averaging. The imaginary coordinates of \(w_{ij}\) come from the vertical tape with its genuine probes. They are shared between all four choices. Conjugation averaging leaves \((V_0)_{ij}G_{ij}\). For an almost orthonormal ordinary tuple the bound \(|(V_0)_{ij}|\le\sqrt{G_{ii}G_{jj}}\) suffices. Identifying the full vertical Gram matrix is unnecessary here. This avoids using the focus comparison on a nondiagonal section to calculate these entries.

## Coordinates, pressure and the last scalar comparison

I initially wrote a calculation using an individual second moment \(I_4/4\). The common corrected direction argument can include a circle, so I replaced it by an identity at each phase. If the direction chosen in 06/bandwidth.tex is \(b_*\), use \(a=\bar b_*\) close to \(\kappa\). Then
\[
       \sum_s\langle a\gamma,s\rangle
                  \langle\kappa\gamma,s\rangle
                =\langle a,\kappa\rangle .
\]
The crossing calculation instead pairs \(a\gamma\) and \(a\gamma h_p^j\) and gives \(\Re h_p^j\). These are different uses of the same four-coordinate sum. The cap filters the coefficient position only. Filtering the receiving phase would change the prescribed loss.

The order of the two pressure changes matters. At each fixed first offset \(A_0\) the positive scaled spans on both axes precede the choices of tower and point multiple. Subtract the degree of that offset on the first system. After the initial choices, at each original index take the large common auxiliary interval and reciprocal rank factor of b23:commonshift. Its lower-endpoint reverse calls have to be small at the arguments corresponding to the imposed and auxiliary test masses. On a negative split, the interval center after subtracting mass is \(-u_K\), so a positive call tends to zero. On the upper split the reverse call vanishes. There is no lower bound on \(u_K\) independent of the accuracy. In both estimates use the exact number of copies in the presentation before decreasing the final tolerances. This is why it is sufficient to keep an arithmetic menu of the extra split products.

The local estimates use one upper split, with a thick auxiliary bar for the simultaneous powers at each prime. Take the arithmetic limit of the bounded interval quotients after doing the row and angle calculations at the original indices. The projection of that target to the imposed quotient is a split test. The local inequality on the mixed evaluation follows by row projection from the matrix image. It uses only the upper split estimate, one small-defect combination on the target and naturality on the split sums. No assignment of individual angular cells on a mixed quotient is made.

When a rational base is desired, 06/bandwidth.tex b06:ufill supplies the extra full box. It changes the total rank to \(b\), while its moment is at most its mass. Forget that summand when bounding the loss at each tested prime. The critical evaluation with the summand retained is the isogeny used for the determinant charge. The corresponding correction and the direction error each cost at most \(1/128\) in the weighted comparison. This is within the integer-order margin.

## Scope of this route

The split proof covers global strictness of the point matrices, the actual generic rank and transfer of the critical determinant. The coefficient slots still need the scaled point measurements and common arithmetic presentation. For the several-point common-sign identity the proof uses the joint external probes and the square-affine polynomial from the geometric extension. The implication in b19g:arithmetic composes these named draft statements with the uniform lifting result and the scalar analytic input. No independent verification of those large input proofs was attempted here. No assertion about the matched-certificate implication W follows from this local comparison.
