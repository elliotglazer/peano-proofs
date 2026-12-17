# Numerical reductions for the Schanuel assertion

This review concerns the order of selection, the arithmetic dimension
induction, the two bounded tests and the procedure for finding a least
constant. The references are to statement labels of the companion
manuscript. The tail estimate under review is $f(D)=F_5(D^2)$.
The logical deductions below use the comparison lemmas and the
conservation theorem cited in the manuscript. Their hypotheses matter
even when the conclusion is a numerical sentence.

## The row and the failure predicate

Take $a\ge1$, $D=2a+1$, $H\ge2$ and $z\in\mathbb Q(i)^a$ in the
closed ball of radius $H$ for the maximum norm. In
`eq:sc-goal` one chooses a single row consisting of $B,u$, the
indices in $(z,E_B(z))$, and the full row rank integer matrix $A$.
Here $100(H+a+2)\le B\le M$ and $E_B$ ends at degree $B^5$.
The entire list $\mathcal R_u(H)$ is tested on those indices.
The common field degree restriction applies to the coefficients of
each polynomial separately. The correction $-\Pi_A z$ places the
point in the common kernel. Estimating separately the distance to each
of its defining hyperplanes would lose this conclusion.

I checked the negation in `lem:sc-stage`. For the induction the point
is $(2\pi i,z,\exp z)$, the coefficients are integers of modulus at
most $2^{2H}$, and the thresholds are $e^{-H^c}$ and $e^{-B/8}$.
A failure is certified by $H,z,J$ and two bounded searches.

1. Each $(r+1)$-subtuple has a polynomial with a certified strict
   upper bound at some precision $j\le J$.
2. For each candidate row passing the exact rational projection test,
   some polynomial has a certified strict upper bound at a precision
   $j\le J$ at that row.

For the second search the polynomial may depend on the row. A global
polynomial preceding the row quantifier would change the negation.
Both lists have bounds before the precision witnesses are collected.
Writing $b=(D+H+8)^4$, $n=j+b+8$, the alternating arctangent sum
through $2^{n+5}$ terms and exponential sums of length
$8(H^c+n+1)$ have error below $2^{-n-2}$. On the boxes in question the
polynomial Lipschitz constant is at most
$(H+1)^D 2^{2H}H(9+e^H)^H\le 2^b$. Thus one may test $t_j>2^{-j}$ and
$|P_j|^2<(t_j-2^{-j})^2$. This detects exactly the strict inequality
for some $j$. Equality cannot be a failure. Finite collection yields
$J$ even when the lists have nonstandard length.

At $r=-1$ the empty tuple cannot have a small nonzero integer
constant. At $r=D$ the antecedent is vacuous. A primitive recursive
trace supplies the successive exponents. Starting from a failed
stage, induction on the existence of failure witnesses at decreasing
indices is $\Sigma^0_1$ induction. This justifies the variable
dimension step subject to the single uniform successor implication.
Neither the choice of surfaces nor quantification over price laws
enters this induction predicate.

For `lem:sc-numeric` set $N_0=(H+1)^a$, $L=H^{(D+4)^2}$.
The product $d$ of leading coefficients clears all coefficients of
$P$ into algebraic integers. The polynomial norm of $dP$ is nonzero,
has degree at most $H^2$, and has log coefficient maximum bounded by

$$
 H(\log N_0+4H^3 N_0+5H^3+H^2)<L .
$$

The same expression bounds the log loss in removing the other
conjugate factors. The two margins follow from $B\ge100(L+a+2)$
and $e^{-B/4}-2^{-2B}>2^{1-B}$. The separated case uses
$B=\lfloor k^{1/3}\rfloor$ and
$\sqrt a\,e^{-k^2}\le2^{-5B^2}$. These are the margins for
$\mathcal S^+$.

## Selection at one power

I checked the order in `lem:sw-arrays`, `lem:sw-replicas` and
`prop:sc-comparison`. For cap $b\in I$ the row lists include both
quotients, all prescribed diagrams, $u,l,C'\le b$, $0\le j\le b$,
rational thresholds of bounded numerator and denominator, and the
midpoints of all subdivisions up to $b$. The format and slope
assertions in `eq:sw-list` are internal, including a block threshold
for every bounded replica range. In particular they give

$$
 b\le(\log k)^{1/4},\qquad
 2^{60}V(b)^{30} k^{1+\alpha'-2\beta_-}\le b^{-4}.
$$

Saturation supplies $b_*>I$ with those assertions. It gives no
conclusion $V(b_*)\in I$. Only the groups with $u,l,C'\in I$ require
the later geometric conclusions. Keeping one tree and one row count
for each such group independently of $j,\beta$ is essential.

The dyadic tree is fixed before sampling. Its code and endpoints
lie below the protected upper bound with room for every prescribed
primitive recursive preparation. The block is chosen after the chart
offsets, the further scale $Q$ after bounding the unpowered charts at
that block, the common hub threshold after $Q$, and the powers last.
Factoring off the determinant covers later full row matrices with
poor condition numbers. The mass estimate uses the unrestricted law
and the lower bound $\delta/4$ on each retained packet. The bound on
the sum of averaged penalties is $b_*^{-2}$ with one embedding,
phase and price per packet. Marking a count unsuccessful when any
penalty exceeds $1/2$ loses weight at most $2b_*^{-2}$. Branching
among stabilized children with small conditional loss leaves
successful dyadic counts cofinal through the prescribed cut changes.

For the choice of $\beta$, summing individual $o_I(1)$ errors over
$b_*$ intervals would be invalid. The monotone envelope has bounded
total drop across the disjoint intervals. Restore the two endpoint
values only at the chosen midpoint. For the amplitude, first obtain
the two fixed gate errors with common bound $\epsilon'=o_I(1)$.
Every $j\in I$ satisfies $2^{2j}(\epsilon'+1/k)\le1$. Saturation
permits $I<j\le b_*$ satisfying this inequality among the prepared
tests. A freely varying error depending on that same $j$ would
invalidate the argument. Lift the resulting finite requests to the
original replica range before choosing a successful count above both
realization thresholds. This check concerns the order of the choices.
It takes the quantitative gate, hub and realization estimates as inputs.

## The two finite tests

In `prop:sc-integers` the implications are

$$
 \mathcal S_{a,4L}[M]\ \Longrightarrow\
 \mathcal I(a,H,M)\ \Longrightarrow\ \mathcal S_{a,H}[M].
$$

For $M\ge M_0$, use $Q^4$ at $(1+2^{-M^2})x$. The fourth root
and the reverse dilation give the two required slacks on the same
row. The reverse implication uses the norm polynomial and the
projection bound on a neighborhood. The search cost
$2^{O(aM^2)}$ belongs to this enlarged-height construction.

For `prop:sc-exact`, fix a rational failure at the original height
and bound. Choose one strictly failed squared inequality per row.
All remain strict after a common sufficiently small shrinkage into
the open ball. Include the ball inequalities. With $r=2a$ the list
has size at most $M^{3(a+1)^2}$. For the projection tests the common
multiplier $2^{10B^2}\det(AA^{\mathsf t})^2$ suffices. For a
polynomial test $g$ take the norm of

$$
 2^{2B}d^2(m!)^{2H}g,\qquad m=B^5,
$$

over the composite of its coefficient field, its conjugate and
$\mathbb Q(i)$. This degree is at most $2H^2$ for each test. Taking a
single compositum across all rows could break the bound. Strict
positivity at the chosen point ensures every norm is a nonzero
polynomial. Each has degree at most $M^{10}$ and log coefficient
sum to base two at most $M^{a+13}$. The product therefore has degree
and log coefficient sum bounded by $R=M^{8(a+1)^2}$ since
$3(a+1)^2+a+13\le8(a+1)^2$.

The Euclidean boundary condition of `lem:sc-region` is used when
extending by zero on the closed box. For example, the single test
$1>0$ on the open interval $(-1,1)$ has no interior zero and imposes
no boundary condition on a constant polynomial. The included ball
factors in the application resolve this issue. Vandermonde evaluation
in a rational subbox gives a nonzero value of the product. Change
sign there. The extension has modulus from the bound $2^{R^3}$ on
the Lipschitz constant. Finite grids name its positive maximum $V$,
and weak König's lemma realizes a maximizer.

For each sufficiently small rational $u>0$ the perturbed maximum is
interior, with $(R+1)u x_i^R=-\partial_i F(x)$ and
$0\le V-F(x)\le2urH^{R+1}$. Put $N=R^r$, $L'=(r+1)R$.
In reducing $Fv$, multiplying already reduced terms by $(R+1)u$
at each round keeps the scale common. Every remaining substitution
decreases total degree. After $L'$ rounds the determinant

$$
 C(u,T)=\det\!\left(((R+1)u)^{L'}T\,1_N-A(u)\right)
$$

has nonzero leading term in $T$ and coefficient sum bounded by
$N!2^{4NR^3}\le2^{R^{r+4}}$. Cancel its common power of $u$ before
specializing at zero. Polynomial continuity then gives a nonzero
integer polynomial vanishing at $V$ using one maximizer at a time.
Removing the power of $T$ yields $V\ge2^{-R^{r+4}}$. Rounding at
mesh $2^{-p}$ for $p=R^{r+5}$ stays in the failure region. The
implication from a given rational failure to a grid failure has a
primitive recursive matrix. Conservation applies to its universal
closure. Monotonicity in $M$ follows via the assertion on rational
points even though the specified grids change.

## Counting embeddings

For `cor:sc-sign` a separating integral element can use
$\sum_j t^{j-1}d b_j$ with $1\le t\le1+\ell H^2$ by counting the
excluded roots of the differences. The trace pairing on its powers
has nonzero Vandermonde determinant squared. Cramer's rule with
entries bounded by $HZ^{2H}$ gives the advertised common denominator
and numerator bounds. A retained presentation may generate a proper
subfield. Repetitions of its embeddings leave the existence of a
strict failure unchanged.

For a monic irreducible $f$ of degree $h$, the fixed algebra of
$i\mapsto-i$, $X\leftrightarrow Y$ on the two-variable quotient has
rational dimension $h^2$. On pairs of complex roots conjugation acts
by $(\alpha,\beta)\mapsto(\bar\beta,\bar\alpha)$. The $h$ fixed pairs
give the evaluations of $|w(\alpha)|^2-\tau$ at the squared threshold
$\tau$. Two-element orbits give signature zero for both powers.
Consequently the strict count and tie count are respectively

$$
 (\operatorname{sig}Q_2-\operatorname{sig}Q_1)/2,\qquad
 h-\operatorname{sig}Q_2.
$$

Newton sums through $4h-4$ suffice since $\deg W^2\le2h-2$ and the
basis products add at most $2h-2$ in either variable. The four terms
of a basis product and three binomial terms require at most twelve
products of univariate traces per entry. Positive clearing factors,
two-dimensional pivots and stopping on the zero matrix preserve the
count at ties. The bordered-minor identity bounds the reduced Schur
complement entries polynomially in $p$ in bits. A presentation with a
trial divisor takes $O(R)$ bits and the enclosing grid has at most
$(1+2^{p+1}H)^{2a}$ points. This gives the stated $2^{O(ap)}$ work.

## The tail and the least constant

For the growth corollary I checked the distinction between successive
and independent calls. For an infinite input $v\ge x$, fixed standard
$h$, and $m\le F_s^{[h]}(x)$, the forward and reverse recurrences
cost at most $F_s^{[2h(m+2)]}(v)\le F_{s+1}^{[2]}(v)$. At one
projection dimension the charts, requests, combined diagrams and
complement are a fixed succession of batches. Thus level three per
dimension and level four for the descent suffice with the given
per-operation estimates. The unrestricted repetition counts are
charged by normalized estimates. An arbitrary variable-length iteration
of level four could leave $I_4(X)$. The resulting constant $K_4$ in
$F_5(K_4(D+1))$ is unspecified.

In `prop:sc-tail` an infinite $D$ absorbs this factor since
$K_4(D+1)<D^2$. For standard $D$ and infinite $H$, the induction
has standard length, and $I_8(Y)<\log H$ can be chosen by saturation.
Here $k=H^{\lfloor F_2(X)/4\rfloor}$ with standard $X$. In particular
$Z=2H$ can carry a fixed positive power of $k$. I checked the following
points in the replacement estimates.

* The absolute lengths are counted on each live summand. A power
  indexing a slot in a divisibility test introduces no further tensor
  product. With $L'=d(\ell+1)$ and $p'\le\ell+1\le m+1$,
  $L'+4p'+4(L'+m+p')<R=10^4(d+2)(m+2)$. The common twist cancels
  on the final map.
* An integral graph shear can have polynomial norm in $k$. For
  instance the generator $(1,n)$ has norm $\sqrt{1+n^2}$. Retaining
  the induced gauge until projection is necessary. The unconditioned
  $\mathcal W$ slots form an independent orthogonal summand. Projection
  keeps their norm by zeroing the discarded slots. The jet constraints
  remain in the active steps. Taking the inner subband after this
  projection makes only the final count $G$ multiply the kernel loss.
* In length coordinates the turns contribute $O(Z+1)/k$. In unscaled
  coordinates the final symmetric power and inverse source gauge each
  cost at most $k^{2d}$. The scalar factor $k^{-16d}$ suffices. A
  rough $k^{4R}$ frame estimate alone would give no such implication.
* Only the fixed template field needs degree in $I$ at the start.
  The lower sheet degree contributes to the packet mass and interpolation
  bounds. Retaining all prolongations avoids a degree assumption on
  the final extension. With $T$ as in the proof, $10T^{104}<F_2(X)$
  and $\log Z\le2\log H$ give $Z^{T^{100}}<k^\alpha$ for
  $\alpha=T^{-4}$. The powers $T^5,T^{10},T^{20}$ used in the
  packing, interpolation and norm bounds fit respectively. The
  resulting loss $2G\alpha<1$ leaves the contradiction between
  $2\lambda h_F\le8C_0dq_*+1+o_I(1)$ and $h_F/q_*\ge(A-1)d$.

The fixed-height-step iteration is bounded by
$F_2^{[D+2]}(\max(D,2^{20}))\le F_3(2D+2^{20}+2)\le F_5(D^2)$.
For the last comparison use
$F_5(D^2-1)\ge F_2(6)+D^2-7\ge2D+2^{20}+2$ already at $D=3$,
then apply $F_4$. This accounts for the small standard dimensions.

For `cor:sc-least-constant`, already
$F_8^{[2]}(D)\ge2^{2^D}\ge D^2$ and the next iterate dominates
$F_5(D^2)$. Thus $t=1$ suffices on the tail. Enumerate proofs
until finding a PRA proof of the uniform tail assertion for a numeral
$L$. Then test the finitely many pairs $D+H<L$ at
$M=H^{F_8^{[t(D+1)]}(\max(D,t))}$ for successive positive $t$.
Existence of a simultaneous success uses the uniform theorem. At the
first success $t_0$, the finite computations and the tail proof give
the assertion for all $t\ge t_0$. If $t_0>1$, the failed grid for
$t_0-1$ supplies a rational counterexample for every smaller positive
$t$. For $t_0=1$ this part is empty. The strengthened margins require
their own search. Termination of proof enumeration is a metatheoretic
consequence of the tail proof. No primitive recursive running time
for that enumeration follows.

## Numerical controls and outstanding checks

* The supplied `schanuel_trace.py` passed 2,789 exact counts and
  three repeated-root rejections. A separate rational elimination
  check agreed on 3,419 trials, including 3,402 comparisons
  with direct quadratic signs. These latter trials used $X^2-n$ for
  $n=-1,-2,-3,-5,2,3,5$, both Gaussian coefficients of the linear
  numerator with components in $\{-1,0,1\}$, and triples
  $(d_0,c_1,c_2)$ equal to
  $(1,1,1),(1,1,4),(1,4,1),(2,1,4),(3,1,9),(3,4,5)$.
  The denominator is $d_0$ and the squared
  threshold is $c_1/c_2$. For $X^2+1$, $w=X-i$ and threshold $4$
  the counts below, equal and above are $(1,1,0)$. For $X^4+1$,
  $w=X$ and threshold $1$ they are $(0,4,0)$.
* Seven small symbolic determinant calculations checked cancellation
  and the specialized maximum equation. Six used small formal
  parameters below the lemma's cutoff. For $R=16$, $r=1$,
  $F=1+X-X^2$, the determinant has common power $u^{510}$ and
  the resulting equation vanishes at $5/4$. The row, minor and norm
  envelopes also passed 1,500 integer comparisons with
  $1\le a\le30$, $2\le H\le26$ and $M=100(H+a+2),1000(H+a+2)$.
* The supplied program tests the embedding calculation. Admissibility
  of a coefficient presentation, enumeration of every row, and the
  universal implications require the paper arguments. The auxiliary
  numerical trials above check formulas on finite examples.
* No cutoff $L$, least positive $t_0$ or complete exceptional grid
  has been computed here. The named choice $t=F_2(6)$ additionally
  uses ordinary numerical truth from the earlier manuscript on the
  exceptional pairs. The stronger version uses its intermediate
  projection and Taylor estimates. I have not independently checked
  all constants of that earlier argument. The review is informal and
  leaves the underlying geometric, spectral and field comparisons
  and the conservation theorem as dependencies.
