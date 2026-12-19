# Reading and reproducing Part III

**Research edition 1.0.0 · 18 December 2026 UTC.** The mathematical checks are in [CHECKS.md](CHECKS.md). No external calculation is required to reproduce the proof. The optional [arithmetic supplement](../Closure/PartIII/03-arithmetic.md) includes the program, invocation, output and a negative control for a recheck of Chapter 3.

## TeX

In a fresh copy of this directory, with Tectonic 0.17.0 and its ordinary resource bundle, run

~~~text
tectonic --untrusted --keep-logs --keep-intermediates rank-two.tex
~~~

The [release directory](../../../releases/rank-two-v1.0.0/) has a complete single-file source. Run the same command there to build it instead. A populated cache permits `--only-cached`. The [archived release PDF](../../../releases/rank-two-v1.0.0/rank-two.pdf) is identical to the [chapter build](rank-two.pdf). Archive or verify the distributed bytes before rebuilding, since a local build can change the PDF wrapper.

The [master](rank-two.tex) inputs the preamble, opening, fifteen chapters and sources. To reconstruct the [standalone version](../../../releases/rank-two-v1.0.0/rank-two.tex), replace each whole input line, including the final percent sign, with the named UTF-8 TeX file, removing terminal newlines and enclosing its contents between lines `% BEGIN filename.tex` and `% END filename.tex`. Write LF after every line. All eighteen inputs occur once and none contains further input commands. The result was compared byte for byte to the distributed standalone TeX.

## Editorial checks

* The [first assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/RankTwo) had PDF digest `3c048f4bea974e41b7acfe261baa8cf465104efb39a36cf7e395e9b3a8bcdd17`. The fifteen chapter files and preamble remain unchanged. The [opening](opening.tex) and [sources](sources.tex) refer to the first editions of Parts I and II and report the review scope. The master suppresses end-of-line spaces at the file boundaries.
* Relative to that draft the extracted text differs only on physical pages 1, 2, 86 and 114. A line break changed in the last paragraph of Chapter 10. The two final builds in separate directories have identical page content streams, extracted text, annotation destinations and auxiliary labels.
* The PDF has 114 A4 pages. Printed page 1 is physical page 6. The final passes gave no unresolved references, missing characters or overfull or underfull boxes. The engine reported a local font-configuration lookup warning. All twelve fonts are embedded with Unicode maps.
* Checks with pypdf and pdfplumber included the page count, text and glyph boundaries, fonts, 892 resolved internal links and ten external annotations. Each of the [138 numbered items](RESULTS.md) was matched to its TeX heading, destination and printed heading. Poppler renderings were inspected at the opening and guide, the isolation and unitary arguments, the changed paragraph, the conclusions and the source notes. These checks concern production and navigation.

## Verification of the files

At [the edition tag](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/rank-two-v1.0.0), use a checkout preserving LF. From this directory with a compatible utility run

~~~text
sha256sum -c SHA256SUMS
~~~

The [manifest](SHA256SUMS) excludes itself. It covers the edition in this directory, the [closing readings](../Closure/PartIII/), the four parent guides and the TeX and PDF in the release directory. Parent guides may change at subsequent revisions. Use the [tag of Part I](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/odd-order-v1.0.0) for that paper's own [file checks](../OddOrder/BUILD.md). Likewise use the [tag of Part II](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/embedding-v1.0.0) for [its checks](../Embedding/BUILD.md). The [register](../../../verification/releases.md) lists all three editions.
