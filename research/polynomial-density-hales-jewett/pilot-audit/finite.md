# HP-01–05. Reading the finite experiment

[First text](../root/first/binary.tex) · [Review guide](README.md) · [Diagnostic](pilot.py) · [Output](pilot.txt)

## HP-01. Exact target and ordering of choices

Lines 44–88, 119–129 and 775–794. Both laws have independent loop bits. A pair off the diagonal has either two ordered bits or one unordered bit. For a fixed $k$-set the numbers of overwritten independent bits are $k^2$ and $k(k+1)/2$. The common-exterior average equals the inner product of the two endpoint restrictions on the remaining uniform coordinates. In particular it can be positive even when both restricted means are zero.

The quantifiers fix $M,K_0$ and the rational error. First use the matrix theorem with error $\eta<\epsilon/5$, then use the largest support size for the finite conversion with the same error. One threshold works for every rational table and both models. In (3) the law on pairs may depend on that table, but the sampler from (9) is independent of it. With $a=\mathbb E g^2\le1$, the resulting lower bound is $-a/2-2\eta$. For an indicator of mean $\delta$, set $g=f-\delta$ so $a=\delta(1-\delta)$. The endpoint estimate uses $m=\lfloor N/k\rfloor$ disjoint $k$-sets in uniformly random order. For each assignment $t$ the indicators of that constant specification multiplied by $2^{d_B}$ have mean one, variance $2^{d_B}-1$ and pairwise independence conditional on the set list under the uniform cube law. The mean of the list therefore differs from one in $L^2$ by at most $2^{k^2/2}/\sqrt m$. Pairing with $f$ gives the required endpoint error since the assignments use only the independent coordinates inside the corresponding sets. Increasing $N_0$ makes both errors at most $\eta$ for the whole support. Expansion gives the term $\delta^2-2\delta\eta$ in addition to the bound for $g$. The positive range starts at a **strict** rational margin, because $\delta(3\delta-1)/2$ increases for $\delta\ge1/3$ and vanishes at the endpoint. This proves the claimed indicator implication and gives no lower bound at equality.

## HP-02. Measurement and the eligibility law

Lines 131–180. The product probabilities are well-defined over rational data even for a signed $g$. For $a>0$ the normalizing denominator of the quadratic functional is the integer or rational $\sum_x g(x)^2$. In each eligible space the four operators are
\[
 F_\xi=\tfrac14 c_\xi c_\xi^*,\qquad c_\xi=(1,\xi)^t.
\]
The complement in the ordered case can be resolved into the two rank-one projectors on $01,10$, both returning zero. Thus the full product experiment is a finite sum of squared moduli of contractions. The four matrices sum to the eligible projection, and including the complement gives identity. Identity at any inactive site follows by this summation independently of choices at other sites. Since $\sum\xi=0$, $\sum\xi^2=0$ and $\sum|\xi|^2=4$, the weighted first moment of the outcome matrices is $h|0\rangle\langle1|$. This arrow is taken in the eligible basis, so it is $4|00\rangle\langle11|$ off the diagonal in the ordered model.

The product of the active coefficients is $2^{d_B}$. Expanding the tensor against $g$ on both sides therefore gives
\[
 a \mathbb E\!\left(\prod_{i<j\in B}Z_{ij}\prod_{i\in B}z_i\right)
  =2^{-(d-d_B)}\sum_y g(y,0_{B^2})g(y,1_{B^2}).
\]
There is exactly one exterior word $y$ in each summand. Changing the ordered pair factor from four to two would give $1/2$ for $N=2$, $B=[2]$, $g=1$, in place of one. Using two independent exterior words would give zero for the sign of a loop outside $B$ in place of one.

Conditional on arbitrary observed outcomes at other sites and on eligibility, the remaining positive functional on the two-dimensional subspace gives a trace-one matrix. This can be seen directly as a nonnegative sum of outer products of two-component contractions, divided by their summed squared lengths. If the diagonal is $u,1-u$, the off-diagonal modulus is at most $\sqrt{u(1-u)}\le1/2$. Thus the one-step bound is $h/2$ at an eligible site, zero at an ineligible site. On a prefix of probability zero arbitrary bounded defaults, for example zero, suffice. No product assertion for the outcome variables is being made.

The **joint** eligibility pattern comes from diagonal projectors, hence from the equality pattern under mass $g(x)^2/\sum_y g(y)^2$. For any eligibility-only test $D$,
\[
          a\,\mathbb P_{\rm experiment}(D)
        = \mathbb E_{\rm uniform} g^2\mathbf 1_D
        \le \mathbb P_{\rm uniform}(D).
\]
Without $a$ this comparison is false. Take $g$ to indicate equality of the two ordered bits on every off-diagonal pair. The all-eligible event has probability one in the experiment and $2^{-\binom N2}$ before tilting. The weighted estimate is the one needed in (3).

## HP-03. Cut estimates and conditional histories

Lines 182–261. At fixed sets $S,T$ the rectangle sum counts an off-diagonal pair at most twice. Its real and imaginary centered increments have absolute value at most $2(4+2)=12$, and the paper's bound 16 applies. For the eligibility statistic take the independent signs before tilting and apply HP-02. In the first martingale reveal refinements in the chosen order conditional on the **whole** eligibility pattern. With $N^2$ as a bound on the number of increments, $t=\tau/512$ gives
\[
 -t\tau N^2/2+128t^2N^2=-\tau^2N^2/2048.
\]
The one-step bound follows by taking the chord of the exponential on $[-16,16]$ and using $(2j)!\ge2^j j!$. Either component in absolute value exceeding $\tau N^2/2$ covers a complex deviation of modulus $>\tau N^2$. Both signs, both components, both bad events and $4^N$ rectangles give (5) after multiplying probability by $a$.

The common partition can be produced by taking first violating rectangles using exact rational squared tests and refining in both coordinates. Its step functions are orthogonal projections in finite complex $L^2$. The new minus old projection has pairing of modulus $>\gamma$ with the violating indicator, whose norm is at most one. Its squared norm is the increase of projection energy, bounded in total by four, hence the stated bound on the number of parts follows. All these choices precede the loop experiment.

For each block $P\times Q$, the positive excess in its average after multiplication by the mass of the block is bounded by the corresponding sum of $2S-1$ when this excess is positive, divided by $N^2$. The actual diagonal contribution to the bound for $|Z'|-1$ is $-1$, so setting the comparison diagonal to zero only increases that bound. Consequently clipping costs at most $R^2\tau$ in $L^1$. In the symmetric case no clipping is needed. For rational input one can round each clipped coordinate toward zero with mesh smaller than $\gamma/2$, retaining the closed disk. Sign and magnitude tests against each grid coordinate can be made on the original rational block average by squaring. The rounded matrix remains constant on the whole block **including the diagonal**. Only the earlier observed edge matrix is prescribed to have zero diagonal.

## HP-04. With replacement, predictable loops and the uniform cutoff

Lines 188–196 and 262–293. For the telescoping edge term condition on all sampled positions except the changed pair. The remaining factors have the form of a scalar, a function of the first free vertex, and a function of the other. This uses independence of positions with replacement, even when the sampled values happen to coincide. On a finite space each complex unit-bounded factor is a combination of indicators of total absolute weight at most four by decomposing both signs of each real component into nested level sets. Scaling the other factors gives the stated $16b_k4^{b_k}$ estimate. Working conditionally on distinct sampled values would invalidate this factorization. The initial conversion to replacement costs at most $2\cdot4^{b_k}\binom{k}{2}/N$ by coupling away index collisions.

With block-constant $W$, taking independent positions reduces the vertex vector to its part averages, since one can condition first on the ordered sequence of part indices. Each difference $z_i-z'_i$ has modulus at most three. Within a fixed part its conditional second moment summed over indices is at most $9|P|$, since each cross term has conditional expectation zero given the edge history by revealing up to the later loop. Summing the first moment estimates and using Cauchy–Schwarz gives $3\sqrt{R/N}$. These means are allowed to depend on the preceding outcomes. A partition depending on the final loop values would not work. For $g=1$ the loop outcome is $2$ with probability $1/2$ and $2\mathrm i,-2\mathrm i$ each with probability $1/4$, and its conditional mean is one. Partitioning by the observed loop outcomes gives expected part-averaged $L^1$ error $(1+\sqrt5)/2$ for every $N$, contradicting any $3\sqrt{3/N}$ bound for large $N$. This is a control for the observation order, not an objection to the actual proof.

Take zero output on bad edge histories. The $a$-weighted cost is bounded by (5) times $4^{b_K}$, within the stated factor 16. On the others combine the cut bound, the vertex telescoping and the collision term. Choose $\gamma$ before $R$, then $\tau$ after $R$. With $\tau^2N/2048\ge4$, one has $4^N\exp(-\tau^2N^2/2048)\le 2^{-N}$ using $\exp(4)>8$. For the remaining terms choose $N_0$ by rational comparisons after squaring nonnegative quantities. This order is independent of $a$, the function, the particular realization and the model. If $a=0$ every value of $g$ is zero and the law can be a single zero pair.

## HP-05. Reproduction of the small controls

Run `python3 pilot.py | diff -u pilot.txt -` with Python 3.9.6 and the standard library. The test function has integer numerator $((7x^2+11x+\lfloor x/5\rfloor+3)\bmod 13)-6$ and denominator six, with $x$ the row-ordered bit code in each model. For each $N=1,2,3$ the program enumerates the four phases and refines a complementary projector to its individual basis states. It forms amplitudes by integer Gaussian addition, with phase exponent negated for the conjugate row. For $b$ total tensor sites and $e$ eligible sites, the common numerator of a refined probability is $4^{b-e}$ times the squared Gaussian amplitude using those integer numerators. Its denominator is $4^b$ times the sum of their squares. The program combines the two complementary outcomes, checks total mass, joint eligibility masses and every prefix conditional bound, and compares every nonempty square moment with an independent direct common-exterior sum over the bit words. Zero-mass prefixes are included harmlessly. The final test also checks the polynomial arithmetic of [HP-12](sampler.md). All computations are exact. The two elementary controls printed for altered scales and endpoint independence illustrate their failures directly. These diagnostics supplement the mathematical proof above.
