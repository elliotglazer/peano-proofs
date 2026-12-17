# WU · The use of the PA predecessors in weak Schanuel

Mathematical review under Protocol A, section scope, 17 December 2026 UTC. This is a supplementary author-team reading of the dependency question. It uses the earlier [review](../README.md) and [PA findings](../../../verification/schanuel.md), including their counterexamples. It gives no independent expert certification or machine-checked derivation.

**Outcome.** For [Sr](../../../releases/v1.28.0/schanuel-isigma1.tex) I found no unresolved use of a premise available only in a correction to the cited review draft P1. In particular the finite price construction uses the internal plane and label results of E through §12. The later ERH pressure and clock arguments do not enter. The Schanuel timing estimates use the finite common schedule, both extensions, the enlarged trial count and the translated interval width. For the Maxwell locus the full-locus **upper** bound suffices. The proof uses the exact determinant calculation on localized complex states. A claim that digit restrictions preserve those states would go beyond the argument. The explicit constant at the end of §27 additionally uses ordinary mathematics from P4 for standard finitely many exceptional pairs. This last input is expressly identified in Sr and affects neither the internal tail proof nor the least-constant search.

## What I checked

| Record | PA passages compared | Issue and disposition |
| --- | --- | --- |
| [WU-P1–5](prices.md) | §§1–8 and 21, PS-F04, F05, F09 | Joint degree, primitive minimal equations, common prices, plane alignment, limit observations and energy. The unrestricted leading-coefficient statement has a counterexample. All three applications rechecked in Sr. |
| [WU-G1–5](grades.md) | §9 in both revision steps, PS-F02 | Common grades including the empty cases, prefix entropy, translated states, activation, the extent of the Maxwell formula and the two clock choices. |
| [WU-W1–4](words.md) | §§10–13, 16–19, PS-F01–04, F06, F10 | Finite differentiations, independent ends, formal lift before coefficient bounds, joint rank, specialization, cost for a list. |
| [WU-T1–3](sampling.md) | §§14–16, 18–19, PS-F07–08 | Meaning of the anchor convention in V and P1, subgroup tests, common width and powers, order of selection, two residues, geometric comparisons and the fixed-dimension application. |
| [WU-X1–3](exception.md) | §§1, 16, 19–20 and the last subsection of Sr §27 | Stronger projection in both induction alternatives, Taylor margin, role of exact grids and scope of conservation. |

I compared the source changes against the arguments at the calling sites. The table of textual changes is a finding aid. It includes shifts in wording, formatting and references. The object of the mathematical check is a hidden later-version dependency. For the unchanged parts I retained the substantive [number tests](../schanuel/07-numerical.md), [growth](../schanuel/08-growth.md), [tail](../cross/finish-height.md), [amendments](../new-cross/amendments.md), [clamping](../new-cross/clamping.md) and other receipts cited in the records. The published PA checks distinguish their own development labels PS0–PS3. Those labels should not be interchanged with the version names below.

## Versions and resolution order

[The source index](source_map.tsv) starts with exact SHA-256 values and repository-relative paths for all eleven source or patch inputs. [The additional manifest](prior.sha256) identifies the earlier readings used and the three matching weak-paper PDFs. The PDF check here establishes file identity only.

* [P1](../../../verification/r32/earlier/schanuel-review.tex.txt) at `4426c86f` is the review draft cited under `PSPA`. [P3](../../../releases/v1.23.0/schanuel.tex) at `a13255a1` is the earlier PA release. [P4](../../../releases/v1.28.0/schanuel.tex) at `26cbc647` is the revised PA manuscript cited under `PSPArev`. [M](../../../releases/v1.28.0/maxwell-pa.tex) at `4bf7614e` is the companion. [E](../../../releases/v1.28.0/erh-isigma1.tex) at `4b3771ce` supplies the internal weak interfaces. The source details for the use of Astra V are in WU-T1.
* [S0](../../isigma1/schanuel-isigma1.tex) at `65de1535` is the source used in the earlier readings. Unless otherwise indicated, the present mathematical records cite line numbers in [S](../../../verification/r32/earlier/pre-anchors/schanuel-isigma1.tex) at `4d1b069f`. In the change tables a group label such as 09.03 belongs to the named comparison and counts groups within the old source section. A plus after a line number denotes an empty range immediately after that line.
* **First pass.** The words “bounded formats” alone in S Lemma 22.1 could leave out essential wire bounds. WU-T1 traces the narrower inherited convention and tests wider interpretations. I recommended making the assumptions local and separating the two kinds of grades and the allowed range of cap parameters. [Four changes](../../../verification/r32/changes/schanuel-anchors.patch) give [Sf](../../../verification/r32/earlier/pre-height/schanuel-isigma1.tex) at `815357e8`. WU-T3 checks the exact revised statement through its final applications. S lines following the first two edits shift by two, those following the lemma by ten and those following the anchor reference by eleven.
* **Second pass.** Even at the rational number 1 an arbitrary primitive equation need not give the finite part of height. See WU-P1. [Three changes](../../../verification/r32/changes/schanuel-height.patch) require the primitive minimal data in the two clearings and the formula itself. They give Sr at `7dee7287` without any line shift from Sf. WU-P5 and WU-X3 close the applications. The weak numerical predicate at Sr 211–235 already imposed the minimal data. I requested no change in that predicate.

## Reproduction

With Python 3.9.6 and the standard library I checked the source identities, exact ordered patch application with context and counts, reference locations and wording, and the version differences. There are 103 P1, four P4 and 23 E citation occurrences. An initial raw count included the bibliography-width argument `{PSPA}`. The script now removes that argument and allows the one bibliography entry for each key. Regenerating a unified diff independently can align repeated display lines differently. I used the supplied patches and compared the entire reconstructed source with each hashed successor. Multiline and commented references have local controls. The program makes no mathematical decisions.

From repository root with the record in its intended location run

```sh
cd research/isigma1-review/weak-use
shasum -a 256 -c SHA256SUMS
python3 -I -B source_map.py | diff -u source_map.tsv -
cd ../../..
shasum -a 256 -c research/isigma1-review/weak-use/prior.sha256
```

The source check reports any unreviewed hash as an error. The expected comparison is empty. The additional manifest uses paths from the repository root. No numerical value of a threshold or exceptional test was needed for this audit.
