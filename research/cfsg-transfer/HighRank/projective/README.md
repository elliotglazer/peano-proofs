# A projective component and an elementary abelian eight

**Theorem.** Let \(G\) be a finite nonabelian simple group, \(t\) an involution, \(H=C_G(t)\), and
\[
         L\triangleleft H,\qquad L\simeq{\rm PSL}_2(q),
       \qquad q=p^f\ge5,\quad q\equiv3,5\bmod8 .
\]
Suppose \(|C_H(L)|_2=2\) and the image of \(H\) in \({\rm Out}(L)\) has odd order. Then \(H=\langle t\rangle\times L\). Exactly one of the following outcomes holds.

| Parameter | Order of \(G\) | Output for [the v2 specification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L582) |
| --- | --- | --- |
| \(q=5\) | \(175560\) | The first Janko group, tag 3 at zero-based index 5 |
| \(q=3^f,\ f\ge3\) odd | \(q^3(q-1)(q^3+1)\) | The small Ree group, Lie tag 2 at \((14,0,3,f)\) |

Both outcomes give the required lists for an identity-zero input. On arbitrary tables first transport the operation along the transposition of zero and the identity. The order-two factor here is required in the actual centralizer. We do allow an unbounded odd subgroup of \(C_H(L)\) on entry. The group \(L\) itself is required as an actual normal subgroup. For example, for a standard simple component with centralizer of two-part two, choose an involution of its centralizer. The unique attachment from [Four §1](../standard/Four.md) gives the normality used here, independently of the higher-rank hypothesis of its Theorem F. In that application the odd outer action must still be checked. The assertion does not by itself lift a projective component through a possibly noncentral odd kernel.

## Proof and order of use

1. [01](01-eight.md) takes the local eight up a chain of Sylow normalizers. It gives an elementary abelian Sylow two-subgroup, one involution class, trivial odd core in \(H\), and a cyclic field factor of order \(g\mid f\). The field labels agree on intersections, and \(g\mid r=[G:H]\). At \(q=5\) we already have \(g=1\), and [20](20-five.md) concludes by comparing a verified matrix image with the exact presentation. This uses the ordinary fixed-case uniqueness in [Enguehard, pp. 50–51](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=2), transferred at the fixed centralizer size 120.
2. [02](02-columns.md) and [04](04-seven.md) give the eight signed principal positions by ordinary projections and a discriminant. [03](03-short.md) gives the commuting-line test at a prime of the odd torus of order \(n=(q+\epsilon)/2\), where \(\epsilon=\pm1,\ q\equiv\epsilon\bmod4\). [05](05-moving.md) gives four common irreducible degrees \(gr(q+\epsilon)/q^2\) if the three-cycle on the other odd torus acts outside the field image.
3. [06](06-subfield.md) passes to a strictly smaller simple section at a field prime with subfield of order at least five. [07](07-rotation.md) controls the three-cycle. [08](08-characteristic.md) gives characteristic three for \(q>5,\ g=1\), using six translation groups. [09](09-descent.md) extends this to arbitrary \(g\), using the order at five in one smaller section. It supplies the hypothesis of 05 outside \((q,g)=(27,3)\).
4. At \(g=1\), [10](10-hall.md) and [11](11-order.md) give the Hall properties, the order and the principal degrees. [R1–R3](ree/README.md) then give the permutation action and the multiplication in a Sylow three-subgroup up to a field power. **These results are available at trivial field group before the next step.**
5. [12](12-free.md) and [13](13-all-short.md) give \((n,gr)=1\) and determine the normalizer of every nonidentity subgroup of the torus of order \(n=(q-1)/2\), even in the presence of fields. Suppose \(g>1\) and minimize the counterexample among marked simple sections. [16](16-fixed.md) uses R1–R3 on strictly smaller groups with trivial field quotient, and treats the subfield of order three separately. [17](17-normalizer.md) bounds the normalizer of the translation centralizer using the dimensions of fixed spaces, also treating \(q=27\) directly. [18](18-fusion.md) gives \(3\nmid g\) by transfer and recovers a doubly transitive action. [19](19-rank-two.md) excludes the last nonprincipal field label by two traces of a monomial-module endomorphism. Hence \(g=1\).
6. Use Step 4 at the actual input. [R4–R6](ree/README.md) give uniqueness by determining the field power and the point permutation. [R7](ree/07-model.md) independently constructs the specified half-\(G_2\) fixed group, proves simplicity and identifies the involution centralizer. It satisfies the same input as Step 4, so R6 compares the two faithful actions. Section 5 of R7 converts that comparison into the Lie index and table witness. This proves the theorem.

[14](14-sections.md) and [15](15-fourier.md) give a separate character argument proving \(g=1\) or \(g=f\). They are unnecessary for the proof above. The full-field obstruction in 15 §4 explains why the proof in 16–19 uses the fixed groups and point action.

## Scope of verification

These are mathematical arguments for transfer to \(I\Sigma_1\). The [audit](21-review.md) records the hypotheses, fixed computations, corrections and inputs from other papers in this workspace. R1–R6 and the finite exponent witnesses are the [companion contribution](ree/README.md). The proof here does not rely on a general classification of abelian Sylow two-subgroups or an unbounded external recognition theorem for groups of Ree type. The precise fixed theorem used at five is separated in 09 and 20. The general components, their attachment to involutions and the cases with different two-parts or outer action remain separate questions.

## Adjacent local cases

Keep \(q\) odd, \(q\ge5\), \(L\triangleleft H=C_G(t)\) simple of type \({\rm PSL}_2(q)\), and \(|C_H(L)|_2=2\). Two extensions of the preceding result are recorded separately.

* For \(q\equiv\pm1\bmod8\) and odd outer action, [22](22-dihedral.md) proves impossibility.
* For \(q\equiv3,5\bmod8\) and even outer action, [23](23-even.md) and [24](24-sylow.md) give exactly two involution classes and Sylow group of order 64. [25](25-central.md) obtains the central involution centralizer modulo its odd core. [26](26-balance.md) removes the odd cores, giving \(q=5\) and the two full centralizers of orders 192 and 240. [27](27-twelve.md) matches the extension of order 192 and uses fixed-size recognition to give \(M_{12}\), order 95040 and tag 3 at index 1.

The [second audit](28-review.md) describes the precise quotient hypotheses also covered. These arguments leave the even outer action at the larger dihedral parameters for separate treatment.

For \(q\equiv\pm1\bmod8\) with **even determinant image and odd field projection**, [29](29-diagonal.md) excludes the nonsplit extension and computes the first larger normalizer in the split extension. [30](30-four.md) excludes that case by comparing an inner four and a normal four in a Sylow subgroup. These notes again work with the specified quotient over an odd core. The field projection of even order is a different case.

[31](31-transfer.md) gives a shorter proof wherever the local Sylow subgroup is the direct product of \(\langle t\rangle\) and a dihedral group of order at least sixteen. It retains full centralization in the transfer count and bypasses 30. The distinction between a dihedral group of order eight and one of order at least sixteen is necessary.

[32](32-field.md) treats even field projection for \(q\) odd. In the quotient situation of that note, an involution of the centralizer must induce the pure involutory field change. This leaves the extensions admitting such a lift.

## Direct alternatives at the two fixed sporadic rows

For \(q=5\) with odd outer image, [JankoOrder](../balance/JankoOrder.md) and [JankoModule](../balance/JankoModule.md) give direct alternatives to the fixed published identifications in 09 and 20. See the [independent audit](../balance/JankoReview-by-b8.md).

For \(q=5\) with even outer image in the split case, use [Twelve](../balance/Twelve.md) after 23–26 and 27 §1. This yields the same order and signed presentation certificate by comparing two degree-eleven representations. The [audit](TwelveReview.md) records the local inputs and an independent replay. Both these alternatives retain the comparison of the fixed images with the literal rows.

## Even field projection and the selection argument

For the hypothesis [32 (1)](32-field.md), write $q=r^2$ and $m=(q-1)_2/2$. [33](33-fours.md) gives the three fusion patterns. At $m=4$, [PureFour](../balance/PureFour.md) excludes the pure-field case and [HS](../balance/HS.md) gives $q=9$ and the literal row nine in the full determinant case. The calculations include [42](42-four.md) §§2–4 and the repaired [mixed action](../balance/PureMixed.md).

For $m\ge8$, [34](34-descent.md) through [37](37-split-pair.md) address the first two patterns. [38](38-eight-labels.md) separates the actions on eight labels, [39](39-support.md) gives the supporting components, [40](40-seven.md) and [41](41-split.md) handle two residual configurations. For the nonsplit pair, [ThreeTori](../outer/ThreeTori.md) gives the common action used by [43](43-parity.md) and [44](44-determinant.md).

The single-component reduction uses the maximum of the simple quotient orders and the proper simple section hypothesis. [45](45-orders.md) replaces the stronger numerical test of [35 §2](35-sections.md). At this stage its exclusion is conditional at indices $13,14,18,19,20,21,24,25$ on the weaker order data of 45 §2. See [the audit](46-review.md) for precise scope and corrected steps. The selection hypothesis is confined to the single-component argument.

[47](47-lines.md) now removes four more numerical assumptions. The remaining rows for this route are $19,20,24,25$ only. The direct calculations in 45 and 47 are reproducible by [projective_orders.py](projective_orders.py) and [line_orbits.py](line_orbits.py).


