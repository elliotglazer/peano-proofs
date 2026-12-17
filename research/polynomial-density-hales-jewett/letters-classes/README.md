# Classes and the proper-factor comparison

17 December 2026. Protocol A module record for the arbitrary finite pair alphabet. [Sources and exact versions](sources.md) and [the input manifest](INPUTS.sha256) identify the earlier proofs, the proposed preprint and the sibling files. [Ghost review](ghost-review.md) records a separate challenge to the later transfer, including a counterexample to an unqualified approach. These checks concern the indicated deductions. The full theorem additionally uses the companion pair and arity proofs.

## Modules and revisions

* [classes.tex](classes.tex) proves `am:oneclass` through `am:physical` conditionally on the pair and arity assertions. The first draft at [01](drafts/01/classes.tex) used the earlier team presentation of the exposure argument. [02](drafts/02/classes.tex) recasts that part and its application explicitly. The mathematics and endpoint conventions stay the same through stage 04.
* [vertices.tex](vertices.tex) is `le:vertex`. [02](drafts/02/vertices.tex) used a Fourier mass argument. [03](drafts/03/vertices.tex) gave the direct sign-matrix proof covering different singleton entries in the two readings. [04](drafts/04/vertices.tex) uses the strengthened `px:links` for two full tuples, with parts of size one.
* [proper.tex](proper.tex) checks `en:proper`, `en:purity` and `en:rad`. [02](drafts/02/proper.tex) had an overwide display and less explicit terminology for nested sublists. [03](drafts/03/proper.tex) corrected the display and first-$j$-sites wording. This is the stage 04 version.
* The [final component list](SHA256SUMS) includes all manuscript module snapshots, the proof notes and the exact integer diagnostics. Reader stubs, scratch builds and auxiliary files are excluded. The modules were typeset in a local test assembly, then located byte for byte in [the stage 2 joint paper](../letters-root/drafts/02/quadratic.tex). No layout diagnostic or program supplies a proof premise.

## LC-01. A single class string

In the prescribed-class subsection, pool $i$ carries its singleton word and precisely the contacts to earlier pools. A change at a later active block affects a mixed pair touching an earlier inactive site only through the fixed choice in that component of the ordinary word. For an earlier active block and a later inactive site the contact is already frozen at the later site. Thus every mixed pair has one assignment across the test. Switching the diagonal inside a selected block needs only membership of $t_i$ and $b(\alpha_i)$ in the same set $R_{\alpha_i}$. The sets can overlap arbitrarily. Each recursive pool size can be the least size giving the ordinary finite density statement at the required positive rational. The next density and alphabet are numerical functions of the already constructed finite list. Existence of all finite prefixes is proved by ordinary number induction with that one finite success predicate.

## LC-02. Stationarity

The failure family is hereditary because both the $R$ equalities and the avoidance of every allowed success survive composition. The Boolean mean maximizer is canonical by the strictly increasing objective in the prefix proof. At fixed size there are finitely many separated lists. Hence the simultaneous pair and arity assertions yield exact separated independence after taking limits. The ordered-Ramsey step quantizes *all* plain ordered maps of each bounded size. Pullbacks keep class discrepancies at every copy of a differing logical singleton. Taking one subsequence over the list of quantized restriction laws gives consistency under composition including arbitrary exteriors. This step does not require the activation itself to be plain.

## LC-03. Group encoding, pivots and exposure

Encode the set of classes in one cyclic group and the actual pair colors in another. The decoding from each class fiber is a surjection and can have unequal fiber sizes. A translated uniform **encoded** base stays uniform. The induced decoded letter need not be uniform. Force the base to be zero on all cells with both rows selected and on the selected row entries, including contacts within a row. The transversals between column copies are ordered first by row, then by the columns at the two ends. Both column orders must carry the prescribed logical pair color.

Each squaring subtracts the pivot's remaining shift. In odd order adding the shift can fail to eliminate the pivot. In the pivot's two-row group the remaining two-row difference is zero. The two copies of each surviving member of that group therefore have identical remaining shifts. The extra edges touching previously paired rows depend only on one new row and become fixed once it is selected. Eliminate one group at a time using the numerical bound in (C1). An earlier singleton difference on the two alternatives survives all later translations. In particular the difference at the alternative of any nonfirst path is nonzero precisely because the target and the pivot had different class vectors. Resolving these alternatives into disjoint trials gives disjoint sets of class columns.

The reveal bound is a finite polynomial computation. Forcing earlier additions into $S$ costs at most $p^{1-K}$. The factor $1/a$ comes from mixing over $[a,2a]$. The disjointness just checked permits summation with total expected squared projection gain at most $a^{-K}$. The centering of the all-first path remains that of one fixed Boolean product after recentering the uniform base. All other factors at a trial use only its own columns together with the revealed chart. These conditional moments are finite sums at the chosen size. Reverse the squaring bounds before sending the row-pool size to infinity. There is one placement and one exposure for the entire template in the final contradiction. The union bound excludes any revealed template column at cost at most $2a|W_q|$. Thus the successful conditional chart retains the common mean needed by LC-01.

## LC-04. Physical words

The gap from rational elimination concerns the polytope of laws on **avoiding charts**, including the possibility that this polytope is empty. Zero tolerance is excluded by $T(R)$. A single failed weak inequality then excludes an interval $[0,t_0)$ with rational positive endpoint. On disjoint lists of size $p=hu$, the centered conditional means on the complete internal cells are orthogonal. A prescribed filling appears with probability $|D_1|^{-p}|D_2|^{-s(p)}$ in each list. Thus one sufficiently large finite collection of lists yields the desired simultaneous marginal bounds. The resulting chart need only have an all-one line with positive probability. Each logical active singleton expands to $h$ sites; its own square and the two rectangles between active blocks all take the same chosen pair letter. Mixed cells stay fixed. This handles ordered entries with independently sampled opposite directions before the prescription, and the symmetric version with one sample per unordered pair and loop. The size is at least $K$ and divisible by $M$.

## LC-05. Common links

The rectangle tests determining the joint law of two full marked tuples in `le:vertex` come from singleton parts in `px:links`. When cloning, both tuples use all prescribed contacts to the marks. Every unused clone has the same entire incident word in the comparison and can be deleted. The normalized signed product is at most $N^{-1/2}$ by orthogonality, while its limit is half the difference of the two possible products in expectation. The squared average in `le:vertex` expands into exactly two-reading moments. [LG-01](ghost-review.md) shows why the lemma alone does not extend to four ordinary readings.

## LC-06. Proper factors

All applications of R35 §§30–31 concern a single complete two-color clique with old auxiliary inputs fixed or independently uniform. The raw bits on distinct pairs are fair and independent, with zero diagonal. Full orthogonality in the complementary summand gives the partial norm and the scalar trace used there. The sign of the surviving Fourier coefficient is determined by the increment $a\mapsto a+r$, giving $[a,Cr]$ plus a fixed phase. The squared defect is unaffected by this phase. Without the diagonal one must retain the skew tests of R35 §30, including in characteristic two. The tensor of two Weyls and two conjugate Weyls cancels the projective scalar, so its uniform average is a projection. The four-slot comparison has exactly those coefficients and the same counting normalization.

First apply R35 Proposition 31.2 with the prime-order projection maxima and the partial averages on $D^\perp$ to exclude a proper high Weyl sum. The good-column verification uses entire fibers of the projected coset, and the placement of each finite prefix is random and independent of the chosen subgroup. The order of choices of $j_m$ and stage $s$ is explicit in `en:proper`. Then apply Proposition 30.1 to obtain the small operator norm. The radical lemma used there is a finite test on a fixed subgroup with a fresh independent coded matrix. The only deletion invoking a marked exterior is at one fixed reading. These arguments impose no joint law on different assignments at unavailable links and no further condition on unsampled diagonal bits.

## LC-07. Successive-block count and coefficient recurrence

In the frequency corollary, a union of size $h$ determines successive blocks of given sizes uniquely. It has exactly $\binom{n-h}{v-h}$ completions to a $v$-subset. The displayed configuration count follows because the remaining unary and pair exterior sizes are $n-h$ and $s(n)-s(h)$, respectively. The latter includes mixed cells. The product uniform distribution outside and inside the chosen $v$-subset is uniform on the full exterior conditional on the blocks.

The first recurrence draft applied the frequency estimate at density $\eta/2$ after averaging the full word family over a group translation. That works with a dimension successful at $\eta/4$. The stronger version starts on any given $v$-subset with $v$ successful at $\eta/2$. Take a uniform translation in the group and use only coefficient tables from that subset. Every word has probability $|A|/|G|$ of success. For probability at least $\eta/2$ of the translations the fiber has density at least $\eta/2$. A successful fiber contributes at least one admissible tuple and one exterior. A uniform tuple and exterior therefore succeed with probability at least $\gamma=\eta/(2(m+1)^v|D_1|^v|D_2|^{v^2})$ including the translation choice. Conditional on the blocks and exterior, moving all exterior contributions into the translation preserves its uniform law. This gives the asserted mean of $L(B)$, and averaging over the $v$-subset gives the frequency block law. Arbitrary ordered pair coefficients, loops and a nontrivial modulus for the sizes do not affect the calculation.

## LC-08. Replaying the diagnostics

Run in this folder.

```sh
python3 -OB controls.py | diff - output.txt
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c INPUTS.sha256
```

[The checks](controls.py) exercise path labels in cyclic orders 2, 3, 4 and 6, divisibility and exterior identities in both models, successive block multiplicities, translation of site-dependent and ordered-pair-dependent coefficients, the ghost cross-term bound, the need for simultaneous character extension and the four-corner obstruction. [The output](output.txt) gives the exact counts. The path checks test the indicated singleton labels after the pivots, while the full finite squaring proof is in [classes.tex](classes.tex).
