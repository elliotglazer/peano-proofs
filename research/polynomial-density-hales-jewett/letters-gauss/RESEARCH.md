# Research guide and findings

17 December 2026. [Project scope](PROJECT.md) and [ledger](LEDGER.md). This is the arbitrary-pair continuation of [the earlier binary Gaussian argument](../diffuse-pair/RESEARCH.md). The manuscript sources here are original LaTeX adaptations for this project. The mathematical reviews below are additional research notes, not transcriptions of outside sources.

## History and findings

**LG-F01.** The binary kernel proof used the singleton bit inside a column. For a general alphabet the appropriate alphabet of rows is the full set of old words, and the inside-column query reads \(b(\alpha)\), including when two rows merge. The between-column query retains all pair letters. [First version](drafts/01-covariance.tex), [second version](drafts/02-covariance.tex). The second adds the contextual link to `le:vertex`. Its precise two-reading scope is checked in LG-W01. This comparison does not supply the positive measurement argument. No calculation in the proof changed.

**LG-F02.** Merely looking at the successive sites at \(\beta\) as in the binary proof would leave untested colors on their pairs. The [moment argument](drafts/01-moments.tex) instead uses the common fresh system. The original marked words are never reduced to binary ones. An exact control below shows why erasing the differing marks in a mixed product is invalid. [The second ambient draft](../letters-root/drafts/02/ambient.tex) suffices. A subsequent version `a55206139b050c12f5bad390a3245a07993713baf7ae8a2c7adb7eb9b7b41b40` adds the explicit distinction between deletion at fixed arbitrary contacts and appending at two-color contacts. The proof uses precisely these scopes. The conditional Gaussian and edge sections between the two local modules are reused byte for byte from [Gaussian alignment](../diffuse-pair/gaussian.tex) and [ordinary edge transfer](../diffuse-pair/edges.tex).

**LG-F03.** [Joint incidence and threshold review](review/poisson.md). Equal positive prefix lists with bijections do not on their own imply equal counts of joint incidences after extension. See LG-P03, LG-P08. In the same reading one uses the four commuting restriction maps. For distinct words the comparison is one-sided with an additional probability bound on lost coincidences. The four-inclusion clarification and rational domination at the threshold are incorporated in [draft 02](../letters-poisson/drafts/02/), checked in LG-W02. The hashes of the earlier input versions in [INPUTS](review/INPUTS.sha256) are retained, with source paths pointed to their byte-identical frozen copies. The original list using moving paths had digest `9254bc284ab8196e2732d3fc59b1f5451f9d167cab0defd64069c6b259cce1fd`.

**LG-F04.** [Second wave review](review/ghost.md), [versions](review/GHOST.sha256). A single character correction need not be available merely from separate one-word character extensions. The common-mask argument of `pr:relations` supplies the inter-reading relations, with the second draft explicitly grouping the nonnegative terms before squaring. A different issue affects the original two readings when an exterior is erased. Full arbitrary deletion is proved for the scalar wave only. Joint diagram comparison with both old readings needs only the additional section \(t_U=0\). After selection the first system alone is designated, with the second scalar satisfying its joint shift invariance. The disposition and its use in centering are LG-W03–06.

**LG-F05.** [Prefix audit](review/arity.md), [versions](review/ARITY.sha256). Taking one union bound per entry of all earlier arrays would cost at least an exponential factor. The law at each activation already concerns the whole physical prefix, so deterministic restriction contracts its error exactly once. Product grids are used after the exact limiting comparisons.

## LG-T · Reproduction

Use the enclosing article's build for typesetting. [First](checks/01-build.txt) and [second](checks/02-build.txt) logs record partial-reader checks with Tectonic 0.17.0. Both produced a PDF, with an underfull box in the retained Gaussian section. The temporary harness and local outputs are outside the evidence package. The second harness used the corrected R35 bibliography title. These are layout checks only.

From this directory, Python 3.9.6 with the standard library gave [this output](results/marks.txt) for [the exact control](checks/marks.py). To compare and verify the source identities, run

```sh
python3 -I -B checks/marks.py | diff - results/marks.txt
shasum -a 256 -c review/INPUTS.sha256
shasum -a 256 -c review/GHOST.sha256
shasum -a 256 -c review/ARITY.sha256
shasum -a 256 -c SHA256SUMS
```

The program enumerates the 184 ordered assignments at one through five rows for each of one, two and three columns, including the empty active list. It compares the old-cell source and color rule under the two orders of lifting. Among the 108 two-column words in its test alphabet, using an auxiliary bit as the interior color changes 72 settings and collapsing color two changes 36. Mixed products use \(H=\mathbb F_p^2\), two fresh sites and four marked settings with a third pair color. Exact arithmetic uses integer pairs representing \(1,\mathrm i\) for \(p=2\) and \(1,\exp(2\pi\mathrm i/3)\) for \(p=3\). The subgroup of arguments has rows \((x+r,x,x+Tr,x+(I+T)r)\), with \(T(a,b)=(-b,a)\) applied sitewise and signs \(+,-,+,-\). It checks the shift average against direct coefficient contraction on all 256 and 6561 rows, for both tested bits. An individual changed shift, a changed bit and substituting a binary marked setting for a third-color one each break the identity.

The deletion control has phases \(t+ah+2ab\) and \(t+ah\) on four uniform variables in \(\mathbb F_3\). Each separately is uniform, while the conjugated product has mean \(1/3\). Replacing the first reading by the second would give one. Also the singleton prefix \(\{0\}\) has two possible bijective extension lists \(\{00\},\{01\}\) with empty intersection. Thus the stronger inference discussed in LG-F03 cannot be made from the separate bijections alone. These examples are diagnostics, with no software premise for any infinite or variable-size claim.

The active modules are [covariance.tex](covariance.tex) and [moments.tex](moments.tex). No issue is left open in the stated local applications. To resume, compare any later assembled revision against the indicated pinned versions and recheck any changes in ordered restrictions, deletion, lower observations or threshold consumers. The research package carries this component's author evidence. The final assembled decision is separate.
