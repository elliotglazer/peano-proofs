# Notes on local images and the archimedean charge

Local proof (`teams/11/jets.tex`) · Charge and joint proof (`teams/11/arch.tex`) · Checks and source locations (`teams/11/weak-review.md`) · Exact examples (`teams/11/weak-check.py`)

## Local arithmetic

The original questions are whether one can take the row image on all requested energy levels and whether successive powers of a slot parameter have the expected valuation quotients. The layers and a product rule for a jet must be available on the same finite comparison. A proof by choosing a basis of a stabilized image for one slot would leave the row operation at other slots unjustified.

### Where to truncate

Use $(\log p)\mathbb Q$ as the grid of values. At length $L$ choose an index $m$ large enough that $p^{i-m}x<\log p$ in every coordinate $i<L$ for the largest cutoff $x$. On $R=V/(p)$ write $T_x=[a_x]$ with $\nu(a_x)=p^{-m}x$. In $W_L(R)/(T_x)$ the tests for zero are the separate inequalities on the coordinates. For equality they apply to the Witt difference. The following calculation shows the danger in dropping the subtraction.

Take $p=2$, two coordinates over the polynomial ring in $t$ in characteristic two, and cut by $[t^2]$. Then
\[
 (a,b)+(c,d)=(a+c,b+d+ac),\qquad
 -(a,b)=(a,b+a^2).
\]
The entries of $(1,0)$ and $(1+t^2,0)$ agree separately modulo $t^2,t^4$. Subtracting the second gives $(t^2,t^2+t^4)$, outside the ideal of $[t^2]$. To normalize $(a,b)$ modulo $[t^n]$ first put $a_0=a\bmod t^n$. The second representative must be $(b+a_0(a-a_0))\bmod t^{2n}$. This correction is used throughout the finite test.

A second false shortcut is to work at a single mesh of exponents. Here $2(a,b)=(0,a^2)$. The element $(0,t)$ is killed by $2$ but cannot be divided by $2$ on that mesh. In the finer mesh $s^2=t$ it has preimage $(s,0)$. This is the reason for the root procedures in **b11g:ring**. Algebraic lifts at finite levels give the new mesh on demand. They are needed even though the final divisions concern a single fixed cutoff. The same problem would arise if one used all elements of a fixed finite extension as the universal module of coefficients.

### A reserve for cancellation

The equation $p^L=\eta\xi^j$ at length $L$ alone says only $\eta\xi^j=0$. One cannot infer equality of either annihilator by canceling $p^L$ there. At length $2L$ one knows the annihilator of $p^L$ exactly. Put $B$ equal to a bracket evaluating to $p$ at the slot. Then $p=B+\xi b$. If $p^s X\le n\log p$ and $L\ge j+n-1$, each term of $p^L$ with fewer than $j$ copies of $\xi$ contains $B^n$ and vanishes at cutoff $X$. The remaining sum gives $\eta$ uniformly at all smaller cutoffs. Now $\eta a=p^L c$ implies $p^L(a-\xi^jc)=0$ at the reserve precision. Reduce this last equality by the known annihilator. For the $i$th layer, $i<j$, from $\xi^i a=\xi^{i+1}b+p^Lc$ the same argument gives
\[
        a=\xi b+\eta\xi^{j-i}c\pmod {p^L}.
\]
This proves the injection of the first residue quotient into that layer. Before doubling the length increase $m$ as required. Coordinate Frobenius transports the entire calculation back to the original level. This also explains why the first-coordinate numbering of a residue component must be twisted by $\operatorname{Fr}^m$.

### Capacities and row images

On a window $F_x$ with energy $x$ and reciprocal band width $R_I$, take the largest part $K_U$ killed by columns spanning $U$. The dual orientation is essential. Adding columns makes the reading weaker. The universal witness formula gives precisely the drop on each column. Refine the flag $0\subseteq U\subseteq D^r$ by factors killed by $p,T_y$. Pull on one new generator costs at most $y R_I$. For this bound the pull by $p$ of the ambient window of energy $y$ has cost at least $(L-1)y R_I$ by restricting to a finite residue field with period longer than the band and deleting the first coordinate by shift. All upper bounds add to the known cost $rLxR_I$. Hence all are attained. This avoids constructing one universal probe for all submodules. One only uses the refinements of the finitely specified columns.

On the literal input, restriction preserves the whole interval on a band simple for $p$. On a larger simple band for $p^{f_v}$ align over $[1,p)$ first. Distinct contributing shifts at one radius are then distinct modulo $f_v$ and give disjoint components for a fixed group label. The component projectors need only act in the frame. The scalar $p^l$ that eventually kills the common part *does* act on the literal inputs. Trying to use every frame coefficient directly on literal inputs would be unjustified.

The coordinate taps at energies $d_i$ correspond to a diagonal column module $U$. The joined rows correspond to $\ker\Psi$ with all slot congruences imposed at once. Their incremental capacity is therefore the length of $\Psi(U)$ times $R_I$. For a check on the distinction between image and saturation take one valuation quotient of length $x$, one column of value $d$, and one multiplier of value $a$. The image has length $(x-d-a)_+$. Saturating a nonzero image to the full target would lose the entire $d+a$ correction. The multiplication by $P$ after removing a prefix is included in $\Psi$, even at primes where the move to a smaller literal alphabet looks like a harmless renumbering.

## Archimedean comparison

### Noise at a very small positive charge

The zero approximation at a prime can have charge much smaller than $1/b^2$. One cannot bound the height subdivision in the finite-residue argument uniformly from below in that charge. On the other hand the alphabet of the polynomial comparison must already be fixed. Use the product over all requested primes of the nonzero roots of $X^{m_p}-X$ with one extra copy of $1$, where $b^2\le m_p\le p b^2$. Rotating the other factors away costs nothing when they are tapped at the receiving site. Convexity then gives the needed lower bound at their original taps. A single bit changes the duplicated symbol to zero. For the resulting fixed residue alphabet at cutoff $N_0=\lambda_b\log p$, scale both scores and sites by $\tau$. The error of the circle calculation after division by $\tau$ is
\[
        D_d(m_p s)+ D_d(s+N_0/\tau).
\]
The first is controlled by $b$ and the second by a choice of $\tau$ after $\lambda_b$ is known. The large-ring query used to bound raw powers from above uses the same symbols as lifts. A common accuracy for all auxiliary powers only needs to be chosen after the finitely many $\tau$ values.

### Rectangles and changes of sign

For a window on $[l,u]$ screened by two slopes put $A=Hl+\alpha$, $B=Su+\beta$, $m=\min(H-A/r,-S+B/r)$ and $C=s+k_c$. If $s<0$ the formal generator with that weight would be nonintegral. Factor the expression using $P=E_0^{-1}$ and $K=-s$. The weights become $A-K,B+K$, and the noise multiplier has score $C+K\ge0$. The old argument then gets the clipped top $\min(m,h+C/r)$ above its floor. This gives the same expression as for $s\ge0$.

Individual nominal terms include upper tails depending on $b$. Replacing the density in each separately would require controlling their growing absolute values. Subtract first, so the residual on the tail is bounded by $|\alpha+\beta|/r$. The integral now has a tail of size $O(1/R)$ above $R$. On the compact region put $X=H-h-(A+C)/r$, $Y=S+h-(B-C)/r$. The zero of $X$ precedes that of $Y$ for large $H,S$, and
\[
        (X+Y)_+ + \min(X,-Y)_+ = X_++Y_+.
\]
The two logarithmic integrals give $-\alpha/l-\beta/u-C(1/l-1/u)$ after expansion. In the shifted mode the finite and infinite denominator terms cancel only after moving the former to the right and applying the product formula. The denominator is chosen supported on the tested places by principalizing a power of the ideal of common denominators.

### Deformation and the order of comparisons

With $C=U^tKU$, $T=LU$, $J=I+\Xi C$, the transformation $W'=TJ^{-1}W$, $\Xi'=TJ^{-1}(\Xi+C^*)\bar T^{-1}$ has two useful identities. Its disk margin is given by conjugating $I-\Xi\Xi^*$ by $TJ^{-1}$, and the change of the real quadratic functional is $-\operatorname{Re}(W^tCJ^{-1}W)$. A proof by qualitative preservation of positivity would give no common precision for a variable number of nodes. A margin $\delta$ can be replaced by the smaller of itself and $\delta/(4\|T^{-1}\|^2)$ at each step. The inverse series ratio can be bounded using just $C$. This permits a backward finite computation of all polynomial accuracies. The original phases and the centering correction are inserted separately so that degrees in the received variables stay bounded by the sum of the requested power indices.

The Hermite coefficient contains factorials and powers of $1/b$. Its receiving matrix is applied first in the geometric valuation, where nonzero field scalars are units. Applying that matrix directly in a valued simulation at a prime dividing $b$ could violate integrality. Only the perturbed input powers, the unperturbed powers and the intermediate penalty additions have to be simulated. The power penalty $f$ has a clipped logarithmic branch. At cutoff $a=e^{1-2C_0}$ its clipping loss in the exponential integral is bounded by
\[
             (2p)^{-1}\int_0^a t\log(a/t)\,dt
                    = a^2/(8p).
\]
Here $p$ denotes the reciprocal weight of the edge. This bound is needed before choosing the small multiplier on $f$ because undoing that multiplier incurs the inverse factor.

### Trace control near a contact

Using the exact metric on strictly disjoint signed intervals gives the right logarithmic terms but can make its trace arbitrarily large. For two widths $m_1,m_2$ separated by $d>0$ the first squared pivot already equals $m_1(1+m_2/d)$. Simply perturbing the intervals and then asking for a limiting metric is therefore unsafe.

Insert positive gaps $d_i$ in the pivot logarithms while retaining the original coefficients outside those logarithms. The lost term for a pair is the integral of $t^2/(s(s+t)^2)$ where $s$ is the original distance and $t$ the sum of intervening added gaps. Closing all original gaps increases the estimate. Expanding the square gives $2(\mathcal P_0-\mathcal P)\le\sum_i d_i B_i$ with
\[
 B_i=\sum_j d_j\bigg/\left(|x_i-x_j|+
      \sum_{\min(i,j)\le l\le\max(i,j)} d_l\right).
\]
Here $x_i$ are the partial widths. The same $B_i$ enters the bound on the spaced forward pivot as $\exp(1-B_i)/d_i$. Choose $d_iB_i=\delta$ so that $B_i\exp(1-B_i)\le1$ works on every term. With $h$ gaps the continuous map $d_i\mapsto\delta/B_i(d)$ has range in $[\delta/h,\delta]^h$ on that box. For a fixed accuracy use a barycentric subdivision of a simplex after clipping coordinates to the box. The finite coloring by a decreasing coordinate gives an approximate fixed point by the facet parity count. The bounded closed choice rule supplies an exact solution. No convergence along a chosen subsequence is necessary. The proof for $h=0$ uses the one-dimensional metric directly.

### A simultaneous zero value

Averages over the dilation grid need care. Suppose the three reported zero prices are $1,2,6$, and a conditional entry at the third grid point has positive price $6$. Drawing a random grid point and then the conditional entry can give $6>3$, where $3$ is the reported average zero price. The bound on individual entries would fail. Instead take an independent tuple of choices across the finite grid and use the reported grid average *inside* every tuple. Each average compares to $3$ and the expected value remains the grid average of the conditional means. The example in the script has twelve tuples and mean $67/36$.

On a prescribed calibration family the leaf batch size, histories and prospective prime substitutions are fixed before using $b$ of the power construction. Energy is unchanged by dilation, so the slot and layer indices are bounded on those lists before the inner precision. Local alternatives are eliminated on each realization, or their linear consequences retained on the tuples. Products on independent contexts are additive, and all these equalities are linear in the prices. The compactness step can therefore use bounded requested values. The argument would not justify multiplying two separately averaged nonconstant costs and identifying the result with an average of their products.
