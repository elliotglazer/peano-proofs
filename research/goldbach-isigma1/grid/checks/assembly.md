# Checks of the finite cover, the arithmetic return and the wave application

17 December 2026 UTC. This is a second reading within the author team. It covers the use of [TG-G02–13](analytic.md) and the other parts of the argument. It is separate from any assessment of the proof proposed for the Peano exclusion hypothesis.

## TG-G14. Versions and strengthened result

I checked both assembled texts against their numerical indices and compared every changed mathematical passage. The lines below refer to the second assembly unless indicated otherwise.

| Version | SHA-256 of standalone TeX | Endpoint |
|---|---|---|
| [First assembly](../../drafts/assembled-01/goldbach-isigma1.tex) | `b60bdd1e9ec4dfd6e44a6a7cfbbce7d4b1dec3fe17f2673b98234611b020623e` | Uniform exclusion implies the ternary prime statement. |
| [Conductor version](../../drafts/assembled-02/goldbach-isigma1.tex) | `0c170165988b051e5fa07b2d46d0615e595957f9d7c7226c7ea2ce72b0afbbeb` | A failed target $n$ gives one accepted record with $4d^2\le25n$. |

For each version I extracted the exact lines of each component, including line endings, and compared its SHA-256 with the component table. All seven entries in each [first](../../drafts/assembled-01/components.json) and [second](../../drafts/assembled-02/components.json) table agree. The second text includes the exact component checked under TG-G02–13, with local line numbers increased by 278. The finite section is unchanged in both texts. The changes to the introduction, character estimate, frequency range and return are addressed below.

## TG-G15. Formulas and restrictions at the two endpoints

Lines 68–162 and 2185–2211. Check the logical shape before using conservation. The bounded predicate $\mathrm{Good}(n)$ is the full implication with hypotheses of oddness and $n>5$. Its negation implies those two hypotheses. The three prime witnesses can include repetitions. The record polynomial is the *first component* of the original test. One can put
\[
 R(n,v)=[v\text{ codes }(d,w,t),\ d>0,\ 4d^2\le25n,\ 
        w_0=\Phi_d,\ t\text{ verifies acceptance including the format}].
\]
The trace can include evaluation of $\Phi_d$ and the comparison with the decoded first component. This is a bounded test using the numerical computation trace convention of the Peano source. For clarity, a fixed register program evaluating the primitive recursions admits the usual row table encoded by Chinese remainders of $1+(i+1)B$, with $B$ larger than the entries and divisible by the factorial of the number of positions. Distinct moduli are coprime since a common divisor would divide the index difference and be coprime to $B$. Induction on trace prefixes followed by the Chinese remainder construction verifies this coding in $I\Sigma_1$. Conversely a correct halting trace agrees with the program by determinism. The polynomial computation is total by the number operations checked in TG-G07. Thus $\forall n\,\exists v\,(\mathrm{Good}(n)\lor R(n,v))$ is the required first-order meaning. A successful $w$ is itself an input to the original unrestricted test. No factoring oracle or analytic approximation table is added to the arithmetic hypothesis.

For each fixed $n$ with failed $\mathrm{Good}(n)$, after the finite cover one may suppose all the indicated $d$ have no accepted record. Apply TG-G08 to one conductor at a time, including $d=1$, then TG-G11 to every required character and offset. A primitive estimate needs no numerical exclusion at any smaller inducing modulus. For the application in the second text there is no passage from a family of existential choices to a sequence of sets. The resulting inequalities of fixed names suffice. Contradiction gives *some* $d,w$ as asserted. There is no bound claimed on the height or length of $w$ in this argument.

The first assembly used the same implication with uniform exclusion. It is recovered by instantiating the local version and excluding every one of its witnesses. The second assembly states the external use of the proposed Peano Theorem 1.1 separately in a corollary. The first-order conditional theorem is not contingent on the correctness of that proposed theorem.

## TG-G16. Arithmetic conservation

Lines 2101–2185. I checked the displayed model construction itself. An informal reference to conservation without preservation of induction with the added paths would not suffice. The first-order countermodel is taken countable by the witness-constant construction. Complementary existential definitions give a family of subsets forming a model of recursive comprehension and induction with set parameters. Indeed truth and falsity of a bounded formula using finitely many such sets have joint computation tables over every bounded tuple of arguments. Those tables exist by induction on traces of the answered prefix. Thus replacing the parameters in a bounded formula by their definitions does not raise its subsequent existential test above $\Sigma_1$.

In a given countable model of $\mathsf{RCA}_0$ let the current condition be a coded infinite tree. At any length in the model there is a node with extensions of unbounded length. Otherwise the existential empty-level tests for the finite array of nodes at that length can be witnessed jointly by induction on the traces, giving a common bound. This applies also at nonstandard levels. For the second type of requirement in the paper consider the uniformly coded trees $U_j$ forbidding a witnessed $\psi(i,P)$ with $j\le i\le m$. On a prefix of length $s$ the successful computations tested have code at most $s$ and use only queried bits below $s$. Detection persists under extension. The finite indices $j$ for which $U_j$ has an empty level form an enumerable predicate with bounded index, so when nonempty there is a greatest such $j$. Since $U_{m+1}$ is infinite, the next tree $U_{j+1}$ is available. Every path then has a positive instance at $j$ by the empty level for $U_j$, and no larger one up to $m$. The other case, infinite $U_0$, forces no true instance up to $m$. The maximization uses the old predicates only.

There is a potential circularity if one presumes bounded truth computations relative to a new path before verifying induction. It is avoided. Start with a path through every earlier condition ensured by the external requirements for all lengths. Every initial segment is then coded in the old number model. For fixed number inputs to a bounded test, replace its path parameter by a sufficiently long such segment. Query bounds for bounded formulas are obtained by bounding the finitely many number terms and quantifier ranges, including all potential branches. This verifies the equivalence with finite positive computations. The greatest-true-index alternative at every $m$ now proves induction by contradiction with the successor step. Closure under complementary existential definitions is justified only after this induction has been restored. The final union works since every instance involves finitely many set parameters. I found no use here of induction on an assertion of existence of sets or of $\Sigma^0_2$ collection.

## TG-G17. The finite cover and actual numeral claims

Lines 165–276. For odd $n$ in $[h(t+K)+3,hBW+1]$, divide $n-2=a+hv$ with $1\le a<h$ odd. The endpoint inequalities give $v\ge t+K$ and $v<BW$. For any successful shift $s\le K$, $u=v-s$ is eligible for the second check. In particular neither $a=1$ nor a row with $s=0$ introduces an implicit prime at index zero. The first test searches $128$ representatives per odd class. At the last odd class and shift $127$ the index in the odd vector is exactly $64h-1$.

For $A(g,m)$ the progression for an odd $d$ starts at the least index at least $\lceil(d^2-1)/g\rceil$ with $gi\equiv-1\bmod d$. Since $g$ is a power of two the inverse exists even for composite $d$. A nontrivial factorization of any surviving odd composite has a smaller odd divisor whose square is at most the entry. This proves exact marking in both directions, treating $1$ separately. In [the sieve](../../finite/sieve.py) the ceiling is exactly `(d*d+h-2)//h`. The slice fill count includes the first index and stops below the size. The reversed digits of $S$ put index zero at the low bit. The integer $(1\ll W)-(1\ll t)$ selects precisely $[t,W)$, with $t$ replaced by zero in later blocks. Complementing an unbounded word before bitwise AND is safe since the missing word is finite and nonnegative.

For the first block $j=c$ the left shift at position $x$ reads $A_{x-c}$ only when $x\ge c$. For later blocks $j=bW-c\ge W-C+1>0$ the right shift reads $A_{x+c}$, with $x+c\le W+C-2$. Every read is in range. Every cleared position witnesses $u=i+j$ in its correct block. The rows cover, successively, the following inclusive ranges of odd inputs with no gap after $7=2+2+3$.

| $h$ | Maximal least $s$ | Successful shifts | First odd | Last odd |
|---:|---:|---:|---:|---:|
| 2 | 1 | 493 | 9 | 2,621,441 |
| 1,024 | 20 | 1,291 | 2,117,635 | 2,415,919,105 |
| 1,048,576 | 97 | 103,304 | 2,249,195,523 | 132,216,273,240,065 |

The numerical claims involve $5+9+481=495$ blocks, $105\,088$ successful shifts and the longest table $481\cdot 2^{18}=126\,091\,264$. A fixed closed evaluation of the underlying primitive recursions gives a proof by their defining equations, regardless of the expansion size. The proof of why success implies coverage uses induction on bounded loops. Neither step assumes reflection for the programming language.

The alternate [certificate producer](../../finite/cover.py) accepts only candidates $p=1+hi$ with $i>0$, $h$ a power of two and a base satisfying $a^{(p-1)/2}\equiv-1\bmod p$, followed by a short divisor test. For each odd prime divisor the order of that base divides $p-1$ but not $(p-1)/2$. Hence its order contains the entire power of two in $p-1$ and the prime divisor is $1\bmod h$. Trial division along precisely that progression through $\lfloor\sqrt p\rfloor$ excludes composite survivors. Omitting this second test would be unsafe. The independently compiled [C++ replay](../../finite/replay.cpp) recalculates primality by sieving and treats certificate bytes as indices or flags. Its halving loop solves $hi\equiv-1\bmod d$ by parity and division for each odd prime $d$. If the first divisible entry is $d$ itself, it is skipped. All other such entries are composite. Each product in the prime computations is within 64-bit unsigned range, below $2^{48}$ for candidate entries, and $bW$, $i+j$ and the signed hit positions fit in a signed 32-bit integer. The direct addition loops check every index, independently of the Python bit alignment.


## TG-G18. Reproduction and controls for the cover

I reran [the primary sieve](../../finite/sieve.py), compiled [the alternate replay](../../finite/replay.cpp) afresh, replayed [the recorded certificate](../../finite/independent.bin) and ran [the direct and invalid controls](../../finite/control.py). The three standard outputs matched the original finite receipts byte for byte. Versions were CPython 3.9.6 and Apple clang 17.0.0 (clang-1700.0.13.5), target arm64-apple-darwin24.3.0. For reproduction run the following commands from this directory with a fresh scratch subdirectory.

```sh
python3 -I -B ../../finite/sieve.py
mkdir -p scratch
c++ -std=c++17 -O2 ../../finite/replay.cpp -o scratch/replay
scratch/replay ../../finite/independent.bin
python3 -B ../../finite/control.py scratch/replay ../../finite/independent.bin
```

| File | SHA-256 |
|---|---|
| `finite/sieve.py` | `afd8197e3e37cd7eae2781546652a4d9a5b46836d942ed82002f4bf063f8d957` |
| `finite/cover.py` | `344a4f9b3ecd1864cacef10e9c7271cd88a852fac685d86100edcfbe387b87b7` |
| `finite/independent.bin` | `d5f506e28d5727ac6bf821c1483b696a605ec82475097f66ce58a68113674b14` |
| `finite/replay.cpp` | `b6d8ca94a84068f1bb220ce36bd4ca9ba83992bcba19871561aa2352e7bda356` |
| `finite/control.py` | `19859bc83c901311e3b0abb949af5ad51e65ab248eb203bcc8d8dbb2d7d4d475` |
| [Primary output](sieve-review.out) | `18a6f40eca61743ff0bc3c63be2a2c653484dff12e97f54b163f65ed4e7e9c2e` |
| [Replay output](replay-review.out) | `d958b69c96ce4e6187951d3abe86d655663e4d27187d75f98b2569fc509a81a4` |
| [Controls](control-review.out) | `c576286c2aeebbe702398c1a86be0d9b5ac82e88ca2a0c2406f376be02d785c1` |

The controls perform 6,758 direct factor comparisons including 1,688 accepted order witnesses. They exclude the Euler pseudoprime $49141$ with factor $157$. All seven corrupted certificate cases are rejected, including an interval gap with a prime but insufficient representative, an empty first block, and trailing data. Different shift counts in the alternate replay come from selecting a subset of primes by the base search. Only positive witnesses are used, so the repeated endpoint is the relevant cross-check. No table of zeros, empirical distribution law or unbounded primality claim enters the computation.

## TG-G19. Applying the primitive estimate with a bounded conductor

Lines 1538–1882. The large-number calculation is uniform for each odd $N\ge132\cdot10^{12}$. Here and in TG-G20 the component digest is `1a4365fb5d0e521c55a57e1d0455b9529b2c039adc463031aa0f172f65b3353f`. I challenged the use of a nonuniform set of characters, the endpoint scales, and the simultaneous quantitative bounds.

At $t=N,N/2$ and $q=1$, the only primitive character has conductor one. Both scales satisfy the required log threshold since $\log N>32.5$. For other major-arc samples take $t=N$ and $q\le Q$, where $Q\le1.02 L^2<2.5\sqrt N$ with $L=\log N$. The exact Dirichlet approximation on the minor arcs has $1\le q\le m$, the largest integer with $4m^2\le25N$. Sorting $m+1$ rational residues on the circle includes the last-to-first gap. The integer difference of the two indices has absolute value at most $m$ and is nonzero. Choosing the sign of this difference and reducing the fraction gives $q|\beta|\le1/(m+1)$, also for equal residues. Thus $q^2+(2\pi Nq\beta)^2<3.55^2 N$. Every primitive conductor used divides the chosen denominator, so also $4d^2\le25N$ and $d|z|\le q|z|$. This strengthens the feature $d|z|\le3.55\sqrt N$ which on its own would not prove the conductor cutoff.

The frequencies actually sampled have rational offsets. In particular $K$ is a rational estimate of $L$ rounded upward as specified in the paper, not an exact real rounded through an unbounded floor oracle. The integer floor for the minor argument uses an integer-square test. The partition uses finitely many rational arcs with center separation at least $1/Q^2$ and total length $4KQ/N$. Both pieces of the arc at zero are retained. A rational partition with endpoint overlaps changes no integral, and minor intervals can be sampled entirely in their interiors. The separate inequalities are integrated as inequalities on finite Riemann sums with named errors. Equivalently the rational-sample estimates extend to the closed arcs by continuity. This use of rational offsets matches precisely the restricted hypotheses in `cf:large`.

The fields of complex values of the characters are represented by their finite exponent tables. Their normalized coefficients on the units satisfy $\sum|c_\psi|^2=1$ and $\sum|c_\psi|\le\sqrt q$, and the principal one equals $\mu(q)/\varphi(q)$ by inclusion and exclusion. Every nonprincipal character has primitive conductor $>1$ since the units project surjectively. For $q=1$ the nonunit error vanishes and the principal coefficient is one. At general $q$, the partial mass at nonunits through $k$ is at most $(\log q/\log2)\log k$. Abel summation of $k\rho_t^k$ with the endpoint term gives $\sum_{j=1}^m\rho_t^j$, up to the same factor and $1/t$. Thus the discarded cost $D$ is at most $(\log q/\log2)(1+\log t)$ per application. The two sources of this cost in $D+\sqrt q(U+D)$ are distinct. With $\ell=\log t$, $\log q\le.55\ell$ implies $D<.87\ell^2$. The allowance $5.25+2(.87)=6.99<7$ leaves the claimed additive estimate, including $\sqrt q\,580\sqrt q r=580X$.

The names for the character sums have common tails from $\Lambda(n)\le n$ and the coefficient geometric weights. All comparisons at a variable list use these fixed names and finite coefficient tables. Summing by $\Pi^0_1$ induction needs no collective choice of contour heights or products of variable families of zero tuples.

## TG-G20. Independent budget and sign checks

Lines 1725–2098. I checked the monotonic steps and evaluated the critical scalar bounds as rational arithmetic. For $A=32.5$, the exponential bounds give $L>A$ and $A^4<.098\exp(A/2)$. Since $4/A<1/2$, $L^4\le .098\sqrt N$ persists. With $P=L^2\sqrt{X/N}$ and $D'=(\log X+4)/L$, multiplication of the error by $L/N$ gives exactly
\[
 1.045 P D'+580 P^2/L^3+7PL/\sqrt N .
\]
Replacing the denominators with the displayed worst values and using the three pairs in `cf:budgets` gives respectively
\[
 \frac{253174083161}{81920000000000},\quad
 \frac{35674369}{512000000},\quad
 \frac{4261974917}{10240000000}.
\]
The first is strictly below $.003091$ by only $40636839/81920000000000$. The distinction between $1.045$ and $1.046$ is material in this comparison. The other two are below $.07$ and $.42$.

For the second moment the squared exponential uses $N/2$. The estimate $(u-1)e^{-u}\le e^{-2}$ with $u=n/N$ gives the additional $.14$ times the wave coefficient at $N$. The resulting factor is $1.001(1/2+.14/A)<.505$. The two regimes on the minor arcs give $.36+.07$ and $.01+.42$. In the first case the denominator is either outside the arc cutoff or its offset avoids the whole arc. In the second case $\varphi(q)r\ge X^{3/4}r^{1/4}/2$ and $X\ge200 L^2$ give $\varphi(q)r\ge100L$. Thus the factor after the second moment is exactly $.21715$.

For the singular sum, at a squarefree $q$, the indicated representation by residues is a bijection since each $q/p$ is a unit modulo $p$. The local signed factors $-1/(p-1)^2$ and $1/(p-1)^3$ correspond respectively to $p\mid N$ and $p\nmid N$. Odd $N$ makes the even prime contribute $+1$. The truncated negative product has lower bound $1-\sum_{p\in P}\eta_p$ by subtraction and upper bound one, also accounting for cutoff zero in the recursive term. Monotonicity in any one variable uses positivity for all assignments on the smaller set, proved first by induction. This avoids assuming positivity of an omitted tail of alternating sign. The three initial odd primes have product $105$ and are all included in both cutoffs. The two lower bounds after the tail estimate sum to $18187/14400>1.26$.

The periodic function $G_N$ has a constant coefficient one, so the full-period cube at $N$ counts weak compositions, giving $(N+1)(N+2)/(2\exp(1))$. The comparison with $N/z$ costs at most $2$ by the exponential remainder. On the tail $|\beta|\le1/10$ the denominator is at least $6|\beta|$ and for $1/10\le|\beta|\le1/2$ it exceeds $1/4$. Both halves give the bound $1/(216\delta_q^2)+64$. The $\varphi(q)$ centers and the cube factor $1/\varphi(q)^3$ cancel the $\varphi(q)^2$ from $1/\delta_q^2$, so the normalized loss is below $.0012$. The main contribution is at least $.63/2.71829-.0012>.2305$. The major-arc replacement bound $4.5\cdot.0031\cdot.505+2.5\cdot.0031^3\cdot4.2$ is $14090125611/2000000000000<.0071$. The proper-power estimate first fixes one position and bounds the two others by the energy. Summing over at most $\sqrt N$ bases costs at most $3\cdot.505\cdot.098/A^2=14847/105625000<.00015$ in normalized units. After subtraction the margin exceeds $61/10000$.

I also replayed the [independent component diagnostic](../../cloud/checks/fourier.py) with `python3 -I -B checks/fourier.py` from the `cloud` component under CPython 3.9.6. Its SHA-256 is `cfa416d982832732bd62cf0d3af04dff975c105d8b99f784797a9dc34603832d`. Output agreed byte for byte with [its recorded output](../../cloud/checks/fourier.txt), SHA-256 `75de0a881837469e418b165a87b53dcab1144bb84265e833ad1f14fff8436d70`, including nine rejected mutations. The calculations above check the inequalities for the full variable ranges directly.

No unresolved mathematical objection emerged for these applications in the stated assemblies. The result is a proof of the local numerical implication. The proposed proof of its arithmetic premise has separate status.


## TG-G22. Combined check with the uniformity supplement

The preceding review through TG-G20 had SHA-256 `07960833a80a5cc7785056f7415708d98f137c0d1df7075a3abbabfcf20a50ba`. Reassembling the same components with [draft 05](../drafts/05-uniform.tex) via the supplied assembly script gives TeX SHA-256 `ea00e1e0e6f37be1a51cb8c04c3e6be74dce12718fdeae5423bce1dcbdaba8f0`, 2,273 lines. I compared all six change locations in the assembled text against the second assembly. They are the boundary-mesh argument, the disk constant and its proof, the count error, the horizontal logarithmic-derivative bound, the gamma rotation constant and the explicit error at a prescribed height. See [TG-G21](analytic.md) for the mathematical checks. The primitive assertion and its consumers are unchanged. Sections 7 and 8 start 33 lines later. The combined text compiled under the shared preamble with the expected eight sections, references and 28 pages. This is an author check on the indicated digest only.

