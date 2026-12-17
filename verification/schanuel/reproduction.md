# Reproducing the Schanuel checks

[Paper](../../releases/v1.23.0/schanuel.pdf) · [Claim ledger](../schanuel.md) · [Files and SHA-256](../schanuel-files.json) · [Section map](locations.md)

## PS-X1 and PS-X2 · Offline checks

Use a fresh LF checkout of v1.23.0. These two commands use only the Python standard library. Python 3.9.6 was used for the article inventory and 3.12.14 for the repository replay. Run from the root.

~~~sh
python3 -B scripts/schanuel_examples.py
python3 -B scripts/check_schanuel.py
~~~

The [example program](../../scripts/schanuel_examples.py) uses its own integer and rational inputs. The second command runs [the article checks](../../scripts/check_schanuel.py), including comparison of the first output with [the saved lines](examples.txt). The [repository replay](../computations.md) records its output as PS-ARTICLE and separately binds the article inventory. No example, TeX run or external computation is an essential step of this proof.

1. In $\mathbb Q[X,Y]/(X^2-a,Y^2-b)$ take powers of $X+cY$ for $(a,b,c)=(2,3,1),(2,2,1),(2,2,2)$. The first four powers starting at one have ranks $4,3,4$. In each case check $T^4-2(a+c^2b)T^2+(a-c^2b)^2$. Repeated input polynomials do not imply a common choice of root. The example distinguishes a separating generator from one that loses a factor. See PS-L02.
2. With $B=3$ take the differences of three real coordinates and the correction $(t,-t,0)$ at $t=2^{-4B^2}$. Check row-space membership and a common kernel, the empty projection and five rejections for rank, row-space membership, kernel, radius and row bound. This isolates the projection formula. The toy value of $B$ need not satisfy the theorem's lower cutoff.
3. In the length-two word algebra, use the connection with poles at $0,-1$ at the base point 1. Over the field of 1009 elements compute the equations of the moving test through bidegrees $(9,9)$ for the 49 matrix entries. Check ranks 40 and 48, the identity and the one-ended false positive of right multiplication by $X$. These tests examine the conventions of PS-D02.

The article check matches the inventory, compares the [24 source intervals](components.json) using both the normalized and the original trailing newlines, checks the TeX envelope, 161 unique labels, 448 ordinary or equation references and nine bibliography entries, examines the PDF envelope and resolves local paths in the scoped records. It tests rejection of an unknown reference, a duplicate label, an unknown citation, a changed source and a truncated PDF. Its text checks are deliberately narrower than a TeX parser. They say nothing about the truth of a mathematical assertion.

To recover the reviewed sources, give a directory name that does not yet exist. The command writes the modules with their original trailing newlines. The actual article needs no local modules.

~~~sh
python3 -B scripts/check_schanuel.py --extract ../schanuel-sections
~~~

## PS-X3 · Source provenance

These optional checks use [Astra 6.3 math](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph) at `f85acaa66a368c350b9083ea1793fdc5fc294115` and [OpenAI math](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Schanuel) at `d8a83e95f2784780115951f4e26343f0de305676`. Supply local checkouts at those revisions, preserving LF. With Node.js 24.24.0 and Poppler pdfinfo 26.11.0 the commands are

~~~sh
(cd ../astra-6-3-math/exponential-graph && node scripts/check.mjs)
python3 -B scripts/check_schanuel.py --astra ../astra-6-3-math/exponential-graph --math ../math --pdf-links
~~~

The first command reproduced the Astra offline checks, including the history from v4 through v30 with 25 patches and the example calculations. Its saved stdout had SHA-256 `3afa5ec2fe19c59b6f4459594451896f0ab88be88c7b1091c37e515f2c119718`. The second checked the published 315 hashes and matched 343 line references in the Astra source to 128 hashed files, with 329 distinct source URLs in its PDF. A deliberately out-of-bounds range was rejected. The v30 TeX has SHA-256 `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`. No Lean kernel check is inferred. The linked mathematical records explain which parts of these sources were actually used and how the claims are established here.

## PS-X4 · Standalone build

Copy [the TeX file](../../releases/v1.23.0/schanuel.tex) alone into a new directory. There run `tectonic --keep-logs schanuel.tex` with Tectonic 0.17.0 and the standard bundle. If the required resources are cached one can add `-C`. The repeat build used only the cache. The log had no unresolved references or overfull boxes. The PDF date and file identifier can change between runs.

For the build comparison, pypdf 6.21.4 read both PDFs. All 284 decoded page content streams matched in order. All 713 named destinations referred to pages in range. The 637 internal link annotations resolved to named destinations. The two copies had the same outline headings and 13 distinct external URLs. We inspected renders of pages 1–3, 105, 216, 219, 256 and 284. The external links in the paper and PS notes were checked against retained revisions, with source line bounds where given. This verifies locations and rendering only. The source in the manifest is the version reviewed for the paper argument.
