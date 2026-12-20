# Reproducing the checks

20 December 2026 · [Mathematical inventory](VERIFICATION.md) · [Findings](FINDINGS.md) · [Closing review](REVIEW.md)

Use an unmodified checkout of `public-v1.43.0` or `abc-isigma1-v1.0.0`, with LF line endings. All paths below start at the root of that checkout. The release was checked with CPython 3.12.16. The default commands use only the Python standard library.

```text
python -E -B -X utf8 research/abc-isigma1/constants.py
python -E -B -X utf8 research/abc-isigma1/check.py
```

## AC1 · Constants

[constants.py](constants.py) evaluates exact rational inequalities by integer arithmetic. Its file of results is [constants.txt](constants.txt). The default [checker](check.py) compares the full report, including its last line. See the [five working calculations](RESEARCH.md) for the inequalities in context.

| Application | Arithmetic performed and scope |
| --- | --- |
| 03 | Bound $\log 2$ between $0.69$ and $0.70$, and bound the real constants in the harmonic sum and exponential tails by partial sums. For the upper estimate on $e^{0.69}$ the tail from degree eight is less than twice the first omitted term by the ratio bound. With $\tau\ge39321600$, $P\ge1$ and $t=\tau P$ the normalized surplus in §4 is at least $84932873/9830400000$. |
| 03–05 | For each of the degree, eliminant and grouping estimates, write the polynomial on the left as $f(x)$ with $x=N-2$. Check the initial inequality at zero and every coefficient of $b f(x)-f(x+1)$ for the growth factor $b$ of the right side. This proves the step on **all** nonnegative integers. Check the base and first ratio bounds for the auxiliary powers of $s$. |
| 05–07 | The lower estimate on the contact gain is $13427/5000+533/(400N)$. Subtracting $2.68+1/200$ from the constant term leaves $1/2500$. The digit allowance and the comparison $1/4<1/3$ are checked separately. |
| 05, 09, 13 | The affine exponent pair for $RB$ is $(584,168)$. The factor $2^6$ pays for $60+3$. The two small indices serve as checks on substitution only. Verify the numerical mask, dimension and detour estimates after cancellation of the powers in the proof. The remaining bound for $\Gamma/(nR^2)$ is $5424$. |
| 15 | Check the coefficients of the excess power for the maximum. The scan and the comparison outside the box are proved in Corollary 1.3. No tower or list of triples is expanded. |

Nine deliberately altered inputs must fail at their intended inequalities. They change the logarithm bound, count, contact factor, reserve twice, Taylor gap, slope, offset and site loss. A rejection concerns this certificate only. The proof of each reduction to a rational calculation is in the article. No statement relies on floating-point evidence or on an external verifier as an axiom.

## AC2 · Inputs and revisions

[INPUTS.sha256](INPUTS.sha256) covers 22 predecessor files from `public-v1.42.0`. [SHA256SUMS](SHA256SUMS) covers the paper pair and this directory apart from the manifest itself. The [collection inventory](../../verification/public/evidence.json) covers that manifest too. Both local lists contain SHA-256 and a root-relative pathname separated by two spaces. The negative control changes the text of a stored replacement and requires the draft digest check to fail.

[drafts.json](drafts.json) stores the SHA-256 of the release source and two chronological sets of replacements. Each triple specifies zero-based start line, exclusive end line and literal replacement text, with line endings. Ranges are relative to the released file in both sets. Copy intervening lines unchanged. These commands write each earlier manuscript as UTF-8 bytes to standard output. Redirect in a binary-safe shell to a location outside the checkout.

```text
python -E -B -X utf8 research/abc-isigma1/check.py --draft first
python -E -B -X utf8 research/abc-isigma1/check.py --draft second
```

| Source | Lines | SHA-256 |
| --- | ---: | --- |
| First working paper | 2,613 | `58156a957e0441bc3150ab7a5ac5e0ce7c20babc62373c7d5acf8636ab9b4eeb` |
| Second working paper | 2,668 | `8b3d6f45723e0d51841813601823783d8ca49c7bb6b703ab6e9f25b48d361567` |
| [Released TeX](../../releases/abc-isigma1-v1.0.0/abc.tex) | 2,691 | `31ad7644fc7077aa2f772cf627dbc6e8988ce14aa3e50567d789f32b29654a4e` |

## AC3 · Typesetting and links

Copy the single release source to a clean directory and run the following command there with Tectonic 0.17.0+20260731 and its populated bundle cache. For a first build the cache must be populated, for instance by omitting `--only-cached`.

```text
tectonic --untrusted --only-cached --keep-logs --keep-intermediates abc.tex
```

The distributed [PDF](../../releases/abc-isigma1-v1.0.0/abc.pdf) has SHA-256 `d9868f5bad9270cc992a01b2c5a594227086fdc49802a8ba7a7306315c40cac5`. A second build produced `5a7f430255a40bab1975e90aefe27fab29c71f8bfd98268ff6f65604448ac550`. The byte streams of the two files differ. All 34 decompressed page contents, media and crop boxes, extracted texts, page images and link destinations agree. The build environment reported a Fontconfig configuration warning. No missing glyphs, unresolved references or overfull boxes were found in the TeX logs.

For an additional check on the distributed copy use pypdf 6.21.4, pypdfium2 5.13.0 with PDFium 153.0.7999.0 and Pillow 13.0.0.

```text
python -E -B -X utf8 research/abc-isigma1/check.py --pdf
```

Compare the uncompressed page contents and RGB buffers at 108 dpi with [pages.tsv](pages.tsv). The SHA-256 of the concatenated RGB bytes is `1b1955e767c33eb64792ca0d6dbfff9e7db64b868d02944058d886434d05d4ed`. All 130 named destinations and 166 internal links resolve to pages. The nine URI annotations in reading order are in [web.tsv](web.tsv), including two rectangles for a single address. These tests are sensitive to renderer versions. They do not establish the mathematical claims.

For the collection-wide commands and the earlier checks see [public replay](../../verification/public/replay.md).
