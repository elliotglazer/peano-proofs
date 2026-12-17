# Why the extra information and the signed identity are needed

These checks concern the Poisson mechanism at fixed chart size. They explain failures of shortcuts. They are independent of how a positive correlation was obtained.

## PO-N1. Retaining the counted events alone

Let two cells have independent Poisson counts of mean one and let a word count be their sum. Suppose the response is one exactly when the first cell count is zero. Deleting the first cell by a zero multiplier and doubling the other intensity preserves the word count law. The old response mean is $e^{-1}$, while retaining the conditional response given the full counts gives mean one after the change. Thus equality of the word count laws alone cannot justify preserving one-word response laws by this operation. A first-stage mark which distinguishes the two cells prevents this loss. In larger systems the number of relevant tests and mass of all cells in the chart can grow with dimension. The energy bound in the manuscript accounts for both.

The exact four-cell diagnostic uses a response reading a type with bit zero for the tested word. The total count on the two positive types misses a residual of $6/25$ for that query. If one only adds indicators within a word's own bit-one carrier, this example remains invisible. The real construction can and does add marks on the zero-bit region. This is why the full limiting visible measure need only be sigma-finite.

## PO-N2. Editing the intensity on a finite window

Consider the two-coordinate table on integer pairs with mass one at each $(j,j)$ and $(j,j+1)$. Doubling the first and deleting the second at every $j$ preserves both one-coordinate marginals and has bounded density. It changes infinitely many counts. Truncating this edit abruptly to $|j|<n$ preserves the first-coordinate law but gives a squared $L^2$ marginal density error of one at the second coordinate for every $n$. Indeed put multipliers $1+t_j$ on the first cells and $1-t_j$ on the second. The second marginal density of the difference relative to the old marginal is $(t_j-t_{j-1})/2$ up to overall sign, and the old mass at every index is two. The squared norm is
\[
                 \tfrac12\sum_j(t_j-t_{j-1})^2 .
\]
For $t_j=(1-|j|/n)_+$ this is $1/n$ while the edit is still exact at $j=0$. A uniform active mask on all of these cells would violate the finite per-word positive mass hypothesis. This example only tests the finite-region approximation on a hypothetical visible measure with unbounded total mass. It explains why a bound depending solely on the unedited tails would be wrong.

## PO-N3. A simultaneous cancellation on three coordinates

On the alphabet of marks $\{\bot,0,1,\ldots\}$ use $\bot$ for invisible. A three-coordinate table has the following rows, including all three choices of the designated coordinate at every level.

* At level 0 put mark 0 in the designated slot and $\bot$ in the others, with mass one per row.
* At level $n\ge1$ put $n-1$ in the designated slot, $n$ in the other two, with mass $2^{n-1}$ per row.

Call the resulting measure $\Gamma$. For $\Gamma'$ double every even level and delete every odd level. Both have the same visible measure in every slot. Indeed at mark $n$ the mass is $2^n$ from level $n$ and $2^n$ from level $n+1$. The modified measure has density at most two. Let $q(\bot)=0$ and $q(n)=(-1/2)^n$. Then its squared integral in a slot is $4$ and its absolute integral infinite. The function $G$ summing $q$ over the three slots is 1 at level 0 and 0 at every other level. Consequently
\[
           \int G\,d\Gamma=3,\qquad \int G\,d\Gamma'=6 .
\]
Thus equal individual marginals and bounded domination do not imply equality of the integrals of the sum, even with square-integrable terms and integrable sum. These tables cannot admit simultaneous extensions of the kind in the canonical argument with three letters at one logical site. At such extensions equation ram:psigned would force equality of the two integrals exactly as in po:balance. The finite replay checks the interior marginals and the root contribution on growing truncations. The infinite assertion is the sum calculation above.

## PO-N4. Testing the normalizations

For old mean $s$ and new mean $u s$ put $u=r^2$ with $r\ge0$. For count $l$ the square root of the product of probabilities is $\exp(-s(1+u)/2)(sr)^l/l!$. The sum is $\exp(-s(1-r)^2/2)$, also at $u=0$. Reversing the likelihood exponent or keeping positive mass on cells with multiplier zero loses normalization. If $c=1-u$ then $(1-r)^2\le c^2$ for every $u\ge0$, including $u>1$. Requiring $u\le1$ would destroy the elementary compensation in PO-N2.
