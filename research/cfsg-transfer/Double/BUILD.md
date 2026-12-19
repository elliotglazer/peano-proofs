# Building and checking Part V

**Edition 1.0.0 · 18 December 2026 UTC.** The mathematical review is recorded in [CHECKS.md](CHECKS.md). For all program invocations including negative tests see [COMPUTATIONS.md](COMPUTATIONS.md). Use the files at the [edition](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/releases/double-covers-v1.0.0) with LF endings in a fresh checkout.

## File checks

From this directory run the following before rebuilding.

~~~sh
sha256sum -c SHA256SUMS
~~~

The [manifest](SHA256SUMS) covers this directory except itself, the [readings](../Closure/PartV/), the parent project guides, the [two release files](../../../releases/double-covers-v1.0.0/), the inputs and reference outputs in the computation guide, and the manifest for the working notes. To check the entire [snapshot](../HighRank/RESEARCH.md) go up one level to the directory containing HighRank and run

~~~sh
sha256sum -c HighRank/SHA256SUMS
~~~

Later work can change the parent guides or advance a working argument. Use the tag of a paper to check its original bytes. The [release register](../../../verification/releases.md) gives all five editions.

## TeX

In a copy of this directory or of the [single-file distribution](../../../releases/double-covers-v1.0.0/), use Tectonic 0.17.0 with its ordinary resource bundle.

~~~sh
tectonic --untrusted --keep-logs --keep-intermediates double-covers.tex
~~~

The two builds used `--only-cached` with a populated cache. The [master](double-covers.tex) includes the preamble, title and guide, 22 chapters, and source note once each. To reproduce the [single-file source](../../../releases/double-covers-v1.0.0/double-covers.tex), replace the text `\input{name}%` on each complete input line by three parts on consecutive lines. Use `% BEGIN name.tex`, the UTF-8 file without trailing whitespace, then `% END name.tex`. Keep LF after every line including the last. The included files have no nested inputs.

The [distributed PDF](../../../releases/double-covers-v1.0.0/double-covers.pdf) and [reading copy](double-covers.pdf) come from the single-file build. Binary metadata can differ between builds. The supplied SHA-256 values are as follows.

~~~text
cd9eadab02baa3c230e53ff75090ffca516f209c85284a1aa798554c29d2422e  double-covers.pdf
ac8cb0ea8cb61113155a1f09cad41179166cca3595b186c0eb8a0118502fd55b  double-covers.tex
~~~

## Comparison of editions

The [first assembly](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Double) has PDF SHA-256 `573aac39bc189991d6fac7014b17d60ee3927f6e51456490441026f8a00b69ae`. The new [opening](opening.tex) specifies finiteness and writes the odd-intersection hypothesis using the condition that the conjugator moves the involution. The [source note](sources.tex) links directly to the catalogue readme. Neither change affects the argument. Text extracted by pypdf differs only on page 1. The preamble, master and all 22 proof files are unchanged.

The single-file and chapter builds have identical page content streams, extracted text, named destinations, links and auxiliary labels. There are 104 A4 pages. Printed page 1 is physical page 7. The last passes had no missing characters, unresolved references or box warnings. A local font-configuration lookup warning occurred. The twelve fonts are embedded and have Unicode maps. Using pypdf 6.21.4 and pdfplumber 0.11.9 I checked the page and glyph bounds, 415 named destinations, 866 internal links and 17 external link annotations. The external count includes repeated annotations for a split link. All 48 entries of the [index](RESULTS.md) matched their TeX labels and printed headings on the indicated pages. I inspected renderings of physical pages 1, 2, 7, 25, 42, 60, 83, 93, 97, 101 and 104, including the first large character panel, transport and the presentation result. These are checks of the document and its navigation.
