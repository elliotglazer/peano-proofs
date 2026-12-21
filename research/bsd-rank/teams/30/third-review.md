# Odd Mellin moments and three exact orders

## What is proved

`third.tex` lines 24–87 (`b30t:order`) identify the first possible nonzero full coefficient at one with the corresponding odd moment \(\mathcal J_j\). Earlier odd moments must vanish. The raw third moment need not be \(L'''/6\) when \(L'\ne0\). In particular taking three powers of the uncentered logarithm and dropping the derivatives of the inverse gamma factor would be unjustified until the lower coefficients are zero. The signed functional equation centers the logarithm at \(u\). This makes every even coefficient of the centered integral zero. The factor \(u^Y\), the inverse gamma factor and the omitted local polynomials then contribute only their values at the origin to the first possible nonzero coefficient.

`b30t:test` uses the same \(N=d(v+\operatorname{len}(d)+5)\) and Taylor degree \(16N/d\) as the first derivative test. It gives error below \(2^{-v-2}\) for every odd moment, uniformly in \(j,d,v\). After integration by parts one sums \(\log^{j-1}(X/n)/(j-1)!\) before estimating the tail. The whole mass is at most \(X\), even for variable \(j\). Estimating each logarithm by its maximum would have lost this property. For the logarithm replacement use \(zf_i'=f_{i-1}\) to bound the signed polynomials before taking absolute values. The four error allowances are \(2,2,1,2\) in units of \(d\,2^{-L}\). Rational mesh estimates, explicit truncations and closed comparisons of the lower moments suffice for the stated \(I\Sigma_1\) implication. The result gives finite nonvanishing witnesses with precision transfer both ways. It does not decide arbitrary higher vanishing at one fixed precision.

## Reproduction and dependencies

The calculation used `teams/30/third-check.py` with assertions enabled. This standalone script uses integer endpoints, exact rational arithmetic and explicit assertions for every row of `b30t:examples`. The defaults produced the following strict intervals for \(L'''(E_d,1)/6\).

| \(d\) | \(k\) | \(N\) | Terms | Interval |
|---:|---:|---:|---:|---:|
| 1254 | 10 | 32604 | 3426 | (53.757, 53.758) |
| 2605 | 10 | 70335 | 6449 | (84.669, 84.671) |
| 4199 | 9 | 113373 | 11030 | (85.429, 85.431) |

The code computes both short sums. Exact first-derivative vanishing uses `teams/22/all-height.tex` lines 225–300. The signed Mellin formula, beta inverse, coefficient approximations and missing Euler factors use `teams/21/rank-one.tex` lines 27–159 and 185–277 and `teams/03/mellin.tex` lines 349–426. The centered reflection agrees independently with `teams/03/higher.tex` lines 56–116. All smaller certificates fail, while index three succeeds at \(\max(0,t_h-5)\) for every \(h\). For \(h=1\) this is precision zero. Algebraic rank requires separate point and upper-bound arguments.

Independent checks used literal rational polynomial sums at \(d=5,6,7,15\), precision zero. The intervals contained all eight rational results. The coefficient lists through \(50d\) agreed with `negative-check.py` on all three larger twists. Direct numerical integration under \(x=u e^t\) with 512 and 1024 Simpson panels through \(x=50\) gave about 53.75772447, 84.66996182 and 85.42963991. This last floating check is diagnostic only.

## SHA-256 snapshots

* `teams/03/mellin.tex` at `9c9054ad0bfbe759aec8796143c9d420fa05d43dff497940ba1180ec7d2d20ea`.
* `teams/03/higher.tex` at `ea5c89b6d66c0e6aa118813b30decddcd25e16777cf5bfe00bbc555a7a656e2f`.
* `teams/21/rank-one.tex` at `303acdbd5fbb02bd2fda6b711cfb0f112aecb043882e94c21e9d9f8a6376aed6`.
* `teams/22/all-height.tex` at `caa2b58d6451f03f4cf1c8135c708b7a83fe643109358a3ee1576ba03f53b06a`.
* `teams/30/negative-check.py` at `fed5788ca4826ae4d728bde86769b1996174b7fc4d1d1bdacc5ae75675ff4df5`.
* `teams/30/third.tex` at `9412fdb200c864456f06858465afb55cafc927e710c7a672f54694d6de49ab5b`.
* `teams/30/third-check.py` at `af4ee06eb4f5f3ca3f900fa8b6b343f63d3662c4f05fe4633d25fd9963301240`.
