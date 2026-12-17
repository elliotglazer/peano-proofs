# HC-X · Exact reproducible controls

Run in the component directory using an ordinary Python 3.9+ interpreter with assertions enabled.

```sh
python3 checks/replay.py
shasum -a 256 -c SHA256SUMS
(cd drafts/11 && shasum -a 256 -c SHA256SUMS)
```

[Expected output](expected.txt) and [versions](versions.txt) identify the deterministic finite runs. Each control uses only Python standard-library integers, fractions and finite enumeration. No proof step assumes software correctness. These report misuse of a normalization or premise in small tests and have no force as certificates of the universal claims.

* **HC-X1** [addresses.py](addresses.py) uses integer pairs representing \(a+b\omega\), \(\omega^2+\omega+1=0\), on a three-point fiber. Check conditional matrices for all \(L,t\in(\mathbb Z/3)^2\), two lists of coefficients and three possible addresses. Average outer products by simultaneous cyclic displacement, check the diagonal entries, off-slot orthogonality and Fourier inversion of the conditional projections. Conjugating the wrong character changes 96 of 243 comparisons. Arbitrary transpose-compatible partitions can violate positivity, as detected by a negative quadratic form on \((1,0,-1)\).
* **HC-X2** [graphs.py](graphs.py) uses the field of four elements with basis \(1,r\), \(r^2=r+1\). Check the actual uniform prime-field reading against the rectangular comparison on the one-word graph. The two-word experiment with one altered target has mixed moments \(15/16\) versus 1. This disproves replacing the asymptotic mixed moment argument by a finite joint equality. The script also counts all direct triples, tests every scalar endomorphism and checks the \(2E,E[2]\) restriction inequality on the subgroups of the square of \(\mathbb Z/4\).
* **HC-X3** [contacts.py](contacts.py) checks all nontrivial packet roots of orders dividing \(2,3,4,6\) via the exact cyclotomic vectors. Fair bits give the wrong ternary mean. It checks the disjoint packing projection bound on six sites with 121 admissible frequencies and the hidden-parity model from [the count notes](../notes/counts.md) under all 16 restrictions. Omitting the reservoir makes even the two-site parity recovery fail.
* **HC-X4** [time.py](time.py) checks the ranks of every rich bit fiber on the displayed cyclic groups, including the constant-character criterion. The non-rich example fails this criterion. On \(S=\mathbb Z/4,\ T=2S\), two masks and four rows, check all 64 addresses, the norm factor for paired hits and the corrections of the quotient lifts. The [first control](prior/time-linear.py) used a pivot-minimal section and expected a nonzero discrepancy. It stops at `assert bad>0` because that section is linear over the binary group. This was a test-data mistake. The corrected test changes the section on a single nonzero coset and produces 6144 nonzero discrepancies. All of them are in \(H(T^m)\). It also checks all subgroups of \(B^4/\Delta_B\) for \(B=\mathbb Z/2,\mathbb Z/3,\mathbb Z/4,(\mathbb Z/2)^2\) and all 625 assignments of four cyclic sites to \(\mathbb Z/5\) for a nonalternating automorphism relation. The Hölder comparison is strict on 620 of the latter.

## Typesetting

The local wrapper supplies dummy labels and dummy bibliography entries for external references. It tests syntax, labels within this component and warnings, without validating the cross-component statements or chapter numbering. Run with the TeX bundle used by the integrating author. The local run used the cached bundle and Tectonic 0.17.0.

```sh
mkdir -p build
python3 checks/scope.py kernel.tex haar.tex profiles.tex graphs.tex affine.tex contact.tex marking.tex compact.tex prediction.tex quartets.tex
tectonic -C --keep-logs -o build build/scope.tex
```

Draft 11 gave 100 local labels, 128 distinct reference targets and no duplicate or overfull box. Two underfull vertical boxes in this wrapper are expected. Use the complete article's build for the final numbering and true references. The peer hash lists [stage08](stage08.sha256) and [harmonic](harmonic-inputs.sha256) are historical input records relative to this directory. They can differ from files at the same paths after assembly edits.
