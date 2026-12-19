# J4 evidence and review

Research calculation on 18 December 2026. This is author verification of [the J4 exclusion](J4.md), with its computation, in the scope of [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). It is not a release or an independent review of all the earlier exclusions.

## J4-A. Claim ledger

| Claim | Input or test | Conclusion and consumer |
|---|---|---|
| J4-1 | J4-5, [Socle](../../B6/Socle.md) §§1–3, [OddLinear](../../B6/OddLinear.md) §1 through (42) | Exclusion at either factor count for the unique-local primitive action |
| J4-2 | Coset identities (1), integer weights (2), finite orbit propagation | Index divisibility used by J4-4 |
| J4-3 | v2 tag 3, transition lists, binary matrix multiplication, paired stabilizer chains | A faithful matrix model of the factor under the simple-table premise, and $K$ with its affine action for J4-4–5 |
| J4-4 | J4-2–3, six subgroup chains, 61 transitions, seven complete plane partitions | Odd index used by J4-5 |
| J4-5 | J4-3–4, table of a 1024-element group, normal elementary flags, conjugation | Characteristic subgroups giving the two required overgroups for J4-1 |

The arithmetic background is [I.1](../../OddOrder/01-arithmetic.tex). Order, normality, Sylow conjugacy and the fixed-point count for a $2$-group are the elementary finite results of [I.2](../../OddOrder/02-solvable.tex). The $2$-group count on a nonzero vector space over the binary field follows also by partitioning the odd number of nonzero vectors into orbits of powers of two. The projection property (42) follows by intersecting both overgroups with the simple factor and transporting these intersections to a second factor when one is present. The transported groups are invariant under the component stabilizers. The ambiguity in an interchange is an element preserving each factor, and its square preserves each intersection. Adjoining the $2$-group of operators thus gives two proper overgroups which generate the primitive quotient, contrary to the unique maximal subgroup over its Sylow group. There is no use of an outer automorphism table.

## J4-B. Versions and replay

All paths below are relative to this note. SHA-256 digests are for exact file bytes.

| File | SHA-256 |
|---|---|
| [J4.md](J4.md) | 6DF67FACC8B2ED1A89E47D9375EC8F79F5D59D2F388734971C76CCDE2AF370D2 |
| [j4/certificate.json](j4/certificate.json) | 4731B5B51D39DA3F175D8E654E715E132D725E5F2741F51E8508B8719B03074D |
| [j4/verify.mjs](j4/verify.mjs) | 53D65E4FE9DD1C9BBB6E5B736839A36BD029E5CCF963478612F9202C76572479 |
| [j4/results.txt](j4/results.txt) | 81201BB9992DA3EBAE26C289729039E94C7D7FBE593087DC4204B744B0230098 |
| [B5/eights.json](../../B5/eights.json) | 5D3A69D9B29B60A8B900AD3C90763C12C2DFE394E6E8B826E1A1178E5A1CE75A |
| [Shared/catalogue_data/words.json](../../Shared/catalogue_data/words.json) | 49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198 |
| [B5/Sporadic.md](../../B5/Sporadic.md) | 25A39695F5F17DC4E985FF897AFDCC2C92C58592689B0FBDD6761104CE1EA948 |
| [B6/Socle.md](../../B6/Socle.md) | 776052CA4D1C72410370762B1E303D34175BB715B1BACC0A55051D5A6C083BE0 |
| [B6/OddLinear.md](../../B6/OddLinear.md) | 52A031FEFC4E64DDD295D1ADCD6124CFB2EC32CFCD381BE06EE31405E98E1C62 |

With Node.js v24.22.3, from this directory run

```text
node j4/verify.mjs
```

The run used only the indicated two input JSON files and the small certificate. There are no package dependencies. It reproduced the paired order, the six stabilizer orders, the seven transition counts, the stationary weights, the Sylow and fixed-column tests and the normal elementary table in [the output](j4/results.txt). The working calculation took about twelve seconds in a single process. No orbit file is used. It is an informal numerical proof, with ordinary reliance on the Node runtime, exact integer operations and the printed program. The finite arithmetic argument specifies the same checks without assuming a programming language soundness principle.

The small matrices are in lines of 36 hexadecimal digits, with the rightmost three digits giving row zero. In each row bit zero is column zero. The degree-112 tuple is in the binary row-major packing of [B5](../../B5/Sporadic.md), low bit first in each byte, exactly 14 bytes per row. The fast product uses precomputed sums of every four successive rows in a block, indexed by a nibble of the row of the left factor. The ordinary product adds rows selected one bit at a time. No padding bit can be introduced since all products are row sums and the table initially has zero padding beyond 112. The chain uses at most 120 passes, at most 4096 rows in a single orbit and at most twelve levels. Its insertion bound also bounds the length of every generator list. The plane search has a cap of 20000 points. The key uses the first two rows of a sorted triple since their sum is the third. All matrices are invertible by the inverse and membership tests. The large translation lookup uses eight 32-bit chunks only to choose a candidate and then compares all 448 chunks. The linear Sylow search has a cap of 1024 and the elementary group search a cap of 10000 lists. All bounds are checked with failure on overflow. The scalar counts in ordinary numbers fit below $2^{53}$. The balance test uses arbitrary precision integers. Neither the much larger order of the full simple group nor its multiplication table is represented as an ordinary number in this calculation.

## J4-C. Source comparison and reconstruction of the search

The [v2 tag specification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/03-target.tex) was read at blob 93aa602db1dc060b4063979545f35b52284ade2a. Index 8 follows the five Mathieu and three earlier Janko rows. The checked relators are the signed list in the local catalogue with three generators and twelve words. The transition argument uses the direction of the derivations specified there. The relator record credits the Tau Ceti contributors at 8da081f38942c3b2b4930ac863f772106d6ef9d8, with [license](../../Shared/catalogue_data/LICENSE). The existing matrices and their origin in the ATLAS of Finite Group Representations of R. A. Wilson et al. are documented in [B5 §5](../../B5/Sporadic.md), including the basis conversion and [bridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/J4Images.txt).

The small numerical arrays are an edited and shortened extract of the AxiomMath/CFSG [KRS constants](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/data/KRS_const.txt), at revision a41915e0ff87cecea74bdae2913db9b498a39c90, blob ccb80edfaa5498e69dd12f89168135b2ea002915. The source is [Apache 2.0](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/LICENSE), with a [local license](../../B5/LICENSE). The six Sylow generators are a new numerical calculation. The checker is independent of the original implementation. Here is how to reconstruct the transcription from those constants.

* Read the hexadecimal natural numbers following the names. Bits and field indices start at zero. Take consecutive 144-bit fields 0, 2, 5 of LET and the three consecutive 12-bit fields of TH. Use [KRSData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/KRSData.lean) for widths and [Dce](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/Dce.lean) for offsets. Entry $i$ of FT or OT is field $i\bmod64$ of the corresponding block B with suffix $\lfloor i/64\rfloor$, with widths 356 and 360 bits respectively.
* Read 16-bit fields of an FT record at bit offsets 20, 36 and 52, giving the start, pointer and destination. The 144-bit field at offset 68 gives $h$. With nonzero pointer $j$, take the 144-bit field at offset 52 of OT record $j-1$ as $r$. The retained nonzero-pointer FT indices, in order, are
```text
4 476 483 484 770 771 772 777 789 952 956 957 1218 1226 1229 1230 1237 1239 1274 1285 1286 1287 1288 1289 1558 1559 1562 1563 1567 1613 1618 1620 1621 1622 1623 1626 1627 1636 1637 1694 1695 1699 1700 1701 1702 1703 1704 1705 1706 1754 1756 1757 1758 1759 1760 1761 1764 1765 1766 1767 1774
```
* For $H_1$ through $H_6$ retain $h$ at the following zero-pointer FT indices, one subgroup per line.
```text
6 7 8
521 543 561 594 602 621 774 781 796
981 996 1014 1027 1244
1309 1324 1339 1359 1393 1561
1581 1583 1585 1586 1632 1641
1714 1715 1717 1769
```
  These were selected by retaining enlargements of the generated subgroup and then enough transitions to assign every plane orbit, using (3) in both directions. The matrix $Z$ in the large tuple is evaluated as in [AsmSound, zv_eq](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/AsmSound.lean). The convention for conjugated transitions was read in [KRouteSound, tJ and FRel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/KRouteSound.lean). The identification of a plane and the data format use [M12](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Certificates/Kernel/J4/M12.lean). The order bound in [Card](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/Certificates/Kernel/J4Hub/Card.lean) is not an input.
* To find the Sylow generators, start with the linear parts of $x,y$. Build the stabilizer of a complete flag on columns. At each stage take an odd orbit on nonzero columns modulo the flag built so far. Such an orbit exists by parity. In the first step choose a column whose translation commutes with $T$, here $1232$. The successive nontrivial orbit indices were $1771,45,3$. Subsequent steps of index one merely extend the flag. The computation in the proof reads the resulting six matrices and tests them directly. It does not rely on success of the search.

An earlier approach built the orbit of a single row in dimension 112, of length $173067389$. That calculation alone did not identify its stabilizer or prove the required index. It is superseded. The present proof uses no stored or newly generated orbit of this size. The stationarity argument also avoids proving that the seven listed double cosets are disjoint, an assertion not implied by the local membership tests.

## J4-D. Objections tested

The reverse seed uses $rh^{-1}$, not $h^{-1}r$. Indeed (3) implies $w_j h r^{-1}T\in K w_i K$. The conjugation of the affine translation $u_v$ uses the column action of $L$, while the plane computation uses right action on rows. Confusing these actions would invalidate the transition proof. The paired stabilizer calculation avoids assuming that the small and large descriptions of $K$ satisfy the same presentation. A kernel invisible on the translation subgroup is killed by its normality and the self-centralization of $E$. The odd number $173067389$ is used via divisibility in J4-2, never by parity of an upper bound. The flag calculation excludes only competing normal elementary abelian groups, which suffices for characteristicity.

The final replay includes deliberately adverse checks. Replacing the first image by the identity violates the literal relators. A changed translation with identical lookup key fails full comparison. Removing the only outgoing seed at row zero fails coverage. Shifting one count from column zero to column one in row one preserves the row sum but fails balance. Some generator of $K_0$ fails to stabilize the chosen plane and some translation fails to commute with $T$. The optimized multiplication is also compared with direct multiplication on every stored inverse representative with left factor $Y$ and every strong generator with left factor $T$. These comparisons supplement the row-sum proof of the formula.

None of these checks requires an external theorem about matrix groups or sporadics. The only external items used here are fixed numerical records. Their decoding, membership and all identities on which the argument depends are tested afresh. This note does not certify the other rows of the catalogue.
