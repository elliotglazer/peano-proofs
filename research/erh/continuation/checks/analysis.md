# Ray characters and Dedekind zeta functions

## AN01. Scope and versions

Section author check, 16 December 2026. I checked the local analytic argument in the following texts. This is an arithmetic paper proof. The TeX compilation is a layout check. There is no essential machine calculation or formal proof dependency.

| Text | SHA-256 |
|---|---|
| `analysis.tex` | `28ffce96696089859693a1d33a5c09af7a47e6fe42dec11181ecc236cbff4240` |
| `notes/analysis.md` | `1cb4a45ef261ec9c3ea23114b13d64ac66d8aca07ccc819f2059834fb32c7180` |
| `notes/analysis-extra.md` | `e88147bba03406ef776dd8f704166b17b80c2ac43ed78be1960a50626bce1efd` |
| `foundations.tex` through *Holomorphic functions and counting zeros* | `b61b2a06ded625e2b6c5c3a5b7ef8533878260c6f01935ef22b71e2a9e8b8413` |
| `primes.tex` draft, uses in *Cyclic restriction and transfer of zeros*, *Fixed intervals at small dilations* and *A Gaussian sum at finite height* | `602bb65d0db27d7b7b71866d9b6b18b3a34a7b06e43d07a853f6f1beb4487623` |

The field arithmetic, reciprocity and numerical-test sections enter through the interfaces below. The assembled verification follows separately. Line numbers refer to `analysis.tex` unless qualified otherwise.

## AN02. Sources and trust boundary

The comparison target is [the 11 December ERH manuscript, §3, lines 1718–1873](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1718-L1873), SHA-256 `7231eac3da04b6f8792231b635667fc9b011441e90845778a89990e4068f2916`. The numerical estimate was requested in `zero-test.md` of the earlier ERH research notes, SHA-256 `b6dedb54c3f4c197840585852cfff24fdbab95a7ce0ea8a3e680e4ffcb5cfaa4`. Method references in the same pinned source collection include the following files.

* [Poisson, lines 115–134](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/Poisson.lean#L115-L134) and [Functional, lines 309–375](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/Functional.lean#L309-L375) motivate the duality and continuation. Here each ideal is a full Euclidean lattice and all finite conditions are imposed in residue rings. No enumeration of general adelic test functions is needed.
* [Standard, lines 132–180](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/Standard.lean#L132-L180) includes a complex multiplicative measure constant. Our radial integration uses $dy/y$ on positive scalings, with the factor $1/2$ at each place explicit in `an:mellin`. The constant cancels in the reflection.
* [Nonvanishing, lines 20–154](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/Nonvanishing.lean#L20-L154) groups character powers. [Principal, lines 27–65](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/Principal.lean#L27-L65) uses orthogonality to obtain principal primes. Both arguments below are proved on the ideal series.

These are methodological comparisons. The proof uses no theorem from a preprint or from compiled software as an assumption.

## AN03. Fields, lattices and uniformity

*The series and their finite data*, lines 14–126. The field input consists of an integral basis, ideal arithmetic with Chinese remainders and local degrees, weak approximation, ordinary ideal classes, and generators and the logarithmic lattice of units. For each $\mathfrak a$ choose nonzero residues in $\mathfrak a/\mathfrak p\mathfrak a$ simultaneously for the primes of the modulus, obtaining a representative of the inverse class coprime to the modulus. The quotient by unit images accounts exactly for the remaining residues and signs. Character extensions on a cyclic enlargement of order $b$ use $b$ possible lifts. The induction is on numerical exponent tables. All derivative series are dominated by an ideal series with strictly smaller abscissa still greater than one.

*Fourier summation and the Mellin factors*, lines 128–240. The analytic inputs are the integration, Gaussian, Fourier and holomorphic calculations of `fo:calculus`, `fo:fourier` and `fo:complex`. The sign of the second real component of a complex trace frequency is reversed, and the factor two in complex area compensates exactly for passage to real and imaginary embedding coordinates. The inverse trace Gram matrix gives the dual covolume. The absolute convergence proof uses the least stretch of a lattice basis and the count $(2j+1)^d$ at radius $j$, with a summable ratio bound on the tail. In the gamma product split at $2R$ and bound the tail logarithms absolutely. This simultaneously verifies that all poles are simple, that there are no gamma zeros and that the reciprocal has log upper bound $O(R\log(2+R))$.

## AN04. Continuation and reflection

*The average over units*, lines 241–401, and *Reflection and the explicit disk*, lines 403–493. Reindexing by a unit preserves each theta term after multiplication by its residue character and real sign. Unfolding counts the kernel of the logarithm map with multiplicity $w_K$ even for one archimedean place, where $R_K=1/d$. Each orbit tiling is evaluated first with the absolute Gaussian. Positive truncations are cofinal and dominated by the ideal series. For $t$ near zero the dual zero mode survives exactly for trivial residue character and zero parity. Summing over ordinary classes removes the remaining constant for every nontrivial character. The zero input at infinity is present only when $\mathfrak m=\mathcal O$ and parity is zero. Thus the pole at zero in the Mellin expression is removed by the reciprocal gamma product. The residue at one is strictly positive in the principal case. On compact sets the substitution $v=t^{2/d}$ turns both tails into ordinary exponential majorants. One sequence of table definitions supplies all such integrals, including when the degree and modulus vary along the input list.

In the untwisted case duality sends $t$ to $1/(Dt)$. The centered scale therefore uses $\sqrt D$. The rational correction $1/(s-1)-1/s$ is invariant under $s\mapsto1-s$. On $\Re s=-1/2$ recurrence at $1-s=2+\bar s$ supplies the factors $|s|/(2\pi)$ and $|s(s+1)|/(2\pi)^2$. The quartic multiplier on the full strip costs at most $\exp(41\varepsilon)$ on the sides and gives a bound tending to zero on the horizontal edges in the maximum modulus argument. The disk bound thus has exactly the computable constant of the earlier numerical note.

## AN05. Nonvanishing, density and required scope

Lines 495–607. Keep a common finite deletion in the product of all powers of a nonprincipal character. The single possible pole at one would be cancelled by an assumed zero. Positivity permits retaining finitely many integer norms in the entire Taylor sum at zero evaluated from center two. Even one prime outside the modulus produces infinitely many nonzero integer coefficients, a contradiction. At nonzero height the cubic pole in the positivity inequality is dominated by the fourth power of a hypothetical zero. The real interval for rational zeta uses the uniformly convergent paired alternating series. In extracting primes the branch of the Euler logarithm is bounded near one by integrating the bounded derivative from the right. Character orthogonality gives the coefficient $1/h_{\mathfrak m}$, including after restriction to unramified degree-one primes, since higher residue degrees have summable mass and the ramified set is finite. This is the density input for the ray quotient and principal-prime proofs.

**Scope issue and resolution.** The full contour in the pinned preprint crosses the line of real part zero. Extra Euler deletions can introduce zeros on that line. The article's prime calculation keeps a finite rectangle in $\Re s>0$, so the deletions used to pass between all cyclic subfields have no effect on the orders. The maximum and zero-list tests apply on that fixed rectangle by `fo:complex`. The ordinary prime estimate needs just holomorphy after pole removal on compact segments of the one-line. I checked that both procedures use only these inputs. The unused extension `notes/analysis-extra.md`, AX1–5, proves the primitive replacement and the stronger contour bounds separately. No primitive Euler factors at omitted primes are implicit in the article.

## AN06. The numerical record and exactness

Adversarial reading of the field, test and continuation interfaces. Line numbers in this entry refer to the individual sections at these versions.

| Section | SHA-256 |
|---|---|
| `statement.tex` | `20b309bf989b878d31bd39f38ddce880b43f8d6e64a3254ae5cdca9b76efa71d` |
| `zero.tex` | `d202aed137c4c356fd5e384ef5bcface71bfde9960fdfebcfd7a2e05ea6b9af3` |
| `fields.tex` | `b55904e795f10004bf3b4457811becb5fbe144e7ed95d9079c825a4b994cf0b6` |
| `foundations.tex` | `becbe86972b6ec703bb8223506262444a507e80791b010f285efc351ce44bec6` |
| `analysis.tex` | `28ffce96696089859693a1d33a5c09af7a47e6fe42dec11181ecc236cbff4240` |
| `baseline/zero-test.md` | `b6dedb54c3f4c197840585852cfff24fdbab95a7ce0ea8a3e680e4ffcb5cfaa4` |

**Bad inputs and encoding.** Definition `st:bad`, lines 20–95, uses exactly the nine entries $f,T,a,r,J,k,L,U,V$. Every numerical condition and every finite sum is specified in the baseline. The comparison in the last line is strict and uses the smaller coordinate norm on the left. Reversing the norms would invalidate the implication to a modulus estimate. Rationals can have repeated presentations. Positive denominators, integral signs and list lengths are decidable by the given pairing and residue scheme in `fo:numbers`. An expansion using primitive recursive notation yields a $\Pi^0_1$ assertion. Equivalently universally exclude an accepting computation with its finite trace, whose correctness is a bounded test using a fixed number of trace components and the list entries of that trace. The ordinary induction proof of totality in `fo:numbers` connects the two presentations. The object quantified over is a number, with no analytic oracle or hidden choice of the size of a search in that number test.

**Uniform field step.** Lines 12–28, 79–92 and 109–177 of `fields.tex` suffice for the field data. Among $2d+1$ candidate integer arguments at least $d+1$ are nonroots. A monic factor has integer coefficients by the content argument, and its values there are signed divisors. Interpolation and polynomial division thus decide the predicate, also for $d=1$. Every coded field admits a monic integral primitive element by the separating polynomial on a finite grid and denominator scaling. Characteristic polynomial integrality is sufficient by the characteristic equation and necessary since the elementary symmetric functions of the conjugates are rational algebraic integers. With $A$ the power order and $b$ the absolute determinant of its trace matrix, $A\subseteq\mathcal O_K\subseteq b^{-1}A$. Test the $b^d$ residue vectors, and find the triangular basis using coordinate ranges from $0$ to $b$, valid also at $b=1$. Use the absolute discriminant on the resulting integral basis for $D$ in `an:disk`. The original order can have larger discriminant. Enumerating subsets of the finite quotient $\mathcal O_K/n\mathcal O_K$ and testing the subgroup condition, index and stability under each integral basis element counts every ideal of index $n$ precisely once. It includes the whole ring at $n=1$. No algebraic-root operation enters this bounded computation. The same class, lattice and unit conventions in `fields.tex` 366–381 and 506–602 give the weak approximation and ordinary class and logarithmic unit inputs of AN03–04.

**Error budget.** Lines 11–47 of `zero.tex` give absolute complex errors. For $x=(n-1)/(n+1)$ the exact omitted integral is $2\int_0^x t^{2U}(1-t^2)^{-1}dt\le b_n$. For $u=u_n$ the exact exponential remainder is
\[
     \frac{(-iT)^V}{(V-1)!}\int_0^u (u-t)^{V-1}e^{-iTt}\,dt ,
\]
by integration by parts and number induction on $V\ge1$. Its modulus bound is $(|T|u)^V/V!$, including $T=0$ and $n=1$. Multiply the difference of logarithmic powers by the true phase of modulus one, then estimate the phase difference at the given approximate power. This order does not need $|e_n|\le1$. The omitted coefficient tail has bound $4^j\sum_{n>L^4} a_n n^{-7/4}\le4^j3^d/L$ by `an:abs` at $3/2$. The shifted product with $s-1$ uses both errors with indices $j,j-1$. Through degree $J$ it is bounded exactly by the sum in `st:error`. The rest of the Taylor series of *the entire function* $H$ at $c$ is bounded by $B\sum_{j>J}(8/9)^j$, giving $9B(8/9)^{J+1}$. This controls in particular the truncation after multiplying by $s-1$. No extra $(J+1)$st term of the approximate polynomial should be included.

**Both directions.** At lines 48–56 the testing disk lies inside $|s-c|\le2$ since $2-a+r<2$. The strict comparison gives $|H-p_k(s-y)^k|<|p_k(s-y)^k|$ on its boundary. The compact zero list, logarithmic derivative count and mesh homotopy in `fo:complex` lines 518–568 give exactly $k$ interior zeros with multiplicity, hence at least one. They lie in the prescribed half-strip and cannot be the pole at $1$. For the converse, lines 58–98 fix a zero of order $k$. Such an order exists by the coefficient-table identity principle and $H(2)>0$. Choosing radius $4r$ inside that half-strip leaves room to choose a rational center nearby. The continuity claim for the weighted coefficient sum holds uniformly by the common bound on circles of radius $2r$ and $\sum 2^{-j}$. First take a strict margin $\gamma$ at that rational center. Then choose $J$, $L$, $U$, $V$ in that order. The two terms depending on $b_n$ go to zero as $U$ grows and $u_n$ stays bounded. With this $U$ the factorial remainder goes to zero by the ratio bound. All maxima for the displayed finite sets are number operations, even for variable $d,J,L$. The full transformed coefficient error including $j>J$ is at most $2\sqrt2 E$ by the larger testing circle, since $2-a+2r<2$. The error in the test including its explicit $E$ is at most $(1+2\sqrt2)E<\gamma$. This proves strict success even for a multiple zero. No assumption about zero separation or a bound on its height entered.

At these versions the proposed relation matches the baseline and both implications follow with the indicated analytic inputs. The proposition concerns legal input polynomials as defined in `fi:codes`. Malformed records already give false by `st:bad`. Explicitly stating this domain, the displayed integral remainder and the equivalent trace quantifier would make the arithmetic interpretation easier to check. These are expository refinements.


## AN07. Branch choice, trace coding and recheck

The Euler logarithm in AN03 and the reciprocal gamma product in AN04 implicitly used the power series for the local logarithm. For full self-containment the following version spells this out. With $A(z)=\sum_{j\ge1}z^j/j$ on $|z|<1$, differentiation gives $(1-z)\exp A(z)=1$. The logarithm $-A(-z)-z$ of $(1+z)e^{-z}$ has modulus at most $2|z|^2$ for $|z|\le1/2$. This proves the tail estimate, also for complex $z$, with no branch ambiguity.

| Text | SHA-256 |
|---|---|
| `analysis.tex` | `335cf0f29b97b11a5d38498297aebfa92a512bf7bc8e2336e73bf6ac2bb89bb0` |
| `statement.tex` | `2d2dea63797b843e096e646de806e64836422c02d7cbad6a5754fc1913585cac` |
| `zero.tex` | `11de1c9305838b7ca0c8eba4c9a195e78909911dadb0dcdafd2f9e716efad818` |
| `primes.tex` | `7f3eed30e00da0895fd08139d25a79097608ec040a0bb504220c060f11a2584b` |
| `reciprocity.tex` | `f61eb78942e1b0ea3a1b235a486e65df8573c85e48528bbbb75b02dbaefaf11d` |

Rechecked the precise uses at these versions. The new formulas at `analysis.tex` 123–132 and 232–234 preserve all bounds and signs in AN03–05. The local logarithm has positive power-series coefficients, giving the expected negative logarithmic derivative series in `primes.tex` 131–158. Its branch on the real half-line near one for a nonprincipal ray character is bounded by integration of its derivative as in `an:ray-density`. Each Euler factor deleted in `primes.tex` 110–129, 365–393 has its new zeros confined to the line of real part zero, outside the rectangle in use. The sign for the real strip case in lines 211–219 uses precisely nonvanishing of rational zeta, and the selected zero in lines 367–371 uses `an:functional` on a Dedekind zeta function. The principal-prime application in `reciprocity.tex` 11–26 takes the ordinary unramified class with no sign condition and absolute degree-one primes. The density calculation at lines 360–407 uses the all-prime form and permits finite omissions. Degree counts and conjugation are consistent with `fi:frob`. This check addresses the analytic dependencies of those sections.

The revised `statement.tex` specifies the residue list parameters and bounded trace interpretation. The choice $b$ positive, divisible by all the listed indices shifted by one, and larger than each item, is always available by the induction in `fo:numbers`. The corrected domain and explicit integral remainder in `zero.tex` lines 4–29 implement the refinements in AN06. The coefficient formula, constants and two radius arguments remain as checked there. No change to the scope or to any numerical inequality results.


## AN08. Source locator correction in the release

The [original note](../history/analysis-original.md.txt) has been retained. Two end lines in AN02 exceeded the lengths of their files. The corrected ranges include the product of character powers through the proof of `L_order_proof` at line 154 and the full principal prime argument from the comment on `frequently_varpi_mem` through line 65. In particular line 40 in the second reference applies orthogonality to the annihilator. The proofs used here are those on ideal series in the paper. Only those two link labels and targets were edited before this entry.
