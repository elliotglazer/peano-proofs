# Handoff checks

17 December 2026 UTC. Research and checking by the arithmetic contributor to the three-exponential attempt. This is an author read of a research guide and its finite tests. It relies on the named predecessor records for the paper proofs. It contains no independent review of the full PA papers or of the external proof library.

## Version and scope

* Read [T3H-01–03](PROJECT.md) for the scope. [R29](../../../releases/v1.25.0/abc.tex) begins `7b2fff0e`. The [R32 working text](../four/abc4.tex) begins `6e5fc63f`, the [release](../../../releases/v1.28.0/abc4.tex) `277a9e09`. The [verification record](../../../verification/four-level.md) distinguishes these at A4-1. Its A4-HO1 and A4-HO2 fix the subsequent arithmetic and comparison work incorporated here. No later theorem is presumed.
* The two conditional texts begin `e50837b2` and `ff95fffe`. The cyclotomic and variable-lift papers begin `483d8aef` and `f9282f50`. The triangular note begins `c0aabdf0`. See [direct sources](checks/sources.sha256) for full hashes, with paths **from the Peano root**. [The original source map](../CHECKS.md) gives the earlier development and objections. [The manifest here](SHA256SUMS) covers the supplement, with paths **from this folder**.
* The [R32 label register](../../../verification/r32/print/labels.tsv) contains several articles. Only its `abc4` rows give the line numbers used in this guide. The old manuscript numbers after the changed opening cannot be substituted verbatim. A separate check matches each printed result number named in the line-range guide to the corresponding entry in this register. The retained ranges refer to the versions in the direct sources. Earlier Markdown pages are cited by file with their result IDs in the text.

## Claim checks and remaining hypotheses

| Item | What was checked here |
|---|---|
| T3H-01–03 | [A4-1 and A4-S](../../../verification/four-level.md) use the same $N$ and maximum. Raising to power $N-1$ is monotone on the positive inputs. The external index is $n=N-2$. [ABC-I05](../../abc/checks/inputs.md) distinguishes a specification with a placeholder from the implementation. The separate prime criterion is still needed to import the sharper bound into PA. |
| T3H-04 | Read the quantifiers and signs in [Theorem 4.1](../../../releases/v1.28.0/abc4.tex#L643-L744) against the [basic](../attempt/arrays/modules/target.tex) and [branch](../attempt/arrays/branch/target.tex) hypotheses. In particular the latter ask for split primes and every place above them, the same matrix on all helpers at that place and the target difference in the indicated order. There is no argument applying Theorem 4.1 directly to those data. |
| T3H-05 | [A4-P, A4-R and A4-C](../../../verification/four-level.md) govern the polynomial and rank uses. Check the cap with $\rho\gamma q< b'+1\le2b'$ for $b'\ge1$, giving $na_{\rm jet}q\le n\beta b'/2$. The full ratio $C_{\rm dim}$ remains in the repair. $R_0B_0=2^{584}s^{42}$ follows by multiplying the powers before taking the outer tower. |
| T3H-06–07 | Rechecked the mark and linear-modulus counts in the [basic assembly](../attempt/arrays/checks/partial.tex), and the enlarged row and column factors in the [branch assembly](../attempt/arrays/checks/branch.tex). In particular $6s$ groups use at most $18s$ records besides the two coordinates, two Bézout entries and $2(2s^2+3)$ residue entries. $X=2^{1224}s^{240}$ and $s=2^{4N}$. The branch selector only proves separation on ordinary jets. See [AR3-C](../attempt/arrays/checks/arithmetic.md) for the original mathematical checks. |
| T3H-08 | Specialization of [AX3-4](../audit/parameters.md). $T^3-2$ has no rational root and is cubic. The unique root modulo $125$ is $53$. The derivative modulo five is a unit, so the lifted root differs from $3$ to order exactly two. The commutator and offset tests use the rational power basis itself, with no floating-point approximation. |
| T3H-09–10 | [Proposition 6.1](../../../releases/v1.28.0/abc4.tex#L1532-L1583) and [Lemma 8.2](../../../releases/v1.28.0/abc4.tex#L2773-L2898) distinguish a common quotient from individual ranks and require an unsplit vertical estimate. The test with nine projections gives the smallest possible common kernel despite low individual ranks. In the placement estimate $6\cdot4\cdot 2^{18}<2^{23}$ and $Q R R_0^5/n=2^{186}s^{-68}$. Using the old geometric scale in that factor is essential. This is one expense, with the full replacement still open. |
| T3H-11 | For the offset polynomial the derivative argument needs a unit and $s\ge2$. The [determinant calculation](../attempt/arrays/notes/displacement.md) needs its leading matrix invertible and the lower Taylor columns controlled jointly. Checked the linear coefficient $24-18=6$ in the negative example. The price statements concern the specified groupings and sites. |
| T3H-12 | In [AR3-X07–09](../attempt/arrays-next/notes/triangular.tex) subtract the unequal positions before grading, and keep the cost of every inserted coefficient. Checked the first omitted term at order $2J+1$ directly. In [AR3-X04–05](../attempt/arrays-next/notes/carry-rank.md) the rank of a polynomial carry precedes specialization. The determinant test on tags needs one fixed matrix. |
| T3H-13 | [AR3-Y](../attempt/arrays/checks/cyclotomic.md) and [AX3-1–3](../audit/ordinary.md) require exact identities on the Laurent family. Interpolation includes every external entry and the ordinary obstruction uses the stated choice of representatives. The [angular endpoint](../attempt/price/modules/angular.tex) cannot automatically extend to the lower band because the indicated power vanishes on the jets while retaining coefficient one. |
| T3H-14 | [AR3-V](../attempt/arrays-next/checks/author.md) has variable positive slots, while the target transport requires specified reductions. [AR3-X06](../attempt/arrays-next/notes/profile.tex) tests the assumption from [AX-03](../four/attempts-price.md) with a fresh profile even after differentiating. The degree inequality uses three distinct linear factors. |
| T3H-15–16 | [AR3-X11](../attempt/arrays-next/notes/units.tex) gives an upper and lower absolute-value bound in an extension. [T3-P28](../attempt/price/checks/three-route.md) permits a prescribed weighted loss of places. Neither yields the common movement. [The alternate criterion](../../abc/notes/alpoge-criterion.md) requires one prime for the full null space. |

## Diagnostics

[The example program](checks/examples.py) produced [these results](checks/examples.txt) using exact integers and rational numbers. [The source audit](checks/read.py) checks links in live Markdown only, the [line-range keywords](checks/anchors.tsv), pinned digests, the old manifest and the R32 printed labels. [Its output](checks/read.txt) identifies every checked line range. These checks verify locations and small examples. They do not certify the implications for general parameters.

[The existing R32 replay](../../../scripts/check_four_level.py) also gave the [saved output](checks/r32.txt). It reconstructed the earlier source layout in memory, compared the assembled and released papers, checked the two sets of handoff files and repeated the finite controls. Its last line states the limit of that check.

Used Python 3.9.6, standard library only. In this folder in the archive, repeat with the following commands. Compare the displayed output with the named text files above.

```sh
python3 -B checks/examples.py
python3 -B checks/read.py
python3 -B ../../../scripts/check_four_level.py
shasum -a 256 -c SHA256SUMS
```

For a separate copy of this folder, give the checkout root as the positional argument to `checks/read.py` and run the R32 script from the same checkout. The option `--inventory` prints the direct-source manifest instead of comparing it. The normal check never updates that manifest.

## Revision record

[Draft 01 overview](drafts/01/README.md.txt), [scope](drafts/01/PROJECT.md.txt), [arithmetic](drafts/01/RESEARCH.md.txt), [tests](drafts/01/TESTS.md.txt) and [limitations](drafts/01/LIMITS.md.txt) preserve each page at its initial drafting stage. Read their relative links **as if the pages were beside this file**. They are historical bytes and may reference material completed later. Use the live pages for the corrected closing delimiters, the status of the outside result, line ranges, branch and rank clarifications, and the extra tag test. The [initial audit program](drafts/01/read.py.txt) tried to check the labels of other articles against the abc paper. The first unrelated entry `eq:scale` exposed this scope error. The live check selects the 154 rows for `abc4` before matching lines and checking the 19 requested numbers. This affected no mathematical statement.

[Overview](README.md) · [Progress](RESEARCH.md) · [First test](TESTS.md) · [Limits](LIMITS.md)
