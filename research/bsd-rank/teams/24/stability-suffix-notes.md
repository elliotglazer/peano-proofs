# Research notes on the digit-prime suffix

These notes accompany the starting-power proof (`teams/24/stability-suffix.tex`), the simultaneous digit evaluation (`teams/24/stability-radix.tex`) and the baseline comparison (`teams/24/stability-baseline.tex`). They continue the earlier [stability notes](stability-notes.md). I use \(T\) for high rank, \(T'\) for the rounded section width, \(J_1=T'/\beta\) for the block count, and \(J_{\rm win}\) for the much larger inverse log width of the high band.

## What has to be inverted

At block \(j\), impose zero in blocks \(1,\ldots,j-1\) on the actual masked solution. Evaluating that summand from the shorter section is multiplication by \(P^{k(j-1)}\) followed by evaluation in generic coordinates. The same expression at \(P\) kills the entire summand modulo \(P^k\) once \(j>1\). It cannot constrain the first remaining digit locally. This failure occurs already for the integer \(P\) modulo \(P\). An assertion of flatness, or of exact local images on all earlier blocks, cannot make that operation invertible.

I considered dividing the integer representatives satisfying all earlier congruences by the radix. A quotient-dependent division would need a new homomorphism on the cyclic labels along with a height comparison for its graph. It is also unnecessary. First take the generic preimage under the original map. Identify the section summand by its own integral radix matrix. The shorter section then evaluates into the generic inverse image of the twisted cut. Reduction preserves this containment. The only local residue subsequently required is the *shorter* evaluation modulo \(P^k\), and that equals its first component by the integer matrix.

This still leaves the inverse image of the cut. A bound for one power, iterated \(T/\beta\) times, is inadequate for the actual hierarchy. For example an available bound of order \(1/W\) can be multiplied by more than \(W^2\). The old sufficient test in stability-digits (`teams/24/stability-digits.tex`) explicitly charged that factor. I looked for a bound giving the entire width at once. Starting from a generic common cut with an arbitrary small rank defect per block can be misleading. On a cyclic permutation of length \(2n\), a coordinate half has one-step leakage \(1/(2n)\) but leakage \(1/2\) after \(n\) steps in normalized length.

## Why the price must be kept

The first comparison tried to apply the small-width proof directly to \(X+DX\), where \(D\) is a positive power with width cost \(\lambda\). The interval upper bound on all the whole cells is then about \((W+\lambda)\nu\). Dividing by \(T\) still leaves a fixed fraction of the whole slot when \(\lambda\) is comparable with \(T\). It does not detect a small extra piece on \(X\).

The repair is to perform the degree estimate on the actual grade. Pull each grade back through the dyadic power from its critical width and price the quotient by the length of the power cokernel outside the grade. There is room for all the width variation errors on the selected endpoint interval. The resulting sum is bounded by \(v L(Z)+C\) where \(Z=X+DX\) and \(v=W+\lambda\). The incidence proof now gives
\[
                    (T-v)L(Z)+d_v(Z)\le |n(Z)|+TE+C .
\]
At \(v\) of order \(T\), the positive \(d_v(Z)\) is vital.

With the graph of the power and target \(X\), the contribution of the existing \(X\) at the larger width has no useful lower gain. Reversing the choice of source and target resolves this. Compare the identity from \(W\) to \(v\), with \(X\) on the left and \(DX\) on the right. The right-hand price now includes the mandatory prefix loss of the actual translated component. Its lower bound is \(\lambda L(X)-\mathcal C(\lambda)\) on top of the old price. To see the size of the problem, take \(T=1000,W=10,\lambda=400,L(X)=1\). An inequality with right side \(T-W\) after dropping the gain would allow \(L(Z)\) as large as \(990/590\). Retaining the gain brings that number down to \(590/590\) before errors. This is a scalar check of the argument, not a counterexample within the station category.

There are two exact cancellations. The image deficit of the actual join on the remote bars has a positive sign in the lower degree estimate and an upper charge of the same size in \(|n(Z)|\). The two independent leakage terms of \(X\) and \(DX\) cost twice the original average in the penalty. Compare on each sample with the same translate of \(N+D_*N\), then average. The lower bound for \(2d_W(X)\) pays both. Varying the sampling rule on the two terms would lose this cancellation.

The estimate is strong enough over any fixed fraction below \(T-W\). I used eight parts to allow rounding and \(T'\le 2T\). The generic triangle inequality is evaluated on the original cut each time, so there is no multiplication by the number of digits. At the remote nodes the digit prime is a unit. Balance is supplied in *absolute* node length, which allows \([P^k_*N:N]\) alone and an error at most \(2[P^k_*N:N]/\beta\) after the power decomposition. For a mask known only to relative precision, the short list of parts avoids amplifying this error. The dyadic tests follow from the original uniform average by overlapping two translated intervals of indices. This also removes the separate comparison of the high cut with every sampled dyadic translate in the far-width price.

An actual canonical target has a simpler input list. Fine radial projector defects bound the missing pure parts in sum. The dyadic penalty is bounded by the sum of the generic losses for exponents \(1,2,4,\ldots\) up to the sampling range, multiplied by the sum of the hit durations. The digit prime requires just \(P^k\). The explicit price in b24:sufbudget lets the geometric construction be tested without asserting balance for every residue unit on every trial.

## The conductor at a ramified place

The local factorization is a product, whereas checking every separated tag computes an intersection. For a quadratic uniformizer with \(\pi^2=2\) at depth \(1/2\) and one digit, both branches have image \((\pi)\). The product vanishes and their intersection contains \(\pi\). Thus a same-depth check fails even before taking powers. Requiring all digits used in the proof of separation on the actual input is another difficulty. The field degree can be much larger than the permitted digit widths.

Write \(x=p-\Theta_g\), \(I_i=(\beta_i)\) and \(\gamma_i=\prod_{j\ne i}\beta_j\). On one branch the value of \(\gamma_i\) has valuation at most \(r\), the maximum local sum of valuations of pairwise differences from one uniformizer. The monic relation over the unramified part gives \(r\le 1+\log_p D\). This follows from the leading derivative term. Different derivative terms have distinct fractional valuations. I use a larger finite Vandermonde precision to justify the relation on each finite tuple of conjugates.

The separated branch calculation on known coefficients yields
\[
                        \Theta_{gr}=xw+\sum_i\gamma_i z_i .
\]
Taking a separate solution for each power \(I_i^m\) would seem to cost another factor \(m\). Instead raise this one identity to \(2m-1\). If a monomial lacks \(m\) copies of \(\beta_i\), it has used the \(i\)-th summand at least \(m\) times. Only one such index is possible. An element of the intersection supplies the missing power there, so multiplication by \(\Theta_{(2m-1)gr}\) sends the intersection into \((x^m)\). At \(2m-2\) two indices can each occur \(m-1\) times, so that particular counting proof fails. I have no optimality claim for the conductor itself.

Use longer duration on the mask signal, then exact cancellation down to the shorter depth in the canonical quotient. The digit count on the signal is \(m-1+\lceil H'/g\rceil\) for the increased depth \(H'\). The extra coefficient precision for separating the branches and preparing the test matrix is independent of the observations. In particular the local extension used for these computations cannot change the weights of a global height.

## One joint evaluation

Individual critical surjectivity is insufficient. Two copies of the identity from a line each fill a line, but their joint map has diagonal image. The ordinary test needs one common section input \(x\) and independent kernel inputs \(y_i\). Reveal the tuple of differences, then observe that the same residual \(x\) now carries the tags of every band on its own first-prime interval. These intervals are disjoint for each of the signed lists separately. The weighted first-sensor depth is the sum of their contributions. A single residual entropy bound suffices since \(x\) and the revealed differences recover the entire tuple. The primes used here can be very large, but they belong to the finite ordinary comparison before choosing the graph.

For the radix matrix, recording the successive lift indices at a fixed sum costs at most \(J_1(\Delta+\log 2)\) per wire before normalization, with \(\Delta\) the log alphabet enlargement. The rank comparison is one test on the integer tuple. No additive splitting of a Witt rectangle into consecutive vertical blocks was assumed. The inverse used on sections comes from the transposed graph of an isomorphism of neutral objects.

I checked the height discount separately because the general upper bound by \(e_{16}\) times rank does not let one drop a factor \(1/e_{15}\). The first projection inequality bounds both heights by the input height. Each cut here is obtained by membership, linear equations and projection in a bounded number of stages. To obtain block \(j\), include the preceding zero coordinates as equations in the original product. Recursively copying all previous kernel witnesses could cost far more than the available bound. The full preimage prices have the fixed kernel denominators plus the negative input degrees. Nonnegative layer weights give the same estimate in sum for the actual rebates.

## The comparator problem

I first tried applying the signed degree inequality with the baseline as competitor and its low returns as masks. A near-optimality comparison would then force small leakage of the high projected baseline into the quotient by each low projected return. This gives only one direction. A low projected return might still be too large. A height estimate alone can allow such a discrepancy at a single digit prime.

The simpler high observation is that a single section cut \(C\) of matching width which evaluates into \(G\) also evaluates into \(G\) on every isolated block, up to the loss for its scalar. Thus every unmasked grade contains almost all of \(C\), and their average mass gives the other direction. This suffices directly for the section comparator \(X\).

For the low return I considered filling an entire shell by adding complementary low stations with the same return proportions. Instead one can use the auxiliary high comparison already available. Let \(\sigma=\beta/L\) on the digit grid. Take a single smaller section return \(R\) and form \(C_q\) from \(q\) copies via the integer radix, where \(q=\lfloor m/k_0\rfloor-1\). The rounded width \(w=q\sigma\) leaves between \(\sigma\) and \(2\sigma\) of vertical slack. A fixed depth could still exceed this margin, so slice the bar horizontally first. On each short slice there is a projection to all \(qk_0\) digits. The high comparison at width \(w\) bounds the actual local image below on each radial prefix. The horizontal transitions make the bounds additive over slices. Using only whole blocks of width \(\beta\) could lose order \(\beta\) before division by that same number.

To upper bound the reduced low return, take the generic sum \(Z\) of its critical section image and the low image of \(C_q\). Evaluate the direct sum of the two section cuts on the low slot at width \(W\). Both section cuts evaluate into the same high cut up to their prefix losses. Once again the expense of the discrepancy in the image of the sum cancels in the incidence estimate. This forces \(L(Z)\) at most \(z\nu\) plus the explicit errors. Lower estimates on the initial radial intervals and right-endpoint summation then bound the actual rank of \(Z\). Its reduction has barely more room than either the actual image of \(C_q\) or the reduction of the low critical image. Projecting both onto the prescribed \(k\) digits leaves precisely the first \(L\) factors on the smaller-section side. This comparison uses no low scalar invariance on the baseline itself.

The numerator \(H_N(a(B)+a(C_q))\) is important. The high generic errors are multiplied by the sum of the actual durations before division by \(T-W\). Mere closeness at the last coarse scale cannot justify discarding them. On the other hand the required prefix inputs are now finite generic statements on the chosen graph. They do not include equality of the specialized images to be proved.

Finally the two low baselines may agree only approximately in first distance. In the Huber inequality the two shifted inclusions are used at each own baseline. Move the affine comparison to one common baseline by the hinge triangle inequality and the excess square by the intersection formula. The resulting term is \(\widehat n_i r_i(1+u_i D_0)\). The finite checks contain examples on a binary plane where omitting the correction to the square would fail. The high unmasked baseline and both low projected baselines are kept distinct until this step.

## Why the critical tuple can be dropped

After deriving the simultaneous reveal I looked for a way to remove that extra ordinary demand. The comparison uses generic surjectivity to identify the degree of the sum of the image and the prescribed cuts with the whole degree. The high projection is already onto at the single critical station. A first thought was to pay for failure of joint surjectivity by its rank defect. The defect is at most the total low rank, which is small compared with \(T\). But simply multiplying by the total remote bar durations before division by \(T\) could be much too large.

Let \(Z=f(S)+B'\) be the actual generic sum. I first considered the quotient \(V/Z\). The problem is to relate its degree to the colength at the nodes. The cleaner quantity on the subspace side is
\[
                       d(Z)-|D\bar Z|,
\]
where \(D\) is the vector of differences on the nodes. The graph rebate \(\Gamma\) cancels as before, since only the image of \(D\) on the actual sum occurs. Project \(Z\) to the high slot, then grade its kernel by the low coordinates, with successive images \(J_i\). The two inequalities now required are
\[
 d(Z)+\Gamma'\le d(V_H)+\sum_i d(J_i),\qquad
 |D\bar Z|+\Gamma'\ge \sum_i |n_i(J_i)|.
\]
The second follows by taking the reduced successive kernels. The first coordinates are zero on them and the high part has disappeared. Thus the same projection deficits enter with opposite signs after subtraction. The difference \(d(J_i)-|n_i(J_i)|\) is exactly what the estimate retaining the grade price controls. Apply it at \(v=T'\). Although \(T-v\le0\), its negative part times the whole reciprocal rank is tiny after division by \(T\). This is a second use of the retained-price calculation, independent of the large-power application.

I checked the two payments in a model where reduction replaces a subspace by its initial space in the first and second column degrees. This preserves lengths, inclusions and the indicated coordinate maps, while it can lose ranks in both a join and a projection. Take three binary planes with the common section embedded diagonally, all choices of one cut on each of the three factors, and every pair of linear maps applied to the two differences. Omitting the graph payment or the low projection payment fails separately at the extreme degree bounds. A direct sum of two witnesses has both defects positive at the same time. This is an algebraic stress test of the estimates with given degree comparisons.

The other extra ordinary test, the full radix tuple rank, also has a local replacement. At each width \(j\beta\) take its own matching read. Multiplication by \(P^k\) from \((j-1)k\) to \(jk\) digits fills the kernel of truncation to the first \(k\) digits. The remaining section maps onto those \(k\) digits by its matching read. Consequently the two-section sum is onto on the bar and thus generically. This uses a map from the *section* into the larger rectangle. It does not give a lift homomorphism from the smaller digit ring. In the resulting shorter proof (`teams/24/stability-image.tex`) the original joint graph and matching reads remain mandatory. No new joint ordinary entropy estimate is needed for them beyond the individual arrows and the prescribed local tests.
