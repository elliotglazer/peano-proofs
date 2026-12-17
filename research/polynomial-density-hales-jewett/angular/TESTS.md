# Finite controls for the angular and boundary arguments

Each script below is a deterministic diagnostic, using integers or exact rational arithmetic under CPython 3.9.6 and only the standard library. From this directory use

    python3 -I -B -X utf8 checks/angular.py | cmp - checks/angular.txt
    python3 -I -B -X utf8 checks/joins.py | cmp - checks/joins.txt

Both comparisons passed, also with the additional flag -O. Empty comparison output means equality of the byte strings. The scripts raise explicit exceptions on a failed test. [Manifest](SHA256SUMS) includes the programs and expected outputs. No sampled or exhaustive test on these small spaces is used to infer the infinite statements.

## AG-T01–04

[angular.py](checks/angular.py) SHA-256 d69301b1caaa27219dcd3b8734d2484a613db1b15ebd07c9a67f886313c5325c. [Output](checks/angular.txt) 2b2eb2ac7a9952b3816474c97ae6b8200d50c9955399ec1b80858ef16a451bae.

* AG-T01 exhausts 66,066 binary square maps in dimensions 1–4. For \(N=2^n\), the graph meets the horizontal and diagonal in counts with mean \(2-1/N\). The independent-kernel comparison has independent such counts by \((A,B)\mapsto(A,A+B)\). The graph mixed moment falls short by \((N-1)/N^2\). For the whole vertical space the discrepancy in the first moment is \(1-1/N\), showing why the horizontal projection condition matters.
* AG-T02 forms the incidence array on the first two coordinates for every alternating binary matrix of size 2–5. It checks all eight choices of a two-coordinate alternating shift plus \(vv^\top\), totaling 8,784 shifted kernels. The graph sums always match. The uncorrected parity would fail 3,744 times, each with \(v\ne0\).
* AG-T03 evaluates the kernel convolution on two-dimensional ternary spaces in the integral basis \(1,\zeta_3\), checking both the direct shifted graph and the rectangular slack translation with singular \(B\). There are 162 equalities and 117 discrepancies after reversing the signs. The convolution divides by 9 after the exact sums.
* AG-T04 uses \(\mathbf F_4=\mathbf F_2[t]/(t^2+t+1)\) and its square involution. Among all 16 Hermitian matrices of order two, the ten nonsingular ones have balanced diagonal polar for every nonzero translation vector. All 150 tests lose rank if the absolute trace of the fixed-field value is used in place of a nonzero functional on the fixed field.

## AG-JT1–2

[joins.py](checks/joins.py) SHA-256 cab1d1428e7ca5ec3c430b82047f96433ce234ab905088cd3576fd41bfbcd4fe. [Output](checks/joins.txt) f7895335addbe346b053bdd60a66be833b36cc88ea69278bb52c5340a39dda55.

* AG-JT1 expands the reciprocal detector for \(d=1,\ldots,5\) and cutoffs \(d,\ldots,d+5\), with powers 1–5. It checks 1,425 evaluations at zero and reciprocal inputs. Omitting the vanishing power leaves 150 unwanted zero modes. The 108 growth checks use integer bit-length upper bounds on the logarithm, including \(h=1025\). The general estimate appears in [AJ-L02](notes/joins.md).
* AG-JT2 builds the maps of pr:blocks at 1–3 pools of three sites each and alphabet sizes 1–3, with the middle site of every pool inactive. The test enumerates all unary and square settings on the logical blocks, including the loops and the ordered cases with different opposite entries. All 21,096 templates have the specified common exterior. Copying the varying bit to an earlier inactive position gives 10,536 discrepancies. Reversing the two directed entries gives 9,328.

## Reading copy

[reader.tex](reader.tex) is a local concatenation driver for the included proof and earlier supporting modules. It uses the versions in [the A2 input list](drafts/a2/inputs.sha256), whose paths are relative to this directory. With Tectonic 0.17.0 and an available TeX resource cache, use an existing build directory and run

    tectonic -C --keep-logs --outdir build reader.tex

This is a typesetting check only. The source inventory and diagnostics do not depend on rebuilding the PDF.
