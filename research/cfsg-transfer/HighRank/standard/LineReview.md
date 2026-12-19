# Checks on recognition for the larger rank-one centralizer

This is the author review for [LG](LineGlue.md). The
input for the full conclusion is an actual standard
quasisimple subgroup of odd center, with projective
line quotient in odd characteristic, $r_2(C)=1$,
$|C|_2\ge4$. The quotient version with no lift gives
only LR, LS, and LinePair §§1–3 here. The tests do
not require a catalogue on proper sections.

## Versions

SHA-256 at review follows.

| File | Digest |
|---|---|
| LineRoots.md | 3B6D258BA8CB643E2B791DC31415621063097D61317374621AA733A4BC3F3B83 |
| LineSylow.md | 86612211A7610B9459384EF5CF5167EEA984E3987216BA444887FE24C7C6A3EA |
| LinePair.md | 987E720C142590050EF70D081F5FBF140E97CE246C455B4048071EEEFCB31C33 |
| LineOdd.md | 74AC06A3499382601F64EAD7BF2B4DD186FF7195E4DA8D787D53B3332CB5D6D7 |
| LineTori.md | 6011B435EAC0E5140656CAC292416A87D4F9A5D2E5030AE0BBE4B07769A9CFFC |
| LineTriangles.md | 900C6B290CAAB2CEF3F969C42DDFEB1E2C692D814FA555A3B143085DEDAAB475 |
| LineGlue.md | DC4F20CF80147B6740442F2D4F113B2551E6B7639AB5337A0F4C127255095B1E |
| line_check.py | 920797878D80180E5C413494AF5DD35AFB85A27563BD8ECA18FE775805080C80 |
| ../quaternion/18-models.md | 70C82C25F3C7C24F45AC16D68D023C65C21303148672EA5555B402EB76B41824 |
| ../quaternion/21-triangles.md | E29DFC24316F339A0043608D9B8BD3CCF205BD80D9D1B31ECBB00334613F05D5 |
| ../quaternion/22-gluing.md | 384FA7C14FF3718985F3C0F726230F588B07E2893BD3C1E5919C742E74E700E5 |
| ../quaternion/23-unitary.md | 40C692BE4BD7DB1A9F09C10480A7C0D30779C7EA90CE4D5BE42B04EB42314D57 |
| ../quaternion/24-catalogue.md | BDF4587A942567BE60884B688101640E6DB8476F49A38BE97B4803E36C618E20 |

## Hypotheses and sensitive cases

1. A fixed element over an involution in an odd-core
   quotient can be obtained by conjugating the lifted
   involution, using conjugacy in the preimage of its
   order-two subgroup. The order-four lifts in LR §2
   then follow by Sylow conjugacy *in the centralizer*.
   The direction of (5) matters. It is the action at
   $t$ that is outer and the centralizer of $t$ inside
   the opposite kernel that is small. When $4\mid f$,
   the fixed subfield action on the characteristic
   derived group $\operatorname{PSL}_2(r)$ has order
   two and is nontrivial. Its displacement fills the
   simple group. This prevents treating every field
   involution as a nonsquare by default.
2. In LR §§4–5 the odd rotation kernel is taken
   *inside* the appropriate linear centralizer.
   The residual odd field kernel has trivial action
   on the linear two-quotient in split coordinates.
   For odd field degree the dihedral automorphism
   group is a two-group, giving the same conclusion
   up to inner action. After passing to $F/O(F)$
   the map to $K_*$ may initially have kernel larger
   than $Q_t$ by an odd index. Injectivity on $Q_d$
   uses $O(Q_d)=1$. The elementary $D_4$ case is
   separately excluded by the impossibility of
   placing a four disjoint from $d$ among just three
   involutions including $d$. The bit in (4) is
   determined only after the matching in LS §3.
3. In LS §2 the norm equation for $\mu$ includes
   the negative determinant since the matrix has
   trace zero. The subfield involution with nonsquare
   determinant preserves the large-field conjugacy
   class of the field action. The two reflection
   classes in the dihedral Sylow have opposite signs.
   The pattern on the four elementary subgroups
   therefore has one ten-member space per row
   and per column.
4. In LS §§4–6 one takes a Sylow group of the
   four-normalizer first. Its elementary subgroups
   of order sixteen intersect in precisely the
   original four, so normalizer growth works before
   the transfer calculation. Under the extra
   determinant sign an element of order $2m$
   with red involution power exists. Proper powers
   of order at least eight lie in the base after any
   fusion. An order-four image outside the two
   dihedral factors with red square fixes a unique
   ten-space, hence has positive sign. On the cycles
   of length $m$ the troublesome counts are divisible
   by $8m^2/(16m)=m/2$, even at $m=4$. This excludes
   the extra sign. Reflection parity in the two
   factors can now be aligned by a ten-space
   interchange. Every involution outside the base
   is paired.
5. LinePair uses transfer at $z$.
   In §2 the map on the quotient by $z$ distinguishes
   the single lifts by their unique red representatives
   and the two large-field inner-four classes.
   A transporter between the latter would have
   nonsquare determinant, whereas the image of
   $H_t$ has square determinant. The pure sets then
   stay separate by Sylow adjustment in §3.
   In §4 the coordinate uniqueness before killing
   the odd core uses the actual normal lift. Its
   action on $O(F)$ by each two-primary rotation
   is trivial, first modulo an odd center, then
   exactly. The product of pure elements from opposite
   sets cannot have order divisible by four. If
   its order is twice odd, uniqueness gives commuting
   coordinates. Thus §5 does not need a classification
   of simple groups with a direct product of dihedral
   Sylow groups.
6. At a single red lift the two factors in LinePair
   §6 are exchanged. The diagonal embeds in the
   indicated projective semilinear group. The odd
   kernel on the diagonal is trivial by its own
   odd core, and the order-two part of the ambient
   kernel lies outside the index-four subgroup.
   In §7 the simultaneous linear determinant uses
   actual rotations of order $m$ in the double
   cover. On a *projective* rotation of order
   $m/2$ the same exclusion of a field map can
   fail. The odd field parts are still allowed.
7. LO §2 uses both coordinate centralizers and
   the diagonal at one single red lift. They
   supply the entire normal product at the second
   class. Conjugacy in the resulting normalizer
   is checked for each class before using strong
   embedding. In LO §5 the matched pair inverts
   $U_t U_d$ and fixes $B_z$, giving the required
   disjointness. A field map fixing a projective
   rotation of order $(r-\delta)/2$ must be trivial
   here since its order is odd. The remaining odd
   prime-three central multiplier exception for
   $r=9$ cannot divide $n=5$.
8. The six-plane construction in LineTori uses a
   **mismatched** pair of reflections. Its four
   has three nonred letters. The independent
   permutations of the two red triples give all
   simultaneous permutations. Its three odd kernels
   are distinct sign spaces. Their direct product
   has order $n^3$. At each letter the two odd
   plane tori project isomorphically onto each
   of the other two kernel coordinates. The
   converse projection follows by trivial
   intersection with each coordinate. This proves
   the coupling of the two field projections needed
   in the unitary comparison, with no assumption
   that the original field projection was trivial.
9. The triangle involution is external on a chosen
   plane. Its product with a lift of an adjacent
   projective reflection has order $2m$ and
   conjugation by the involution has exponent
   $m-1$. This gives the semidihedral group of
   order $4m$. At $m=4$ the sporadic option
   of IV.22 has soluble centralizer and is
   excluded. At $r=5$ the projective triangle has
   a central extension of order three to recover.
   For every $r$ the torus and signed three-cycle
   identify the Sylow preimages at three. The
   comparison uses exactly the transfer argument
   of Quaternion §1.
10. The gluing uses the coordinate comparison in
    quaternion/22 with $a/2=n>2$ and the field
    exponent inequality modulo $a$. The only
    paired diagonals in the kernel of projection
    to $G$ are scalar, so the image has order
    $a^3/2$ and fills $T$. This justifies the
    diagonal lifting used on both unitary radicals.
    Isolation is applied to a finite centralizer
    via III.1, which has no simplicity assumption.
    The two missing unit-vector estimates below
    eleven are checked directly in LineGlue §4.
    The scalar denominator in four dimensions
    is two. The primitive-action proof of
    quaternion/18 §3 applies independently of
    that denominator.

## Replay

Run the standard-library [line_check.py](line_check.py)
with Python 3 and assertions enabled. It builds the
Sylow groups from the two rotations, reflections
and interchange. It checks the quaternion product,
the root and paired lift tests and uniqueness of
the two pure coordinates modulo the common sign.
It independently enumerates all spaces in the base
and the connecting vertices for the nonred graph
in LineTori §2.

| Rotation order | Sylow order | Square roots of $z$ | Paired lifts | Mismatched lifts |
|---:|---:|---:|---:|---:|
| 4 | 128 | 12 | 18 | 8 |
| 8 | 512 | 20 | 50 | 32 |
| 16 | 2,048 | 36 | 162 | 128 |
| 32 | 8,192 | 68 | 578 | 512 |

The arithmetic loop checks 186 odd prime powers
$r\ge5$ with prime below 500 and $r\le100000$.
It checks the rotation modulus, displacement index,
proper field exponents, three-part of the triangle
orders and the unitary graph bound. The control at
$r=3$ gives $n=1$, so the diagonal selector is
trivial there. SP6 is needed for that parameter.
The finite tests cover the listed cases only.
The proofs of the general statements are in the
seven linked papers.
