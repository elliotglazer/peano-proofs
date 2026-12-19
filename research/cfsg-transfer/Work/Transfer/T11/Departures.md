# Four corrections in the quaternion argument

References are to [CFSG at a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ClassicalInvolution/Q3).
Names below omit the prefix `CFSG/ClassicalInvolution/Q3/` and suffix
`.lean`. Write $O$ for the odd core. The common application is
`CFSG/LocalAnalysis/ComponentClassification/QuaternionComponentWired40`
109–158, 233–250, the tight step at three used by [T11 §3](../T11.md)
and [T12 §§5–6](../T12.md). At order $n$ keep both strict prefixes,
including the marked families. At the last order specialize as in
[T12 §10](../T12.md).

## Case 18

In (26.7) and (28.2)–(28.3), put $K$ equal to the tight core and $t$
its involution. For the connected family the link group is the image of

$$
 L_t=\langle D(C_J(t)):J\in\Omega(K)\rangle,\qquad
 D(B)=\langle x\in B:|x|\text{ is a power of two}\rangle.
$$

Here $L_t\le Y_t\le C_G(t)<G$, where $Y_t$ allows the full eligible
family at $t$. The last inequality uses $t\ne1$ and $Z(G)=1$.
The image in $Y_t/O(Y_t)$ is isomorphic to $L_t/O(L_t)$, since the kernel is odd
and the image has trivial odd core by normality. See `TL3LeafCore`
17–18, `TL4Conn278Lay` 21–31, `TL4Conn278Pair` 114–137,
`TL4Conn278Sec` 21–28, 79–91, `TL4OddMu4Y` 47–61, 178–206
and `TL4OddMu9L` 90–106, 393–406.

Retain the map on the original neighbours. Equal images allow
conjugation by an odd-core element, and an edge lifts after such a
conjugation (`TL4OddFrLinkP` 173–202, `TL4LinkDiscA` 122–143).
Hence one can transport the triangle condition along finite paths,
even with nontrivial fibres. The singleton-image case is treated
separately in `TL4LinkDiscB` 102–120. In `TL4LinkTrans` 19–24 and
`TL4LinkCases` 96–128 transitivity and identification use the strict
order drop. The thin case uses Theorem D, with the alternating degrees
left over bounded by seven (`TL4LinkE2` 40–69). The $S_3,S_4$
star argument, the four-group case and the remaining alternating
case separately dispose of nontrivial $\alpha$ on an edge
(`TL4GLinkAlpha` 29–47, 50–64). Where $\langle\Omega(K)\rangle$ itself
reappears in (26.2),
disconnectedness proves properness by the component stabilizer
(`TL4Conn26X` 145–175, `TL4Conn26S4B` 312–316).
All the fibres, lifts and paths are bounded by the subgroup tables.

## Case 19

For (26.10) keep the even exponent $f$, odd $p$ and $p^f\ne9$ in
`TL4LinkZ2W0` 53–71. The link contains $\mathrm{PSL}_2(p^f)$ of
order $p^f(p^{2f}-1)/2$, bounding $p^f$ by the ambient order.
`TL4LinkZ2L2S` 432–480 tests every adapted pair for the extra
involution in A1. An outer action alone supplies no such involution.
Below write `Wj` for `TL4LinkZ2Wj`.

The chosen Sylow group $P$ permutes $t,u$ and contains a swap, so
$A=C_P(t,u)$ has index two (`W2` 174–184, 272–300).
The joint action of $A$ on the links modulo their odd cores is faithful
(`W3` 350–393). The normality needed is precisely that $C_G(tu)$
normalizes $\langle t,u\rangle O(Y_{tu})$ (`TL4Conn264A` 20–23,
`W7` 19–45). This retains the five separate model inputs of
`TL4LinkZ2G9` 13–24 and [T12 §8](../T12.md).

If $P\setminus A$ contains an involution, maximize its centralizer in $P$ and
use the fusion test of `W8` 619–626, 745–755. Otherwise take a swap
$b$. An inner square would give an outside involution (`W10` 861–867).
No conjugate of $b$ lies in $A$, and every conjugate of $b^{2k}$
lying in $P$ lies in $A$ (`W10` 1768–1775, 1815–1823, 1865–1887).
Thus in transfer to $P/A$ the nonfixed cycles contribute trivially
and the odd number of fixed cosets gives $bA$. Weak closure for
elements of the first quaternion group (`W8` 479–482) makes transfer
trivial on that group, hence trivial by the tight generation hypothesis
(`W9` 15–26, 74–100). Only this two-element target is needed and
$k$ may be reduced modulo $|b|$. See `W11` 26–35, 42–61 for the
split and the specialization to inner actions.

## Case 60

For (28.2) B2 write `Bj` for `TL4LinkB2bj`. With all neighbour
images among the two specified ones, `TL4LinkDiscC` 61–91 first
tests the common centralizer of the two members. The stronger
rigidity test quantifies over *commuting* Sylow pairs and the
square-one elements of their common centralizer (`B1` 18–35).
Failure gives the extra frame element.
Use the earlier pair, twin and automorphism results (`B0` 157–180,
`B10` 21–33). Under rigidity choose the Sylow triangle in `B8` 124–159.
A conjugate in that Sylow group of a nonidentity element of
$E=\langle t,u\rangle$ permutes the three nonidentity elements of $E$,
hence fixes one. The three rotated exclusions of `B8` 104–122
put the conjugate in $E$. This proves strong closure in the specified
Sylow group. The normal closure of $E$ has trivial odd core and contains
the self-centralizing simple $F^*(G)$. Apply [T05 §1](../T05.md)
there. The component conclusion forces Bender type or the
four-generator bound on $F^*(G)$, both excluded (`B9` 62–76,
109–148, 183–203). All conjugacy and normal closure tests take place
on the original table.

## Case 61

For (12.11)(2) abbreviate `PhilipHall/Frame/TwinThinPf` by `F`.
`F13Pair` 70–88 requires the marked involutions across the two
families to commute. Conjugating by members of the opposite family
must give elements of $D_z$ in both directions.
At degree $m\ge6$ retain every involution $u\ne z$ in
$\langle K,K'\rangle\cap O_2(g\langle\pi\rangle g^{-1})$
(`F19Iface` 15–27). The layer $Y_u$ generated by members centralizing
$u$ is proper by centerlessness. Its odd core is normalized by $C_G(u)$.
Balance kills its fixed points under each of the three nonidentity
elements of a four-group coming from $\pi$, so coprime generation
kills the odd core (`F16Odd` 227–253, 267–291, 325–358).

Smaller-order commutation and $\beta(\pi)=\{K,K'\}$ give a single
orbit, since neither twin centralizes $u$ (`F16F7` 40–103,
`F19Sec6Yu` 161–207). Thus `F19Sec6` 28–49 can apply the smaller-order
tight and thin conclusions to the marked family in $Y_u$.
With the actual four-set labels, use `F18Cross` 39–45 at five,
`F20Cross6All` 58–82 at six, `F20Cross6` 58–70 above six, and
the separate twin-label argument at eight in `F21All` 19–48.
Each alternating degree $d$, including the new degree for $Y_u$,
satisfies $d\le d!/2\le |G|$ by
projection onto $A_d$ ([T10 §6](../T10.md)). Thus both label systems
and the maps back to the original pair are finite data.
