# T03 · The Ree exponent and conjugacy

[Target and scope](PROJECT.md) · [proof and source checks](REVIEW.md) · [computations](COMPUTATIONS.md) · [additional working argument](Explicit.md) · [digests](SHA256SUMS)

**Result.** Given the T01 action and character data at $q=3^f$, odd $f\ge3$, the exponent of the field automorphism in the group law is $j=(f+1)/2$. Any two such actions at the same $q$ are conjugate. Both the point map and the induced isomorphism of the original multiplication tables are obtained by finite constructions in $I\Sigma_1$. The case $q=27$ is included. The argument uses no assumed instance of a Ree model.

## Assembly

Use the [Part VI preamble](../../Abelian/preamble.tex). Include these chapters in order after the [T01 group law](../T01/05-law.tex) and before the [T04 model](../T04/01-model.tex).

1. [01-thompson.tex](01-thompson.tex) gives the input `t03:data`, inversion at seven, the nine-letter construction, two product identities and Theorem `t03:thompson`.
2. [02-exponent.tex](02-exponent.tex) gives Theorem `t03:exponent` from the field identity alone. The digit bounds reduce the proof to two finite checks. Both implementations and their common inputs are pinned in [the computation record](COMPUTATIONS.md).
3. [03-conjugacy.tex](03-conjugacy.tex) proves Theorem `t03:conjugacy`, including the first-coordinate obstruction, the line argument and the construction of both maps. Proposition `t03:explicit` proves the normalized formula on the abelian layer, independently checked by `t04:coordinates` in the model.

**Status.** Checked implication from Definition `t03:data` with the earlier trivial-field theorems used for the signed character column. The field theorem has only its displayed arithmetic premises. No T03 step requires a catalogue answer on a proper section. Applying this to an arbitrary initial centralizer requires the field-image exclusion when present and a separately verified second action. The [outgoing witness](../T04/02-witness.tex) is responsible for the application to the fixed matrix group, including its quotient labels at tag $2$, index $(14,0,3,f)$. The status here does not declare the complete classification or a release.

## Research handoff

The baseline is `a353e318d13a88a08780c78c7e65853d8389bec6`. The earlier mathematical notes [R4](../../HighRank/projective/ree/04-thompson.md), [R5](../../HighRank/projective/ree/05-exponent.md), [R6](../../HighRank/projective/ree/06-uniqueness.md) and the [dependency check](../../HighRank/projective/ree/Dependencies.md) remain in place. The three chapters are new manuscript versions with their hypotheses and computations made explicit. [Explicit.md](Explicit.md) is the additional working argument giving a normalized constant and a trial function, subsequently incorporated as the final proposition. [local_checks.py](local_checks.py) and [small_action.py](small_action.py) preserve the finite checks of the action and the smallest field. The [driver](replay.py) also compares all candidate lists.

## Independent checks for the assembly

* [VI.8–10](Review-08-10.md) checks the induction for Proposition VI.1.3, the extension of the odd actions and the lifting of the simple factors. The common-centralizer intersection in VI.8 has an explicit clarification.
* [T02](Review-T02.md) checks the field-image exclusion through fusion and the matrix on ordered pairs. It includes a second arithmetic check on the coefficient.
* [T04](Review-T04.md) checks the model, catalogue inputs and witness transport. The separate [matrix test](check_model.py) uses interpolation over the cubic field and compares the entire 19,684-point permutation with a reconstruction from the field formula and line intersections. Run `python -B -X utf8 check_model.py` from this directory. This review test is separate from the primary [arithmetic replay](replay.py).

The files are for assembly. This row changes no shared source, tag or release.
