# The projective-line joins

## P1. Inputs and outputs

Let $G$ be a finite nonabelian simple group of two-rank at
least three. Use $H_t=C_G(t)$, $B_t=O_{2'}(H_t)$,
$X_t=H_t/B_t$ and $\bar t=tB_t$.
Suppose a component $M$ of $X_t$ satisfies
$$
 M\simeq\operatorname{PSL}_2(q),\qquad q=p^f\ge4,\qquad
 Q=C_{X_t}(M),\qquad r_2(Q)=1.                                \tag{1}
$$
In the last exclusion of P4 use also the hypotheses of
[T09 F1](../T09/Fusion.md), namely $K_C(G)$ as in
[IV.22](../../FinalRank/22-catalogue.tex) and
$$
     |J/Z(J)|\le |M| \quad
       (a\text{ an involution},\ J\text{ a component of }X_a). \tag{2}
$$
P5 treats a distinct input, an actual standard component with
the indicated simple quotient. The precise remaining selection
issue for an actual standard component without (2) is stated
there. All uses of fixed computations have the dependencies
in [06](06-Witness.md) and [Checks](Checks.md).

Under (1) with the extra assumptions confined as above, the
following rows suffice. For $q=4$ use the rows at five.
Indices for tag three are zero-based.

| Parameter and local case | Ambient group | Tag | Index |
| --- | --- | --- | --- |
| $q=r^2$, $r=p^e\equiv3\bmod4$, $\lvert Q\rvert_2\ge4$ | $\operatorname{PSL}_4(r)$ | 2 | $(0,3,p,e)$ |
| $q=r^2$, $r=p^e\equiv1\bmod4$, $\lvert Q\rvert_2\ge4$ | $\operatorname{PSU}_4(r)$ | 2 | $(1,3,p,e)$ |
| $q=5$, $\lvert Q\rvert_2=2$, odd outer image | $J_1$ | 3 | $5$ |
| $q=3^f$, $f\ge3$ odd, $\lvert Q\rvert_2=2$, odd outer image | $\,{}^2G_2(q)$ | 2 | $(14,0,3,f)$ |
| $q=5$, $\lvert Q\rvert_2=2$, even outer image | $M_{12}$ | 3 | $1$ |
| $q=9$, $\lvert Q\rvert_2=2$, even field image | $\mathrm{HS}$ | 3 | $9$ |

Here $M$ is normal in $X_t$. Two distinct conjugates of a
component commute, by [Components §3](../../B5/Components.md).
Such a conjugate would give a four in $Q$. The Sylow two-group
of $Q$ has unique involution $\bar t$ since $\bar t$ is central
and $r_2(Q)=1$. In particular
$$
                    |Q|_2=2\implies Q=\langle\bar t\rangle . \tag{3}
$$
Indeed transfer for a central Sylow subgroup gives a normal
odd complement in $Q$, characteristic there and thus normal
in $X_t$. Its order must be one.

For a component with $M/Z(M)$ of the indicated line type,
$Z(M)$ is a two-group by subnormality and $O(X_t)=1$.
When $q$ is odd or four, an even centre forces quaternion
Sylow groups by [QF §2](../../HighRank/standard/QuaternionFour.md)
and [III.15](../../RankTwo/15-indices.tex). Only the local
cover calculation in §2 is needed here. The condition of
standardness is used later in QF. At even $q\ge8$ all perfect
central covers are trivial by the first calculation of
[EvenFour §1](../../HighRank/standard/EvenFour.md). Indeed
the translation group is elementary, and its scalar normalizer
fixes the commutator pairing of the lifts. No weight
$2^i+2^j$ with $0\le i<j<f$ is divisible by $2^f-1$. Thus
the alternating pairing vanishes, and transfer kills the
central two-part. Cyclic odd Sylow groups kill the odd part by
the same transfer. This calculation applies independently
of the centralizer rank and of standardness. Therefore a
largest cover over a maximal line type of rank one is covered
by [04 Q](04-Quaternion.md), and a cover of rank at least
two over a line type is simple.

## P2. The larger two-part

When $q=2^f$, apply
[EB](../../HighRank/balance/EvenAscent.md) for
$[X_t:MQ]$ odd, [ED](../../HighRank/balance/EvenField.md)
for it even, and [EF](../../HighRank/balance/EvenFour.md)
at four. These statements require the normal simple group
in $X_t$ and the projected rank in (1). They give $q=4$
and $|Q|_2=2$. Use III.15 to replace the marking by
$\operatorname{PSL}_2(5)$ without changing the kernel or
the parity of the outer action.

Suppose now $q$ is odd and $|Q|_2\ge4$. Use
[LineRoots](../../HighRank/standard/LineRoots.md),
[LineSylow](../../HighRank/standard/LineSylow.md) and
[LinePair §§1–3](../../HighRank/standard/LinePair.md).
They take exactly (1) with this two-part, yielding $q=r^2$
and the pair calculation of [02](02-RedKernels.md).
By [01](01-SparseSignalizer.md), [02](02-RedKernels.md)
and [03 §6](03-PairedTransport.md) the group $B_t$ is cyclic
of order dividing the odd part of $r-\delta$ with
$r\equiv\delta\bmod4$, $\delta=\pm1$. In particular the
terminal derived subgroup $L$ of the full preimage of $M$
in $H_t$ is normal and perfect, centralizes $B_t$ and maps
onto $M$ with central odd kernel. Hence it is quasisimple.
This is the exact additional input to LinePair §4.

For $r\ge5$ use LinePair §§4–8,
[LineOdd](../../HighRank/standard/LineOdd.md),
[LineTori](../../HighRank/standard/LineTori.md),
[LineTriangles](../../HighRank/standard/LineTriangles.md)
and [LineGlue §§1–4](../../HighRank/standard/LineGlue.md).
Here one uses the local entry explicitly stated in LineGlue
immediately before §1. At the pair $t,d$, an involution over
the prescribed involution of $M$ lies in $L$ since $B_t$
centralizes $L$ and all lifts are conjugate by the odd kernel.
The same applies at $d$. This gives the lift test of LinePair
§4, with no tight embedding inferred. LineOdd removes the
odd central kernel and supplies the two actual factors at the
second class. The torus and triangle comparisons give the first
two rows of P1 with the indicated signs.

At $r=3$, $B_t=1$ already. Use $M=A_6$ by III.15.
[SixRoots §§1–3](../../HighRank/standard/SixRoots.md)
takes just (1) in degree six up to (7) there. For (7)
we have $B_t=B_d=1$, and $B=1$ by the two-group
quotient at the common centralizer and the odd kernel of
its action on the first line with the specified kernel
$Q_t$ of order four. Equivalently use the fixed-lift
argument proving (7), since $L=M\lhd H_t$ and the same
holds at $d$. It gives $C_G(t,d)=D_8\times D_8$ with the
two marked factors. Here $D_8$ has order eight. Use the
rest of SixRoots and [SixCentral](../../HighRank/standard/SixCentral.md).
The only lift input to that calculation is (7). Its §6
uses the rank-four conclusion for abelian Sylow groups
on a simple section with Sylow sixteen. One may use
[VI.1, reduction](../../Abelian/01-reduction.tex) through
[VI.10](../../Abelian/10-separation.tex) as in 03 §5.
The group $\operatorname{PSL}_2(16)$ would fuse all the
nonzero translations, contradicting the two separate
three-element orbits and the nine-element orbit there.
No rank-three abelian Sylow recognition is used at that step.

The two centralizer orders in SixCentral (14) are $2880$ and
$1152$, and the ambient order is $6065280$. These centralizers
and their fusion are the starting data in
[SixThree](../../HighRank/standard/SixThree.md), giving the
elementary $81$, the action by the two matrix groups of
degree two with equal determinants, and centralizer orders
$8\cdot3^6$, $2\cdot3^6$ at a rank-one matrix in $G$ and
the normalizer respectively. Those data and the absence
of thirteen in the two centralizers give exactly the
local hypotheses after (1) in
[SixSpace](../../HighRank/standard/SixSpace.md).
Use §§2–6 there up to the equality of the point image with
$\operatorname{PSL}_4(3)$. The attested geometry, the
faithful action and the order comparison suffice. None
of the subsequent assertions about the original standard
component or its full centralizer is required.

## P3. Kernel two and odd field projection

Now $q$ is odd, $Q=\langle\bar t\rangle$ by (3).
The action has kernel exactly $Q$, and its outer image
is a subgroup of $C_2\times C_f$ by
[III.8](../../RankTwo/08-four-recognition.tex).
The first factor is determinant sign. Assume the field
image has odd order.

For an odd outer image there is a normal odd-index subgroup
$M\times\langle\bar t\rangle$ in $X_t$. If
$q\equiv1,7\bmod8$ this is the quotient hypothesis of
[22](../../HighRank/projective/22-dihedral.md), a contradiction.
If $q\equiv3,5\bmod8$, a Sylow group in that product is
elementary of order eight. It is Sylow in $X_t$ and lifts
isomorphically to a Sylow group in $H_t$. Also $H_t$
is nonsoluble by its section $M$. Apply
[T04 VI.1.2](../T04/02-witness.tex) to the **actual**
centralizer with these two properties. It gives
$H_t=C_2\times\operatorname{PSL}_2(q_0)$ with $q_0=5$
or $q_0=3^f$ for odd $f\ge3$, and the corresponding
third or fourth row of P1. In fact $M$ must be the
derived group in this centralizer since $B_t=1$, the
derived group is simple, and $M$ is perfect and normal.
Thus $q_0=q$ by strict increase of $q(q^2-1)/2$ for
odd $q$. No normal lift was assumed for this application.

For even outer image the action contains
$\operatorname{PGL}_2(q)$ as a normal subgroup of odd
index, since the full two-part lies in the determinant
coordinate. Let $Y$ be its preimage in $X_t$. The map
$$
       Y\longrightarrow
       \operatorname{PGL}_2(q)\times_{C_2}(Y/M)
$$
is an isomorphism. The kernels of its coordinates are
$Q$ and $M$ with trivial intersection, and its source and
target both have order $4|M|$. Thus $Y/M$ is cyclic of
order four or a four, over the prescribed sign quotient.

At $q\equiv1,7\bmod8$, apply
[29](../../HighRank/projective/29-diagonal.md) to exclude
the cyclic case by the square test. The split case has
a local Sylow subgroup $C_2\times D$ with $|D|\ge16$,
so [31](../../HighRank/projective/31-transfer.md) excludes
it, or use [30](../../HighRank/projective/30-four.md).
At $q\equiv3,5\bmod8$ use
[23](../../HighRank/projective/23-even.md) and
[24](../../HighRank/projective/24-sylow.md) with this same
fibre product. They exclude the cyclic case and give two
involution classes with Sylow order $64$ in the split case.
[25](../../HighRank/projective/25-central.md) gives the
central class quotient of order $192$ and the mixed fixed
subgroup bound. [26](../../HighRank/projective/26-balance.md)
takes the quotient action between the projective linear
and semilinear groups and the split preimage, as supplied
above. Its completion on the central eight removes the
odd kernels, giving $q=5$, $H_t=C_2\times S_5$ and the
actual centralizer of order $192$ at the other class.
Use [27 §1](../../HighRank/projective/27-twelve.md)
for the exact extension and [TD](../../HighRank/balance/Twelve.md)
for the representation comparison and fifth row of P1.

## P4. Kernel two and even field projection

Here $q=r^2$, $m=(q-1)_2/2\ge4$. These are exactly
[32 (1)](../../HighRank/projective/32-field.md).
In particular a pure field involution lifts. If $m=4$
the field image has two-part two, as the square of
any odd square is one modulo sixteen. The graph
twisting that projection by determinant has no pure
field involution, so is excluded. For trivial determinant
apply [PF](../../HighRank/balance/PureFour.md),
including [PureMixed](../../HighRank/balance/PureMixed.md)
and [PureAxis](../../HighRank/balance/PureAxis.md).
For full determinant apply
[33](../../HighRank/projective/33-fours.md),
[H](../../HighRank/balance/HS.md) and
[HSGlue](../../HighRank/transfer/HSGlue.md).
This yields $q=9$, $B_t=1$,
$H_t=\langle t\rangle\times\operatorname{Aut}(A_6)$
and the last row of P1. The comparison uses the marked
intersection together with the orders.

For $m\ge8$ apply [T09 F1–F7](../T09/Fusion.md).
The hypotheses of F1 are (1), (3), the present field
condition, (2) and $K_C(G)$. For its single support
$J$ in a component of $X_c$ take preimages in
$H_c<G$ of that component and its centre. The
quotient of the preimages is the specified simple
section, so $K_C(G)$ is available. Its order is bounded
by (2). One can restrict both extra premises to the
supports listed there. The residual literal cases
$19,20,24,25$ use [T09 P1–P3](../T09/Parity.md),
[T10 C1–C6](../T10/Covers.md) and
[T11 D1–D6](../T11/Diagrams.md). They compare the
bound nine on the two-rank of $X_c$ with a split
elementary subgroup of rank eleven in the actual
central lift. The ambient group is excluded. This
application makes no hypothesis on odd kernels,
normal lifts, determinant images or secondary maxima.

## P5. Actual standard components

Assume instead that $L$ is a standard component as in
[Guide §1](../../HighRank/standard/Guide.md), with
$L/Z(L)\simeq\operatorname{PSL}_2(q)$, $q\ge4$.
Write $C=C_G(L)$. Each involution $t$ of $C$ gives
$H_t\le N_G(L)$ by the odd-intersection condition.

For even centre, P1 forces the dihedral-quotient case.
[QF](../../HighRank/standard/QuaternionFour.md) applies
in full, giving quaternion Sylow groups in $L$ and
$r_2(C)=1$. Use its central involution $z$ and $L\lhd H_z$
in [04 A](04-Quaternion.md). This gives exactly the two
preserved-plane ambient rows there in the current
two-rank range.

For odd centre and $r_2(C)=1$, $L\cap B_t=Z(L)$ by
normality, and $[L,B_t]=1$ by central displacement on
a perfect group. The image $M$ in $X_t$ is normal
simple, and $C_{X_t}(M)=C_C(t)/B_t$ by that same
displacement test. Its rank is one and its two-part
equals $|C|_2$ because a Sylow subgroup of $C$ through
$t$ centralizes $t$. This gives (1) with P2–P4.
If (2) or the section input has not been supplied,
the precise unexcluded case is P4 at $m\ge8$ reaching
the single support of T09 F3–F4. Standardness alone
is not asserted to exclude that support.

Finally let $r_2(C)\ge2$. The only outputs are
$$
 \begin{array}{c|c|c|c|c}
 q&L&C&G&(\text{tag},\text{index})\\ \hline
 4,5&A_5&A_4&A_9&(1,9)\\
 4,5&A_5&A_4&J_2&(3,6)\\
 9&A_6&A_4&A_{10}&(1,10).
 \end{array}                                                  \tag{4}
$$
For odd $q$ use [LF](../../HighRank/standard/LineFour.md).
Its §2 proves maximality of an inner involution centralizer
at $q\ge11$ by the two eigenline orbits calculation,
so a different fixed group cannot also lie in the proper
intersection supplied by [Four](../../HighRank/standard/Four.md).
At seven the order-$24$ intersections give seven disjoint
sets of nine attached involutions in a group with just
twenty-one. For even $q\ge8$ use
[EvenFour](../../HighRank/standard/EvenFour.md),
[EvenSylow](../../HighRank/standard/EvenSylow.md),
[EvenClosed](../../HighRank/standard/EvenClosed.md)
and [LE](../../HighRank/standard/EvenExchange.md).
The strong closure test in EvenClosed needs only
the consequence for a nonidentity elementary abelian
strongly closed subgroup in the Sylow group of the
simple ambient $G$, that it contains all the involutions
and is central in that Sylow group. This is the elementary
case of [T05 S](../T05/NormalClosure.md).

At four or five use [SmallFive](../../HighRank/standard/SmallFive.md).
An involution of $L$ attached at a conjugate gives the
first row of (4) by [S5](../../HighRank/standard/PureFive.md).
The shared case gives the second by
[SharedLocal](../../HighRank/standard/SharedLocal.md),
[SharedExchange](../../HighRank/standard/SharedExchange.md)
and [JG](../../HighRank/standard/SharedGlue.md), including
their intervening local calculations. At nine use III.15
and [S6](../../HighRank/standard/Six.md) for the last row.
Here the small alternating conclusions use the actual
standardness data. A line in the quotient with a projected
four centralizing it is not by itself this input.

## P6. Arithmetic boundary

The preliminary kernel and action operations use subgroup
masks on $G$ and coset tables of size at most $|G|$.
The line parameter is bounded by $|M|$ or $|L/Z(L)|$.
The size of a projective line over the quadratic extension
is $q^2+1$, and the four-element, eight-element and
sixteen-element spaces used in the joins have explicit
ambient tables. In P4 the field-degree and determinant
labels are found by scanning projective matrices and
Frobenius powers, as in III.8. The supplied section
witness is a parameter for the word lengths in T09 F7.
All maxima are finite on the original table and all
projection and comparison maps are defined by bounded
choices. Use the bounds of 01–04, the cited local proofs
and [06](06-Witness.md) for reconstruction on the input
table. In particular the use of a maximum imposes no
induction on the odd kernel, and a proper section is
used only after the two preimages and their quotient
have been specified.
