# A degree bound before a coefficient bound

Working note, 18 December 2026 UTC. Product of marked rational lines.
The letters in this note are local. This is an original mathematical
worksheet for the contact argument.

## The quantifiers

The geometric application may know only that an affine tuple of
rationals has no equation of a given finite degree and very small
coefficient height. If one asks for degree depending on the lower
bound for coefficient height, the application needs a fixed point of
two unrelated functions. There is a way to arrange the choices in
the opposite order.

Take $r$ pairs, $m=2r$, $d_i$ marks per pair, all heights bounded by
$WH$, and an excess $\delta H$ in the desired joint count. The
factorization and rounding of §6 of the OpenAI manuscript require
only these data to choose $E$, a maximum number of patterns,
$\epsilon$, the Witt length $s$ and the degree factor $A$. In the
elimination step start the sequence at $(m+1)A$ and iterate
$a\mapsto a(1+a)$ for $m(s-1)$ steps. Denote the final integer by
$D$. It can be fixed without the marks, without the tuple and before
the coefficient bound. Later require that all nonzero integral
polynomials of total degree $\le D$ vanishing on the affine ratios
have logarithmic coefficient maximum $>\sigma H$, for a supplied
positive rational $\sigma$.

## A finite substitute for rescaling over the small field

Let $\ell=\binom{m+D}{m}$. Write $L=\mu H+\log 2$ with $\mu H$
the mark-height bound. Select on each pair the form of least
absolute value and complete to a unimodular pair. Extended Euclid
with reduced coefficient gives entries of size at most $e^{\mu H}$.
For integer primitive point pairs $z_i$, write their images as $u_i$.
For small $c$ consider a nonzero polynomial $P$ in all $m$ variables
of total degree $\le D$ and coefficients of size at most $e^{2cH}$.
The coefficients of
$$
 P(t_1u_1,\ldots,t_ru_r)
$$
as a polynomial in the $t_i$ are the evaluations of its
multihomogeneous components. A nonzero component, pulled back through
the unimodular matrices, is nonzero and multihomogeneous of the same
multidegree. Dehomogenizing in each pair is injective on that
multidegree. The resulting affine polynomial has the required degree
and log coefficient maximum at most
$$
 2cH+\log\ell+DL.
$$
Thus the displayed polynomial in the $t_i$ is nonzero provided
$2c\le\sigma/4$, $D\mu\le\sigma/4$, $H$ sufficiently large.

A nonzero polynomial of total degree $D$ has at most $D N^{r-1}$ zeros
on a product of sets of size $N$ by separating its leading coefficient
in the last variable. There are at most $3^\ell e^{2c\ell H}$
candidate polynomials. For $m\lambda\le\delta/8$ and
$2c\ell\le\lambda/4$, a box of side $\lfloor e^{\lambda H}\rfloor$
leaves a common good scaling. All $m$ entries then have no short
polynomial relation, including relations on individual entries.
The price in the sum of heights is at most $m\lambda H$.

## Loss accounting at the places

With $d=\sum_i d_i$ and $h_i=h(y_i)$, two distinct primitive
marked forms recover each point pair at cost $L$ at infinity. At
least $d_i-1$ log absolute values reach $h_i-L$. The smallest
one cancels against the new first coordinate and the second costs
at most $h_i+L$. At a finite prime discard every valuation except
a largest one per factor. Each discarded valuation is bounded by
the valuation of the determinant against the retained form, since
the original pair is primitive. At this prime each discarded
valuation uses a different unordered pair. Summed over primes the
loss is at most $d^2 L$. The total archimedean and collision loss
is therefore at most $(d+d^2)L$.

If $S$ is the sum of retained valuations with log-prime weights,
$S\le d(W+2)H$ for $\mu\le1$ and $H\ge1$. At a prime with vector
$(v_i)$, set $a=\max(1,\lfloor\max v_i/E\rfloor)$ and
$e_i=\lfloor v_i/a\rfloor$. For $a=1$ there is no loss in
converting $\sum v_i-1$ to $a(\sum e_i-1)$. For $a>1$ the loss
is $\sum(v_i-ae_i)+a-1\le(r+1)\max v_i/E$. A pattern records the
selected forms and $e_i$, with one divisor $g$ the product of $q^a$
over the primes of this pattern. One retains
$(\sum e_i-1)\log g$ in total for this pattern. Two simple
contacts on different lines at a single prime give one unit.
Treating the prime independently on each line would give zero.

Choose the archimedean and collision loss $\le\delta H/8$, the
rounding loss $\le\delta H/8$, and pay $\le\delta H/8$ in scaling.
The strict excess still exceeds $\delta H/2$. For
$b=\max(0,\lfloor (\sum e_i-1-\epsilon)A\rfloor)$, the further
cost of $(\epsilon+1/A)S$ and the factor $1+\epsilon$ on the
coordinate heights can be kept below $\delta H/4$.

## Short rows and a logical caution

For $a=(x^\beta)_{|\beta|\le D}$ take $t$ with $\log t\ge MH$
where $M>D(W+3)+2$. In $\Lambda=\mathbb Z a+t\mathbb Z^\ell$ a
basis is $a$ and the multiples by $t$ of all the coordinate vectors
except the constant one. Since $a_0=1$, no invariant-factor
calculation is needed. Its dual consists of $b/t$ with integral $b$
and $b\cdot a\equiv0\pmod t$. For $\|b\|_2<e^{2cH}$ this is an
equality in the integers. It forces $b=0$ by scaling. A
size-reduced rational basis as in the lattice lemma therefore
supplies all $\ell$ independent rows with bound $t e^{-cH}$ for
large $H$.

The input-dependent $c$ controls the later degree saving, so it can
force a very large number $n$ of simulation channels. To lift small
integer labels one needs the coefficients of the transformed
marked forms to have log height at most $e^{-400nB}(C+1)H$.
Hence $\mu$ must be chosen *after* $n$, and the construction of
$n$ has to use bounds uniform in the point, the marks and $\mu$.
A proof with an unspecified fixed positive $\mu$ at the outset does
not supply the needed order of quantifiers.
