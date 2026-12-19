# Extraction from a failed finite diagram

**Claim and verdict, 19 December 2026.** I checked the search theorem `V2:search` and its use for
`thm:vojta` against the input and witness order of the
[earlier theorem and its arithmetic sentence](../../../../releases/vojta-v1.0.0/vojta.tex), lines 133–196
and 5951–6049. I found no counterinstance or missing induction in the new extraction. In fact the failed
stage itself yields a primitive recursive contact witness given the stage, the augmented input and the
point. It does not bound the stage by a primitive recursive function of the presentation.

The [feasibility study](../FEASIBILITY.md), [search notes](../V2-notes.md) and
[application record](../V2-record.md) distinguish the replacement of the old pair argument from the
geometric premises. My review checks those premises at their interfaces. It does not reprove the
determinant estimates or the generic inequality. The model arguments below are ordinary external
mathematics. The program and its asserted guarantees are first-order arithmetic.

## Versions

SHA-256 of the principal texts read, with locations of the uses checked.

| Text | Scope | SHA-256 |
|---|---|---|
| [V2.tex](../V2.tex) | 27–363, codes, conservation, witnesses, presented pairs | `48f8c9b223af036f45cc95d40406bd3cd42111ae82bc443df27faf5936850bff` |
| [V2-search.tex](../V2-search.tex) | 1–386, proof search, soundness, convergence, point tests, final program | `a76a80bd8f08fd5393bf43f753db4bc2998c537d1812569e6e391bca95f49aa1` |
| [vojta.tex](../vojta.tex) | 42–107, promised output | `9b17d4d705cd41867a5fa164e8c955b56cb78ea3dd61c64bb5368be9c9a5b640` |
| [V3-geometry.tex](../V3-geometry.tex) | 13–267, 575–624, chart input and generic output | `97206785f5fb7078fb82d020e8677c1f9faa442eb0346ce89317dbdf31195371` |
| [V3.tex](../V3.tex) | 1–237, point field arithmetic and real comparisons | `59b82ec91aa85422e9cef92d645abb56d60bf0d8b30809344fc3fa6226f7440f` |
| [V1.tex](../V1.tex) | 3–23, 194–227, 1220–1317, 1762–1861, uses of lower tables | `d9b81d03ee70755e5794c1d55e613794e23eba4aab45bd4214bf9e831efef322` |
| [Vojta v1.0.0](../../../../releases/vojta-v1.0.0/vojta.tex) | 133–196, 4801–4906, 5951–6049 | `042e99e145e9643810f37d09e66b0eca848788cfb59f8d011d9267248b2dc12a` |
| [ERH v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16188-L16389) | Comparison with the cut and path argument of Appendix A | `46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d` |

I checked the changes from the initially read V1
(`63d9fececd4465d6c38188db954ab3221e20aa4193c2e5fab5c7dbc0dd17f8ae`) and V3
(`b41bd5cac9fbf075a758a2c1ad2d02112015e955b766bdac212faf02d2524b8c`). The clarification of the basis at
V1 lines 1421–1422 and the premise on prime certificates at V3 lines 283–284 leave the interfaces used
here unchanged. The earlier Vojta source read has Git blob `bfaed28104f555fb128a9b1f68813d25292deb4b`,
matching the tree entry at `e7840896e74c6f10bdbd4f6178fe159bfa8a225e`. The extraction needs no
independent conservation or witnessing theorem as an external premise. No machine output or computed
example is used as mathematical evidence.

Use the notation of [the arithmetic section](../V2.tex). The lower structure has number part $M$ and its
own set sort satisfying $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. The upper
$N$ satisfies the universal $I\Sigma_1$ theorems in $\mathcal L$, the language with individual primitive
recursive definitions. An initial embedding identifies $M$ with the old numbers. A separate surjection
$\pi:M\to N$ supplies names. Each fixed atomic table on lower indices for names and old values is in the
lower set sort.

## Ground witnesses at any failed stage

Fix the actual finite proof in [the search theorem](../V2-search.tex), lines 29–58. Write $F(v,b)$ for
failure of the propositional test at stage $b$ for the input $v$. For the actual formulas at lines
299–319 there is a primitive recursive $D$ such that $I\Sigma_1$ proves
$$
 F(v,b)\land P(v,w)\land(\forall j\le b)\,T(v,w,j)
 \quad\Longrightarrow\quad J(v,w,D(v,b,w),C).
$$
Here $C$ is read from $v$. No promise about $v$ is needed for this implication with the indicated total
code tests.

Generate the entire stage, retaining the origin of each ground instance and its tuple of substitution
terms. Interpret $c_i$ by $i$ and $p$ by $w$. On each parsed term compute values in postorder. The case
distinction at a node uses the fixed list of function definitions, with no variable program
interpretation. Repeated subterms agree by bounded induction on the node lists. Equivalently compute one
value per distinct subterm in increasing length. This handles arbitrarily deep internally finite terms,
since the value lists are obtained by primitive recursion. The resulting bit row on atoms occurs in the
exhaustive assignment table.

Every axiom for equality or congruence and every old diagram test now passes. In the initiality test a
value below $m$ itself gives the index of the true disjunct. Every ground instance from $\Gamma$ passes
by applying the **individual fixed proof** of its universal sentence to the numerical tuple just
computed. Evaluation after substitution agrees with the matrix at that tuple by external induction on the
fixed matrix. Consequently if $F(v,b)$ holds some ground instance of $B$ or $T$ fails. The general
theorem could return its tag, index when applicable, and evaluated tuple as a counterexample. Here each
$T$ is a primitive recursive test with $j\le b$, hence true under the hypotheses. With $P$ true a failed
$B$ instance supplies a value $W$ at which $\neg J$ fails. Define $D$ by taking the first such evaluated
value, defaulting to zero if the list is empty or none succeeds. Even if the stage tries no substitution,
the argument still proves the implication, since the other tests could not have failed.

All the tests in this implication, including the bounded quantifier on $j$, have primitive recursive
bits. Its universal closure with those bits is therefore also available in the upper theory. This
argument presupposes a failed stage. Convergence requires the other direction.

## Why a stage exists

1. **Finite proof.** Each upper axiom is universal with a quantifier-free matrix. Include its proof in
   the finite proof checker. The lower induction and collection schemas allow actual sets as parameters.
   They do not quantify over arbitrary mixed formulas. The old embedding, initiality and surjection of names
   are first-order requirements, as is each atomic table axiom. Pair exclusion with existentially chosen
   constants therefore gives a finite contradiction by ordinary completeness. The proof search has no input.
   For a concrete implementation, first compute the proof, then generate the stage routine with its finite
   dispatch table specialized to that proof. Its compilation and the halt of the first search are fixed
   finite traces verifiable on numerals. Verification of each chosen definition uses its own fixed primitive
   recursion. No uniform evaluator for all primitive recursive programs is postulated.

2. **Nonstandard terms.** In the lower $\mathcal T$-model, if every stage passed, take the binary tree at
   lines 111–120. Restricting a node from length $l$ to $k\le l$ preserves every eligible stage-$k$ clause
   by persistence. An assignment at $l$ fills the needed bits, leaving other bits free. The path belongs to
   the lower set sort. Every individual clause, even one with a nonstandard number of atoms, survives to a
   length above its stage and the maximum of its atom codes. The implication for $s<c_m$ is evaluated by a
   bounded search there. If true with true antecedent it gives an actual lower $i<m$. This establishes
   initiality in the quotient even for nonstandard $m$.

3. **Only the finite fragment is needed.** Interpret functions by term formation modulo the path's
   equality, relations by path bits, and each old value by its constant class. Every upper element is named
   by a lower number. Invalid term codes are replaced by $c_0$. To form a required table, substitute such
   representatives into its fixed atomic template and query the path. The resulting set exists by lower
   recursive comprehension. Arbitrary upper tuples have representatives, so every fixed universal matrix in
   the fragment holds by substitution. This uses induction on ordinary formula syntax outside both sorts.
   The quotient need only satisfy the premises used in the fixed contradiction. It need not satisfy the
   entire upper theory. Lower axioms with the new tables hold because these tables are already in the chosen
   set sort.

4. **Trace.** Thus a failing stage exists in every lower model with the promise. The run up to the first
   such stage has a code by primitive recursion at the supplied bound. Completeness gives the lower proof of
   the trace assertion. For $V(u)=\exists a\forall q\,R(u,a,q)$ this is
   $\forall u,a\,\exists q,t,b\,(\neg R(u,a,q)\lor S(u,t,b))$. A bad proposed $a$ may be refuted at one $q$.
   A true witness forces the run. Neither $a$ nor any set parameter appears in the stage routine.

## Stress tests on the logical restrictions

**Fresh constant.** The old diagram concerns exactly the retained symbols of $\mathcal L$. It excludes
the fresh point constant $p$. To see why, take a positive input $h$, let $V(h)$ say $h>0$, take $B=\top$
and require in $T$ $w=1$ at $j=0$ and $w=2$ at $j=h>0$, with no other restriction. Pair exclusion holds.
If one incorrectly imposed $p=c_0$, for $h$ large enough a stage $b<h$ containing the first condition and
the old zero and one constraints could fail even though $w=1$ still works. The actual construction
introduces $p$ after the finite vocabulary has been selected and leaves it free.

**No standard cutoff.** With $T(u,w,j)$ given by $j\ne u$ and $V=B=\top$, the pair fails at the old index
$u$. Every stage below $u$ is satisfiable by actual term evaluation, including when $u$ exceeds all
standard indices. The path proof must cover every lower clause. Restricting the avoidance indices to the
standard numerals would lose exactly this argument.

**No primitive recursive bound in the unaugmented input in general.** Enumerate unary primitive recursive
definitions by their finite syntax, giving invalid codes the zero function. Let $D_0(e,t)$ check a
halting trace of the ordinary syntax interpreter evaluating definition $e$ at $e$. Finite trace
verification is primitive recursive. Use
$$
 V(e)=\exists a\,\forall q\,D_0(e,a),\qquad
 B=\top,\qquad T(e,w,j)=\neg D_0(e,j).
$$
Any lower witness $a$ remains a valid trace upstairs, so a pair is impossible. In the standard numbers
the promise holds for every $e$, by ordinary induction on each primitive recursive definition and its
recursion argument. A primitive recursive bound on the returned $b$ in $e$ alone would permit bounded
search for a trace at every $e$. Decoding its value and adding one would then define a primitive
recursive function differing from the function with index $e$ at $e$ for every $e$. Taking its own index
is impossible. Thus a witness bound obtained from the displayed trace assertion may depend on $a$, even
though the executed program receives only $e$. This is consistent with the promised convergence in the
manuscript.

## Arithmetic used on the two sides

For [conservation](../V2.tex), lines 97–217, the initial cut bounded by the countable starting model sees
all existential witnesses needed for $\Sigma_1$-elementarity. For each fixed formula and old parameter
bound, maximize the number of distinct positive inputs with simultaneous witnesses in that starting
model. A common numerical bound on their witnesses suffices even for new parameters under the same bound
by elementarity of the extension. A failure of collection in the cut gives a finitely satisfiable type at
the old bounds. Its realization is in the cut and excludes each proposed witness by existential
elementarity.

Adding paths must preserve collection with the new parameters. I checked the potential circular step
before induction in $Y=X\oplus P$ is known. All bounded initial segments of $X'$ have codes by the same
simultaneous positive test. Existence of an empty level of the restricted tree is one existential $X$
question, uniformly in the finite forbidden mask. A lexicographically greatest admissible mask restricts
to the earlier greatest mask because a better earlier mask could be extended without forbidding more
queries. For each specified prefix length take a single mask including the **indices** of all its one-bit
queries in its range. With this numerical mask fixed, old collection bounds all empty-level witnesses
needed for the unforbidden bits. The forbidden bits have bounded single-query traces in case of a
contrary value. One surviving string at a common larger level thus codes the whole required prefix. This
proves the jump identity. A search through any given candidate using $Y$ can now be simulated numerically
on a coded segment covering its queries. Induction in $Y$ follows from coding the bounded list of jump
answers. Collection follows by replacing the universal block by a negative query to $Y'$,
bounded-definable in $X'$. Guessing a segment of $X'$ requires positive certificates and one universal
no-halt condition for the negatives, within $\mathsf B\Sigma_2(X)$. All query bounds from a fixed bounded
formula can use primitive recursive maxima of the numerical terms over previous ranges. No induction in
$X'$ is used.

For [witnessing](../V2.tex), lines 219–281, the finite fragment height $h$ is standard. Only the first
$h$ query templates occur. Their $r(m)$ bounded truth bits at parameters through $m$ are monotone in the
witness bound. A failure of constancy on each of $r(m)+1$ successive disjoint intervals would require
strictly more than $r(m)$ increases. The nested choices put the eventual $d$ inside **each** earlier
interval, making the stabilized bounded tests at $d$ correct on the entire cut. A least failure below a
cut endpoint can therefore be selected in the ambient model with bound $d$. Uniform interpretation of a
variable template index is unnecessary. This justifies the separate upper use of a fixed primitive
recursive witness for a lower $\Pi^0_2$ theorem.

In a presented pair only bounded induction is needed in $N$ on primitive recursive tests. The two
universal implications for a bounded search bit and its selected index enforce the actual existential
meaning even on nonstandard intervals. For old-length lists the prefix induction at `V2:tables` is in
$M$, with atomic tables as set parameters. Its witness is a **name** for an upper list. Initiality covers
every index of that list. In `V1:germ` dependence is a single positive query on each subtuple. In the
degree history and the rank descent, the checks on substitutions, pivots, equations and exact rational
powers are finite. Genericity of every intermediate field would not be a positive history condition. I
checked the distinction at lines 1263–1284 and 1762–1837 of [V1](../V1.tex).

## Application to the promised data

* [Geometric presentations](../V3-geometry.tex), lines 111–210, supply positive identity data and
  universal residual tests for domain and independence. The domain zero test has a primitive recursive
  procedure at lines 13–48. A candidate inverse chart and an extension point add finite checks. In the
  projective identity case the program enumerates only supplied pieces and permitted inversions with their
  point codes. It need not discover a proof of bigness. A point exists by the localization argument at
  lines 119–126. Existence gives a terminating ordered search by bounded traversal through any successful
  code.
* For each nonzero old class the localization gives a passing $G(v,j)$ in $M$. The extension in $j$ has
  unrestricted degree. The primitive recursive bit and old ideal identities persist by the embedding. Thus
  the upper evaluation is defined and injective on the **old** coordinate domain. Transferring all
  universal geometric promises to $N$ would be unjustified. The hypotheses of `V3:inequality` at lines
  254–267 use the old promises, this injectivity, positive dimension and exactly the relative degree and
  field generation in the point test. Lines 575–588 provide the actual contact list in the point field.
* [Field arithmetic](../V3.tex), lines 14–46 and 207–237, gives the operations and precision inputs used
  by `V2:logs` and `V2:point`. In a product of length $d$ sum the fixed-truncation defect
  $2(1/l+(3/5)^{2s})$ at most $d$ times. Only then take arbitrary precision. The tail on $[1,2]$ is at most
  $3\cdot9^{-s}/4$ per logarithm. The choice of $s$ at lines 244–257 of
  [the search section](../V2-search.tex) absorbs this and the algebraic approximation error. Subtracting
  $C$ last gives $q_2(C)=q_2(C-1)-1\le-3/4$ from the generic bound at the old integer $C-1$. This
  contradicts $B$. Conversely $q_2(C)\le-1/4$ implies $q_j(C)\le 2^{-j}$ for every $j$ with that very same
  list. In dimension zero lines 231–250 of the geometry section give the invariant height difference. The
  ceiling plus two absorbs both quarter-errors even with the empty list.
* In the final two sentences, lines 352–385, the first supplies a run, permitted output and nonempty
  open. The product of the successful polynomials stays nonzero by bounded induction on partial products in
  the lower domain. A boundary point would contradict an inverted equation or a finite unit identity. For
  the second sentence, fix a run and a point passing the open test. In positive dimension determinism
  identifies the run and its failed stage. The point avoids each successful polynomial through that stage,
  so the ground witness lemma applies. Both sentences have the required $\Pi^0_2$ form before choosing the
  promise witness. Choosing it afterwards in $I\Sigma_1$ gives one run for all points and one contact list
  per point for all precisions.

No necessary TeX correction emerged. For an explicit witness one may add the following two sentences
after the soundness argument in `V2:search`.

> Keeping the origins of the ground tests, one can return the first failing matrix and its evaluated
> argument tuple by primitive recursion in the input, failed stage and proposed point. In the application a
> point passing the point and avoidance tests leaves only a failed instance of the negative contact test,
> whose argument is the desired list.
