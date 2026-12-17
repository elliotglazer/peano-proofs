# PO5 · Research guide

R39, 17 December 2026. [Statement and scope](PROJECT.md) · [Inventory and findings](checks/ledger.md) · [File hashes](SHA256SUMS).

The question is whether the mixed Walsh and fifth-root analysis on a symmetric binary chart can control fourth moments uniformly at the binary input distribution. The first section was developed for projection bounds. The second was added when the mixed comparison required a sharp asymptotic coefficient under an additional small-collision hypothesis. All the mathematical notes, working fragments, complete module drafts, programs and evidence below are original project files. This guide indexes them. It does not replace the earlier versions.

1. [First investigation](notes/fifth.md). Counting nearby rank-two sums directly loses control near cancelling scalar pairs. Opposite-corner matching can hide both support sets. Randomly separating the shorter edge from the longer edge's additional coordinates retains enough information at each of two matched ends. This works on isotropic lines and combines with independent complementary projections on planes. See po5:rectangle and the proof of po5:fourth in [the first module](fifth.tex).
2. [Initial fragment](drafts/01/initial-fragment.tex) and [first complete draft](drafts/01/fifth.tex). The latter is the manuscript version. The exponent error of the fragment and the overstrong finite equality test are both documented in the first investigation. [Original test](drafts/01/first-check.py) · [partial output](drafts/01/first-check-stdout.txt) · [failure description](drafts/01/first-check-result.md) · [repaired controls](checks/fifth.py) · [output](checks/fifth.txt) · [proof check](checks/fifth.md).
3. [Nearby-label investigation](notes/sparse.md). Exact pairings give the sharper coefficient. Sparse nonexact tuples can contribute even when every two columns have small inner product. A second random split puts both short directions on the same side. Removing one maximizer in each complementary fiber leaves exactly the excess mass controlled by close *distinct* labels. The note includes a supplementary support rescaling and explains the need for a margin when labels are restricted.
4. [Corrected reconstruction of the early notation](drafts/01/sparse-corrected.tex), [retained D02 draft](drafts/02/sparse.tex) and [second module](sparse.tex). The original D01 file was displaced by the test reader. The corrected reconstruction matches the independently recorded eight-digit digest prefix. The [provenance record PO5-F6–F7](drafts/01/sparse-provenance.md) documents both attempts, the correction of four summation commands and the limit of the hash comparison. The [first reconstruction](drafts/01/sparse-reconstruction.tex) and [earlier guide](RESEARCH-d1.md) are superseded. The [first test](drafts/01/sparse.py) and [output](drafts/01/sparse.txt) precede the [revised test](checks/sparse.py) and [output](checks/sparse.txt) with a scalar-orbit example. [Proof and test audit](checks/sparse.md).
5. [Application review](checks/application.md). It checks the actual use on analysis coefficients, compares two cutoff conventions, and gives independent failures of a covariance-only replacement and of retention without a margin. The all-dimensions coherence and the marginal energy limits are hypotheses for that check. A reader pursuing an improvement would need either a stronger structural restriction on the exact pairings or a stronger estimate on the mixed signed pairing. No such improvement is assumed.

## Reproducibility

The common preamble and the companion references are indexed by filename and hash in [INPUTS.sha256](INPUTS.sha256). Its relative paths record the working project layout at this check. They are provenance identifiers for those particular versions. The local calculations need no files from the companion paper. The local TeX readers expect the layout with this folder at phase-ordered/log and the preamble at arity/preamble.tex relative to the common project root. The mathematical sections themselves are ordinary TeX inputs.

Run the following in this directory. Python 3.9.6 with its standard library and Tectonic 0.17.0 with a preloaded cache were used. The cache location can be set by TECTONIC_CACHE_DIR. The typesetting commands write to a separate, excluded build folder.

~~~sh
export LC_ALL=C LANG=C PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c SHA256SUMS
mkdir -p build
python3 checks/fifth.py > build/fifth.txt
cmp checks/fifth.txt build/fifth.txt
python3 checks/sparse.py > build/sparse-check.txt
cmp checks/sparse.txt build/sparse-check.txt
tectonic -C --keep-logs -o build --chatter minimal checks/reader.tex
tectonic -C --keep-logs -o build --chatter minimal checks/sparse.tex
~~~

[First reader](checks/reader.tex) · [Combined reader](checks/sparse.tex). The controls matched exactly in the final replay, and the readers produced four and six pages respectively with resolved references. [First-stage manifest](PO5-SHA256SUMS) · [Second-stage manifest](SPARSE-SHA256SUMS). These two intermediate manifests are preserved at their original versions. The final manifest covers every file here except itself and build products. The scripts enumerate the indicated small instances, not the large-dimensional examples in the paper.
