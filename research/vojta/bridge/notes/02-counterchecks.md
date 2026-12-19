# Local and rank checks, 18 December 2026

Original mathematical note on the rational vector argument. Here $R$ denotes the order threshold called $L$ in [the descent note](01-descent.md), $\kappa$ the relative transcendence degree there denoted $k$, and $m_0$ the degree of the box of monomials. In the paper $m$ denotes the size of the old list of logarithmic tests. The Euclidean norm of their values on a vector in the real unit ball may be as large as $\sqrt m$. This factor appears in both estimates using the dual. Its logarithm has size $O_M(1)$.

## Two different kinds of loss in a flag

A two-dimensional sup ball has maximum determinant $2$, attained on $(1,1),(1,-1)$. On the first coordinate line and on the quotient, the two one-dimensional maxima are $1$. Thus exact multiplicativity would fail already for an unweighted square. If $b$ is the dimension of the quotient and $a$ the dimension of the subspace, lift a maximizing $b$-tuple, and use it to subtract the projected component of each candidate for the large determinant. Each of the $b$ coefficients is at most one in norm, by replacing one column. The remainder in the subspace has norm at most $1+b$. There are $\binom{a+b}{b}$ terms after choosing which columns contribute the projected components. The resulting loss is bounded by $\log\binom{a+b}{b}+a\log(1+b)$. Both sums become maxima in the ultrametric case. This is why a dimension constant is permissible at infinity and there is no total loss indexed by the number of primes.

An independent difficulty is the last minimum. The basis matrix $\operatorname{diag}(A,A^{-1})$, for a positive integer $A$, has determinant $1$. Every pair of independent lattice elements has one of norm at least $A$, since at least one first coordinate is nonzero. The dual minimum is $1/A$. The argument on the full determinant alone does not rule this out. The cost of the quotient by the last coordinate line detects this extreme example.

## Local projection with a free variable

Take base element $a$ a $p$-adic unit with prescribed $D_0 a=1$, and specialize a free variable $U$ to $a+p^2$. The base list consisting of $a$ admits $D_0$ with multiplier zero. The requested functions upstairs are $U,U-a$. Prescribing $DU=0$ would give $D\log(U-a)=-p^{-2}$. Choosing the nearest root $a$ gives $DU=1$, and then $D\log(U-a)=0$ and $D\log U$ is integral.

For a nonzero multiplier the same argument is applied to $D^*=pD$ with $D^*U-D^*\alpha=\lambda v(U-\alpha)(U-\alpha)$ at a nearest root $\alpha$. The values may lie in a ramified extension. At another root $\beta$, the two ratios with denominator $U-\beta$ and numerators $U-\alpha,\alpha-\beta$ are both integral. Any ratio which survives reduction has numerator of the same valuation as the denominator. This proves the congruence of normalized orders modulo the maximal ideal, since the denominators of those orders are prime to $p$. To obtain a congruence modulo $p$ downstairs, prescribe zero residual on rows of a maximal minor of the free-coordinate matrix. Every remaining residual becomes the old one minus an integral combination of those pivot residuals. It remains strictly small and is rational, hence lies in $p\mathbb Z_{(p)}$. The descent to rational coordinates is doing real work here.

## Testing the coefficients individually leaves a denominator

Consider the local calculation with variables $x,y,g$, specialized to $x=y=p$, $g=p-1$, $p\ge3$. Put
\[
  \omega=d\log x+g\,d\log y,\qquad
  d\omega=dg\wedge d\log y.
\]
Take two vectors specified by
\[
\begin{array}{c|rrr}
  &d\log x&d\log y&dg\\ \hline
 D &-g/p&1/p&0\\
 D'&0&0&1 .
\end{array}
\]
Both annihilate $\omega$. They meet the logarithmic tests $x,y,g$ with multipliers $1,0$, respectively, since $-g/p=1/p-1$. The tested ratio $g$ is a unit. Yet $d\omega(D,D')=-1/p$. This is a pointwise example for a proposed local implication. It makes no genericity assertion.

The order vector of $(x,y)$ is $(1,1)$. The additional test is $1+g=p$ at this point. It fails for $D'$ since $D'\log(1+g)=1/p$ whereas the multiplier is forced to be zero by the $y$ test. In the general calculation with coefficients $h_i$ and logarithmic arguments $F_i$, the relevant test is $h_*=\sum_i e_i h_i$, $e_i=\operatorname{ord}_p F_i$. When one multiplier is nonzero modulo $p$ the kernel identity implies $h_*\equiv0\bmod p$. Testing $h_*$ yields
\[
       D h_*\equiv\lambda_D(h_*/p)\operatorname{ord}_p h_*
                                 \pmod p .
\]
The antisymmetrization with the two multipliers is zero. If $h_*=0$ in the field, the derivative already vanishes. If it is a nonzero element of the field, genericity makes the test defined. The same argument does not require any inverse of $\operatorname{ord}_p h_*$.

The test must be available before making local choices. All integer vectors with coefficients bounded by $R$ are allowed. A vector chosen in $N$ of length $r\in M$ with each entry between $-R$ and $R$ has a code bounded, for example, by $(2R+1)^r$ with fixed-length base-$2R+1$ coding. It is in $M$ by the end condition. At the remaining primes $d h_i$ on a unit vector is integral and one loses at most one $p$. The selected old list $F$ must already be fixed when $R$ is chosen, so
\[
     \sum_{\max_i|\operatorname{ord}_p F_i|>R}\log p
        \le 2R^{-1}\sum_i h(F_i)
\]
can be made arbitrarily small relative to $H$. The heights of the tests built from $R$ are absent from this estimate.

## How much congruence descends through a number field?

Take a ramified place with $\pi^2=p$ and integral valuation $\operatorname{ord}(\pi)=1$. Set $v_1=(1,0)/p$ and $v_2=(1,\pi)/p$. The reductions of $pv_1,pv_2$ modulo $\pi$ agree. But the determinant is $\pi/p^2$, of order $-3$, below the desired lower bound $-2$. Proportionality only in the residue field cannot control the determinant. What suffices is one common integral direction modulo $p$. The comparison matrix applied to the rational order column gives this exact direction for all tangent vectors at once.

Outside contact the direction vanishes only modulo the maximal ideal of the upper field. The determinant normalized by the unit of the logarithmic frame is in the original point field $F$. Thus strict positivity there after multiplication by $p$ improves the lower bound by at least one step in the valuation of $F$, regardless of any further ramification. The two uses of rational or ground-field descent have different roles. The projection argument takes a strict congruence back to the rational localization before taking determinants. The final application descends the value of an already formed determinant to $F$.

## The derivative filtration and an order count

Let $v=t\,\partial_t$ and $D=t v$. Applied to a function, $D^2=t^2 v^2+t^2 v$. Freezing the coefficients would discard the last term. In the argument the coefficients can even be rational numbers supplied only at the evaluated point. The maps of successive quotients are therefore essential. On $U_{j+1}/U_j$ with $U_j$ spanned by rows of order less than $j$, a derivative takes values in $U_{j+2}/U_{j+1}$. Differentiating a scalar coefficient produces an element of $U_{j+1}$ before passing to the target. This gives genuine field-linear maps, still commuting after evaluation. For a chain of products, representatives at one place can be replaced at another by changing lower order rows. The full determinant is independent of those changes by the triangular change matrix with diagonal one.

For a rank $r=1$ example, if the flag fills a space of length $n$, there must be one independent class in each order $0$ through $n-1$. The sum of the orders is $n(n-1)/2$. The uniform estimate uses only $J\ge n j_0/2$ when $j_0\le n/2$. In general $j_0=a m_0$, $a=\lceil16W/\delta\rceil$, and $n=(m_0+1)^{r+1}$. The ratio $n/j_0^r$ is at least $m_0/a^r$, hence at least two. The gain $J\delta H/4$ is at least $2nm_0WH$, covering $n$ times the height bound and the factorial loss. No estimate on ranks along a varying sequence of models enters.

## Rank and sign checks

If $\kappa=r-1$, the isotropic vertical image forces $2r-2\le c\le 2r-2$. The radical has rank zero even though adjoining the projective dual has increased the dimension by $r-1$. When $r=1$, necessarily $\kappa=c=0$, and only the quotient line contributes. When $c=0$, the empty alternating determinant contributes zero logarithm. The possibility $\kappa=0$ also allows $c>0$ for larger $r$, and then the form still has to be estimated.

Write the cost as the negative of the log determinant sum. Restriction of unit sets can only increase the cost. The quotient line contributes at least $-\beta H-O_M(1)$ for a dual of norm at most $\exp(\beta H)$. For the alternating form the change matrix enters twice, so the loss is bounded by $(c/2)\beta H+(c/R)\sum_i h(F_i)+O_M(1)$. With $\beta=\alpha/(8r)>0$ the combined first term is at most $\alpha H/8$. With $\beta=-\eta/2$ the sign reverses and the combined gain is at least $\eta H/2$. In both applications the term with $R$ can be made at most the corresponding eighth of $H$ after including the parameter $\alpha$ or $\eta$.

## Definability in the minimum argument

An external strictly decreasing sequence in a nonstandard initial segment need not stop. For example, from a nonstandard $r$ the sequence $r,r-1,r-2,\ldots$ continues through every ordinary finite number of steps. To use the minimum argument, fix the first input and take the set of ranks admitted by all program codes and auxiliary field presentations in $M$, allowing each its own rational gap and bound in $M$. Computations for a dual minimizer use only rational decisions. Height comparisons used to define a bad rank can be separate arithmetic predicates. The trace supplies those predicates, and the presentation of the new locus can be chosen from $M$ after the program has produced the enlarged rational tuple. Thus the new failure is in the very family minimized over, even if there is no computable operation taking an arbitrary point to its exact locus.
