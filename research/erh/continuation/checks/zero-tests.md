# Exact finite examples of the numerical zero test

The application under examination is `st:bad` in [The number sentence](../modules/statement.tex), with [Numbers and tables](../modules/foundations.tex) for the coding and [Field codes and integral bases](../modules/fields.tex) for the ideal counts. The [program](check_zero.py) illustrates the calculation on small examples. Every output ratio is exact. This check is supplementary. The proof of [exactness](../modules/zero.tex) and the exclusion of all bad records use no premise from a program run.

## ER-ZT01. Versions and invocation

File | SHA-256 at this check
--- | ---
[check_zero.py](check_zero.py) | `efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1`
[statement.tex](../modules/statement.tex) | `2d2dea63797b843e096e646de806e64836422c02d7cbad6a5754fc1913585cac`
[foundations.tex](../modules/foundations.tex) | `becbe86972b6ec703bb8223506262444a507e80791b010f285efc351ce44bec6`
[fields.tex](../modules/fields.tex) | `b55904e795f10004bf3b4457811becb5fbe144e7ed95d9079c825a4b994cf0b6`
[analysis.tex](../modules/analysis.tex) | `335cf0f29b97b11a5d38498297aebfa92a512bf7bc8e2336e73bf6ac2bb89bb0`
[zero.tex](../modules/zero.tex) | `11de1c9305838b7ca0c8eba4c9a195e78909911dadb0dcdafd2f9e716efad818`

From the directory containing `checks/`, with Python 3.9.6, run

```sh
python3 -B -E -X utf8 checks/check_zero.py
```

The inputs are in lines 466–561 of this version. The source uses Python integer arithmetic, `fractions.Fraction` and other standard library modules. It takes no command-line data. The field and subgroup loops grow quickly. This is an illustration for very small records. No resource claim for large records is made. Results rely on ordinary execution of the interpreter and library, without verification of either.

## ER-ZT02. Which numbers are records?

For a list of natural numbers $v_1,\ldots,v_n$ the encoder takes
$b=n!(1+\max_i v_i)$, using maximum zero on the empty list, and solves
$c=v_i\bmod(1+ib)$ successively. A common prime divisor of two moduli would divide the difference of their indices while being coprime to $b$. It would also divide $b$, a contradiction. The code is
$\langle n,\langle b,c\rangle\rangle$ with
$\langle x,y\rangle=(x+y)(x+y+1)/2+y$.
The triangular number below the input recovers $x+y$ by integer square root. Decoding checks the required divisibilities and $v_i<b$. It permits nonminimal $b,c$, with no upper bound on $c$. The extra check $n\le b$ follows from $n\mid b$ for $n>0$. The empty list is allowed as a list but fails the polynomial check.

Integers use the even code $2z$ at $z\ge0$ and the odd code $-2z-1$ otherwise. A fraction uses the pair of the signed numerator code and the positive denominator itself. The polynomial uses a list of signed coefficients in ascending order. The enclosing list has entries $f,T,a,r,J,k,L,U,V$ in that order. The input decoding and initial validation occupy lines 33–178, with `bad` returning false on `Malformed` at lines 446–452. A test failure internal to the calculation raises an exception of its own.

The [first statement draft](../drafts/statement/statement-01.tex), SHA-256 `20b309bf989b878d31bd39f38ddce880b43f8d6e64a3254ae5cdca9b76efa71d`, left the nesting of a triple and acceptance of nonminimal residues implicit. The [second](../drafts/statement/statement-02.tex) specifies both and gives the evaluation-trace alternative. The examples use the single-number convention. The mathematical equivalence in `ze:exact` uses existence of a code and remains unchanged. The program's `Trace` holds selected intermediate results. It does not implement the alternative syntax for complete derivation traces in the number language.

Rechecks include the $50^2$ pairing round trips, four lists with and without adding a full product of moduli to $c$, and the unreduced representation $3/6$ for $T=1/2$. The 24 invalid controls cover a negative argument outside the natural-number domain, malformed lists and fractions, empty, constant, trailing zero, nonmonic or reducible polynomials, forbidden centers and radii including contact with the critical line, and invalid positive truncation or multiplicity bounds. Each must both fail decoding and give a false result.

## ER-ZT03. Arithmetic in the full ring of integers

For the irreducibility check a monic proper factor of smaller degree has degree at most $\lfloor d/2\rfloor$. Use $\lfloor d/2\rfloor+1$ nonzero function values among $0,\ldots,2d$, enough even for equal factor degrees. Interpolate every possible choice of signed integer divisors. Retain only nonconstant monic integral polynomials, and check division exactly. This shortens the $d+1$ interpolation sample in `fi:codes`. The monic factor criterion there ensures completeness. The quartic $t^4+3t^2+2$ exercises reducibility without rational roots.

Lines 181–289 compute the multiplication matrices, trace pairings, dual cosets, integral elements and integral basis. In the power order $A=\mathbf Z[\theta]$ compute its trace matrix $G$, set $b=|\det G|$, and test the $b^d$ representatives $v/b$ with $0\le v_j<b$. Membership in $A^\#$ is $Gv=0\bmod b$. All integral elements lie in $A^\#$ by closure under multiplication and integrality of traces. For surviving representatives test that the characteristic polynomial of multiplication is integral. The program interpolates the determinant at $0,\ldots,d$ using the permutation formula. The equivalence of this test to integrality is proved in `fi:codes`. The accepted cosets and the unit coordinate vectors generate the integer ring additively. For each pivot take the least positive scaled coordinate with earlier coordinates zero, also allowing $b e_i$. Subsequent coordinates can be reduced modulo $b$. Division in successive pivot positions gives a triangular basis. The program checks integral coordinates for all generators and all basis products, and checks $b=D[\mathcal O_K:A]^2$.

For $f=t^2-5$ put $\theta=\sqrt5$. The power basis gives $G=\operatorname{diag}(2,10)$, hence $b=20$. Among 400 candidates there are 20 trace-dual classes. The two integral classes have scaled coordinates $(0,0),(10,10)$. Independently all 400 are retested by the conditions
$$
 10\mid A_0,\qquad 400\mid A_0^2-5B_0^2
$$
on $(A_0+B_0\sqrt5)/20$, precisely integrality of its trace and norm. For $\phi=(1+\sqrt5)/2$ the basis found is $(\phi,\sqrt5)$. Its trace matrix has rows $(3,5),(5,10)$ and determinant $5$. In this basis $\phi^2=3\phi-\sqrt5$, $\phi\sqrt5=5\phi-2\sqrt5$ and $5=10\phi-5\sqrt5$.

## ER-ZT04. Subgroups and ideals

For an index $n$ lattice the quotient is killed by $n$, hence every such lattice contains $n\mathbf Z^d$. Enumerate triangular row bases with positive pivots $d_j$ of product $n$ and entries in column $j$ above its pivot in $[0,d_j)$. Successive least pivot choice and reduction by later rows give this form. An induction comparing rows in order of their first possible differing coordinate proves uniqueness, since a nonzero difference there would be divisible by the corresponding pivot and smaller in absolute value. For each lattice the program tests all representatives in $(\mathbf Z/n)^d$ by triangular division, checks size $n^{d-1}$, and checks distinctness of resulting subgroups. The full inverse images give precisely the required lattices. Lines 294–346 keep the subgroups stable under all basis multiplications. By distributivity this is equivalent to being an ideal of the integer ring. As a separate enumeration, direct testing of all subsets of the right size containing zero for closure under addition gives the same entire subgroup lists for $d=1$ through $n=5$, $d=2$ through $n=4$, and $d=3$ through $n=2$.

At $n=2$ the order $\mathbf Z[\sqrt5]$ gives one index-two ideal, while the integer ring gives none. Indeed $t^2-5$ has the single root $1$ modulo $2$, whereas the polynomial $t^2-t-1$ for $\phi$ has no such root. At $n=5$ the integer ring has the unique retained subgroup $\{(0,j):j\in\mathbf Z/5\}$ in the computed basis. Switching to $t^2-t-1$ gives the same discriminant and the same ideal counts and numerical test throughout. Additional checks give $D=4$ and counts $(1,1,0,1,2)$ through $n=5$ for $t^2+1$, and $D=23$ and counts $(1,0,0,0,1)$ for $t^3-t-1$.

## ER-ZT05. Rational approximations and strict comparison

Lines 352–463 form each pair of real and imaginary coordinates with exact rationals. For $x=(n-1)/(n+1)$ integrate the first $U$ terms of the geometric series for $2/(1-x^2)$ to obtain $u_n$. Bounding the remaining denominator by its endpoint gives $b_n$. Form $e_n$ by iterating multiplication by $-iT u_n/(j+1)$ from term one. The bounds use $|T|b_n$ for the phase change plus $(|T|u_n)^V/V!$ for the integral remainder along the real interval. At $n=1$ this gives $u_1=b_1=\eta_1=0$ and $e_1=1$, including the zeroth powers.

The program adds $a_n(-u_n)^j e_n/(n^2j!)$ to $w_j$ and the finite error terms of `st:bad` to $4^j3^d/L$. In the polynomial for $H$ it takes $(1+iT)w_j+w_{j-1}$ only through $j=J$, with $w_{-1}=0$. Re-expansion at $y$ uses $s-c=(s-y)+(a-2)$. Evaluation at $s-y=0,\ldots,J$ checks the whole degree-at-most-$J$ polynomial identity in each example. The opposite sign of the shift produces a different quadratic test polynomial. The inputs $T,-T$ give conjugate coefficients before and after multiplication and translation and identical real errors and comparison sides.

Two full records used here are

* $f=t$, $T=0$, $a=3/4$, $r=1/8$, $J=k=L=U=V=1$. Here $D=1$, $(w_0,w_1)=(1,0)$ and $(b'_0,b'_1)=(3,12)$. The polynomial has coefficients $(1,1)$ about $c$ and $(-1/4,1)$ about $y$. Thus $B=147$, $E=3235/3$ and the comparison gives $1/8<12943/12$.
* $f=t^2-5$, $T=1/2$, $a=3/4$, $r=1/8$, $J=2$, $k=1$, $L=U=2$, $V=3$. The cutoff is $16$. At $n=4$ the check requires $u_4=168/125$, $b_4=243/5000$, $e_4=12097/15625-84i/125$ and $\eta_4=243/10000+(84/125)^3/6$. Here $B=151875/8$.

To challenge the strict comparator on both sides and at equality, use synthetic data $p_0=1+i$, $p_1=x+4i$, $r=1/2$, $k=1$ and $E=1$. The left side is $x/2$ for $x=5,6,7$, and the right side is $3$. Only $x=7$ passes. These are supplied coefficients for a unit test. There is no claim that they come from a field record.

## ER-ZT06. Mathematical scope of the comparisons

The passage from exact arithmetic on a record to information about zeros is proved in `ze:exact`. In particular the logarithmic tail bound uses $(\log n)^j/j!\le 4^j n^{1/4}$, the additional factor $n^{-1/4}\le 1/L$ on $n>L^4$, and $\zeta_K(3/2)\le3^d$ from `an:abs` in [analysis.tex](../modules/analysis.tex). The series for $H=(s-1)\zeta_K$ has its own Cauchy bound from `an:disk` on the disk of radius $9/4$ about $c$. On radius $2$ the terms above degree $J$ consequently cost at most $9B(8/9)^{J+1}$. Inserting a degree $J+1$ term from the truncated zeta polynomial would change this argument.

A strict win gives boundary domination, since the leading modulus is at least its coordinate maximum and the other moduli are at most their coordinate sums. Conversely the strict margin $\gamma$ at a suitable nearby rational center persists at a multiple zero of order $k$, by the vanishing of lower coefficients at the zero and the uniform geometric tail bound around it. The choice order $J,L,U,V$ fixes the finite list of terms before approximating each term. On the doubled test disk Cauchy's estimate bounds the weighted sum of the coordinate errors after translation by $2\sqrt2 E$, including the true terms beyond $J$. With the extra $E$ in the comparison the total cost is below $\gamma$ for $E<\gamma/5$. This limiting argument and the exclusion of every successful record are separate from the following numerical checks. A failed comparison at the displayed precision gives no zero-free region.

## ER-ZT07. Output

The code digest below is SHA-256 of the ASCII lowercase hexadecimal expansion of the integer code, with no prefix, leading zeros or newline. Each line beginning with `p` after the counts gives an index and the real and imaginary coordinates. The comparison lines give the left side, right side and strict outcome.

```text
invalid records rejected 24
rational test 1/8 12943/12 False
quadratic code bits 3447
quadratic code hex digest 55c4a99e2adc6c9f0b58a760017720fd0403d40430d6b01cbc18ff7604488424
quadratic order discriminant and field discriminant 20 5
dual and integral coset counts 20 2
ideal counts 1 0 0 1 1 0 0 0 1 0 2 0 0 0 0 1
p 0 13515963372796220604729240623421031/107899633928016550908636480000000000 124331504438169257057800188558747031/215799267856033101817272960000000000
p 1 51638301335157084825087508098317369/67437271205010344317897800000000000 -28621926615359700372822291934758631/134874542410020688635795600000000000
p 2 6803374382478122975765487747544231/168593178012525860794744500000000000 27940636719897565984979090178370231/337186356025051721589489000000000000
B 151875/8
E 140953654876027264446910347918945616070841971131080023/1169013812734636296419947092340104000000000000000
quadratic test 51638301335157084825087508098317369/539498169640082754543182400000000000 35238619270719565949023485211834144260463273128403787/292253453183659074104986773085026000000000000000 False
finite example checks passed
```

See also the [comparison to the earlier candidate](seed-primes.md) for a separate implementation and an additional set of inputs.
