# ER-XT · What the small trace examples test

The first [trace audit](../../notes/principia-f1-trace-audit.md) asked about several pairs sharing pins. The [diagonal reconstruction](seed-diagonal.md), [coefficient proof](seed-compression.md), [acceleration review](seed-acceleration.md) and [appendix draft](../history/c2/erh.tex) give the mathematical arguments. This note documents a deliberately smaller exercise in five parts. [check_trace.py](check_trace.py) contains all its input data and bounds. It neither instantiates the size hierarchy nor implements the full compression and acceleration algorithms.

* **XT1.** Enumerate all tuples of length zero through three with integer entries between $-7$ and $7$. For each entry use its actual nonzero binary digits multiplied by the sign. Sum over the Cartesian product of the digit choices with weight two to the sum of their levels. This must recover the integer product, including the empty product and the case of zero. Sharing the digit choice for two copies of $3$ gives $5$ instead of $9$.
* **XT2.** Use two initially zero one-bit locations and four accesses. Each access is either a read or a write of $0$ or $1$. For every choice of addresses and commands, enumerate all four claimed old bits and apply a comparator network with keys consisting of the address and timestamp. The final order is also checked against direct sorting. Initial and adjacent equality must force exactly the old values produced by direct execution. Exchanging two intermediate records while leaving the sorted result unchanged must fail the layer check.
* **XT3.** Test four variable-length selectors and three descriptors with explicit acceptance, pins and exponents. Compute the coefficient once directly on the pairs and once with fixed width codes, forced padding, one message packed into a two-bit slice and separate checked endpoints. Try every ternary table on the resulting four addresses and every exponent bucket between $-2$ and $2$. Compare both signed sum and unsigned count. The empty selector and the selector consisting of a single zero have the same padded content. At the common bucket two negative unit contributions give $-2$. Identifying the pin lists gives $-1$, while a free padding bit gives $-4$. An unavailable bucket gives zero.
* **XT4.** Test every rail permutation on two words of length at most four. There are still $2^E$ rows and as many columns, and equality is preserved. An arbitrary permutation of the four entries of a two by two identity can reduce rank. This tests the need for separate terminal relabelings.
* **XT5.** At $E=2$ use the five dyadic exponents $-30E-1,-30E,0,20E-1,20E$ with all ternary choices for their coefficients. Check exact equality of the split sum, the lower estimate for these inputs, and divisibility at the upper cutoff. A nonintegral coefficient $1/2$ at that cutoff fails the test.

Run `python3 -B -E -X utf8 checks/check_trace.py` in the continuation folder. This uses the Python standard library. The runs with CPython 3.9.6 and 3.12.14 gave identical UTF-8 output with LF line endings.

```text
Products of independent signed digits 3616
Proposed memory traces 20736
Exterior coefficient tests 405
Separate-terminal comparisons 6565
Dyadic boundary sums 243
Controls: shared digit, altered comparator, wrong bucket, free padding,
collapsed selectors, joint permutation and nonintegral high part detected.
Finite diagnostics only. No full accelerator or universal bound is checked.
```

| Record | SHA-256 |
| --- | --- |
| Program | `28c67dc4b41d338d1b4ac1e651d1f82b231aa2c574279e41aaaec3c0cd5b8054` |
| Output | `011f9f97d8b42ed414439373818734499fd21b6df0d98a818b2537558b5e3b3e` |

The exercise is diagnostic. None of the finite enumerations is used as a premise of the rank contradiction or of the uniform number sentence.
