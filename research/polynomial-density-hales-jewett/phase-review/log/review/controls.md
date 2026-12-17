# Control runs

17 December 2026 UTC. All tests were run in the isolated Python standard library, Python 3.9.6. The programs, outputs and original test data (small constants defined within the programs) are in the [manifest](../SHA256SUMS). They are intended as diagnostics. They make no search or proof by computation essential to any theorem. The scripts raise on failed checks even if built-in assertions are disabled. No external table, random seed or network access is used. Run the following commands from the directory containing [PROJECT.md](../PROJECT.md) with the handoff's sibling layout. Each comparison should produce no difference.

```sh
python3 -I -B checks/frames.py | diff -u results/frames.txt -
python3 -I -B checks/ellipse.py | diff -u results/ellipse.txt -
python3 -I -B support/checks/selector.py | diff -u support/results/selector.txt -
python3 -I -B support/optimal/checks/torsion.py | diff -u support/optimal/results/torsion.txt -
python3 -I -B support/optimal/checks/paths.py | diff -u support/optimal/results/paths.txt -
python3 -I -B checks/assembly.py | diff -u results/assembly.txt -
shasum -a 256 -c SHA256SUMS
```

## PC-X01 · Orientation, signs, adaptive frames and secants

[frames.py](../checks/frames.py), [output](../results/frames.txt). Four test inputs use Gaussian integral exponents and explicit missing values for a nonconstant diagonal. For each full path, the sum over equatorial outcomes with the doubled scalar scores agrees exactly with the ordered restriction's matrix pairing after clearing the orbit normalization. The identity check covers every off-diagonal word pair and the reverse-conjugation control finds unequal values on every input example. The identity on replacing doubled scores by a contracted disk input is tested at all fourth roots on these examples. The fixed third and fourth examples use occupation factors 32 and 4. Omitting the factor changes a nonzero trace. The two-endpoint rank-one example gives value one before normalizing a mass of one half, and two afterwards, detecting the invalid conditional estimate addressed in PC-M05.

The same script checks 28,782 secants at $2\le d\le9$, $2\le v\le24$ for the separate support alphabet, full position symmetry and the ordered case. They include 630 with $d>v$, and 2,232 full overlaps from an initial size below $d$. Keeping only the ordinary last increment fails in 486 cases. These computations test the exponent arithmetic and finite filter, not the general random-placement argument.

## PC-X02 · Geometric grouping

[ellipse.py](../checks/ellipse.py), [output](../results/ellipse.txt). Enumerates the valid rational triangle side lengths of denominator 240 with positive excess. Across 20,078 points and 16 nonempty groups, the smallest allowed final modulus tests the worst surplus in each class. Forcing the same very low final modulus outside the class gives the indicated failures in all three families. The sum of the scalar bounds is $209/2$. The other part computes the disjoint derivative formulas with exact rational probability weights for two populations on 64 sites, sizes at intervals starting at 1, 4 and 16, and all binary signs for the two singleton and three pair types. All 384 earlier-later tests passed. Replacing the disjoint shifted average by a product without a shift error fails in 369 tests.

## PC-X03 · Labels and stability

[selector.py](../support/checks/selector.py), [output](../support/results/selector.txt). Enumerates every full-rank binary map from dimension four to dimensions two and three. Boolean inversion gives the selected support bits. The kernel fraction on every nonempty support is $1/5$ and $1/15$ respectively, and inserting a constant term changes the test. Every prescribed two-endpoint pair in those cubes satisfies the deletion and half-open threshold bounds. There were respectively 452 and 7,052 failures of the closed-threshold variant. A small two-batch model tests the exact binomial swing budget over 256 exteriors with four patterns of altered bits. Of these, 88 show dependence on the votes being changed. A separate uniform correction of three out of nine eligible points has the required nonpositive covariances and variance $5/324$ on the displayed test set. These small parameters are component checks, not the asymptotic construction.

## PC-X04 · Integer relations

[torsion.py](../support/optimal/checks/torsion.py), [output](../support/optimal/results/torsion.txt). Determinants by integer-preserving elimination test 111 prime-power increments of root orders and 160 divided-derivative congruences. Six mixed orders have norm one on a direct jump from one. The coefficient inequalities hold in 990 steps of sampled chains, least exponent margin 28. A reduced Fourier kernel on five coordinates at degree three has only its zero term at bandwidth five. At bandwidth six it sees two nonzero relations failing the primitive-root condition. This adverse case uses a toy degree and bandwidth outside the theorem. A modulus two grid accepts a further invalid exact moment vector. These are independent checks on why the proof constrains the order chain, kernel bandwidth and coefficient grid separately.

## PC-X05 · Expansion across branches

[paths.py](../support/optimal/checks/paths.py), [output](../support/optimal/results/paths.txt). A three-root palette with a binary sign calls for order six. Exact arithmetic is in the basis $1,\zeta_6$, using $\zeta_6^2=\zeta_6-1$. The example has 32 adaptive paths and 12 successes with distinct correction records. Four prescribed lower assignments give successful masses $448,384,368,400$ over 1,024. The real-part norm, path scale and cubic expansion agree on all 32 words in each assignment. Conjugates and products remain sixth roots. Forgetting the binary sign or the averaging denominator is detected. The earlier [variant](../support/optimal/drafts/01-paths.py) gave identical successful masses on its four slices, as shown in the [first output](../support/optimal/drafts/01-paths.txt). The revised example varies the lower data to exercise different masses. Both tests passed, using the same theorem.

## PC-X06 · Joining to the manuscript

[assembly.py](../checks/assembly.py), [output](../results/assembly.txt). This supplemental comparison reads the two source snapshots named in the [claim ledger](ledger.md), checks the three recorded indices, checks the exact four fragment inputs and compares their lines to the integrated manuscript after the nine printed reference substitutions. All four match, with 24 distinct labels in the local prefix. A missing or different digest, insertion or duplicate label aborts the check. It is a version check and requires only the archived source tree. It does not assess the truth of claims referenced in that tree.

As a separate layout check the complete draft was compiled with Tectonic 0.17.0 in cached mode. For example, with a populated Tectonic cache, run `mkdir -p .proof` and `tectonic -C --keep-logs --outdir .proof ../../phase-root/log/drafts/01/scales/scales.tex`. The inspected run showed no undefined references or overfull boxes. Typesetting cache files, temporary wrappers and generated preview copies are outside the manifest.
