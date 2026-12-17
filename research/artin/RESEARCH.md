# Artin holomorphy in PA

[Statement](PROJECT.md) · [TeX](../../releases/v1.26.0/artin.tex) · [PDF](../../releases/v1.26.0/artin.pdf) · [Inventory](VERIFICATION.md) · [Findings](FINDINGS.md)

Version 1.26.0, R30, 17 December 2026 UTC, is the first edition. It addresses the entire continuation of every nontrivial irreducible Artin product over an arbitrary number field. The arithmetic sentence says that no natural number passes a particular [finite test for a pole](modules/certificates.tex). The paper proves why the test captures that problem, and then excludes every such number in every candidate countermodel. The ordinary interpretation and the first-order assertion are distinguished in the [conclusion](modules/ending.tex).

## How the argument developed

1. The [earlier Artin and abc note](../erh/notes/artin-abc-pa-endpoints-2026-12-17.md) proposed certifying a negative winding on a closed contour. Several analytic factors could have zeros very close to each other or at the same point. Counting all factors in a single disk with strict Taylor inequalities handles both cases. It avoids the need to generate and certify a whole contour. The [classical working argument](notes/classical.md) gives the changes of plan, including the growth bound that makes the truncations explicit. It uses the earlier [Dedekind proof](../../releases/v1.24.0/erh.tex) before any argument about the sign of an Artin order.
2. [AS-1–6](notes/sources-classical.md) compare the exact statement, representation conventions, Euler factors and order formulas with the readable project of Alpöge, Anonymous and Claude and the OpenAI manuscripts. Taking a positive multiple of a character in the induction would leave a root to extract. [Integral induction](modules/finite.tex) avoids this. At a finite prime one needs the actual characteristic polynomial even at the ramified places. The [continuation proof](modules/artin.tex) compares the primitive factors and accounts for all the signs at infinity. The final form explicitly handles the formulation in terms of complex differentiability.
3. The [first interval plan](notes/line.md) records why a general transfer from residue-box experiments was not used and where the estimate for a common carry fails. The [comparison of methods](notes/line-sources.md) identifies the parts of project 14, OpenAI's ERH and height manuscripts, Chen's and Liu's preprints that influenced the proof. These sources are pinned there. We develop the needed assertions, including the [arithmetic height comparison](../height/RESEARCH.md), within the linked project.
4. In [§5](modules/interval.tex) all boxes have the same logarithmic length. A shifted cyclotomic carry can start on a prescribed label while keeping the conjugate contribution far away. The relative different accounts for the cost of passing to the larger field. The [limit check](checks/order-transfer.md) explains why the modulus is fixed until the end. In [§6](modules/laplace.tex) keeping a cell only when it follows an empty cell separates random starts. They become independent for every prime-power displacement. Averaging four phases then isolates the desired class correlation. Taylor positivity at a point of absolute convergence carries the sign to the boundary. At frequency zero the real zeta value and the phase calculation each matter.
5. [AR](checks/reader01.md) applies these results in the same interpreted model and checks the ordinary reading of the sentence. [AX](checks/final-challenge.md) tests the cases most sensitive to ramification, simultaneous choices and normalization. The [findings](FINDINGS.md) record a failed orientation diagnostic and its correction, among other objections.

## Files and versions

The working notes are mathematical files by the contributors. The two comparisons were written during source and argument checks. The handoff documents and the final linking of evidence were prepared during integration. External papers and repositories are cited in place. The [assembled text](drafts/assembly-01/artin.tex) and [individual sections](modules) are both included.

* [Classical drafts](drafts/classical) include the first four modules and the [Euler section at AC-0](drafts/classical/artin-2.tex). [AC](checks/classical.md) reads those identified versions. [AH](checks/classical-handoff.md) covers the added differentiability argument in AH-0.
* [AL](checks/line-referee.md) and [AT](checks/order-transfer.md) apply to the [earlier sign section](drafts/line/laplace-01.tex). The [first diagnostic](drafts/line/line_examples-1.py) and [its partial output](drafts/line/line_examples-1.out) document the failure at AL-7. The [corrected diagnostic](checks/line_examples.py) checks both character and matrix-entry sums.
* AR and AX read the released text. The [initial AX record](drafts/reviews/final-challenge-source.txt) is preserved. Its one incorrect version reference is annotated in [the current copy](checks/final-challenge.md). The original claim about the AC-0 hashes is superseded. [Digest concordance](../../verification/height-articles/digests.json) and [release index](../../verification/height-articles.md) bind the work to this edition. In an earlier record the hash controls even when the module linked now has different bytes.

From the repository root check the assembly and examples with

```sh
python3 -I -B research/artin/combine.py --verify releases/v1.26.0/artin.tex
python3 -I -B research/artin/checks/classical_examples.py
python3 -I -B research/artin/checks/line_examples.py
```

See [reproduction](../../verification/height-articles/reproduction.md) for roles, limits and full checks. Any extension to a direct oscillatory profile in place of separated boxes would need an estimate for the full diagonal energy, uniform in the number of steps after the inner limits. Such an extension is not an input to this edition.
