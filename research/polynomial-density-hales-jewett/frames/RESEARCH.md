# Reading guide

Start with [scope](PROJECT.md) and [proof inventory](LEDGER.md). In the pivot argument a bound for each fixed pattern is insufficient for the later Fourier coloring. We replace the pivot distance \(D\) by the positive kernels \(s^D\) and use singleton and pair repetitions to obtain a uniform bound. In the count argument the density on parameters in a single frame does not itself furnish a common density across frames. Its conditional mean has a denominator depending on the observed support. The transition multipliers then fix exactly that observable density on the selected quotient. The estimates use the size of a final chart before protecting the relevant large Fourier coefficients on the larger chart.

The [geometry](drafts/01-geometry.tex) and [frames](drafts/01-frames.tex) files have second and third versions in [drafts](drafts/). The third versions are the active texts. These, [the diagnostic revisions](drafts/01-densities.py), [the Fourier-mask test revision](drafts/01-mix.py) and their earlier output are original working files. The [mask review](notes/mix.md) and [sampling review](notes/sampling.md) preserve an application check, including the counterexample to a preliminary symmetry shortcut. [FINDINGS.md](FINDINGS.md) identifies what changed and the limits of these reviews. [INPUTS.sha256](INPUTS.sha256) records sibling versions. For an updated assembly compare the wording of each input and recheck the actual application. In particular the new independent matrix in the congruence comparison is required to have a fixed law jointly with the retained data. Conditioning on the entire original response in that comparison would require a different argument.

Diagnostic replay from this folder, Python 3.9.6 standard library, with assertions enabled.

```
python3 -I -B checks/densities.py | diff -u results/densities.txt -
python3 -I -B checks/mix.py | diff -u results/mix.txt -
python3 -I -B checks/sampling.py | diff -u results/sampling.txt -
shasum -a 256 -c SHA256SUMS
```

The [reader](read.tex) uses Tectonic 0.17.0 and a populated cache. Create `build/` and use `tectonic -C --keep-logs --outdir build read.tex`. The partial reader is for the local sections, not the parent bibliography or every other cross-reference. Local build outputs are disposable. The elementary tests check signs, normalizations and finite examples. No search, empirical estimate or computer verdict is used to derive the theorem.
