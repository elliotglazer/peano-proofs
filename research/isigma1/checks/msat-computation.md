# The least common multiple of ideals and the integer test for ERH

The [reference evaluator](../erh_lc.py) takes a dense polynomial and a positive cutoff. Its main output is an **exact ideal norm**. For example, the cubic $X^3-X^2-2X-8$ gives $P_K(2)=8$. Counting distinct linear factors of this polynomial modulo two gives the incorrect answer $4$. This example separates the computation in the ring of integers from the easier one in the power basis.

The mathematical references within the working paper on ERH with $\Sigma_1$ induction are *An integer inequality for a least common multiple* and *Computing the integer test*. This note describes the reduction, the implementation and the scope of four reproducible tests. The equivalence of the numerical predicates is independent of the paper's proposed tensor argument excluding a bad record. The computations below check finite instances. They leave the universal assertion and the verification of that argument to the paper.

## The two finite implications

Let $f\in\mathbb Z[X]$ be monic and irreducible of degree $d\ge1$. Write $K=\mathbb Q[X]/(f)$, $\theta=X\bmod f$, $A=\mathbb Z[\theta]$, $S=\mathcal O_K$, $D=|\operatorname{disc} K|$ and $b_f=|\operatorname{disc} f|$. For the absolute ideal norm $N$, put

$$
 P_K(n)=N\left(\bigcap_{0\ne\mathfrak a\subseteq S,\ N\mathfrak a\le n}\mathfrak a\right)
       =\prod_{(N\mathfrak p)^j\le n,\ j\ge1}N\mathfrak p .
$$

The intersection takes the maximum valuation at each prime ideal. Every allowed exponent $j$ is attained by $\mathfrak p^j$ itself. For $K=\mathbb Q$ this gives $\operatorname{lcm}(1,\ldots,n)$.

Fix one integer $D'\ge D$ for the field presentation. Define

$$
 L(t)=1+\lceil\log_2(t+1)\rceil,\qquad
 B'_m=L(D')+(d+1)L(m),\qquad
 W'_n=2^{28}\lceil\sqrt n\rceil L(n) B'_n .
$$

The predicate $\operatorname{LC}_{D'}(f,n)$ consists of the two inequalities

$$
 (n+1)^{n^2}\le 2^{W'_n}n^{n^2}P_K(n),\qquad
 n^{n^2}P_K(n)\le 2^{W'_n}(n+1)^{n^2}.
$$

The paper's $\operatorname{Grid}(f,M)$ applies a rational lower-bound test to $(s-1)\zeta_K(s)$ on a mesh covering $1/M\le\Re s\le1$, $|\Re s-1/2|\ge1/M$, $|\Im s|\le M$. Its parameters still use **the field discriminant** $D$. The paper gives the following implications over primitive recursive arithmetic, uniformly in all the numerical inputs.

$$
 \operatorname{Grid}(f,\lceil\sqrt n\rceil+7)
 \Longrightarrow\operatorname{LC}_{D'}(f,n)
 \qquad(n\ge1).
$$

$$
 \bigwedge_{1\le n\le 2^{1024 M B'_M}}\operatorname{LC}_{D'}(f,n)
 \Longrightarrow\operatorname{Grid}(f,M)
 \qquad(M\ge5).
$$

Here is where the change of discriminant enters. Write $\psi(x)=\log P_K(\lfloor x\rfloor)$. The forward contour estimate uses a kernel integrating $x^s/s$ over $[n,n+1]$. The integral of the step function over this interval gives exactly $\psi(n)$, including the jump at $n$. The bound in the paper is $|\psi(n)-n|\le 2^{25}\sqrt n L(n)(L(D)+(d+1)L(n))$. Use $n-1/2\le n^2\log(1+1/n)\le n$ and increase the window to $W'_n$.

For the reverse direction, monotonicity alone would leave a gap. Put $Y=2^{1024 M B'_M}$ and $A'=L(D')+d+1$. The enlarged windows imply

$$
 |E(x)|\le 2^{34} A'\sqrt{x}(1+\log x)^2,\qquad
 E(x)=\psi(x)-x,\qquad 1\le x\le Y .
$$

For $H_K(s)=(s-1)\zeta_K(s)$, partial summation gives, initially in $\Re s>1$,

$$
 \frac{H'_K}{H_K}(s)+1+s\int_1^Y E(x)x^{-s-1}\,dx
 =-s\int_Y^\infty E(x)x^{-s-1}\,dx .
$$

The left side continues meromorphically. About $z=2+it$, $|t|\le M+2$, the local logarithmic bound for $H_K/H_K(z)$ on the disk of radius $9/4$ is at most $3B'_M/2$ since $D\le D'$. Set $\eta=1/(2M)$, $Q=32B'_M$, $b=4Q/\eta$. Then $Y=2^{4b}$. The paper cancels the poles on the disk of radius $3/2-\eta/8$ with a product of disk factors. The estimates on the outer and inner circles give at most $e^{-Q}$ for the canceled function on the disk of radius $3/2-3\eta/4$. A putative zero at distance at most $3/2-\eta$ admits a surrounding circle of radius at most $3/16$ on which the factors have product of modulus at least $e^{-Q}$. The normalized integral of the uncanceled expression would have modulus at most $3/16$ and count at least one zero. This excludes precisely the zero supplied by failure of the original grid. The larger $B'_M$ pays for both the local zero count and the length of the initial segment.

Each implication has a primitive recursive matrix including its bounded conjunction. The paper uses the conservation argument for $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ to transfer these implications to $\mathsf{PRA}$. Together with the grid and disk-record reductions, this identifies universal LC with absence of an accepted record. The polynomial time assertion concerns **one dense input and unary $n$**. The reverse implication requires a segment exponential in $M B'_M$.

## Computing the norm without factoring the discriminant

The program chooses $D'=b_f=D[S:A]^2$. The determinant of multiplication by $f'(\theta)$ in the power basis gives $b_f$ in absolute value. To compute $P_K(n)$ one processes only the rational primes $p\le n$. The integer $b_f$ remains fixed for the window. A separate variable tracks the current order discriminant.

### Removing a prime from the index

Start with $B=A$. For a rational prime $p$, form $J=\sqrt{pB}$ and $B_1=(J:J)$, the ring of elements of $K$ carrying $J$ into itself. The integral characteristic polynomial on $J$ places $B_1$ inside $S$, while $p\in J$ implies $pB_1\subseteq B$. Multiplication by $p$ identifies $B_1/B$ with

$$
 \ker\left(B/pB\longrightarrow\operatorname{End}_{\mathbb F_p}(J/pJ)\right).
$$

Indeed $vJ\subseteq pJ$ is equivalent to $v/p\in B_1$. One must express the action **in a basis of $J$ before reducing modulo $p$**. Reduction in $B$ alone loses divisibility information.

The kernel is nonzero precisely when $p\mid[S:B]$. For the difficult direction take the nonzero space $(S/B)[p]$. A basis of $J/pB$ acts by commuting nilpotents. Applying each operator up to its last nonzero iterate on the current vector gives a nonzero common annihilated class $x+B$. For every $y\in J$ one has $xy\in B$. Multiply the integral monic equation of $x$ by $y^d$ to get $(xy)^d\in yB\subseteq J$. Radicality gives $xy\in J$, hence $x\in B_1\setminus B$.

On $B/pB$ let $F(v)=v^p$. The kernels of its iterates stabilize by dimension $d$, so $J/pB=\ker F^d$. Lift a basis in echelon form with an identity block and append $p$ times the complementary coordinate vectors to obtain a basis of $J$. Repeat this procedure for the displayed action kernel, then divide the new basis by $p$. If the second kernel has dimension $r$, this multiplies the lattice index over $B$ by $p^r$ and divides the order discriminant by $p^{2r}$. A strict step can occur at most $\frac12\log_2 b_f$ times in total. One may stop immediately at $p$ if $p^2$ fails to divide the current discriminant. At termination $B/pB\simeq S/pS$ since $[S:B]$ is prime to $p$. Processing subsequent primes preserves this conclusion.

### Reading the exponents

Let $c_h$ count prime ideals over $p$ of residue degree $h$. The reduced quotient of $S/pS$ is the product of their residue fields. On the nilradical $F^t-1$ is invertible for $t\ge1$, so each fixed vector downstairs lifts uniquely. Therefore

$$
 \dim\ker(F^t-1)=\sum_{h=1}^d c_h\gcd(t,h)
   =\sum_{j\mid t}\varphi(j)\sum_{j\mid h,\ h\le d}c_h .
$$

Ascending through $t=1,\ldots,d$ gives the inner sums. Descending through $j=d,\ldots,1$ recovers the $c_j$. For $a_p=\max\{a:p^a\le n\}$ the exponent of $p$ in the answer is $\sum_h hc_h\lfloor a_p/h\rfloor$. Each prime ideal contributes once per power reaching the cutoff. Multiplying by its ramification index would overcount. In particular $P_K(n)$ divides $\operatorname{lcm}(1,\ldots,n)^d$.

The trace pairing gives $S\subseteq b_f^{-1}A$. Entries of a basis of $b_fB$ start bounded by $b_f$ and grow by at most a factor $d$ per enlargement. The entries for $b_fJ$ require one more factor at most $dp$. This bounds the bit lengths of all coordinates and minors polynomially in the dense input length and $L(n)$. Trial division through $n$, finite field elimination, exact rational basis changes and the final integer comparisons thus cost polynomial time in the dense input length and $n$. The paper also describes a single pass through all cutoffs up to $N$, multiplying by $p^{\sum_{h\mid j}hc_h}$ at $p^j$. The reference program evaluates a single cutoff.

## Deciding admissibility on arbitrary strings

For a monic polynomial of positive degree, a vanishing discriminant excludes irreducibility. Otherwise a prime $p\le16 L(b_f)^2$ avoiding $b_f$ exists. In fact, put $l=L(b_f)$ and $k=8l^2$. If all primes through $2k$ divided $b_f$ there would be at most $l$ such primes. Each contributes at most $2k$ to the central binomial coefficient by the factorial valuations. This gives $2^k\le\binom{2k}{k}\le(2k)^l<2^k$.

On this square-free reduction obtain **one** irreducible factor $g$ by splitting with Frobenius-fixed elements, as in [Berlekamp, pp. 1854–1856](https://doi.org/10.1002/j.1538-7305.1967.tb03174.x). Put $r=\deg g$, $H=\max(2,\max_i|f_i|)$ and $T=2^d d(H+2)^d$. Lift $g$ and its complementary factor one digit at a time to the least power $P$ of $p$ exceeding $(dT(H+1)^{d-1})^d$. Coprimality makes the linear system for each correction invertible. Call the monic lifted factor $G$.

Use the lattice of coefficient vectors of degree less than $d$ divisible by $G$ modulo $P$, with basis $PX^i$ for $0\le i<r$ and $GX^j$ for $0\le j<d-r$. The length argument uses the method of [Lenstra, Lenstra and Lovász, §§1–2](https://doi.org/10.1007/BF01457454).

* If $f$ is reducible, put the modular factor $g$ in one proper integral factor. The complementary integral factor is a unit modulo $(P,G)$ by lifting its inverse with a finite geometric sum. Thus the first factor lies in the lattice and has length at most $\sqrt d(H+2)^d$ by the root bound.
* A nonzero lattice vector $v$ of length at most $T$ makes the determinant of multiplication by $v$ modulo $f$ divisible by $P$. Indeed the constant coefficient of the remainder modulo $G$ annihilates the image modulo $P$ and takes value one on $1$. Evaluation at the roots bounds the determinant in absolute value by $(dT(H+1)^{d-1})^d<P$. It vanishes, giving a proper common factor with $f$.

For the size-reduced basis, each swap in the paper's reduction decreases the product of the leading Gram determinants by a factor strictly below $3/4$. This positive integer starts at most $U=(dP^2)^{d(d+1)/2}$. After fewer than $3L(U)$ swaps the first vector has length at most $2^{(d-1)/2}$ times the shortest nonzero length. The two implications above now decide reducibility at the threshold $T$. Each squared orthogonal length is between $1/U$ and $U$. A reduced row has length at most $(d+1)U$, and one subtraction can increase a row length by a factor at most $1+2(d+1)U^2$. Each pass makes fewer than $d$ such subtractions per row before the reduced length bound is recovered. Thus the bit lengths, including those of the Gram minors, are polynomial. These explicit finite bounds also permit induction on numerical traces for variable $d$.

## Running the reference evaluator

Run the following from the directory containing [erh_lc.py](../erh_lc.py) with Python 3.10 or later and the standard library. Keep assertions enabled for the diagnostics. Coefficients appear in ascending degree.

```sh
python -B erh_lc.py --coeffs -8 -2 -1 1 --n 2 --details
python -B erh_lc.py --coeffs -5 0 1 --n 2
python -B erh_lc.py --coeffs 0 1 --n 10
python -B erh_lc.py --coeffs -1 0 1 --n 2
python -B erh_lc.py --encode --coeffs 0 1 --n 1
python -B erh_lc.py --bits 10010001011
```

The first run reports `disc_abs=2012`, `norm=8`, `window=38654705664`, `degrees=[1,1,1]` and `order_index_powers=[1]` at two. Both inequalities pass. The next two norms are $1$ and $2520$. The fourth polynomial is reducible. Its JSON has `valid_input=false`, `lc=null` and `predicate=true`. This last convention makes the universal quantifier over all strings equivalent to the assertion restricted to valid data. Exit codes are 0 for a true predicate, 1 for false and 2 for command-line misuse. Integers above 2000 bits use quoted hexadecimal in JSON. The Python function `evaluate(coefficients, n, details=True)` returns integers directly.

The last two commands encode and evaluate $(X,1)$. A word starts with $1^d0$. Each coefficient has one sign bit, then $1^k0$, then the shortest $k$-digit binary magnitude. A negative sign is one. Zero has positive sign and one digit. Exactly $d+1$ coefficients are followed by $1^n$, with $n\ge1$. The decimal `--n` is a convenience for running a test. The complexity bound uses the length of the unary suffix.

For exact comparison the binomial theorem gives $2^n\le((n+1)/n)^{n^2}<2^{2n}$. These bounds and the bit length of the norm often decide both inequalities. Otherwise the program computes the two unshifted integers. For positive $a,b$ and $w\ge0$, $a\le b2^w$ holds exactly when $\lfloor(a-1)/2^w\rfloor<b$. This avoids storing the large power $2^{W'_n}$. The evaluator favors transparent exact arithmetic for modest examples. The bit bounds above concern the mathematical algorithm and are independent of timings.

## Reproducing the diagnostics

```sh
python -B checks/msat-orders.py
python -B checks/msat-irreducible.py
python -B checks/msat-demo.py
python -B checks/msat-extra.py
```

**Orders and ramification.** [msat-orders.py](msat-orders.py) passes eight order calculations, six tables of norms through $31$ and two deliberately unsaturated controls. The rational field gives the ordinary least common multiple. For $\mathbb Q(\sqrt5)$ the generator $360\sqrt5$ forces four, two and one strict enlargements at $2,3,5$ respectively. At two the residue degree is two even though $X^2-5$ has a repeated linear factor modulo two.

For the cubic in the opening example let $t$ denote the root and put $w=(t^2-t)/2$. Then $tw=t+4$ and $w^2=w+2t-2$. The basis $1,t,w$ has square-free discriminant $-503$. Modulo two the pairs of values $(t,w)$ are $(0,0),(0,1),(1,1)$, giving $\mathbb F_2^3$. A single element cannot generate this algebra, since its three coordinates must include a repetition. The original polynomial reduces to $X^2(X+1)$, with just two distinct linear factors. The test also uses generators $12t$ and $503t$ of index $2k^3$ for the scale $k$. The latter forces a correction at a ramified prime.

For $\theta=\sqrt2+\sqrt{-3}$ the polynomial is $X^4+2X^2+25$. The order generated by $\sqrt2$ and $(1+\sqrt{-3})/2$ has discriminant $576$. At two the first quadratic order to use is $\mathbb Z[(1+\sqrt{-3})/2]$, with residue field of size four. At three use $\mathbb Z[\sqrt2]$, with residue field of size nine. In each case localize the first order at $p$, and write the second generator as $u$ with $u^2=\pm p$. If $a+bu$ is integral with $a,b$ in the first quadratic field, then its relative norm $a^2-u^2 b^2$ is integral. The valuations of the two terms of the norm have opposite parity when nonzero, so $a,b$ are integral in the first localized order. This proves maximality at both primes, hence everywhere by the discriminant. The residue fields at two and three have orders $4$ and $9$ respectively, each with ramification index two. At five both quadratic subfields generated by the indicated square roots are inert, giving two degree-two primes. Both prime orders $(2,3,5)$ and $(5,3,2)$ give $P_K(25)=16\cdot9\cdot25^2$. Reading the original power basis modulo two gives a spurious degree-one prime.

**Irreducibility.** [msat-irreducible.py](msat-irreducible.py) checks 127 monic polynomials of degrees one through four, with 59 irreducible. It uses a direct permutation expansion of small determinants and checks the potential at every pass. The largest observed number of swaps is 127. The selected primes are $2,3,5,7$. The independent decision enumerates integer roots and, in degree four, all possible pairs of monic quadratic factors using the root bound. The direct determinant expansion belongs only to the small diagnostic.

**Interface and inequalities.** [msat-demo.py](msat-demo.py) passes eight groups of tests. They include noncanonical words, negative zero, a missing cutoff, nonmonic and reducible inputs, large integer output, and $X^8+1$, which is irreducible over $\mathbb Q$ but has no irreducible reduction at an odd prime. It compares both inequality decisions with direct integer shifts on $8\cdot100\cdot13=10400$ triples of $n$, candidate norm and artificial window. At $(2,1,0)$ the lower inequality fails. At $(2,10,0)$ the upper inequality fails. These synthetic inputs exercise both rejection paths without making a claim about the prescribed LC windows.

**Exhaustive small comparisons.** [msat-extra.py](msat-extra.py) checks every monic polynomial of degrees one through four with all lower coefficients in $\{-2,-1,0,1,2\}$. Among $5+25+125+625=780$ polynomials, 446 are irreducible. Distinct presentations can give the same field. The diagnostic checks the norm for each admissible presentation at $n=2$ and $5$ by a separate calculation.

1. For each $p=2,3,5$ start again at the power basis lattice $L$. Enumerate the lines of $(p^{-1}L)/L$, normalizing the first nonzero coordinate to one. Test a representative $x$ for integrality by the characteristic polynomial of multiplication by $x$, computed by sums of principal minors. Replace the corresponding basis vector by $x$ on success. Each step has index $p$. Intermediate lattices need only consist of integral elements. At termination $[S:L]$ is prime to $p$, since otherwise an integral representative would occur. Thus $L/A$ is the full $p$-primary subgroup of $S/A$. Its inverse image is a ring since denominators that are powers of $p$ remain so under multiplication.
2. Count unital maps of this ring into $\mathbb F_2,\mathbb F_4,\mathbb F_3,\mathbb F_5$ at the respective characteristics. For an unchanged power basis this is a root count. Otherwise enumerate nonzero linear maps on the basis and impose every multiplication relation. Nonzero multiplicative maps to a field preserve the identity. With $r_q$ the counts, $r_2=c_1$ and $r_4=c_1+2c_2$ at two. Consequently $P_K(2)=2^{r_2}$ and $P_K(5)=2^{r_2+r_4}3^{r_3}5^{r_5}$.

Fifteen pairs $(f,p)$ require enlargement. Deliberately using the original order gives **13 wrong norms at $2$ and zero wrong norms at $5$**. In the affected examples the error in $r_2$ cancels the error in $r_4$. A test at the larger endpoint alone misses all thirteen discrepancies.

Finally, the script generates canonical words forward from coefficient lengths, using the total length $3(d+1)+2\sum_i k_i+n$. It compares that list with decoding every bit string of lengths zero through eighteen, including the empty word. Of $524287$ words, $981$ have canonical syntax and $143$ are admissible. The remaining words satisfy the universal predicate vacuously. These exhaustive counts cover just the stated finite ranges.
