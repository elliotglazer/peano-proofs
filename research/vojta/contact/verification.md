# Verification record for simultaneous contacts

Author review, 18 December 2026 UTC. This record covers the proof in
[contact.tex](contact.tex), SHA-256
`d25ae37e1657c76cd1b0450a2a5e88b37c00a3a9804a3222ce87ef41f38e6250`.
The theorem is an implication from the internal one-target obstruction,
Witt calculus and lattice lemma in the same project. The arithmetic
record is needed for those inputs. This is a module of the proposed
PA proof. There is no release claim for the assembled argument here,
no independent review and no derivation checked by a proof assistant.

## Claim and conventions

**CO-0.** Theorem `v:co:product`, lines 18–48 and 1083–1138.
For integer $r\ge1$, a list $d_i\ge2$ of length $r$, rationals
$W\ge1$, $0<\delta\le1$, compute $D\ge1$. For each rational
$\sigma>0$ compute $\mu>0,H_0$. For every integer $H\ge H_0$,
rational projective marks distinct within each list of heights
$\le\mu H$, and affine rational $y_i$ of heights $\le WH$,
assume every nonzero integral polynomial of degree $\le D$ and
log coefficient maximum $\le\sigma H$ is nonzero at $y$. Then
$\sum_i(d_i-2)h(y_i)\le R+\delta H$ with one rational prime weight
in $R$ for a contact on any line. Primitivity on both sides and
natural logarithms are used throughout. All parameters, including
length and degree, are variables of one arithmetic argument.

## Claim and application ledger

The proof references are labels within the assembled manuscript.
This table uses `v:co:` as the default prefix for local labels.

| ID | Location | What was checked |
| --- | --- | --- |
| CO-1 | `aux` and `moments`, lines 50–175 | With $m=2r$ vectors the same $m$ remain after replacing one $Y$ by one and inserting the shared $G$. Travel from each input monomial to an output position never increases energy by `v:ar:witt`. Summation of cumulative counts gives a cutoff with more unknowns than equations. All normalized counts use the same factor $\prod(1-q_j)^m$. The cap $L$ exceeds the degree limit, so the masses at the cap never occur in counted terms. The exact first-moment loss is bounded by $2P+2t^2/L$ and the centered second moment by $4t^2+2Pt$. Product probabilities give the bound on all atypical variables by a finite sum. Choosing $s$ before $A$ works for every $p$, using the dyadic lower bound. Gaussian elimination leaves a nonzero polynomial over the prime field. |
| CO-2 | `aux`, lines 176–224 | Individual lower degrees in the changed coordinates, then separate homogeneity of Witt multiplication, give total $G$-degree at least $(1-\tau)d_\nu^*AP$. Positive $G$-slots cost at most $(1+\tau/(4m))AP$ regardless of the number of positive $e_i$. The omitted $Y$ returns by a triangular injective substitution over $\mathbb F_p$ for $p>2E$. It works on coefficients of every power of $G_0$. Nilpotence and scaling in `v:ar:witt` control both independent increments with loss $(2E+s)(2ms+1)P$. The choice of $A$ absorbs this loss. A zero exponent requires no order. |
| CO-3 | `elimination` and `ideal`, lines 226–349 | Penultimate invariant differentiation is $\partial_z-z^{p-1}\partial_Y$ by the additive shift and length-two carry, and its $p$th iterate is $\partial_Y$. Since $d<p$, the ordinary $Y$ derivatives are independent, so the first $d+1$ invariant rows form a basis over the fraction field. Expansion in the modified column eliminates one last slot with polynomial cofactors, without retaining rational denominators. The bound $p>\sum a_j$ pays for every removal and forces the cost per length at most $P$. Last slots already eliminated stay absent. In the shorter truncated ring both monomial bases are homogeneous. Uniqueness of expansion bounds each inverse coefficient by $m(P-1)$. Taking $p$th powers of the shorter identity converts to full derivatives while multiplying the previous costs by $p$. This yields derivative weight $\le2msP$, base degree $\le a_{J'}$, multiplier degree $\le R_0P$. |
| CO-4 | `small`, `excess` and `rounded`, lines 351–439 | The selected minimum and its unimodular complement are nonzero by degree-one avoidance. All transformed forms stay primitive. At a prime each discarded order uses one distinct unordered determinant within its line, by the adjugate and the original primitivity. This and the loss at infinity cost $\le(d_++d_+^2)L_H$. The prime product is finite by nonvanishing of all mark values. Retaining each local maximum and rounding all of them with a common divisor loses at most $(r+1)S/E$. There are at most $N$ patterns even with ties, zero valuations and omitted patterns. |
| CO-5 | `grid`, `no-row`, `data`, `saving`, lines 440–502 | Dehomogenization after the unimodular product change is injective on each multidegree. The coefficient log maximum is $\le2cH+\log l+DL_H\le\sigma H$ and total degree $\le D$. Hence each forbidden row gives a nonzero polynomial in the scaling integers. The grid union bound excludes fewer points than the whole grid since $2cl\le\lambda/4$. Scaling preserves all divisibilities. Three losses each $\le\delta H/8$ leave more than $\delta H/2$. Integer floors and the factor $1+\epsilon$ cost at most $A\delta/4$ in normalized units. In particular at least one pattern occurs and $D_d>0$. |
| CO-6 | `rows`, `marks`, `bez`, `digits`, `mzero`, lines 503–605 | The listed lattice has rational full rank since it contains $t\mathbb Z^l$. Its dual tests precisely $b/t$ with $t\mid b\cdot a_x$. For $\Vert b\Vert _2<e^{2cH}$ the pairing has absolute value $<t$ by the choice of $M$, so CO-5 excludes nonzero $b$. `v:ar:lattice` gives $l$ independent rows and the factor $l2^l$ is absorbed by $e^{cH}$. Each row uses its own scalar $u$. The determinant is fixed before $p$. The complementary products have gcd one, also for a singleton and zero exponents. Their Bézout coefficients have log size at most $ND_+H$. Separate variables for every digit and one digit even at zero give the label length estimate. The degree of $m_0$ survives reduction since top terms are monic. |
| CO-7 | `pair`, `smallrep` and `divide`, lines 606–701 | CO-1 to CO-3 and `v:ar:witt` give the small degree and the single-pattern divisibility. Truncate the joint $\Delta$ expansion before dividing. The substituted Witt differences vanish at every label and their slot $j$ has index at least $p^j$. Terms above $P$ disappear on the required jets. Ordinary label equalities hold at $U=Z_0^P$ on the jets through $P/2$. Summation via the Bézout equalities therefore works even at a label with a vanishing divisor. All quotients have the stated degree and energy bounds. |
| CO-8 | `difference`, `split`, `correction`, lines 702–768 | If a derivative is nonzero at the target use that one and CO-7. Otherwise a single row detects the coefficient vector of the nonzero base equation modulo a prime avoiding the determinant. The identity of CO-3 expresses the discrepancy with multipliers. Cutting them at the exponent $KMP$ of $\theta_0$ leaves at most $E_1P$ extra degree beyond $KMP$, using the positive-slot energy and linearity in the digits. Subtract the short piece on the first side and add the divisible piece to the second. At the target the subtracted terms vanish and $d(\bar z_*)V(\bar z_*)\ne0$. The bound on $K\omega_0$ absorbs both constant errors, and $C$ covers both energies and the larger degree. |
| CO-9 | `order`, `taylor`, `norm`, lines 769–866 | $K=k$ meets `v:ar:thresholds`. Take $Q$ above the uniform bound for label length. The allowed rational $d_a$ may depend on the input values since all bounds on $n$ use $C,F_+,K,\rho$ and earlier data. Both target blocks have full column rank over $\mathbb Q$ by invertibility in ordinary jets. The binomial ratio is bounded independently of $T$. At infinity the log bound for $S_1$ is at most $TH(d_a+\omega_0/16)$. The gcd of $S_2$ receives $T-3J$ copies of $m_0(z_*)$. The difference is at most $-TH\omega_0/8=-\zeta TH_{\rm obs}$. Thus $S_1$ is cheaper at infinity and `v:ar:minimum` yields the local sum bound. The disjoint row supports give the required common shape and ordering. |
| CO-10 | Prime supply and simultaneous lifting, lines 867–946 | Elementary factorial valuations of the central binomial coefficient provide the prime interval. At most $S_+H/Y$ primes divide target $g_\nu$. Exactly $\lceil e^{901X}\rceil$ surviving primes suffice for `v:ar:obs`. Each is a unit on all target divisors. Successive congruences keep the lifted divisors coprime and lift both entries of each point to multiples, preserving quotient residues. The correction to every Bézout coefficient is divisible by $\ell^s$. The row entries use the new lift of $\theta$, and the units digit realizes every needed entry even for labels with $\widehat\theta=0$. The small mark bound $2L_H\le Y$ is imposed after $n$. The sizes $G_+,X_+,L_+$ are independent of $n$. |
| CO-11 | `sim`, lines 947–981 | Each translation column uses only the terms through $J$ at the helper, with the reduction taken modulo $\ell^{b_{\rm sim}}$. Omissions are divisible by $\ell^{s(J+1-j_0)}$. This exponent suffices since $J+1-j_0\ge\rho T/2$. The integer linear combinations preserve the tests at the helper later. The column count is bounded by $r_{\rm mat}$, and enlargement of $n$ bounds both constants by $e^{9X}$. This gives the required log bounds from $\log\ell\le e^{-399X}H_{\rm obs}$. |
| CO-12 | `amplify` and `separate`, lines 982–1046 | Apply CO-8 for each sufficiently large $p$ only after fixing all integers. Omitted binomial terms have index greater than $\rho TP$ and the retained terms in block $a$ have degree $\le Kd_aTP$. After raising the order, remove $m_0(U)^T$ in block $b$ before dividing base exponents with remainder. Positive slots cost at most $CTP$ by energy and the remainders cost less than $TP$. The subsequent two-variable Taylor expansion uses at most $J$ powers of each increment, hence order $2J$ suffices. Restoring the divisor gives $m_0(Z')^{T-2J}$ at every retained position. |
| CO-13 | Coefficient pairing and conclusion, lines 1047–1138 | The common product jet is a unit only at the target, where it is inverted by a finite geometric sum. Multiplication by the translated inverse costs $\rho TP$ and $J$ in the two degrees. The full ordinary coefficient list is included in the row bound. Its matrix gives the identity on the restricted target and agrees between blocks on every full helper, hence vanishes on the translated differences. The degree is $\le C_*TP$, and the entries already lie over $\mathbb F_p$. Every prime above the finite exceptional range works. This meets `v:ar:jets` for one common matrix per prime. All three conditions of `v:ar:obs` now contradict that theorem. |
| CO-14 | Final parameter list, lines 1083–1138 | The first list of parameters ends with $D$ before $\sigma$. The next list fixes the tolerances $\lambda,c$, all universal bounds on label data and the degree and jet factors, then $B,K,Q,n$. No actual label or mark is used here. The bound $\mu\le 4^{-400X}/4$ and $H_0>4^{1400X}$ give $2L_H\le Y$ and enough primes. The remaining displayed bounds imply all the grid, size, dimension and arithmetic obstruction thresholds. Lists of coefficients, determinants, exponent groups, finite sums and approximation requests are uniform in dimension and arity. Integer parts in a contradiction argument use the arithmetic order relation on the specified real expressions. All output thresholds use rational arithmetic and bounded searches only. |
| CO-15 | Consumption in `v:ed:marks` | With $H$ an integer above the initial model $M$, all data $r,(d_i),W,\delta$ for the split case can be bounded or specified in $M$. The output $D$ lies there before a witness to $b_D(x)\ge H/m$ is used. Taking $\sigma<(\log2)/(2m)$ rational in $M$ makes the rounded coefficient bit bound strictly below $H/m$. Thus `avoid` holds. All marks of small height satisfy the common bound $\mu H$ and $H>H_0$ by the end-extension scale. The internal finite union of primitive contacts is exactly $R$. This verifies the application to split marks. The subsequent reduction from nonsplit marks belongs to the geometric argument. |

## Source use and review boundary

The following sources were read in the indicated versions. The project
supplies the proofs at `v:ar:lattice`, `v:ar:witt` and `v:ar:obs`,
using the conventions of `v:ed:foundations`. The first two internal
lemmas are checked in their respective applications CO-1–3 and
CO-6–8. The obstruction takes exactly the inputs checked in CO-9–14.
This record does not repeat the proof of the obstruction. The contact
section makes no use of an unpublished result as an additional axiom.

The elementary arithmetic shared by these steps is grouped as follows.
The finite-list coding and Euclidean division in CO-S2, lines 231–339,
give the prime factorization and Bézout operations of CO-4, CO-6 and
CO-10. Coprimality of the two moduli at each lifting step is checked in
CO-10. The same source gives the rational and prime-field elimination,
fraction fields, adjugates and rank tests used in CO-1, CO-3, CO-6
and CO-9. These involve exact coefficients. Finite binomial expansions
in CO-2, CO-3 and CO-9–13 use repeated multiplication, so no factorial
denominator in a finite field is assumed invertible. In CO-3 the
nonvanishing of the usual derivatives uses the separate strict bound
on the degree. The exponential and logarithm estimates of CO-S2,
lines 340–397, apply to the indexed positive arguments of CO-4–14.
All nonzero signs or height margins in a comparison are proved by
inequalities in the text.

* **CO-S1.** [OpenAI, Vojta's conjecture and strong Bombieri–Lang, 11 December 2026](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2958-L4274). Compare lines 1223–1247, 1345–1414 and 2958–4274. SHA-256 of `build/main.tex` is `b507d86018d62f14a63517cbb3b10284c5fc2755fc0f7c8f7f6db2e27f47123a`. The common pattern, degree recursion and sections on labels, correction and Taylor matrices supply methods. CO-1–14 prove the required assertions with separate finite quantifiers, rational averages, a prime-field substitution, and an explicit $H_0$. The cited preprint's compactness, saturation, geometry-of-numbers citations, root lifting, volume calculation and Bertrand argument are unnecessary to this section.
* **CO-S2.** [Peano Proofs, public-v1.40.0, v1.25.0 abc.tex](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.25.0/abc.tex#L231-L724), SHA-256 `084123ac112f0469a5efeb9ecf6e12019c87a2501285146d08bff2b0a40f6f5c`. Sections 2–4 give the numerical representation, Witt conventions and free obstruction parameters. For finite averages and characteristic-$p$ elimination compare lines 2954–3208. Lines 3581–3623 use binary homogeneous rows, replaced by transference in CO-6. Lines 4018–4053 motivate the elementary prime count proved in CO-10. These are linked project arguments.
* **CO-S3.** [Peano Proofs, public-v1.40.0, v1.28.0 abc4.tex, Theorem 4.1 and Lemma 4.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.28.0/abc4.tex#L643-L740), SHA-256 `400e234a3984c40bd892b814810b85e19398d6308820e008369d948603ea906e`. The sharper specialized parameters are compared only. They do not justify the free choices in CO-14.
* **CO-S4.** [Peano Proofs, public-v1.40.0, v1.24.0 erh.tex, Section 2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.24.0/erh.tex#L334-L499), SHA-256 `bd460ad1a8fa5846d7c5dcd093312ddb3f4bcd9e9674f33c3778b3dd3860a813`. The list coding and real approximation conventions are the ones used through `v:ed:foundations` and CO-S2. Within the contact construction all integer witnesses use number induction. No arbitrary list of independent real parameters or table-choice axiom is required.
* **CO-S5.** [Alpöge–Anonymous–Claude, project 06](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta) is a comparison only. See [the exact declarations and their different bounds](notes/03-counterexamples-and-comparison.md). The SHA-256 values of `src/Statements/VojtaConjecture.lean`, `src/Q/WittVectorsAndTensors/WittAuxiliaryPolynomial/Count.lean` and `SupportedResultant.lean` in that latter directory are respectively `29b667df790923869048b99d40fc33e24b253ca069f2843837c078ac8fda8b46`, `0087a7c64d338a1f550c134eb8098a008ca5be66b8781020f4e8725d5e034117` and `81906aa219d16371ab50eaf9c5c4132361c01fb02c10b17f035176e021f9207b`.
* **CO-S6.** As examined, the initial block of `arithmetic.tex` through the end of the statement of `v:ar:obs` has SHA-256 `c80f7efc10141a51d6891ea40e1e16a8258f6f235e19da35f44add012bc2030c`. The first 45 lines of `jacobian.tex`, with the split application of CO-0, have SHA-256 `a16e6223384ae7214ee1c7e6a147ab5f0f6dc8c04b8142b5c4b244da8065c34a`. The 47 lines of `foundations.tex` immediately preceding the lemma labelled `v:ed:fresh`, including the least bit bound, have SHA-256 `aeee15eda9ece85376c4645fca4a2467fc3fdec288b8e2a1ff0751858ed02e45`. These bind the portions reviewed even if other portions continue to change. The assembly check should confirm their applicability to the release text.

## Research record, findings and changes

[Note 01](notes/01-finite-contacts.md) records the finite grid argument, determinant losses and order of tolerances. [Note 02](notes/02-finite-count-and-correction.md) develops the replacement for the simplex integral, the triangular substitution and the correction identity. [Note 03](notes/03-counterexamples-and-comparison.md) compares the source arguments and gives examples where shortcuts fail. They are original working notes from the development of the contact argument, with local notation. The [revision diff](notes/04-revisions.patch) shows the changes between the initial complete section (SHA-256 `5803072aafc302b826f2c25cd6f71132be69033c7aea5b4978d2b3c617622b5f`) and the checked section. The earlier section can be recovered by applying the diff in reverse to a copy.

| ID | Issue | Disposition |
| --- | --- | --- |
| CO-F1 | The geometric use knows an independence threshold only after the degree has been fixed. | CO-1–5 choose degree first. The coefficient tolerance enters in the scaling and transference and later in the size of the helpers. The final order in CO-14 accommodates those choices. |
| CO-F2 | The elimination determinant might lose a multiplier bound or the ability to correct the target. | CO-3 bounds the cofactors as well as the determinant and records inverse coefficients after splitting exponents. CO-8 applies those bounds, treats both branches, and checks the sign and degree of the correction. |
| CO-F3 | Equality modulo each factor might fail to imply equality for their product. Lifting arbitrary residue representatives of the Bézout coefficients might also destroy the identity. | CO-6, CO-7 and CO-10 impose the complementary-product identity on every label and construct a simultaneous lift. The finite examples fail without that correction. |
| CO-F4 | The two Taylor truncations use different orders. Miscounting the lost factors would affect both the saving and the certificate. | CO-9, CO-11 and CO-12 use $J$ full ordinary orders, $j_0$ target orders and $2J$ for total ordinary replacement. The last two examples of note 03 exhibit the boundary losses. |
| CO-F5 | In the initial complete text the shift argument, exponent range after rounding, logarithm estimate and numerical representation were compressed. | The revision diff adds the additive-shift ghost verification, the inequalities for the rounded exponents and $\log T$, and the common approximation argument. The proof and consumers of these estimates were rechecked in CO-3–4, CO-7–9 and CO-12–15. The statement and constants are unchanged. |

The findings here are author checks. No unresolved mathematical premise has been found in the contact implication beyond its named internal inputs. This verdict does not extend to the independent proofs of those inputs or the later geometric steps.

## Reproduction

No essential calculation or program is used as proof of CO-0.
[The Python examples](counterchecks.py) are optional counterchecks on
small inputs in that file, using the standard library. The recorded
output is [counterchecks.txt](counterchecks.txt). From this directory,
with assertions enabled, the replay command is

~~~sh
python3 -E -B -X utf8 counterchecks.py | diff -u counterchecks.txt -
~~~

The recorded author run used CPython 3.9.6. Input SHA-256
`033b637fe064986b747041906dce3fec6c93984d20fdfb18d1833e98f7f5b7bf`,
output SHA-256 `87266d54f851a76db6987ee288dc9dd2ea7be52af636c2789df8872ebda7ce27`.
The tests use integer and rational arithmetic only. They cover
valuation profiles, primitive pairs, truncated geometric moments,
penultimate differentiation, small coefficient determinants,
correction signs, simultaneous lifts, translations and a mixed
Taylor coefficient. Deliberate failures include removal at
degree $p$, use of the wrong correction sign and omission of the
last allowed mixed term. No sampled case establishes a universal
claim.

A temporary layout build with the article preamble, the arithmetic
section through the obstruction statement and this section used
Tectonic 0.17.0 with its cached packages. The log had no unresolved
references or box warnings. The sixteen pages containing the contact
argument were rendered with Poppler and inspected. This layout test
is separate from the final assembled build.
