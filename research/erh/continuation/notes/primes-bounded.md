# A bounded certificate variant for the common-mesh construction

This is a supplementary mathematical note on the last search in [primes.tex](../modules/primes.tex), lines 714–755, SHA-256 `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b`. The stated result `pr:target` uses a simultaneous arithmetic table obtained by searching jointly for a tuple and a successful precision. It needs no complexity estimate. The note records how a numerical bound could be supplied after fixing parameters. No additional assertion in the theorem depends on the variant.

The idea of a second enumeration independent of the probability weights comes from [the earlier candidate](../../erh.tex), `erexc-regular` and lines 2967–3032 at commit `8fdd3e5d9adbea452387506a7c9816a95e186a12`. See its [original notes](../../notes/excess.md) and the [comparison](../checks/seed-primes.md). The mesh, the finite set of tests, and the surplus available for verification differ here.

## Fixed inputs

Fix an integral basis multiplication table for the Galois field $K$, the unit element, the matrices of the group $G$ in this basis, $h\in G$, and a finite excluded list $S$ containing the ramified rational primes and the exceptional primes in `pr:cyclic`. Set $d=|G|$, $C=[h^{-1}]$. Fix the rational $\delta$, $\xi=\delta/1000$, $a=A_0/B_0=1/2-\delta$ of `pr:target` with $A_0,B_0>0$, and the split prime $q$ selected there. The existence of a principal prime at $q$ enters the later digit arguments. Its generator is unnecessary for the band search itself.

Use the same fixed integer $M$ as in the inward rounding of $\log\mathcal H$ in lines 498–518 of `pr:gaussian`. For $n\ge1$ write
$$
 u=A_0n,\qquad X=q^{B_0n},\qquad m=q^u,\qquad b=\log q,\qquad D_X=m^{-1+\xi}.
$$
In base-$q$ logarithms, those rounded components lie in $[-\xi u,\xi u]$, with endpoints on $M^{-1}\mathbf Z$. Their lengths and successive gaps lie in $[1/M,P/M]$, and the number of components lies in $[u/P,Pu]$, for some fixed positive integer $P$ and all sufficiently large $n$. Indeed the original complete windows have fixed positive length and gap, rounding changes each length or gap by at most $2b/M$ in natural coordinates, and their count is comparable to $T=\log X=bu/a$. One can use the integer $P$ large enough for all three upper and lower bounds at once.

Thus the only data from the analytic part for this additional search are a finite list of integer or rational parameters. The existence proof for these parameters still uses the off-line zero, including comparison of its associated rates.

## Bounded lists

Use coordinates $y=\log_q s$. Enumerate all sorted, disjoint lists of intervals satisfying the preceding restrictions in the grid. There are at most $2M u+1$ grid points for the whole range. Require $Pu\le m^{16}$. Compute the list
$$
 \mathcal P=\{p\le m^3:p\text{ prime},\ p\notin S,\ 
                    Xm^{-2\xi}\le p\le Xm^{2\xi}\}.
$$
It is the full list needed for the proof, since $1/a+2\xi<3$. For each $p$ the rational coefficient $w_p^{\,0}=(p-1)F_C(\sigma_p)/p^2$ is computable by a bounded enumeration. List all subsets of the $p^d$ element ring given by reducing the integral basis modulo $p$. Test for proper ideals with field quotient. For one such ideal test the matrices of $G$ on the basis for the formula $g(z)=z^p$ in the quotient. Equality on the basis suffices by $\mathbf F_p$-linearity. It implies stabilization of the prime by containment and bijectivity, and there is exactly one such element by unramifiedness. Changing the ideal only conjugates the element by `fi:frob` in [fields.tex](../modules/fields.tex). Compute the class indicator and the class size in the group table. All of this presumes valid fixed field and group data.

For the mesh set $N=m^4$, $t_0=m^{-15}$ and try the steps
$$
 \Delta=m^{-4}+j m^{-20},\qquad
   0\le j\le \lfloor m^{12}/4\rfloor .
$$
The cuts in these coordinates are $c_i=i\Delta$ for $0\le i<N$ and $c_N=1$. Check `pr:avoid` as
$$
 p/p'\notin[q^{k\Delta-2t_0},q^{k\Delta+2t_0}]
 \quad(p\ne p'\in\mathcal P,\ 0<|k|\le N).
$$
For each $i<N$ try the integers $l$ with $|l|\le u+2$ and midpoint
$(c_i+c_{i+1})/2+l\in[-\xi u/2,\xi u/2]$. This bound contains all lifts of positive probability by `pr:partition`, since unlifted midpoints belong to $[0,1]$. For a proposed list $l_i$ take the intervals $[c_i+l_i,c_{i+1}+l_i]$ for $\log_q L$ and trim each by $t_0$ at both ends for $\log_q L^\circ$. Require the whole untrimmed list to lie in $[-\xi u,\xi u]$.

All lifts give the periodic tiling, since there is exactly one representative of each cell modulo one. For explicit elementary size guards require
$$
 m^{11}\ge4,\qquad 2q\le m^8,\qquad
 m^{1-\xi}\ge2,\qquad m^{16-\xi}\ge2M .
$$
The cell length is at least $3/(4N)\ge3t_0$, so trimming leaves at least $t_0$. A positive gap in the untrimmed band contains a full cell. Trimmed cells have gaps at least $2t_0$. The log length removed is $2bNt_0\le2q m^{-11}\le m^{-3}$. The derivative of $q^y$ on the whole range is at least $b m^{-\xi}\ge m^{-\xi}/2$ by the integral lower bound on $\log 2$. Thus the trim-to-complement distance, the cell lengths, all positive intervening gaps after merging touching intervals, and the corresponding lengths and gaps for $\mathcal H$ are at least $m^{-16}$ in ordinary coordinates. These guards hold eventually for the fixed inputs.

## Testing a continuum of dilations

For each candidate tuple form the exponentials with base $q$ of its incidence cuts inside $\log_q\mathcal H$,
$$
 \frac Xp q^{c_i+l_i+t_0},\qquad
 \frac Xp q^{c_{i+1}+l_i-t_0}.
$$
Include both endpoints of every component of $\mathcal H$ itself. Sort on each component, discard duplicates, and test every cut and the geometric mean between adjacent cuts. On an open interval between consecutive cuts the incidence of every prime is constant. Membership of a cut itself uses closed inequalities. This verifies the continuum assertion for a proposed tuple. In the existence proof of `pr:probability` and the simultaneous test there, the cuts for **all** lift options were taken before sampling. Testing fewer cuts after a tuple is specified is sound by the same constancy.

Every comparison here is between products of positive rationals and rational powers of positive rationals. This includes testing a geometric mean. Raise both sides to a common positive denominator and clear any negative exponents. Thus all incidences, the mesh test, and equality cases are integer calculations. For example no call to a real logarithm is needed to sort the endpoints.

## Rational cushion

At each test compute the lower score by replacing $\log p$ in $\sum w_p^{\,0}\log p$ over the selected primes by the sum
$$
 L(z)=2\sum_{j=0}^{H_z-1}\frac{x_z^{2j+1}}{2j+1},\qquad
 x_z=\frac{z-1}{z+1},\qquad H_z=2zm^8
$$
with $z=p$. For integers $z\ge2$ the integrated geometric series gives
$$
 0\le\log z-L(z)\le\frac{2}{(2H_z+1)(1-x_z^2)}
       \le\frac{2z}{2H_z+1}<m^{-8}.
$$
Use $b^+=L(q)+m^{-8}$ and the least $D^+\in[0,1]\cap m^{-8}\mathbf Z$ with $D^+\ge D_X$, computed by integer powers. Require at every test
$$
    \sum_{\mathrm{selected}\ p} w_p^{\,0} L(p)
               > b^+/d+\tfrac32D^+ .
$$
Every pass implies the strict score bound of lines 748–752, since all coefficients are nonnegative. The error on the left is at most $m^{-5}$ because at most $m^3$ terms occur and each coefficient is at most one. The increment on the right over $b/d+\tfrac32D_X$ is at most $\tfrac52m^{-8}$. The existence proof gives a tuple with true score above $b/d+2D_X$ at **all** tests. Hence it passes eventually, since
$$
 m^{-5}+\tfrac52 m^{-8}=o(D_X).
$$
Using $2D^+$ in this version would consume the full displayed surplus without leaving a numerical comparison margin.

## What the bound supplies

Enumerate in a fixed lexicographic order with empty output for $n=0$ or failure of all candidates. Lists have length at most $Pu$ or $N$ with the displayed bounded choices per entry. The prime loop, finite quotients, tuple enumeration, cut lists, integer powers and rational sums use only primitive recursion in $n$ after the finite parameters are fixed. A passing output can include the chosen tuple and its rational comparisons. The independent analytic existence proof gives eventual success. This observation avoids even the open-ended search for a precision in the final band calculation. It does not give a uniform rate for obtaining the fixed parameters or the first successful tail of scales from a field presentation, efficient computation, or an effective determination of zeros. The paper asserts only the arithmetic choice it needs.
