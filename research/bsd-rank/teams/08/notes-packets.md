# Working notes on the terminal inequality and high binary positions

These calculations accompany `teams/08/packets.tex` and
`teams/08/boost.tex`. The local period calculation has its own
[notes](notes-periods.md).

## Why the matrix test has to stay in the problem

The selected Gaussian packet has no matrix. It is tempting to
derive its new upper height in isolation and keep the old upper
height for every other input. In the definition of a feasible
height this fails to check the charge when another packet with
matrix observations is added. The excess on the combined list
is a single comparison of global and local pressures. It need
not split as the original excesses.

I used the whole matrix selection proof in the common calendar.
A gauge can be rounded before extracting the maximizing
sector, with logarithmic denominator at most the endpoint
weight increase times the size. The inverse uses the same
bound along each path. A label-dependent change on the tap
side would be a problem because there is no label there.
The rear side has a whole-label record and can use block
matrices. Column reductions and restrictions in the matrix
argument leave both these facts intact.

There is a finite counting issue for selected degree
histograms. Counting all types by raising the power to the
alphabet size is legitimate for the matrix indices at fixed
temperature. It does not directly cover the unbounded
polynomial indices. On repeating a witness with total degree
$D$ exactly $n$ times, partition $nD$ by recording all
counts through $\lceil\sqrt{nD}\rceil$ and listing the larger
entries. This costs $O(\sqrt{nD}\log(2+nD))$ in log count.
Fix the original witness first. Then the count divided by $n$
goes to zero even for an internal finite list of legs.

## Relative entropy and the order of the dates

The global cost of moving a histogram from the forward
holding is bounded by its Shannon entropy times the axial
distance. Subtracting the endpoint score gives the entropy
of this histogram relative to its geometric optimum, with
sign reversed. On a product at the pure input date the
reference increment is exactly the sum of the optimum
values after subtracting the isolated baselines. The
other additions can be deleted there by the last-edge rule
in the fixed-date construction (`teams/01/packets.tex`).
A later displacement can perturb the raw value by a large
amount. Only its quotient by the earlier date is negligible.
This is why the relative entropy estimate belongs at removal
of the earlier date.

Convergence in total variation cannot by itself control
the weighted polynomial tails. A tiny mass at distance $M^3$
gives a large contribution to a quadratic function even if
its first moment is bounded. I truncated the gauge before
the sector choice, extending by identity off the block.
A discarded output then costs a fixed polynomial in the
cutoff plus a linear function of the total degrees. Tilting
by half the endpoint exponent on a tail bounds the needed
first moment by
$2(D(\pi\Vert\gamma)+2e^{-aM/2})/a$.
The cutoff is kept fixed until after the ordered limits.


## Isolated terminal groups

The ordinary cap for a translated marker has an expensive
term $\log B/(2p)$ on the primary band. In the terminal
calculation the first transformed reading is $b-x/B$.
Its normalized norm is $(1+O(e^{-g}))\tau/B$ and the
retained output degrees have the original exponential
means. The Gaussian term for scale $\tau/B$ is exactly the
one missing from the ordinary cap. This cancellation is
place by place except for the last summation of weights.

For a wire of degree $h$ the final tap polynomial is
$[z(z-1)]^hP_i(z)$ with $P_0=1-z$, $P_1=z$. At $z=b+w$
the coefficient of $w^h$ is $(2b-1)^hP_i(b)$. Multiplying
by the same sign at the rear gives the bit. Lower coefficients
are zero. Matching histograms forces all the equality cases
at once. For the first sensor the output score is counted
at $2h+1$ even if a monomial of smaller degree is chosen.
The resulting score difference from the wire is exactly
$-l/T$ per bit.

The score cutoff is imposed at the midpoint. Cutting incoming
degrees instead could remove the cancellations that make the
Gaussian coefficient estimate work. After telescoping in
the date order, each discarded term has a first bad group.
Its margin pays for all the remaining groups. The source
with the corresponding suffix uses a new observation on
the primary signal just beyond its original octave. In
the two outside strips the height is $O(l\eta p)$ and
the width $O(\eta p)$, giving $O(l\eta^2)$ in pressure.
Keeping inner strips of the same order avoids taking a
pointwise limit next to the old endpoints.

For the arithmetic approximation I kept the old row and
column indices unchanged in each summand. Once the old indices
outside the omitted terminals are fixed, the omitted string
is unique, with one original coefficient $c_\iota$. The
extra sensor factors multiply it. Thus the rounding error
in that entire block can be made at most $E|c_\iota|$.
A bound by a uniform absolute error followed by counting
the old blocks would require control of the growing matrix
dimensions and the degree alphabets at a different stage of
the limits. Squaring and adding the relative errors gives
exactly $E$ times the old norm.

The global sum bound is needed in the reverse direction.
After subtracting the approximations I write the old target
as the remaining tensor plus the approximations. Their
global rates are strictly below its benchmark. This forces
the remaining tensor to have nearly full rate. The direct
sum bound at the finite places goes in the other direction.
The places over two must be included for all the denominators.


## The closure condition at a shared date

If a preexisting stock has a reserved date in common with a
new marker, deleting every terminal on that date changes
the old stock. The relevant shortfall compares $P(l,l)$
to $P(0,l)$, retaining the old displacement.
The two-variable mean estimate in b01:partialterminal
is exactly what is needed. The tests must include the
positive part of the shortfall **before** taking its local
mean.

There is also an order issue with a trial slope. The score
cutoff may be chosen with any trial number $a_l$ in the
known bounded range. I retain the closed disjunction of
the deficit bound and the alternatives that a global
shortfall is at least $\delta l$. At each removal I use
the slope from the preceding table, approximate it at
accuracy $\xi/(1+l)$ for the chosen finite argument, and
then use the shared-date estimate to remove that alternative
and its local error. Replacing a still unknown slope by a
fixed error before choosing the size would multiply that
error by an unbounded parameter. The same closed test
device works for the relative entropy threshold using a
gain with and without the selected sensors.

## Preliminary high packets

A wide binary prefix of $m$ simple inputs encodes the low
digits. Its width bound has an additive $C_K mg$ in
logarithmic units. Reserve $O_K(mg)$ high positions in
each basis coordinate to compensate. Each position can use
one rational marker with a bounded number of octaves. The
many slots of the High construction use these same octaves
because their required ranges lie in a fixed compact range
and have a strict log-length margin below $\log 2$.
The finite alphabet bound on the High outputs must hold
independently of the common lane count before choosing
the binary prefix length. Multiplication by $2^{mn}$
then clears every denominator.

For each marker I prepare the actual High output first.
In a continuation only used for entropy, I adjoin an
independent digit to each center and install an enlarged
sensor. The digit entropy offsets all but a prescribed
small tolerance of the installation loss. Revealing the
mask difference costs at most the Gaussian noise entropy
plus a small error by the residue bound. At the final desk
the enlarged octave and its dyadic dilates cover every
bounded positive band with strict slack. The new digit has
zero positive projections modulo the uniform-depth ideal
and two, so its first digit is quiet. This makes the High
reading equal to the literal bit modulo quiet signals.


Once the sum of the prefix and these positions is revealed,
the prefix has level at least $e_{\rm ram}mn$ in each
component above two. The prefix comparison at every vertex
forces $e_{\rm ram}n$ in the original labels. These digits
already determine the labels in their boxes. The residual
entropy is zero, and comparison with the original construction
gives a lower bound on the same generic output.

In the height calculation the masks remain generic. I use
$k$ copies of the last input packet and one whole prepared
block of $k$ lanes for each entry of that packet. All
observations use fixed stations. No part of an alphabet
is reassigned to another station. I compute the residual
entropy before adding the extra duplicate base holding for
the terminal inequality. That duplicate preserves the
observed slopes, and an unused residual port need not
move against its own fixed duplicate.

For each low input the scaled charge left after division
is $O_K(1+\lambda_i)$ where $\lambda_i$ is its entropy loss.
For each marker it is $O(1+g^2\lambda_b)$ by taking
$\eta=1/g$. Crucially the sum of the losses is bounded by
the entropy gain on the new sum plus the cost of preparation.
Charging each possible bit for the maximum loss separately
would give an extra factor of $mg$ in front of the input
deficit. With the sum bound the increase of scaled excess is
$O_K(mg+g^2(H_*+g))$. The new deficit on the large side is
$O_K(mg e^{-10g})$, leaving ample room for descent to an
arbitrary integral side.

The argument uses the ordinary lower height estimate only.
Its output first supplies high bands for calibration. The
calibrated estimate is used later in
the perturbation comparison (`teams/10/perturb.tex`). Using
that stronger estimate here would be circular.

