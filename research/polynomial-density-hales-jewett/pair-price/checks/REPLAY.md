# Reproducing the finite controls

Protocol_A supplementary diagnostics, 17 December 2026. Python 3.9.6, standard library, no downloads or random input. From this folder's parent, run the following. The output comparisons were reproduced at the versions in [the manifest](../SHA256SUMS).

~~~sh
LC_ALL=C shasum -a 256 -c SHA256SUMS
set -o pipefail
for s in checks/check_*.py
do
  python3 "$s" | cmp - "${s%.py}.out" || exit 1
done
~~~

PP-C01. [Pair readings](check_pair.py), [expected output](check_pair.out). Exact finite measurement contractions retain the indicated conjugation. Reversing the off-diagonal reading fails. The signed rectangle inequality is checked at 65,536 phase assignments with four sharp cases. The walks check 480 inequalities and reject sampling two independent rows for the two signs. The selector uses exact rational arithmetic in 5,481 tests over \(1/d\), \(1\le d\le6\), caps through 13, input reciprocals through 29 and powers 1, 3, 9.

PP-C02. [Wave checks](check_waves.py), [expected output](check_waves.out). The three-by-two traces check 15,625 arrays, with 1,752 zero traces. An impure repeated row gives positive trace \(24/64\). The two-pin tests include all assignments in the stated small candidate dictionaries and count isometry orbits. The completion example in \(\mathbb Z/8\times\mathbb Z/2\) checks 256 corrected pairings. Omitting the phase correction gives 64 mismatches. A character of order two on the radical has no lift of order two to the tested ambient subgroup.

PP-C03. [Affine checks](check_affine.py), [expected output](check_affine.out). All 307 distinct affine cosets in \(\mathbb F_2^4\) and both zero-diagonal edge matrices are used. The program enumerates fibers and characters, checks the wave formula, support and third differences, and tests the score, Jensen and moment estimates. Suppressing the edge-dependent frequency phase is rejected in 2,912 instances. A separate \(\mathbb Z/4\) example checks the absence of a group section.

PP-C04. [Shear and diagram checks](check_diagram.py), [expected output](check_diagram.out). There are 54 exact Fourier shears over \(\mathbb F_3\) computed in \(\mathbb Z[\omega]\), with 44 wrong-sign failures. There are 31,342 successful compression checks and 40,482 failures when dropping the aperture condition. The program compares 4,489 joint rectangular graph and kernel laws in small dimension. It also rejects interchanging core and compression at \(\mathbb F_4\), the erroneous second sign in the alternating polar, and a diagonal-only lift in characteristic two.

All are exact finite controls for normalizations or possible failure modes. They establish no large-size asymptotics or PA interpretation. The earlier diagram program and output in drafts predate the field-core controls. The partial [reading driver](../read.tex) was used separately with Tectonic 0.17.0 and a local cache. It concatenates selected sibling sections for inspection and can leave unresolved labels from omitted sections. It is not the release build.
