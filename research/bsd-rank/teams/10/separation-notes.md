# Comparison tensors and separation

These are mathematical notes for `teams/10/separation.tex`. The references to I are to the accompanying manuscript in the source register (`SOURCES.md`).

## Why the prescribed price is available

Give each request its own type of extra leg. This distinction matters even for equal dimensions and locations. Otherwise the permutation group could exchange extra legs of different prescribed tensors without permuting identical copies. Inverse ordinary permutations would then have no reason to produce the marked sum.

At distance \(a\) place all ordinary indices of \(P_l\) at \(0,-ae\). For each type in any word in these arrays we have a tensor power. Permuting the extra ends equals inverse permutation of all ordinary ends. The group index can be read at both marks. Thus the complete group sum comes from the unpermuted product times a diagonal of value \(a\log|\Pi|\). Subtract this amount and use copying for the reverse inequality. Singleton tests would miss the whole issue since a single extra letter has trivial permutation group.

The first branch of each test and each main summand includes every matrix unit at score \(-M\). Selecting and raising those columns costs \(M\). Every column of \(P_l\) can be generated from the units for free since all scores are nonpositive. If \(r\) is its row count, the joint cap for the extra identity is
\[
 p((P_l)_a)+M-a\log r .
\]
The ordinary excess lies in \([0,M]\), independent of the largest strike. The ordinary row identity factors out after the forward conversion, giving the subtraction \(a\log r\). The reverse conversion proves the upper excess bound. This survives a change to integral unimodular columns by extending the filtration one primitive vector at a time modulo the preceding integral frame. Use the full filtration of center slices on rows times transverse letters.

Use all \(A_{g,s}=B_k*(gB_k-s)\) and \(G=B_D*(\tau B_D-H)\), choosing the row count to be \(D\) times the product of all block sizes and fraction denominators. Each block multiplicity is a multiple of \(D\). In the tests a repetition index permits the same transposition of the two indices of size \(D\) on all retained wires.

## Two orders of taking limits

Use \(q_a^c(T)=c_a(T_a)-a\log r\), with both distances the same. Only the two marks enter its row sum formula, so
\[
 q_a^c(\oplus_i T_i)=a\log\sum_i\rho_i e^{q_a^c(T_i)/a}.
\]
Removing the common layout offset gives an error from the mean at most \(4B^2/a\) for \(a\ge2B\). There is no amplification by the smallest row fraction. At these component distances \(q_a^c(P)=q_a(P)\) exactly. A single cofinal arithmetic cluster keeps every power and test simultaneously. This proves the desired dominance and equality before any metric regularization.

One can retain exact extensivity and order at a finite distance by replacing \(rq\) by \(ar(e^{(q-b)/a}-1)\) with \(b\) the offset. Products and shifts are then multiplicative in the positive quantity \(r e^{(q-b)/a}\). The equation-row subtraction telescopes exactly. The linearization error after a grade is bounded by \(2B^2(2|E|+|F|)/(a|F|)\), so small output proportions do matter there.

In I, Section 4.44, one can instead fix row distance \(J\) while the marking distance grows. The upper and lower shears move a row endpoint across an auxiliary identity. Opposite center scores cancel the linear term of the latter. This gives \(8B^2/J\) for any ratio of distances. To shorten the marks use independent digits of a permutation in decreasing order of conversion cost. Changing one digit changes destinations at at most three inputs of no higher cost. Freeze the digit inside the permutation, leaving both copies in the marks. It becomes an independent wire after at most two conversions at each affected input. The error is \(8(6B)^2/J\) per digit. Thus the two procedures agree with tolerance \((8+288|\mathcal L|)B^2/J\). Identity prices are unchanged by shortening.

## Ordinary rows without spanning center slices

A direct application of the endpoint shear to an ordinary switch is invalid. Its center columns may fail to span the rows times the transverse alphabet. Moving all transverse legs to zero gives a fixed error and cannot give a modulus for the row limit.

Insert a dummy center and append all units at score \(-Q\). Let \(D\) be the product of the old nonrow dimensions. Row independence gives a joint linear map sending row \(j\) to \(\sum_v e_{(j,v)}\otimes e_v\). Expand in the \(D^2\) matrix units of the old column space, each a product of local ones. Supply a diagonal tagged by the identity or one of these terms. Give each nonidentity tag score \(-Q\) at the center and \(2S_i\) on old leg \(i\), where \(S_i\) bounds the absolute scores there. Every local map has nonpositive cost. Putting the entire score compensation at zero would fail since a matrix at a different leg could still have positive cost.

With \(C=2\sum_i S_i\) and \(w\) the span of the old transverse points and zero, the total cost is \(w\log(1+D^2 e^{(C-Q)/w})\), zero at \(w=0\) for \(Q>C\). The appended units give the conversion for the shear at cost \(Q\). Thus
\[
 0\le q_J(T)-q_H(T)\le 8Q^2/J+w^2D^2/(Q-C),\qquad H\ge J>0.
\]
Choose \(Q\) before \(J\). For row scores of absolute bound \(U\), convexity of \(q_J(T,tu)-t\bar u\) between \(-N,0,N\) gives \(2K_1/N+4NU^2/J\) for \(J\ge2NU\). This avoids requiring a cut for a monotone sequence in the weak arithmetic proof.

## A proof of the exterior law needed for the wire

The external exterior-power theorem in the ordinary proof would have been a serious extra arithmetic dependency. Its one-row case suffices. For \(n\) colors and a list \(A\) of point-intercept pairs, use determinant sectors and maximize the unscored price plus the scores at fixed counts. Normalize by \(n\). Such sectors have a useful advantage over the whole signed tensor. A reordering of columns changes each sector by a constant sign. Without the counts one can pay for nonlocal sign corrections repeatedly.

The key finite inequality is
\[
 F_n(A,B,C)+F_n(B)
 \le F_n(A,B)+F_n(B,C)+w|B|\log(n+1)/n.
\]
Give the first two lists on the right independent rows, shear the second row into the first, and subtract the first copy of each common column from its second copy. This subtraction on determinant minors is local on the pair of subset alphabets. Prescribing a total of \(n\) colors on the second \(B\) columns forces all \(C\) columns to contribute only to the first row. One must still sum over initial splittings of each common column count. The number is at most \((n+1)^{|B|}\). Treating the two \(B\)'s as already separately prescribed would omit this logarithmic error. I checked the signs including cases of zero minors.

On the profile \(h_A(z)=\max_i(t_i+x_i\cdot z)\), adding a hinge is taking the union of the list and one translate. Subadditivity gives the upper bound. For the lower bound take \(k\) successive translates and use the preceding inequality to bound each increment from above by the first plus its explicit error. The endpoints of just one column give \(k\) times the single-hinge price. Choose \(k\) first, then \(n\). The binomial sector maximum for a hinge differs from \(|x|\log(1+e^{t/|x|})\) by at most \(|x|\log(n+1)/n\).

A difference of sums of hinges suffices to approximate a finite maximum of affine functions. An unrestricted polynomial approximation on a large square can have enormous exterior slopes. It is unsafe to multiply such a slope by an exponential tail and assume the resulting error vanishes. I used the reflected periodic extension on a box of radius \(R\). Convolving in each direction with the nonnegative Fejér kernel of order \(m=R^4\) costs \(O(1/R)\) in sup norm. Approximate each trigonometric term along its one direction by a piecewise linear function constant outside the interval of interest. The resulting global Lipschitz bound is \(O(m^3)\). Exterior error is then dominated by a sum of four hinges at distance \(R\) with limiting expectation \(O(R^{12}e^{-R})\).

For the common distribution, at every finite \(N\) take \(U_N=2\sum_{j\le N}E_j/j^2\) and \(Z_N=\sqrt{U_N}(G_1,G_2)\). A unit projection is a sum of independent Laplace variables with scale \(1/j\). Indeed a normal of variance \(2E\) has the law of \(ab+cd\) for four independent standard normals, and rotating each pair gives a difference of two exponentials. By exponential spacings the projection is a difference of two maxima of \(N\) exponentials. A maximum has the law of \(-\log(1-e^{-E/N})\), within \(E/N\) of \(\log N-\log E\). This gives an explicit \(2/N\) mean absolute coupling error against the logistic distribution for each unit projection. No joint coupling to separate logistic variables is used. This replaces an infinite product of transforms.

The common variance is critical at the hub. With \(a=\log(4d-1)\) restrict to \(X_N<-a\). Dividing by the target event probability, the density bound is \(2\min(1,\sqrt u/a)e^{-(u-a)^2/(2u)}\). The second moment of \(\sqrt u-\sqrt a\) is at most \(320\) by splitting at \(a/2,2a\). Thus the positive-part comparison with \(\sqrt{\log d}\,G\) costs at most \(40w\), uniformly in the strike. The balanced-halves induction costs \(18wk(k-1)\) for \(k\) colors departing. Averaging at binomial mean \(1/4\), adding the sign exchange and entropy charges, and dividing by the mean gives a total below \(53w\). The paper states \(100w\) for slack.

## Joint profiles

Use the ordinary plane already coupled to local prices by (4.79). For rational \(T\) with denominator \(d\), apply (4.79) at one place to \(dT\). The mean deficit is bounded by \(\log\|dT\|_2/(tn_v)\). Undo the denominator, divide by \(s\), and repeat on the sectors at power \(k\). Each integral sector norm is at most \(\|dT\|_2^k\). Choose \(k\) for the histogram error before taking the inner \(t\) limit. Include all permutation sums of whole constant words. Minimize on constants first, since separate extensions can otherwise select different prices.

To pass from split averages to support points put \(R=(X-Y)_+\) and \(m=\mu R\). If \(R\le B\) and \(m>\alpha B\), use the component with density \(R/m\) at weight \(\alpha\), keeping the complement. Its excess is \(\mu(R^2)/m\ge m\). A uniform excess bound \(e\) on these components gives \(m\le\max(\alpha B,e)\). Let \(\alpha\) decrease after the required inner limits. A nonnegative continuous observable of mean zero vanishes on the support by the cylinder test. This avoids selecting positive atoms.

The pressure reduction still needs (4.133) including arbitrary two-component splits and the isolated observation and increment rules in a common arithmetic realization. The box calculation uses \(2s^2=n^3M_nN/\lambda^2\) before dividing the charges. For matrices the tilt error is at most \(15F^2G_*/J^2\) for each pattern, independently of other members of the list.

## Weaker arithmetic

Minimize only the sum of excesses on the finite displayed test list to an assigned grid width. Weak König's lemma with collection gives feasibility by a closed tree. The first feasible grid index uses the least-number principle for a first-level universal arithmetic test relative to the table. Collect strict near-maximizing words for distinguished coordinates and combine them by taking common powers. For the tagged lower bound, project a repeated sum to a histogram and sort it reversibly inside the marked words. Use the original branch witnesses repeated to a common exponent. No new minimization over subsequently constructed histograms is needed.

Print the rounded answers with slack in every test. All bounds allow a single large distance after the finite list has been specified. The output is a universal-existential assertion with primitive recursive verification. The conservation used for this assertion gives no infinite choice principle in \(\mathsf I\Sigma_1\).



