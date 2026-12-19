# Reading and reproducing Part IV

**Research edition 1.0.0 · 18 December 2026 UTC.** For the proof assessment see [CHECKS.md](CHECKS.md). For the essential finite calculation see [mathieu/README.md](mathieu/README.md). Run both checks on the supplied history from this directory.

~~~text
python -B mathieu/check.py --negative
node mathieu/replay.mjs
~~~

These commands were tested with Python 3.12.14 and Node 24.22.3. They use the supplied files and standard libraries. The [computation record](mathieu/results.txt) also covers regeneration. Chapter 22 proves how to obtain elementary word lists from the finite deductions. The verifiers check the deductions and the image calculation, leaving the large elementary lists in generated form. The [arithmetic replay of Chapter 18](../Closure/PartIV/18.md) is optional.

## TeX

In a fresh copy of this directory with Tectonic 0.17.0 and its ordinary resource bundle run

~~~text
tectonic --untrusted --keep-logs --keep-intermediates low-rank.tex
~~~

The [release directory](../../../releases/low-rank-v1.0.0/) has a complete single-file source. Use the same command there to build it. A populated cache permits `--only-cached`. The [release PDF](../../../releases/low-rank-v1.0.0/low-rank.pdf) is identical to the [chapter build](low-rank.pdf). Verify the distributed files before rebuilding because the PDF wrapper can differ.

The [master](low-rank.tex) inputs the preamble, opening, 22 chapters and sources. To reconstruct the [single-file source](../../../releases/low-rank-v1.0.0/low-rank.tex), replace each complete input line including its final percent sign by the named UTF-8 TeX file. Strip terminal newlines from the included file and enclose its contents between lines `% BEGIN filename.tex` and `% END filename.tex`. Write LF after each line. Every one of the 25 inputs occurs once and none has further input commands.

## Editorial checks

* The [first assembled draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/FinalRank) had PDF digest `3c5e9bd0151d15dd6b13195be676b2b055c74728178638626dcb5e6ba45062d5`. The preamble and 22 proof files are unchanged. The [opening](opening.tex) and [source note](sources.tex) now state the author review status and give the current companion editions. The master suppresses spaces at file boundaries. Relative to the draft the extracted text changed only on physical pages 1 and 167.
* The chapter and single-file builds in separate directories gave identical page content streams, extracted text, annotation destinations and auxiliary labels. All 167 pages are A4. Printed page 1 is physical page 7. The final passes had no unresolved references, missing glyphs, overfull or underfull boxes. A local font-configuration lookup warning occurred. All fourteen fonts are embedded with Unicode maps.
* The pypdf and pdfplumber checks included the page count, glyph boundaries, fonts, 1,166 internal links with destinations and twelve external annotations. Each of the [151 numbered items](RESULTS.md) was matched to its TeX heading, destination and printed heading. Poppler renderings were inspected at the opening, guide, semilinear notation, small field at five, normalizers, propagation, divisors, unitary matrices, certificate, conclusion and source notes. These are production and navigation checks.

## File checks

Use the [edition](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/low-rank-v1.0.0) and preserve LF in the checkout. From this directory run

~~~text
sha256sum -c SHA256SUMS
~~~

The [manifest](SHA256SUMS) excludes itself. It covers this directory, the [closing readings](../Closure/PartIV/), the four project guides in the parent directory and the two release files. The [research notes](../RankResearch/PROVENANCE.md) have their own [manifest](../RankResearch/SHA256SUMS). Use each paper's tag to check its original project guides since later editions amend them. The [release register](../../../verification/releases.md) gives all four editions.
