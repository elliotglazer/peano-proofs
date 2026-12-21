# Working notes on the two changes

These are the mathematical working records for the present calculations. The first two manuscripts written here were [rotations.tex](rotations.tex) and [pairs.tex](pairs.tex). The source-generation record [revision.py](revision.py) carries those changes into the two complete manuscripts.

## R1. Why the number of sampled cosines matters

Put $T=J\omega$, with $\omega=2^{-16}$. The count in the earlier proof needs $T/6>2^{43}+2^{23}h+2^{40}$. There is slack even in this inequality. A small change to $J$ would save a level in the displayed *top exponent* while leaving the number of nested powers unchanged. The main opportunity is the product of the following three factors.

1. Passing from a child of scale $t$ to a parent of scale $2t$.
2. Counting two scalar frequencies with the moment raised at threshold $2^{-36t}$ even though only a child test with probability below $2^{-t}$ needs to be excluded.
3. Taking a binomial upper tail with an exponent only $\omega t/6$ per sample.

For large scales the term $72wt$ comes from the second factor. The parameter $w=2^{33}$ is already large, so the ratio of the exponent in the scalar test to the exponent in the sample tail is important. For short lists the inverse estimate replaces this moment cost by rational denominators, at the price of a fixed term $2^{38}$ in each denominator logarithm.

## R2. Choosing the moment order

Keep the actual directions of the older construction unchanged. Suppose the available number of groups is $2^{14}u$ and take a shorter difference of two sums of $r$ directions. The cost of a collision on a rational line is bounded via independent marking of groups. If $k=u/r$, $v_0$ bounds the reciprocal square root of the number of unit residues, and $\lambda>0$, the resulting negative logarithm per $r$ is at least

$$
2\log_2(\mathrm e\lambda\,2^{13} k)
  - v_0\,2^{14} k(\exp(\lambda)-1)\log_2\mathrm e
  -\log_2(1/v_0)/r.
$$

At $k=19$, $\lambda=11$, $v_0=9\cdot 2^{-40}$ it is above $44.05$ at large scales. I used $44$ to leave room for the factor four in the two-direction extraction. A true tail of $2^{-8r}$ at $\omega/4$ gives moment at least $2^{-44r}$. The resulting ratio is $44/8$, compared with $36/1$ previously. To keep the true and empirical tails distinct, I used the thresholds $0.251\omega$ before rounding and $0.252\omega$ after rounding.

The small constant margin in the line estimate matters. Using $2^{-36}$ instead of $9\cdot 2^{-40}$ or charging the cost at a whole extra dyadic scale loses useful room. The exact check compares rational powers and bounds $\exp(11)$ by a Taylor sum with a geometric remainder. Once $r=\lfloor u/19\rfloor$ is fixed, $19r\le u<19.01r$ is more than enough.

## R3. Interpolating weights

A sublist need not contain a prescribed number of consecutive full groups. At a list with halves $U,V$, the empirical average of $|pF_U+(1-p)F_V|$ is convex in $p$ when $F_U,F_V$ inside the modulus denote the complex means. Move outwards from $1/2$ in a direction of nonnegative one-sided derivative. A half with the larger endpoint value need not make the entire intervening path monotone. The derivative criterion does. Give that favoured half weights $1/2+j/256$ for $0\le j\le128$.

The probability of a single group is at most $1/M$ for $M=2^{14}t/p$ if each half has $2^{14}t$ groups. In the marking estimate use the random mass $X=\sum p_i B_i$. Then

$$
 \mathbb E \exp(\lambda MX)
 =\prod_i(1+v_0(\exp(\lambda Mp_i)-1))
 \le\exp(v_0M(\exp(\lambda)-1)).
$$

This is the old bound with the effective number of groups. The denominator is still that of the supporting list. It is at most the cost of twice the effective scale and has negligible effect on the numerical margin at large scales. The rounded form in a given parent determines the test on the following weighted list. Only the favoured half and the stage are additional data. In particular no position in the top list is part of a frequency count. At a completed half the exact function agrees with the one written in the new coordinates, even though its next rounding can change.

## R4. Changing the true-tail criterion

The large-scale exponent $8r$ is only about $8/19$ of the scale. The inverse estimate for the small blocks uses $t$ itself. I first considered treating the crossing in a single dyadic step. A large parent could then cost about $2(91/19)2^{34}t$ while the old child tail pays just $Tt/6$. That accounting does not work. Instead repeat the test at the same node $a=2^{-26}R$, applying the new small-list criterion on the repetition. The empirical function is identical and the parent costs at most $(91/19)2^{34}a$. At this very large $a$ the sharper tail $Ta/3$ is available. This covers the switch.

For $t\le a$ I extended the coefficient-box argument to $2^{-47}\log L$ with a packing exponent of $1/180$. The calculation retains $\sigma>L^{-1/160}$ and hence both preliminary $1/32$ estimates. This is needed because just above the old cutoff the loss $\rho\log L$ in the moment count could cost too much. The new high-scale inequality $\rho\log L<2^{30}a$ puts the loss below $19.01/16$ units of $2^{34}r$ for each scalar image.

The choice of $J$ gives $T=63\cdot2^{32}+2^{26}h$. The most restrictive margins are the full root grid and the large parent. In units of $2^{32}R$ one pays below 19 at the root and has at least $5.92\cdot63/19.01$ available. In units of $2^{34}r$ at a child one pays at most $91\cdot1.01$ and has at least $5.92\cdot63/4$. The linear term in $h$ covers arbitrarily large $m$ in the small-list count.

## R5. Lower estimate

Let $w=143/145$. The older integral with $4096$ in the midpoint criterion gives $5/p$ only a little above $457.5$. In terms of $h=\cos\theta-w$, the required cutoff is $h\ge12w/S$. Reducing this threshold increases the integral of pairs where neither equilateral completion can be active. A continuous exploratory calculation of the intervals in $Y$ indicated a value near $458.05$ for $S=8192$. The target was to retain this gain with a rational lower integral and an exact exclusion. The final $2048$ by $64$ subdivision gives $5/p>458.02$.

The bound $2S+24$ on the absolute projection coordinate, in integer grid units, stays unchanged in form. Altering $S$ in one module alone would compare inconsistent units. [refine.py](refine.py) sets the mesh denominator in all four pinned modules. Only the cases with $B\ge2$ need repeating. If $B\le1$ and $f=1$, the only inter-cell edge is forced. If $B\le1$ and $f=0$, one unforced failure is allowed anyway. No use of the smaller mesh is needed there.

The exploratory geometry work split candidate 38 off because of its depth in the previous article. It closed separately with 5,250 centre assignments and 84,100 recursive boxes. The other candidates gave 220,278 assignments and 180,500 boxes. The case data from these calculations form [cases459.tsv](cases459.tsv), followed by a fresh combined replay. The finite calculation never assumes that success at the midpoint test is sufficient for the discount.

## R6. Other paths

The geometric balance criterion tests simultaneous lists on translated patterns. On the previously studied 90 unit directions there are 48 additive colourings modulo five. They arise by taking the 48 vectors $x$ with no zero pairing with the 15 four-dimensional rows of the axial list, then $(x,x)$ on the doubled list. Those data alone do not imply flexible vertices. The flexible law modulo eleven in the separate residue research shows why adding all the geometric edges on those old patterns still fails to establish the rigidity hypothesis. The upper proof here avoids it entirely.

An attempted improvement in the crossing argument used the graph of successive neighbours on the unit circles. For each arc joining $y,z$ about $x$ put $b=(y-x)\cdot(z-x)$. A repeated arc pair has other centre $x'=y+z-x$. For a fixed origin let $f(v)=|v|^2/2$. The sum of $f(y)+f(z)-2f(x)$ over all arcs is zero, by the cyclic order and symmetry of the neighbour relation. On a doubled pair the sum is $-2b$, with the same $b$ at each centre. Consequently

$$
 \sum_{\text{single arcs}}\big(f(y)+f(z)-2f(x)+b\big)
       =\sum_{\text{all arcs}} b .
$$

The right hand side is bounded below by $2m-2\pi n$ using $\cos\theta\ge1-\theta$ and the sum of the angles around each centre. Thus many singleton arcs are needed when the diameter is bounded. A crossing improvement would also need control of the crossings incident to these arcs. This identity alone does not give a larger vertex lower bound. No such increase is used in the results.

## R7. Overlapping intervals and the exponent 50

The selection argument of R1–R4 reduced 63 to 54. Its cancellation step still used $n=32768$, $B=n/2$. With the same uniform distribution on exponents and two successive parity partitions, the estimate for the sampled mean was

$$
 2\left(\left(\frac{\delta^2}8-\frac1{2n}\right)^2-\frac1{2n}\right),
 \qquad \delta=\frac{197}{1000}.
$$

Increasing $n$ reduces the diagonal loss but raises the polynomial degree and the moment order. The terms in the second sum indexed by two half-gaps $l,r$ were counted over all exponents. One need only keep relatively short gaps at both steps, provided the lower bound for the *weighted* sum survives both projections.

For $2a$ consecutive exponents the direct approach of repeating the proof on disjoint blocks has a drawback. The set of admissible centres for a given gap is sparse near every boundary. It is cleaner to sum the squared norms on all integer translates of one interval. Include even those intervals extending outside the exponent range, with zero extension of the vectors. Every exponent then costs exactly $2a$ on the diagonal, and the coefficient of a pair of gap $2l$ after normalization is $1-l/a$. In one of the four classes no odd gap is present. Projection on the constants and summation over all four classes and all translates cost at most $4(n+2a)$ in Cauchy–Schwarz. After division by $4a$, this gives the first display in [windows.tex](windows.tex).

For the second application there is one family per retained $l$, with at most $n$ positions in each. Write $W_a=(a-1)/2$, $W_b=(b-1)/2$. The weighted sum over $l$ of the projections appearing before the second square, after taking real parts, is exactly the first weighted pair sum. Thus the dimensionless bound is

$$
 \frac{bn}{4(n+2b)W_b}
 \left(\frac{an\delta^2}{4(n+2a)W_a}-\frac1{2W_a}\right)^2-\frac1{2W_b}
$$

provided the expression inside parentheses is positive. That sign is needed for the Jensen step. Every occurrence of $(c,l,r)$ contributing here can be charged to a unique centre and polynomial. The weight $w_a(l)w_b(r)$ does not depend on which rotation coordinate was fixed. This last property is essential for the final contradiction, because it lets one average over that coordinate using the same distribution on $l,r$ at every step.

With $n=2^{28}$ the best first length for fixed $B=a+b=12288$ in a floating search was near $1468$. I took $a=1472,b=10816$ and checked the lower bound against $83/10^6$ with exact fractions. Both the old $n$ and the equal split $a=b=6144$ fail at this threshold. The value of $n$ barely affects the other estimates because the old argument had $m-s\ge1024$. The relevant ratio for frequency transport is $10n\,2^{-16(m-s)}$. The length of the interval does not enter the denominators of the spectral tests.

## R8. Coordinating the parameters

There are three costs, from the root grid, the transition at a large list and the transition at a small list. Roughly the first two cost $2B\log Q$ and $4wzr$, where $2w$ is the scalar moment and $2^{-zr}$ is the scalar threshold. At $u/r\simeq28$ with the old $Q$, the first would dominate. The period $p$ of the testing grid need only contain the denominators of $U,S$ and the dyadic mesh. Set $p=2^{450m}D[R]D_S$ and $L=2^R p D_C W_0(N^8)!$. In particular $Q/p$ clears $D_C W_0$ and the extra $Q$ clears $D[R]D_S$. Thus $Q^2/p$ has every needed factor, and the cost of the root grid is halved. The new $p$ is still larger than $2^R$ and all the multiples of $p$ used for the final coefficient box are available with the new denominator.

With $B=12288$ the local prime calculation requires a change. For $q>4B$, $\log q$ need not exceed 16, so $j\log q<96B$ alone no longer implies $j<6B$. The correct cutoff is $6B\log(4B)$. At and above it the estimate $4B q^{-j/(3B)}\le q^{-j/(6B)}$ is immediate. Below it the nonexceptional primes have $j<6B$ and the sharper $1/q$ estimate applies when $j\ge2$.

The threshold $3\omega/16>2^{-16}$ makes a true tail of $2^{-13r}$ pay $2^{-45r}$ in the moment. The valuation estimate gives an exponent above $45.4-0.327$ per $r$ before the fixed loss. Set $a=2^{-27}R$ for the switch of list criteria, distinct from the variable in the interval argument. In units of $2^{30}$ per child parameter the four comparisons are

| Step | Number of bits charged | Bits available in the tail |
|---|---|---|
| First list | $29$ | $884/28.01$ |
| Large list | $840\cdot1.01$ | $884$ |
| New criterion at $a$ | $840/28$ | $34$ |
| Small list | $10+2^{-7}h$ | $85/4+2^{-7}h$ |

The bottom scale now has $t_0\ge256$ because $m\ge2^{21}$. The resulting $T=J\omega$ is larger than $(85+2^{-5}h)2^{30}$. At $e=259025$ the total inner exponent is $1119855528902660<2^{50}$, as checked in [audit.txt](audit.txt). This second revision changes neither the lower manuscript nor the mesh argument in R5.

