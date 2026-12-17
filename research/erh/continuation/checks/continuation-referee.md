# Referee check of analytic continuation and the rational zero certificate

16 December 2026, Pacific time. I checked §4 against Definition `st:bad` and the analytic uses in §§5–7. I found no unresolved mathematical objection at the versions below. The original Mellin text had one endpoint wording problem concerning the logarithm of a vanishing factor. The gamma revision resolves it. The actual inequalities, including the explicit constant used by the verifier, hold in both versions when the finite factors are estimated in modulus.

## ER-RF-AN1. Scope and versions

Text | Lines used | SHA256
--- | --- | ---
[Analysis, Mellin](../drafts/analysis/mellin.tex) | 1–623 | `42ab1bee607c8b0f495b14a6871e24248e7b36877a64c2149b41f8bdfc1c9ac3`
[Analysis, gamma](../drafts/analysis/gamma.tex) | 1–623, replacement at 233–235 | `996e914ab5e5ecb6d8ef05fddb798b99a210c61637a937809e6fb2eb9c3f8fa3`
[Statement](../drafts/statement/precision.tex) | 1–120 | `bdc896e17f17944f3e3b866646dd24fb1b6e8a13191787880e6efdd8ec8b3d51`
[Zero](../drafts/zero/precision.tex) | 1–115 | `9705fe54fdb0145e50d4f3807eb471cb56014312c913cd38594e1d2dea5ee14d`
[Fields](../drafts/fields/place-conventions.tex) | Integral bases, ideals, places, Frobenius, units | `4b72686664641306e3d1be0d1efe80c13feb537b6d8cae6428a7dd697e7c87cc`
[Foundations](../drafts/foundations/clarifications.tex) | `fo:fourier` and `fo:complex` | `a629b21a70738df8245d1044b5c1fa961785914833f3fcfceab622566dc9b414`
[Foundations, substitution](../drafts/foundations/substitution.tex) | Linear changes of variables at 300–326, arc subdivision at 365–377 | `7bf97e52587cca2468a2b31063ff57983f17338f7b31ee1c11f0001d470f867b`
[Reciprocity](../drafts/reciprocity/clarifications.tex) | 1–45, 325–463, 517–629 | `817342c3fa1084918c82ad965f39aa213cfae3ffd99704a807f1883bdc1e5795`
[Primes](../drafts/primes/02-primes.tex) | 14–604, especially 108–233 and 365–529 | `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b`
[Conclusion](../drafts/conclusion/fixed-q.tex) | Opening use of `ze:exact` and `pr:target` | `d92667b98a997caffb55c85069c24ed6f7aca6d5387c3a4a6e5c396a84e0f44b`
[Finite examples program](check_zero.py) | Arithmetic functions for the additional examples in ER-RF-AN9 | `efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1`

I used the paper proofs of the field and calculus inputs, in particular finite ideal factorization, the class and unit computations, weak approximation, Fourier uniqueness, Cauchy estimates, the finite zero list, residues and the boundary comparison for counting zeros. This review concerns the mathematical estimates and their application. The general construction of arithmetic calculus, local norm indices in cyclic reciprocity, and the rounding after the weighted prime estimate have separate checks. The [analytic record](analysis.md), [numerical examples](zero-tests.md), [cyclic review](primes-reciprocity.md) and [prime estimate review](prime-gain-referee.md) give related checks. No external nonvanishing theorem, prime distribution theorem, class number formula, or assertion on the critical strip is needed for the analytic continuation.

## ER-RF-AN2. Ray groups, characters and the half-plane of convergence

Analysis 14–132. For a nonzero integral ideal $\mathfrak a$ and every $\mathfrak p$ in the finite support $S$, choose a nonzero class of $\mathfrak a/\mathfrak p\mathfrak a$. A simultaneous representative $x$ by the ideal Chinese remainder calculation has $\operatorname{ord}_{\mathfrak p}(x)=\operatorname{ord}_{\mathfrak p}(\mathfrak a)$ there. Thus $(x)\mathfrak a^{-1}$ gives an integral representative prime to the modulus of the inverse ordinary class. This includes the empty list by any $0\ne x\in\mathfrak a$. Inversion permutes classes. The map of elements of order zero at $S$ to the finite product of unit residues and prescribed real signs is onto by simultaneous approximation. Its kernel maps to the stipulated ray generators, and identifying principal ideals precisely quotients out unit images. In particular a restriction of a character to principal ideals has the stated decomposition $\omega\,\operatorname{sgn}_\epsilon$. When this is trivial both factors are trivial because all sign and unit-residue pairs are attained. This includes the one-element residue group for the unit ideal. A character with trivial restriction is an ordinary class character.

The proof of finite orthogonality works even at input-dependent group order. Adjoining an element of order $b$ modulo a subgroup requires a $b$th root of the value on its $b$th power. Exactly $b$ distinct values work and their orders divide the size of the new subgroup. Starting on one cyclic subgroup separates each nonidentity element. Translation gives the two orthogonality relations, one for elements and one for characters.

At each rational prime $p$ the absolute Euler factor of $\zeta_K(\sigma)$ is
\[
 \prod_{\mathfrak p\mid p}(1-p^{-f_{\mathfrak p}\sigma})^{-1}
 \le (1-p^{-\sigma})^{-d}.
\]
Every $f_{\mathfrak p}\ge1$ and the number of factors is at most $d$, including wild primes. The integral comparison gives $\zeta_{\mathbb Q}(\sigma)\le1+1/(\sigma-1)$. These inequalities apply to partial products first. Each finite norm cutoff involves only finitely many rational primes and ideals, giving the absolute series bound by exhaustion. For $\sigma\ge1+\eta$ and $N\mathfrak a>B$, extracting $(N\mathfrak a)^{-\eta/2}$ gives the stated tail. An extra logarithmic power is absorbed by $(\log x)^j/j!\le x^\alpha/\alpha^j$ with $\alpha$ smaller than the remaining margin. The logarithm series is absolutely bounded since each nonzero prime power names a distinct ideal and the factor $1/\nu$ is at most one. Exponentiation gives the Euler product, so there are no zeros on $\Re s>1$. This also fixes the sign of the logarithmic derivative used in Primes.

## ER-RF-AN3. Checking the constants in Fourier summation and the unit integral

Analysis 134–213 and 248–379. The product formula in Fields 341–369 uses the normalized weights $n_v/d$. The finite contribution multiplied by $d$ is $-\sum_{\mathfrak p} f_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(x)\log p$. At infinity the sum with the unnormalized weights $n_v=1,2$ is $\log|N_{K/\mathbb Q}x|$. Thus the logarithms of units lie in $\sum n_v u_v=0$, and $V(y)=\prod y_v^{n_v}$ contains the full norm powers. Using $n_v/d$ inside $V$ would be incorrect.

* At a complex place the real matrix of $2\Re(zw)$ has diagonal $2,-2$. Its self-dual area element is $2\,dx\,dy$ by rescaling each coordinate by $\sqrt2$ and reversing the second frequency. Passing from two complex embedding rows to real and imaginary parts divides the absolute determinant by two. Precisely this area factor restores it. The covolume is $\sqrt D\,N\mathfrak a$ in the measure of Analysis and $2^{-r_2}\sqrt D\,N\mathfrak a$ in ordinary real coordinates. At real places the transform of $xe^{-\pi x^2}$ is $-iw e^{-\pi w^2}$ by differentiating with the negative frequency convention. The positive sign in $e^{2\pi i[a,\xi]}$ comes from Fourier synthesis in the shift variable.
* The trace-dual lattice consists of the $x$ with $x\mathfrak a$ in the trace dual of $\mathcal O$. Indeed one can pair also against $u\mathfrak a$ for every $u\in\mathcal O$. Its norm is $1/(D N\mathfrak a)$ by the inverse integral Gram matrix. For the cosets of $\mathfrak m\mathfrak b$ the denominator in the Poisson sum becomes $\sqrt D\,N\mathfrak m\,t$ since $V(y)=t/N\mathfrak b$. The residue classes represented in $\mathfrak b$ are all classes once because $\mathfrak b$ and $\mathfrak m$ are coprime.
* For a real place the substitution $v=\pi y^2|x|^2$ gives $\tfrac12\pi^{-(s+\epsilon)/2}\Gamma((s+\epsilon)/2)|x|^{-s}\operatorname{sgn}(x)^\epsilon$. For a complex place $v=2\pi y^2|x|^2$ gives $\tfrac12(2\pi)^{-s}\Gamma(s)|x|^{-2s}$. The radial integral uses $dy/y$ at both kinds of places, giving $2^{-l}$ in total.
* If $u$ is a unit, changing the summation variable by $u$ induces a translation by $\log|v(u)|$ of the unit coordinates. The character value $\omega(u)$ times the sign polynomial's factor equals one. Rotations in complex coordinates do not affect the Gaussian. All units in a fiber of the log map contribute, including those with nontrivial sign or residue separately. There are exactly $w_K$ of them. For the representative $x$ with $\mathfrak a=(x)\mathfrak b^{-1}$ the product of the phase and normalization is
\[
 \overline{\chi(\mathfrak b)}\,\omega(x)\operatorname{sgn}_\epsilon(x)
 (N\mathfrak b)^s|Nx|^{-s}=\chi(\mathfrak a)(N\mathfrak a)^{-s}.
\]
This checks both the conjugation and the inverse class in `an:unfold`.

The linear substitution from a log-unit basis and $\log t$ to $\log y$ has matrix with the basis columns followed by $d^{-1}\mathbf1$. Its inverse is bounded for each field, since the last column has weighted sum one. Boxes in the two systems exhaust one another. Taking absolute values first, every finite truncation is bounded by $w_K2^{-l}G_\epsilon(\sigma)\zeta_K(\sigma)$ for $\sigma>1$ after the orbit integrals are enlarged to their full domains. Conversely one may truncate the ideal list first and enlarge the boxes of translates. Uniform lattice convergence on compact $t$ intervals and exhaustion by these boxes give the same positive integral, hence also the complex identity. The revision at Analysis 360–379 explicitly justifies this change of variables. I checked also the substitution revision of Foundations. Its simultaneous polytope images and the mesh controlling subarc diameters give the linear substitution and contour approximation used here. The Fourier and holomorphic input statements are unchanged. No assumption about the behavior of the prime sums near one entered the unfolding.

## ER-RF-AN4. Principal residues and exceptional examples

Analysis 248–321 and 381–417. For large $t$ the zero lattice point survives only for $\mathfrak m=\mathcal O$ and $\epsilon=0$. For small $t$ the zero frequency survives only at zero parity and with nonzero residue sum. This requires the trivial character on unit residues, by finite orthogonality. Whenever either term survives a nonprincipal ray character must then be a nontrivial ordinary class character, so the sum over the ordinary class representatives kills the term. For the principal character
\[
 B_1=\frac{R_K h_K}{\sqrt D}\frac{|(\mathcal O/\mathfrak m)^\times|}{N\mathfrak m}.
\]
The factor on the right is $\prod_{\mathfrak p\mid\mathfrak m}(1-1/N\mathfrak p)$ by ordinary counts in the prime power quotients. The same factor occurs by omitting those Euler factors at $s=1$. This checks arbitrary powers in the modulus.

For a separate normalization check, let $R_{\rm wt}$ be the absolute value of any maximal minor obtained by deleting one row from the columns $(n_v\log|v(u_j)|)_v$ of a fundamental unit list, with empty determinant one. Multiply the matrix of the unit substitution by $\operatorname{diag}(n_v)$. The first $l-1$ columns have sum zero, and the last has sum one. Replace the row to be deleted by the sum of all rows and expand along it. This proves $2^{r_2}R_K=R_{\rm wt}$. Since $\Gamma_{\mathbb R}(1)=1$ by the Gaussian integral and $G_{\mathbb C}(1)=1/(2\pi)$, the pole residue obtained from `an:split` is
\[
 \frac{2^l B_1}{w_K G_0(1)}
 =\frac{2^{r_1}(2\pi)^{r_2} R_{\rm wt}h_K}{w_K\sqrt D}
       \prod_{\mathfrak p\mid\mathfrak m}(1-1/N\mathfrak p)>0.
\]
This is a direct evaluation from the integral in the paper. In the full Dedekind case $B_0=R_Kh_K$ and $G_0(s)\sim 2^{r_1}s^{-l}$ at zero, so the $-B_0/s$ term gives the first term $-R_{\rm wt}h_K s^{l-1}/w_K$ of $\zeta_K$ there.

I checked the following cases where a factor or sign could be lost.

* Over $\mathbb Q$, $R_K=1$, $w_K=2$, $D=1$, $h_K=1$. The residue is one and the value at zero is $-1/2$. With modulus $(2)$ the residue is $1/2$ and the factor $1-2^{-s}$ inserts zeros at integral multiples of $2\pi i/\log 2$. Thus the finite deletion claim needs the specified **open** right half-plane.
* Over $\mathbb Q(i)$ with modulus one, $R_K=1/2$ since $t=y^2$ for the unit ideal. Here $D=4$, $w_K=4$, and $h_K=1$ by division with remainder from rounding two coordinates, which leaves squared distance at most $1/2$. The four units are exactly the four integral points of squared modulus one. The small-$t$ coefficient is $1/4$, the residue $\pi/4$ and the value at zero $-1/4$. Assigning the zero-dimensional $P$ mass one would double both outputs.
* With one real and one complex place, a log-unit column $(u,-u/2)$ and last column $(1/3,1/3)$ give determinant $u/2$. This checks the complex factor in mixed signature in addition to the rank-zero cases.
* Over $\mathbb Q$ with modulus $(4)$ and the real place, the nonprincipal character on odd positive integers is the residue sign modulo four. On arbitrary generators the real parity is odd since the residue character of $-1$ is $-1$. The two signs cancel on the unit $-1$, so the contributions of the two generators do not cancel in the lattice integral. Neither zero mode survives.
* For $K=\mathbb Q(\sqrt3)$, all units have norm $+1$ because $a^2-3b^2=-1$ has no solution modulo three in its integer ring $\mathbb Z[\sqrt3]$. The trace and norm imply that twice each coordinate is integral as explained in ER-RF-AN9. For $(a+b\sqrt3)/2$ with $4\mid a^2-3b^2$ both entries are even. Thus the product of real signs gives a nontrivial character on principal ideals with the full real sign condition even for $\mathfrak m=\mathcal O$. A generator of negative norm is $\sqrt3$. Extension from the principal subgroup is justified by the finite character argument in `an:ray`. Here the residue factor is trivial, but nonzero parity still kills both zero modes. For a nontrivial ordinary class character it is instead the class sum that kills them.

## ER-RF-AN5. Continuation, growth, reflection and the explicit disk

**Gamma and theta estimates, Analysis 194–246, 282–303, 381–417.** Integration by parts on the truncated beta integral gives $j^z j!/\prod_{h=0}^j(z+h)$. On $\Re z>0$ its absolute integrand is bounded by $e^{-x}x^{\Re z-1}$, using the two endpoint exponents on a compact set. The reciprocal is
\[
 z\exp\!\left(z\left(\sum_{h=1}^j 1/h-\log j\right)\right)
    \prod_{h=1}^j(1+z/h)e^{-z/h}.
\]
For $|z|\le R$, the factors beyond $2R$ have a uniformly summable logarithm series of total absolute value $O(R)$. For the first $\lfloor2R\rfloor$ factors the product of $(1+R/h)e^{R/h}$ has logarithm $O(R\log(2+R))$. One should not take an ordinary finite logarithm of a factor at $z=-h$. The gamma revision at lines 233–235 estimates the finite factors directly in modulus, including at zero. At any zero of the product exactly one simple factor vanishes, while the exponential of the tail never vanishes. The limiting reciprocal is entire and multiplication by the integral limit gives one on the right half-plane.

For a nonzero lattice vector of integer basis radius $j$ the inverse basis bound and compactness of $P$ give Gaussian decay $C\exp(-c t^{2/d}j^2)$ at $t\ge1$, absorbing the sign polynomial by weakening the exponent. The corresponding inverse-scale bound holds on the dual lattice at $t\le1$ with the external factor $t^{-1}$. Even for variable $d$, $(2j+1)^d e^{-c j^2}$ has consecutive ratio bounded by $\exp(2d/(2j+1)-c(2j+1))$, eventually below $1/2$. Separating half the decay at $j=1$ proves `an:large` and `an:small`. For $\Re s>1$ the small-$t$ principal terms integrate to $B_1/(s-1)-B_0/s$, checking their signs. The remaining integrals on $|s|\le R$ are bounded by a constant times
\[
 \frac d2\int_1^\infty v^{d(R+1)/2}e^{-cv}\frac{dv}{v}.
\]
Retaining $e^{-cv/2}$ as integrable majorant costs at most the larger of the value of $v^p e^{-cv/2}$ at one and its value at $2p/c$ when this point is in range, $p=d(R+1)/2$. The positive logarithm is $O_{K,\mathfrak m}((R+1)\log(2+R))$. Integrals of the truncations are entire by compact approximation. Multiplying by the reciprocal gamma product removes any pole at zero, since $B_0\ne0$ requires zero parity and the reciprocal then has order $l\ge1$. The positive residue in ER-RF-AN4 settles the possible pole at one. Maximum modulus after its removal handles the bounded neighborhoods of both special points.

**Functional equation, Analysis 419–469.** For the untwisted full zeta function, replacing $\mathfrak b$ by $a\mathfrak b$ translates the logarithmic variables by a vector of weighted sum zero. Translation preserves the integral over the unit torus. The dual ideal has norm $1/(D N\mathfrak b)$, so the dual scale is $1/(Dt)$ and the unit coordinates change to $-u$. In particular
\[
 A_{\mathfrak b}(t)=(\sqrt D\,t)^{-1}A_{\mathfrak b^*}(1/(Dt)).
\]
Duality is an involution on ideal classes. Replacing $t$ by $t/\sqrt D$ and subtracting the constants gives $Z(t)=t^{-1}Z(1/t)+h_KR_K(t^{-1}-1)$. Inverting the small-$t$ Mellin integral gives the power $1-s$ in the large integral. The correction $1/(s-1)-1/s$ is invariant under $s\mapsto1-s$. The transformed left side acquires exactly $D^{s/2}$, and the common constant $w_K2^{-l}$ is unchanged. Neither the gamma factors nor the discriminant factor has a zero or pole in the open strip, so reflection and conjugation preserve multiplicities there.

**Strip estimate, Analysis 471–509.** On $s=-1/2+iy$ one has $1-s=2+\overline s$. The real-place gamma ratio in modulus is $|s|/(2\pi)$ and the complex-place ratio is $|s(s+1)|/(2\pi)^2$. The discriminant multiplier has modulus $D$. Thus using $\zeta_K(3/2)\le3^d$ and $|s|,|s+1|\le |s+2|$ yields the stated left-edge estimate. On $\Re s\ge-1/2$,
\[
 |s+2|^2-|s-1|^2=6\Re s+3\ge0.
\]
On $\Re s=3/2$ the absolute series suffices. Both vertical edges therefore bound $H(s)/(s+2)^{d+1}$ by $D3^d$. The pole of the quotient at $-2$, if present, is outside the strip.

For the factor $\exp(-\varepsilon s^4)$ the exact minimum of $\Re(s^4)$ over the strip is $-81/2$, attained at $x=3/2$, $y^2=27/4$. A bound of $-40$ would fail. The paper uses $-41$. For $|y|\ge6$ one has $y^4-6x^2y^2+x^4\ge y^4/2$. Taking $Y$ large at fixed $\varepsilon>0$, the horizontal sides have modified log modulus at most $4 C_K Y^2-\varepsilon Y^4/2$ by the quadratic growth and $|s+2|\ge1$. Heights $Y\ge6$ with $Y^2>8 C_K/\varepsilon$ suffice. The maximum modulus principle gives the bound $D3^d e^{41\varepsilon}$ on the modified expression throughout any such rectangle. Each chosen point fits in these rectangles before $\varepsilon$ decreases to zero. Thus the field-dependent constant $C_K$ disappears. To the right of the strip use absolute convergence, $|s-1|\le|s+2|$ and $|s+2|>1$. The disk with center $2+iT$ and radius $9/4$ has left end $-1/4$ and $|s+2|\le 25/4+|T|<7+|T|$. This gives exactly the verifier's rational $B=D3^d(7+|T|)^{d+1}$, also for $T=0$ when the disk contains both zero and one.

## ER-RF-AN6. Excluding zeros on $\Re s=1$

Analysis 511–623. At height zero the principal product has its pole by ER-RF-AN4. For a nonprincipal $\chi$ of order $a$ form $M(s)=\prod_{j=0}^{a-1}L_{\mathfrak m}(s,\chi^j)$ with **one common omitted support**. Exactly one factor can have a pole. If $\chi(\mathfrak p)$ has order $b$, the local factor is $(1-x^b)^{-a/b}$ with $x=(N\mathfrak p)^{-s}$. This follows by multiplying $1-\chi(\mathfrak p)^j x$ over the roots in a complete period. All coefficients are nonnegative integers. Multiplication over primes and collection by integer norm preserves this sign. A single retained prime contributes at least one at every norm $(N\mathfrak p)^{bj}$. Such a prime exists by a rational prime outside the finite support. No density estimate is needed.

The support requirement has content. Over $\mathbb Q$ take the nonprincipal sign character of modulus four but omit the prime three from the principal factor alone. Then three contributes $(1+3^{-s})^{-1}$ to the product, giving a negative coefficient at three. This is excluded by the common modulus and deletion convention even when the minimal conductor of a character power drops.

If $L_{\mathfrak m}(1,\chi)=0$, its zero cancels the sole possible pole and $M$ becomes entire. The Taylor expansion of $M(2-z)$ at zero has coefficients $\sum c_n n^{-2}(\log n)^j/j!$ by absolute convergence on a neighborhood of two. The argument $z=2$ is inside its disk of convergence by entireness. Retain only the terms $n\le B$ in each nonnegative coefficient, then sum the finitely many exponential series to get $M(0)\ge\sum_{n\le B}c_n$. These partial sums exceed every bound by the one retained prime. This contradicts finiteness of $M(0)$, including if the hypothetical zero has higher order or another power vanishes too.

At $1+it$, $t\ne0$, the real logarithm of the displayed product of absolute values has nonnegative contributions by $3+4\cos\theta+\cos(2\theta)=2(1+\cos\theta)^2$. A zero of order $j\ge1$ in the middle factor would bound the product by $O((\sigma-1)^{4j-3})$ as $\sigma\downarrow1$. The last factor stays bounded since $2t\ne0$, including when $\chi^2$ is trivial. This contradicts the product lower bound one. There is no claim of a common numerical zero-free width for all heights. For $0<s<1$ real the paired alternating series for rational zeta has all terms positive and the factor $1-2^{1-s}$ is strictly negative. Local uniform convergence follows by integrating $s u^{-s-1}$ on the paired intervals on any compact subset of $\Re s>0$. This proves the real-axis assertion without assuming any zero-free region in the open strip for general number fields.

For ray density, integrate the bounded logarithmic derivative from a fixed right-hand real point in a nonvanishing neighborhood of one. This controls even the imaginary part of the Euler logarithm for a nonprincipal character. Existence of a local branch by itself would leave the matching of constants unstated. For the principal character use the positive residue. The sum over $\nu\ge2$ in the logarithm has modulus bounded by $2d\sum_{j\ge2}j^{-2}$ since $p^{-\sigma}\le1/2$. Finite orthogonality gives coefficient $1/h_{\mathfrak m}$ on each ray class. Higher residue degrees cost at most $d\sum_{j\ge2}j^{-2}$, and all ramified primes lie above divisors of $D$. Thus the stated main term survives restriction to $e=f=1$ or omission of any finite set. For a supplied finite list, the minimum positive neighborhood and sums of the error constants come from that list's functions. This is all the uniformity used in §6.

## ER-RF-AN7. Exact uses in cyclic reciprocity and the prime estimates

**Reciprocity 11–26, 325–463 and 517–629.** Ordinary identity class, modulus $\mathcal O$ and no signs give unbounded principal prime ideals with absolute $e=f=1$. In a Galois extension of $\mathbb Q$ all primes over the same rational prime are conjugate, hence all are principal with these same indices and the rational prime splits completely. A generator belongs to the integer ring since its entire principal ideal does.

For the cyclic comparison, the norm image on the indicated finite ray groups is well-defined. Congruences of generators are preserved on taking the product of conjugates and positivity at a real place follows from the real signs and complex pairs. A subset $J$ of a ray group has prime weight
\[
 \frac{|J|}{|H_{\mathfrak m}|}\log\frac1{\sigma-1}+O(1).
\]
The use at Reciprocity 375–391 is the unrestricted-primes version. For a finite Galois extension $P/K$ of degree $b$, every unramified split prime contributes $b$ equal terms to the total over $P$. Every other unramified prime has relative residue degree at least two and hence absolute degree at least two upstairs. The latter terms together cost at most $[P:\mathbb Q]\sum_{j\ge2} j^{-2}$. Finite ramification contributes a bounded error. Consequently the weight of the split primes below has coefficient $1/b$. This deduction uses the total prime sum in $P$ from §4 and the elementary splitting criterion. It is independent of the identification of individual Frobenius elements by a ray map.

For $L/K$ cyclic of degree $n$, splitting off the modulus implies the identity norm coset. Positivity therefore gives $1/n\le1/|A|$, or $|A|\le n$. Once the separate lower bound has given equality, the set difference has bounded weight by inclusion. The bounded weight of a symmetric difference persists through a finite intersection by adding the errors. On a common ray group any nonempty difference of two subsets contains a whole class and hence has unbounded weight. This justifies the use of exact subgroup intersections and compatibility under refinements. This comparison alone gives no converse for an individual prime. The paper uses the exact forward inclusion and the cyclotomic coordinate argument at 517–611 for that stronger conclusion. For internal finite group sizes one can take $\sigma=1+2^{-h}$. A positive rational difference of coefficients times $h\log 2$ eventually dominates any fixed finite total error. This checks the order of limits in §6.

**Primes 108–233.** Composing a character of a cyclic subgroup $U$ with the surjective map from the ray group of $K^U$ preserves nontriviality. All the ray factors are further restricted by a finite common omission. The extra factors satisfy $|1-\lambda(N\mathfrak p)^{-w}|\ge1-2^{-\sigma_0}$ whenever $\Re w\ge\sigma_0>0$ and $|\lambda|=1$. Thus their multiplicities at every point of the open strip are zero and the pole orders at one are unchanged. The logarithmic derivative with a minus sign has summands $\chi(\mathfrak p)^\nu\log N\mathfrak p\,(N\mathfrak p)^{-\nu w}$. In a coset cycle of length $l$ precisely the exponents $lj$ contribute, with $l\log p=\log(p^l)$ and relative arithmetic Frobenius $x^{-1}\sigma_p^l x$. This matches `pr:cycle` including the sign.

In the character inversion for $g\in U$, the sum for one fixed coset gives $|U|$ if $x^{-1}\sigma x=g$, zero otherwise. A solution coset contributes $|U|$ solutions since $U$ is abelian. The total number of solutions for a conjugate is $d/|[g]|$. Dividing by $d$ gives exactly $F_{[g]}$ and residue $1/d$ at the pole one. At a strip point every cyclic function is holomorphic, so its order is nonnegative. For $g=1$ the identity obtained with *any* $U$ computes the sum of all these orders as $m_K(\rho)$ by comparison with $U=\{1\}$. Consequently the class residue has absolute value at most $m_K/d$, the identity residue is $-m_K/d$, and a zero of any cyclic denominator in the strip would be a zero of $\zeta_K$. For an arbitrary subgroup the coset count averages $\Theta_\rho$ over that subgroup, yielding $m_{K^H}(\rho)\le m_K(\rho)$. This proves the transfer of the original zero without presuming a zero inclusion theorem.

The series for $D_C$ has real coefficients even for a class different from its inverse, giving conjugate residues. At a real zero of $\zeta_K$, using rational zeta at $H=G$ gives $\sum_C |C|r_C=0$. The strictly negative identity term forces a positive class term. This is the sign needed for the real dominant zero. For a nonreal pair, the identity residue suffices since the phase is selected later. Reflection is used only for the full Dedekind function in the open strip, transferring any left-side zero to a right-side one.

**Primes 235–363 and 365–529.** The subtraction $D_C(1+z)-1/(dz)$ removes the entire pole at zero. On any finite imaginary segment the finitely many pole-removed denominators are nonzero by §4, so there is a common zero-free neighborhood of that segment. The Fourier identity first uses damping $e^{-\epsilon y}$ with $\epsilon>0$. The Laplace variable is $\epsilon+iv$, giving the indicated sign in `pr:kernel`. At fixed $t$, the $O(1+y)$ bound for the mass of unit intervals makes the undamped tails $O_t((1+y)^{-3})$ for a kernel of fourth-power decay. Compact uniformity handles the frequency integral as the damping tends to zero. The step approximation of its continuous coefficient gives decay as $t$ grows. Positivity with $(\sin x/x)^4$ then gives a global bound on the mass of unit intervals, permitting the subsequent convolution approximation. In particular this argument uses no prime number theorem and no control on an infinite vertical line near one.

For the Gaussian calculation the rectangle is chosen with $\sigma_0\in(1/5,1/4)$ and positive height $H$ off the finite list of zeros. The previous identity for $g=1$ rules out any cyclic denominator zero on its edges. The point $w=1$ is handled as a pole, with residue $1/d$. The transform of $W(y-t)$ gives $B_b(z)e^{zt+cTz^2/2}$ times $D_C(1+z)$ on the upward line $\Re z=1$. Moving its finite central segment left therefore contributes $b/d$ and the stated signed residues. On the left edge, $x=\sigma_0-1<-3/4$, $w\ge0.99$ and $c<0.01$ give
\[
 xw+c(x^2-y^2)/2\le -0.75\cdot 0.99+0.005=-0.7375<-0.7.
\]
At either horizontal edge and beyond the original height the bound is $1.015-c_0H^2/4-c_0 y^2/4<-2-c_0 y^2/4$. The retained Gaussian decay bounds the original tails by absolute convergence at real part two. These inequalities use a single rectangle chosen before $T$ grows. No lower bound for a Dedekind zeta value on an expanding family of edges is invoked. Finally $B_b(\rho-1)\ne0$ since $|q^{\rho-1}|<1$. It is positive for real $\rho$. In the conjugate-pair case the phase is $\arg P_0+\gamma_0 T(1+c(\beta_0-1))-\gamma_0\log s$ as stated. The fixed gap to all other rates and the lower bound on the chosen cosine permit the claimed excess over $b/d$.

## ER-RF-AN8. The rational certificate and both directions of exactness

Statement 20–108, Fields 12–28 and 109–177, Zero 1–115. The computation of $D$ uses the full integer ring. With $A=\mathbb Z[\theta]$ the inverse trace Gram matrix bounds it inside $b^{-1}A$ for $b$ the absolute power-basis discriminant. The characteristic polynomial condition tests integral membership on the $b^d$ classes. The scaled integer ring contains $b\mathbb Z^d$, so a basis of the indicated triangular form can be found with entries bounded by $b$. The matrices and integral trace determinant on this basis recover $D$. An ideal of index $n$ contains $n\mathcal O$ by the finite additive quotient order. Thus all its possibilities come from additive subgroups of $\mathcal O/n\mathcal O$ of index $n$, with stability under each basis multiplication. This is finite subset enumeration, including $a_1=1$. Irreducibility uses enough nonzero values among $0,\ldots,2d$ for the signed-divisor interpolation test. These bounded computations and exact rational operations suffice for the predicate, with no search for the analytic constants from §4.

**Approximation of each coefficient.** Put $x=(n-1)/(n+1)$ for $1\le n\le L^4$. The omitted logarithm is
\[
 2\int_0^x \frac{z^{2U}}{1-z^2}\,dz
      \le\frac{2x^{2U+1}}{(2U+1)(1-x^2)}=b_n.
\]
The phase change from the true logarithm to $u_n$ costs at most $|T|b_n$. The Taylor remainder on the real interval from zero to $u_n$ has integral bounded by
\[
 \frac{|T|^V}{(V-1)!}\int_0^{u_n}(u_n-t)^{V-1}\,dt
 =\frac{(|T|u_n)^V}{V!}.
\]
In the difference of the two products, put the error of the logarithmic power against the true unit phase. Then put the phase error against $u_n^j$. This gives $(u_n+b_n)^j-u_n^j+u_n^j\eta_n$ without presuming $|e_n|\le1$. At $n=1$ both logarithm bounds vanish and $e_n=1$, with $0^0=1$. The estimates include $T=0$ and both signs of $T$.

For $n>L^4$, $n^{-2}(\log n)^j/j!\le4^j n^{-7/4}\le(4^j/L)n^{-3/2}$. The absolute bound of ER-RF-AN2 at $3/2$ proves the exact error $4^j3^d/L$. Writing $c=2+iT$, the coefficient of degree $j$ of $H$ is $(c-1)$ times that of $\zeta_K$ plus the preceding coefficient, zero for the missing predecessor at $j=0$. The error at radius two through $J$ is therefore the finite sum in `st:error`. The tail **of $H$** is at most
\[
 B\sum_{j>J}(8/9)^j=9B(8/9)^{J+1}
\]
using the larger radius $9/4$ in ER-RF-AN5. This use of jets at $c$ is valid even if the original zeta series at $c$ cannot converge on the whole radius-two disk. For instance for the model pole $1/(s-1)$ at $T=0$ the coefficients about two are $(-1)^j$. Multiplying by $s-1$ and retaining terms through degree $J$ gives the exact constant one. An extra degree $J+1$ term from the truncated pole series would have modulus $2^{J+1}$ on the test circle. The paper excludes that term.

**From a record to a zero.** The binomial shift uses $s-c=(s-y)+(a-2)$, with a real shift because the two heights agree. The testing disk is contained in $|s-c|\le2$ by $2-a+r<2$. For every boundary point, the modulus of the distinguished monomial is at least its coordinate maximum times $r^k$. The sum of the moduli of the other terms is at most the sum of their coordinate one-norms times $r^j$. Adding $E$ gives strict domination by `st:test`. The boundary comparison in `fo:complex` gives $k\ge1$ zeros of $H$ inside, counted with multiplicity. The restrictions on $r$ place the whole disk inside one open half of the strip, away from the removed pole. As a sign check on the norm directions, the polynomial with $p_0=3/2,p_1=8+8i$ and radius $1/8$ has no zero in the disk. With $E=0$ a comparison of the one-norm of the linear coefficient against the maximum norm of the constant would falsely pass. The prescribed directions exclude this example.

**From a multiple zero to a record.** At an off-line zero $\rho$ choose the least positive order $k$ using $H(2)>0$ and the identity principle. All lower coefficients vanish there. The sum at larger indices is $O(r^{k+1})$ uniformly as $r$ shrinks by a fixed Cauchy bound. Take rational $r>0$ with strict domination and with the radius-$4r$ disk in the same open half-strip. On nearby centers the inequality persists, since on a common compact region the radius-$2r$ Cauchy circles supply a geometric tail bound for the weighted coefficient sum. A rational complex center $y=a+iT$ can therefore be taken with strict margin $\gamma>0$ and $2r<\min(a,1-a,|a-1/2|)$.

This fixes $T,B,r,k$ before the truncations. Choose $J\ge k$ for the geometric tail, $L$ for the finitely many norm tails, $U$ for all logarithms up to $L^4$, and $V$ for the remaining factorial errors. With the earlier parameters fixed, each last list is finite and $x_n<1$. This makes $E<\gamma/5$. Since $2-a+2r<2$, Cauchy on the doubled test circle bounds each modulus of the translated coefficient errors by $E/(2r)^j$, including the true tail where $p_j=0$. Their weighted coordinate one-norms sum to at most $2\sqrt2 E$, which controls also the possible loss in the leading coordinate maximum. The verifier charges another $E$, and $(1+2\sqrt2)E<\gamma$. Thus the strict test succeeds. Neither the order nor a minimal distance between distinct zeros needs to be bounded in advance.

The primitive recursive claim is about deciding the supplied rational record. Witness existence given an arbitrary off-line zero is proved by the successive choices above. It needs no primitive recursive oracle for derivatives, heights, the constant $C_K$, or the choice of a nearby rational center. In the conclusion the sole input from `ze:exact` is that an accepted record in a countermodel supplies an off-line zero of the corresponding field. Its normal closure and the other arithmetic data are then chosen in the order of §7. The analytic constructions justifying this implication never assume the target of the zero test.

## ER-RF-AN9. Supplementary small-field and error tests

I used Python 3.9.6 with integer and rational arithmetic and the hashed `check_zero.py` listed in ER-RF-AN1. These tests illustrate failure modes and are independent of the mathematical proof of arbitrary bounds. In each quadratic case the first polynomial in a group below generates the integer ring. Indeed, for squarefree $d_0$ in $\{-1,-3,-5,3,5\}$, an integral $x+y\sqrt{d_0}$ with rational $x,y$ satisfies $2x\in\mathbb Z$ and $d_0(2y)^2\in\mathbb Z$ by the trace and norm. Squarefreeness implies $2y\in\mathbb Z$. Testing the norm modulo four gives the maximal bases used below, including the half-integral bases for $d_0=-3,5$. Therefore modulo a prime $p$ the number of distinct roots of the first polynomial gives the splitting type. At $p^h$ the ideal counts are $h+1$ for two roots, one for a repeated root and the indicator of even $h$ for no root. This follows from ideal factorization and the residue degrees. I compared the resulting multiplicative counts against the lattice enumeration through norm 16. Alternative polynomials presenting nonmaximal orders had to produce the same field data and the same test quantities.

To test the phase and power errors I compared precisions $(U,V)=(1,2)$ and $(24,96)$, for $n=1,\ldots,16$, $T=0,\pm13/2$ and $j=0,\ldots,4$. In each case the distance of the two approximations, plus the bound at higher precision, was at most the bound at the lower precision. I tested this by squaring nonnegative rational quantities. As a negative control I omitted the factorial term in the lower-precision allowance. In 102 cases the distance of the approximations exceeded the sum of the altered allowance and the higher-precision bound. In the first, $T=13/2,n=2,j=0$, one can see the failure directly. The modulus of the approximation $1-13i/3$ exceeds four, while the exact phase has modulus one, and $|T| b_2=13/72$.

The following combines the positive and negative tests, run from the directory containing `checks/` with `python3 -B -E -X utf8 -` and the block on standard input. It imports only the existing arithmetic program and Python standard library.

```python
from fractions import Fraction as Q
from runpy import run_path
z=run_path("checks/check_zero.py")
calc,Record,lp=z["calculation"],z["Record"],z["log_phase"]
irreducible,decode,encode=z["irreducible"],z["decode"],z["encode"]
def quadratic_counts(f,n):
    prod, a = 1,n
    for p in range(2,n+1):
        h=0
        while a%p==0:
            a//=p
            h+=1
        if h:
            r=sum((i*i+f[1]*i+f[0])%p==0 for i in range(p))
            prod*= (1-h%2,1,h+1)[r]
    return prod
H=[Q(0),Q(13,2),Q(-13,2)]
num=0
for D,F in [(4,[(1,0,1),(4,0,1)]),(3,[(1,1,1),(3,0,1)]),(20,[(5,0,1)]),(12,[(-3,0,1)]),(5,[(-1,-1,1),(-5,0,1)])]:
    counts=tuple(quadratic_counts(F[0],n) for n in range(1,17))
    last={}
    for f in F:
        assert irreducible(f)
        for T in H:
            rec=Record(f,T,Q(1,4096),Q(1,16384),4,2,2,1,2)
            assert decode(encode(rec))==rec
            t=calc(rec)
            assert t.ring.D==D and t.ideals==counts
            if T in last:
                assert last[T][1:]==t[1:]
            last[T]=t
            assert t.lhs<t.rhs
            num+=1
        assert last[H[1]].E==last[H[2]].E
        assert tuple(map(z['conjugate'],last[H[1]].p))==last[H[2]].p
    print(D,counts)
print(num,"records")
checks=0
failed=0
ex=None
for T in H:
    for n in range(1,17):
        u,b,e,h=lp(n,T,1,2)
        v,g,f,k=lp(n,T,24,96)
        for j in range(5):
            m=(u+b)**j-u**j+u**j*h
            r=(v+g)**j-v**j+v**j*k
            assert m>=r and sum((x*u**j-y*v**j)**2 for x,y in zip(e,f))<=(m-r)**2
            bad=(u+b)**j-u**j+u**j*abs(T)*b
            if sum((x*u**j-y*v**j)**2 for x,y in zip(e,f))>(bad+r)**2:
                failed+=1
                if ex is None:ex=(T,n,j)
            checks+=1
print(checks,"rational comparisons")
print(failed,ex)
```

The output records the absolute discriminant and ideal counts in each row, then the totals and first failure for the altered allowance.

```text
4 (1, 1, 0, 1, 2, 0, 0, 1, 1, 2, 0, 0, 2, 0, 0, 1)
3 (1, 0, 1, 1, 0, 0, 2, 0, 1, 0, 0, 1, 2, 0, 0, 1)
20 (1, 1, 2, 1, 1, 2, 2, 1, 3, 1, 0, 2, 0, 2, 2, 1)
12 (1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 2, 1, 2, 0, 0, 1)
5 (1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 1)
24 records
240 rational comparisons
102 (Fraction(13, 2), 2, 0)
```
