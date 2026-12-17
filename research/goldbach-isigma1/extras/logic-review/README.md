# Arithmetic of the Goldbach reduction

This supplement belongs to the research record of the [fourth manuscript](../../v4/goldbach-isigma1.tex). Begin with [the scope and input ledger](PROJECT.md). The [five-page article](bound.pdf) and [its source](bound.tex) give a primitive recursive arithmetic consequence. The result selects a numerical record on failure of the stated number-theoretic conclusions. It does not decide the universal absence of those records.

## Reading path

1. **TG-LG01–04, [model argument](path.md).** How the construction adds one path while preserving induction, including the issue of relative computations before relative induction and the external uses of completeness and compactness.
2. **TG-LG05–11, [analytic choices](choices.md).** Which arrays permit finite comparison, how a list of zeros on just one disk is obtained, where product trees and variable-length arithmetic are needed, how the contours are chosen and which terms have names before prefix induction.
3. **TG-LG12–15, [bounded-witness checks](bound.md).** Language, primitive recursive characteristic functions, the finite satisfiability modification, numerical predicate and precise logical form of the conclusions.
4. **TG-LG16, [additional conductor comparison](twenty-six.md).** Combine the 4096-bit table, the horizontal lattice choice and the stronger odd harmonic estimate to use $d^2\le12n$ from $2^{26}$, with a factor of 100 in the ordered count. This input is needed only in the last corollary of the additional article.

## Findings and scope changes

| ID | Concern | Disposition and effect |
|---|---|---|
| TG-LG17 | Could path detection presuppose induction in the new predicate or fail because the whole node has to be encoded in the trace? | TG-LG03 gives an old-structure test using a bound on every query and a coded initial segment. [The earlier note](drafts/01-path.md.txt) gives the same test. The latest note clarifies that one codes queries and answers, not the entire growing node. |
| TG-LG18 | Does choosing a representative zero in each successful disk prove completeness of the list? | TG-LG08 replaces the entire disk family about an enlarged point tuple. This handles even a second zero in one of the first disks. The test maximized has existential numerical complexity. |
| TG-LG19 | Does the proof invoke a common sequence of heights or a joint table of arbitrarily long sign decisions? | TG-LG05–11 checks each application with a finite array or a common rate for a named series. In particular a rational tolerance fixes a preliminary contour height before listing zeros. |
| TG-LG20 | Can the proposed ERH conclusion simply be kept in a bounded matrix under conservation? | No. TG-LG14 moves a failed instance to a **positive pair witness** by contraposition. The conditional test retained in the bounded matrix is numerical for a given pair. |
| TG-LG21 | Does conservation itself produce a bound? | A statement of ordinary conservation alone would not justify the claim. TG-LG13 starts from failure of provable bounds and makes the bad model and input depend on the fixed finite part of the type. The proof in §3 gives a fixed bound, without a numerical estimate for it. |
| TG-LG22 | Is $12n$ still valid on the new lower interval? | Bounding the doubled conductor by the entire length $X$ fails there. TG-LG16 bounds the horizontal component and reruns both rows, including the error $.00172$ and the larger gains under the changed minor maximum. [Exact checks](checks/twelve.py) and [output](checks/twelve.out) support both positive margins. |

## Version and replay

These are original mathematical notes and successive TeX sources of 17 December 2026. The [digest manifest](files.sha256) covers all preserved local versions.

* [01](drafts/01-bound.tex) is the initial statement and cut proof. A bibliography font was unavailable in the initial local setup. [02](drafts/02-bound.tex) uses the bibliography size of the main paper and clarifies the two conjunctive bounds, induction closures and smaller-conductor case.
* [03](drafts/03-bound.tex) adds the 4096-bit corollary after TG-LG16. [04](drafts/04-bound.tex) spells out order from the primitive equations and the trace bound by Chinese remainders.
* [05](drafts/05-bound.tex) fits the article on five pages. [Final](bound.tex) qualifies the existential nature of **this method** and distinguishes a general computation trace from acceptance. The arguments of §§2–4 and the three applications were checked again on this version. It compiled without missing references or overfull boxes. The five-page layout was inspected. All mathematical verification is at paper level.

From this directory with CPython 3.9.6, Tectonic 0.17.0 and cached TeX resources, the commands for the calculation and a fresh build are

```sh
python3 checks/twelve.py
mkdir -p build
cp bound.tex build/
(cd build && SOURCE_DATE_EPOCH=1797490800 tectonic -C --keep-logs --keep-intermediates bound.tex)
cmp bound.pdf build/bound.pdf
```

The first output matches [checks/twelve.out](checks/twelve.out). The resulting PDF matched in two local builds. The extra calculation takes no input files. Positive roots, logarithms and reciprocal powers are rationally bracketed, with the comparisons specified in TG-LG16. The script tests the two endpoints of each convex bound, both normalized rows, all three gains in each, and the vertical and restoration allowances. Its source is a finite specification of those rational comparisons. [TG-SR02–06](../short-review/review.md) gives the separate cover and unchanged comparisons. The tests use no numerical approximation as an unbounded axiom.

The open question for unconditional use is the status of the full proposed ERH proof. The remaining quantitative question for this approach is how far a direct analysis of the records can improve the witness bound beyond mere existence. Neither is needed to infer the stated numerical implications.


## Additional replay controls

TG-LG23. Run `python3 checks/negative.py` with the same CPython 3.9.6 for the [adverse tests](checks/negative.py) and compare [the expected output](checks/negative.out). This first verifies the digest and successful output of the calculation and then runs seven separate changes in memory. Decrease the companion allowance to $5.18$, decrease the common restoration allowance to $.00171$, decrease either $D$ by $.001$, increase either of two $G_j$ lower bounds by $.01$, or falsify the first exact score numerator by one. Each perturbed comparison fails at its intended arithmetic assertion. These are controls on the verification of the printed bounds. They do not establish optimality of any bound in the mathematical problem. The [initial checker](drafts/01-negative.py) expected a newline after the reported traceback line number and stopped on the first negative test because the actual message contains a comma. The corrected version changes that diagnostic delimiter only.


## Path correction

TG-LG24. The [first path note](drafts/01-path.md.txt) is preserved byte for byte as plain text. It was written at this directory level. Its three original relative references mean [the fourth manuscript](../../v4/goldbach-isigma1.tex), [the input ledger](PROJECT.md) and [the bounded-witness note](bound.md). Moving it into the drafts directory invalidated those relative links when rendered as Markdown. The current [path note](path.md) is the reading copy. The [earlier guide](drafts/06-README.md.txt) and [earlier manifest](drafts/06-files.sha256.txt) document the old path. To compare against that manifest, read its entries for `README.md` and `drafts/01-path.md` from `drafts/06-README.md.txt` and `drafts/01-path.md.txt` respectively. No mathematical or computational text changed in this correction.
