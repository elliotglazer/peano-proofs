# Research handoff for the empty faithful-local reduction

19 December 2026 · [Statement and index](README.md) · [Verification and corrections](REVIEW.md) · [Complete paper](empty.tex)

This directory covers the current working manuscript only. It is intended for later inclusion with the arithmetic project. It does not amend an earlier tag. The source notes below are the available mathematical working files. The paper is an edited integration, including the concurrent four arguments in §§9–12. The notes and the paper belong together in any later project archive.

## Development of the proof

1. The original [problem](../T17/PROJECT.md) assumes there is no faithful local witness. The useful weaker assumption turned out to be solvability of the induced groups on the spans of the conjugates of $\Omega_1 Z(T)$. This separates the implication from the empty test from the subsequent local comparisons. One must not conclude all the local groups are solvable merely from these images. The distinction in [Checks](../T17/Checks.md) §1 is essential for extending the theorem to the complementary situation in [Normalizer](../T20/Normalizer.md) §6.
2. [Greatest](../T17/Greatest.md) compares the Sylow normalizers and distinguishes one maximal local. A transvection on its module produces one of the two small actions. Assuming a transvection on an arbitrary smaller invariant space would suffice could lose rank on passage to the whole space. The proof avoids that step. To handle several maximal locals containing the centralizer, [Pair](../T17/Pair.md) gives a direct comparison of two coordinates without an element interchanging them. [Multiple](../T17/Multiple.md) uses this and a transfer calculation, leading back to Greatest with a unique maximal local above the centralizer.
3. [Passive](../T17/Passive.md) chooses a smallest local over the Sylow group outside the distinguished local. [Displacement](../T17/Displacement.md) and [Primitive](../T17/Primitive.md) give different estimates on the two sides. The naive doubled bound fails for the regular action of a four-group. The proof retains that action as (D3), including the loss of one in the general estimate. On the primitive side a preliminary reduction to the linear module cases requires a small fixed codimension. Consequently it cannot be used as it stands when the initial module lies outside the new core.
4. The original [odd dihedral pair](../T20/Escape.md) and [section sieve](../T20/Sieve.md) resolve noncontainment away from (D3) by comparing two conjugate intersections. The sieve uses its own odd-product estimate on a moving factor of the Frattini quotient. The [regular exception](../T20/Regular.md) is removed by a three-space normalizer whose action contradicts the starting solvability. This proves containment.
5. The first proof in [Orbit](../T17/Orbit.md) §1 uses the empty test to obtain the central-module restriction of Passive (P3). Under the weaker assumption (S) the [one-factor proof](../T20/One.md) gives the needed conclusion directly. Both arguments are preserved. The paper takes the latter route. The rest of Orbit forces equalities on two moving factors, and [Operators](../T17/Operators.md) removes extra trivial factors without assuming an invariant complement. [Pairing](../T17/Pairing.md) uses the evaluation map to obtain two copies per coordinate. A larger natural field would give coincident displacement images where independence is required.
6. [Tensors](../T17/Tensors.md) obtains the commutator pairing of two planes. Its pair of rulings and the parity of the orbit exclude noncommuting translates. [Transport](../T17/Transport.md) then requires two successive comparisons. A literal reuse of the binary transport would assume a kernel of index two. Here the index can be four, and the replacement group in (2) is needed to locate the displacements in (13). The resulting normalizer contradicts the choice of the distinguished local.

## Materials and continuation

For the exact statements and line ranges, see the [claim index](README.md). The [verification record](REVIEW.md) identifies the two uses of the indexed sieve, the orientation of the witness maps, source corrections and replay commands. The TeX file contains the opening definitions and preliminary reductions, edited proofs drawn from the original notes and the closing arithmetic argument. The following list gives the working files at the time of the third manuscript check. These are the substantive notes themselves. The reading of Normalizer §6 is contextual and its later additions are unnecessary for the proof. The earlier digest in Checks is retained. Where a working note is subsequently changed, this list identifies which state was used. SHA-256 is taken on the working file bytes.

| Original working file | SHA-256 |
| --- | --- |
| [T17/README.md](../T17/README.md) | 888b468581d654d5e2073e652af55e11da788228cc415b66386bd560bd35f803 |
| [T17/Checks.md](../T17/Checks.md) | a800ffef5128a5ee5ce7fb4f7c61b34f406be0b13b30f621c72154bd92d26985 |
| [T17/Greatest.md](../T17/Greatest.md) | 94c3158ec34748f987fabe52bb450ae03ae966b6b4fc52e567470fe92bcf62d3 |
| [T17/Pair.md](../T17/Pair.md) | fc4d0a6f1f1c1b2dde701fbb1b4748559271012e35d15e15427b0867d8697a69 |
| [T17/Multiple.md](../T17/Multiple.md) | 50e7a790267bfbb107c5db514391914bdbbd46f9dd06593fa8ff266d801819c6 |
| [T17/Passive.md](../T17/Passive.md) | 1e2feacc4a33810556cd496999cb53efcde93e36442b0d17d2a8c80b83400f60 |
| [T17/Displacement.md](../T17/Displacement.md) | e61acba892a57a1467fc8165043f31063a5e1c313deb67b39a5b0cc1fbd2d7c9 |
| [T17/Primitive.md](../T17/Primitive.md) | b9cfc0a385d83b85590deffdbdfade275c66d928c36b9c4b7e8d7ce9cf823aed |
| [T20/Escape.md](../T20/Escape.md) | 68ac60fe1164c5144c45c699de612107a12e62420ddee6a74515e4a531df4745 |
| [T20/Sieve.md](../T20/Sieve.md) | fc350107da12d2d7219838d22fc7f08a6979a4c401b0626874b0a27abaa19763 |
| [T20/Regular.md](../T20/Regular.md) | 4866c954eec971559e06440828570d1f3a1d821b8f264c05a707cc786a5692df |
| [T20/One.md](../T20/One.md) | 9101eb8aa6ed26e95ed1330f7a81ad874a83d82e7ce1a3adbe1f2a67bb957ee8 |
| [T17/Orbit.md](../T17/Orbit.md) | 8b6de58b75d32f550456b8cd55b2a4c9e727ec8b764b6414ea65885ab0334e9c |
| [T17/Operators.md](../T17/Operators.md) | 31f088afaef9cbfa77907b6086659d433b17cbcde94e79d21e2c2ebcc34454f3 |
| [T17/Pairing.md](../T17/Pairing.md) | c4dbf7d325be4b2eb3a14a7eb8463d1b2dc6bcf8c4bc0c403575dbb96a7823dd |
| [T17/Tensors.md](../T17/Tensors.md) | 35c2d3496f5db07591a16d6b6f8733ce6df87208fc1214bb294db18bec00f715 |
| [T17/Transport.md](../T17/Transport.md) | 9e50d582b14711f49a283c7e35c82d93a9d6e61335464a4842fe5e7453d3dfed |
| [T17/PROJECT.md](../T17/PROJECT.md) | 5cfea66a77b84b664e385e81bee87a53724f5c1647ed1f558e5f7f117d85cc0b |
| [T20/Normalizer.md](../T20/Normalizer.md) | 9857a5a2ad93287fb0cd802786e9afbf1d52a300a257828be39339ef4ebe71b6 |

The scope covers the present work and the listed source notes. No missing mathematical working file used in this paper is known. Intermediate typesetting versions are recorded by digest in the verification record, without separate manuscript copies here. No text is presented as a reconstruction of a lost file.

The next mathematical question is recognition or exclusion at each of the [four](../T19/PROJECT.md) and [sixteen](../T18/PROJECT.md) actions. Any inference requiring the empty faithful-local test beyond (S) must be justified on its own domain. For use with the separate [generation proof](../Generation/Escape.md) the two locals cover the whole family by maximality, so their join is $G$ on the generation theorem's hypotheses. The pinned preliminary results and the earlier indexed presentation calculations remain explicit inputs. Retain their verification records on assembly and recheck links and final bytes at the chosen revision.
