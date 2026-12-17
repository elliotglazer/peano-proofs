# Prime gaps of 156. Notes on the distribution estimates

Mathematical working notes of 17 December 2026, written with the second working paper. These calculations expand the arguments of the [158 manuscript](../SOURCES.md#source-tree-for-a) for the hypotheses of Liu's sixth version. They accompany §§8–11, 14 and Appendices A–F of the [article](../prime-gaps-156-pa.pdf). The [first working paper](../../history/editions/ad6674580fd3-prime-gaps-156-pa.tex) still used the intermediate estimates by reference.

## 1. How much of the geometry must be internal?

The four analytic estimates involve a uniform quantifier over the smoothing scale, so proving their truth in ordinary mathematics would leave a logical problem. But an implication from a fixed finite-field inequality to the analytic estimates may be proved first. A universal sentence on primes is enough. No upper bound on the degree of a finite covering or on the precision of a cohomology calculation enters the statement.

The four kernels have a useful explicit constant. If $r,b,E$ bound rank, Swan sum and discarded Euclidean norm after renormalizing the first column by $\sqrt p$, the next convolution needs at most five fixed exceptional points in the new coordinate. At any fibre the compactly supported Euler formula gives a rank or normalized sum bound $5(3r)+3b+r$. For the output $|\chi_c|\le4r+b+5(16r+3b)$ by comparing the sum of translates over the old input and over the nonzero differences. Consequently the three new quantities together are at most

$$
 (1+2)(16r+3b)+(4r+b)+5(16r+3b)+4E+\sqrt5(16r+3b).
$$

This is below $256(r+b+E)$ for nonzero total. Start with $(3,1,0)$ and iterate exactly three times. Hence $4\cdot256^3$ would suffice if the geometric constructions are justified. Using $10^9$ avoids the need to optimize small constants. This computation is conditional on the construction and the weight argument. It does not give a way to infer estimates at arbitrarily large primes by interpolation.

For a particular prime the comparisons are much simpler. Each squared expression is real in the group ring evaluation at roots of order dividing $p(p-1)$. After clearing positive denominators an integer vector suffices. If the multiplicity of zero in the circulant's characteristic polynomial is positive, its constant term vanishes and cannot be used. The lowest *nonzero* coefficient gives the product of all nonzero eigenvalues, with sign. Thus the bound in §8.2 works also at equality, without factoring a cyclotomic polynomial. In [local156.py](../../../scripts/prime-gaps-156/local156.py) only the simpler identities at roots of prime order are tested, by comparing integer vectors modulo a constant vector.

## 2. Two poles, two subtractions

Let $d=b'-b\ne0$. In the double Fourier coefficient of $\overline R(b)R(b')$, the substitution $u=j+Eb,v=j+Eb'$ gives

$$
 -C d/(uv)-(h-\nu b')u/d+(h-\nu b)v/d .
$$

There are two independent corrections. Exclude the spurious $u=v$ terms in the completed bilinear sum even for a nonzero frequency. If both linear coefficients vanish, the completed sum is $1-p$ by summing $v$ first, whereas the convention $pK_3(0)=1$ accounts for only the $1$. The further $-p$ is necessary. Omitting it fails already at $p=2$. This has no bearing on the value of the actual kernel on the diagonal of the convolution matrix, which is set to zero.

For the integral rows of the incidence estimate, $(d,y)=w$ cancels out of the phase modulo $d$. The unit test modulo $w$ survives. The same rule applies after extracting the full part $v$ of $\lambda$ supported on $m$ and putting $g=(m,v)$. The column must still satisfy $(k+Bw/f,g)=1$. If $m$ is prime and $m\mid\lambda$, the local numerator vanishes and the phase equals one precisely at the permitted denominators. Treating the factor as the constant one would count a forbidden residue.

## 3. The two periods depend on the removed primes

With the periods $a,b$ fixed, the first shift average acts on the tensor factors for $q/a$. Specifically, in the first square, if $M(H)=A(H)B(H)$ with $A$ on $a$, then

$$
 \left|\sum_H\langle A(H)^*V,\sum_l c_{H,l}B(H+al)V\rangle\right|^2
 \le \sum_H\|A(H)^*V\|^2\,\sum_H\|\sum_l c_{H,l}B(H+al)V\|^2 .
$$

Every cross term in the last square has the form $V^*(I_a\otimes B_1^* B_2)V$. Repeating on $b$ gives an identity on $ab$ and therefore a restriction on the two *original* column indices. Replacing the original quadratic form by a matrix norm before these steps loses the factor $1+Z/(ab)$.

On the short terminal rows it is essential to choose the periods after learning the divisor $g$ of the large modulus in the incidence estimate. The first copy $sv_1$ determines the two original private factors. Allocate an auxiliary copy of $v_2$ and only then delete the common part $v_0=(v_1,v_2)$ and the primes of $g$. The volume loss is at most $\xi+G$ millionths in logarithmic units. The term $[q]-2[Z]$ contains the compensating $+\xi+G$. If the positive term is discarded while the negative term is retained, row 18 has no useful margin.

The sixth line of (B.12) simplifies, with $A=4T-1700000-a_0$, to $8599276-16T-47A$. It equals one on S18 and S79. Lowering either threshold by a single unit increases $A$ by one and changes that margin to $-46$. This is the motivation for the two negative tests in [powers156.py](../../../scripts/prime-gaps-156/powers156.py). The script computes the unsimplified expression first.

An independent choice between norm and entry bounds is needed for the short smooth rows. At the top of C5 before the small retreats take $n=\rho=.375$ and $b=n-h$. Then $c=.414888$, and the last norm exponent $h-\rho-b+3c/2$ is positive. At the top of the ordinary range take $n=.448$, $e_1=e_2=0$. The entry exponent $2(n+h-\rho)+c-2b$ is positive. Thus neither bound in isolation proves both estimates.

## 4. Both large sieve transformations

In the ratio-height transformation the omitted primes in $D$ are the ones lost from the two equal-power factors of the primitive conductor. Keeping the Euler product in a quotient makes the value at $s=1/2$ exactly one. A bound for the quotient before taking the residue cannot prove cancellation. The poles at $1\pm i\tau$ for conductor one are separate. For those, taking absolute values of the polar parts individually when $|\tau|\ll1$ yields a kernel proportional to $1/|\tau|$, which is not locally integrable. The numerator of their sum is a first difference of one analytic function at fixed $\tau$. Its derivative is bounded by the local Euler product times a logarithmic factor. This is uniform at coinciding times.

In the other transformation the factor $d$ in the complementary determinant is inserted by inversion of $(q,g)=1$. The modulus of the angular characters is $krda$. For fixed $D=da$ the cutoff on $rsD$ does not change when $d$ runs through divisors of $(D,g)$. For example at $D=p\mid g$, the contributions from $(d,a)=(1,p)$ and $(p,1)$ sum to zero. Using the cutoff $rsa\le J$ would keep just the second contribution when $J/p<rs\le J$. This would leave an extraneous main term. After cancellation of the constants the negative constant at $m=0$ remains in the analytic remainder. The low-$H$ proof uses the power $|z|^{13+i y}$, which admits all eight derivatives used for the majorant across zero.

## 5. The two kinds of diagonal

The positive determinant kernel is an equivalence relation on primitive pairs modulo prime powers up to unit scaling. Take $v=4$, $(a,b)=(2,1)$ and $(c,e)=(2,3)$. Then $v\mid ae-cb$, $j=2,k=1,n=2$. Requiring $(n,j)=1$ would discard a valid pair. The regression cases in [local156.py](../../../scripts/prime-gaps-156/local156.py) include 1354 admissible instances with $(n,jk)>1$.

There is an exact diagonal of positive rationals in the original character sum and there are local diagonal fibres in its transformed nonzero determinants. Only the first is bounded separately at the start. For $p^i\Vert G$, $i>0$, the two local arguments coincide. As $n,r$ vary over units, $n^3 r^{-2}$ has uniform distribution, even when the cube map alone fails to be surjective. Each such fibre gives the uniform distribution on equal pairs with total mass $p^{-i}$. At $i=0$ the mass of each distinct ordered pair is $(p-1)^{-2}$. Summing the positive valuations gives $1/(p-1)$, which restores the independent product measure. Only at this stage does centering the global Kloosterman function annihilate the principal contribution. At $p=2$ the distinct-pair part is empty and the entire argument comes from the positive valuations.

## 6. The last use of the ordinary mean

For the marked Selberg square, collect $\sum_{M[e,e']=t}c(M)b_e b_{e'}$ before applying the one-smooth estimate. This gives a coefficient on $t\le x^{.552}$ independent of the progression modulus. At a prime forced by $t$ and by an imposed congruence from another site, the two required residues are different. In the main term the condition $(t,q)=1$ is exactly this consistency condition. At the primes of $M$ the extra site's divisor test contributes no factor and the other sites have value $1/(p-1)$. The total cost of the nonempty behaviours there is $O(\sum_{p\mid M}1/p)$ after taking the normalized Euler majorant.

These notes concern the analytic implication of Theorem 1.2. The uniform geometric inputs and the numerical positivity condition have distinct outstanding checks in the [findings](../REVIEW.md).

## 7. From small support to a sum of absolute discrepancies

Further working calculation for the first release, 17 December 2026. The last sentence of §6 records the state at W95. The [findings](../REVIEW.md) cover the later arguments.

I wrote the term in Lemma 14.2 as $A(v)=U(v)+D(v)$, where $U$ denotes the sum with the reduced-class means and $D$ is the whole signed discrepancy, including the actual array coefficients. Suppose $v=v_*+E$ after smoothing the cutoff walls. Reserving the rough-label calculation of $U(v)$, the expression to estimate is

$$
A(v)-U(v)=D(v_*)+A(E)-U(E).
$$

This identity avoids an invalid order of absolute values. The small-support estimate for $A(E)$ uses fourth moments of the arrays on integers, before passing to moduli. The same estimate would not follow merely by grouping $E$ by progressions and summing the maxima at different residue classes. For $U(E)$ no such maximum is present. Even though $E$ need not be rough, dropping its residual unit mask gives an absolute bound by the product of $\sum |E|$ and the harmonic sum of $\tau(q)^9/\varphi(q)$. When the support has size $xL^{-A}$, Cauchy's inequality and the fixed divisor moments give $xL^{O(1)-A/2}$ for the first factor. The second factor costs a fixed power of $L$. With the common normalization this is enough for arbitrarily large fixed $A$. Absolute discrepancies against coherent classes are now needed only on the separated part $v_*$. This also explains why an exceptional set is removed before the Fourier integrals.

For the replacement lemma the least S threshold is $.400074$ and the greatest $.428231$. Together with the five C thresholds the possible values of $1-2a$ stay in $[.07,.199852]$. Thus the sixteen-fold vanishing in the convolution inverse is available on every row with the same cutoff on the Möbius factor.

## 8. The small margin on S18 and S79

Work in millionths of an exponent until the final line. The sixth difference in (B.12) is one on two rows. This is a surplus before division by eight, so one has to check the displacement of both logarithmic period targets and the argument of the fourth root. Let $\epsilon=10^{-15}$ and write $u=10^6\epsilon$. In the table below all costs are multiples of $u$, apart from terms tending to zero with $x$.

| Quantity | Source of the cost | Bound |
| --- | --- | --- |
| $\sigma$ | Initial downward displacement | 12 |
| $[H]$ | $1+12$ | 13 |
| $[\Delta]$ | $20+2\cdot13$ | 46 |
| $[V]$ | $5+13$ | 18 |
| $[q]$ | $12+46+18$ | 76 |
| $[Z],[J_*]$ | $13+18+46$ | 77 |
| $[U]$ | $76+46$ | 122 |
| Middle exponent of (B.6) | $76/2+26+77$ | 141 |
| $E$ | $3\cdot76/2+26+77+46$ | 263 |

The exponents of $v_0$ and $g$ are exact in this calculation. Their losses in $[P]$ have already been paid from $[q]-2[Z]$. The margin at issue is $[q]+[P]-2[Z]-8E$. Its displacement is at most $(76+154+2104)u+o(1)=2334u+o(1)$. There is no additional fixed displacement from achieving the periods since the targets $L_1,L_2$ are actual targets and the density width above two is $o(1)$. In particular, after the outside $x^\epsilon$ and allowing $x^\epsilon$ again for all the remaining subpower factors, the least saving in these units is at least

$$
 1/8-(2334/8+2)10^{-9}-o(1)>1/16.
$$

For this comparison the first term of (B.6) has its own $x^{-20\epsilon}$ bound. It would be a mistake to charge the errors of the projected exponents against that term. The [integer test](../../../scripts/prime-gaps-156/powers156.py) checks both statements and rejects $\epsilon=10^{-9}$ for this particular allowance. A failure of that allowance is not a counterexample to the original estimate.
