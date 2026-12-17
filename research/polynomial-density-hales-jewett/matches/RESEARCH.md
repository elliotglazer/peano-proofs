# Route and reproducibility

Read [PROJECT.md](PROJECT.md) for the local scope and [LEDGER.md](LEDGER.md) for the assumptions, provenance and applications. The manuscript sections are original argument reconstructions in the shared arithmetic setting. They follow the chapter order of Hexagon 2612.02600v1 but use inner products linear in the second variable. The incident list proof constructs its countable family directly by positive-mass balls of projection matrices. The product proof separates the use of independent columns from later products on intersecting sets of observations. The graph functions are indexed by finite truth tables, even when a succession of intersections gives the convenient identity.

The first substantive drafts are [transport](drafts/01-transport.tex) and [packets](drafts/01-packets.tex). The transport text is unchanged. The [second packets text](drafts/02-packets.tex) is the current copy. [FINDINGS.md](FINDINGS.md) records the refinements and review scope. [The local algebra model](notes/orbits.md) explains the comparison tests and deliberately incorrect variants. It also explains why using a common packet coefficient is essential when taking a graph intersection. No search over arrays or essential computation is required.

For the exact diagnostic, from this directory run the following with a standard-library Python. The recorded run used Python 3.9.6.

```
python3 -I -B checks/orbits.py | diff -u results/orbits.txt -
shasum -a 256 -c SHA256SUMS
```

The [reading wrapper](read.tex) expects `../arity/preamble.tex`. The local typesetting check used Tectonic 0.17.0, a populated cache and `tectonic -C --keep-logs --outdir build read.tex` after creating `build/`. In isolation it lacks the surrounding theorem labels and bibliography, which the parent assembly supplies. The build outputs are disposable. All substantive local text, drafts, controls and expected output are covered by the manifest.

When assembling a subsequent version, recheck the upstream positive slice and leaf identities, the new law's ordered stationarity after bundling, the use of a single physical transverse axis at every intersection and the final conditioning used to read the leaves. The parent release's evidence must bind the joined text, including any amended upstream sections.
