# Research guide for the odd-zeta proposal

17 December 2026 UTC. This directory and the [companion arithmetic work](../bounds/RESEARCH.md) go together as `research/odd-zeta/proof/` and `research/odd-zeta/bounds/`. This is a research proposal, with no release tag. No change of repository visibility is part of this handoff. The [scope note](PROJECT.md) records the original target and trust boundary.

## Read the proposed proof

* [OZ5 PDF](oddzeta.pdf) and [standalone TeX](oddzeta.tex) give the proposed PA proof of one universal rational inequality, including the bound on the reciprocal of a nonzero integer polynomial in $\pi,\zeta(3),\ldots,\zeta(2k+1)$. Both the coefficient list and $k$ vary. The statement and convention for invalid inputs are in §1. The ordinary consequence and its elementary approximation errors are in §7.
* The dependencies are the identified intermediate arguments of [Primitive Recursive Schanuel in Peano arithmetic](../../../releases/v1.23.0/schanuel.tex) (PS R27) with the qualifications and supplemental derivation in Appendix A, and the direct calculations in OZ5. The [comparison source map](notes/sources.md) and [arithmetic source map](../bounds/notes/sources.md) separate actual inputs from prior ideas and study material. No result about motives, zeta zeros or a formal software library is assumed in the proof.
* [OZ-08–18 and OZ-F1–4](checks/ledger.md) check mathematical claims, objections, revisions, consumer rechecks and substantive standard facts. [OZ-U1–8](checks/uniformity.md) tests the use of nonstandard lengths, arithmetic coding and quantifier order. [OZB records](../bounds/checks/ledger.md) give parallel analysis, including interpolation, numerical costs and a second reading of the common comparison. The current author assessment does not leave a premise knowingly open in the proposed argument. This is a paper proof subject to further scrutiny. It depends on the correctness of the indicated arguments of PS. There is no machine-checked derivation or claim of independent refereeing.
* The exact OZ5 digests are `53ffa67103b5341fdd4283236723551f2eb6884b77a80d92a371863e3ae672a7` (TeX) and `aa30544ebcda5e7fd847f885b1920bfb2290e2849e8f00f619dbdffe21aa6c5d` (PDF). The [local manifest](SHA256SUMS) covers the retained files here apart from itself. The companion [arithmetic manifest](../bounds/SHA256SUMS) as received had SHA-256 `c5b779535dd258a75117ec55286d7069ef359100e4e4ca03d196d5b20c060b3b`.

## Original work and revisions

[Ordinary-loop notes](notes/loop-development.md) and [the two reductions](../bounds/notes/routes.md) record the approaches via two endpoints, tangential data, logarithms of triangular matrices, interpolation and a high-index rational line. The ordinary meridians at a single point simplify the cover argument. The manuscript uses integral moment rows on a subspace. The logarithm computations in the notes help derive these choices and do not authorize division modulo a dyadic power. Choosing the scale after reading the entire polynomial makes a separate induction on its arity unnecessary. The [triangular interpolation alternative](../bounds/notes/newton.md) checks the rectangular determinant estimate in §4.

The [early loop file](drafts/loops-o1.tex) and [first working modules](drafts/oz1/) precede the arithmetic shift correction. [OZ2](drafts/oz2/) is the first assembled draft. Repair OZ-F1 accounts for the physical Tate power before the final clearing of inverse twists. [OZ3](drafts/oz3/), [OZ4](drafts/oz4/) and [OZ5](drafts/oz5/) give subsequent arguments, with complete standalone TeX, assembly lists and changed modules. Unchanged modules can be recovered in earlier snapshots or in this directory. Arithmetic modules live in [the paired drafts](../bounds/drafts/). The first clamping passage is an edited adaptation of the mathematical patch identified under OZ-07 in [the source note](notes/sources.md). The current Appendix A includes the corresponding proof in PA with its local uses. The other notes, checks and modules here are original material for this project. No conversation transcript, software dependency tree or third-party source repository is included.

The most useful next scrutiny would test §5 against PS §§9–15. In particular the statement of PS Proposition 15.1 covers a narrower class. The proof here checks a new central subquotient after specialization and invokes the word-seed argument at the actual inputs. Try to invalidate the common band hypothesis, the simultaneous-component transport on higher roots or the use of a fixed list of measurements on all packets. For quantifier issues start with OZ-U5–7. For numerical issues use PS 17487–17727, 19734–19863 and §§18–20 alongside §6 of the proposal. A separately improved dependence on coefficient size is not part of OZ5 or its bound.

## Reproducible checks

Run the commands in this directory with the sibling `bounds/` present. They do not test the truth of a mathematical theorem. Versions used for the ordinary checks were Python 3.9.6 and Git 2.39.5. Optional PDF checks used Python 3.12.14 with pypdf 6.21.4. [verify_package.py](checks/verify_package.py) uses the standard library by default. It rejoins each draft, checks the SHA-256 values and byte equality, inspects reference names and tests links in the retained Markdown against the directory tree and [source manifest](checks/sources.tsv). It does not access URLs. Its PDF option checks named destinations and the exact six linked bibliography URLs. The [package output](checks/package.txt) includes that option.

```sh
shasum -a 256 -c SHA256SUMS
(cd ../bounds && shasum -a 256 -c SHA256SUMS)
python3 checks/verify_package.py
python3 checks/verify_package.py --pdf
python3 checks/check_moments.py | cmp - checks/moments.out
```

The [moment diagnostic](checks/check_moments.py) and [output](checks/moments.out) are exact finite examples with deliberate negative controls. Use ordinary Python without `-O`. OZ-18 explains the inputs and scope. The [companion diagnostic](../bounds/checks/finite.py) is separately documented in the arithmetic guide.

The [source checker](checks/verify_sources.py) reads Git objects offline from local copies containing the pinned commits. It computes their object names and SHA-256 values and checks them against the [54-entry TSV](checks/sources.tsv), digest `7a24677a428c9785aa8c6c234a3f6778b678f0918368b8d073c419fae6db463b`. Each row identifies role, repository, commit and path. A tree digest refers to the raw tree object, not to a zip file or a concatenation of local contents. Its Git object ID pins subordinate trees by entry. For a GitHub URL concatenate `https://github.com/`, repository, type, commit and path separated by slashes, stripping the trailing slash for a tree and omitting `./` at its root. The `argument` group is the linked proof. The remaining objects record PS checks, source context, prior derivations and search scope. Access to the private source trees may depend on the reader's credentials. The current derivations do not depend on the reader obtaining the private precursor patch.

Set the following shell variables to existing local Git roots. `PS_ROOT` contains Peano tag v1.23.0. `PE_RESEARCH_ROOT` contains the research commits `9646e970` and `07b8c632`, and can be the same Git root. `MATH_ROOT` contains OpenAI revision `d8a83e95`, `ASTRA_ROOT` contains Astra `f85acaa6`, and `LEVENT_ROOT` contains the AndrewVSutherland snapshot `91ea0fd9`. Full revision IDs are in the TSV. Use just `--ps` for the linked proof and its verification folder, or all five for the [recorded full check](checks/sources.out). The program does not fetch missing data. Its `--emit` option prints the inspected rows in manifest format.

```sh
python3 checks/verify_sources.py --ps "$PS_ROOT" --research "$PE_RESEARCH_ROOT" \
    --math "$MATH_ROOT" --astra "$ASTRA_ROOT" --levent "$LEVENT_ROOT"
```

The public-facing manuscript is one standalone LaTeX source. [assemble.py](assemble.py) is only needed to generate it anew from the component files. In a working copy this command rewrites `oddzeta.tex` with the exact assembly shown in [the latest assembly list](drafts/oz5/assembly.txt). An already prepared Tectonic bundle is needed for cached mode. The source date is fixed for reproducibility, not a wall-clock compilation claim. With Tectonic 0.17.0, the available cached resources and this timestamp, a fresh second build reproduced the PDF and all four intermediate files exactly. Other resource versions may change the PDF bytes. [Log](qa/tectonic.txt), [references](qa/oddzeta-aux.txt), [bookmarks](qa/oddzeta-out.txt) and [table of contents](qa/oddzeta-toc.txt) are the corresponding original text files with extensions changed for readability.

```sh
python3 assemble.py | cmp - drafts/oz5/assembly.txt
SOURCE_DATE_EPOCH=1797490800 tectonic -C --keep-logs --keep-intermediates oddzeta.tex
```

