# Mathematical notes on translated low cuts

Compatible lifts (`teams/27/period-lifts.tex`) · The terminal comparison (`teams/27/period-terminal.tex`) · Author verification (`teams/27/period-lifts-review.md`)

## Why the original lift fails

At the narrow width there is a quotient with bottom \(D\). Two tests specify membership in \(P+D\) and \(Q+D\). A separate representative for each gives almost no control of the common representative. The obstruction is
\[
  (D\cap(P+Q))/((D\cap P)+(D\cap Q)).
\]
The coordinate lines and diagonal already lose one full dimension. This remains a problem with exact rank, identical bottom representatives and literal reductions. Replacing a generic meet by a local meet at this point would require a separate determinant allowance.

I first enlarged both endpoint sections and tried to transport their saturated images. The three grades in b27pl:uncut (`teams/27/period-lifts.tex`) do give the desired area after applying the kernel estimate on disjoint durations. But a saturation estimate on the two large images would bring back the very recovery question I wanted to avoid.

The useful change is to enlarge **only the bottom**. On the broad old slot take the whole space modulo the actual image of a large bottom section. Every mask receives the image of that same section. For one implicational test, an element satisfying its premise modulo this bottom can be corrected by one actual bottom lift. This correction preserves the conclusion modulo the other bottom. In the dual staircase this elementary observation handles all the needed one-height implications. There is never a request for one lift satisfying two independent conditions.

## Keeping the length identities valid

I used \(D\) now for a scaled local duration. The actual bottom \(I(d)\) need not be free as a function of duration. For a prefix \(u\) and suffix \(v\) put
\[
 h(u,v)=|I(u+v)|-|I(u)|-|I(v)|.
\]
The prefix injects on the old space and on the actual image, and the latter projects onto its suffix. After quotienting the old space by the image, the prefix can lose exactly \(h\). The quotient sequence is still right exact at the middle and the right. Deleting a dual prefix therefore has exact kernel and possible image loss \(h\).

For a chain of \(n\) width changes the composite cokernel on duration \(nD\) is at least the sum on the successive durations, corrected by the final length minus the sum of the intermediate lengths. There is no additional \(h\) at each composition. For the correction to the old uncut estimate, lift a bottom element through the old prefix and suffix. Its obstruction to lying in the full kernel lives in the full prefix cokernel. It lands in the projection of the terminal bottom, enlarged by at most \(h\) at the **last** width. This proves
\[
 k_{\rm old}(u+v)\ge |I_{\rm first}(v)|+
             u_{\rm quotient}(u)-h_{\rm last}(u,v)
\]
when the old composite vanishes on the suffix. In the finite examples the correction is necessary.

At low height \(a\) and high height \(b\) the resulting overlap has leading term \((c-|B|)\ell l ab\), with \(\ell\) the time length and \(l\) the lower high frequency. That coefficient can be large. It cancels the area deficit in the staircase because both counts use the whole old slot modulo the bottom. Refining the time bands after \(c\) is known controls the oscillation error. The final pressure coefficient counts only the initial cells. When reassembling the refinements, a family of matching local lifts on distinct pieces might fail to come from the same bottom. Its cost is bounded by the colength of the joint image inside the sum of its projections. This step is b27pt:refine (`teams/27/period-terminal.tex`).

## A second difficulty with angular averages

A fixed angular rank identity need not hold on a rotation event of small measure. For the moving complementary partition at a given height and duration let
\[
 r=\sum_i |I_i|-|I|.
\]
It is nonnegative and increases under refinement at each state. A single fixed refinement of all possible unions bounds its expectation. The length of the sum of the quotient pieces is the whole quotient length minus \(r\). The corresponding correction to the sum of the \(h\)'s is \(r(u+v)-r(u)-r(v)\), of either sign. Thus one may run the staircase on the whole law before restricting the nonnegative error to the event. This gives b27pl:weighted (`teams/27/period-lifts.tex`). It replaces a generally unjustified conditional angular rank identity.

The local output at a short duration varies with the rotation. To use just full-law period estimates, keep one long duration including the zero-output states. For the narrow bottom image \(I'\subset I\), the projection \(I(D)/I'(D)\to I(s)/I'(s)\) is onto. This controls the short bottom discrepancy by the common long discrepancy even if the actual kernel has no surjective restriction. Only the finite set of rounded upper heights multiplies the adjustable crossing errors. The high directed coefficient and low rank deficits do not acquire that multiplier.

## Obtaining enough rank at the original width

The cheap low masks can be put in a log interval of length \(\log p_0\) for one fixed old prime \(p_0\). Use short subbands for the tape approximants and the entire period to count rank. At each height the actual image of a section on that period is large by an incoming radix comparison. The true generic rank dominates the measured image after payment for the direction from the specialized generic kernels to the actual ones. This proof does not identify the generic period kernel with an incoming radix image.

There is a useful feature of the finite penalty objective
\[
 J_w^Y(L)=\sup_Z\{d(Z)+w|Z|-L[Z:Y]\}.
\]
Joining \(Z\) to \(Y\) leaves the penalty unchanged. Relative to the score at \(b_0\), the score of that join at \(W=b_0+v\) rises by at least \(v|Y|-N(Y,b_0)\). At \(W-M_j\) one can compare the same witness with the two terms \(Z,Z+Y\) at \(W\), in proportions \(1-M_j/v,M_j/v\). The lower rank deficit is at most
\(M_jN(Y,b_0)/v\), plus the finite testing errors. This is b27pt:scalar (`teams/27/period-terminal.tex`). Initially I had required an extra upper pressure at the bottom for this estimate. The join calculation removes it.

Only the top needs the whole-period lower rank at the final height. For the bottom, one lower rank per height and individual upper ranks give the sum of all the positive individual deficits. To remove a discarded phase strip of final mass \(\rho\), upper-bound the lost top image by \(a_*\rho\) and use \(b_*(M-\rho)\) on the retained bottom. The net loss is \((a_*-b_*)\rho\). This allows choosing the initial partition before the size of either endpoint is known.

The total interval rank is a separate question. Its upper estimate follows by projecting a penalized top competitor to \(C/A\), and comparing the penalized bottom with competitors in \(B\). In addition to the two centered interval calls, only an upper tail on \(C/A\) at the covered price enters. There are finite supermodular examples in the checks where dropping this last term fails. The compensated ordinary point matrices in b16:oshift (`teams/16/ordinary-sections.tex`) supply the requisite coefficient inequalities at frequency one. They do not supply the simultaneous marked crossings there.

## The direct signed pressure

For one signed mask \(P\), a high subrectangle \(F\) is tested on \(T_*=A'/B'\) by the actual evaluation of the narrow top modulo the large bottom image on \(F\). The high reference \(R\) only needs one generic upper rank bound for the sum of the continued preimage and the large bottom, evaluated on a common \(P_0\). Use a minorant of the tapered profile if preferred. The actual image of the bottom has almost this rank by a common envelope period and a period at each shorter height. Subtract it once. On every \(X\) the resulting high penalty is at most \(D[X:R]\) plus the fixed error. Counting the error only once on each cell uses the same high test throughout its vertical steps.

On low steps the previous condition is used in the direction toward the actual kernel. Its determinant charge is at the bottom. The final condition at the suffix uses the opposite direction, and also pays for the top and a bottom rank deficit. The potential of the changing \(Z\) is its local colength to the fixed high test. Decrease in potential pays the loss at the suffix, since the specialized generic \(Z\) projects onto its own shorter reduction. Applying the determinant to successive pairs of whole preimages gives b27pt:pressure (`teams/27/period-terminal.tex`). The neutral join has nonpositive price. This avoids a comparison of the shifted pressure with a separately chosen ordinary optimizer. To use that result on the mixed interval one still needs its upper comparison with the actual unshifted preimages, as in b27sf:direct (`teams/27/signed-focus.tex`).

## Timing and the remaining input

The direct unmasked upper projection at the selected low position can be circular. Its lower trial may need a precision fixed only after the auxiliary widths are chosen, while those widths depend on the prime list at the selected position. The second translation in b27pt:later (`teams/27/period-terminal.tex`) freezes the first low mask as a fixed target and uses the original masked step at still later positions. This requires the old marked labels at the already translated positions and the two-height and coefficient comparisons on those further windows. Their positive frequency can be small. Its lower bound precedes the second suffix choice.

The unresolved joint realization concerns the original arithmetic data at these fixed requests. The original digit operations, matched labels, pressure witnesses, cheap translated cuts, phase tests and graph or interval preimages have to agree on repeated names. Neither the old scalar upper bound nor the rank identities on a second ordinary presentation ensure that agreement. A fixed earlier representative with no outgoing comparison needs its actual incidence errors. This remains a conditional numerical implication for the weak argument.
