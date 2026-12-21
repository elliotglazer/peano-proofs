# Five-colour input and rational directions

## Sources and scope

This review checks the use of the planar five-colour theorem, the local denominator estimates and the construction of the direction lists. It takes the geometric exclusion lemmas of the cited theorem as prior results. It does not certify the subsequent selection and operator arguments.

The public sources are pinned to `e945f985cb5703a533e0c36dc94038e7cdee061b` of `elliotglazer/peano-proofs`.

| Source | Git blob |
| --- | --- |
| [Angular bands, v1.16.0, Theorem 1](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.16.0/bands.tex#L43-L61) | `4b748f51c90babfced10f2e04483f649b27057a8` |
| [Prior review, BA-C1, BA-A1–15 and BA-A18](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/verification/bands.md) | `855a38186c4b3757b3d9aba4d8bffcc3024da4a9` |
| [Arithmetic checks for angular bands](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/scripts/check_hn_bands.py) | `0faa8254c0e04a69e6fc2fe0f5adf04b3eb6cdd0` |
| [Earlier transfer, v1.40.0](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.40.0/double.tex) | `8ad8a8bc3f0a917fd150f2e7eeab5b4c405da25a` |

The public `bands.tex` has SHA-256 `a04378fef4000b38e585b660abbbe5985f517a7585de1c89ccef3ece8ac08f5c`. The historical release hashes in the prior review differ. The checks here use the public blobs above.

## From the square to the periodic infimum

The first assertion of Theorem 1 uses area measure on $D=[-4096,4096]^2$, probability measure $dt/(2\pi)$ on directions and indicators extended by zero. Its proof starts with a rectangular subdivision of arbitrary finite complexity. At terminal depth $518063$ the side is $2^{-518050}$, so the product of its square root with $|D|$ is $2^{-258999}$. The majority step costs a factor of at most $50$. The auxiliary torus of side $32768$ occurs inside the proof. The final exclusion uses the area comparison $100585\cdot81+2^{34-19000}<\pi\,1800^2$. The separate finite Fourier certificate imposes no mesh requirement on the first assertion. Replaying `python -B -X utf8 scripts/check_hn_bands.py` gave 171505 exact checks in 77 groups and 45 negative controls, with exponents $214899,258999,259025$.

Let $Y$ be uniform modulo the two periods of a grid colouring $c$, independently of the uniform unit vector $U$. For each $Y$ restrict the translated colouring to $D$. Intersecting the translated grid cells with $D$ gives a finite rectangular subdivision. Either endpoint lies on a cell boundary only on a null set in the area integral. Thus, writing $P(c)$ for the periodic agreement probability,

$$
2^{-258999}
<\int_D \Pr[x+U\in D,\ c(Y+x)=c(Y+x+U)]\,dx
\le |D|P(c).
$$

Indeed $Y+x$ is uniform modulo the periods for every fixed $x$. Neither period has to divide the side of $D$. Taking the infimum gives $\mu_5\ge2^{-259025}$. Substitution gives $m=778259$, $h=20$ and $J+1400m+4=4611861941377394668<2^{63}$.

## Complete sums

For $2\le D\le B=2^{14}$ the leading coefficient of $I_P$ is $2^D$. The hypothesis $(N^8)!\mid L$ ensures $I_P(x)\equiv2^D x^D\bmod q$ for all primes $q\le 2^{100m}$. For $j\ge2$ the shifts by $q^{j-w'}$, $w'=\lfloor j/2\rfloor$, kill all terms of degree at least two in the increment modulo $q^j$. In the interpolation argument every denominator has valuation at most $(D-1)(c-1)$, giving the claimed strict contradiction. The estimate $4Bq^{-j/(3B)}$ absorbs its prefactor when $j\log_2 q\ge96B$.

For the larger primes the $2D$-th moment summed over all nonconstant coefficient vectors is at most $D!$ by orthogonality and Newton's identities. In an affine orbit the leading coefficient allows at most $D$ choices of multiplier. The next coefficient then determines the translation, including when $D=2$. The orbit estimate follows. The exceptional powers use at most $(384+58)B^2<2^{38}$ bits. At $t_0$ the inequality $(\log_2 q)/D>50t_0$ excludes the larger primes even with the factor $2\sqrt B$. The stated exponent bound then gives $v\mid W_0$.

## Rational direction lists

At the chosen place above five the two factors $D\pm i n'$ prescribing a unit $r'$ reduce to $2Dr'/(r'+u)$ and $2Du/(r'+u)$. Both are units. Conjugation inverts each rational unit direction. The two valuations in the line test therefore have slopes $32$ and $-32$. At most one index has absolute difference below $32$. On one side of the crossing there are at least $(K'-1)/2$ distinct usable indices. Revealing one remaining residue per such index in order of increasing valuation forces its next $32$ digits, even for repeated samples. The conditional probability bound uses $4\cdot5^{31}>2^{72}$.

For a rational check of the binomial moment estimate use $\exp(x)\le(1-x)^{-1}$ for $0\le x<1$ and

$$
2^{359}\left(\frac{200}{271\cdot12\cdot2^{14}}\right)^{20}
\left(1-\frac{162999}{2^{22}}\right)^{-10}<1 .
$$

This gives $2^{36-35.9t}\le2^{-35t-2}$ for $t\ge64$. The multiset count has logarithm below $179t$. With the stated looser $182t$ the determinant cost still has logarithm below $2^m$, since $t_0\le m/8192$. The dyadic approximation costs at most $6g^2$ bits in the common denominator and gives error below $16/2^g$. Finally $2\cdot75\cdot2^{14}+2<2^{22}$ leaves room for the polynomial terms in $\log Q$ and the factorial cost $176m\,2^{176m}$ at $R=2^{180m}$.

No additional hypothesis on the periods or on the five-colour input was needed. The local estimates use the factorial divisibility stated in the scalar section and supplied by the specified $L$.
