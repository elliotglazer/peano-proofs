# Research notes on realizing the step calls

## Why use the finite heights

The normalization of a step is the difference of the lengths of two presentations. At the two raised widths these can both be unbounded. Retaining just the leading term of each would lose the constant coefficient \(tr+d_q\), while separately taking standard parts before subtraction is undefined. I 41831 uses an enlarged category and an ordered additive length group. There is also a finite way to work with these cancellations. Keep \(N\) fixed, leave the ambient objects untouched, form the actual kernel and cokernel and use
\[
 h_N^0-h_N^1=2|E_1|-|E_2|.
\]
Only kernels of fixed old matrices need a separate geometric identification. All other estimates use finite images, projections and induced maps of kernels. In particular it is possible to choose \(N\) at the end, after fixing every term introduced to approximate a call.

A useful distinction is between lifting a subobject from a quotient and pushing one to a quotient. For the latter, let \(F\to E\) have kernel \(J\) at both heights. The loss in the gap from taking an image is at most \(h_N^1(J)\). For the former, let \(E\to F\) have kernel \(J\) and lift the competitor by inverse image. The kernel length grows by at most \(2|J_1|\), but the weighted length of the inverse image grows by exactly \(2|J_1|-|J_2|\). Only \(|J_2|\) is left as a cost. Similarly intersecting a candidate on an enlargement back to the original object costs at most twice the extra length at the first height.

Both constants can be sharp. Take the two-copy differential from a one-dimensional source to a two-dimensional target to be an isomorphism. Keep the whole target and the zero source as the smaller complex. Intersecting the full candidate with this subcomplex changes the gap from zero to two. For the inverse-image case take the complex with zero source and a one-dimensional target, and map onto the zero complex. The inverse image of the zero candidate has gap one.

## Where the witness costs arise

A term has a presentation by a projected matrix kernel. Keeping the witnesses gives a surjection, but its kernel can have large \(h_N^1\), so the estimate on passing to the image does not at first help. Adding a new coordinate with probe value \(h\) and no cross column against the old axes increases the effective tangent width at spectator offset one by \(h^2/2\). For the fixed witness kernel this makes the error in its affine asymptote as small as desired.

The two lifted witness equations at offset one can be too weak at a finite height. Their enlarged solution space modulo the intended term embeds in the left kernel of the spectator column on a cokernel. This left defect is bounded by the middle defect on the image and hence by the right defect on the original matrix kernel. The last defect is an alternating sum of three explicit lengths and tends to zero with the original height. For a term one intersects the image of the returned competitor with the true term, so only the first height matters. For a denominator one pushes the interval to the two target quotients and takes an inverse image at the end, so the second height matters. These are the finite errors in b07:c-term and b07:c-quot. Neither small defect is assumed to vanish on an individual representative.

## Approximating a matrix kernel

The spectator cross column \(p=c\) and probe value \(h=s\) force both the shifted tangent width and its mixed column to vanish at \(a_*=-1/(1+s)\). The nearby point \(a_-=a_*+a_*/m\) is to the left of this root. The degree of the image of the monomial row has a negative coefficient on that nearby point. This converts the upper derivative bound there to the desired lower estimate. In the coefficient of the center change the displacement is exactly
\[
 \frac{m+1}{ms-1}-\frac1s
       =\frac{s+1}{s(ms-1)} .
\]
This is why the scalar Lipschitz bound only needs one unit interval to the right of \(1/s\). The condition \(m>1/s\) keeps the auxiliary diagonal positive.

For a general interval first construct the presentation clearing the denominator, then the one clearing the witnesses of its new numerator and finally the monomial row. At each stage the earlier ranks are preserved after the new stabilization. The return is an ordinary nested formula in the enlarged old axes. Its affine coefficient can be compared against every other fixed presentation by taking the height large separately for that comparison. This yields a finite bracket for the entire call and does not require any convergence rate common to competing cuts.

## Returning to two lists

The direction of the matrix inequality is forced by the short exact sequences at both heights before taking kernels. A filtration gives left exactness on vertical kernels, and taking a horizontal test kernel gives another left exact sequence. A larger tested kernel on the steps is therefore allowed. Applying the reciprocal step masses as weights inside the matrix, or comparing a kernel only after projection to one point, could interfere with this direction. Instead use the complete kernel at a fixed actual width and normalize its length once.

The finite witness calculations concern the rank part only. A common extension containing the old generator actions, the ordered stabilizations and the two tensor systems must be available. Ordinary simultaneous linear representations are obstructed upstream for the separating test. The finite binary checks here test local inequalities, without making a claim about a simultaneous ordinary model.
