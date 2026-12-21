# Five-colouring finite point sets with few unit distances

## Scope

For every finite set \(P\) of distinct points of the Euclidean plane, let
\(G(P)\) join all pairs exactly one unit apart. The target is a universal
lower bound on \(|P|\) when \(\chi(G(P))\ge6\). The current manuscript
proves that \(|P|\ge84\) and \(|E(G(P))|\ge451\). The vertex bound then
holds for any unit-distance subgraph on those points. The pair count is
for the full geometric graph. No coordinate field, measurability of the
colour classes of a proposed plane colouring, or existence of a six-chromatic
witness is assumed.

The main mathematical deliverable is a research article in
[TeX](../../../releases/v1.44.0/lower.tex) and [PDF](../../../releases/v1.44.0/lower.pdf). Its finite verification
uses [mixed.py](mixed.py), importing [verify.py](verify.py), and
[triples84.py](triples84.py) for a distance inequality involving a unit
edge and any third point. The regression tests use
[mixed_controls.py](mixed_controls.py), [check_controls.py](check_controls.py)
and [table_controls.py](table_controls.py). The programs use ordinary
unbounded integers and exact rational numbers, with no installation or data
download beyond Python 3.11 or later. The analytical input about crossing
numbers is a published theorem. The paper proves the remaining substantive
mathematical inputs directly. This is an ordinary mathematical argument
with a finite computation. No proof in a formal axiomatic system is claimed.

## Verification and status

[INVENTORY.md](INVENTORY.md) contains the claim ledger and source
applications. [NOTES.md](NOTES.md) records the research and findings.
[CHECKS.md](CHECKS.md) gives commands, snapshots and verification results.
The unchanged H82 computation is recorded in [output.txt](output.txt).
The H84 calculation is recorded at C12–C15 in the checks ledger, and
[SHA256SUMS](SHA256SUMS) covers the handoff files. The earlier H79
calculation remains reproducible by running `verify.py` separately.
Historical entries for H83 refer to the separate H83 snapshot. The
current proof includes every ingredient needed for the 84-vertex
bound without using the previous two-frequency certificate.
The working standard is Protocol A, framework edition 2 of 13 November
2026, SHA-256
`9c68dc7758b5198ba5c7188414329f63f7f7a1c41e1cee9c9a6bda36f482dc7f`.

## Release record

H84, 21 December 2026. The work is intended for the public
*Peano Proofs* collection. Review status is **Protocol_A tracked
author verification**. The author checked the complete assembled
argument and its finite computations. Separate replays of the two
main computations are recorded in the checks ledger. There is no
claim of independent peer review, formal verification or priority.
The published version and tag are assigned by the collection
maintainer. Historical entries refer to the named versions of this
work and supply no premise to the H84 proof.

## Publication copy

The table checker reads an identical local copy of the article source. The original H84 manuscript is published unchanged as [lower.tex](../../../releases/v1.44.0/lower.tex). This project page and the checksum file use the release paths. The earlier checksum file is preserved as [the staging manifest](staging.sha256).
