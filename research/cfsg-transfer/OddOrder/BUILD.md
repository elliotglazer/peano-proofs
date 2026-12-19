# Reading and reproducing the first edition

The [PDF](odd-order.pdf) and [TeX source](odd-order.tex) contain the argument. No external computation, sample verification or proof-checker output is a premise of the mathematical proofs. The checks below concern production and inspection of this edition only.

## Typesetting

In this directory with Tectonic and the standard TeX resource bundle available, run the following command in a clean checkout.

```text
tectonic --untrusted --keep-logs --keep-intermediates odd-order.tex
```

For edition 1.0.0 the engine was Tectonic 0.17.0+20260731 on Windows. The first build may need access to its resource bundle. Tectonic reruns until the labels and contents stabilize. The preamble uses Latin Modern Math and maps set difference to the small set-difference sign. The chapter sources require UTF-8. A PDF produced with other fonts, dates or resource releases may differ bytewise. The [manifest](SHA256SUMS) identifies the archived bytes. It excludes itself.

The master includes opening matter, eleven chapters and sources. The last two parts of Chapter 3 are the worked example and the common extension theorem. Chapter 8 incorporates `08-families.tex`. The older `10-pair.tex` records the original argument and is not an input. Do not compile the chapter files separately.

The [standalone source](../../../releases/odd-order-v1.0.0/odd-order.tex) is a second option. From that directory the same command suffices, with no chapter files. To produce it, start at the master, replace each full input line recursively by the UTF-8 file named there with the suffix `.tex`, remove its trailing newlines, and surround that content by the comment lines `% BEGIN filename.tex` and `% END filename.tex`. Terminate all lines with LF. No letter of the mathematical text is changed. The master, preamble and 16 other sources occur once each. The [release PDF](../../../releases/odd-order-v1.0.0/odd-order.pdf) is the same file as the [chapter build](odd-order.pdf).

## Checks of edition 1.0.0

The following measurements concern typesetting and the index. The [author reading](CHECKS.md) supplies the mathematical checks. The two builds were run in separate directories.

* The PDF has 171 A4 pages, including five pages of preliminary matter. The final theorem is on printed page 164. The [index](RESULTS.md) uses printed page numbers. The [TeX master](odd-order.tex) and [standalone source](../../../releases/odd-order-v1.0.0/odd-order.tex) were both built with the command above. The resulting files had identical page content streams, extracted page text, annotation destinations and auxiliary labels. Their binary wrappers differed. Use the manifest for the archived bytes.
* The final TeX passes resolved the cross-references and had no missing-character, overfull-box or underfull-box diagnostic. The local engine reported a font-configuration lookup warning. All 13 fonts are embedded and have Unicode maps.
* Inspection with pypdf and pdfplumber checked page count, text on every page, text boundaries and link destinations. There are 1,490 internal link annotations, all resolving to page destinations, and seven external annotations. No unfilled reference markers or unresolved glyph codes appeared. Poppler renderings were inspected at the opening, the main transfer result and the conclusion, including the source notes.
* Each of the 211 index entries was checked at its TeX statement and its printed heading using the PDF destination. The four definitions are outside that count. The index takes the page where the heading actually appears. In particular 3.28 and 4.13 appear on printed pages 45 and 58.
* The mathematical comparison is to the [second draft](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder). Its PDF has SHA-256 `20f9902072b149383f8be0ad8f2eda1d29aafcf2267360fcfa08efa115109e4f`. Fifteen of the eighteen source files are unchanged. The three remaining changes update the cover and notice in [opening.tex](opening.tex), the two lines before the theorem in [11-conclusion.tex](11-conclusion.tex) and the closing attribution in [sources.tex](sources.tex). Comparing the extracted text page by page gives changes on physical pages 1, 169–171. On page 170 only one line moved to the preceding page. The body from the first theorem of Chapter 11 onward is identical in the two TeX files.
* The [prior production record](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/BUILD.md) preserves the earlier build findings and repairs. The measured page count and the index do not establish the mathematics.

## File checks

The manifest is relative to this directory and excludes itself. The paths beginning with `../` identify the [closing records](../Closure/PartI/) and the [additional reading](../Closure/part1-extra.md), the [earlier audit manifest](../AuditB1/SHA256SUMS), the four parent guides and the two release files at this tag. For a tagged checkout with a compatible checksum utility, run

```text
sha256sum -c SHA256SUMS
cd ../AuditB1
sha256sum -c SHA256SUMS
```

The [release register](../../../verification/releases.md) identifies the version. Check the catalogued paths at its tag when later revisions have changed parent guides. There is no essential calculation to reproduce separately from the mathematical proof.
