# Independent check of the Euclidean and Bessel certificate

I approve the argument for $m(P)\le5n+40$ unit pairs in a planar set of order $n\le86$ when the quadratic and crossing inequalities of [the earlier review](../reviewcap86/REVIEW.md) are combined with the following modifications. This record concerns the supplied [line data](../../lower/eighty-six/five/after466/line.txt) and [calculation](../../lower/eighty-six/five/after466/linecap.py). A new combined manuscript was not part of these inputs. The exact version is in [INPUTS.sha256](INPUTS.sha256), with SHA-256 after CRLF to LF normalization relative to the folder of the line data. [RELATED.sha256](RELATED.sha256) records the earlier sources used, with raw hashes relative to the parent folder of the present review. [SHA256SUMS](SHA256SUMS) covers this folder in raw bytes except itself.

## The changed kernel

For the first radial term use $f_x=x$ in the real Euclidean plane. Then $\phi_1(r)=r^2$ is the squared distance of the embedded points, with squared distance one on every unit edge. All identities for the weighted graph Laplacian use only these squared distances and the zero total of the Laplacian. No assumption of a common norm for the $f_x$ is needed. On $[0,6]$ the derivative bounds are 12 and 2.

For the second radial term use the circle embedding with frequency $191/50$. The series calculation encloses $1-J(191/50)$ strictly above both $(191/50)/3$ and $(191/50)^2/12$. Thus the derivative bounds 3 and 6 are still valid. The same truncation indices 54 and 55 apply through distance six. The added angular term has frequency one. Its oriented contributions are antisymmetric, so their total is zero and the odd-frequency inequality uses $D_1=N/2=43$. The Chebyshev polynomial is linear and its second derivative vanishes. The five angular divisors are exactly $43,85,43,85,43$.

I used the first four lines of the data for the subdivision, the three constants $\gamma,\beta,\eta$, the two radial weights and the five angular weights. Each weight is divided by $10^7$ and subsequently by 86 or its angular divisor for evaluating the kernel. The 33 near rows have spacing $1/16$ and the 33 far rows have spacing $1/8$. Each interval of length $1/16$ on either side of two lies within one affine piece. Both end conventions at two are tested separately. The first two angular rows vanish on all five coordinates. The exceptional unit row overrides the interpolated row at exactly one in the pair calculation. The triple calculation extends the interpolated rows at one to bound the limits. No additional factor of $\tau$ is used, and $(\lambda_1,\lambda_2)=(31/5,16)$.

## Interval replay

The [independent implementation](check.js) uses directed rounding of the absolute Bessel series terms at precision $10^{-48}$ and explicit Chebyshev polynomials, including $T_1$. It uses a $2^{-22}$ distance grid, polygon corners and the two curvature bounds for both orientations as in the preceding distance review. The special unit pair for two common neighbours is tested with its reflected interval at $\sqrt 3$. The open test near one uses the continued ordinary row. Nonunit complementary diagonals are tested jointly using the shorter one. There were 69883 accepted polygons from 93477 visits at maximum depth five.

| Test | Intervals at termination | Maximum depth |
|---|---:|---:|
| No common neighbour through two | 779 | 15 |
| One common neighbour | 27581 | 16 |
| Two common neighbours, paired | 28181 | 16 |
| Right extension from two through six | 3843 | 18 |

## Crossing arithmetic

Choose a counterexample of least order, with $m\ge5n+41$. Deletion gives minimum degree at least six. The conference crossing estimate gives

$$
  S+2F\le U(n)=n(n-1)-\frac{2}{9}\bigl(73(5n+41)-305(n-2)\bigr).
$$

For $3\le n\le79$ the difference $45n+820-U(n)$ has minimum 67, contradicting $S\ge20m-55n$. For $80\le n\le86$ and diameter larger than six the two closed neighbourhoods give $F\ge7(n-7)$. The difference $59n+722-U(n)$ has minimum $1300/3$. Thus only these seven orders at diameter at most six require the distance certificate.

Direct computation from the unit row gives

$$
 H(1,0)=\frac{5974970211}{182750000000},\qquad
 D(n)=\frac{275700829}{537500000}n-\frac{853602214203}{182750000000}.
$$

This affine coefficient is positive on the interval. Its slope exceeds $1/2$ and is below $0.514$. The leading coefficient of $\beta\binom n2+(5n+41)D(n)-U(n)$ is less than $\beta/2+5(0.514)-1<0$. The endpoint values are $88860309377831/548250000000$ and $1857057473891/548250000000$, both positive. The [independent run](check.txt) checks each of the seven orders against both quoted crossing estimates. As a negative control the distance bound at $n=86$, $m=470$ is below the stronger journal estimate by $3385316890507/82237500000$. In conjunction with the lower bound of 468 pairs this argument leaves 468, 469 and 470 pairs at order 86.

## Reproduction and limits

The signed input table is the numerical input to the independent check. The source uses the earlier review's general rational, Bessel interval and polygon routines, extended to seven columns, with separate derivation of the final affine coefficient. I checked it in memory, with text results recorded in [check.txt](check.txt). The corresponding command from this directory for a reader with Node.js is `node check.js`. The production Python checker was read and its outputs compared, without launching it here. I did not run a build or independently consult the published crossing paper. The prior review specifies those external dependencies.
