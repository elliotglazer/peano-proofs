# Reproducing the checks

The [manuscript](strong-closure.tex) proves its formulas for the
full parameter ranges. The programs here check the recorded files,
some small finite-field cases and the polynomial expansions.
No calculation in this directory is an additional premise of
the structural proof.

## Commands and expected results

Run in this directory with a Python 3.10 or later interpreter
and the standard library. The recorded run used CPython 3.12.16.

~~~text
python -B -X utf8 check.py
python -B -X utf8 replay.py
python -B -X utf8 verify.py --inputs
~~~

[check.py](check.py) uses no data file. Its five lines of results
and final `PASS` are the positive case of [checks.txt](checks.txt).
[replay.py](replay.py) runs the positive case and four negative cases
in separate processes, with each child's command, output, diagnostics
and exit status in that record. It requires status zero with `PASS`
on the original and status one with the specific diagnostic and no
`PASS` on each corruption. The replay ends with `REPLAY OK`
and status zero.

[verify.py](verify.py) reads [SHA256SUMS](SHA256SUMS) as raw file
digests relative to this directory. The list omits itself. With
`--inputs` the verifier also reads the 59 upstream source digests in
[INPUTS.sha256](INPUTS.sha256). Use the source checkout with the
recorded bytes. A newline conversion or change in an upstream file
will fail this comparison. A changed source requires a new review
of the relevant applications before updating its digest. Without
`--inputs` the command still needs the project tree for local links.
The mathematical replay needs only the two computational scripts.

The verifier checks the TeX input set, ten chapters, label uniqueness,
named references and environment counts, the corrected degree, local
Markdown targets and cited line ranges. It compares the replay to
[checks.txt](checks.txt) with decoded universal newlines. The recorded
TeX counts are 13 inputs, 117 labels and 326 references. This
consistency test cannot check the meaning of a citation or certify
an argument. The application and author checks are described in
[SOURCES](SOURCES.md), [LEDGER](LEDGER.md) and [FINDINGS](FINDINGS.md).

## Mathematical checks and corruptions

Binary fields use polynomial bases with the low coefficient first,
modulo $X^2+X+1$ and $X^3+X+1$. Addition is exclusive or. Multiplication
is by shifting and reducing. Every multiplication by a nonzero scalar
is tested as a permutation. Trace is the sum of Frobenius powers.

* **Pairings, [§2.5](02-closure.tex#L261).** Run through all $512$
  binary bilinear forms on two copies of the field of order eight.
  The scalar $2$ in the polynomial encoding acts with weights $1,5$.
  Eight forms are invariant. They are exactly
  $\operatorname{Tr}(c x^2 v)$. Applying the cyclic triple identity
  to the bracket $u w^4+w u^4$ on every triple leaves the four
  coefficients of trace zero. The `jacobi` case adds $c=1$ to
  that predicted set.
* **Degrees, [§§6.4–5](06-action.tex#L203).** The three degrees,
  their three complements, and the moving-label equation are polynomial
  identities over the integers of degree at most seven. The program
  checks equality at eight distinct integers $q=2^n$, $2\le n\le9$.
  The `degree` case restores the earlier erroneous unitary degree
  from [F1](FINDINGS.md).
* **Three planes, [§§8.4–5](08-unitary.tex#L212).** Evaluate
  $(1+a)d+(1+b)e+\sqrt{de}$ on all 64 vectors with $a,b$ binary and
  $d,e$ in the field of order four. The three trace radicals equal the
  displayed planes and their sum has 64 vectors. Check all six shears
  for linearity, involutivity, isometry and support. The squared
  products of opposite shears give three independent cycles with
  27 distinct products. The `shear` case omits the term $bc$.
* **Trace radicals, [§9.5](09-suzuki.tex#L266).** Enumerate the 15
  nonzero binary subspaces $W$ of the field of order eight. For each
  of the seven nonzero $\lambda$ find the radical from the polar form
  and compare the proposed parametrization and normalized square.
  For each $W$ and each of the eight values of $\delta$, check the
  common sign sum, its magnitude and the zero count. These give
  105 radical comparisons and 120 sign and zero counts. The
  `radical` case replaces $\lambda^{1-\theta}$ by $\lambda$.
* **Weights and incidence, [§2.5](02-closure.tex#L261) and
  [Chapter 9](09-suzuki.tex).** Enumerate the relevant ordered
  digit pairs and test the mixed, alternating and invariant
  congruences for the 31 odd field degrees from 3 through 63.
  Check the nonintegrality in [§9.7](09-suzuki.tex#L455) at
  those degrees. The proofs for unbounded degree use binary carrying
  and divisibility in the paper.

## Typesetting

Run from this directory with a prepared output directory elsewhere.
The command used the cached Tectonic bundle.

~~~text
tectonic --untrusted --only-cached --keep-logs --outdir OUTPUT strong-closure.tex
pdfinfo OUTPUT/strong-closure.pdf
pdftoppm -png -scale-to 490 OUTPUT/strong-closure.pdf OUTPUT/mini
~~~

Tectonic 0.17.0+20260731 and Poppler 26.11.0 produced 53 A4 pages.
The host font configuration emitted a default-configuration diagnostic.
The TeX log had no unresolved references, missing characters, overfull
or underfull boxes or TeX warnings. During drafting a text reference
inside a formula had caused a font error. Restoring the mathematical
symbol there and separating text references fixed it. The long display
in §3.1 and the paragraph in §10.3 were also reset and rebuilt.
The page previews were inspected for layout. A scan of the 53 pages
found no empty page, unresolved double question mark or visible
character extending outside the horizontal range 60 to 535 points.

The locally inspected PDF had SHA-256
`c1c69c3e23e0a532fcf8e0a19b3ff6f23014c54a7eb5a525ee3723c3bc681e2d`.
The timestamp and engine may change a new PDF's bytes. The deliverable
is the source and records. Compiled files are temporary.
