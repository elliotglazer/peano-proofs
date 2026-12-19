# Verification ledger

## V1. Scope

The initial model inputs are the pinned [v2 table specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446), [compiled signed lists](../../Shared/catalogue_data/words.json), and internal papers on revision a353e318d13a88a08780c78c7e65853d8389bec6. The new work in the team directories is research toward [PLAN-30](../../PLAN-30.md). The principal implications are in [Local](Local.md), [Smaller](Smaller.md) and [Maximum](Maximum.md). Every use of an input on a simple table starts with its actual accepted witness. The proof for those uses is [T29, L1 and L5](../T29/Catalogue.md). In particular the witnesses here are pulled back to subgroups of proper involution centralizers. We never infer a signed presentation, or even its correct order, from a group name.

The labels for the four heavier inputs are zero-based. Write $N_i$ for the upper multiple in [check.py](check.py). Our purpose is $|J|\mid N_i$ for each simple input $J$, where a mere upper inequality on orders would be insufficient. We need no new tag-3 output in this row.

## V2. Literal evidence

| Positions | Evidence and use |
|---|---|
| 0–7, 9–12, 22 | [45, §2](../../HighRank/projective/45-orders.md), items 1–3 on literal inputs. The script uses their decimal orders. |
| 8 | [J4 §§2–3](../../HighRank/quasithin/J4.md). Multiply the indicated subgroup order by an index multiple. No abstract presentation equality is needed. |
| 13, 14, 18, 21 | [47, §§1–5](../../HighRank/projective/47-lines.md). The order at 14 divides six times the listed candidate since the last stabilizer order is one of $32,64,96,128$. The script checks all four possibilities. |
| 15–17 | [T29, Conway K1–K2](../T29/Conway.md). Use the five orbit factors at 15 and the exhaustive stabilizer strips in the two binary degree-22 images at 16,17. |
| 19,20 | [T11, Diagrams D1–D6](../T11/Diagrams.md). Use the product of nine orbit sizes and multiply by $306936$ at 20. The latter uses the verified image on the literal list, including the two rewrites. |
| 23 | [T11, Thompson T1–T5](../T11/Thompson.md). The upper bound from the three subgroup indices and the bottom order equals the lower divisor for the actual matrix image. Simplicity of the input and the relator test identify it with that image. |
| 24,25 | The universal diagrams in V3 suffice except at C of degree twelve over three, where we also use the full-list test at 25 there and the signed section obstruction in [T06, Thirteen](../T06/Thirteen.md). |

I checked T11 T2–T4 against the 39 literal signed words and [the compressed calculation](../T11/th-cosets.mjs). In the right action $t^{-1}st=s^2$. The relations give $ac=(us)^3=[u,s]^4$ with commutator $u^{-1}s^{-1}us$. A reverse external step uses $q^{-1}=qz_q$ with $z_u=ac$. The reverse coefficient after a step $vq$ is therefore $z_q v^{-1}$, as used in the backward scan. When a row is identified with the translate by $a$ of another, its stabilizer element $b$ contributes $aba^{-1}$ at the retained row. These are the directions needed for an upper count. The 1,200,000 row cap keeps packed offsets below $2^{30}$. The final large run is the [T11 replay](../T11/Checks.md), with $283695\cdot504+144720=143127000$. I used the team's recorded exhaustive runs for order inputs. The arithmetic replay below is separate.

## V3. External diagram input at 24 and 25

The published result used here is A. A. Ivanov, [*Y-groups via Transitive Extension*](https://doi.org/10.1006/jabr.1999.7882), Journal of Algebra **218** (1999), issue 2, 412–435. I checked the [journal copy, pp. 412–414](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf#page=2) against the [publisher record](https://www.sciencedirect.com/science/article/pii/S0021869399978821) on 2026-12-19. I found no applicable correction in the title and DOI search. The definition on p. 413 is the universal Coxeter tree on the center and three arms, adding just the tenth power of the spider word. Table I on p. 414 gives the successive indices from $Y_{332}$ to $Y_{333}$, $Y_{433}$, $Y_{443}$ as

$$
                 2370830336,\quad27143910000,\quad
                 97239461142009186000.
$$

At each step permute the arms if necessary by the reversal and conjugation calculation of [T11, D5](../T11/Diagrams.md). The order of $Y_{332}$ is the product of the last nine index factors in T11 D4. Indeed all bounds in that chain are equalities because the product of the ten upper factors equals the order of the exhibited image $F\times C_2$ of the ten-node group. Take the resulting full universal orders for $N_{24},N_{25}$. In the literal rows the centers and arms are $e$ with $dcba,fgh,ijk$ and $a$ with $bcde,fghi,jkl$. Directly 67 of the 69 words at 24 and 79 of the 80 at 25 are the squares, pair relations and spider for the two relevant universal groups. Thus each input is a quotient of the specified universal group by generation. The additional ninth powers can only decrease the order by a divisor. This use does not depend on identifying the quotient with a named sporadic group. For stronger comparisons see [T11, Orders O2](../T11/Orders.md).

For the internal step we use [Fixed F1–F3](../../HighRank/transfer/Fixed.md) on the two **fixed** universal presentations. Take their finite tables given by the order result, generators and shortest representative words. For each right multiplication by a signed letter there is a finite path of defining moves to its representative because equality in the presented group is that congruence. Enumerate paths by length, then by position, move and orientation, stopping at the first successful path. Each depth is finite, and the ordinary existence theorem proves termination for these particular lists. Thus the joint finite record exists, and its primitive recursive checks can be unrolled on numerals as in [I.1](../../OddOrder/01-arithmetic.tex). For variable accepting inputs evaluate these fixed words at the input tuple and use the fixed transitions to prove multiplicativity. Every input element is a product in the tuple by the supplied representatives. This gives the required surjection and divisibility in arithmetic. This is a fixed existence argument, with no claim that the universal transition lists were expanded.

For [Twelve §1](Twelve.md) in symplectic degree twelve over three there is one extra use of the **full** signed list. In the same journal article the definition immediately before Lemma 3.2 on [p. 419](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf#page=8) gives $f_{312}=(ajklbcf)^9$ on these arms. Its quotient map is proved an isomorphism in §3.9 on [p. 431](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf#page=20), with the universal order twice that of the quotient. I checked both locations and the table against [T11, Orders O2](../T11/Orders.md). The extra relation is literally the eightieth required word as a set complement. The script verifies exact equality of the two sets with 80 entries. For a variable accepting input at position 25 the supplied transitions on its representative list give the reverse homomorphism on evaluating in the fixed quotient. Each composite fixes the marks and hence the whole table. This proves the exact order
$$
                   808017424794512875886459904961710757005754368000000000
$$
there. The arithmetic record is fixed as above, including the transition derivations for the fixed quotient, without an expansion of the full table. Position 24 cannot be excluded by that same size comparison. The required $\operatorname{PSp}_4(3)\times\operatorname{PSp}_6(3)$ section there is excluded by the two Sylow invariants of T06 Thirteen. The same test at 19, and at 20 the perfect-cover assertion of T10, are used only as in Thirteen Y5.

## V4. Consequences and a rank-eight exception

The upper multiples give maximum valuations $20,9,6$ over primes at least $3,5,7$, respectively. When the 3-valuation is at least 16, none of $61,73,1181$ divides the multiple. These statements give [T06, N1.1–2](../T06/Numerical.md), (2) of [ShortReturn](ShortReturn.md) and P in [Local §1](Local.md). The latter may alternatively use only the binary dimensions $24,22,22,248$ at 15–17,23 via [45 §§6–7](../../HighRank/projective/45-orders.md) and [Binary](Binary.md). Thus the larger-dimensional proof does not need the newer order equality at 23.

Only the multiple at 25 admits $3^{16}\cdot41$ or $3^{18}$ as a divisor. For this position use [T10, Perfect M1–M3](../T10/Perfect.md) on perfect central extensions by a 2-group. Its hypothesis applies to a component $L$ of $X_c$, because $O(X_c)=1$ makes the center of each component a 2-group. Thus $Z(L)=1$ on this label. In [T06, Three P1–P5](../T06/Three.md) the additional assertion of **equality** of the 3-valuation with twenty at 25 is used in P2 to exclude a paired orbit with quotient exactly $\operatorname{PSp}_8(3)$. For this use there is a direct alternative. That quotient has a perfect central double cover $\operatorname{Sp}_8(3)$ by TypeAFactors §2, impossible on this literal input by M1. All the remaining valuation arguments of P2–P5 are upper bounds or the two divisibility implications just checked. Hence the universal multiples together with M1 suffice. This also applies to the use of Three in the lifted selection. The exceptional dimension-ten test N1.3 of T06 is never needed at the dimensions of Maximum §1.

## V5. Reproduction

From this directory run

~~~text
python -B -X utf8 check.py
~~~

The script uses only the standard library. Python 3.12.16 on 2026-12-19 gave

~~~text
24 universal relators 67 of 69
25 universal relators 79 of 80
25 full signed list OK; N24 < PSp12(3) < 3^78 < N25 < PSp16(3)
order multiples 26 maxima [20, 9, 6] P1 triggers [25]
adjoints 3..10, cyclotomic 8..49, orthogonal 38..46, degree 6..12 OK
smaller orthogonal 26..62 OK
smaller A/C exponent bounds, degree 10 relations and five pair endpoints OK
~~~

SHA-256 on the checked bytes is

~~~text
49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198  Shared/catalogue_data/words.json
ff3f3dfc347819eae53baae506776d4b3aca52677b3bbeb82c0ec55c989ad03f  Work/T14/check.py
~~~

The diagram tests require set containment in the positive signed encoding. A deleted square and a deleted spider are rejected separately at both indices. Each order multiple is stripped by the integers through 101 and required to leave remainder one, so only prime divisors are counted. The negative divisibility controls $3^{17}$ and $3^{15}41$ trigger neither of the P1 alternatives. Other controls flip the adjoint parity and test the failed adjacent numerical endpoints $6,36,24$ for the three respective inequalities. The adjoint checks through rank ten and the degree windows for the prime argument are finite checks of the displayed formulas. Uniformity uses the proofs of [Indices §3](Indices.md), [Pairs §3](Pairs.md) and [Transport §4](Transport.md), not extrapolation from the windows.

In the line with the symplectic group, N24 and N25 denote the exact quotient orders of T11 O2, as distinct from the upper multiples used in the valuations. The full-list negative tests at 25 delete just the extra power, which still passes the universal test, then restore an incorrect word of the same length. The smaller-degree checks exercise the ordinary wrong-host bounds and the first smaller failed values, the needed four-dimensional overlap in the symplectic relation argument, and the pair comparisons in degrees 12, 18, 20, 22 and 24. The diagonal product at degree 24 requires the separate terminal-factor argument of [Quadratic §3](Quadratic.md). The additional assertions on the literal multiples check that a divisor $3^{10}11^2$ or $3^{10}61$ requires position 25 and that $3^{13}$ leaves only 19, 20, 24 and 25. The order tests include $|\operatorname{PSp}_{10}(3)|<3^{55}<N_{24}$ and $2\cdot3^{99}<N_{25}$.

## V6. Selected interface versions

These are the SHA-256 values of the team files at the interface check. Earlier papers have the revision in V1. The calculations and proof assertions supplied by these files remain their own work. The role of each is stated where used.

~~~text
88EDB992F0C74B8B7DEAE570E97E6FA29F44065BC0AA7B30B2A23D935E6BFE85  T06/Completion.md
C8485B52DEBC5F3A4B73DB40FB63C669F78A686DF5D362B7ACF9F469A59ECFCB  T06/Frames.md
38C2490C1FDF468D041D337E729FC73F9B0335554B03EDE42B9725BDEFB1C3FA  T06/Low.md
E4B925A5019A633133BF0E35D82DD10D6C2900E3120236839E4B53C3FC61FB96  T06/Three.md
8F0D66A02F243CBDA411718C16951D19C813F574F265BF7FA6541D0CDE3FC8D1  T06/Twelve.md
9B386697B8D83C63DE42DBD6E1DDF70231B17B06AFE8F8FBE3D4D7542C00ED3C  T06/Seven.md
56E7BCE2238FEFF4D41482C7A0A3007A111D3C0049BCD4A4D99A79F1404438D8  T06/Singles.md
BE4227C491F0604FC290280DDAFFCF0C448C7358DD5CC206DA03B9B9FE44798F  T06/Endpoints.md
2CEB308105FEF96B66FECC26F4F8AF98103911517A69EA307DE1AD77D6A7A0A5  T06/Lines.md
7ADBD34A1296FEA0F059C2A4D524189B49652DFE293C9517EA0B1CC50C41EC3B  T06/Ten.md
99EFEDFFE290EEB1A428FCBA123DB998E003F5E9A2419B79F81FC941C14E5219  T06/Thirteen.md
1ED24A795EF20D316A69FC60244C9D0AC8B7BA352D8A8A135D894CC4CF2A88BA  T06/Six.md
0B6BE3A0A7812D977352B45075FD35C5927798C85C8B840DEB4E31995B695E9E  T07/Exceptional.md
E154C5DA6E0A2F1D6A8D758727F61937CB890D3DAA604CEB2BF8E47D63DED5DC  T07/Fixed.md
44BDEF138166F7645662143E9000980529FD3B8BB46F21CEEFCF9B3E01F7DADA  T07/SmallFixed.md
9FC3342D415C15B970B5A813D1C109AF3C22B248BDB3417061BEC2F905F85996  T07/LowInner.md
7B392B06616C1FF94B2032A85A743D53E6D5235CEEC6E64BC62F4BF10F63E4F2  T07/FirstSign.md
CF052842E0FACC5E55BE172D9CA1DABA927989FBCE6EF0541E93720F226272EE  T07/Maximum.md
37E2DED523F4918E9D513FC67D0C6846AF920688AA1757BDC5A239B7DD726B5B  T07/EndpointBlocks.md
37B1B344D5A1FDD56BDCEC52FC96AE252E35AA8D6B9E4121E2920B9AEB2B3CE0  T07/Recovery.md
03F5B910A49AAF47E3840D557D88058F9E099C517B66184D66BBDFA15EBEAE29  T07/TwoStep.md
2247AE98636633828D958452B892DAA75D8F0F3C546C8B5D2D79EC17F464B8B7  T10/Perfect.md
FA7B4D6A3EBDB7C7E54CF9563D6C8DDB7554A7FA3664984406D43A0982F6F5F9  T11/Thompson.md
0DCFCD987F169E6F4BCDA0BE060A1725BDC348EC66E1035550B6C674721442BD  T11/Diagrams.md
BBD40068DB1895E7BC2072825B501E486516AEC2D6DCC2FE1DB564456DD023AB  T11/Orders.md
74DF9D474C998F7856015E83B53CC6E22951343ACBE70442021B87A4738228E4  T29/Conway.md
~~~
