# PA-08 · Replay and limitations

The three Python programs use only standard-library rational and integer operations. They provide diagnostics independent of the article's derivation. They are not premises of any mathematical result. Tested using Python 3.9.6, both normally and with optimization, on 17 December 2026 UTC. Run from this directory.

```sh
set -e
for name in averaging phases linear
do
    python3 "checks/$name.py" | cmp - "checks/$name.txt"
    python3 -O "checks/$name.py" | cmp - "checks/$name.txt"
done
shasum -a 256 -c SHA256SUMS
```

* [Averaging](checks/averaging.py) and [receipt](checks/averaging.txt). Compares both actual walks between consecutive subset levels for every entry through eight sites, including all levels with a negative coefficient of the identity. Checks the variance inequality for every real sign function at sizes through five sites. Replacing the exact coefficient by its lower bound fails as an identity. A repeated sample from inside a single small union detects the false unconditional independence shortcut.
* [Phases](checks/phases.py) and [receipt](checks/phases.txt). Checks both ordinary and randomized-chord decompositions on rational disk inputs, plus a negative check for the second-moment bound on a generic chord. Tests grouping, all disjoint contact differences and subset inversion on given Gaussian unit factors through degree four on six sites, including an arbitrary initial phase. Checks preservation of the product denominator. Verifies failure of contact cancellation for a nonunit value. Cross-checks moment error constants at selected degrees and integer starts, tests upper-half weights at odd and even lengths, computes the exact square constants \(k,r\), verifies both recovery error formulas at those values and rejects a larger subtraction of \(10^{-24}\) under the same lower estimate. This last check is not a counterexample to any stronger density result.
* [Linear estimate](checks/linear.py) and [receipt](checks/linear.txt). Computes all mask tests on up to four sites in dimension two for five mixing inputs by exact Walsh summation. Checks the first-order and pair-insertion inequalities and recombination of the symmetric telescoping identity. The perturbation of two nonzero labels gives the stated quadratic two-site excess with no one-site change. Moving mass to zero demonstrates that omitting the first-order term fails.

For a TeX smoke test with Tectonic 0.17.0, in an environment whose cache already has the requested fonts and packages, use

```sh
mkdir -p build/assembled
SOURCE_DATE_EPOCH=1797490800 tectonic --only-cached --keep-logs --outdir build reader.tex
cp ../phase-root/drafts/01/pairs.tex build/assembled/
SOURCE_DATE_EPOCH=1797490800 tectonic --only-cached --keep-logs --outdir build/assembled build/assembled/pairs.tex
```

The finite driver built cleanly. The initial local cache lacked the font lmbx8.pfb for the full assembly. A different already populated project cache supplied it and the assembly rendered. With that cache the resulting PDF had digest 97428b46c9001ee613e4fe49f7a44c00cbd4404f905e1cbfeff3177d6be607c6. The 01 source had one long line in the first version of the logical-mask recovery paragraph at lines 1392–1398. The integrating author has reworded this passage. No missing or duplicate reference in the reviewed assembly was identified. The assembly's [input inventory](notes/inputs-03.sha256) identifies both the combined source and line index. The byte ranges 438–617, 619–765, 4156–4238 respectively reproduce window.tex, sign.tex and linear.tex exactly. No output of the typesetter is relied on for any mathematical claim. Local build directories are excluded.
