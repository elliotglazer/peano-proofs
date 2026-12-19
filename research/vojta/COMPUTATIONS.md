# Reproducing the checks for the PA proof of Vojta's conjecture

The proof uses **no essential external numerical computation**. In particular, the enumeration at the start of Theorem 8.1 is part of a proved mathematical construction. Its first successful proof and the searches on general geometric inputs have not been expanded or executed. [The inventory](CHECKS.md) gives the arguments for existence and termination. The finite examples here can disprove a proposed identity or expose a mistaken convention. A successful check does not certify the general proof.

The original review used CPython 3.12.14 with assertions enabled, UTF-8 and the standard library for the main check. Run at the root of a clean copy of this repository with Python 3.11 or later. Use an empty destination name for the optional history extraction.

```sh
python3 -E -B -X utf8 research/vojta/replay.py
python3 -E -B -X utf8 research/vojta/editor/history.py recovered-vojta
```

For the full source comparison add paths to three extracted source trees in the following order. Each path must be the root of the corresponding repository. The [source ledger](SOURCES.md) explains what was read and which arguments are needed.

1. [Peano Proofs at 6edd00c](https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378), the public-v1.40.0 reading edition.
2. [OpenAI math at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676).
3. [A. V. Sutherland’s edition at 91ea0fd](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14).

```sh
python3 -E -B -X utf8 research/vojta/replay.py --sources "$PEANO" "$OPENAI" "$ALPOGE"
```

## Recorded checks

[Program](replay.py) · [release input manifest](SHA256SUMS) · [local replay of the public edition](editor/replay-public.txt) · [original full comparison](editor/replay.txt).

The local replay used CPython 3.12.16 with assertions on 19 December 2026. It covered VO-X1 through VO-X6. The full comparison of 18 December also covered VO-X7 using the three source trees above. The new receipt accounts for one additional file in VO-X1. The revised editorial links change the counts in VO-X6. The public replay leaves the earlier source comparison, PDF checks and manuscript unchanged.

The program compares the output of each Python example with its recorded UTF-8 text, allowing for the Windows line terminator on standard output. It checks SHA-256 digests against the literal file bytes. The inventory includes the two manuscript files and every research file here except the manifest itself and interpreter caches. Local link checks test resolved paths. The extended check tests paths and inclusive ranges where given for links to the three reading trees. It does not test web availability, automatic heading slugs or the mathematical interpretation.

| ID | Replayed evidence and limits |
| --- | --- |
| VO-X1–2 | Exact file set, hashes and rejection of a false digest. The four module and four later records are verified in their original scope. |
| VO-X3 | [Reassemble](editor/assemble.py) the 14 sections with [four recorded textual changes](editor/amendments.json). Check byte equality, labels, references and citations, [restore](editor/history.py) the texts behind the earlier reviews and reject a damaged manuscript. |
| VO-X4 | Reconstruct the source snapshots needed for the [opening variants](contact/review/d0_binding.py) and [projection and descent tests](geometry/review/counterchecks.py). Compare their outputs to [opening](contact/review/d0_binding.txt) and [geometry](geometry/review/CHECKS.log). The different snapshot hashes have not been reassigned to the current source. |
| VO-X5a | [Arithmetic](arithmetic/checks.py) · [output](arithmetic/checks.txt). Checks finite examples of jet substitution, energy, interpolation and rank, with failing alternative lifts. |
| VO-X5b | [Contact](contact/counterchecks.py) · [output](contact/counterchecks.txt) · [cross-check](arithmetic/review/contact_checks.py) · [output](arithmetic/review/contact_checks.txt). Includes 113,904 rounding profiles and tests of derivative selection, prime and degree conditions, corrections and signs. |
| VO-X5c | [Local comparisons](contact/review/selfchecks.py) · [output](contact/review/selfchecks.txt). Checks residue choices and derivative gains, including the case with a supplementary coordinate. |
| VO-X5d | [Assembly examples](editor/diagnostics.py) · [output](editor/diagnostics.txt). Exercises the rational support, 16,080 local comparisons, failures of primitive normalization, 4,368 ramification profiles, finite end clauses and 3,540 nonzero determinants. Among the controls are repeated primes and a weakened congruence at a ramified place. |
| VO-X6 | Local Markdown paths and an inventory of external links. |
| VO-X7 | With `--sources` only, check the [source identities](arithmetic/sources.py) against the [record](arithmetic/sources.tsv), the contact review's source digests and the paths and line ranges in the three reading trees. |

Separately the unmodified public edition's [replay](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/scripts/protocol_a.py) was run from that tree with `python3 -E -B -X utf8 scripts/protocol_a.py`. [Recorded output](editor/public-replay.txt) reports nine records, 7,771 distributed inputs and 432 outputs in 175 groups. It applies to that older edition, independently of the Vojta proof.

## Manuscript

Tectonic 0.17.0 built the [single-file TeX](../../releases/vojta-v1.0.0/vojta.tex). The PDF was rebuilt from that file in an empty directory with the same cached TeX bundle and matched byte for byte. In a new writable directory containing a copy of `vojta.tex` run the following with an initialized Tectonic cache. Omit `-C` to allow a first download. Other font, bundle or tool versions can produce different bytes.

```sh
SOURCE_DATE_EPOCH=1797559200 tectonic -C --keep-logs --keep-intermediates vojta.tex
```

The optional [PDF check](editor/pdf-check.py) uses the exact package versions in its [output](editor/pdf-check.txt). From the repository root run

```sh
python3 -E -B -X utf8 research/vojta/editor/pdf-check.py releases/vojta-v1.0.0/vojta.pdf
```

All 86 pages rendered, 386 internal links resolved, and the compilation log contained no undefined references or overfull boxes. Page samples including the abstract, product estimates, determinant, program and bibliography were inspected visually. The PDF and TeX digests appear in the manifest. The optional PDF check is separate from the standard-library evidence replay.
