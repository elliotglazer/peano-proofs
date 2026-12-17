# AP diagnostic receipts

CPython 3.9.6 with standard library only. From this directory run

    python3 -I -B -X utf8 checks/atoms.py | cmp - checks/atoms.txt
    python3 -O -I -B -X utf8 checks/atoms.py | cmp - checks/atoms.txt

Both runs agreed exactly. Script SHA-256 b298a9324596fa390ecc3880b1ee7124430f1ce580fe4d901d28c749ef0b626b. Output SHA-256 d39fa5b682274a73768e1c29dfcf781b7510b9f0ada5b1dc3761a12d422a0665.

* AP-T01 enumerates every loop-free symmetric binary matrix for lengths 2–4, every independent list of one or two difference rows and every target. The rows are independent exactly when nonzero and pairwise unequal for these lengths. In \(\mathbf F_2\), the skew condition is symmetric with all self terms retained. Checking all 56,852 targets verifies the expected number of matrices per image. Ignoring self terms falsely admits 21,358 targets.
* AP-T02 enumerates the affine graph \(z=r+e_1\) over \(\mathbf F_2^n\) for lengths 2–5. All fibers have the predicted support and conditional size. Restricting \(r_1=1\) keeps half the mass and tests ap:kernel through the fifth power. Of 5,490 tests, 2,880 have strict inequality.
* AP-T03 enumerates 74 translated polar identities in the hyperbolic plane over \(\mathbf F_2\) for lengths 1–3 with integral signed coefficients. Direct square summation agrees with the shifted packet transform. Removing \(Xr\) fails on 60 instances.

No numerical check is a premise. These tests cannot certify a general finite abelian group limit. The mathematical recheck is [LEDGER.md](LEDGER.md). The [P1 reader](drafts/p1/reader.pdf) compiled with Tectonic 0.17.0 using the listed inputs. With the indicated source versions in place one can run

    mkdir -p build
    tectonic --keep-logs --keep-intermediates --outdir build reader.tex

The reader is for source navigation. Its exact archived bytes are listed without asserting bitwise identity of future PDF builds.
