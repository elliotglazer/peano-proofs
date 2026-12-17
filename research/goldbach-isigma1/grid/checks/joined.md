# Joined proof review of the third assembly and the article

17 December 2026 UTC. These checks supplement [TG-G14–20 and G22](assembly.md) and [TG-G02–13 and G21](analytic.md). The optional [TG-G23 approximation](../notes/mediants.md) is outside the argument of the article.

## TG-G24. Versions and scope

I compared the third assembly against the second, the intermediate contour revision and the article. I extracted all seven component ranges directly from each of the last two texts and verified the SHA-256 values in their component tables, including line endings. Line numbers below are those of the article. For the third assembly add one to locations following line 147.

| Object | SHA-256 |
|---|---|
| [Third assembly](../../drafts/assembled-03/goldbach-isigma1.tex) | `ec5f83371dee4d9c1067ad12ff3ad0c0eb92b9bccdd1fada10a4b5bd61c41539` |
| [Third component table](../../drafts/assembled-03/components.json) | `9bdf0f3a568e4ffd92cce23982034af1672ac76be01c334d2e4b555cadb1a194` |
| [Article](../../article/goldbach-isigma1.tex) | `10aa75dfe52fe24827e4082ed952fbd07fc75ed042d124e390c6c53d3cad8a43` |
| [Article component table](../../article/components.json) | `7497b89cb93230d34c24a3101e7c51ea57143c0a0ce91513040b0832c4e37437` |

The substantive differences from the second assembly are the sparse cover, explicit contour and boundary-mesh constants, the shorter conductor range and the lower bound on the number of ordered representations. The third assembly and the article have identical finite, analytic, Fourier and bibliographic components. The article makes three clarifications. Line 80 limits the table size claim to the primary computation. Lines 147–148 separate both implications from the proposed proof of the arithmetic premise. Lines 2297–2299 write the record trace as $D(n,v)$ rather than overloading $R(n)$, the representation count. I found each clarification accurate. No source or proof of the arithmetic premise is added by these edits.

## TG-G25. Sparse cover and same-parameter replay

Lines 178–313, component SHA-256 `cd6c079f812f234c8ea0e2a433e060fde38a2b4385ac076cff9dada420152768`. Here $W=2^{21}$ and $C=2^{13}$. The proof that the ordinary sieve is exact still applies. For the residue search its largest index bound is $64h=2^{23}$. For $a=2j+1$, $0\le j<h/2$, the inspected slice has exactly the indices $j+sh/2$ for $0\le s<128$. The small prime progression for the second check has $W+C$ entries. Although this now exceeds $BW$ in the first two rows, the only block there is $b=0$. A removal in it uses $x=i+c$ with $0\le x<W$, so neither index can exceed $x$. At $b>0$ one uses $j=bW-c>0$ and $i=x+c\le W+C-2$, hence $i+j=bW+x$. This also verifies the sign of each shift in the implementation. Intersecting the unbounded complement of a shifted word with the missing-position mask can affect only indices in that mask.

For $b>0$ the tested number is $p=1+hj$, always odd, with $p\le131941395333121$ and $h=131072$. In the short test the exponent $p\mathbin{//}2$ equals $(p-1)/2$. A result $-1$ ensures that the base is a unit at every prime divisor $\lambda$ of $p$ and that its order there divides $p-1$ but cannot divide $(p-1)/2$. Indeed $-1\ne1\bmod\lambda$. In the cycle decomposition under multiplication by that base every cycle on the nonzero residues has that order. Thus $\lambda-1$ contains the full power of two dividing $p-1$, a multiple of $h$. The trial divisors contain every possible least prime divisor of a composite survivor, including the square-root endpoint. Only 87 trials may be needed since $(1+88h)^2=133040930029569$ exceeds every tested $p$. The prefilter and any earlier stop on the wrong residue only discard entries. They never certify primality alone.

I reproduced the ordinary Python calculation and independently checked every selected prime and every interval with the same parameters. The two checks agree on all columns below. The extra columns give the greatest offset used in a row and the number of tested offsets including all skipped offsets. The last row is the only one with a positive block index.

| $h$ | $K$ | $B$ | shifts | greatest $c$ | probes | first odd | last odd |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 132 | 375 | 376 | 9 | 4194305 |
| 1024 | 20 | 1 | 181 | 1189 | 1190 | 2117635 | 2147483649 |
| 131072 | 75 | 481 | 122935 | 5869 | 1952668 | 278265859 | 132216273240065 |

There are 483 blocks and 123248 successful offsets in total. The interval endpoints are $h(t+K)+3$ and $hBW+1$. For an odd target between them write $n-2=a+hv$, $0<a<h$ odd. Then $t+K\le v<BW$, so $u=v-s$ belongs to the checked range for the supplied $s\le K$. The two selected indices $u=i+j$ give the remaining two primes. The intervals overlap and the separate sum for seven closes the lower end. The last endpoint is above the analytic threshold.

### Independent segmentation

The [extra checker](segments.cpp) takes no input beyond the displayed parameters. It first sieves ordinary integers up to $2^{24}-1$ by the usual deletion of proper multiples starting at each prime square. This includes every lift candidate and every possible least prime factor of the other composite candidates. This diagnostic allocates larger tables than the primary calculation.

For each odd prime $d$ through the required square root, the program obtains $r$ and verifies $0<r<d$ and $hr\equiv1\bmod d$ directly. The candidate for $r$ is the power $(h\bmod d)^{d-2}$. Existence follows by the same multiplication cycles as above. A small index $i$ gives a multiple of $d$ exactly for $i\equiv-r\bmod d$. Keep the entry if its value is $d$. For the large anchors, the congruence is instead
\[
        d\mid 1+h(bW-c)\quad\Longleftrightarrow\quad
        c\equiv bW+r\bmod d .
\]
Starting at $r$, add $W\bmod d$ for each successive block and subtract $d$ once when necessary. Clear the entire indicated progression of offsets in the block. Every large anchor exceeds the sieve limit, so no prime can be removed. This constructs primality flags independently of the short tests. Replaying the short tests on all requested offsets then checks each success against the flags. The short tests skipped 918 prime candidates among these offsets, which is allowed. No positive modular test in this run needed rejection by a trial divisor. The pseudoprime control below explains why the divisor check remains necessary in the general proof.

For each block the checker uses a byte at every position still needed. Given a selected $j$, it adds $j-bW$ separately to the increasing list of small prime indices, restricted by two searches to $0\le i+j-bW<W$. Each flagged byte is counted only on its first removal. Both the counter and a separate scan of the final bytes must confirm coverage. This verifies the addition directly without a bit-shift implementation. The residue search, stopping positions and shift counts are all recomputed. The independently selected earlier proof of TG-G17–18, with different parameters and an external list of indices, remains a separate cross-check on the endpoint.

On the compilation target the ordinary indices and loop differences fit in signed 32-bit words. In particular $480W=1006632960$, $481C=3940352$, and the largest residue test is below $128h=2^{24}$. Products defining the prime candidates and upper bounds use unsigned 64-bit integers. Modular powers examine 48 digits, enough for all exponents, and use 128-bit multiplication of residues below $2^{48}$ before taking the remainder. A value used in the trial square is below $2^{24}+h$. The diagnostic uses no floating-point test.

### Reproduction and invalid cases

Using CPython 3.9.6 and Apple clang 17.0.0 (clang-1700.0.13.5) targeting arm64-apple-darwin24.3.0, run from this directory with a writable temporary subdirectory.

```sh
python3 -I -B ../../finite/sparse.py
mkdir -p scratch
c++ -std=c++17 -O3 -Wall -Wextra -Werror segments.cpp -o scratch/segments
scratch/segments
python3 -I -B segment-controls.py
```

The [controls](segment-controls.py) check the exact source digest first. They exercise the actual short test on the prime 257 and on $49141=157\cdot313$, which passes the base-two modular check but fails the divisor test for $h=4$. They also compile four intentionally incorrect copies in a temporary directory. The first forces the inverse to one and fails the congruence check. A shift error of one leaves the first position for the smallest target uncovered. A forced success at $b=1,c=0$ promotes $1+2^{38}$, divisible by five, and the segmented sieve rejects it. The final incorrect endpoint fails the terminal comparison after complete coverage. All expected failures were observed. The primary output agrees byte for byte with the [recorded output](../../finite/receipts/sparse.txt).

| File | SHA-256 |
|---|---|
| [Sparse calculation](../../finite/sparse.py) | `ffb37a0ddb957ff2c9d36cdc63bfec1327265ed82cdd4c0ded9f3a785423eb32` |
| [Reproduced output](sparse-review.out) | `9ed455257f67e4d378f3e119de240c3a3200f511a9f2a1872de6fdc45561bd45` |
| [Segmented checker](segments.cpp) | `7284fc292112f9b3f20f32ad7cc1b0b3be4bbdafbbf1825969beb4235428addb` |
| [Segmented output](segments.out) | `cc8154ba4ff59954bf9e900b693509c87e2be628a99aeca71c2dedc237b9bfa8` |
| [Mutation checks](segment-controls.py) | `989755667dce8ca98a28a310e5541d69fc9ed964ba97fc6bb83515c243cb20ae` |
| [Mutation output](segment-controls.out) | `e1eb7a7cb67f0b3b9c5bb75fe353fcc9a952e43b742c7c2078e5875df1ec648a` |

These executions are author evidence on conventional arithmetic hardware. The arithmetic argument uses only bounded loops and the closed numeral evaluation explained at lines 299–313, with the short-test order argument added to the invariants. No correctness axiom for either implementation enters the proof.

## TG-G26. Contour uniformity after assembly

Lines 316–1605 are exactly [the fifth analytic draft](../drafts/05-uniform.tex), SHA-256 `848f4789394f9ea562aea0bb9a8dbd49348fe0df68a6915ba018a34942c4a181`. The [TG-G21 checks](analytic.md) apply with the local line numbers increased by 315. I reviewed all six substantive changes since the second assembly again in their consuming arguments.

* At lines 487–515 the area comparison is for a *given* error. Both boundary expressions already have names. A single mesh admits all required sign decisions by bounded maximization of enumerated witnesses, and shrinking the mesh gives the asserted identity of those names. No choice of exact signs over a sequence of meshes is used to define either integral.
* At lines 1206–1270 the reciprocal Euler bound and the theta tails give $|F(2)|\ge1/32$ and the ratio majorant $18432D^2d^{m+3}m^m$ with $m=2D+3$. The coefficient $25$ in $M=25dD\log(2D)$ dominates the sum $4+1+5+7$ of the separate logarithm bounds. This supplies the zero-count estimate at the same disk size, including the case $d=1$. Zeros on the boundary of the disk are left out of the logarithmic derivative expansion, whose analytic logarithm is needed only inside the disk.
* The error $72MR/D^2\le5400dR/\sqrt D$ at lines 1298–1306 tends to zero at a prescribed rate. A fixed sublist is included by taking $D$ large. A larger finite tuple may be chosen separately for this one use. This proves the estimate for that sublist, including when it is itself supplied by the later rectangle calculation.
* For $D=8(T+2)$, lines 1356–1392 give $M\le1600d(T+2)^2$ and $|F'/F|\le11M^2$ on the selected segments. The $2n+1$ candidate heights are separated by twice the radius of each of $2n$ open forbidden intervals, so equality with an endpoint is permitted. The case $n=0$ gives the single admissible height $T$. With the digamma and pole factors the stated bound $2\cdot10^8d^2(T+2)^4$ follows.
* Lines 1515–1545 give $C_{\theta_0}\le135r^3$ by $3+4(3r)^3\le111r^3$, and $(T+2)^4 e^{-T/(2r)}\le16\cdot5!(2r)^5/T$. Hence a numerical $T$ may be chosen for both horizontal integrals and the vertical tails before the disk tuple or the height $H$. The majorant on the left line then bounds the full line uniformly. The inequalities at the end concern the original named waves alone.

These changes cover variable conductors, scale $N/2$ at odd $N$ and real offsets in the primitive theorem. The application uses rational offsets only. Exclusion is needed for the field $\mathbb Q(\zeta_d)$ at the actual conductor, including $d=1$. The Euler factors at ramified primes and the continuations at smaller inducing moduli are unconditional in that argument. No step of the uniformity revision changes this restriction.

## TG-G27. The new range of conductors

Lines 1608–2191 have SHA-256 `2eab3ee68328555aa1ce0f77543b2f2ad27deb377cedf4f331cac240e79255f2`. The replacements in the hypotheses and at both major-arc bounds use $Q\le1.02L^2<2\sqrt N$, since $L^4\le .098\sqrt N$ in the indicated range. The energy argument still uses only conductor one. The changed minor-arc proof at lines 1916–1954 must simultaneously control $q$ and $q|\beta|$. A shortest gap alone would be insufficient for the new cutoff.

Set $m$ maximal with $m^2\le4N$ and $h=m+1$. In the cyclic ordering of the $h$ rational residues, ties retain both distinct indices. With $c=(h-1)/2$, the sum of the absolute distances of the indices from $c$ is $\lfloor h^2/4\rfloor$, by pairing the two sides for even and odd $h$. Each index appears twice across the gap endpoints. Thus the sum of the absolute index differences is at most $h^2/2$. Since the sum of the gap lengths is one, some gap satisfies $hg\le1.1-.2k/h$ where $1\le k\le m$ is its absolute index difference. This uses an ordinary rational search, including possible gaps of length zero. The signed residue difference, with the extra integer for a crossing of zero, gives $|k\alpha-a|=g$. Reduce $a/k$ modulo one to $b/q$ and take the offset from $a/k$ itself. Then $q\mid k$ and $q|\beta|\le g$, while $\alpha\equiv b/q+\beta\bmod1$.

For $u=k/h$ the bound $4N<h^2<4.001N$ yields
\[
 X^2/N\le 4.001u^2+\pi^2(1.1-.2u)^2 .
\]
The positive quadratic coefficient permits evaluation at the two endpoints. With $\pi$ replaced by $3.14160$ the values are respectively $1865980809/156250000$ and $1874283899/156250000$, both below $12$. Since $q\le m$ and $d\mid q$, the conductor satisfies $d^2\le4N$ and the actual wave parameter $d|z|\le X<3.55\sqrt N$. The remaining numeric comparisons and all applications to characters, energy, singular sum, major-arc replacement and proper prime powers are unchanged from [TG-G19–20](assembly.md). In particular the narrower hypothesis is used only where this improved approximation, the major-arc bound or the conductor-one calculation supplies it.

## TG-G28. Scope, counts and first-order return

The title and abstract concern the reduction under the numerical exclusion hypothesis. Lines 90–149 state the local first-order implication, the quantitative representation bound and the separate consequence of accepting the proposed proof of the full Peano assertion. Lines 2194–2277 retain the arithmetic conservation argument of TG-G16. The two universal sentences at lines 121–129 have only number quantifiers, after eliminating the total primitive recursive notation.

For the first, if the bounded implication at $n$ fails then $n$ is odd and greater than five. The finite cover puts it in the analytic range. If all cyclotomic records with $d^2\le4n$ are excluded, the primitive theorem supplies exactly the estimates used under TG-G27, a contradiction. The resulting witness consists of a positive $d$, an original record beginning with $\Phi_d$, and if needed an accepting trace of those primitive recursive tests. The revised predicate $D(n,v)$ includes the new bound on $d$ and agrees with TG-G15 after substituting $d^2\le4n$. The record has no asserted bound on length, ordinate or Taylor order. Deleting the restriction gives acceptance of an original Peano record. The argument is internal at variable $n$.

For the second implication assume the stated local exclusion and take any odd $n\ge132\cdot10^{12}$, including the portion also covered numerically. No finite lemma is required. The proof at lines 2166–2191 gives prime weight strictly greater than
\[
 (.2305-.0071-.21715-.00015)n^2=(61/10000)n^2 .
\]
The weight counts ordered triples, allowing repetitions, and every such triple has exponential factor $\exp(-1)$ because the sum is $n$. Each logarithm is at most $\log n\le l(n)\log2$. Hence
\[
 R(n)l(n)^3(\log2)^3>\exp(1)(61/10000)n^2 .
\]
The stated constant is valid because $21\cdot.0061\cdot2.7-.7^3=287/100000>0$. There is no rounding in the integer inequality. The exponent $l(n)$ exists by $2^n\ge n$ for $n\ge1$ and bounded search, and $R(n)$ is obtained by adding the bounded primality tests over the two indicated indices. Both computations have number traces by $\Sigma_1$ induction. Thus the proof at lines 2301–2314 applies conservation to a number sentence. This check uses the strict coefficient margin of the proof of `cf:large`, beyond its existence-only statement.

The two unconditional conclusions within this scope are the first-order implications. The proposed proof of $\mathcal E$ would discharge their arithmetic premise by modus ponens. I found no unresolved issue in the analytic transfer, finite computation or applications in the two specified assemblies. This is an author review of the conditional argument. It does not establish the proposed proof of $\mathcal E$ or claim formal verification.
