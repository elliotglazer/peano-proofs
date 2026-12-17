# Route and replay

See [PROJECT.md](PROJECT.md), [LEDGER.md](LEDGER.md), [FINDINGS.md](FINDINGS.md) and [the intensity review](notes/low-energy.md). The old ordered-square argument obtained approximate Gaussian vectors. Here the controlled coordinate already belongs to the extreme tuple, so a matrix of invariant second moments and exact conditional Wick identities suffice. The measurable data in a selected Gaussian direction need not be jointly nonsingular. The proof of `ga:covariance` extracts countably many finite phase matrices and changes only finitely many independent blocks at each step. This avoids any assertion of absolute continuity for arbitrary infinite products. The ordinary-edge interpolation uses shifts of subgroup labels and does not require a loop phase or a simultaneous law on uncountably many translates.

[First scalar phase proof](drafts/00-phase.tex), [early wrapper](drafts/00-read.tex), [covariance](drafts/01-covariance.tex), [Gaussian](drafts/01-gaussian.tex), [edge interpolation](drafts/01-edges.tex) and [conditional moments](drafts/01-moments.tex) retain the working stages. The changes since those drafts are identified in [FINDINGS.md](FINDINGS.md). The handoff includes original proofs and tests. The old helper from [the binary proof](../bridge/short.tex) was adapted with new scope and notation.

Run from this directory with Python 3.9.6 or compatible standard library.

```
python3 -I -B checks/weyl.py | diff -u results/weyl.txt -
shasum -a 256 -c SHA256SUMS
```

The [reader](read.tex) expects the sibling modules listed in [INPUTS.sha256](INPUTS.sha256). On the recorded inputs a local typesetting check used Tectonic 0.17.0 with a populated cache and `tectonic -C --keep-logs --outdir build read.tex` after creating `build/`. References outside this partial reader belong to the parent assembly. Build outputs are disposable. For a later revision compare the sibling digests and retest any amended hypotheses and consumers in the assembled document. In particular the choice of compatible charts must allow a genuinely common arbitrary exterior. A larger pair alphabet needs an additional argument replacing the all-sites bit experiment. It is outside the scope of this component.
