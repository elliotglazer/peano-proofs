# Atomic profiles, finite checks

17 December 2026. [Scope](PROJECT.md) · [ledger](LEDGER.md) · [manifest](SHA256SUMS).

The three checks below are deterministic examples. No cardinality or bound from them enters the proofs. CPython 3.9.6, standard library only, integer arithmetic and fractions. There is no external input. The scripts use explicit exception checks which remain enabled under optimization. Results were compared both with and without optimization. Run in this directory.

~~~sh
set -e
export LC_ALL=C
shasum -a 256 -c SHA256SUMS
for part in affine alternating binary
do
  python3 -I -B -X utf8 "checks/$part.py" | cmp - "checks/$part.txt"
  python3 -I -B -O -X utf8 "checks/$part.py" | cmp - "checks/$part.txt"
done
~~~

For the two readers, use a Tectonic installation with the usual LaTeX bundle and the companion sources in [inputs.sha256](inputs.sha256). In particular the working directory is the root of this supplement, with a sibling arrays directory. The local builds used Tectonic 0.17.0 with a populated cache. Current source and included shared modules must match the recorded reader inputs. PDF hashes in the manifest refer to the actual archived builds. A new typesetting run may change metadata.

~~~sh
mkdir -p build
tectonic -C --keep-logs --keep-intermediates --outdir build read.tex
tectonic -C --keep-logs --keep-intermediates --outdir build binary-read.tex
~~~

## RR-T1. Coefficient projection and inverse edits

[Program](checks/affine.py), [observed output](checks/affine.txt). With \(H=(\mathbb Z/4)^2\), \(Q(u,v)=(uv+2u^2)/4\) and \(C=\mathbb Z/4\times0\), the script independently expands the original phases and the conditional transform at two sites. All amplitudes are unnormalized signed integers. For \(C'=2C\) it averages the loose projection directly over both components of \(C'^\perp\) and verifies the quotient lower estimate with threshold 96. The nonzero additive restriction \(\beta\) changes 8,352 of 16,384 comparisons against the variant omitting it.

Five generator lists for \(U\le E^2\times E^2\), for each \(E=\mathbb Z/4,\mathbb Z/6\), test every symmetric \(2\)-by-\(2\) matrix over the same ring, each primitive \(J\) of width one and every scalar update. The affine offset is \(((0,1),0)\). The test compares whole solution fibers with the predicted quotient representatives including translations, checking 72,704 and 824,256 nonempty admissible translated instances. Empty systems and nonzero kernels occur. The negative sign fails on 1,536 and 27,648 linear updates. Omitting the self condition admits cases in which the kernel changes. Three sample matrices in the first ring give 9,216 checks of the full-list factor. Keeping just the untranslated hit count gives 238 changes.

## RR-T2. Alternating constraints and marks

[Program](checks/alternating.py), [output](checks/alternating.txt). For each group decomposition the script enumerates generating tuples, symmetric matrices and all candidate images. In cyclic factors of orders \(d_i,d_j\) the elementary alternating test is zero determinant sum modulo \(\gcd(d_i,d_j)\). Each nontrivial constraint cuts the support to the predicted size. The equality tested is the exact multiplicity against this support, including products with relatively prime factors. Imposing a diagonal test at an even component excludes genuine images. At three sites over \(\mathbb F_3\), a fixed nonzero shift on a marked tuple has support 6,561 out of 19,683, and either omitting or reversing its phase gives 13,122 discrepancies. At two sites with noncyclic \(E=\mathbb F_2^2\), a diagonal translation leaves only 128 of the 256 image pairs possible.

## RR-T3. Binary obstructions, projections and finite inversion

[Program](checks/binary.py), [output](checks/binary.txt). First, over \(\mathbb Z/3\) a sparse column has maximum density \(243/32\) at \(n=5\), while the all-ones column has error \(9271/32768\) from uniform. Over \(\mathbb F_2\) free loops give all 32 outputs at that size. Setting every loop to zero gives just the 16 of even parity. Second, a two-site nonsymmetric-in-the-labels coefficient array with \(q(u,v)=(uv+u)/4\) verifies the phase identity and both prefix inequalities for each of eight binary words and three subgroup choices. The lower and upper inequalities are strict in 16 and 24 cases. The constant character restriction is more frequent than the zero restriction for each of two nonzero quotient tests and obeys the prescribed factor of the subgroup size. The all-ones loop edit moves the single hit from shift 0 to shift 3 despite zero block label. Third, on triples of counts summing to at most eight, 28,729 checks compare the binomial truncation and the next-term bound. Dropping the factorial denominators for additional hits causes 6,569 errors.

## Initial versions

The [early affine script](drafts/test1/affine.py) used small fourth-root powers in floating complex notation. The retained evidence uses pairs of integers. In [the early binary script](drafts/test1/binary.py) the denominator clearing was implicit. The final file explicitly tests divisibility before the prefix quotient. Neither difference affects the output counts. SHA-256 values of scripts and output files are in the same manifest as the source texts.
