# Working notes on the sharp chart bound

The starting point is the action on a saturated order, with exact integral operation tables before truncation. I use \(e=243\), \(v(u)=1\) on the upper field, \(\theta^3=\pi g\), and \(v(\theta)=e\). For an output exponent \(P\) let \(m=e(P-1)\). The scalar ring \(R/\theta^P\) embeds into \(S/u^{m+1}\). The exponent in the target is a height in \(R\), whereas every number spent on the input is a height in \(S\).

## The last group and the earlier groups

The interpolation obstruction in §10 is exact. Among the first \(n+1\) elements in the order adapted to the nested lower groups, the first element actually sees the full denominator sum \(\sum_k\lfloor n/[\Gamma:H_k]\rfloor\). For the prescribed reciprocal-power function the numerator has a pole of order \(n\) after taking the divided difference. Thus the forbidden value precision is one more than the denominator order less \(n\). Interpolating arbitrary integral values would discard the gain of \(n\).

For the largest \(n=81\), the character bound alone is sufficient. The degree-nine coordinate \(x\) with \(x^3=\theta\) makes the loss \(1458\) unavoidable. I wanted the earlier lower groups as well. The simplification is that for each cyclic subgroup \(B\) of the radical group \(A\), \(4470-|B|d(T^B/E')\) is the sum of the \(i\) of its nonidentity elements. For order nine first remove the two elements of order three. In the character coordinates of the new proof the essential element is \((1,6,0)\). Its fixed characters satisfy \(r=3s\bmod9\), of weight \(18\cdot7+8\cdot3=150\). The weight sum for its cube is \(744\). Thus the order of its displacement on a uniformizer is

\[
        \frac{4470-9\cdot150-(4470-3\cdot744)}6=147 .
\]

The more immediate element \((1,0,0)\) has order of displacement only \(39\). This difference matters. Every rational choice of the unit \(g\) gives \(\theta\mapsto\zeta\theta\) for the first element. The subgroup \(A\cap\Gamma\) has \(i\)-sum \(2688\), and the two remaining cosets in \(\Gamma\) each have sum \(405\). In a coset with maximum \(r\), the list of orders is the subgroup list cut off at \(r\), including the identity at infinite order. This determines \(r=21\) without identifying which lift attains the maximum.

The resulting subtracted bounds for \(1,3,9,27,81\) are \(2,6,36,126,1458\). In particular the gap between the last two is much larger than the coarse estimate \(D(n)\le18n\) suggests.

## Why a projection on almost invariants works

Projecting coefficients in the full power basis in \(u\) can move an error into the constant slot after a scalar normalizer. Averaging that projection by dividing through the wild cubic group also loses precision. Instead put
\[
    W_P=(S/u^{m+1})^\Gamma,\qquad R_P=R/\theta^P .
\]
An intertwiner between two proposed descriptions in approximately invariant bases has entries in \(W_P\). This is the whole domain needed for a projection. At \(P=7\) the cubic action \(\sigma\) is trivial on \(R_P\). The obstruction to a projection commuting with it is exactly whether \((\sigma-1)W_7\) contains the socle \(\theta^6\). If it does not, the identity on \(R_7\) and zero on that image extend together by solving one principal-ideal divisibility condition at a time.

The explicit groups settle the socle question quickly. Up to order \(1333\), a \(\Gamma\)-fixed entry at height \(1459\) has to start at a multiple of \(81\), since a remainder at any other order \(\alpha<1333\) would have some motion at most \(\alpha+126\). Subtract unramified multiples of \(x^j\) to this depth. They are each \(\Gamma\)-fixed to height \(1459\). For the lift of \(\sigma\) with \(i=147\), the residual error moves at order at least \(1479\). Among the retained powers only \(3\nmid j\) can matter. Their displacements start at the distinct orders \(81j+486\), none equal to \(1458\). The apparent candidate \(j=12\) is divisible by three.

After taking the wild quotient, four-term averaging treats the tame generator. A residue trace-one weight treats Frobenius, including unramified degrees divisible by three. For instance if \(t^3=t+1\) in the field of 27 elements inside the field of 729 elements then \(\sum_{j<6}(t+j)^2=1\) in characteristic three. Dividing by six is impossible there.

To treat \(P<7\) insert by multiplication by \(\theta^{7-P}\). At \(P>7\) the distance bound gives \(W_P=R_P+\theta^{P-7}W_7\). The intersections are determined by order, and every normalizer moves a power of \(\theta\) by a base unit. The resulting retractions are automatically filtered because a high-order representative is killed by a prescribed power of \(\theta\).

## An independent finite proof of the socle exclusion

Before computing all the lower groups I obtained a second proof. If the socle occurs, rescale the preimage \(y\) and remove its residue so that \(\sigma y-y=\zeta-1\) through \(1459\) digits. Then \(\theta/(1+y)\) has order \(243\) and moves by order at least \(1702\) over \(E\). The claim that some conjugate difference must have order at most \(1701\) follows by a finite approximation with pure radicals.

The raw bound from the full-field interpolation calculation over \(E\) would allow loss \(2430\). A naive trace along the compositum with \(E_j=E(\pi^{1/3^j})\) is also insufficient. In the relative different calculation the derivatives of the two new cubic equations both contain a factor three. The saving comes from writing the old radical \(\pi_j\) in powers of the upper uniformizer. Differentiating its Eisenstein relation shows that, up to order \(\min(d_j+1,w_j)\), only powers divisible by three occur modulo three. A residue cube root therefore removes most of the old different when the new cubic is divided by a suitable power of the uniformizer.

For \(b_j\) measured in the fixed \(T\)-scale, the resulting inequality is \(b_{j+1}\le b_j-\frac23\min(b_j,2916)+324/3^j\). The ten-step bound \(b_{10}\le1788/2187<1\) gives a trace-one weight losing less than one \(T\)-digit. Over the pure radical field the nonconstant powers have conjugate differences with distinct fractional orders \((r+6)/3^s\) in \(E\)-units. This proves the claim, and in fact works for every starting order outside \(729\mathbb Z\). The shorter proof above needs less machinery. The finite radical argument is saved separately as a check and a result over \(E\).

## The second-order change of basis

The first estimate in §10 uses only projected constant and linear terms in a change of basis. There is one more gain from the fact that the transformed entries on both sides of a comparison are in the base ring. A direct projection of arbitrary transformed entries has no such guarantee. I therefore search for both an approximately invariant basis and entries over the image of the base ring through the whole input height.

Let \(I+D\) be the comparison normalized by its projection and assume \(D\) has order at least \(s\), \(3s>m\). Write \(L(D)\) for the linear tensor action. Then
\[
   w=v+L(D)v+\tfrac12\big(L(D)^2-L(D^2)\big)v .
\]
Projecting once gives \(w-v\) of order at least \(2s\). Hence \(L(D)v\) has this same lower bound and \(L(D)^2v=0\). The remaining term is absorbed by a basis change \(I-\Pi_P(D^2)/2\) over the base. Dividing by two is legal at three. Dividing through the next factorial would require an additional argument, and actual groups already obstruct that improvement.

A small check is available in \(\mathbf F_3[\epsilon]/(\epsilon^3)\) over the even subring, projecting away the odd coefficient. For a tensor with factors \(1+\epsilon,1+\epsilon,(1+2\epsilon)^{-1}\), the total multiplier is \(1+\epsilon^2\). The linear part cancels, but projecting the individual factors would give the wrong multiplier. The square correction gives the right base change. The matrix test in the diagnostic uses a twisted factor and the same phenomenon.

At \(P\ge10\) the scalar precision implies \(s>m/3\). At lower heights, among potentially offending orders at most \(m/3\), the highest multiple of \(81\) outside \(243\mathbb Z\) is \(81q\) with \(q=\max\{j<P:3\nmid j\}\). The other orders cannot set the maximum. This gives the small plateaus at \(P=3,4\) and \(P=6,7\).

## Moving from algebra examples to actual groups

The cubic algebra \(R[X]/(X^3-\theta^q)\) becomes indistinguishable from the zero-parameter version after translating by \(x^q\) on the upper truncated ring. This alone would only obstruct general algebra tensors. To preserve the group law I used the extension with components \(Z^n=a^i\) and multiplication divided by \(a\) at each index carry. For \(n=3\) and \(a=1+\theta^q\), the approximate cube root \(1+x^q\) identifies all components and all structure maps with the split group through \(1458+81q\) digits. Taking a product over the orbit of \(\theta\) handles all scalar normalizers simultaneously. Over \(R_P\), exactly two nonzero components fail the cube test at \(2\le P\le9\). For large \(P\) use \(n=3^P\) so that deep principal units still give an obstruction.

The rank-one orbit example in §10 can itself be made a rank-three Hopf example. Give the coordinate \(X\) the character \(x/\gamma x\), take \(X^3=xX\), and fix its addition on the three geometric roots. The coefficient \(3/(2x)\) makes the two equal nonzero points add to their opposite. Both structure parameters have positive order. This example has special fiber \(\alpha_3\). It supplies no example of the full geometric interval with a prescribed number of triplings.

## The finite group action alone

When the only maps are the specified finite group action, the scalar-precision bound can be capped. Straight averaging over the wild subgroup suggests that thirteen base digits suffice. At twelve digits there is one extra residue calculation. If \(\sigma\cdot M-M=3B\), then the average reduces to \(I+J\overline B J^{-1}-\overline B\) after identifying the residue spaces. This commutes with \(J\). Within equal-length Jordan blocks of lengths one and two the difference has trace zero and hence vanishing scalar coefficient. In length three the trace test loses its force, but the cyclic permutation block permits changing this coefficient freely by an integral trace. The remaining tame and unramified averages preserve all three multiplicity quotients. Invertibility follows by the block triangular map on the quotient by \(J-I\).

Sharpness uses the augmentation of three cyclically permuted lines. Pull it back along multiplication by \(\theta^r\), twisting the source action by \(h(\theta^r)/\theta^r\). The split and pulled-back matrices agree modulo \(\theta^r\). A section at the next height would require trace one modulo \(\theta\) from an element of order at least \(-r\). For \(0\le r\le11\) such a trace is divisible by \(\pi\). Counting equivariant maps from the twisted source detects the difference even if the quotient is forgotten. At \(r=12\) the element \(1/3\) explains the end of the obstruction.

The cap is \(1+243\cdot11=2674\) digits in the upper ring. To find an answer beyond that height, search for an action over \(R_{P+12}\) reducing to the known twelve-digit one. The extra twelve digits in this search belong to the known scalar ring. The data of the given action are required only through the cap. The argument cannot impose this cap on a general additional equivariant endomorphism.
