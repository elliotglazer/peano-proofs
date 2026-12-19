# Reading and reproducing the draft

The [PDF](odd-order.pdf) and [TeX source](../../../../../../../../research/cfsg-transfer/OddOrder/odd-order.tex) contain the argument. No external computation, sample verification or proof-checker output is a premise of the mathematical proofs. The checks below concern production and inspection of this edition only.

## Typesetting

In this directory with Tectonic and the standard TeX resource bundle available, run the following command in a clean checkout.

```text
tectonic --untrusted --keep-logs --keep-intermediates odd-order.tex
```

For the archived draft the engine was Tectonic 0.17.0+20260731 on Windows. The first build may need access to its resource bundle. Tectonic reruns until the labels and contents stabilize. The preamble uses Latin Modern Math and maps set difference to the small set-difference sign. The chapter sources require UTF-8. A PDF produced with other fonts, dates or resource releases may differ bytewise. The [manifest](SHA256SUMS) identifies the archived bytes. It excludes itself.

The master includes opening matter, eleven chapters and sources. The last two parts of Chapter 3 are the worked example and the common extension theorem. Chapter 8 incorporates `08-families.tex`. The older `10-pair.tex` records the original argument and is not an input. Do not compile the chapter files separately.

## Checks of the second draft

* The PDF has 171 A4 pages, including five pages of preliminary matter. The final theorem is on printed page 164. The [index](RESULTS.md) uses printed page numbers.
* The final TeX pass resolved the cross-references and had no missing-character, overfull-box or underfull-box diagnostic. An earlier unsuccessful build exposed a missing theorem input and a dropped equation label. The final typeset document includes both. The local engine reported a font-configuration lookup warning. All 13 fonts used in the document were found embedded in the finished PDF.
* Inspection with pypdf and pdfplumber checked page count, font embedding, text on every page, link destinations and the text boundaries. The draft has 1,490 internal link annotations, with their named destinations present, plus seven external annotations. No unfilled reference markers or unresolved glyph codes were detected. Poppler page renderings were inspected at representative opening, proof, equation, example and closing pages. The source references are also readable in [the source notes](sources.tex).
* The source index was checked against the final auxiliary references, headings and the TeX input list. There are 211 results exclusive of definitions. The archived manuscript has 18 TeX inputs including the master and the preamble, plus the separate historical draft. The index uses the actual PDF destinations of the numbered results, checked against their printed headings. For Theorem 3.28 and Lemma 4.13 the auxiliary label file gave the preceding page. The visible headings and the PDF destinations agree at pages 45 and 58 respectively.

The chapter inventories record small examples and inequality checks. Each mathematical one is accompanied by a derivation. The auxiliary document checks establish the state of the printed artifact only.
