# Diagnostic runs for PT

17 December 2026 UTC. Both scripts are short independent verifications of selected statements and of the archived source list. There is no computational lemma in either manuscript. These are finite diagnostics. The proofs of the estimates for variable parameters are in the TeX files.

Run in the directory containing [the guide](../RESEARCH.md) in Python 3.9 or later, without optimization. The scripts use the standard library and no random data.

```sh
python3 checks/control.py | cmp - checks/control.txt
python3 checks/locations.py | cmp - checks/locations.txt
shasum -a 256 -c checks/inputs.sha256
shasum -a 256 -c SHA256SUMS
```

The retained outputs are [control.txt](control.txt) and [locations.txt](locations.txt). Each was reproduced by the corresponding command. The [outer manifest](../SHA256SUMS) binds scripts and outputs, including the list of sibling file hashes. It excludes itself.

## Mathematical controls

* PT-C1, [control.py lines 15–68](control.py). Enumerate all 2,881 legal pairs in the four-site symmetric square. The largest monochromatic sizes differ by at most the number of changed sites, and at most one dyadic threshold separates the two. There are 468 separating pairs for the toy threshold grid. The maximum disagreement of the toy branching law is one half. The grid deliberately uses small parameters. A fixed distinguished singleton used as the only seed changes on a support containing it, illustrating the need for the uniform site draw on a fixed edge.
* PT-C2, lines 69–132. Construct the field with 16 elements modulo $x^4+x+1$, the subfield with four elements, the five direction kernels and ten signed shifts. Enumerate the 156,161 legal pairs in the ordered four-site square. Every table is balanced, and all pairs have product expectation $-3/5$ and simultaneous inclusion $1/10$. Duplicating a mask instead of using the correct list changes the expectation. This checks the incidence and cyclic law at a size where the test-degree conclusions are not being claimed.
* PT-C3, lines 133–160. The symmetric cubic on three sites has 896 out of 1,024 words with locked top bit. Fixing all lower coordinates and then the first bit at an unlocked top support gives the required injectivity. Leaving it free really produces repeated labels.
* PT-C4, lines 161–181. Enumerate 550 small uniform rebalance choices and check each marginal. Selecting the lexicographically first flip set instead of drawing uniformly need not respect the pointwise bound.
* PT-C5, lines 182–213. Interpolate integer exponents on a common interval for a small rectangle. For three rectangles keep up to one exceptional factor. There is agreement on 3,920 points. The 176 mismatches are on the excluded set. This probes the distinction between a polynomial correct on the common good region and a uniformly bounded polynomial.
* PT-C6, lines 214–230. A projection test retains mass one with common exterior, zero with independent copies. The pointwise clipping inequality holds on the tested 4,221 rational pairs.

## Frozen sources

[locations.py](locations.py) verifies 22 external inputs, both source-to-draft identities and four module hashes in assembly 02. It compares the corresponding assembled lines after excluding blank lines at the end of a source. The first run used a literal comparison of split lines. That comparison found a stripped trailing empty line in the common net source. The retained test allows this final-newline normalization and still checks the original bytes against the assembly manifest. It counts 44 ordinary or equation references in the final weighted and inverse sources to 27 keys. None was missing and none was multiply defined in the specified source set. The scan covers these explicit reference commands only. The bibliography reference to R37 and the imports behind the named lemmas are treated in the ledger.

A separate layout test used Tectonic 0.17.0 with the project preamble and local placeholders for external labels. It was only an isolated layout check. The source comparison to an actual joint draft and the final mathematical review use the files above.
