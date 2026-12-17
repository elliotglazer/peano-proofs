# R39 · Reader and replay guide

[Scope](PROJECT.md) · [Claims, applications and findings](RECORD.md) · [Local hashes](SHA256SUMS)

## Reading order

The two threads can be read independently.

1. [Radius development](notes/radius.md) gives the candidate, the failed half-mass induction and the index-two repair. Read [the second-radius proof](gap.tex) and [the positive real bound](positive.tex) in this order. The real argument uses the quadratic and odd-order line estimates proved in the radial argument. It does not infer its sharper constant from the radius.
2. [Weighted development](notes/weights.md) explains the first scalar inequality and the need for signs of the constant and line pairings. The article puts [the mixed projection proposition](../../phase-walsh/log/split.tex) immediately before [the weighted calculation](weights.tex), followed by [the uniform finite-size application](../../phase-walsh/log/common.tex). The antecedents and quantitative uses are recorded under PBW-01 through PBW-06.
3. The two development notes are edited mathematical accounts for this release. All original TeX drafts and the check sources in this folder are retained. These notes exclude operational discussion and do not purport to be verbatim conversation records. Work on stronger thresholds lies outside the present scope.

## Version path

The [first radius draft](drafts/01-gap.tex) and [second draft](drafts/02-gap.tex) both precede the cyclic-four correction. The [third draft](drafts/03-gap.tex) is the current version. See PBG-04 for the exact correction and its effect. The [first positive draft](drafts/01-positive.tex) equals the current text.

The [initial mixed calculation](drafts/01-weights.tex) includes the final coefficients. The [second draft](drafts/02-weights.tex) reconciles table and word indices and gives the kind of the cited result. The [third draft](drafts/03-weights.tex) clarifies the position of the squares in two expectations and the binary line notation. The [fourth draft](drafts/04-weights.tex) makes a final wording correction in the application of the mixed comparison. Calculations and checks were repeated on these inputs.

The wrappers [01](drafts/01-read.tex), [02](drafts/02-read.tex), [03](drafts/03-read.tex), [04](drafts/04-read.tex) and [05](drafts/05-read.tex) are working versions. The second and third are byte-identical snapshots. The fourth was for local typesetting and lacked the mixed antecedent. [read.tex](read.tex) equals wrapper 05 and includes the fifth-root article's proof modules in order, after the finite gap sections. Run the current wrapper from this directory. It is a component test. Its local numbering of sections and draft label references to R38 differ from the finished articles, whose assembly uses the [printed-number map](../../phase-root/log/pairs.tsv).

## Replay

The checks use Python 3.9.6, the standard library and exact integer or rational arithmetic. They require no package or network. From this directory run

```text
python3 -B checks/gap.py
python3 -B checks/constants.py
python3 -B checks/weights.py
shasum -a 256 -c SHA256SUMS
```

Compare the three outputs to [gap.txt](checks/gap.txt), [constants.txt](checks/constants.txt) and [weights.txt](checks/weights.txt). The [phase enumeration](checks/gap.py) imports [old_disk.py](checks/old_disk.py), an exact copy of the [original PB-03 checker](../checks/disk.py). Its table generator is independent of the classified equality examples. PBG-08 describes coverage and the relation to the proof. The [constant replay](checks/constants.py) and [fiber and scalar replay](checks/weights.py) give additional checks. None is a premise used to assert universality.

The wrapper built with Tectonic 0.17.0 using the standard cached bundle. With the sibling modules in place, create a temporary output directory named `build` and run

```text
tectonic --keep-logs -o build read.tex
```

The checked source combination produced 31 pages, all labels resolved. The diagnostics and that build do not replace mathematical verification or the release's final assembly checks.
