# Why the transition moved to a power of two

Development note for the second paper, 17 December 2026. The
[title and arithmetic claims](../../v2/goldbach-isigma1.tex)
give the adopted result. This note describes the estimates that
drove the choice, including two places where stronger tentative
bounds would fail.

## Which term dominates

Let $N$ be the integer to represent, $T$ the damping scale and
$L=\log T$. The mean square costs about $TL/2$. Away from the
principal peaks, the largest term in the pointwise bound comes
from the zeros in the contour shift. At $X=qr=c\sqrt T$ its
shape is
$$
                 A\sqrt{TX}(\log X+B).
$$
For orientation only, compare
$$
 \frac{.507TL\,A\sqrt{TX}(\log X+B)}{.63N^2\exp(-N/T)}
$$
at $N=2^{38}$, before auxiliary terms, arc errors and removal of
proper powers. The following decimals are approximate planning
values. The extrapolations of earlier constants are outside the
earlier theorem's stated range. They are not estimates used as
lemmas.

| $T/N$ | $c$ | $A$ | $B$ | Ratio |
|---|---:|---:|---:|---:|
| 1 | 3.55 | 1.045 | 4 | 2.889 |
| 1/2 | 3.55 | 1.045 | 4 | 2.230 |
| 1/2 | 2.7 | 1.045 | 4 | 1.916 |
| 1/2 | 2.7 | .64 | −1 | .844 |

The pointwise estimate matters more here than a small improvement
in the absolute tail of the principal integral. Keeping just the
powers of $T$, the large term varies as $T^{7/4}$. Relative to the
principal coefficient, the resulting cost at $a=N/T$ is proportional
to $e^a a^{-7/4}$. Its minimum is at $a=7/4$. The choice $a=2$
keeps both scales dyadic and simplifies the energy calculation.

The numerical gains in [the new section](large.tex) use all of the
following changes together.

* Pair opposite zero ordinates in the contour estimates for $\chi$
  and $\bar\chi$. Both waves have the same twist. The Gamma factors
  now use $\cosh(t\arg z)$, leading to [TG-X01](gamma.md).
* Set the Poisson radius to $.65r$. The individual upper estimate
  from the earlier proof applies at $R\ge1$. At small $r$, estimating
  each logarithmic derivative in absolute value at $1/2+.65r$
  would also give poor constants. Instead bound all absolute
  character coefficients by $\sqrt q/\varphi(q)$ before applying
  the paired estimate. This leaves an unweighted sum of real
  logarithmic derivatives. For each prime power $p^j$ the primitive
  characters inducing characters modulo $q$ have nonnegative total
  value. This holds even if $p\mid q$ by orthogonality on the part
  of $q$ prime to $p$. It would fail if only the characters of
  exact conductor $q$ were retained. At $q=3,p^j=2$ the sole
  primitive character has value $-1$.
* Keep the geometrical constraint on the denominator and approximation
  error jointly. The shortest-vector argument below costs $2.7\sqrt T$
  and gives $d^2\le2.7^2 N/2<4N$.
* The cubic replacement on a major arc has a term
  $4.5E_0|S_T|^2$, and the minor-arc bound uses
  $(.60T/L)|S_T|^2$. Since $E_0=.042T/L$, take the larger of the
  two coefficients on the disjoint pieces before integrating.
  Separately paying for the whole energy twice would exceed the
  main term with these constants.
* Stop at $2^{38}$. The computation below that endpoint needs
  only the three elementary sieves of [the cover](cover.py).
  The extra processing for a sparse progression in the earlier
  version disappears. The [initial scans](trials.py) used sample
  lengths, so the [scan output](trials.txt) is exploratory. A
  first exploratory run needed the substitution of
  `bin(holes).count('1')` for `int.bit_count` on Python 3.9.
  The cover checks every required position. It does not use
  any input from the scan.

## Two adverse tests

The constant $.62$ applies to a mean. For a single term take
$r\ge10$, $|t|=r$ and the sign with $t\arg z>0$. One may use,
for instance, $\tau=2^{37}$ and $\beta=-2/\tau$. Set
$a=r(\pi/2-|\arg z|)$. By the integral bound for arcsine,
or by $y\le\tan y$ for $y=\pi/2-|\arg z|$,
$$
       a\le(1-1/r^2)^{-1/2}\le1.01 .
$$
With $\lambda=.65$ the ratio of the single Gamma term to
$\sqrt r P_{\lambda r}(t)$ is at least
$$
        \frac{\sqrt\pi}{2\lambda}(\lambda^2+1)e^{-1.01}>.62
$$
by $\cosh(\pi r)\le e^{\pi r}$ and
$\exp(1.01)\le2.71829/(1-.01)$. This test concerns the
pointwise kernel. It makes no claim about the location of a zero.

For the denominator bound, $2.69$ in place of $2.7$ fails
for unrestricted rational samples. Let
$$
 N=367556000001,\quad T=N/2,\quad
 k=10^6,\quad \alpha=2/(2k+1),\quad
 B=6.28318 T,\quad s=B/(2k+1).
$$
In the lattice of vectors $(j,B(j\alpha-a))$, $(j,a)\in\mathbb Z^2$,
take $v=(k,-s)$ and $w=(k+1,s)$. Their integer pairs $(k,1)$
and $(k+1,1)$ have determinant $-1$, so these are a basis.
With $A=|v|^2$ direct rational comparison gives
$$
       A>(2.69)^2T,\qquad A\le |w|^2,
       \qquad 2|\langle v,w\rangle|\le A .
$$
Every nonzero integer combination $iv+jw$ thus has squared
length at least $A(i^2+j^2-|ij|)\ge A$. Replacing $B$ by
$2\pi T$ can only increase the norm at fixed integer pair.
The sample is on the minor arcs. Indeed $L<27$ by
$2.7^{27}>T$, so $Q<744$ and all radii are below $55/T$.
Then $55/T<\alpha<1/744-55/T$. This near-equilateral example
tests the actual range of the wave argument rather than the
constant in an unrelated circle approximation.

The lower bounds for these two examples, the combined energy
budget, and exact finite character and lattice tests are in
[the diagnostics](checks/range.py). The analytic proof itself
uses the explicit scalar bounds given in the paper.
