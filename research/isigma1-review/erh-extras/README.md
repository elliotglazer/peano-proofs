# Two additional ERH checks

These mathematical review notes supplement the [17 December 2026 first reading](../erh/README.md), whose manifest has SHA-256 `e07160f5f9a02decedb1dfaac6dd4e2f7ae68cf207824213cad5e5256a79fedd`. The earlier files remain unchanged. The [checkpoint](../../isigma1) is the same. Both diagnostics use integer and rational calculations with assertions enabled.

* [ER-X1](graph.md) gives a finite six-site example, a tagged graph on 24,576 old positions, and exact energy and multiplicity checks. For each assignment of selector histograms in this example, a single common layout achieves the bound. Several incorrect local shortcuts fail the controls. The example covers particular widths and a single graph step. The asymptotic argument remains a paper proof under review.
* [ER-X2](tg.md) compares the precise numerical exclusion in the ternary Goldbach argument with the checkpoint. The transfer passes my review at the versions specified there. It needs only the implication from a zero to an accepted record, and the original numerical claim remains the premise of the stated corollary. The small cyclotomic test uses direct subgroup enumeration and independent Euler coefficients.

## Reproduction

I ran the following comparisons with CPython 3.12.14, no additional packages, in this directory. Each run reproduced its listed log byte for byte. The version line is included in each log.

```sh
(python3 --version && python3 -B graph_instance.py) | cmp - graph-instance.log
(python3 --version && python3 -B cyclotomic.py) | cmp - cyclotomic.log
shasum -a 256 -c SHA256SUMS
```

[The manifest](SHA256SUMS) covers the notes, both programs and both logs. These are limited examples and paper checks. They neither establish a universal statement by computation nor change the status of the proposed proof.

