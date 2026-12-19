# Dependency check for the elementary eight and the small Ree output

## Scope and the input at five

I obtain the theorem of the [projective notes](../README.md) using the following order of proof. This is a second read of the assembled argument and a second implementation of the exponent checks. The input is a **nonabelian simple** table with an involution \(t\) and an **actual normal** \(L\cong{\rm PSL}_2(q)\) in \(H=C_G(t)\), \(q\ge5,\ q\equiv3,5\pmod8\), \(|C_H(L)|_2=2\), and odd image in \({\rm Out}(L)\). In particular \(O(H)\) can be nontrivial on entry. Constructing such an \(L\) from a component of a quotient by an odd group is a separate problem. A classification from the Sylow group alone would need an argument giving the local input or alternatives.

There is one import to replace when using the versions of 09 and 20 linked below. This can be done before invoking any group of Ree type.

* At the bottom of [09 §1](../09-descent.md) use [JO §1](../../balance/JankoOrder.md). The assumptions there follow from 01. Its order calculation calls only 01–04 of the projective series, giving \(175560/120=1463=7\cdot11\cdot19\). This is all the smaller-parameter input needed in characteristic descent. In particular one does **not** need either uniqueness or identification at five for the small Ree theorem.
* For a paper also giving the output at \(q=5\), replace the ordinary uniqueness citation in [20 §3](../20-five.md) by [JM](../../balance/JankoModule.md). Its inputs are JO, the independent [DL](../../balance/DefectLine.md) and the fixed image calculation of 20 §§1–2. The proof compares the resulting characteristic-eleven representations, with exact signs tested there. The fixed image needs the finite presentation upper bound in [Presentations](../../transfer/Presentations.md) and the relation and generation check for its lower bound. Those checks pertain to the tag-3 output and do not enter any Ree calculation.

Thus a reader may omit the cited ordinary recognition at five in both uses. The projective and Ree articles point to papers of Mazurov, Enguehard and others for comparison. In the route checked here no external list of groups with a given Sylow subgroup, external uniqueness of a group of Ree type or fixed list of exceptional field parameters is required. This conclusion is relative to the earlier papers in this workspace, including Parts I–III and the indicated general lemmas of IV. It is a dependency check of a mathematical proof, not a machine verification.

## Order of use and checks of the interfaces

I used 01–13, 16–19, R1–R7. Chapters 14–15 and the stronger extra claims on a full field quotient that one might try to deduce from a Fourier calculation in those chapters play no role.

1. In [01](../01-eight.md) the initial order-three operator comes from the normalizer of a four in \(L\). The potential failure of Sylow maximality is handled before treating \(t\) as a central involution of a Sylow of the whole group. The size of \(t^{S_i}\) is \(|S_i|/8\), since the initial eight remains a Sylow of \(H\). This fills \(t\Phi_i\) at each step. A point stabilizer on the Frattini quotient thereby has precisely the inner corrections appearing in the proof. The increasing chain is bounded by subgroup order, and the terminal transfer contradiction uses perfection. At the odd-kernel step one must preserve the torus part of the simultaneous fixed subgroup. The estimate against \(p^{f/r}+1\) for a proper subfield and the graph on the commuting involutions are used before disposing of the kernel. Agreement of field labels on intersections, not merely equality of their possible orders, is what permits transfer.

2. The character projections in [02](../02-columns.md), [04](../04-seven.md) and [05](../05-moving.md) use the general integer, section, cyclic and compatibility statements near the start of [IV.2](../../../FinalRank/02-projections.tex). In particular hypotheses specific to the semidihedral or wreathed cases of IV are unnecessary. The sections at commuting involutions can be compared by restriction at the second involution in the first involution centralizer. This requires no transitivity on ordered pairs. The norm by itself leaves the short alternative in 04. The indicator and discriminant tests are needed, with \(q\ge11\) in the negative-sign range after excluding three. At the moving torus in 05, nontrivial action and action outside the field image are different requirements. The latter is left conditional until 09. The support on the moving positions must be retained in R2 even though their contributions there later cancel. In [03](../03-short.md) the coprime fixed-point argument for uniqueness of the invariant Sylow subgroup is made inside the appropriate odd subgroup with trivial four-fixed part. Opposite transvections would already violate the restriction on the two-part of element orders in a section of \(G\).

3. [06](../06-subfield.md) passes to a strictly smaller **simple section** at a prime subgroup of the field group. It permits a smaller induced field image. In [07](../07-rotation.md) removal of the normal prime-complement part of the relevant odd normalizer is essential for using coprime action even when three divides the field order. At trivial field image, [08](../08-characteristic.md) uses the six translation groups to eliminate the other characteristics for \(q>5\). In general use [09](../09-descent.md), with the order at five replaced above. The bottom divisor \(b\mid1463\) gives \(b>5\), so the prime-field argument in 09 §2 has the claimed prime-to-five and prime-to-three conditions. Keep \((q,g)=(27,3)\) out of the general assertion furnishing the moving positions.

4. At **trivial field image**, [10](../10-hall.md) gives the short torus Hall and normalizer conditions, then [11](../11-order.md) obtains the index \(r=q^2(q^2-q+1)\). The square equation in the signed degree variables and the separate prime divisibility \(q^2\mid r\) are both used here. This order is precisely \(q^3(q-1)(q^3+1)\) after multiplying by \(|H|=q(q^2-1)\). None of this assumes elimination of nontrivial field groups.

   Apply [R1](01-action.md), [R2](02-centralizer.md), [R3](03-law.md) now, under the same trivial-field hypothesis. In R1 the Jordan-block restriction at three is for an idempotent image of a free module restricted to a group of order three. A direct summand has only length-three blocks by uniqueness of the ranks of the two successive nilpotent powers. The class-coefficient divisibility uses the full power of three, including the lower bound on its exponent. In R2 the cancellation is across the four-position sets of the same degree. The inequality \(4c^2<3l\le3(1+2c)\) is applied only after the fixed-dimension congruence. In R3 one must exclude a central discrepancy in the commutator law and handle cubes before splitting the coordinates. The involution on the first and last layers, the weight restriction on the cube, and averaging by the prime-to-three torus supply these steps. The term of weight \(\sigma+2\) gives a nonzero cube off \(M\). Thus the size \(q^2\) of the translation centralizer's odd part, the characteristic subgroup \(M\) and the class-three group law are all available on a smaller trivial-field section **without** determining \(\sigma\).

5. [12](../12-free.md) and [13](../13-all-short.md) handle nontrivial fields, including the trace-zero translation case. The intersection with the inner projective factor in 13 §2 is important. One cannot simply put the entire simultaneous centralizer in a torus. Minimize the order of a counterexample among marked simple sections as in [16](../16-fixed.md). The smaller subfield sections to which R1–R3 apply now have trivial field quotient by this minimality. The subfield of order three has its own treatment. Semilinear descent uses independence of the field powers and does not divide by a field degree divisible by three. In [17](../17-normalizer.md) central \(X\) gives nilpotence of \(M\) and the field-coset argument gives the required invariance before the elementary abelian conclusion. In the exceptional full-field case \(q=27\) the smaller fixed group with three-part \(81\) and the order-nine element are essential. [18](../18-fusion.md) uses the quadratic action test of Part I, Chapter 4, for the indicated abelian module and normal three-group, then transfer with matching field powers. In [19](../19-rank-two.md) the entries at reversed pairs are reciprocal and the monomial double-coset matrix has diagonal square \(D-1\). Comparing the two traces uses the actual free torus action, giving the bijection used to reindex. The rank-two endomorphism calculation then excludes the residual field group. No identification result about doubly transitive groups enters.

6. The original group now has \(g=1\). Use step 4 on it. [R4](04-thompson.md) uses the seven-cycle inverter and the explicit degree-nine action. Both signs of the field inputs and the nonsquare test on the order-four alternative matter. [R5](05-exponent.md) determines \(j=(f+1)/2\), with arithmetic checked separately below. In [R6](06-uniqueness.md) the exception \(x^2-1=\pm x\) would give a root of discriminant five, nonsquare in the odd-degree field over three. The coefficient independent of the nuisance scalar and the degree bound \(8\sigma+12<q-2\) work from \(q=243\) onward. Use the cubic test \(z^3=z+1\) at \(q=27\). The last points are determined by intersections of the fixed sets already obtained. Thus the comparison uses the faithful actions, not just their orders.

7. [R7](07-model.md) proves the local input on the actual model. Its proof through §4 has no call to uniqueness. Apply the trivial-field analysis to that model, then compare the two actions in R6. This reverses no classification implication. The calculation on the fixed group is detailed below.

## R5. Independent arithmetic replay

The elimination before the bounded check is necessary. Testing a fixed range of fields alone would not prove the result. The two minors in R5 §1 give the common-root test even if a leading coefficient vanishes. Multiplying by all nine factors deals with \(u\in\mathbf F_3\), at a cost of at most 51 in the degree. After removing the power of \(Y\), the four-step recurrence puts \(Y^{16}\) in the shifted polynomial. Specialization at \(Z_4=-1/Z_3^2\) preserves a nonzero constant term by independence of the other variables and distinct powers of \(Z_3\). A padded resultant is triangular at this specialization. In particular one must retain the leading coefficient of the unshifted argument, which is independent of \(Z_4\). The factor for \(z=-1\) is added explicitly. The resulting bound is \(47\cdot507^2+1=12081304<3^{15}\).

In the digit test the block starting at zero prevents any final block from wrapping into the first. Distinct monomials thus remain distinct with degree at most \(3^f-1\). Choosing a least length and using a second shorter relation gives an integer multiple of \(f\) bounded by \(7\cdot39+6\cdot14=357\). If it were zero the new numerator would be smaller than the old one, contrary to minimality. Relations of length two with even numerator can first be divided by two since \(f\) is odd. A least failure satisfies the target congruence on every proper subfield of degree greater than one. In particular the prescribed even exponent restricts correctly, since the gcd with \(\sigma+1\) in such a multiplicative group is two and the reduced modulus divided by two is odd.

I ran [the original replay](exponent.py) and a second [integer replay](independent.py) against [the same recorded witnesses](witnesses.json). From this directory the latter needs only Python 3.10 or later.

~~~text
python -B -X utf8 independent.py
nonvanishing 181
field tests 71 exclusions 1153
independent replay OK
~~~

* The second replay builds the small fields from digit addition and a single generator cycle, then computes the four numerator-denominator pairs by direct powers and the determinant of a symmetric Bézout matrix. Its sign is the opposite of the resultant in R5. It multiplies by the nine **unsquared** linear factors and tests a single gcd against the binomial. The unit in that binomial comes from \(\prod C_i^{(-2)^{\ell-1-i}}\), valid since every \(C_i\) was first tested nonzero. This checks the same nonvanishing by a different expression from the first replay. All 181 triples occur once. The original replay gave counts \(120,45,12,3,1\) at auxiliary degrees \(3,4,5,6,7\).
* The candidate list in the second replay loops through all odd \(f\) in the bound, tests every proper divisor and the necessary distances directly, and does not use a factorization table. Its 1,153 pairs have maximum \(f=337\). The 71 moduli are checked by exponentiation of the residue of \(X\) to \(3^f\). A nonzero obstruction residue suffices because each checked modulus divides the square-free split polynomial \(X^{3^f}-X\) over the target field.
* The second replay uses exact integer multiplication with 24 bits per coefficient. An input digit is \(0,1,2\). A sum of weighted products entering reduction has each digit at most \(16\cdot357+2\). The two substitutions of \(X^f=a(X)\) suffice since \(\deg a\le f/2\) and the incoming degree is at most \(2f-2\). Each substitution multiplies the bound by at most \(1+5\cdot2=11\). Hence no carry reaches the next digit. Splitting each digit at \(12,6,4,2,2,2,2\) bits in succession and summing the two pieces is valid modulo three since the split widths are even. The consecutive upper bounds are \(8190,190,26,9,5,4,3\), with the final bound checked on \(0,\ldots,4\). Subtracting three at digits whose two low bits are both set gives the canonical digits. These are bounds on finite integer operations, independent of the speed or multiplication algorithm in the host interpreter.
* Independent negative checks reject \(X^3-1\) as a modulus and reject the specialization \((2,1,+1)\) with input digits \(3,4\) in degree three. Actual target exponents give zero residue at \(f=3,5,7,9,11\). The first replay also exercises removal of a required witness. Both completed with return code zero.

## The model and the exact output

I compared [v2 lines 4260–4349](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4260-L4349) and the G2 entry of [the coefficient file](../../../B4/data/half-certificate.json) with R7. The short positive entry \(2c\) at row 2, column 3 and the quadratic entry at row 2, column 4 use zero-based indices. The short negative letter reverses both indices. In the alternating-matrix quotient \(06+24\) maps to \(-e_3\) and \(15+24\) to \(e_3\). In particular the readout at coordinate 3 is \(15-06\). Expanding \(34\) and \(16\) gives the two terms of the \(K\)-row in R7 (2). Reversal on the exterior square induces \(-J\), so the negative exponents follow from the positive calculation. The resulting powers are \(3,1\) in order. On the finite field, \(\tau^{2a+1}\)-fixity is exactly \(\tau(g)=g^{[3^{a+1}]}\).

The model-side dependencies are [RootMatrices](../../outer/RootMatrices.md) for the split words and fixed-dimensional root strings, [IntegralSaturation](../../outer/IntegralSaturation.md) for the **prime-field** word identities, and [FixedCells](../../outer/FixedCells.md) up to the two-cell and derived group calculation. One must use the prime-field branch in dimension seven. Unique split coordinates are needed to count fixed points in each cell. The successive exchanged layers each give \(q\) coordinates and the torus gives \(q-1\). For the centralizer, the two root pairs at \(s+l,3s+l\) commute by the root grading before reduction, have common central involution via coroot coordinates \((1,3),(1,1)\), and are exchanged. The fixed diagonal product \(aF_*(a)\) has precisely this central kernel. Its image misses \(t\), giving the direct product of order \(q(q^2-1)\) counted by the cells. The positive group is nonabelian by the height-two term even when \(a=1\). If the perfect transitive derived subgroup of the model had index two, [III.8](../../../RankTwo/08-four-recognition.tex) would apply to its Sylow four. The resulting odd-parameter projective group has abelian Sylow three-subgroups in either characteristic, contradicting that positive group.

Consequently the fixed group equals its derived group and has trivial center. In [v2 lines 446–495](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L495) the row is 14 with zero-based numbering. The required index is \((14,0,3,f)\), the tag is 2, and \(q\le |G|\) by the order computation. Conjugating the two faithful actions yields a list of all image labels, preserving products. Alternatively the first valid list can be taken by a search of size at most \(|G|^{|G|}\). This last step also fixes labeling conventions.

## Versions

SHA-256 of the files at review. The first block is in the parent directory, the second in this directory. Remaining files are the linked auxiliary papers, coefficient data and projection lemmas.

~~~text
01-eight.md EF2B133988ED69518645296A0A063EFB2B82E1A765F7E6B38CB87545890ACA70
02-columns.md 64459642318E6F6E3F5B6B4CDFDECC17366EC8C0F66415B0E70437C3A3FC987F
03-short.md DB856A54A61F9F75765DDD01CD8C6B020F83A8F360718F98C2268B24F978D791
04-seven.md 720F2C0F43F059C84ADB79D4C3CAD3A8E26188A1F8361AABB9CE10E90D34C630
05-moving.md CB4942E83749BBC8A0E6533F50B4E6CBE499DBBA385E98325F7EF951FD7210F7
06-subfield.md 2B8E6D8A5C98F86FD89473CE3DC89CBD9A2F89154C0A4E82F543CF926A57CEBC
07-rotation.md 46811C0B9E46E5FFC3DBEFD3BB0824594C441DFC6D463D399705320B7D0A2EED
08-characteristic.md 2D8E22B93E5DC5AED276E4306C34FDC3051AFF8A9CF79154637468F67A1ECFE0
09-descent.md 188A3986F3C68093124A499AB580037B483CE58AEBC7976D53D12E66EB9EA542
10-hall.md BFF2DA75BDBA7055243B6AD0EA66ED78C537C00C87FD0A66E07C2365C5839A17
11-order.md 77471FB7EB62D20D0811A6927FF33966414C29B29B910F0720DC2EF3B4150183
12-free.md DD68193797BD2C0346F5982AEF31664C5F231B49740A5AC007142294A90928F4
13-all-short.md 3FA696BC6C7926F96A6E1C0A06F6B5720C3F8BCC741F3CD4CA00934B382B7963
16-fixed.md 2C77B7DA943B50633576F91982E3DC6931AB27A87BEB465F794B0ED2989D85F7
17-normalizer.md 5C78476F4252D0B0D5618CE41B9AC12492EA086B0AF4689BB52879C44716FD5B
18-fusion.md A11E95B951E8C6BCD2A567076F2A8B6C83B5DC9F36759BA75F919E12F160E7DC
19-rank-two.md 74ACAACE3336FC8DCDC15A7A7AD5F803C9EB1F5962CCF5B9127849773B1841BC
20-five.md 7E9EEECC148D52B2DEC3B721703CDD411AFB3C6AB066DF67513B4D203AF012B1

01-action.md 4238F8E62B397533AB4B7B9EE9819D700BDF7ECE58B1BFD15D4201ACD1A6FA80
02-centralizer.md BBAE1DAF86EDF9DBD2183FCB1A20416D86C1F41E1C821A08A580EFFE80C95C89
03-law.md 70151989F1FBB76B849428433FA4635347F07261A0BAC02D0ABC164004120DED
04-thompson.md E67FE27D4178304136F8FE2B504F651D9E2793B07BC2E9E0321B63B839B8FB50
05-exponent.md 79AB209621B17949B1DF8C21A8ACF18053F7FC10D02F80E35365E9660BB809AA
06-uniqueness.md B1FE0904FF414B9567D8EB420199488118972D8F0FBDF2607B1BA6088E1F1A4F
07-model.md F6E2D54721AE863E4A457CEFC1F6DDD4D58822293A8002C5B97DCDFFFD7145D8
exponent.py 3265C08F61A242D3CFFE32E29962ED035FB1B74C5B9B2CC12B882316CE03D039
independent.py ADC50CC8F54CD94FCA102F39629BD3C016EB8881BE282018393E3B38B59F56F1
witnesses.json 552FB0AECD07D4F694F78319FBA94B59A66EE218313115AA5CD62885F3BF3B38

RootMatrices.md 4F5268F324E12A02DF15EA31E16E3B484B4F4F865D2684F58626C2597B009B25
IntegralSaturation.md 29425CEA500588C7096BC4277D4D07915D3EF9D2FF77015D223C9B0A0C30B617
FixedCells.md F50C649BEA3354E777E5351FF74B1832357EF52818C17E2FA557DF7335C88ED7
JankoModule.md 1742F13B9E2A9111B050A40F49F4AAC5CFC0F3A82F1685783C94E1A2DA1BF3C0
JankoOrder.md A43400D560FE88B23D9BF286A37B437C876BC0706739E15354C9C77CA1EC29A7
DefectLine.md F1E7286DD0FC24CA98788EE56529F08B8BA9D0D1D5A8C2F1FCE0F195A56A87A4
half-certificate.json 95A23847D17EC0A7E354429C29DE481523B7DF120BAF4F2513C40BC1FF0EC7D0
02-projections.tex 0C227286ED2D16418BD52BE95ACE8C41CEF1616FC026655042360DA0C3FE71B0
~~~
