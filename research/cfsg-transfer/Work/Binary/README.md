# Recognition from a binary 2-local

[Binary.tex](Binary.tex) is a single article. It proves the recognition theorem of §1, for a finite nonabelian simple group of characteristic two type with maximum odd local rank at least four. A maximal 2-local must realize the maximum local 3-rank and have 2-core of symplectic type. The conclusion is the literal indexed answer on the original table. The eight implication rows do not assert realizability of every rank. No hypothesis on the classification of smaller sections occurs.

[The reading index](SOURCES.md) records TeX lines, section labels, source paths, and file hashes. [The original work](../T27/README.md) has its own [manifest](../T27/ProofHashes.txt), [computation ledger](../T27/Replay.md), and underlying mathematical notes. Leave those unchanged. The earlier internal baseline is `a353e318d13a88a08780c78c7e65853d8389bec6`. This is a derived TeX presentation with additional arguments and new cross-references. The article has no external TeX input files.

## Application and findings ledger

The entries below refer to the sections of this version, as located by [the reading index](SOURCES.md). The original T27 proof ledger supplies the corresponding mathematical working arguments. The additional source locations below are relative to the project analysis directory.

| ID | Available input and use | Application check |
|---|---|---|
| A01 | §§1–3 and appendix A use OddOrder/02-solvable.tex lines 17–230 and OddOrder/03-characters.tex lines 22–589, 721–1241, 1295–1310. | The elementary group, Sylow, transfer, finite-field and ordinary character arguments have been included in the article. The coefficient field for the characters need only contain their traces and central scalars. Finite linear algebra uses pivoting and kernels on the specified vector spaces. Arithmetic operations, bounded closures and inductions use §2. |
| A02 | Appendices B and C use Embedding/01-reduction.tex lines 55–443 and RankTwo/01-isolation.tex lines 4–14, 31–42, 46–422, 498–508, 519–531, 693–885, 903–945, 952–966. | The isolation implication and movement corollary supply the conjugates needed in §§5–12, 23–29 and 43–52. Their group and character inputs are proved in §3 and appendix A. The corollary is applied to the indicated table or section with its own odd core. No nilpotence-length assertion is used. |
| A03 | §§4–13 and T27/Conway.md §§1,6. | The marked local realizes the rank at three. A possibly different local supplies the odd rank four. The generator bound and the alternating commutator quotient exclude the seven case at width four before imposing the four quaternion rotations. Sections 5–6 exclude the larger cyclic centers. |
| A04 | §§14–22 and T27/Conway.md §§2–5. | The two incidence stabilizers are identified on the distinguished intersection. Matrix lower bounds use successive fixing subgroups. The coset computations give upper bounds with and without the long relation. The final signed conversions are in §22 following the geometric comparison in §21. The five negative initial letters use literal squares and cancellation moves. The full transition list is specified by finite recursion. It has not been serialized. |
| A05 | §§23–25 and T27/Weak.md §§1–4. | Use weak closure only here. The two lifts and the additive coordinate give the Hermitian action. The fixed carrier uses determinant one and the actual diagram operation of §2. The rank is width plus one, including width five. |
| A06 | §§26–37 and T27/OppositePairs.md §§1–5, SharedSelection.md §§1–2. | Opposite tangent spaces are disjoint before any dimension equality is assumed. The difference-rank bound supplies the maximal singular spaces. The shared-element argument uses the actual lifted commutators. |
| A07 | §§38–42 and T27/SharedSelection.md §3, Orthogonal.md §§1–4. | The full-rank intersection dimension two removes the width-six alternative. In comparing the integral exterior representation, the Clifford span and the even and odd grading are both preserved. The latter distinguishes the even orthogonal group. The graph operation interchanges the final insertion and deletion in the twisted row. |
| A08 | §§43–52 and T27/SharedSelection.md §4. | For proper rank the symplectic, grid and small alternatives are excluded using their own fixed spaces and counts. The local rank hypothesis used at width six is derived for that case. The resulting seven tuples retain the second form and its sign. |
| A09 | §§53–65 and T27/ExceptionalPoints.md §§1–4, Charts.md §§1–4. | The residual parameters give two determinants, one Pfaffian and the 27-position cubic. In §62 the character bound and incidence divisor leave one solution for each chart. The Hermitian bound requires the separate minus-type argument. Section 64 uses HighRank/large/HalfSpin.md §§4–5. |
| A10 | §§66–70 and T27/Fusion.md §§1–6, Lifts.md §§1–5. | The exterior-cube correlation case, both spin parities and the binary 56-position Weyl calculation are included. In §67 only the independent triangular argument of §71 is needed. The two ambient cores are compared using both signs, with central bits recovered on two hyperplanes and then on all class vectors. |
| A11 | §§2, 71–73 and T27/ExceptionalClosure.md §§1–5. Further readings are HighRank/outer/RootMatrices.md §§1–5, IntegralSaturation.md §§1–4, FixedCells.md §§1–2 restricted to ordinary rows. | The degree-bounded coefficient test and integral lattice argument in §2 recover the word identities before reduction. The minors in §71 are integral identities. Conversely the extensions give words, and uniqueness in fixed cells returns the prescribed fields. The quadratic jump through the zero weights of the 248-row survives. The two parabolic maps in §72 give one joint graph and central kernel. The derived group modulo its center gives the actual list of labels. |
| A12 | The numerical data in the three bibliographical entries of the article. | The release cfsg-v2.0.0 lines 446–590, 1993–2002, 2168–2216 and 4114–4273 specifies the target, letters and ideal. The Tau Ceti revision and AxiomMath revision and locations in the bibliography identify the words and matrix inputs. Only these finite data are taken from the upstream formalizations. The mathematical proof uses no assumption about their soundness. |

## Reproduction and scope

Run `tectonic --only-cached --untrusted Binary.tex` from a scratch directory containing a copy of the source. Tectonic 0.17.0+20260731 produced a black 248-page PDF. The local font configuration emitted a nonfatal diagnostic about a missing default configuration. The retained-log check had no unresolved reference, missing character or box warning. Representative rendered pages including the opening table, numerical calculation and appendix were inspected.

Run the commands of [C1–C7](../T27/Replay.md) from the directory containing PLAN-30.md. The Node.js v24.24.0 and Python 3.12.16 replays on 2026-12-19 passed, with the archived outputs and negative controls. These include the order 4157776806543360000, the factor of two with the long word removed as an upper bound, 960 signed transitions in the small subgroup, the four exact chart counts, the quadratic-step control and both half-spin parity tests. The finite arguments for variable dimensions remain necessary.

For the derived data run `python -B -X utf8 Work/Binary/check_article.py` there. The additional check parses the words and matrices in the TeX, independently evaluates the register operations using row reduction on binary matrices, verifies the signed ordering against the catalogue, and exercises defective inputs. The observed output was

~~~text
Archived T27 file checks passed
Article SHA-256 with LF 94cdd47ec431b2f13ea3e249a3f2f641c1bb04d41ba98bc760439f341663b910
Distinct labels 409 all section and theorem targets present
2 seeds, 275 register operations, 10 auxiliary and 8 final matrices matched
45 signed words, 611 letters, 5 inverses, both recovery words verified
Rejected power 38, (ac)^3, changed auxiliary word and changed initial sign
~~~

This is a author check and handoff. No independent review of the complete TeX, formal derivation or release is claimed. There is no known outstanding mathematical mismatch in this article for its stated hypotheses. Matching a source caller remains a separate transfer question.

## Corrected article used in `cfsg-transfer-v1.0.0`

The two factors in the denominator in [§4.5](Binary.tex#L882-L896) had coalesced during conversion to TeX. For the argument in the classification paper use
$$
 L=U'\big/([U',U]\,(U')^2).
$$
This is the space of coinvariants of $U'/\Phi(U')$. A nonzero fixed functional on the latter vector space factors through $L$. The commutator pairing is now alternating on $U/\Phi(U)$ with values in $L$, since commutators in the quotient are central and have exponent dividing two. See [the application and counterexample to the printed denominator](../Transfer/T27/Edition.md#L145-L170).

After the repair I repeated `python -B -X utf8 Work/Binary/check_article.py` with CPython 3.12.16 from the directory of `PLAN-30.md`. The output above agrees line for line apart from the new article digest. The register and relation checks and all four rejection tests passed. The same Tectonic build produced a [248-page PDF](../Papers/binary.pdf) with no unresolved references, missing characters, overfull boxes or empty pages. The [updated file bindings](SOURCES.md#correction-for-the-classification-transfer-19-december-2026) include the new PDF. The earlier printed hashes belong to the earlier calculation. This update concerns the amended quotient and the resulting application. It does not give new status to other independent large-rank proofs.
