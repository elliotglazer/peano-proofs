# Sign transfer research notes

The target is GT Theorem 5.4 on the numerical mask family. I traced the
proof backwards from the sign to see which parts of the stronger comparison
are essential.

## Reading the lower and upper bounds backwards

At a fixed history and candidate let \(E_0,E_-,E_Y,E_R\) denote actual
increments minus forecasts, averaged over the prefix index. Use the
predictions in AH1 10036–10047 and 12173–12201, with the small perturbation
of the mixed and reversed distances included in the error bounds.
The important sign is the minus on the last bracket in AH1 (10.19).
Independence identifies that bracket with \(T+E_Y-E_0\).
The neutral substitution and marker charge give
\(B+\Omega+E_--E_0\) as an upper bound for the weighted loss.
The old and small places give \(B+\Xi-\sigma(E_Y-E_0)\) below,
where \(\sigma\) is the small-place weight. The two occurrences of the
large term \(B\) cancel at that candidate. This leaves
\[
             \Xi-\Omega\le E_-+\sigma E_Y-(1+\sigma)E_0
\]
up to the common error. Only a lower bound on the forward pure test at
\(h^0\) is needed. A reverse test at \(h^-\) serves the stronger question
of calibrating one candidate simultaneously for both endpoint lists.

There is no need to infer a lower bound on every forward candidate from
the reverse test. The reverse experiment gives
\(-\operatorname{av}E_0\le\operatorname{av}E_R+\eta\).
The two averages are over exactly the same set of \(G^2\) candidates at
one node. A positive and a negative excess can trade between candidates.
A candidate chosen to optimize just a reverse term can therefore give
a poor forward value.

Start with the whole history tree of AH1 12405–12445. The identity
successor is a reference and the three actual outgoing steps are
pure \(h^-\), mixed \(h^0\), reverse \(h^0\). The identity contributes a
lower bound because deleting an instruction can only raise its
marker-adjusted value by a negligible amount. The change in full-word
discrepancy, multiplied by \(2n\), is consequently an upper bound on
the excess for each of the three actual steps. Their coefficients in
the averaged sign are \(1,\sigma,1+\sigma\). Dividing by
\(\Lambda=2(1+\sigma)\) gives a fixed probability law. Under uniform
averaging over candidates and this fixed law over extensions, each
interior discrepancy occurs with exactly opposite coefficients in
successive levels. This yields a bound \(4n\Lambda B_G/G\), using only
the root and terminal discrepancy bounds. The construction does not
iterate any choices of a price table. It can be used even in the
presence of adverse ties on every history score.

The first numerical implementation of the tree test confused the
denominator \(A=G^2\) of a candidate average with the denominator
\(L_0=A\Lambda\) of the transition. The integer numerator of the
candidate sum at depth \(g\) in the full denominator \(L_0^G\) has
factor \(\Lambda L_0^{G-g-1}\) times the incoming numerator. Correcting
this factor made the exact root versus terminal identity hold for
nonconstant signed errors, including nodes whose forward errors cancel
only after taking the average. The final average over levels divides by
\(G\) as a separate operation.

## Local failure modes

* In the reserve calculation an intermediate probe costs at least
  \(\Pi_v-K_L+W(Z')-W(Z)\) by the full extension shortfall. Replacing
  the positive base by the geometric base in the mixed inequality can
  invalidate the bound. For example take \(C(Z)=10\), \(W(Z)=8\),
  \(K_L=\Pi_v=5\), \(W(Z')=13\). The full extension has no deficit,
  yet a mixed increment of \(13\) gives only \(3\) after subtracting
  \(C(Z)\). Carrying \(W(Z)\) on both sides cancels it. It is enough
  to compare the extended reserve from below using the single-place
  fee and to telescope the geometric extension. This example concerns
  the isolated local inequality before imposing that fee.
* In the reverse experiment the midpoint reserve appears with signs
  \(+1\) and \(-1\) in the midpoint and the short increase. The basal
  tests cancel as well. The two remaining lower bounds concern only
  the midpoint on \(X\) and the fully increased midpoint on \(Z\).
  It is essential that each candidate sees the same reserve, including
  the earlier markers and all other-position factors in the priming.
  The auxiliary prime tests use literal reductions on the common
  \(p_*\) price. The split tile proof permits their lifts to depend on
  all residues, so an increased frame need not increase the counted
  digit alphabet.
* The common probe for the small places is the image with its
  prefix multiplier. A saturation can alter the determinant index.
  Meet it on the two inputs in the universal finite quotient, transfer
  by subtraction and bound the shortfall before passing to means.
  The comparison never requests an average chosen meet.
* Extra pole places in the substitution are an entirely separate
  issue. An unweighted error per place can dominate the target.
  Compare the original and contracted tests at a common positive
  entry. The pole error then has the factor \(z_p\) before summation.

## Ordinary choices and the sign

A possible hidden choice problem is picking a common weighted list for
a variable number of different tensors at different positive charges.
Working at one common extension and one physical rear radius resolves
the field issue. A missing coefficient in tensor multiplicities would
be serious. A pair of normalized ordinary losses \((-2,1)\) with
charges \(1/7,2/3\) has negative unscaled sum and positive physical
sum. Clear the products of the normal coefficients and the charges.
An integer table of preassigned normals now supplies all support
inequalities needed at finite precision.

The averaging argument in the proof keeps the positive coordinates of
the cumulative rounded violations as the next normal. The rounding
makes this a bounded recursion on an existing table. If the normals
were chosen adaptively by fresh real existence assertions, the
resulting dependence could exceed an available induction scheme.
Preparing the full integer box first avoids that step. For the closed
version, shorten rational approximants on each finite sublist and
retain the whole finite vector of means, including place restrictions.
This also explains why the number of entries used in inner ordinary
calculations need not be uniform as the tolerances decrease.

For the sign alone I found no use of individual pure-tap identification
after the entrywise operations have been eliminated. The fresh
convolution lower bound uses domination on the same integral spliced
body. The two-variable deletion argument, short sweep and marker growth
use mean lower bounds and entrywise upper bounds. All remaining
product-formula comparisons can keep the full weighted lists, with
conditional tower weights on the common extension. If stronger
individual pure-tap equalities are retained for use elsewhere, perform
the deletion after the common subtractions and elimination of auxiliary
prices. No such bound holds on arbitrary unadjusted prices.
