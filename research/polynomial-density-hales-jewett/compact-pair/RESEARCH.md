# CP-R. Resuming the pure-wave argument

This directory is the R35 component on pure readings, exponent reduction and joint diagonal terms. [Scope](PROJECT.md), [mathematical ledger](LEDGER.md), [findings](FINDINGS.md), [joint application checks](checks/joint.md), [finite controls](checks/controls.md), [source inputs](checks/INPUTS.sha256), [manifest](SHA256SUMS).

## Development path

1. [CP-N1](notes/discovery.md) records the change from a one-section ray to an unrestricted orbit partition and the change from a possible extra activation to a single auxiliary character sum. The original [extraction](drafts/01/extract.tex) and [prime reduction](drafts/01/reduce.tex) are the corresponding current manuscripts.
2. [CP-N2](notes/endomorphisms.md) records two proposed stronger tests for invariant modules. They were not needed. The actual downstream argument requires nontrivial action of a minimal module per word and control of both sides of multiplication on the *joint* algebra. The stronger optional tests are outside the proof.
3. The [first polar notes in TeX](drafts/01/diagonal.tex) contain a false symmetry shortcut. The [two-sided repair](drafts/02/diagonal.tex), [orbit integration](drafts/03/diagonal.tex), [shared sampling edit](drafts/04/diagonal.tex) and [current version](drafts/05/diagonal.tex) preserve the development. Use [diagonal.tex](diagonal.tex) after [profile](../lower-pair/profile.tex) and before [the joint compressed array](../lower-pair/shear.tex). CP-C3 also records a counterexample to a stronger downstream lifting claim.
4. Read [transfer](../pair-root/transfer.tex) for the common-count comparison and [end](../pair-root/end.tex) for the dichotomy. All these references are project-internal proof links. The three current sections appear in [reader.tex](reader.tex) with nearby inputs. Earlier [readers](drafts/readers/) were temporary versions intended for the component root and are retained as integration evidence only. Their relative inputs assume they have been copied back to this directory.

The TeX modules and programs are original working files. CP-N1 and CP-N2 are edited mathematical extracts from development, not private correspondence. No third-party preprint text is included. The record describes the actual available history of the present scope and preserves superseded claims as superseded. A further extension to a different pair alphabet would require a separate analysis of incompatible edge settings. No such extension is asserted here.

## Reproduction

The partial reader compiled using Tectonic 0.17.0 with a populated cache. The two unrelated cross-references to omitted marker and return sections are noted in CP-F5. Use the integrating manuscript to obtain all introductory references.

```sh
mkdir -p build
tectonic -C --keep-logs -o build reader.tex
shasum -a 256 -c SHA256SUMS
```

Use the [controls](checks/controls.md) to replay the exact examples. The local reader PDF is an untracked build product. The full released proof should be read from the integrating manuscript. Input hashes identify the precise sibling versions used in this component even if those siblings later change.

