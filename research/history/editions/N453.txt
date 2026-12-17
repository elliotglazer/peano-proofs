# A finite planar set forcing a red unit pair or seven blue points

This application of the [quantitative transfer](hadwiger-nelson-quantitative.md) keeps the two colour labels distinct. It uses the strip inequality of [Hoff, Hu and Liu, §3 and Appendix B.3](https://arxiv.org/html/2611.14131v1#S3). The point of the application is an explicit construction and a forcing radius for the finite problem. The ordinary colouring theorem is theirs.

**Claim.** One can specify a finite set of real algebraic points in the plane on which every red-blue colouring contains a red unit pair or seven collinear blue points equally spaced at distance one. The bounds below are conditional only on the transfer proof and the finite integer calculations detailed here. Run [the independent checker](../scripts/check_hn_strip.py) with `python3 scripts/check_hn_strip.py` to replay the calculations.

## 1. A labelled local test

Use the sites

$$
 p_{ij}=i(1,0)+j(1/2,\sqrt3/2)
 \quad(0\le i\le1,\ 0\le j\le8),
$$

numbered $9i+j$. Write $r_p$ for the indicator that the site is red. An admissible assignment contains no red pair at squared distance one and has at least one red point in every length-seven interval in each of the two columns. Squared distances are $(\Delta i)^2+\Delta i\Delta j+(\Delta j)^2$. Thus there are 33 forbidden pairs and six required intervals. Any global colouring avoiding the two patterns is admissible on each translated rotated copy of the strip.

Use the coefficients $c_p,a_{pq}$ in the checker, with $a_{pq}$ on **unordered** pairs. These are a half-turn average of the integer data in [Appendix B.3](https://arxiv.org/html/2611.14131v1#A2.SS3), with the entire unit coefficient $-489$ placed on the pair of sites numbered 0 and 1. The half-turn takes $p$ to $17-p$ in this numbering. The unit products vanish on admissible assignments and their total coefficient alone matters to the spherical inequality. The script stores the resulting half-integers doubled and lists one entry per orbit under the half-turn before assigning the unit term. The data can be checked without referring to their derivation.

Of the $2^{18}$ red masks, 751 are admissible. Direct enumeration gives

$$
 \sum_p c_p r_p+\sum_{p<q}a_{pq}r_pr_q\ge1
\tag{S1}
$$

on every admissible mask, with equality attained. The absolute coefficient sum is $6199$. This test is asymmetric. Averaging over permutations of the two colours would change its admissibility hypothesis.

## 2. The radial check

Let $J(x)$ be the circular mean of $\exp(ix\cos\theta)$. Grouping the pair coefficients by squared distance $d$ gives integers $b_d=\sum_{|p-q|^2=d}a_{pq}$. The vertex coefficients sum to $-319$. Write

$$
 K(x)=-319+\sum_{d>0} b_d J(\sqrt d\,x).
$$

The nonzero $b_d$ have $d\le57$, $\sum|b_d|=5640$ and $\sum d|b_d|/2=33982$. We give a short verification of $K(x)<0$ for all $x\ge0$ using just integer inequalities and the circle moments.

For $x\ge1$, the series $J(x)=\sum_{j\ge0}(-x^2/4)^j/(j!)^2$ implies $J''+J'/x+J=0$ by differentiation. Hence $F(x)=\sqrt x J(x)$ satisfies $F''+(1+1/(4x^2))F=0$, and

$$
 \left(F'^2+(1+1/(4x^2))F^2\right)'=-F^2/(2x^3)\le0 .
$$

At $x=1$ the alternating series gives $0.76<J(1)<0.77$ and $-0.45<J'(1)<-0.43$. In particular $|F'(1)|<0.07$ and the energy is less than $0.81$. Thus $|J(x)|\le0.9/\sqrt x$ here. For $t_d$ the least integer with $d t_d^4\ge10^{16}$ the checker gets $\sum |b_d|t_d=35241224$. For $x\ge100$ it follows that

$$
 K(x)\le-319+\frac{0.9(35241224/10^4)}{\sqrt x}<0 .
$$

On $[0,100]$ truncate the series at $j=1200$. Each omitted term for any of the arguments has magnitude at most $(9/10)^j$, by $d x^2/4\le142500$ and $j!\ge(j/3)^j$. Thus the total weighted truncation error is less than $1/32$. Differentiating the circle integral twice gives $|J''|\le1/2$, so $|K''|\le33982$. For each interval of length $h$ test the larger endpoint value of the **truncation** plus $33982h^2/8$ against $-1/16$. If this test succeeds, interpolation of the **true** function bounds its value by $-1/16+1/32<0$ throughout. Start with the 100 unit intervals and bisect any failure, stopping with an error if length $1/256$ fails. Exact evaluation after clearing denominators passes on 633 intervals using 634 distinct nodes. This verifies the sign independently of floating point estimates.

## 3. From this sign to a set and radius

Use Theorem 2 and (13)–(15) of the [main proof](hadwiger-nelson-quantitative.md). Set

$$
 n=k=2,\quad m=1,\quad B=9,\quad C=6200,\quad
 g=1,\quad \epsilon=1/49600,\quad b=49601.
$$

Use $W$ consisting of the $18\cdot17$ ordered differences and the unit vector, hence $|W|=307$. Compute $Q,D_1$ by (9)–(12) and §5.1. Take $N_A=1+19D_1$, so the set has at most $N_A b^{N_A}$ points, with coordinate bounds (16)–(18). Every sampled site has norm below 9. Thus a disk about the origin of radius

$$
 R_*=9\big((b-1)N_A+1\big)
$$

contains the entire witness.

Here is the direct labelled argument for this use of the theorem. If there were an avoiding colouring of (13), let $f(x)=\sqrt{\lambda(x)}r(x)$ and put $K_f(v)=\sum_x f(x)f(x+v)$. Its spectral weights are nonnegative with sum at most one. Apply (7) to the negative radial side $-K(2\pi t)$, which is nonnegative and has constant at infinity $319$. Orthogonality on the finite torus of §4 gives

$$
 \sum_p c_p K_f(0)+
 \sum_{p<q} a_{pq}\mathbb E_R K_f(R(q-p))\le\epsilon C .
$$

In this formula $p,q$ denote their site vectors. The translation estimate of §4 replaces each correlation by the corresponding product of indicators on the translated rotated strip, with total cost at most $4C/b$. But all these assignments satisfy (S1), so $1\le\epsilon C+4C/b<1$, a contradiction. In matrix notation these are exactly the red-red blocks of §8 with diagonal coefficients $c_p$ and off-diagonal coefficients $a_{pq}/2$. The proof needs the local inequality only on assignments allowed by the patterns being avoided. No extraction of a measurable colouring or choice of a limiting radius occurs.
