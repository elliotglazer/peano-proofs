# Working record and reproduction guide

17 December 2026 UTC. Start with the [scope](PROJECT.md) and [verification ledger](README.md). The [full revised Schanuel paper](../../../releases/v1.28.0/schanuel.tex) and [companion](../../../releases/v1.28.0/maxwell-pa.tex) preserve the statement of [release 1.23.0](../../../releases/v1.23.0/schanuel.tex). The latter remains the source of all PS line numbers. The release manifest records the publication state.

## Development

* The original [Schanuel research handoff](../../primitive-schanuel/RESEARCH.md), [grid record](../../../verification/schanuel/record-grid.md) and [heat record](../../../verification/schanuel/record-energy.md) show the context of the disputed passage. They are preserved without amending their old verdicts. The [PA review of the grid](../../primitive-schanuel/notes/review-grid-pa.md) already distinguishes the two clipping hypotheses at PS-GP07.
* The [earlier completion study](../../isigma1-review/schanuel/maxwell-supplement.md) investigated the issue on the weaker-theory proof. It includes uniform rotation tails, replicated centers and a possible separate lower estimate. The [shorter proposed replacement](../../isigma1-review/schanuel/amend/maxwell.tex) used a cold-register permutation estimate and clamped cores to prove just the upper bound required in the sweep. See also [the scope of that patch](../../isigma1-review/schanuel/amend/README.md), especially SA-03–04. This is mathematical provenance. The weaker-theory interpretation is not used to prove the PA extension.
* [Odd zeta Appendix A](../proof/clarifications.tex) adapted the shorter proof to PS and checked the applications of a localized equality and global upper bound. The [odd zeta handoff](../proof/RESEARCH.md) contains its earlier drafts. The [new working argument](notes/finite-stops.md) gives the equality on the full locus. Both discarded comparator outputs converge to the marker when shifted back. Retaining their two defects in the joint inequality proves the reverse bound using one finite test. This avoids an additional word-length or rank limit.
* [The use-site record](notes/use-sites.md) traces the defect and displacement through the paired variation, repeated heat constructions, correction after rotation, clips, restricted bands and flags, and the effect on the later PA texts. It records failure examples for an uncontrolled projection and the dual clip without purity. [The exact controls](checks/control.py) include the failed gate reversal and failed last-gate coordinate choice. Their purpose is to expose errors that a formally similar calculation could hide.
* [M1](drafts/m1/maxwell-pa.tex) is the original standalone expansion. Its [first typesetting log](drafts/m1/maxwell-pa.log) records an unavailable bold-italic font. [M2](drafts/m2/maxwell-pa.tex) removes the title emphasis and has a [working PDF](drafts/m2/maxwell-pa.pdf). [M3](drafts/m3/maxwell-pa.tex) adds the source qualifications, digit reindexing, core and restriction distinction, scalar sweep slack, endpoint orbit rule and explicit upward clip budget. M3 and the [working source](maxwell-pa.tex) are equal. The [patch generator](checks/revise.py) and [exact patch](r27-maxwell.patch) preserve the full changes against R27. The earlier review materials are the original project texts. The finite-stops and use-site notes are new mathematical notes on this supplement. No external preprint is redistributed.

## Source boundaries

The project input PS, its earlier receipts and the articles checked through release 1.27.0 have exact digests in [the release inventory](checks/releases.txt). The related internal sources have exact digests in [the companion list](checks/related.txt). For the earlier manuscripts, the longer review and the proposed change log also appear at revision `07b8c6320987c7177ced9192a34a5e4f55a52592`. The old proposal reviewed there is [the pinned arithmetic source](../../isigma1/schanuel-isigma1.tex). The short TeX passage is included for its clamping argument. Those studies and the late PA supplement are distinguishable in the source histories.

The two external sources below are used for provenance and cross-checks. The manuscript gives the estimates against the PS inputs directly. Neither preprint is an unproved external lemma here.

| Work and version read | SHA-256 of the TeX | Uses |
| --- | --- | --- |
| [Astra v30](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex) | `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7` | 16003–16180, 17209–17244, 20748–20757. Localized computation, translated orbit and interval domain. |
| [OpenAI adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex) | `d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c` | 8630–8674 and 9537–9649. Pure clips, finite testing convention and localization hypothesis. |

The [earlier source checker](../proof/checks/verify_sources.py) and [its inventory](../proof/checks/sources.tsv) cover the relevant pinned repositories. Their access instructions are in the odd zeta guide. The present ordinary tests require only the files of the project. Any future amendment affecting the pad action should first check whether a simultaneous digit shift still reindexes every test and whether the two comparison outputs converge in the same topology used for the lower limit. Both conditions enter the new cancellation.

## Checks and reproduction

No computation below is a premise in the proof. The two gate identities and estimates are proved in MX §§1–2. The [finite script](checks/control.py) exhausts small cyclic permutations and all pairs at $n=5$, $i=1$, then tests selected larger boundary cases. The [recorded output](checks/control.txt) includes the incorrect controls. The [release inventory program](checks/releases.py) records source hashes, cross-references from PS §§2, 4 and 21 and citation locations. The dependency analysis requires the separate reading recorded in PS-MX13a. The [handoff checker](checks/handoff.py) tests local Markdown paths and source hashes. It does not resolve web addresses.

Start here in `research/odd-zeta/protocol-energy/`. Use ordinary Python without `-O`, with the standard library as in Python 3.9.6. Commands use a temporary directory and leave the earlier release untouched.

~~~sh
set -e
export LC_ALL=C
ROOT="$(cd ../../.. && pwd)"
HERE="$PWD"
PS="$ROOT/releases/v1.23.0/schanuel.tex"
OUT="$(mktemp -d)"
shasum -a 256 -c SHA256SUMS
python3 checks/control.py | cmp - checks/control.txt
python3 checks/releases.py "$ROOT" | cmp - checks/releases.txt
python3 checks/handoff.py "$ROOT" | cmp - checks/handoff.txt
python3 checks/revise.py "$PS" "$OUT/build"
cmp r27-maxwell.patch "$OUT/build/r27-maxwell.patch"
mkdir "$OUT/replay"
cp "$PS" "$OUT/replay/schanuel.tex"
(cd "$OUT/replay" && patch -p1 < "$HERE/r27-maxwell.patch")
cmp "$OUT/replay/schanuel.tex" "$OUT/build/schanuel.tex"
cmp "$OUT/build/schanuel.tex" "$ROOT/releases/v1.28.0/schanuel.tex"
~~~

The [replay log](checks/replay.txt) records that the independent system patch and source generator agreed. As a negative check the generator rejected the original bytes with the first `Maxwell` changed to `maxwell`. The [handoff output](checks/handoff.txt) records the paired digests and link count. For this check at preparation time the sibling growth folder and the separately contributed early TeX were also tested by the program's two optional path arguments.

With an available Tectonic 0.17.0 cache, compile both papers. The optional PDF check used Python 3.12.14 with pypdf 6.21.4. [The checker](checks/review_pdf.py) verifies that internal PDF destinations exist on actual pages, references have labels without duplicate names, and the logs contain none of the listed warnings and box problems. The harmless package description containing `info/warning/error` is excluded. [Output](checks/review_pdf.txt) binds the files. A second local build from the earlier tagged source and the verified generator reproduced both PDFs exactly. Different font and resource versions may produce different PDF bytes.

~~~sh
cp maxwell-pa.tex "$OUT/build/"
(cd "$OUT/build" && export SOURCE_DATE_EPOCH=1797490800 && \
 tectonic -C --keep-logs --keep-intermediates maxwell-pa.tex && \
 tectonic -C --keep-logs --keep-intermediates schanuel.tex)
python3 checks/review_pdf.py "$OUT/build/maxwell-pa.tex" "$OUT/build/schanuel.tex"
~~~
