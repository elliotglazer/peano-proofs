# T02. Elimination of the odd field image

**Result.** [Theorem t02:elimination](05-orbit.tex) proves the following local implication in $I\Sigma_1$. Let $G$ be nonabelian simple with an involution $t$ whose full centralizer is marked as in [VI, Proposition 1.3, equation (1.1)](../../Abelian/01-reduction.tex). For $q>5$, $q\equiv3,5\bmod8$, the shape
$$
 C_G(t)=\langle t\rangle\times(\mathrm{PSL}_2(q)\rtimes\Gamma)
$$
with $\Gamma$ an odd group of field automorphisms forces $q=3^f$ for odd $f\ge3$ and $\Gamma=1$. The proof includes $(q,|\Gamma|)=(27,3)$. It uses the local reduction, ordinary characters, and the proved smaller-section results listed in [CHECKS.md](CHECKS.md). The local exclusion has no remaining case or extra classification hypothesis.

The conclusion is on the given table and keeps the marked inner factor. [T01](../T01/) can now supply the trivial-field order, action and law on that same table. [T03](../T03/) and [T04](../T04/) handle the further identification and the actual catalogue witness at tag $2$, index $(14,0,3,f)$. An isomorphism of the original group with that model still requires their work.

## Order for inclusion after VI.16

| Order | File | Use |
|---|---|---|
| 1 | [T01 rotation](../T01/01-rotation.tex), [T01 characteristic](../T01/02-characteristic.tex) | All field orders. Gives the actual common torus, descent, characteristic, reality and moving degrees outside the exception. |
| 2 | [01-torus.tex](01-torus.tex) | Theorem t02:split gives the full normalizer, centralizers and Hall property for the split torus, including $g=1$. |
| 3 | [T01 order](../T01/03-order.tex), [T01 action](../T01/04-action.tex), [T01 law](../T01/05-law.tex) | Each assumes $g=1$. The following descent uses only the first two, and only on a strictly smaller eligible simple group. |
| 4 | [02-subfield.tex](02-subfield.tex) | Lemmas t02:composite, t02:small and t02:semilinear separate the full fixed group from its simple section and prove fixed-point counts and conjugacy, including noncoprime action. |
| 5 | [03-normalizers.tex](03-normalizers.tex) | Lemmas t02:inject through t02:larger give the normalizers and size bounds. Proposition t02:sylow proves the Sylow property before any assumption that $3\nmid g$ or $U>M$. |
| 6 | [04-fusion.tex](04-fusion.tex) | Lemma t02:nothree excludes $3\mid g$ by transfer, including the exceptional pair. Lemma t02:centralizers and Proposition t02:action then give the doubly transitive coset action. |
| 7 | [05-orbit.tex](05-orbit.tex) | Proposition t02:matrix excludes the remaining cyclic quotient by a matrix on ordered pairs. Theorem t02:elimination returns the conclusion to the initial table. |

## The two descent safeguards

At a subgroup $B$ of prime order $b$ in the field group let $D=C_G(B)$, $q_0=3^{f/b}$. At $q_0>3$ the smaller simple group $K\triangleleft D/B$ has field image $K\cap(\Gamma/B)$, trivial by minimality. The full index $[D/B:K]=g/b$ remains in the estimates. At $q_0=3$, the order of the subfield projective group is twelve, and the proof instead works in $D/B$ by its Sylow eights. At $(27,3)$ one obtains $|D|_3=81$ and $|D/B|_3=27$. The latter Sylow groups contain elements of order nine, so cannot be elementary abelian of order 27. This is the obstruction used in transfer.

The order-three field subgroup is removed before using the moving-degree lower bound. At the exceptional pair the two order-three actions on the common torus have the same image. Applying that bound there would be unjustified.

## Records

* [PROJECT.md](PROJECT.md) states the assignment, markings and scope.
* [Review-05-07.md](Review-05-07.md) checks the earlier lifting and rotation arguments and records a separate replay of [planes.py](planes.py).
* [CHECKS.md](CHECKS.md) gives the manuscript inputs, arithmetic bounds, replay commands, exact outputs, negative tests and build record.
* [Review-T01.md](Review-T01.md) checks the common torus, signed column and smaller-table inputs, including the revised VI.11.1 transfer. [T01's independent review of T02](../T01/Review-T02.md) covers the five proof chapters. [T03's review](../T03/Review-T02.md) gives a further check of fusion and the orbital matrix.
* [check.py](check.py) gives finite examples for the subfield, semilinear and matrix calculations. [review.py](review.py) independently enumerates the signed arrays used at five in VI.14.1. [SHA256SUMS](SHA256SUMS) identifies the reviewed files.
