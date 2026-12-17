# Simultaneous alignment and the joint count arguments

The article files cover Chapters 32–37 and 70–75. [Interfaces](INTERFACE.md) specifies the assumptions, notation and returns. [The partial reader](read.tex) orders all eleven files. It uses the common preamble. It omits earlier chapters and thus has external references resolved only in a full article. A Tectonic 0.17.0 check produced 56 pages with no overfull lines. Its purpose is a layout and source check.

* [Mathematical records HGA-01–13](notes/alignment.md) give source identification, antecedents, reconstructions, changes and checks for each block.
* [Cross-reading HGA-14–17](notes/time.md) treats the choice of time axis, common contact and prediction hypotheses, the return to absolute atoms and the signed point-process application.
* [Local article hashes](notes/01-article.sha256) pin the text. [Inputs to the additional review](notes/inputs.sha256) identify the neighboring versions as read. A digest in this list identifies that revision even if an active file is subsequently replaced. [Contents](SHA256SUMS) records the local archive itself, excluding generated builds and the manifest itself.

## Diagnostics

The six scripts in `checks` are standalone finite comparisons run with Python 3.9.6, without optimization, using only the standard library and the local helper from `masks.py`. The printed-reference check additionally uses the R35 TeX and PDF in that order as arguments, in the exact versions at HGA-01, and Poppler `pdftotext` 26.11.0. Run each script with `python3 -B` and compare standard output with the file of the same stem ending in `.txt`. All six printed outputs matched on a fresh invocation. No script is a premise for a general claim.

1. [Rectangle](checks/rectangle.py) separates the structural support and uniform distance assumptions.
2. [Printed references](checks/printed.py) checks cited labels against the actual printed numbering.
3. [Masks](checks/masks.py) checks ranks, reciprocal size factors and repeated projection constraints.
4. [Parity](checks/parity.py) enumerates split and alternating cases.
5. [Labels](checks/labels.py) verifies the prefix and two-part changes and gives a control with a test varying with the cut.
6. [Orientation](checks/orientation.py) checks the signed reversal and detects use of the wrong denominator.

## Earlier versions

Numbered versions within `drafts` preserve intermediate text. The two versions of the counting introduction, signed application, rectangular and linked arguments separate the first treatments from subsequent clarifications. In particular the signed application names Lemma 1.4, the rectangular sum has its reference in prose, and the linked argument spells out extension through an isotropic subspace and the summation convention. Reader 10 repeated reader 09 and therefore still lacked the last two inputs. Reader 11 is the full local order, checked including both files.

The first mask script used an obsolete row while eliminating a pivot. Its failed run reached the first binary codimension case, with the partial standard output preserved. The active script reads the updated pivot entry on every step. The orientation script keeps the first version and its identical readings, with the redundant divisibility assertion made explicit on replay. All qualifications concerning these checks are local to their finite implementations.
