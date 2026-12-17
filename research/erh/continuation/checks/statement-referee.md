# The number sentence, analytic equivalence and final comparison

## ER-ST01. Scope and versions

I checked the statement and its field and disk calculations, both directions of the equivalence, and the applications in the descent to a PA proof. The last part checks the hypotheses and conclusions used from the arithmetic and geometric estimates. Their separate internal proofs are outside this review. This is a paper review in the author verification process. No Lean theorem and no finite diagnostic is used as a premise.

The [c2 manuscript](../history/c2/erh.tex), SHA-256 `6fd625a115f6d1120f75362b36e11582a824b4638a0900f98ecd3e296a050727`, contains the introduction and the versions used at first reading of §§1, 3, 4, 5 and 15 starting respectively at lines 70, 201, 905, 1509, 2125 and 12475, the last including the page break. I checked the three subsequent precision edits against the earlier text. The following links and SHA-256 digests specify the versions. Line numbers below are in the modules.

| Text | SHA-256 |
|---|---|
| [Introduction in c2](../drafts/front/front-02.tex) | `d1a0f44859dfafd63d5a3f5aaae8f4f9198a0cdbd9abb138583aa59f477b2253` |
| [Revised introduction](../drafts/front/precision.tex) | `9186b5376dff43fd442169fc1c5274c8577c2b0cca7e49444577f76d4082c534` |
| [§1 in c2](../drafts/statement/statement-02.tex) | `2d2dea63797b843e096e646de806e64836422c02d7cbad6a5754fc1913585cac` |
| [Revised §1](../drafts/statement/precision.tex) | `bdc896e17f17944f3e3b866646dd24fb1b6e8a13191787880e6efdd8ec8b3d51` |
| [§2 with clarifications](../drafts/foundations/clarifications.tex) | `a629b21a70738df8245d1044b5c1fa961785914833f3fcfceab622566dc9b414` |
| [§3](../drafts/fields/fields-02.tex) | `b55904e795f10004bf3b4457811becb5fbe144e7ed95d9079c825a4b994cf0b6` |
| [§4](../modules/analysis.tex) | `335cf0f29b97b11a5d38498297aebfa92a512bf7bc8e2336e73bf6ac2bb89bb0` |
| [§5 in c2](../drafts/zero/zero-02.tex) | `11de1c9305838b7ca0c8eba4c9a195e78909911dadb0dcdafd2f9e716efad818` |
| [Revised §5](../drafts/zero/precision.tex) | `9705fe54fdb0145e50d4f3807eb471cb56014312c913cd38594e1d2dea5ee14d` |
| [§15](../drafts/conclusion/conclusion-02.tex) | `73e0f2d9b48d36a6e32786c0963da1a5a57ed4656390967c771069dbbb77d7cc` |

**Scope comparison.** The [Peano working manuscript](../../erh.tex) at revision `8fdd3e5d9adbea452387506a7c9816a95e186a12`, SHA-256 `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd`, lines 96–133 and 702–765, and the [numerical note](../../zero-test.md), SHA-256 `b6dedb54c3f4c197840585852cfff24fdbab95a7ce0ea8a3e680e4ffcb5cfaa4`, give the same nine mathematical inputs, coefficient approximation, error and strict comparison. The earlier $d_j$ is the present $b'_j$. The revised syntax fixes one natural-number coding. The historical JSON interface is a different representation of the mathematical data.

At OpenAI revision `d8a83e95f2784780115951f4e26343f0de305676` I compared these locations.

* [ERH preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L90-L107), SHA-256 `7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916`, Theorem `r:main`. The Dirichlet coefficients group the nonzero integral ideals by absolute index. The field ranges over all number fields. The critical strip is open at both sides.
* [Main.lean](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L14-L21), SHA-256 `9fcbdf5ebefc2b3849913cb93220111d56baeba4327edfbb77da23c555aebad5`, `dedekindZeta_criticalLine`, and [DedekindZeta.lean](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/DedekindZeta.lean#L17-L49), SHA-256 `45f951ebc93ff5a5e93ef2ed32d8628095dd736c38eea74e28b9e46b50f7b3da`, lines 17–49 and 78–102. The stipulated entire function is precisely $H=(s-1)\zeta_K$ on the half-plane of convergence. Analytic continuation determines it everywhere. Its value at one must be nonzero, supplied by the strictly positive residue in `an:continuation`. On the open strip $s-1$ never vanishes, so a positive order of the continued meromorphic zeta is exactly a zero of $H$. This comparison of formulations requires no convention for numerical division by zero at the pole. I did not run Lean.

Thus the statement includes the rational field and all signatures, including nonnormal fields and zeros on the real axis inside the strip. Extensions to Hecke and Artin functions, stated separately in the preprint, are outside the [Peano project](../../PROJECT.md). The analytic equivalence and the PA provability assertion are different steps.

## ER-ST02. Numerical syntax and bounded verification

Use revised §1 lines 20–108, `fo:numbers` lines 12–44, and the [exact example program](check_zero.py) lines 29–178 and 446–452. Inverting the pairing is a search for the largest $j$ with $j(j+1)\le 2z$, bounded by $z$ for $z\ge1$. The remaining difference from $j(j+1)/2$ is the second coordinate in $[0,j]$. Both recovered coordinates are bounded by the input. The integer square root in the example yields exactly this $j$. The list components are $n,b,c$ with the stated nesting and entries $c\bmod(1+ib)$ for $1\le i\le n$. The extra guard $n\le b$ in the example follows from $n\mid b$, $b>0$ for $n>0$. Requiring $b$ to exceed every decoded entry does not prevent encoding any prescribed list. Taking $b=n!(1+\max v_i)$ with maximum zero for the empty list works. A common prime divisor of two moduli divides their positive index difference, hence divides $b$, and is also coprime to $b$. The congruences can therefore be solved with the maintained common multiple of `fo:numbers`. Different representatives for $c$ or a rational number have identical effect after decoding.

The nine entries are $f,T,a,r,J,k,L,U,V$. For a coefficient or numerator use the signed integer code. For a denominator or one of the five positive integers use the number itself, and enforce positivity. The revised lines 85–93 remove the possible ambiguity as to coding positive denominators. Decode the field coefficient list in increasing degree. A code for a constant, a list with trailing zero, or even a one-term list $[1]$ fails. Invalid denominators are excluded before division. Initial failures give the value false. On the remaining inputs all denominators in the finite computation are positive, including $1-x_n^2$.

The relation is primitive recursive. Every search needed for $D$ and $a_n$ has the explicit bounds in ER-ST03. Arithmetic on signed pairs and strict rational comparisons reduce to integer operations. The variable exponents, factorials, binomial coefficients and finite sums are primitive recursions, with no accuracy search in the evaluator. For the pure language $\{0,S,+,\times,\le\}$ one can take the trace alternative at revised lines 99–108. Compile the fixed finite primitive recursive definition to a finite list of symbols of fixed arities. Each trace row gives symbol, arguments, result and earlier row references. Check initial functions directly, compositions by their input and output equalities, and recursion by the base clause at zero or by a reference to the preceding index with the same parameters and one to the step computation. Check the root arguments and output one. All row decodings and quotient/remainder tests have bounds in the trace, the input and fixed polynomials in them. For instance the witness quotient in decoding an entry is at most $c$. There is no unbounded search for a subtrace inside the verification. Inducting on the fixed definitions with number induction on each recursion parameter supplies traces, by concatenation, shifting references and appending a row. Conversely number induction on rows proves uniqueness of each computed value. Thus the universal exclusion of a successful trace on $w$ is a $\Pi^0_1$ form of the same assertion. The example program's `Trace` collects selected intermediate values and does not purport to be that syntactic derivation.


## ER-ST03. Fields of variable degree

**Irreducibility and exhaustiveness.** At `fi:codes`, lines 12–28, primitive products remain primitive by reduction modulo any prime. A proper monic factorization over the rationals therefore supplies monic integral factors. A degree-$d$ input has at most $d$ roots in $0,\ldots,2d$, so at least $d+1$ grid values are nonzero. For each such argument the value of a factor is a signed divisor of a specified nonzero integer. Interpolating all permitted choices and checking actual division by a monic integral polynomial of degree from one to $d-1$ is necessary and sufficient. Each divisor search is bounded by the absolute value of its input and the search over tuples by a product of their counts. In the example program, lines 145–167, the smaller factor has degree at most $\lfloor d/2\rfloor$, so that many plus one distinct nonzero samples suffice. Equal-degree factors, repeated factors and reducibility without rational roots are included. At degree one there is no proper positive-degree factor and $f=t$ is allowed.

For a given field by a finite multiplication table, apply §3 lines 30–107. The algebra on separate minimal polynomial relations of the basis becomes a product of copies of the target over the algebraic closure by interpolation, since the polynomials are separable. Imposing multiplication and unit relations leaves the dimension of the original field. Indeed every monomial reduces to the given span and there is a surjection onto the field before scalar extension. An ideal of the split product removes a subset of the coordinates. There are therefore $d$ embedding rows. Each difference of distinct rows is a nonzero linear form on variable basis coefficients. Their product is nonzero and an integer grid up to the degree in each variable contains a point where the product is nonzero by induction on the variables. For $d=1$ the product is one and even the zero element generates $\mathbb Q$ over itself. The chosen element has $d$ distinct images and consequently degree $d$. Multiplying it by a positive common denominator $b$ changes its monic rational polynomial $g$ to the integral monic $b^d g(t/b)$ and leaves the generated field unchanged. Every number field therefore has an input polynomial. Conversely a polynomial passing the test gives a degree-$d$ field by Euclidean division. Root lists and embeddings used for this proof can be formed together by the finite factorization and table construction in `fo:complex` and §3 lines 30–56. The arithmetic test itself does not need these analytic lists.

**The full ring.** At lines 109–177, if multiplication by $x$ preserves a nonzero finitely generated integer module, the characteristic polynomial of its action on a generating list annihilates $x$ by the adjugate identity applied to that list. The bounded monomial span in any finite list of integral elements gives such modules and proves ring closure. The characteristic polynomial of multiplication by an integral $x$ on the field has integral coefficients, since its coefficients are rational symmetric functions of the integral conjugates, with repetitions allowed. The converse follows from the monic equation. This also verifies the test in the example program, lines 181–289, which interpolates $\det(tI-M_x)$ from $d+1$ samples. Using row vectors transposes the conventional action and preserves trace and determinant.

For the power order $A$ the trace matrix $G$ has nonzero determinant equal to the square of the embedding determinant. Its sign can be negative. Set $b=|\det G|$ and work with
$$
 A\subseteq\mathcal O_K\subseteq G^{-1}\mathbb Z^d\subseteq b^{-1}A.
$$
The middle inclusion uses the integrality of $\operatorname{Tr}(xy)$ for $x\in\mathcal O_K$, $y\in A$. The final inclusion is Cramer's rule. Test each of the $b^d$ cosets using representatives $v/b$, $0\le v_i<b$. The preliminary filter $Gv=0\bmod b$ cannot discard an integer. Integrality is constant on each coset. To recover a basis of $b\mathcal O_K$ in power coordinates, in each slice of zero earlier coordinates choose the least positive pivot and reduce later coordinates modulo $b$. This is possible since $b e_j$ belongs to the lattice for every $j$. If the least pivot is $b$, that very vector is available. Dividing the corresponding coordinate of any other vector in the slice by the pivot and subtracting a multiple of the pivot row shows that any positive remainder contradicts minimality. Successive subtractions prove generation. Nonzero triangular pivots give independence. Dividing by $b$ now yields the integral basis. The discriminant used in $B$ is the absolute trace determinant on that basis. As a cross-check one must have $b=D[\mathcal O_K:A]^2$.

**Ideal counts.** An additive subgroup $I$ of index $n$ in $\mathcal O_K$ contains $n\mathcal O_K$ since its quotient group has order $n$. Its image in the group of $n^d$ residue vectors has size $n^{d-1}$. Stability under all integral basis multiplication matrices is equivalent by additivity to stability under every integer of the field. Taking inverse images gives each integral ideal of that index exactly once. The quotient at $n=1$ gives the sole unit ideal. At any $n>0$ the lifted subgroup contains a nonzero integer, so the zero ideal never enters. Exhaustive subsets up to $2^{n^d}$ suffice. The alternate enumeration at program lines 294–346 uses a triangular row lattice of determinant $n$. Least positive pivots followed by reduction modulo the pivot below each upper entry give a unique such matrix. For uniqueness, at the first differing later coordinate of two rows the difference must be a multiple of the corresponding pivot but has absolute value below that pivot. The images modulo $n$ thus exhaust exactly the subgroups of the specified index. The number of diagonal and off-diagonal choices is bounded by $n^{d+d(d-1)/2}$.

The use of these counts by `an:euler` and `an:abs` requires the prime norm rules, §3 lines 182–238 and 278–303. For a prime $P$ the shortest-product argument supplies an element of $P^{-1}$ outside $\mathcal O_K$. If $PP^{-1}=P$ it would preserve the nonzero integral lattice $P$, contrary to the determinant criterion. This gives inversion and factorization by decreasing index. For $I\ne0$ an element product from $I I^{-1}$ can be made one modulo $P$, giving $I/PI\simeq\mathcal O_K/P$ and the norm rule. In particular from the factorization of $p\mathcal O_K$ and its index $p^d$ one already gets $\sum_{P\mid p}e_P f_P=d$ over $\mathbb Q$. Isomorphisms preserve integrality and ideal indices, so changing the generator of the same field does not change the zeta series or its continuation. The [field review](reciprocity-input.md), ER-RI05–07, covers the additional local, Galois and unit inputs.

## ER-ST04. Analytic inputs and the explicit disk

**Continuation.** I checked the trivial character specialization at §4 lines 20–34, 93–116, 134–246, 248–408 and 412–460 against the normalizations in §1. With unit modulus the support is empty, $\omega(0)=1$, real parities vanish and no Euler factors are removed. The ideal factorization gives
$$
 \sum_{n\ge1}a_n n^{-\sigma}\le\zeta_{\mathbb Q}(\sigma)^d
       \le (1+1/(\sigma-1))^d\quad(\sigma>1).
$$
For finite products use at most $d$ primes above $p$ and norm at least $p$. Passage to the positive series uses increasing partial sums. The margin bound at §4 lines 112–116 gives uniform convergence on closed half-planes strictly to the right of one, also for coefficient extraction on any sufficiently small disk about $2+iT$.

In the Mellin integral $V(y)=t/N\mathfrak b$ and the unit translates contribute the order $w_K$ of the unit-logarithm kernel. The Jacobian on the zero-dimensional hyperplane when there is one infinite place has mass $1/d$, so the same formula applies to $\mathbb Q$ and to imaginary quadratic fields. The two constant terms are $B_0=R_K h_K$ and $B_1=R_K h_K/\sqrt D$. The pole at zero in `an:split` cancels against the reciprocal gamma product, of order $r_1+r_2\ge1$ there. At one the surviving residue is $2^{r_1+r_2} B_1/(w_K G_0(1))>0$. Both residual integrals are entire by the stated exponential majorants, and the reciprocal gamma product has the stated bound from its converging product. This supplies $\log^+|H(s)|\le C_K(1+|s|)^2$, including at the removable points by maximum modulus. With the dual lattice of norm $1/(D N\mathfrak b)$ the reciprocal scale is $1/(Dt)$. Replacing $t$ by $t/\sqrt D$ gives the factor $D^{s/2}$ in `an:functional`. See also ER-RI08 for the lattice, gamma and tiling checks. Neither the continuation nor the following calculation uses a restriction on strip zeros.

**The constants.** In §4 lines 462–500, at $s=-1/2+it$ we have $1-s=2+\bar s$. The gamma ratios have moduli $|s|/(2\pi)$ and $|s(s+1)|/(2\pi)^2$ per real and complex place respectively. These use the recurrence with the arguments $s/2$ and $s$ of $\Gamma$, and the absolute discriminant contributes $D$ exactly. The reflected ideal series at real part $3/2$ has modulus at most $3^d$. Since $|s|,|s+1|\le|s+2|$ there and $|s-1|\le|s+2|$ for $\Re s\ge-1/2$, the quotient $H(s)/(s+2)^{d+1}$ is bounded by $D3^d$ on both vertical sides of the strip ending at $3/2$. The denominator has no zero in this closed strip.

For $-1/2\le x\le3/2$ we have
$$
 \Re (x+it)^4=(t^2-3x^2)^2-8x^4\ge-81/2>-41 .
$$
The left side is at least $t^4/2$ for $|t|\ge6$. For any positive rational $\varepsilon$ the extra factor $\exp(-\varepsilon s^4)$ therefore drives both horizontal bounds below one on sufficiently tall rectangles. The threshold depends on the field and $\varepsilon$, which have already been fixed. Maximum modulus and then $\varepsilon\downarrow0$ at a fixed point give the same $D3^d$ throughout. To the right use the series directly with $|s+2|\ge1$. The full disk of radius $9/4$ about $c=2+iT$ has left extremity $-1/4$ and $|s+2|\le4+|T|+9/4<7+|T|$. This proves exactly the rational bound $B$ of §1. The unspecified growth constant has disappeared from the evaluator.


## ER-ST05. Distinguishing a bad disk from a point of positive order

**Error before translation.** In §1 lines 35–75 and §5 lines 12–54, put $\ell_n=\log n$. For $1\le n\le L^4$, $0\le x_n<1$. The omitted integral is
$$
 2\int_0^{x_n}\frac{t^{2U}}{1-t^2}\,dt
 \le \frac{2x_n^{2U+1}}{(2U+1)(1-x_n^2)}=b_n .
$$
The phase changes by at most $|T|b_n$ between $u_n$ and $\ell_n$. The modulus of $e^{-iTt}$ is one for real $t$, so the integral remainder after $V$ terms of its Taylor expansion at zero has modulus at most $(|T|u_n)^V/V!$ even when the last retained term is large. Splitting the product difference using the **true** phase at $\ell_n$ gives
$$
 |\ell_n^j e^{-iT\ell_n}-u_n^j e_n|
 \le (\ell_n^j-u_n^j)+u_n^j\eta_n
 \le (u_n+b_n)^j-u_n^j+u_n^j\eta_n .
$$
This argument avoids a bound on $|e_n|$ by one. At $j=0$ the difference of powers is zero. At $n=1$ the finite phase is one and the logarithm, its error and the phase error all vanish. At $T=0$ the finite phase is exactly one for all $V\ge1$, and conjugating a negative $T$ only conjugates the coefficients.

For the omitted coefficients use the single $j$th term of the positive exponential series at $(\log n)/4$. Then
$$
 \sum_{n>L^4} \frac{a_n(\log n)^j}{j! n^2}
 \le 4^j\sum_{n>L^4} a_n n^{-3/2}n^{-1/4}
 \le 4^j3^d/L.
$$
The actual coefficients of $\zeta_K$ at $c$ are given by the differentiated series there. It suffices to use a small circle in $\Re s>1$ for this fact. The coefficient error after multiplication by $s-1$ is bounded by $(1+|T|)b'_j+b'_{j-1}$. The polynomial stops at $J$, so the term containing $w_J(s-c)^{J+1}$ from a full product is **omitted** and belongs to no finite coefficient comparison. The true $H$-tail from degree $J+1$ on the disk of radius two is bounded by
$$
 B\sum_{j>J}(8/9)^j=9B(8/9)^{J+1}.
$$
Here it matters that the series on the larger disk is the series for the entire $H$, as the disk would include the zeta pole for some $T$. Thus `ze:approx` holds, with the finite coefficient errors summed with weights $2^j$. Translation uses $s-c=(s-y)+(a-2)$ with no imaginary displacement, since the same $T$ is used in $c$ and $y$. The example program lines 352–443 implement these exact formulas.

**Soundness.** For $|s-y|\le r$ the distance to $c$ is at most $2-a+r<2$. Its real part is strictly inside one of the two components of $(0,1)\setminus\{1/2\}$ by the three strict bounds on $r$. The coordinate norms satisfy $|z|_\infty\le |z|\le |z|_1$. A successful comparison forces $p_k\ne0$ and on the boundary gives
$$
 |H(s)-p_k(s-y)^k|\le E+\sum_{j\ne k}|p_j|_1 r^j
 < |p_k|_\infty r^k\le |p_k(s-y)^k|.
$$
The monomial has exactly $k\ge1$ zeros counted with multiplicity. Section 2 lines 465–581 gives the same count for $H$. In detail the boundary bound gives a common positive lower bound on the modulus for the straight interpolation of these two functions. The integral of the logarithmic derivative divided by $2\pi i$ is the sum of the orders of its zeros by the local expansion and residue argument there. It changes by less than $1/2$ across sufficiently short steps in the interpolation parameter. On a mesh, induction compares integer values of the integrals, forcing equality. The coefficient and boundary function estimates are on given tables. A finite list of zeros in a closed disk can be chosen without an induction over arbitrary analytic functions. Around every point, isolation or nonvanishing yields a rational box containing at most one zero in its closure. The test excludes two zeros separated by at least $2^{-j}$ for each $j$ by the compact test on pairs. A finite subcover, a point from each nonempty intersection with the zero set, and deletion of duplicates give the list. This permits the orders of all the zeros to be read by number searches on one coefficient table. In particular a bad record yields a named zero in the model, without a hypothesis that the zero was computable externally.

**Completeness even at arbitrarily high multiplicity.** Conversely, §5 lines 65–105 starts from a zero $\rho$ of $H$ in either allowed open half-strip. The series gives $H(2)>0$ from $a_1=1$. The identity principle of §2 lines 512–523 gives a first nonzero coefficient at $\rho$ of some order $k\ge1$. This includes internally unbounded choices of $k$. For example take $M\ge1$ bounding $|H|$ on the closed unit disk around $\rho$, $b=|h_k(\rho)|_\infty>0$. For $0<r<1/2$ the sum over $j>k$ in the one-norm is at most $2\sqrt2 M r^{k+1}$. Taking $r<b/(8M)$ gives a strict margin over this sum. Also take $4r$ smaller than the distance in real part to each of $0,1/2,1$. These requirements admit a positive rational $r$ even when the clearance is less than every ordinary positive rational in an arithmetic model. The positive numbers there still admit positive rational lower bounds in the model. The coefficient functions vary continuously by the circle formula. For centers within $r$ of $\rho$, their circles of radius $2r$ lie in one compact disk with a common bound, giving a summable majorant after multiplication by $r^j$. The strict margin persists in a neighborhood. Select a rational complex $y=a+iT$ there with $2r$ strictly below all three clearance bounds and with a rational margin $\gamma>0$.

Now fix this $T$. Make $E<\gamma/5$ by the following order, assigning a positive fraction of the tolerance to each contribution.

1. Take $J\ge k$ large for the true analytic tail.
2. With all the finitely many weights fixed, take $L$ large for the omitted ideal sums proportional to $1/L$.
3. The remaining sums now have a fixed finite list of $n$ and $j$. Take $U$ large for the logarithm contribution, including the $|T|b_n$ term. One uniform majorant uses $u_n\le\ell_n\le\log(L^4)$ and, once $b_n\le1$, $(u_n+b_n)^j-u_n^j\le j(\log(L^4)+1)^{j-1} b_n$ for $j\ge1$.
4. Take $V$ large for the exponential remainders. The successive ratios are bounded by $1/2$ after $V>2|T|\log(L^4)$. The zero logarithm case is exact.

These choices use ordinary number thresholds through the fixed tables. This proves existence of a record and places no extra search inside the primitive recursive predicate. On the circle $|s-y|=2r$ the bound `ze:approx` applies by $2-a+2r<2$. Put $p_j=0$ for $j>J$. Cauchy at $y$ gives
$$
 \sum_{j\ge0}|h_j(y)-p_j|_1 r^j
 \le \sqrt2 E\sum_{j\ge0}2^{-j}=2\sqrt2 E.
$$
The loss of the $k$th term in the maximum norm is covered by the one-norm error in this same sum. Thus the net strict margin in `st:test` is at least $\gamma-(1+2\sqrt2)E>0$. Choosing a zero close to a boundary can make the needed parameters arbitrarily large, with no excluded positive distances. Exact contact with a boundary is disallowed. There is no simplicity, separation or uniform distance assumption.

A positive test certifies a **total count**. The polynomial $(s-y)^2-r^2/4$ with error zero passes for $k=2$ and has two simple zeros in the disk. This distinguishes the forward inference from the reverse inference for a multiple zero at one point. Revised introduction lines 38–42 make this distinction explicit. The revised proposition `ze:exact` lines 3–9 ties the first component of the bad record to the specified $f$. The reverse proof kept that very $f$ throughout. No unrelated field may witness an existential quantifier in this field-by-field equivalence.


## ER-ST06. Matching the implications in §15

The first review was on the §15 hash in ER-ST01, [§12 after c2](../drafts/assembly/assembly-02.tex), SHA-256 `68de7118668692f2a426f463c883a561fe33bfda99f2f240d5c7fba38df6d5a9`, and [§13 after c2](../drafts/reflection/post-c2.tex), SHA-256 `8fe0596ecdcfa720f10669b697a8df08fb01dc9b901dda4a72c04dd61ffdd935`. In a subsequent pass I compared the versions making $q\ge10000$ explicit. The following digests bind this latter pass and the additional interfaces read.

| Text | SHA-256 |
|---|---|
| [§6](../drafts/reciprocity/clarifications.tex) | `817342c3fa1084918c82ad965f39aa213cfae3ffd99704a807f1883bdc1e5795` |
| [§7](../drafts/primes/02-primes.tex) | `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b` |
| [§8](../drafts/prices/prices-03.tex) | `9b0a5c4c4c26a7a64ca04bac9ef723a5a313f056f1e7b509bcc4a2566ff5b105` |
| [§9](../drafts/admissible/post-c2.tex) | `a321bd5639c4f511303aeb99660b96766868a2b795b4328de515ed2a6dd40186` |
| [§11](../drafts/upper/post-c2.tex) | `68378e455b5aa3d06ca1a7c05737d5f7e256702772f472bdfa9d7597654f2f7f` |
| [§12 revised](../drafts/assembly/fixed-q.tex) | `20169cd75c8d8befa1b11c19532b94337ce8a203448aa97c8776900ee35ebfb0` |
| [§13 revised](../drafts/reflection/fixed-q.tex) | `a98faef42c28b27497f48f70f7463d843d60173431bf13e814a0f41bcac51fca` |
| [§14](../drafts/digits/digits-02.tex) | `fac891a0a85b43aa22433520314e0f5a4784ffbf54ff762edf361ec60caa7bba` |
| [§15 revised](../drafts/conclusion/fixed-q.tex) | `d92667b98a997caffb55c85069c24ed6f7aca6d5387c3a4a6e5c396a84e0f44b` |

**Descent.** Section 15 lines 4–13 uses the forward implication at the actual record inside an expansion of a countermodel of the number sentence. If the latter sentence were unprovable, its negation could be added consistently to PA. Section 2 lines 46–133 supplies a countable model by the ordinary witness construction, then an elementary chain realizing the specified effectively listed types over fixed finite tuples of number parameters. The full diagram of each preceding stage can be retained since a finite part of the new conditions is separately satisfiable for each new constant, with no cross conditions. The union realizes the required types by elementarity. In that model tables are exactly the arithmetically definable relations with parameters. For a fixed arithmetic relation $R(i,U)$, absence of an ordinary finite list of definitions covering all required $i$ would make the domain condition together with the failures of each proposed formula, universally over its number parameters, an effectively listed finitely satisfiable type. Realizing it contradicts individual existence. Thus a finite list and least number witnesses give the single table in `fo:uniform`. This argument concerns the existence of suitable expansions in ordinary logic. It does not assume every number model has this uniformity property. The final statement about numbers is unchanged in the elementary extension. Compare the earlier [transfer audit](transfer-audit.md), ER-TR02–04, for its own historical versions.

The field, all five size integers and the ordinate can be nonstandard. The disk proof uses comparison and integration on supplied tables and number induction. It never selects a sequence of approximating **zero tests** on the assumption that all are already correct. In particular it suffices here to obtain a single zero of the particular field, to which the implication in `pr:target` applies. The converse at the end of §15 identifies the scope of the number statement.

**From that field to the fixed prime.** In §7 lines 140–233, at a strip point the removed finite Euler factors are nonzero. The cyclic restriction formula expresses $\Theta_\rho(g)$ as a finite character sum of nonnegative orders whose sum is $m_K(\rho)$. Thus $|\Theta_\rho(g)|\le m_K(\rho)$. Averaging on the subgroup fixing the input field gives its zeta order by `pr:transfer`. A positive order therefore survives in the normal closure $K$, with its own degree $d$. Reflection replaces a left-hand zero by a right-hand one if necessary. The real case is included. For a real strip zero the sum of the class residues with class-size weights is zero by the alternating series for $\mathbb Q$ at §4 lines 554–561, and the identity term is strictly negative. Some class gives positive residue. For a nonreal pair the identity residue is nonzero. Section 7 lines 367–423 selects $K,\delta,h$ before $q$, as promised at lines 80–102. The [prime review](prime-gain-referee.md), ER-PG04–10, checks the distinct and conjugate rates, the bands and their consumers. Multiplicities in the analytic calculation are in the residues even though the distinct zeros in a rectangle are listed once.

By `rc:principal`, §6 lines 11–26, the unit modulus with no sign condition and identity class in `an:ray-density` supplies an unbounded choice of unramified degree-one primes generated by $\alpha$. Normality gives complete splitting. Thus $\mathcal O_K/(\alpha)=\mathbb F_q$ and $\mathbb Z/q^j\mathbb Z\simeq\mathcal O_K/(\alpha^j)$ by intersection and cardinality in `pr:digits`. The chosen $q$ and $\alpha$ persist through the argument. The primes $p$ of the tag test need not split. The class of $h^{-1}$ gives $h(x)^p=x$ after reduction at precisely the required places. A class of $h$ in place of its inverse would generally be insufficient.

**The fixed cutoff.** The revised §15 lines 19–25 now invoke the explicit lower bound at revised §13 lines 78–86 and §14 lines 3–10. At §13 lines 890–919 one may choose $B$ tending to infinity uniformly over positions, since $R=m^{100}$ in the first range and $R\ge(\log m)^{20}$ in the second. The regularity exponent controls $C_0$, which can be taken after the bands. Among the later comparisons, the high-seed ratios at lines 1125–1135 have slack of order $1/q$ about $1/q$ and a bin error $O(B^{-50})$. The probe intervals at lines 1365–1401 use $q>1$ and shrinking endpoint losses. At line 1696 the comparison $4qk\sigma<\zeta$ follows from $k\le B$, $\sigma=B^{-45}$ and $\zeta=B^{-40}$ for any fixed $q$. In §14 lines 60–74, 530–551 and 955–966 the local letters $a,b$ satisfy $b=100a$ and $s_v=d_v a/8$. The lower endpoint of $l[a/4,4b]$ is at least $2s_v$, the upper at most $8d_v b=6400s_v$. Thus $q\ge10000$ gives strict inclusion in $(s_v,q s_v)$ independently of the chosen bands and leaves room at both endpoints. These uses agree with the revised §§12 and 15. No prime with a lower bound depending on bands already formed from that same prime is required.

**One family and the same normalization.** For $1/2-\delta=A_0/B_0$ use positive integer parameters $t$ with $X=q^{B_0t}$, $m=q^{A_0t}$. This is the sequence in `pr:target` with $B=16$ for regularity and with simultaneous prime gain for every dilation in its band. The strict margin in §7 lines 720–755 yields a number search at each late scale and one table of bands. The inner pressure parameter of §11 lines 23–31 is separate from this $t$.

Fix the single geometric price $H$ of §8 lines 369–386 for all further fields, and one admissible local price at $(\alpha)$ and its residue price $J$ from lines 501–521. This $H$ is unrelated to the analytic function in §1. The choice in §9 lines 3–13 is retained on both sides of the final comparison. In §9 lines 27–64, the exact integral output values are basis labels. Reducing the array entries at $(\alpha)$ does not identify distinct basis labels. The definition subtracts the entire low allowance before dividing by $n\ge1$. Section 12 lines 189–258 brings the three position choices to a common lane count by independent products, and lines 261–294 recover $Y_0$ from the output modulo $\alpha^m$ and $Y_1$ by exact subtraction and division. This verifies the need for the integral addresses. At lines 326–355 the tag calculation applies $h$ to the integral identity before reduction. It needs no preservation of $(\alpha)$ by $h$. The angular allowance is at most $nNm^{1+10\xi}\le nm^{2+12\xi}$, within §9 line 93. The direction data are included before the universal tag implication, as required in §9 lines 266–327. The family supplied by `as:construction` is therefore of exactly the stated kind in `up:bound`.

At §12 lines 516–529 the full low sum is subtracted. Dividing by the same positive $n$ in `up:result` gives the upper estimate $o(1)$ regardless of variation of $n$. The lower errors contributed by `as:errors` have size $O(Nm^{-50}+N^{-9}+L_*^{-9})=o(1)$, as the three lengths are bounded by $N,N,L_*$ and $R_i^{-1/2}$ is respectively $m^{-50},O(N^{-10}),O(L_*^{-10})$. Also $N(I_F-\Delta)=o(1)$ by §12 lines 163–187, and $\log|\mathcal C|=o(A)$ by lines 296–324. The lower estimate is therefore $A\Delta\log(q)/100-o(A)$. Here $\Delta=(3/\sqrt{10}-2/\sqrt5)/2$ is positive because $9/10>4/5$. For $A=\lfloor\sqrt{\log m}\rfloor$ the lower estimate eventually exceeds one. More explicitly require the error divided by $A$ below half the fixed positive coefficient and then $A$ larger than twice its reciprocal. The upper estimate is below one eventually as well. Taking the maximum of the two resulting number thresholds suffices. No limit of $n$ or uniformity across changing choices of $q$, prices or field degree is needed. This is the contradiction required in §15 lines 50–71.


## ER-ST07. Reproducible adversarial examples

I read the [historical JSON program](../../zero_test.py), SHA-256 `24b7484d0c93d473a5f0efbdbed42fc31aef43c3133766b44dd081d4d8b6def7`, and the [continuation example program](check_zero.py), SHA-256 `efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1`. The [historical invocation](../../COMPUTATIONS.md) is on valid JSON with unique keys. The continuation program uses the revised natural-number syntax. The former's root bound search for a divisor and Newton relations for integrality are alternatives to the interpolation calculations in ER-ST03. For the latter comparison, differentiate $\prod_i(1-\sigma_i(x)t)$ as a formal series. Its logarithmic derivative has coefficients $-\operatorname{Tr}(x^{j+1})$ at degree $j$. Multiplication by the product and comparison of coefficients give exactly the old recursion through degree $d$. The triangular ideal lattices can be tested for multiplicative stability on their generating rows or on all elements of their images modulo $n$. These are equivalent since the lattice contains $n\mathcal O_K$. For the remaining arithmetic, compare the historical lines 196–269 with the new lines 352–452. The omission of summands of weight zero has no effect.

With CPython 3.9.6 and standard library only I reran the following from the continuation folder, using the corresponding copies of the files.

```sh
python3 -B -E -X utf8 ../zero_test.py --self-test
python3 -B -E -X utf8 checks/check_zero.py
```

Both passed. The SHA-256 digests of the UTF-8 outputs with LF endings were respectively `3136223a3d6d5e333836a765f7d8425ba0f53f6880087f70af72f71e4e3974d5` and `f13a45eb9619ec9d899a97424e794aa3e4381986e8804243d4fab9ba093a1435`. The latter agrees verbatim with [ER-ZT07](zero-tests.md), including the computed quadratic code digest and the exact error fraction. See [ER-SP02–04](seed-primes.md) for the earlier cross-comparison. In addition I ran the following check with the same interpreter. The Python input including final LF has SHA-256 `17032116cd689df981d9c0058bf260a1416e9e5c852150e9532c93070b7f2d5e`.

```sh
python3 -B -E -X utf8 - <<'PY'
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

path = Path("checks/check_zero.py")
if sha256(path.read_bytes()).hexdigest() != "efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1":
    raise ValueError("changed test program")
z = SimpleNamespace(**run_path(str(path)))

f = (36, 0, 1)
ring = z.integer_ring(f)
z.check((ring.modulus, ring.D) == (144, 4), "discriminants")
z.check(ring.accepted == tuple((0, 24*j) for j in range(6)), "index six")
counts = tuple(len(z.ideals(n, ring.times_basis)) for n in range(1, 17))
z.check(counts == (1,1,0,1,2,0,0,1,1,2,0,0,2,0,0,1), "Gaussian norms")
old = tuple(z.multiplication_matrix(e, f) for e in z.unit_rows(2))
z.check(len(z.ideals(3, old)) == 1 and counts[2] == 0, "old order")
print("Index-six presentation", ring.modulus, ring.D, len(ring.accepted), counts)
tests = [((0, 1), True), ((-2, 0, 0, 0, 0, 1), True),
         ((0, -6, 11, -6, 1), False), ((4, 0, 4, 0, 1), False)]
for g, expected in tests:
    z.check(z.irreducible(g) == expected, "interpolation")
print("Polynomial controls", len(tests))

h = Q(1, 2**25)
for a in (h, 1-h, Q(1,2)+h, Q(1,2)-h):
    rec = z.RATIONAL._replace(a=a, T=Q(-2**25), r=h/2)
    z.check(z.decode(z.encode(rec)) == rec, "near edge")
    try:
        z.decode(z.encode(rec._replace(r=h)))
    except z.Malformed:
        pass
    else:
        raise AssertionError("touching edge")
print("Strict disks and tangent rejections", 4, 4)

r = Q(1,32)
def cmp(p, k, E=0):
    return z.strict(*z.sides(p, r, k, E))
p = (z.ZERO,)*4 + ((Q(3), Q(-4)), z.ONE)
shifted = z.translate(p, r/64)
z.check(cmp(shifted, 4, r**4) and not cmp(shifted, 3, r**4), "shifted order")
for c, expected in [(r**2/4, True), (r**2, False), (4*r**2, False)]:
    z.check(cmp(((-c, 0), z.ZERO, z.ONE), 2) == expected, "pair of roots")
print("Synthetic comparisons passed")
PY
```

The output has SHA-256 `3d2bc4d8d9af639ed047ffed2cac66d48a4a424d5f6574ecdbd938f4cf5c7237`.

```text
Index-six presentation 144 4 6 (1, 1, 0, 1, 2, 0, 0, 1, 1, 2, 0, 0, 2, 0, 0, 1)
Polynomial controls 4
Strict disks and tangent rejections 4 4
Synthetic comparisons passed
```

* For $f=t^2+36$, the generator is $6i$. An element $a+bi$ with rational $a,b$ is integral precisely for $a,b\in\mathbb Z$. Indeed the trace and norm give $2a\in\mathbb Z$, $a^2+b^2\in\mathbb Z$, hence $2b\in\mathbb Z$ since its square is integral. Squares modulo four then force $2a$ and $2b$ both even. Thus the order has index six in $\mathbb Z[i]$, its absolute discriminant is $144$ and the field's is $4$. The six cosets have representatives $(0,24j)/144$ in the input coordinates. The input order alone gives one ideal of index three since $t^2+36$ has just the root zero modulo three. The full ring gives none since $t^2+1$ has no root there. Through index sixteen, $2$ is ramified, $5,13$ split and $3,7,11$ are inert, as can be read from $t^2+1$ modulo these primes. Together with ideal factorization this gives the printed counts.
* The four polynomials include degree one, $t^5-2$ (its proper monic factors would both reduce to powers of $t$ modulo two, forcing its constant divisible by four), the maximum possible number of distinct integer roots for degree four, and a square of an irreducible quadratic.
* The disk examples only test the initial restrictions. For $h=2^{-25}$ at $a=h,1-h,1/2+h,1/2-h$ and $T=-2^{25}$ the radius $h/2$ is legal and $h$ touches a forbidden vertical line. Both halves and both outer edges enter.
* For the synthetic polynomial $(3-4i)z^4+z^5$ the translated center is $r/64$ from the order-four zero. With $r=1/32$ and allowance $r^4$, the fourth coordinate-norm term dominates. Indeed after division by $r^4$ its maximum norm is $4$ and the sum of the other one-norm terms plus the allowance is at most $1+7((65/64)^4-1)+r(65/64)^5<4$. The cubic term cannot dominate. For $z^2-c$, $c=r^2/4,r^2,4r^2$ tests respectively two simple interior zeros, boundary equality, and two exterior zeros. These are tests of a comparator with supplied coefficients. They are not records exhibiting any zeta zero.

No extrapolation from these computations is needed. The example evaluator is exhaustive on its small inputs and subject to the resources of the interpreter. The universal assertions use the mathematical algorithms and estimates above.

## ER-ST08. Findings

I raised three scope issues on the c2 wording. They are resolved in the revised sources of ER-ST01. The positive denominator and the five positive parameters have explicit encodings, the existential equivalence fixes the actual first field component, and the introduction distinguishes a certificate obtained from a multiple zero from a certificate determining a disk's total multiplicity. The numerical formulas and the proof of `ze:approx` are unchanged. The fixed-$q$ edits in ER-ST06 make the cutoff independent of the bands and preserve the common family needed in §15. I find no further field, coding, multiplicity, boundary or final application gap in the reviewed scope. This verdict concerns these applications, with the other estimates taken as stated in their own sections. It does not certify the full argument or supply a formalized derivation.

