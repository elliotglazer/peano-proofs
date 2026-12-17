# Field, numerical zero test and prime excess in the two arguments

## ER-SP01. Extent and versions

This review compares the earlier [Peano candidate](../../erh.tex) at `8fdd3e5d9adbea452387506a7c9816a95e186a12`, especially [ER-01, ER-04 through ER-08 and ER-F01](../../CHECKS.md), with the continuation's [numerical statement](../modules/statement.tex), [zero test](../modules/zero.tex) and [prime excess argument](../modules/primes.tex). It also checks the prime and digit interfaces to the comparisons. The length and concentration bounds, existence of a strict surplus, and the order of the choices were checked on paper. The program runs below concern finite inputs only. This review makes no judgment on the full tensor argument or the project as a whole.

All digests in this record are SHA-256. The principal files in the earlier candidate are

Item | Digest
--- | ---
[Manuscript](../../erh.tex) | `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd`
[Inventory](../../CHECKS.md) | `f3ba47d65f0f3b024d91e4c1969f3baa2f65021124982dfcc7b55b53d037c744`
[Computation instructions](../../COMPUTATIONS.md) | `a4ccbfde5b739c1c34fe282814246e7f0947a4da4334162034e1d1b1147d86af`
[Zero test](../../zero_test.py) | `24b7484d0c93d473a5f0efbdbed42fc31aef43c3133766b44dd081d4d8b6def7`
[Reciprocity notes](../../notes/reciprocity.md) | `2d94f838d3c3b077f727ae964dc99c06089fa72bf20cc65cd097f44ab89b8083`
[Analytic notes](../../notes/analytic.md) | `49fc374c925c60927c1079d183eb423369e4f22e4e26c85798f2a9b2f54eb4e9`
[Excess notes](../../notes/excess.md) | `1603a1479183544f3210c28501af947a0d84ff05e9432ee10b61b8bc822d9bd3`

The earlier [reciprocity](../../notes/reciprocity.tex), [analytic](../../notes/analytic.tex) and [prime](../../notes/excess.tex) working sections occur intact in the assembled candidate, apart from edge whitespace. Relative to the [working field section](../../notes/fields.tex), the assembly adds the effective algebraic comparison paragraph at lines 579–587 of the assembly and corrects reference types. The numerical test formulas agree. Line references below are to the assembled candidate unless a continuation file is specified.

For the continuation, the versions of the statement, foundations, fields, analysis, zero test and program are those listed in [ER-ZT01](zero-tests.md). Additional versions read for this comparison are

Item | Digest
--- | ---
[Reciprocity](../modules/reciprocity.tex) | `f61eb78942e1b0ea3a1b235a486e65df8573c85e48528bbbb75b02dbaefaf11d`
[Primes](../drafts/primes/02-primes.tex) | `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b`
[Admissibility](../drafts/admissible/admissible-01.tex) | `6d7697faeed12914ed52c6ca9ffc75dd46c8d167d4092de334662ee6d44d08da`
[Upper estimate](../drafts/upper/upper-v3.tex) | `1b5e6cef5afad222f55e29de24e36415c414695e435adb433754e9ad8ec6363f`
[Digit assembly](../drafts/assembly/assembly-01.tex) | `f0d552b01e92b5428904d08065edc590d990491b21886ba4e27f899b0ae10016`
[Reflection](../drafts/reflection/6fec8e6a.tex) | `6fec8e6a12c227cbbea562572537489df3a642b3a6956414d5e0a8ceee73f24c`
[High digits](../drafts/digits/digits-01.tex) | `c70230368b9d4b178a45053b133c9cbdc24283e94a8a0e48b4fc95e081fe6b4c`

The continuation's [original argument and source applications](primes.md) and [field and reciprocity checks](primes-reciprocity.md) support the detailed references to those modules. The earlier candidate's computations and unverified assertions do not serve as additional premises.

## ER-SP02. Arithmetic tests and the input language

The earlier manuscript, lines 109–124 and 713–759, describes ordinary list coding. Its [reference implementation](../../zero_test.py) reads a JSON object with the nine named entries. It assumes valid JSON with unique keys as stated in [ER-C1](../../COMPUTATIONS.md). The new [example checker](check_zero.py) takes a natural number in the specific pairing and residue syntax of `st:bad`. A comparison of underlying records requires translating representations. The former program checks $0<r<\min(a,1-a,|a-1/2|)$, which already implies $0<a<1$. The latter also checks this consequence directly. Both require monic irreducibility of positive degree, $J\ge k\ge1$, and positive $L,U,V$. Numerator and denominator reductions have no effect on their mathematical values. [ER-ZT02](zero-tests.md) gives the exact syntax and malformed controls.

The field computations test the same mathematical conditions in several ways.

* The first program bounds monic factor coefficients by the root and binomial bounds, then checks division. The new one interpolates from divisors of nonzero values. For each degree $d$ a reducible monic polynomial has an integral monic factor of degree at most $\lfloor d/2\rfloor$, by the content argument at lines 714–718 or `fi:codes`. Both enumerations include it.
* Both compute all integers between the input order and the trace dual, as at lines 606–648. The former tests the characteristic polynomial by the Newton recursion from traces of powers. The latter interpolates the determinants of $tI-M_x$ at $d+1$ integers. These agree because for $F(z)=\prod_i(1-z\sigma_i(x))$ one has $F'(z)=-F(z)\sum_{i\ge1}\operatorname{Tr}(x^i)z^{i-1}$ as formal series, by differentiating the product. Truncation to $d$ terms gives the coefficient recursion. Transposition from using row vectors makes no difference to the characteristic polynomial.
* The former reduces a spanning lattice by unimodular Euclidean operations and tests multiplication on the rows of each triangular index lattice. The latter takes least positive pivots directly from the finite cosets. It enumerates triangular lattices too, lists their finite subgroup images modulo $n$, and tests every element for stability. For the smallest inputs it also enumerates subsets independently. Testing only triangular generators is sufficient by additivity. Both procedures recover the subgroup criterion of lines 702–706. In particular $t^2-5$ has power-order discriminant $20$ but field discriminant $5$. The two orders already differ at index two. See [ER-ZT03–04](zero-tests.md).
* Lines 731–756 use $d_j$ for the error called $b'_j$ in `st:bad`. The old implementation skips $a_n=0$, where both weighted contributions vanish. The remaining steps agree term by term, including $w_{-1}=0$, truncation through $J$ after multiplication by $s-1$, and shift $y-c=a-2$. The exponent of $r$ is $k$ on the maximum coordinate and $j$ on the sum norm for the other terms. Equality gives rejection.

## ER-SP03. Convergence and strictness of the numerical criterion

For both versions the exact logical bridge is in the paper, at lines 761–825 and `ze:exact` with `an:abs` and `an:disk`. The estimates use $H=(s-1)\zeta_K$ after canceling the pole. The disk of radius $9/4$ about $2+iT$ has left edge $-1/4$ and lies in the proven half-plane. Cauchy's estimate therefore bounds the full Taylor tail at radius two by $9B(8/9)^{J+1}$. Bounding the tail by the Dirichlet series far to the left of absolute convergence would be invalid. Only the individual coefficients at the center are computed from that series. The discarded terms from $n>L^4$ cost $4^j3^d/L$. The finite terms use the unit modulus of the exact phase during the change of logarithmic power and a real-parameter exponential remainder in the subsequent phase change. Thus $|H-P|\le E$ on the small disk of radius two.

A zero of multiplicity $k$ leads to domination of its $k$th Taylor monomial for a sufficiently small radius, by the $O(r^{k+1})$ tail. Choose a rational radius with ample room to the strip boundaries and critical line, then a nearby rational center preserving the strict coefficient margin $\gamma>0$ and the doubled-disk containment. Uniform Cauchy majorants on a common circle justify passage to a nearby center for the whole weighted sum, including lower terms which need no longer vanish. Choose $J\ge k$ first, then $L$, then $U$, then $V$. This is a finite logarithm list once $L$ is fixed. Each $x_n$ is strictly below one and the exponential tail tends to zero by its factorial denominator. Finite maxima of thresholds are number choices. The true coefficients about the new center differ from the computed ones in total weighted coordinate sum by at most $2\sqrt2 E$, including terms past $J$. The extra $E$ on the right of the test is absorbed for $E<\gamma/5$. Conversely strict domination on the boundary gives the same zero count as the chosen monomial. This addresses the multiple-zero concern ER-F01. No finite test for equality of an analytic value to zero is invoked.

## ER-SP04. Cross-comparison on finite records

I reran both self-test suites and the comparison below with Python 3.9.6, standard library only, without any change to the earlier test. From the continuation directory use

```sh
python3 -B -E -X utf8 ../zero_test.py --self-test
python3 -B -E -X utf8 checks/check_zero.py
```

All nine earlier checks passed. They cover rational, Gaussian and real quadratic integer rings, reducible and malformed inputs, translation at a double zero, the strict synthetic boundary, one-term arithmetic and a full Gaussian record. The newer suite and exact rational output are in [ER-ZT07](zero-tests.md). The earlier Gaussian example below uses the input of ER-C1. The comparison checks all degree-one through degree-three monic polynomials with lower coefficients from $-2$ through $2$, then checks selected number fields and all translated coefficients and total error on seven full records. Separate tests check a synthetic comparator below, at and above its threshold. The cubic field test uses ideal indices up to five, all other selected fields up to sixteen. The script checks both file hashes before loading.

```sh
python3 -B -E -X utf8 - ../zero_test.py checks/check_zero.py <<'PY'
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path
from sys import argv
from types import SimpleNamespace

def load(path, digest):
    if sha256(Path(path).read_bytes()).hexdigest() != digest:
        raise ValueError("unexpected program digest")
    return SimpleNamespace(**run_path(path))

old = load(argv[1], "24b7484d0c93d473a5f0efbdbed42fc31aef43c3133766b44dd081d4d8b6def7")
new = load(argv[2], "efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1")
count = 0
for d in range(1, 4):
    for low in product(range(-2, 3), repeat=d):
        f = low + (1,)
        new.check(old.irreducible(list(f)) == new.irreducible(f), "irreducibility")
        count += 1
print("monic polynomial comparisons", count)

q = new.QUADRATIC
gauss = new.Record((1, 0, 1), Q(1, 3), Q(1, 4), Q(1, 10), 3, 1, 2, 4, 5)
records = [new.RATIONAL, q, q._replace(f=(-1, -1, 1)),
           q._replace(T=-q.T), gauss, gauss._replace(T=-gauss.T, k=3),
           gauss._replace(f=(-1, -1, 0, 1), T=Q(-2), L=1)]
for r in records:
    t = new.calculation(new.decode(new.encode(r)))
    f = old.Field(list(r.f))
    new.check(f.D == t.ring.D, "discriminant")
    h = 5 if len(r.f) == 4 else 16
    new.check([f.count(i) for i in range(1, h+1)] ==
              [len(new.ideals(i, t.ring.times_basis)) for i in range(1, h+1)],
              "ideal counts")
    p, e = old.approximation(f, r.T, r.a, r.J, r.L, r.U, r.V)
    new.check((tuple(p), e) == (t.p, t.E), "translated coefficients and total error")
    data = r._asdict()
    data["f"] = list(data["f"])
    for name in ("T", "a", "r"):
        u = data[name]
        data[name] = [u.numerator, u.denominator]
    new.check(old.bad(data) == new.bad(new.encode(r)) == False, "comparison")
print("full record comparisons", len(records))
for x in (5, 6, 7):
    p = [(1, 1), (x, 4)]
    lhs, rhs = new.sides(p, Q(1, 2), 1, Q(1))
    new.check(old.monomial_dominates(p, Q(1, 2), 1, Q(1)) ==
              new.strict(lhs, rhs) == (x == 7), "synthetic margin")
print("synthetic below, equal, above passed")
PY
```

Observed output

```text
monic polynomial comparisons 155
full record comparisons 7
synthetic below, equal, above passed
```

All seven actual records returned false. This exercise compares algorithms and catches possible representation and normalization errors. It supplies no zero-free assertion for any field.

## ER-SP05. Fields and cyclic reciprocity

Lines 519–711 give common algebraic root names, embeddings and fixed fields. The effective paragraph at 579–587 isolates distinct roots of product polynomials to compare two algebraic names. In the continuation, `fi:codes` uses an arithmetic table of algebraic numbers, product decompositions after extension of scalars, and rational equation tests. Both give the normal closure and all fixed fields as number data. For the numerical predicate the trace-dual cosets require no analytic approximation. For analytic use the absolute norm of a prime equals the residue field size in either treatment.

The original checks [ER-R-C1 through C9](../../notes/reciprocity.md) distinguish the field, local and norm calculations from the final identification at individual primes. I checked these interfaces in the assembled text, lines 838–1731. The continuation has related arguments with different steps at the local index and the identification.

1. The earlier determinant and box calculation uses $2^{-r_2}\sqrt D$ in unscaled archimedean coordinates. The logarithms have real and complex weights $1,2$. Independent units come from repeated principal ideals on a finite list, before any principality test. This controls the associate bound uniformly over $q$ and all powers. In both proofs the finite sign and residue maps restrict the torsion kernel as well as the free part. The cyclic unit quotient uses the weighted $S$-unit hyperplane, principalization of outside divisors in both fields and the cyclic norm-one equation. The ratio of indices is $\prod_{v\in S}|D_w|/[L:K]$ for the norm index on $S$-units when $S$ includes archimedean places and the indicated finite supports.
2. At a wild prime the earlier construction takes $F=L^{D_w}$ and a small normal basis lattice $I$ in the localization at $w$. For $V_j=1+\pi^jI$ each additive quotient is a regular module of $D_w$. A zero coordinate sum is a successive difference even in the residue characteristic. Correct the multiplicative ratio through $\operatorname{ord}_u(|D_w|)$ such layers before averaging, where $u=w|_F$. The division in the average then leaves an error in $I$. Distinct uniformizer powers yield at least $e$ norm obstruction classes in the unit quotient. Valuations add the factor $f$. At $u/v$ both indices are one, permitting approximation from $K$ to the required finite precision. This suffices for the lower bound at lines 1387–1413. The continuation instead computes the exact local index using compatible successive norm and difference solutions in `rc:local` and `rc:deep`. At depth $h$ only input modulo $\pi^{k+h+t+1}$ is needed there. Neither argument divides by the ramification degree in a residue field.
3. Both upper bounds on the norm quotient use the coefficient of divergence of completely split primes and the prime sum in the identity fiber of a given ray quotient. In the earlier text these are `errec-split` and `erana-one`. In the continuation they use `an:ray-density`. The required ray-function analysis uses the lattice and ray groups before any prime reciprocity assignment. Principal split rational primes follow by retaining degree-one unramified primes in the identity class of a Galois field. The prior candidate uses all real signs at modulus one. The continuation uses the ordinary class group, sufficient for principality. No estimate for the least suitable $q$ or assumed Chebotarev theorem is needed.
4. The equality of indices alone would not determine the Frobenius map. At lines 1456–1594 the earlier proof adjoins cyclotomic coordinates with conductor coprime to the modulus, using surjectivity of norm residues modulo the auxiliary conductor and lifting by the trace at its prime powers. For $M=L(\zeta_c)$ and $H\le G\times C_c$, the image of norms from $M^H$ in $A\times C_c$ has order $|H|$ by the two applications of the upper norm bound. Its projection is the cyclotomic projection of $H$ by Frobenius generation in the abelian extension $M/M^H$. If that projection is injective on $H$, the norm image is a graph. Transitivity identifies the values of the graphs after adjoining a coprime auxiliary factor. The joint graph for $(g,\tau,1),(h,1,\tau')$ is injective over its last two coordinates when both auxiliary orders are multiples of $|G|$. This gives the product rule. At the actual prime $v$ choose $\tau=Nv\bmod c$ of such order as in `errec-aux`. The prime splits in the fixed field of its joint Frobenius, so its norm class is the graph value.
5. In `rc:tests` the continuation first intersects tests of splitting in cyclic quotients, using equality up to bounded weight on a common ray group to identify the subgroups. It preserves the exact forward containment at every prime outside the support. The auxiliary order construction `rc:aux` with $a=N\mathfrak p$ gives the geometric sum $m=1+a^r+\cdots+a^{r(\ell-1)}$. The order of $a$ modulo $m$ is $r\ell$ because $m^2>a^{r\ell}$ and $m\mid a^{r\ell}-1$. The coordinate graphs respect intersections and powers, so for the cyclic group their common values define an isomorphism. A common refinement can avoid any specified unramified prime of the auxiliary extension. The exact containment `rc:forward` at that prime identifies the class. Thus there is a single modulus for the original extension and pointwise agreement outside it. [The separate field and reciprocity review](primes-reciprocity.md) records the checks on the local precision, torsion, signs and support hypotheses.

For the cyclic inputs to the prime calculation it suffices to omit one common finite list of rational primes below all these moduli and the ramified places. A character pulls back to a principal character exactly when it is trivial. The extra deletions multiply the analytic functions by $1-\lambda(N\mathfrak q)^{-w}$ with $|\lambda|=1$, nonzero for $\Re w>0$. The later contour stays in that open region.

## ER-SP06. Normal closure, powers, signs and weights

The comparison concerns lines 1615–1688, 2168–2261, 2504–2526 and `pr:placeweight`, `pr:cyclic`. In either normalization the Frobenius is arithmetic. The primes of the fixed field of $U$ are the cycles on $G/U$. For a cycle of length $l$ only powers $\nu$ divisible by $l$ contribute. The local term has character evaluated at the relative Frobenius raised to $\nu/l$ and factor $l\log p$. Thus the fixed-coset expression gives the negative logarithmic derivative with the correct sign. Cyclic orthogonality with $\overline{\chi(g)}$ counts conjugators to $g$, yielding $\mathbf1_C/|C|$ after division by $d$. Counting reductions over each place also gives exactly that weight, since $f_v$ conjugating elements correspond to each selected unramified place and $d/|C|$ conjugate to a specified $g$ when the class matches. With $g=h^{-1}$ this implies $h(z)^p=z$ in the residue field. The inverse matters if $h$ and $h^{-1}$ have different conjugacy classes.

At lines 2216–2231 the earlier proof first takes $G=\operatorname{Gal}(K/k)$ to pass from the given field $k$ to its normal closure $K$. Any pole of the class average $-(\zeta_k^S)'/\zeta_k^S$ in the open strip forces a cyclic factor to vanish. The product over all characters of that cyclic subgroup equals $\zeta_K^S$, with no pole of any factor there. For the prime formula the proof switches to the rational base. The continuation takes $G=\operatorname{Gal}(K/\mathbf Q)$ throughout. In `pr:invert` any $g\in U$ is allowed, including $1$ when $U$ is nontrivial. Consequently
$$
 \Theta_\rho(g)=-d\,\operatorname{res}_{w=\rho} D_{[g]}(w)
 =\sum_{\chi\in\widehat U}\overline{\chi(g)}
                 \operatorname{ord}_\rho L^S_{U,\chi}.
$$
The nonnegative orders sum to $m_K(\rho)$ by comparison at $g=1$ with the trivial subgroup. For an arbitrary subgroup $H$ the fixed-coset identity at its trivial character gives $m_{K^H}(\rho)=|H|^{-1}\sum_{x\in H}\Theta_\rho(x)$, hence $m_{K^H}(\rho)\le m_K(\rho)$. This covers nonnormal $k=K^H$ and ensures every cyclic denominator is nonzero on the later zero-free edges.

In either proof $r_{\{1\}}=-m_K/d$ and $|r_C|\le m_K/d$ at a strip zero, while the pole at $1$ contributes $+1/d$. At a real zero the weighted sum $\sum_C |C| r_C$ is zero by nonvanishing of $\zeta_{\mathbf Q}$ on the real open strip. Thus a positive class exists, as required for a real leading term. For a nonreal pair the identity-class coefficient is nonzero and the two residues are conjugate. All these choices can precede $q$.

## ER-SP07. Which analytic limits are needed?

At lines 2263–2435 the earlier proof uses a quadratic zero count from disk factors, and paths staying a distance $\gg (2+|\rho|)^{-4}$ from the zeros. The exclusions are summable on a vertical-line parameter in $[1/8,1/4]$ by dyadic grouping. The horizontal choices have excluded length $O(j^{-2})$. The logarithmic derivatives on these paths are $O((1+|v|)^6)$, from $O((1+|v|)^2)$ zeros and fourth-power inverse separation. With the transform convention $\widehat W(z)=\int W(x)e^{zx}dx$, the upward line $\Re w=2$ gives $\widehat W(w-1)e^{(w-1)t}D_C(w)$ and the weight $p^{-\nu}\log p$ at $W(\nu\log p-t)$. Ten integrations by parts for fixed compact $C^{10}$ tests give integrable tails and vanishing horizontal contributions. The omitted zeros to the left of the new line are subtracted in the error. For Gaussian tests of variance $cT$, the same line and omitted terms afford
$$
 \exp((-3\cdot0.99/4+0.005)T)\exp(-cTv^2/2),
$$
so the exponent $-0.72$ in the bound and $-2/3$ in `erexc-formula` both work. For fixed compact tests the zero sum vanishes as $t\to\infty$ by an absolutely summable majorant at $t=0$ and a finite remainder. A fixed test and the varying Gaussian need different error arguments.

The continuation separates the two uses.

* In `pr:ordinary` the positive prime-power measure initially has unit interval mass $O(1+y)$ for $y\ge0$. For a compact frequency test $J$ with fourth-power spatial decay, insert Abel damping, then send damping to zero at fixed center. The subtraction $D_C(1+z)-1/(d z)$ is continuous on every compact imaginary segment. The spatial tails are summably bounded by $O_t((1+y)^{-3})$ on unit intervals. Step approximation of the compact frequency integral proves decay as $t\to\infty$. Apply this first to normalized $(\sin x/x)^4$ to get a bound on unit masses uniform in the center. Then convolution of a fixed compact Lipschitz test with the scaled kernel costs $O(1/\lambda)$ uniformly, by its finite first moment on the main region and a summable bound $O_\phi(\lambda^{-3}(|x|-D)^{-4})$ beyond the dilated support margin. Fix each $\lambda$ before taking the translation limit. Upper and lower ramps and positivity cover every endpoint convention.
* In `pr:gaussian` only a single finite rectangle is used. Choose the compact rational variance interval $[c_0,c_1]$ before a height $H_0$ satisfying $c_0H_0^2/4>5$. Choose zero-free boundaries $\sigma_0\in(1/5,1/4)$ and $H\in(H_0,H_0+1)$ using the larger closed rectangle list. The line coordinate in `pr:shift` is $z=w-1$ relative to the earlier transform convention. The left edge has exponential rate at most $-(3/4)(0.99)+0.005<-0.7$. The horizontal edges and remaining tails on the absolutely convergent line have rate at most $1.01+0.005-c_0H^2/4-c_0(\Im z)^2/4<-2-c_0(\Im z)^2/4$. The Gaussian integrals thus require neither estimates for logarithmic derivatives at unbounded height on the shifted line nor an infinite sum of residues. Compact denominator bounds are available for the fixed rectangle. The pole contributes $b/d$ with $b=\log q$ because $B_b(0)=b$.

Both fixed-interval proofs discard higher powers and replace $1/p$ by $d_p=(p-1)/p^2$ only after deriving the atomic formula. For fixed $0<A<B$ and $t=-\log s$ the respective costs are $O_{A,B}((1+t)^2e^{-t/2})$ and $O_{A,B}((1+t)e^{-t})$. Both produce the limit $\log(B/A)/d$ on $A\le sp\le B$. The earlier proof tests each dyadic interval of $s$ at its endpoints, the finitely many incidence changes and intermediate points. The continuation uses unit strips in $t$. Both give an arithmetic predicate for validity at **all** smaller positive scales, allowing finite maxima of the required thresholds with internally varying lengths. Neither argument requires a field-uniform rate for changing endpoints. For the auxiliary completely split prime take the identity class and $t=m^2$. The interval $[1,e]$ in the earlier text or $[1,2]$ in the continuation puts $\log\ell$ between $m^2$ and $2m^2$ eventually.

## ER-SP08. Positive windows and truncation

The common order of choices at lines 2585–2777 and `pr:gaussian`, `pr:compact` is important. Choose $\delta$ rational so that a reflected zero has $\beta_*>1/2+10\delta$. Put $a=1/2-\delta$, $\xi=\delta/1000$, $m=X^a$ and $T=\log X$. For the common affine rate
$$
 f_{\rho,c}(w)=(\beta-1)w+c((1-\beta)^2-\gamma^2)/2,
 \qquad w=(T-\log s)/T,
$$
restrict $c$ near zero so that $f_{\rho_*,c}(1)>-1/2+9\delta$ and the Gaussian cutoff error is small. The earlier argument sums the discarded high-ordinate tail by the quadratic zero count after fixing $c_-H^2/4>2$. The continuation uses the finite rectangle of ER-SP07. Then choose a rational $c$ avoiding finitely many ties of distinct affine functions after identification of conjugate pairs. Equality of both coefficients would fix both $\beta$ and $\gamma^2$. This gives a unique real leader or a conjugate pair and a strict positive gap to the other rates near $w=1$, with the empty competitor list allowed. The leading rate exceeds $-1/2+8\delta$ there. Choose $C$ as in ER-SP06 and only then fix $q$.

For any such fixed $q$, $B_b(\rho-1)=(q^{\rho-1}-1)/(\rho-1)$ is nonzero and positive in the real case. For a conjugate pair the phase is $\arg(r_C B_b)+\gamma T(1+c(\beta-1))-\gamma\log s$. Retain complete windows of cosine at least $1/2$, or the real intervals $[3j,3j+1]$ in the earlier argument and $[2j,2j+1]$ in the continuation. Rounding inward on a sufficiently fine fixed multiple of $\log q$ divided by an integer retains fixed positive lower bounds on logarithmic lengths and gaps. The number of components is comparable to $\log m$. The distinct positive constants are chosen at the fixed field and $q$. They need no common lower bound over all fields. In particular the strict gain is eventually at least $4E_X$ above $b/d$ with $E_X=X^{-1/2+7\delta}$.

Before sampling truncate the Gaussian at $(\xi/3)\log m$, renormalize and convolve with $\mathbf1_{[0,b]}$. The integrated density is bounded and the translates partition unity exactly. The resulting function is Lipschitz even at truncation endpoints by the moving-interval mass estimate. The earlier condition $(a\xi)^2/(18c_+)>8$ leaves an $e^{-4T}$ factor against a linear unit mass bound. The continuation's condition $>4$ leaves $e^{-2T}$ against its uniform unit mass bound. All contributing powers now lie between $Y_-=Xm^{-2\xi}$ and $Y_+=Xm^{2\xi}$. Higher powers and first-power corrections cost respectively $O(X^{-1/2}m^\xi T^2)$ and $O(X^{-1}m^{2\xi}T)$, each $o(E_X)$. Thus the continuation keeps $3E_X$ and the earlier statement only needs $E_X$. The target has $D_X=m^{-1+\xi}$ and $D_X/E_X=X^{-6\delta+a\xi}\to0$. This surplus is used before the final strict comparisons.

## ER-SP09. A single choice before every dilation

This is the specific issue ER-08. The two constructions are separately sufficient. The bounds below keep their constants and probability spaces distinct.

**Earlier candidate, lines 2779–3032.** In base-$q$ log coordinates take $M=m^8$ cells, jitter the $i$th cut by $r_i/(10MU)$ with $U=m^4$ and $r_i$ uniform integral in $[-U,U]$. Use the first cut plus one for the final cut. The cell lengths lie between $4/(5M)$ and $6/(5M)$. At a midpoint, approximate the weight vector by rational lower bounds of accuracy $1/M$ and round down to multiples of $1/M$, assigning residue mass to the zero lift. At most $2(4u+7)/M$ is reassigned. The contribution for a given point depends only on nearby cuts and the corresponding lift seeds. The precision check in `erexc-lift` has ratio denominator at least $2/e>1/2$ eventually. With $r=\xi u/3$, $\lambda=ab/(2cu)\le1$ the integrand derivative is bounded by $2r$. The left-sum error is at most $8r^3/[1024 M(r+1)^3]$ and the evaluation error contributes at most $2r/[256 M(r+1)]$. Together these are below $1/(64M)$. For an even Taylor bound $n\ge8(r+1)^4$, $z^n/n!\le(2r^4/n)^{n/2}\le2^{-n}$ when $0\le z\le r^2$. The ratio estimate therefore leaves room for the indicated rounding. The eventual bounded search for the bands does not need to calculate these probabilities.

Put $\tau=m^{-12}$ in the base-$q$ coordinates. A point in the double trim at a net point of mesh $m^{-13}$ stays in the single trim at every dilation covered by that point. Before conditioning on the cuts the probability of a loss is $O(m^{-4})$. There are at most two candidate cut indices and at most 42 grid positions of each cut within $2\tau$. Conditioning on a bad cut first could lose the entire point. The cumulative error in expectation is $O(m^{-4}(\log m)^2)$. Group primes by $\lfloor2\log_q p\rfloor$. In one group the projected distances agree with ordinary differences and exceed $4/M$ eventually by $p\le m^3$. The sets of relevant coordinates are disjoint within one group. No independence across groups or dilations is being presumed. The sum of squared ranges is $O(m^{2\xi}(\log m)^3/X)$ and there are at most $6u+1$ groups. The exponential moment bound at deviation $D_X/(6u+1)$ per group therefore beats the union over groups and at most $m^{15}$ net points, because $X/m^2=X^{2\delta}$. One outcome attains $b/d+4D_X$ throughout the net.

The earlier rational verifier enumerates the candidate band grid, the cuts and lifts. Integer power comparisons suffice for incidence, and lower logarithms with $2zm^8$ integrated geometric terms at $z=p$ have error below $m^{-8}$. An upper logarithm at $z=q$ and an upper grid point for $D_X$ have the same absolute precision. With at most $m^3$ terms of coefficient at most one, the score loss is at most $m^{-5}$. The right-side increase at threshold $b^+/d+2D_X^+$ is at most $3m^{-8}$. The gain $4D_X$ in the existence step leaves a strict surplus, even after these costs. This explains the primitive recursive verification in the earlier argument after fixing its parameters.

**Continuation, lines 606–755 of primes.tex.** Now use natural logs and $N=m^4$ cells. The mesh is chosen deterministically by excluding
$$
   |\log(p/p')-kD|\le 2\tau,\qquad
   D=b/m^4+jb m^{-20},\qquad \tau=b m^{-15}.
$$
For each distinct pair and $1\le|k|\le N$ at most $1+4m^5/|k|$ integers $j$ are excluded. Across all pairs this costs $O(m^{11}\log m)$, below the number of candidates of order $m^{12}$. The last cell is still at least $3b/(4N)$ long. Within a fixed translated period at most one sample can be within $\tau$ of a cut, using the exclusions for different cuts and the sample separation for the same cut. A final right endpoint belongs to the next period at its left cut. The total exceptional loss is $O_b(T M_X)$ with $M_X=(\log Y_+)/Y_-$. No pointwise random perturbation of the cuts remains.

Choose one lift per cell independently with the exact compact midpoint probabilities. A fixed lifted cell contains at most one sample since its length is below $1/Y_+$. Different primes might compete for different lifts of the same cell. The independent variables in this argument are **cell scores**. At most $Y_+$ cells can have any nonzero option, since each sample belongs to at most one trim in the full periodic partition. Hence
$$
 V_X\le Y_+ M_X^2\ll m^{6\xi}T^2/X,\qquad
 D_X^2/V_X\gg m^{1/a-2-4\xi}/T^2 .
$$
This exponent grows faster than $\log m$. A bound using all $N$ cells as nonzero would lose the estimate. The uniform expectation error $O_b(T M_X+T^2/N)$ is $o(D_X)$, and the mean exceeds $b/d+3D_X$ eventually. The tilted variance calculation at lines 698–710 gives an exponentially small probability of loss $D_X$.

Take the finite list of incidences from every prime and every possible lifted cell, both endpoints of every original component, and one test point between each pair of consecutive cuts inside a component. This list precedes sampling. It has size $O_b(T+|\mathcal P|N(1+T))$. Thus one fixed outcome has score **strictly above** $b/d+2D_X$ everywhere on the test list. Each selected score is constant on the complementary open pieces. Endpoint tests handle exact incidence, so the bound holds for all $s\in\mathcal H$. The untrimmed cells tile modulo $b$ up to endpoints. A positive gap contains a whole omitted cell, and formerly touching cells are separated after trimming by $2\tau$. The total natural log loss is $2b m^{-11}\le m^{-3}$. Exponentiation gives trim margin at least $\tau m^{-\xi}\ge m^{-16}$ eventually.

The successful witness is a tuple of integers with one common precision. The available options can include every lift with midpoint in the compact half-window, regardless of probability. The cuts exponentiate to products of rational powers of $q$ and $X/p$, and geometric means cover the intervening pieces. Thus all incidences can be checked exactly. The scores use finite sums of logarithms of integers with rational coefficients. Search jointly over tuples and precision for certificates of the strict inequalities $Z>b/d+D_X$ on the finite list. The extra $D_X$ implies eventual success of a sufficiently high common precision even for an internally long list, by ordinary maximization of number bounds on the approximation tables. This requires no equality oracle for arbitrary computed real sums and no test of the accuracy of a sampling experiment. A search stopping at the first tuple and waiting for an undecided test on that tuple alone would not be justified. The manuscript explicitly uses the joint search.

The new statement requires a simultaneous arithmetic table at $X=q^{B_0n}$, $m=q^{A_0n}$ where $a=A_0/B_0$. The earlier statement allows every large $u$ with $X=q^{u/a}$ and adds a bounded generation assertion after fixing parameters. The continuation's arithmetic search and subsequence meet the stated use. An [optional adaptation](../notes/primes-bounded.md) records the change of numerical threshold required to use the bounded method with the common mesh. Its constants are calibrated to $2D_X$ in place of $4D_X$. The stronger computational assertion has no role in the present paper.

## ER-SP10. Consumers, thresholds and order of scales

The interface checked in the earlier text is lines 3034–3102 and EX-A7–A9 in its [prime notes](../../notes/excess.md). For the continuation I read the following particular uses. This supplements [ER-PR12–13](primes.md).

* In [admissibility](../modules/admissible.tex), lines 295–334, the prime and place are fixed for a local test and a single $l$ is used across the low inputs. At an unramified place selected by `pr:placeweight` the equality after reduction is $h(x)^p=x$, as required in [upper.tex](../modules/upper.tex) lines 1340–1348. The normalization by $f_v/d$ is taken before the tag multiplicity. All selected first-stage primes tend to infinity uniformly by $p\ge Xm^{-2\xi}$.
* At lines 1354–1450 of upper.tex choose $r_0$ smaller than a quarter of the fixed lower component length in natural logs. Then every active representative at a first-stage center of $X^{-1}\mathcal H$ satisfies $Xs\in\mathcal H$. With the dilation of `pr:excess` equal to $Xs$, the band condition becomes $ps\in L^\circ$. The same bands work for all such representatives. The selected places may vary with the representative. Tag $m$ yields gain at least $m(\log q)/d+m^\xi$, which dominates the $o(\log m)$ height error. Also $1/a-2=2\delta/a>60\xi$, so $m^{2+60\xi}=o(X)$. Neither use requires continuity of the bands from one scale to the next.
* For lines 1452–1560 of upper.tex, hold $m$ and the preceding disjoint cores fixed before choosing the next scale. The two lists of primes are disjoint for large $m$ because the older cores lie at $O(m^\xi/X)=o(m^{-\xi})$ and $\min L^\circ\ge m^{-\xi}$. Identity Frobenius means complete splitting and has summed place weight one there. The fixed-interval limit on the new band at tag $m$ gives at least $m(b-m^{-3})/d$ in the limit. Each disjoint half-radius core gives $r_1/d$ in the limit at tag one. Losing at most $1/2$ on the first after multiplication by $m$ and at most $r_1/(2d)$ on each old core leaves $mb/d-1+r_1 B_0/(2d)$ for all sufficiently small positive scales. Here $B_0$ counts old cores. The cutoffs for this finite list apply simultaneously. They use a table of menus of earlier endpoints before the successive choices, with the history given by numbers. The prime $\ell$ available from `pr:split` supplies a circle of length $O(m^2)$ with $O(m^2)$ covering centers. Subtracting multiples of $\log\ell$ permits every required later upper cutoff. No unproved uniformity over shrinking intervals is being assumed.
* In [assembly.tex](../modules/assembly.tex) lines 13–37, 127–135, 221–253, 299–323 and 447–474, balancing bounds multipliers $\beta_j/\beta_{j_i}$ by log width $(j-j_i)(\log q)/d+O_K(1)$. The denominator in the carry calculation has a lower bound at every embedding by `pr:balanced`. The integral coordinate box estimate uses fixed $d$ and the inverse embedding matrix. At each position the residue identification uses multiplication by $\beta_j$ on the corresponding ideal quotient. Divisibility by $\beta_j$ follows from the earlier digits, independently of the units chosen. Complete splitting gives $\mathbf Z/q^j\mathbf Z\simeq\mathcal O_K/(\alpha^j)$ for every level. No invariance of $(\alpha)$ under $h$ or multiplication rule on the $\beta_j$ is required.
* In [reflection.tex](../modules/reflection.tex) lines 882–899, 1030–1075 and 1320–1345, $k=m$ in the low case is a power of $q$. Taking $B$ sufficiently large as a fixed power of $R=m^{100}$ gives the needed $B^{-1}$ trim margin and $\max L\le B$. Thus $|ksl-l|\le k l B^{-4}\le B^{-2}$ stays inside the parent band. Since $j\ge k$, all factors $\beta_j\alpha^{e-k}$ for $e<k$ are integral, with the fixed powers costing $O(k)$ on the log scale.
* In [digits.tex](../modules/digits.tex), lines 4, 60–74, 513–556, 613–686 and 750–760, one may impose $q\ge10000$ before the bands by `rc:principal`. Integral coordinates, powers of the basis coefficients and the balanced $\gamma=\beta_{\lfloor m^\xi\rfloor}$ respect the stated log widths. For $D_0=2mB$ and $B=O(1+\log m)$, $r_0D_0=o(N)$ with $N=\lfloor m^{1+2\xi}\rfloor$. Thus $\beta_j/\gamma^{D_0}$ is integral for $j\ge N/2$. The log modulus of this ratio is $cj-D_0\eta+O_K(1+D_0)$ with $c=(\log q)/d$ and $\eta=cr_0$. The accumulated independent unit errors are absorbed by $m\eta$, since $m^\xi$ dominates any fixed power of $1+\log m$. The quotient is formed before reduction. At the test primes the conjugate $h(\gamma)$ is invertible because its principal ideal is supported at $q$ and $p\ge X/m^{5\xi}>q$ eventually.

**Conclusion of this check.** I found no discrepancy in the finite zero computations on the stated inputs and no unresolved mathematical discrepancy in the field-to-prime or prime-to-consumer interfaces above. The distinction between a table on a subsequence and a bounded generator for every exponent is material for the wording of the claim. The latter assertion is unnecessary in the continuation. This finding covers the versioned application checks above. It leaves the full pressure, tensor and geometric comparisons and final conservation step to their respective proofs and reviews.

## ER-SP11. Recheck of the first continuation assembly

The initial assembled source at SHA-256 `fb0e5d86ccb456b5f60cbcf6ada28dda8ef30f8bcbdad255464c372c41cb95b7` contains the exact prime module at lines 2859–3665. The assembled statement, arithmetic methods, fields, analysis, zero test, reciprocity and reflection modules match the text at the versions in ER-SP01 and ER-ZT01 after stripping edge whitespace. The following modules changed between the scoped checks in ER-SP10 and this assembly.

Item | Updated digest
--- | ---
[Admissibility 02](../drafts/admissible/admissible-02.tex) | `edcb6604d63b8d436611265b40658236408291e063f7fba4fcb54fad7dda33a3`
[Upper v4](../drafts/upper/upper-v4.tex) | `ca70fc5595edd3b02ba6b8ee157e0eb30fd758e77955403bf8f9abaf954518fb`
[Digit assembly 02](../drafts/assembly/assembly-02.tex) | `68de7118668692f2a426f463c883a561fe33bfda99f2f240d5c7fba38df6d5a9`
[High digits 02](../drafts/digits/digits-02.tex) | `fac891a0a85b43aa22433520314e0f5a4784ffbf54ff762edf361ec60caa7bba`

The differences in the first three files concern the residue-field algebra maps. Admissibility now requires preservation of the scalars of $k$. The upper argument obtains it by reducing the constant functions with the same lifts as the scalar, using $R_v/pR_v=k$ at the unramified prime. Pullback from a factor in the digit assembly preserves constants. The selected place and the inverse Frobenius congruence are unchanged. The change in the high digits corrects the decomposition in a degree-two illustration. It has no effect on the quotient of balanced generators, its width, or its invertibility after conjugation at the testing primes. The first and later scale choices, gain estimates and lower cutoff at the digit prime in ER-SP10 remain the same.

The conclusion in this assembly, beginning at line 12472, chooses $K,h,\delta$, then a sufficiently large split $q$ with principal prime, before taking the bands along the required integral sequence. In particular no bound for the first such $q$ or every-exponent assertion is needed. The introduction's reference to a second prescribed set of dilations is best understood as the set constructed at that scale. The proof supplies both sets by joint construction and the prime assertion holds for every member of the selected dilation set. It does not assert that an arbitrary set supplied from outside can be used.
