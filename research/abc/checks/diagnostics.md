# ABC-C · Reproducible examples and inventory

17 December 2026. These checks concern [assembly 02](../drafts/assembled-02/abc.tex), SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. They are optional diagnostics. No calculation below is a mathematical premise, and no step of the uniform proof relies on testing bounded data. All commands are relative to the directory containing [the research guide](../RESEARCH.md). Both programs use Python 3.9+ and the standard library. Reported results were reproduced on Python 3.9.6. The input parameters of the first program are printed here and encoded directly in the source.

## ABC-C01 · Exact examples and negative controls

[Program](test_transport.py), SHA-256 `6dcd2f480c81097721272b7ab46c3ed41abfe34c7eba9f083e03666ff61dc1c4`. [Recorded output](transport-output.txt), SHA-256 `b5241770556d80077c8f196c2c6d511467f5006908c7ec77746e083bccc37df8`. Run twice, with byte-identical output.

```sh
python3 checks/test_transport.py
python3 checks/test_transport.py | diff -u checks/transport-output.txt -
```

Each required equality or failed negative control is checked by an explicit condition. Failure raises an exception. The examples isolate claims with small parameters for which the full scale hypotheses usually fail.

* **§5.1.** The three binary fields use the polynomial bit masks 7, 11 and 19 and have orders \(4,8,16\). Multiplication by every nonzero entry is checked to be bijective. Products of two and four distinct sign columns have zero sum in 2,045 tests. Suppressing the cubic term leaves a nonzero sum for the first four columns at each order. For the truncated ring \(x_i^2=0\), take two columns \(1,(-1)^i\) on 11 or 12 rows. In degrees \(1,2,3\) compute both boundary ranks with exterior signs, giving zero positive homology for primes 5 and 7. With 12 rows the pairs of positive homology dimensions are \((1,0)\) in degree 1 at 2 and \((2,0)\) in degree 3 at 3. This illustrates why the argument uses all sufficiently large primes after choosing the dimensions.
* **§6.2.** For \(p=3,5,7\), \(s=2,3\), \(P=p^{s-1}\), take degree through \(4P\) and coefficient \((j+1)^2\bmod p\) in position \(j\). Multiply by \((T-t)^{P-1}\), then collect exponents congruent to \(P-1\). Test the value at \(t\) and 996 shifted Hasse coefficients over all centers and orders \(0,\dots,5\). Replacing the residue \(P-1\) by zero gives six wrong values at the chosen center.
* **§6.3.** For \((m,\nu,\ell,b,t,t_0)\) equal to \((3,5,5,3,-6,19)\), \((4,6,7,4,8,-41)\) and \((5,4,11,2,-9,2)\), form the rational sampling matrices and their inverses. Check the inverse shifts, common denominator \((m!)^{2\nu}\), invertibility of the corrected matrices, reduction modulo \(\ell^b\) and 36 low-order row mixtures. The uncorrected new shift fails the congruence in every case. Changing the old shift to \(t_0+1\) and applying the same truncation construction fails in all three cases because the offsets have lost their divisibility by \(\ell\).
* **§6.6.** For upper unitriangular \(3\times3\) matrices use coordinates \(12,23,13\), the starting mask \((1,-1,2)\), the box \([-2,2]^2\times[-4,4]\), \(m=\nu=3\), \(\ell=t=5\), \(b=2\), \(t_0=0\), and move in direction \(23\). Match both ends by the same conjugated offset and complete the boundary permutation in lexicographic order. Every one of 2,025 columns obeys the identity congruence modulo 25, including 615 columns completed at the boundary. Exchanging two outputs in the inverse permutation fails on two columns. Omitting the conjugation mismatches 245 previously matched pairs before repeating the orders. This is one elementary move inside a repair. The word decomposition and common refinement for the full argument are proved in §§6.4–6.7.
* **§7.4.** For each \(M=1,\dots,6\) enumerate all valid address triples \(x,i,j\), check the total local weight \((x-y)^2\) and recover exactly 91 surviving addresses over all the sizes, one per pair \(x,i\). On pairs of such triples check that total integer weight zero forces the two individual equalities. Reducing the weight test modulo two would introduce 13,208 false positives. The proof filters addresses over the integers and permits reduction of array entries afterwards.
* **§§4, 7.4, 8.4.** At a single center over \(\mathbf F_5\) take \(S_1=(1,0)^\top\) and two helper columns \((0,1)^\top,(1,1)^\top\). Separate linear rows can normalize \(S_1\) and kill one helper each. No row satisfies all the equations. This addresses only the simultaneous witness condition. Also \(\left(\begin{smallmatrix}1&2\\2&1\end{smallmatrix}\right)\) has rank one modulo 3 but rank two modulo 5 and hence over the rationals. The lift chosen entrywise is unsuitable for a rank upper bound unless one first uses restrictions over the prime field. Finally the five standard coordinate maps on \(\mathbf F_5^5\) have rank one individually and stacked rank five. This explains the common-kernel hypothesis in the first term of the discrepancy decomposition.

## ABC-C02 · Source map

The [import inventory](source_map.py), SHA-256 `dfc433850b8a385ec0669ad35211b42560bb1ea0bc89e0661ce979e5a149735d`, takes the `src` directory of [project 11 at the indicated revision](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src) as its only input. Use a checkout preserving source bytes. For example set `PROJECT11` to the path of that project directory and use

```sh
python3 checks/source_map.py "$PROJECT11/src" | diff -u checks/source-output.txt -
python3 checks/source_map.py "$PROJECT11/src" --all
```

The [recorded summary](source-output.txt), SHA-256 `69bf4f4bf9dd116375a55a3c4579a3ceb0f3d87b7fa2725295e9219b0c3debd4`, was reproduced. The detailed mode adds each SHA-256, two spaces, the module name, and a newline, sorted by module. The summary includes the aggregate hash of these lines. The [comparison note](../notes/alpoge-criterion.md) explains the 783-module result. The scan follows single-line imports starting with `P.` or `Q.`. It is a source navigation aid. Files in this closure can contain unrelated results, and the scan neither invokes Lean nor certifies proof dependencies.

## ABC-C03 · Assembly check

The [assembler](../combine.py), SHA-256 `7c758da7acf2776a3cce72d6846d24a20675f32b244d7d0f6da65827d411fd18`, uses the order of the entries of `SECTIONS`, removes trailing whitespace per source and adds module boundary comments and the outer document environment. Its inputs for this run are in the [assembly 02 inventory](../drafts/assembled-02/SHA256SUMS). With those module versions the invocation was

```sh
python3 combine.py --verify drafts/assembled-02/abc.tex
```

The reported counts were 24,891 whitespace-separated tokens, 268 reference occurrences and 148 labels. The simple regular-expression checks reported no duplicate or missing labels, missing citation entries or unused bibliography entries. The concatenated bytes had the SHA-256 at the start of this record. The `--verify` option rejects a byte mismatch. The print test used Tectonic 0.17.0 with its local cache on the same TeX. It gave a 50-page PDF with SHA-256 `afaea2500ae4b1de4a2be8878da5406d4056c9b74cc5d84deb212f21de504ade`, without TeX warnings or overfull boxes. PDF metadata can vary by run. The assembler and print check do not verify mathematical typography or assertions.
