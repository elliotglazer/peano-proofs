# Reproducible finite controls

[Claim ledger](README.md) · [Reviewed sources](INPUTS.sha256)

The mathematical arguments are [PL-PC01–06](witnesses.md), [PL-PC07–11](four.md) and [PL-PC12–18](uniform.md). These examples and source checks use no random data and no third-party code or tables. They exercise finite representations and detect some characteristic mistakes. The ranges are small, fixed and generated directly by the scripts. No mathematical conclusion depends on observed software output.

## Replay

From this directory, using Python 3.9 or later with its standard library, in a shell with pipeline exit checking. The recorded run used Python 3.9.6. The second pass checks that disabling Python assertions does not disable the tests.

```sh
set -eo pipefail
export LC_ALL=C
for f in certificates faces links joined inventory
do
    python3 -I -B "$f.py" | cmp - "$f.txt"
    python3 -I -B -O "$f.py" | cmp - "$f.txt"
done
shasum -a 256 -c SHA256SUMS
```

Every comparison in the two passes was equal. The source inventory in the publication layout also checks directly by `shasum -a 256 -c INPUTS.sha256`. The portable inventory reader substitutes the development tree for the two root-project pins only if the publication paths are absent. It leaves the other paths unchanged. These checks require the matching reviewed source tree. A later edition with different bytes needs its own comparison.

## PL-PD1. Certificate translation

[Source](certificates.py) · [Output](certificates.txt) · PL-PC01–07.

On the boundary of one simplex for each dimension 0 through 6, use sparse vertex names, a canonical root and tree where required, local loop edits, and integral cone bases with explicit inverses. The unit-pair check works across adjacent dimensions. Relabel in reverse order and carry simplex signs. Encode signed integers and lists by two explicit numerical grammars, one with brackets and one with lengths. Change between a trace with its successive complexes retained and a list with them computed from its arrows. Check round trips on the supplied examples and both directions of their moves, including empty traces on the standardized targets. A temporary new label exceeds $2^{70}-1$. The two grammars are examples for testing the proof of coding independence. They are not literal parsers for every arithmetic grammar the paper permits.

All seven cases passed. At dimension four the two certificate examples have 8,883 and 13,771 bits. The 18 expected rejections cover truncation, extra data, repeated facets, unused vertices, wrong dimension-zero cardinality, occupied replacement, inexact link, wrong endpoint, nonbijective relabeling, stale stored complexes, wrong number of links, missing fundamental loop, invalid single-step simplification, missing triangle, unsigned permutation of bases, wrong inverse, a rational nonintegral inverse and disconnected disjoint cycles. The disconnected cycles have all vertex links of size two, so this last control would be missed by a link-only test. The two “illegal reduction” events have different inputs. The no-triangle example uses only the one-skeleton and the fractional negative uses exact rational entries.

## PL-PD2. Occupied target and protected base

[Source](faces.py) · [Output](faces.txt) · PL-PC10–13. Uses the subset primitives from PL-PD1.

Construct the generalized interchange square with an exterior copy of $D$ present. The source is
$\partial(A\cup D)*\partial B*S*T*\partial(C\cup\{w\})$
with $S,T$ each a simplex boundary. Use $|A|,|B|$ and the sizes defining $S,T$ in $\{1,2\}$ and $1\le |C|,|D|\le3$ with $\min(|C|,|D|)=1$. Verify both links and exact face sets. The 48 new-label and 32 outside-subdivision cases all passed. Omitting the guard was rejected for both a singleton and a three-vertex occupied target. The script tests the **generalized** square. It does not claim each generalized exchange is a single allowed elementary move.

Next remove a specified facet from $\partial\Delta^4$ and transport a cone collapse through all 140 tested choices of two successive edge splits. The split affects the marked facet at 66 of the 150 stages and misses it at 84. The old pairs exercise the split-inside-free-face, split-reaching-the-other-end and untouched cases 318, 468 and 2,294 times. For the twice-split examples check the lifted collapses in the new cap relative to the entire protected base, with 4,400 deleted pairs including the final apical edges. Further controls reject deletion of a protected face, a nonfree lower member and an empty lower member. No claim about the cap invariant is made by this code.

## PL-PD3. Extracting lower links

[Source](links.py) · [Output](links.txt) · PL-PC02–03, 13. Uses the trace and face-list tests from PL-PD1.

For each $0\le d\le6$ and each pair of positive exchange sizes summing to $d+2$, build a source $\partial(A\cup\{u\})*\partial B$ and a trace to a labeled simplex boundary. Include bijections, exchange and reverse, and elementary sweeps. Replay each ambient trace once, then track every initial nonempty proper face. Recompute the link from the ambient state at each surviving step and compare it with the induced elementary move, relabeling or identity. Check the endpoint is a boundary even if stopping just before deletion.

For the 28 traces, 4,376 faces were tracked. Exactly 2,288 stopped before deletion and 2,088 reached the target. Among 10,654 induced exchanges, 2,441 use an existing ambient label fresh in the link. This last branch would be lost by imposing global freshness on a singleton introduced only **inside** a link. This diagnostic is independent of the separate number-coding choice, but uses the common move checker. The first implementation repeated the ambient replay for each marked face. Caching that fixed replay yields the same test with no change of the cases.

## PL-PD4. Assembled interfaces and input pins

[Assembly comparison](joined.py) · [Output](joined.txt) · [Inventory](inventory.py) · [Output](inventory.txt) · PL-PC18.

Read the joined paper by its recorded line intervals, checking the section headers and SHA-256 of both ends of each comparison. The comparison code does not import the assembly script or its editorial replacements. For 19 designated sections it checks exact matching input digests, diffs the corresponding text up to terminal blank lines, and checks the presence of single destinations for the logical labels. The scope excludes the intervening geometric estimates. The predicate agrees verbatim in substance with the common A4 and H3 source. The ten inserted higher cross-references in the collar, level and surgery sections use the supplied H3 labels. The direct changes are recorded in the output. The independent inventory matches 32 pins, including the earlier PL4 paper and ledger. Hash matching establishes the identity of the texts under review, without certifying their mathematics.
