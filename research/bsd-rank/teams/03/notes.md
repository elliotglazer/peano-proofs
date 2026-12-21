# Working notes on the central derivatives

## Where absolute errors enter

The good series is centered at four. The order is read at one. Using
individual coefficient estimates at the first center and comparing
them at the second center separately for every requested derivative
is possible but easy to misstate when the requested order varies.
The useful quantity is the sum of absolute coefficients with weights
$R^k$, always on a finite initial segment. The infinite inequality
abbreviates all the finite ones. There is no need for a name for
the value of a norm right on a boundary of convergence.

For a shift of $-3$ the contribution of degree $k$ to the whole
unit-radius jet costs $4^k$. Therefore the two discarded pieces
in the draft test cost $2M2^{-K}$ and $4^K2^{-b}$. With the
draft's $K,b$ the total is strictly smaller than a quarter of the
test threshold. For a direct comparison of two rational tables, the
earlier table supplies the precision on the overlap. On the extension
only the later table needs a growth bound. This asymmetry eventually
makes one finite row of growth sufficient for a derivative comparison.

The error for the raw derivative costs an additional $j!$. For
example, it would be unsafe to quote the same precision for every
raw derivative from a uniform coefficient estimate. Near four,
for $|u|\le1/4$, the inequality
$(\log n)^j\le 4^j j!\exp((\log n)/4)$ also gives a direct tail
of $3\cdot 4^j j!/(v-1)$ after $n=v^2$, independent of the
coefficient-series construction. Translation agrees with this
absolute derivative calculation.

## Rationalizing the logarithms

The logarithm polynomial $L_h(z)$ has nonnegative coefficients.
Exponentiating a longer and longer section is coefficientwise
monotone. A coefficient of degree $d$ stabilizes because all
nonconstant input terms have positive degree and the input agrees
through degree $d$ after at most $d+1$ terms. The chain rule gives
$(1-z^2)P'=2P$ on the stable coefficients with initial value one.
They are $1,2,2,\ldots$. This proves both an upper bound for every
truncated computation and a lower bound by an arbitrary geometric
section. Thus the two independently specified real names for
$\exp(\log x)$ and $x$ agree by rational comparisons alone.

The square of the exponential section at half the argument is
bounded coefficientwise by the exponential section at the full
argument of twice the length. Squaring the estimate on an integer
block $i^2<n\le(i+1)^2$ now bounds the weighted summand by $i^{-3}$.
This avoids treating square roots as rational inputs to a
telescoping inequality. The price is a tail $3/(v-1)$ instead of
$2/v$, which fits the existing cutoff since $v\ge8$. The power
$0^0$ is needed even in the $n=1$ row. A proof omitting this
convention loses the lower bound for $b_0$.

## The first witness

The original binomial argument spends $6^k$ on each degree $k$,
although all coefficients below order $J$ at one are assumed small.
Subtract them. The remainder really is a multiple of $(Z+3)^J$.
The weighted squared coefficient sum of $(Z+3)h$ equals that of
$(R+3Z/R)h$. This is a rational form of reflection across a circle
and follows by expanding the cross terms. Replacing the factors
one at a time exposes $R^J h(0)$ as the constant coefficient while
the old constant coefficient was $3^J h(0)$. Only a finite
polynomial is involved.

This first proof would change the prescribed precision. At $R=8$
the removed polynomial has weighted cost below $11^J2^{-t}$,
subsequently multiplied by $(3/8)^J$. The factor $(33/8)^J$
is too big for this estimate at $t=2J+5$. The initial repair
used $t=3J+5$. A second repair preserves $t=2J+5$ by applying
the reflection inside the quotient by $w^n$. Put
$\beta=3/R$, $B=(w-\beta)/(1-\beta w)$ and $Z=RB$. The
surviving coefficient sum of squares decreases under multiplication
by $B$ by exactly $(1-\beta^2)H_{n-1}^2$, where
$H=X/(1-\beta w)$ for the input $X$. Near the central point
$Z+3=R(1-\beta^2)w/(1-\beta w)$, so at $w=\beta$ the effective
low-coefficient growth factor is $3-2\beta^2$. Evaluation at
$\beta$ is not a homomorphism on this quotient. Multiplying
consecutive truncated powers by the two linear factors shows
the evaluation error comes from exactly one possible degree,
giving $2\beta^n$ per positive power. This version is used in
the article.

At $R=15/2$ the full bound is $16M$ plus the rounding error. It
gives $J=4\lceil(\ell+7)/5\rceil$. At the endpoint $R=8$ the
infinite geometric majorant fails, but the polynomial has exactly
$K$ slots. Its cost is at most $KM$ plus the rounding error.
With $t=2J+5$ one checks $K<8\ell$ and obtains the better
$J=5\lceil(\ell+\operatorname{len}(\ell)+6)/7\rceil$.
A bound on the weighted sum at six by $M_6$ gives the further
option $J=\operatorname{len}(M_6)+3$.

For $y^2=x^3-x$ we have $D=384$ and $\ell=740$. The four cutoffs
in order of decreasing size are $2235,600,540,515$. These are
upper bounds on the position of some witness, with the last one
using the extra weighted estimate. They are unrelated to the
number of terms needed for an efficient numerical computation.
An arbitrarily small nonzero low coefficient together with an ample
higher coefficient explains why detecting some index at a prescribed
precision cannot identify the least index in general.

## The two products and a failed shortcut

Deleting the reciprocal local factors gives $d=QL$. Completing
gives $\widehat H=AL$, with constants $Q(0)\ge1/D$ and
$A(0)=1/c\ge1/8$. In this convention $d$ is the Taylor series of
the incomplete function. In particular the quotient by $Q$ comes
before multiplication by $A$. The reciprocal factor at a good
prime dividing $D$ must still have quadratic term $pY^2$.

Multiplying by a unit need not preserve nonvanishing of the same
coefficient. The degree one coefficient of $(1+X)(1-X)$ vanishes.
A safe statement compares whole prefixes and then specializes to
the least witness. The inverse in a quotient of length $j+1$ is
a finite geometric sum. Choosing a common radius
$\sigma=1/[8u(1+a+q)]$ makes the nonconstant norm smaller than half
the constant for both factors. The inverse norms are at most $2u$
at every length. This avoids a putative inverse of a derivative
which might be zero or arbitrarily small.

The rational threshold for moving a witness uses the uniform
prefix bound in both directions. A source success gives norm at
least $2^{-t}/(2R^j j!)$. Failure of the first $j+1$ target tests
gives norm at most $4\cdot2^{-p}$. One extra $2^{-p}$ can cover
an error in the identity between the two products. This is the
origin of the constant five in the conversion inequality.

## From a grid to one successful coefficient

The usual argument passes from the Fricke identity to an integral
using equality at every positive real argument. It is enough for
the arithmetic proof to use rational tags in Riemann sums. A more
useful relaxation comes from retaining the error
$G(t)=F(1/t)-\epsilon t^2F(t)$. At four its contribution is
$Q_4\int_1^\infty t^{-5-Z}G(t)\,dt$. For the unreflected Fourier
series at the small argument $1/t$, absolute values cost up to
$2(1+Nt)^3$. A large-radius shift of the error integral itself
would fail because of this growth. At radius $1/2$ the tail costs
only $12(1+N)^3/(v-1)$ from $v^2$ onward. This gives accurate
initial coefficients at four.

The radius $7/2$ estimate applies instead to the difference
$A_4 f_K-Q_4H_4$ with a polynomial in place of the incomplete
series. Its first $K$ coefficients use the small-radius error
integral and the logarithm comparison. The remaining terms use the
large-radius bound on the individual factors. A ratio $13/14$
is enough to move this error to one. The polynomial has $K_K$
slots, more than the $K$ slots fixed by the error integral.
Confusing these two cutoffs would lose the needed accuracy on
the prefix. Only the row of good-factor growth at $b(K)$ is used.

The split formula forces parity independently of exact Fricke
because the sign occurs in its definition. If a good certificate
has the wrong parity, converting twice gives a strictly lower one.
There is a separate sign-only uniqueness argument. Use bounds
common to all candidates with $N\le D$ by replacing $N$ by $D$
in the estimates. Put $J=J_*$ and
$L_*=4+\operatorname{len}(R^J J! C)$. One can use the same mesh
and growth row at $p_*=t_*+2J L_*$ for every conversion with
source order below $J$ and target precision $s+L_*\le p_*$.
The common polynomial error is at most $2^{-p_*}$. On the first
$K_{t_*}$ coefficients the checked row at $b(K)$ implies the
growth inequality with the rounding term doubled by the common
prefix estimate. This still gives success at $t_*$ below $J$.
If opposite signs pass, always choose the sign wrong for the
current order. Two conversions decrease the order while costing
$2L_*$ in precision. After $J$ descents one would obtain a
negative index. The last theorem of the article gives a stronger
result with a different mesh and removes the growth row.

## Recovering the entire local datum

The first idea was to compare central series for two candidates.
After eliminating their common incomplete series and reflecting in
the center, the remaining expression is a product with a finite
exponential sum. Dividing by a central coefficient of unknown
separation would destroy the finite estimates.

A possible repair, useful in other comparisons, is a quantitative
version of noncancellation for jets. Suppose the first $n+1$
entries of each of two rational lists have modulus bounded by $B$,
and one coefficient in each of the first $r$ and $s$ slots,
respectively, has modulus at least $d_0>0$, with $r+s\le n$.
Take $B\ge1$, $d_0\le1$ and
$d_{l+1}=d_l^2/[8(n+1)B]$. At each threshold take the first index
in each list meeting it. The two indices are nonincreasing and
their sum starts below $n$. For some $l\le n$ both remain fixed
in passing to $d_{l+1}$. In the convolution at the sum of these
indices the distinguished product is at least $d_l^2$, and each
other product uses a strictly earlier entry of one list. Their
total cost is at most $d_l^2/8$. Approximations to names with
error at most $d_{n+1}$ are also sufficient after allowing a
factor of two in the initial margin and one in the bounds.
This proof operates on rational lists, so it avoids deciding all
the inequalities for the names. Its thresholds are very small.

A better route compares the two split functions near four and
cancels the common good series before doing any continuation.
The function
$\Psi(s)=(c_1/c_2)^s Q_1(s)H_1(s)-Q_2(s)H_2(s)$
is small in norm at radius $1/2$. It can be bounded on arbitrarily
large discs because only split integrals and finite exponentials
remain. In particular we do not continue $\Gamma$ or the small
argument integral to the negative integer $2-s$.
The positive integers $s\ge4$ give a known lower bound for the
first split function using the Dirichlet series and the small
Fricke error. Evaluating also at $2-s$ cancels the second split
function. The remaining rational number has denominator dividing
$D^{2s}N_2^{s-1}$, so a small enough upper bound forces exact zero.

The integer samples eliminate another possible difficulty.
Differentiating an exponential sum at zero would introduce
logarithmic separation estimates. Consecutive integer values
instead yield a Vandermonde argument with rational bases.
After grouping terms and using unique prime factorization the
identity holds as a Laurent polynomial in independent symbols.
Setting all but one symbol to one is legitimate because the local
central factors are positive. The mixed degree comparison uses
the coarse bound $|u_p|\le p$ essentially. If $u_p=-p-1$ were
allowed, $(1+Y)(1+Y/p)$ and $1+Y/p$ would have the same reflected
ratio up to a power of $Y$. That case illustrates the actual
role of the point-count bound.

The finite test distinguishes all exact local data if such data
exist. A surviving candidate can still fail a later Fricke
comparison if existence is unknown. The remaining universal
condition concerns this single primitive recursively constructed
candidate. No implication from uniqueness to existence is used.
