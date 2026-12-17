# Checks on the abc working collection

[Scope](PROJECT.md) · [Guide](RESEARCH.md) · [Hashes](SHA256SUMS) · [Original path edits](original-layout.patch)

## Findings

| ID | Text and use | Result |
| --- | --- | --- |
| A3-01 | [Four exponentiations](four/abc4.tex), SHA-256 `6e5fc63fa698171eb2dd30896ecce8964e836ea4ac1319ba7927c9d131c3cfcf` | Reused the [arithmetic](four/checks/wt4-author.md) and [geometric](four/checks/wt4-polar.md) checks at their stated module hashes. The module assembly and archived TeX agree. The earlier [price comparison](../../releases/v1.24.0/erh.tex) is a dependency. This is a working copy, with no new release verdict. |
| A3-02 | [Basic three-level reduction](attempt/arrays/checks/partial.tex), `e50837b2710d65ff691e9b01f997e26bdf4ddfd8cc2a7417feb9548ed7c2b475` | [AR3-C01–08](attempt/arrays/checks/arithmetic.md) cover its use of the fixed earlier arithmetic, the place and degree estimates, simultaneous tests and finite variant. Its obstruction is assumed. The finite variant gives no comparison of prices. |
| A3-03 | [Branch reduction](attempt/arrays/checks/branch.tex), `ff95fffe7d4de461ebcdc55dfc906cc59c98391234eed0568389bfaa4316165e` | The [additional centers](attempt/arrays/notes/branches.md) permit $k=3^{200X}$ with $\log(r/d)\le100Q\log L<n$. Distinctness is used only for nonzero records. The extra row variables do not cost an extra factor $k$ in the count. Translation is by target minus helper, and each support block uses its own center. AR3-C03–07 cover these estimates. The required obstruction is stronger in some respects than A3-02. |
| A3-04 | [Exact matching and costs](audit/parameters.md) | One-dimensional interpolation survives the change of coefficient field. Conjugating the offset in the upper-right entry can take it outside the common lattice. The scalar correction for other places does not address this issue. AX3-5 gives a joint rank estimate under explicit assumptions. AX3-6 rules out a shortcut based on per-label errors. |
| A3-05 | [Cyclotomic family](attempt/arrays/checks/cyclotomic.tex) | At the working revision the free units and omitted coordinates solve the equations identically. Univariate division recovers the whole polynomial stack, provided the stated degree bound applies also to every extra index. Teichmüller lifting is multiplicative and cannot be distributed over an addition. Check the parameter map before using the certificate. |
| A3-06 | [Ordinary-row test](audit/ordinary.md) | For the indicated fixed order $T$ the integer system has fewer than $e^X$ columns. A pivot minor suffices to span the modular kernel for all but finitely many primes. The weighted-degree cost is at most $TH/16$, against the available $TH/8$ before rounding losses. A cheap ordinary row separating the target would suffice. See A3-07 for the obstruction. |
| A3-07 | [Full-family degree bound](attempt/arrays/cyclotomic/projection.tex) in the [new assembly](attempt/arrays/checks/cyclotomic.tex), `483d8aefef1a3095e6f031edbade86935591379fd0906e4cd9b079c199f557e8` | [AR3-Y01–08](attempt/arrays/checks/cyclotomic.md) cover both A3-05 and the new argument. For a permitted choice of representatives any row in the stated degree range killing the Laurent difference kills the first block as well. The [earlier assembly](audit/cyclotomic-01.tex) omitted this argument. |

## Assembly and reproducibility

Starting in this folder, with Python 3.12.14 and ordinary integer arithmetic, run the following on a disposable copy. The three assembly scripts rewrite only their own TeX output and input digest lists. The versioned paths within their hash lists are source basenames. Each script selects the actual module. TeX compilations can be made in a separate directory to keep the existing logs and PDFs.

```sh
python3 -B four/combine.py --verify four/abc4.tex
(cd four && LC_ALL=C shasum -a 256 -c drafts/assembled-01/modules.sha256)
python3 -B attempt/arrays/checks/build.py
python3 -B attempt/arrays/checks/build-branch.py
python3 -B attempt/arrays/checks/build-cyclotomic.py
(python3 -B four/checks/check_integer_copy.py && python3 -B four/checks/check_polar.py) | cmp - audit/controls.log
LC_ALL=C shasum -a 256 -c SHA256SUMS
```

The [two earlier diagnostics](audit/controls.log) test small copy identities, graded translation and counting, including failures of proposed variations. They are examples. The mathematical reductions rely on no large numerical run. The old [operator test](four/osc3.cpp) accompanies [a different attempt](four/wt-height-attempt.md) and supplies no premise here.

I checked the four supplied PDFs with pypdf 6.21.4 and recompiled clean copies of the TeX with Tectonic 0.17.0. PDF metadata may differ. The pages matched the supplied files at scale 0.65 in PDFium, all internal destinations resolved and no overfull boxes or undefined references were reported. These are file checks, separate from proof review.

| Paper | Pages | Internal links |
| --- | ---: | ---: |
| Four levels | 55 | 341 |
| Basic | 26 | 139 |
| Branch | 25 | 127 |
| Cyclotomic | 27 | 121 |

Any further substantive revisions need new source hashes and rereading of affected arguments. This record does not turn a proof conditional on a mathematical obstruction into a proof of that obstruction.
