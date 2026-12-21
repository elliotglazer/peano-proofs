# Working notes on rank perturbation and one-sided prefix comparisons

## The problem at a jump

The PA construction has two logically different uses of the extra rank reward. In the limiting argument it picks a name for the largest optimizer, including directions whose marginal degree is exactly zero. In the finite return proof it orders a finite set of prefixes, supplies slope inequalities on both sides and makes the choices reusable. Only the second set of properties is needed in the propagation and alignment computations.

I first tried bounding the right secant by the derivative at zero with a rate depending on the width. This fails already for an ambient line of degree \(-t\) at base strike zero. At every \(r>t\) the price secant is \(1-t/r\), while the limiting rank is zero. One can make the discrepancy persist through any preassigned finite list. It is important to keep the order of quantifiers. For a requested finite continuation one may first choose a sufficiently stable interval of positive perturbations. One cannot certify the entire infinite tail with this bound.

The direct replacement at zero is directed. Given two perturbations \(s>r\), the lost rank of an earlier witness outside a later one times \(s-r\) is charged to the two objective deficits. This works on a meet and join supplied after witness selection. An unperturbed optimum may have much smaller rank than the perturbed one. Nothing in the forward estimate needs the reverse comparison to every unperturbed optimum.

## Making one choice count for many comparisons

I used a descending ladder and the secants \(v(t)=(H(t)-H(0))/t\) on each row, summing their drops after dividing by each row's tolerance. The admissible lengths can be geometric or chosen from a fixed primitive recursive challenge. The sum of all normalized drops over the ladder is bounded by the sum of the normalized widths. A common small drop gives a common perturbation interval for all rows.

The naïve upper bound on a join at \(c\) loses \(C s/c\) from replacing a perturbed witness by its unperturbed value. It would force a very long geometric separation. The useful identity keeps the meet deficit at the smaller perturbation and the join deficit at the larger one. At \(a\le r\le s\le c/2\) the join rank is bounded by
\[
 v(c)+\frac{s}{c-s}(v(c)-v(s))+\epsilon_s(X+Y)/(c-s)
\]
and the meet rank is bounded below by \(v(r)-\epsilon_r(X\cap Y)/r\). The two new deficits sum to at most the two old deficits. Hence a factor two of slack below \(c\) suffices, however small \(a/c\) is. This also gives rank estimates on a later numerical table by comparing two increments. Two tables can each put their optimal line on a different axis of a plane while preserving all scalar calls. Actual intersections therefore require their own transfer.

## Small ranks and mesh endpoints

The cost of a single bad quotient can vanish in ambient units. On the lattice scaled by two in the last direction only, a last quotient of slope \(-\log 2\) persists at rank \(1/n\) while the whole objective deficit at coefficient \(1/4\) tends to zero. Dividing the coarse external error by that rank is unsound.

On an actual finite lattice the search box for all competitors is already available from exterior heights. The new precision can be requested after the ambient rank unit \(q\) is known. A search with deficit at most \(r q\) forces every positive quotient to lose at most \(r\) per rank and forces nesting at wider strike gaps. The common interval shows the sharpened choice stays close to the preassigned numerical argument. This is an internal search on the chosen lattice. It requires no earlier geometric error to be \(o(q)\).

I kept two conventions. A positive tilt at the displayed strike includes zero and gives the directed comparison to any later competitor at that strike. For exact lower slope bounds I used the slightly earlier base \(Rx-h\) and perturbed back by less than \(h/2\). A finer mesh pays for the \(h\) lost on the upper side. The fixed zero bottom is allowed because the detector needs only an upper slope of at most \(-2\sigma RW\) there at the positive return strike. The two endpoints of an approximately neutral lattice are a different problem. The full space may have a very negative last quotient even when almost neutral in total. Two more optimizations at \(-h\) and \(Rw+h\) remove these endpoint errors in rank at cost \(B/h\) and \(P/h\). No test divides the external errors \(B,P\) by \(q\).

## Correction before packet restriction

The correct comparison spaces are the two full prefix factors and the output quotient tensored with the entire second factor. I initially considered restricting the source at once. A long primitive vector in the neutral Euclidean plane has arbitrarily negative slope. A slope bound on quotients of the full space gives no such bound on this subline.

Replacing the first output prefix alone does not remove a positive tail of the second factor. Adding the second strip \(D_1\otimes A_2^-\) fixes this. The remaining quotient is the tensor of the two good suffixes. The two strips can be discarded again in the rank estimate, including after intersection with the packet.

The useful tensor input over the rationals concerns only extremes. The small-vector box proof on one sublattice and the determinant estimate on the two minimal supports give a loss per rank bounded by \(\log(2\sqrt{mn})/K\). Apply this to the dual for the lower slope. This avoids constructing slope distributions for the realized numerical objects. It requires the induced product norms, or a degree comparison covering the specific quotient and subcut used in the correction.

The pencil calculation has three degree comparisons. The injection from the uncorrected quotient bounds the degree of the preimage from below, the restriction on its intersection with the ordinary target prefix bounds that intersection from above, and the full-source quotient comparison uses the forward budget. Only after these comparisons is the packet imposed. The rank error between the displayed and sharpened inputs is spent once, while the target error is spent once per row. No limiting argument in the number of pencil coefficients is used.

The first-hit index need not survive a rank perturbation. I therefore fix the hit on the displayed list and repeat that list when measuring the target rank. For propagation, earlier target versus later tabulated strike costs at most \(2\chi\) of the next width, by comparison with the same sharp chain. The mean can be transferred to the displayed list by rank alone. The alignment row uses the first point before the hit or the zero convention, and its rank bound follows without any continuity of first-hit time.

## A second route that needs no rank unit

A useful consequence of the common interval is a quantitative bound for a completely new challenger \(V\),
\[
 \Delta(V,Y)/w \le 3\chi/4 + (H(a)-S(V))/(a w).
\]
This cancels a linear penalty in a proposed observation. The reading of a rank intersection can be taken as the increment of a single positive intersection tilt at the same coefficient \(a\). This is also why a later optimizer need not be transported by a selected graph.

For propagation the two inequalities with the diagonal product contain the same intermediate rank. Eliminating it leaves only \(\alpha z_j/(8L_0)\le256 z_{j+1}\) up to the specified error. Each \(z_j\) has a positive one-position reading on the current packet. One may choose a different label for each trial if all the successive inequalities for that trial hold. The use of one detector across all trials is a sufficient way to obtain these inequalities in a reference proof. The numerical criterion itself needs only the inequalities, the initial packet rank and the terminal zero. The mean follows by summing value increments at the common right perturbation. The explicit comparison of neighboring coefficients supplies directed order without a smallest positive rank.

For alignment the mixed gap is a product of rank fractions minus a positive incidence. Thus one only needs a lower bound on the positive incidence price. A first attempt included a joint subspace search in the product. It can be split completely for a proposed rank witness \(C\subseteq J\). Given supports \(E,F\) with \(C\subseteq E\otimes F\), the loss of \(C\) outside any \(X\otimes Z\) is at most \(w[E:X]+m[F:Z]\). Deduct the two ordinary optimizer deficits and optimize each argument separately. In the reverse direction take \(C=(X\otimes Z)\cap J\), then contract with opposite coordinate functionals to get supports inside \(X,Z\). This proves the two exact formulas in b04:ppfactor. A certification only needs one such \(C\), its rank, its two containments and two positive one-position lower readings. The price on each missing rank is \(a\) itself.

This final rank witness remains substantive. Permuting a single tensor line serving as the kernel in a plane product changes its intersection rank while leaving all the separate factor experiments unchanged. An actual reduction must prove the simultaneous fixed-kernel incidence or provide the alternative correction estimates. No conclusion in these notes identifies arbitrary separately assembled numerical products.
