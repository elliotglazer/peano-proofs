# Additional skeptical reading of PL dimension five

17 December 2026. This directory holds the original mathematical notes and tests of a supplemental reading of H3 with F4, in the scope of [PROJECT.md](PROJECT.md). It covers exactly the [combined source](../high/five-work/higher.tex) and [its input modules](../high/five-work/audit_assembly.txt), including the common statement of the low-dimensional proof. The title, abstract and universal theorem correspond to a fixed proof for dimension five joined to the uniform argument for dimensions at least six. I found no outstanding mathematical objection in this scope. This reading adds evidence to the author record. It is neither a separate release nor a formal proof.

## Reading guide and findings

Follow the argument in this order. The source and application checks are interleaved with the attempted counterexamples.

| Record | Proof locations and disposition |
| --- | --- |
| [FS-H01–02](joins.md) | H3 statement and move conversion, R31 §§1–4, A4 statement and four. The number translations preserve one \(K\) and the quantifier over all traces. Adding a test on the empty face's link would change the result. Only the stated interface is reviewed for the dimension-four counterexample. |
| [FS-H03–05](joins.md) | H3 disks, handles and filling. A winding example breaks a complement-free variant in a five-dimensional level. The actual ambient and additional complement conditions hold. The vertical-edge error of H2 is absent. The given filling in the first use is for the double. This checks F-01. |
| [FS-C01–03](fixed.md) | F4 §6 and published inputs. The arithmetic calibration is only for the fixed standard list. The two-sided cap, height stabilizer, two-saddle and event interval checks cover F-02–05, F-12 and the comparison issues in F-14. |
| [FS-G01–02](geometric.md) | F4 §7 and §9.3. Vanishing-distance control on cofaces, shell order and exact marked PL boundary are necessary. Folds refute a uniform-error-only version. These applications include F-06. |
| [FS-C04–05](fixed.md) | F4 §8, the CU comparison and its two consumers. A quotient triangulation alone would miss the boundary pullback. Repetition in an ordinal matters more than repetition of image labels, and the stronger filtration loss really needs \(t\ge2\). These checks include F-07 and the fixed-group issues of F-12 and F-14. |
| [FS-G03–04](geometric.md) | F4 §§9–10.2. The fixed common projection precedes the class-dependent mesh. One takes a larger normal cube and then its smaller product. The cylinder and regular relative cells compute the actual rim maps. This covers F-08–11 at these uses. |
| [FS-G05–06](geometric.md) | F4 §§10.3–10.5 with H3. The opposite signs at the bigon, frame correction, integral pairing, full-rank basis, product surgery and last application of the criterion close the argument. The index-two example shows what would fail for individual primitive classes alone. These checks include the remaining applications in F-10, F-11 and F-14. |

The identifiers F-01–14 refer to [the author findings](../high/five-work/FINDINGS.md). F-13 is editorial and outside the mathematical recheck. The [earlier H3 handoff](../high/RESEARCH.md), [F4 history](../high/five-work/RESEARCH.md), [author applications](../high/five-work/VERIFICATION.md) and [additional author reading](../high/five-work/ADVERSARIAL.md) describe the original fixes. The tests in this directory do not replace those histories. No source file was changed for this additional reading. The proofs depend on the stated published inputs and linked mathematical arguments, including the arithmetic chart conventions and the relative simplicial comparison. In particular the external results used on fixed cases must remain separated from the numerical generation argument.

## Versions and replay

All files in this directory are original to this review. The [manifest](SHA256SUMS) binds the notes, controls, output and [25 input hashes](inputs.sha256). Relevant SHA-256 values follow.

| Item | SHA-256 |
| --- | --- |
| [H3 manifest](../high/SHA256SUMS) | `648ba1df947d79e99fdf2d7c3bdf0d4461d9f429344a0ec52160815ab3e570a6` |
| [F4 manifest](../high/five-work/SHA256SUMS) | `43f34a8c337e2be98189b06a5706bfa739f3a3ec865218dcefa847c630d268ad` |
| [A4 manifest](../low/drafts/a4/SHA256SUMS) | `bd5fed2a278bfa388ea49267f629bdb0a2bedfdc848ef52577c8d3b7071d006a` |
| [Common statement](../high/common/statement.tex), identical in [A4](../low/drafts/a4/statement.tex) | `c15e093a9745c0b3e1d23764e3aef9c21a99af155fb95b2d91d500cd8ec3b64c` |
| [Combined driver](../high/five-work/higher.tex) | `5a2ca4c12148eab678cd4425d01bce83c01d21a9fcf5997d6e105f5ce1139ab5` |
| [Review input list](inputs.sha256) | `2c3fec242fe6444080617ca8cbd9cc7c753287601265f3ee0611da3f4eb4896e` |

The four pinned project inputs and their digests appear in [FS-C02](fixed.md). The published works, pages and correction checks are in FS-C01. They are linked, not redistributed. These notes address the stated mathematical texts, with no claim about an edited assembly or other release tags. On a changed assembly compare each corresponding input with the input list and follow its consumers through FS-G06.

The [finite controls](controls.py) use the Python 3.9 standard library. I ran them on CPython 3.9.6 with and without optimization. From this directory in the project tree, the following commands check the manifests and compare both outputs byte for byte with [controls.txt](controls.txt).

```sh
export LC_ALL=C
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c inputs.sha256
python3 -I -B controls.py | cmp - controls.txt
python3 -I -B -O controls.py | cmp - controls.txt
```

* **FS-T01.** The square-walk test counts signed crossings of a fixed ray for the normal strips of FS-H03 with turns from \(-9\) to \(9\). It also checks the centered triangle and its nonzero determinant for the four-dimensional failure. These are calculations of obstructions for the specified choices.
* **FS-T02.** Rational piecewise affine folds at scales \(2^{-2}\) through \(2^{-130}\) check both the repeated value and the large displacement slope in FS-G02. The positive check is the relative secant margin \(47/64\) of FS-G03.
* **FS-T03.** For base and fiber degrees from zero through seven, excluding total degree zero, enumerate every shuffle by positions of the base steps. Among 12,868 shuffles, 56 pass the initial-step and maximal-front test of FS-C05. On those tails the cone evaluations with at least two selected tail indices through \(t=5\) vanish. The test also finds 252 differences for \(t=1\) counting choices of tail position, and eight nonzero comparisons at loss two and \(t=2\). These counts test the combinatorial support calculation only.
* **FS-T04.** For genera one through eight perform 37 successive integral symplectic transvections, checking their inverses and 7,548 pairing entries. All 259 malformed lists in genera at least two show the same index-two defect by the minor and congruences of FS-G06. The last sign test concerns the two endpoint determinants of FS-G05. None of these checks decides existence of a Whitney disk.

No listed computation is a premise of the theorem. The tests make failed variants reproducible. A further formalization would profit most from isolating the numerical domains of the chart-class operations in FS-C03 and the two successive filtration reductions in FS-C05. Both are sensitive to the order of quantifiers, particularly when lists of cuts and chains are unbounded.
