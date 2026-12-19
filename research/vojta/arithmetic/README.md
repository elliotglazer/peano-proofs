# Arithmetic for the truncated Vojta inequality

This research handoff accompanies the arithmetic section of the Vojta v1.0.0 manuscript. It covers the one-target obstruction, the rational basis bound and the Witt calculus. It was prepared on 18 December 2026 UTC. It is an author record for this portion of the argument. The full manuscript and its release record govern the assembled result.

## Reading order

1. [Arithmetic section](arithmetic.tex). Theorem v:ar:obs has a single arithmetic formulation with variable length and rational parameters. It forbids simultaneous target and helper jets at unbounded primes. The approximation data are fixed first. Lemmas v:ar:lattice and v:ar:witt give two separate inputs to the applications. Nothing in this section claims a bound on the first possible certificate prime.
2. [Original working notes](notes.md). A1–3 record the restriction to one helper, transference from a reduced rational basis and a comparison with the other prime-vanishing criterion. A4–8 contain the interpolation and matching calculations, price selection, counterexamples for ranks and the final threshold calculation. The first 6,179 bytes preserve the original A1–3 entry with SHA-256 77ac7fb960cb2b9878478f4246b50eca468ec7516beb723ef7bf1bbd7ff7b344.
3. [First draft, as a reverse patch](notes/recover-first.patch). The first full text has SHA-256 b423eff9fc9ac84625dedfa4c884eecdba57ea1a38bc0813c971800a271bef0c. It used the same parameter ranges and conclusions. The present version supplies more of the graded calculation, interpolation, uniform choice of witnesses and treatment of the two cut ranks. Apply this patch only to recover the earlier text for comparison.
4. [Verification](verification.md). VA-S01–06 identify the source arguments and comparisons. VA-01–17 check the claims and interfaces. VA-F01–06 distinguish objections to possible shortcuts, the scope of the older corrections and the resolution used in this paper. The linked prior checks retain their original scope.
5. [Exact finite examples](checks.py) and [output](checks.txt). These are optional diagnostics. [The input table](sources.tsv) and [its generator](sources.py) identify local reading copies. The [manifest](SHA256SUMS) binds the files here.

## Source trees

| Table key | Version read | Role |
|---|---|---|
| P | [Peano proofs, public-v1.40.0](https://github.com/elliotglazer/peano-proofs/tree/public-v1.40.0) | Linked internal paper proofs and previous findings. |
| V | [OpenAI math, d8a83e95f2784780115951f4e26343f0de305676](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) | Preprint for the construction and comparison of quantifiers. |
| L | [Readable Alpöge, Anonymous and Claude project, 91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14) | Comparison of the integer prime criterion and the form of its application. |

The earlier article SHA-256 values in the last column of [sources.tsv](sources.tsv) are the source values recorded by the [Peano edition table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/verification/public/article-texts.tsv). The third column gives the actual reading-copy values. The [public edition description](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/verification/public/README.md) explains the reference changes. No historical review has been reattributed to a newer file.

The source comparison splits the TeX at ordinary section commands before the bibliography. For ABC and ABC4 it tests identity in §§2, 3, 7, 8, differences in §§4, 5, 6, 9, and the specific difference in the helper allowance in §6. It also tests the equality of §§4 and 21 of the early and corrected Schanuel texts. The role of those sections is recorded at VA-S03 and VA-F04.

## Replay

Use a directory containing these files, and set the three shell variables below to the roots of local reading copies of P, V and L. The example and source checks use only the Python standard library. The recorded runs used Python 3.9.6. Each comparison should be silent on success. The digest of the recovered first draft is given above.

```sh
LC_ALL=C shasum -a 256 -c SHA256SUMS
python3 -I -B checks.py | cmp - checks.txt
python3 -I -B sources.py "$PEANO" "$OPENAI" "$ALPOGE" | cmp - sources.tsv
patch -s -o arithmetic-first.tex arithmetic.tex notes/recover-first.patch
LC_ALL=C shasum -a 256 arithmetic-first.tex
```

The source comparison expects all three trees at the indicated versions. The finite examples need no external files. A failing negative example raises an exception. None of the computations is a hypothesis of the mathematical proof.

Temporary builds with Tectonic 0.17.0 used the article preamble and a local bibliography stub. The arithmetic section and the joint arithmetic and contact build had no undefined references or box warnings. The 18-page standalone test, including the stub, was checked for layout on page previews. The combined test ran to 33 pages. These temporary builds do not represent the printed release.

The interface checks used these sibling files at the following SHA-256 values. They identify the texts consulted even if subsequent assembly changes them.

| Sibling file | SHA-256 |
|---|---|
| [Contact](../contact/contact.tex) | d25ae37e1657c76cd1b0450a2a5e88b37c00a3a9804a3222ce87ef41f38e6250 |
| [Bridge](../bridge/bridge.tex) | 4dad32098909d67842581071eddc11747c5dffd28d06be37a29c4222873c2be0 |
| [Foundations](../editor/foundations.tex) | 6c9fb11a852da5b376152e7e091931e947ce1aa6d4e480fc4eab43ab7321b9aa |
| [Preamble](../editor/preamble.tex) | 1bd1b31caa3e5c877e34bfe97f23ccece670d95542b8c9c0e9d96a4362477cca |

## Continuing the argument

The particular application requires one helper at a time and a strictly cheaper first matrix at infinity. A more general obstruction with groups of helpers would need a common transport argument valid for those groups, including the simultaneous certificate at all their centres. It cannot be obtained by adding the probes and retaining an arbitrary centre. The current argument avoids that question by establishing the singleton hypothesis directly in the contact construction.
