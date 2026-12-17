# How the argument developed

See [targets](PROJECT.md), [claim inventory](LEDGER.md), [findings](FINDINGS.md) and [hash manifest](SHA256SUMS).

1. The initial proposal was to use the $64$-point chart over $\mathbb F_2$ on larger additive spaces. The polar pairing alone over a group of exponent two does not control quarter-integer loop modes. A simple diagnostic was to use order-three modes on a triangle. The general obstruction uses a signed seven-term identity valid at every modulus. Moving one term through four others gives the [35-edge test](obstruction.tex) and its Boolean realization. The preserved [first text](drafts/01-obstruction.tex) differs in the notation for ranks. [Current PDF](build/obstruction.pdf).
2. We then considered transfer of the full joint moment at one additive point. [The development notes](notes/stars.md) give the signed two-defect construction, the radical issue and the replacement by absolute sums in a suitable quotient. The notes distinguish an abstract counterexample from the separate coupled-waves example there. The crucial extra assumption is diffuseness of every nonzero cyclic projection. See also the [signed control](checks/stars.py).
3. The [initial diffuse draft](drafts/01-diffuse.tex) used [the longer flags argument](drafts/01-flags.tex) for the non-isotropic terms. [The extended version](diffuse.tex) adds disjoint windows, the exact finite order of tolerances and the repeated-position filters. [PDF of this route](build/read.pdf). The [independent interval audit](notes/flags-audit.md) includes an extension to a general exterior via continuous rounding of finite names.
4. In the diffuse case only the smallness on projected tuples is needed. [The replacement proof](direct.tex) works by induction on annihilators instead of using a stable interval. [The manuscript selection](short.tex) combines it with the sampling lemmas and retains the disjoint-window estimate. [PDF](build/read-short.pdf). The three previous combinations are [01](drafts/01-short.tex), [02](drafts/02-short.tex) and [03](drafts/03-short.tex), with the matching small merge scripts in `drafts/`. [The application audit](notes/moment-audit.md) checks how the chosen finite estimates enter the Gaussian argument.
5. A reader pursuing a different positive result could ask whether a restricted non-diffuse model satisfies another marked-label conclusion. The signed example rules out using just bounded character moments and consistency. A proof would need additional hypotheses or a different target. The assembled project addresses other cases by distinct arguments.

All draft manuscripts and scripts here are actual working files, with the exception of the clearly identified pinned copy of another in-project module. The text under `notes/` is a mathematical account of the arguments and checks, including the unsuccessful ones. The chapter numbers and hypotheses in each dated reading refer to its pinned source. No raw communication is needed to use the files.

## Replay

From this folder with CPython 3.9.6 or compatible Python 3, the following commands use only the standard library. Each also works without any other source directory. The last command checks byte equality of the merged manuscript. Use `--write` on a separate development copy to reconstruct it.

```sh
python3 -I -B checks/chart.py
python3 -I -B checks/stars.py
python3 -I -B checks/diffuse.py
python3 -I -B checks/make_short.py
shasum -a 256 -c SHA256SUMS
```

Recorded outputs are [chart](results/chart.txt), [stars](results/stars.txt), [diffuse](results/diffuse.txt) and [short](results/short.txt). All three small controls are diagnostics. Mathematical proofs do not infer a universal statement from the samples. The checks have no imported code other than standard library modules. In particular the Gaussian root calculations are exact integer computations.

TeX wrappers [read-short](read-short.tex) and [read](read.tex) use AMS article packages. The second expects `../moments/flags.tex` at the digest in [HB-F](notes/flags-audit.md). If the sibling edition changes, replace the input path in a working copy with `drafts/01-flags`. With Tectonic 0.17.0 and its populated cache the commands were

```sh
mkdir -p build
tectonic -C --keep-logs --outdir build obstruction.tex
tectonic -C --keep-logs --outdir build read.tex
tectonic -C --keep-logs --outdir build read-short.tex
```

The local cache was specified by `TECTONIC_CACHE_DIR`. The [three](results/obstruction.txt) [build](results/read.txt) [records](results/read-short.txt) show the results. No missing references or overfull warnings occurred in these runs. PDF byte identity depends on renderer and metadata. The manuscript digest fixes the mathematical edition.

