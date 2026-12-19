# Audit of the determinant and field arguments

## 1. Result and boundaries

This continues [28](28-review.md). Put $H_a=C_G(a)$, $O_a=O_{2'}(H_a)$ and $X_a=H_a/O_a$ for involutions in a finite nonabelian simple group $G$. In the field case assume exactly [32 (1)](32-field.md). In particular $L\cong\operatorname{PSL}_2(q)$ is normal in $X_t$, $q$ odd, $C_{X_t}(L)=\langle tO_t\rangle$ and the field projection is even. The argument permits a nontrivial odd kernel at each step. It also applies to an actual normal simple factor of $H_t$ whose centralizer in $H_t$ has two-part two.

* For odd field image and even determinant, the large dihedral case is impossible by 29–31. It needs no maximum assumption.
* For even field image write $q=r^2$, $m=(q-1)_2/2=(r-\eta)_2$, $\eta\in\{1,-1\}$ congruent to $r$ modulo four. If $m=4$, [PF](../balance/PureFour.md) and [H](../balance/HS.md) give the sole possibility $q=9$, full determinant, $O_t=1$ and $G$ the group of tag three at index nine. This argument too needs no maximum or hypothesis on the proper simple sections.
* At $m\ge8$ the paired alternatives are excluded directly. In the single alternative the present route assumes $|L|$ maximal among the simple component quotient orders in all $X_a$, and a catalogue witness on the resulting proper simple section. The maximum is used in 34 §4 and 39 §3. No tie-breaker or induction of a maximum into a smaller group is assumed. Alternating and Lie rows are excluded by 35 §1, 39 §3, 40 and the three outer-action notes listed below. At the literal sporadic rows [45](45-orders.md) directly excludes $0$–$12$, $15$–$17$, $22$, $23$. For $13,14,18,19,20,21,24,25$ the exclusion at this point is conditional on the specific numerical input of 45 §2. This replaces the stronger table comparison in 35 §2. In particular the maximum alone does not supply the missing order comparisons.

The first two conclusions do not use the third. The audit below records a mathematical check and its limitations. Recognition of the nine-letter index in the full case uses the separate H proof and its input comparisons. There is no claim of having run or reviewed every recognition computation in that proof here.

## 2. Local descent

**29–31.** The split and nonsplit lifts have to be considered separately before using a product of a central involution and a dihedral group. The normal four used in 30 need not be normal under all conjugates of an involution centralizer. In 31 the relevant labels have full centralizer order in the Sylow group at the time of transfer, and the conjugation comparison retains this order. This test would fail with a dihedral factor of order eight. The normalizer calculations of 30 are retained for other consumers.

**32–33.** A field projection does not by itself give an involutory lift. The proof isolates the pure field involution and permits nonsplit behavior at a longer field generator or at a determinant lift. In a Sylow subgroup at $t$, with $D=\langle p,s\rangle$ the dihedral subgroup of order $2m$ and $z=p^{m/2}$, the four-dimensional elementary abelian subgroups generate the common $J=D\times\langle t,h\rangle$. Here $h$ is a field involution centralizing $D$. In the two reflection parities one must use $h$ and $hz$ respectively to obtain the smaller-field simple groups containing the specified fours. Comparing the full normalizer orbits on the elementary subgroups is essential. The three rows in 33 are label sets, not a claim that the stabilizer of a single elementary subgroup accounts for all conjugacies.

**34–35.** In rows I and II the fixed-group comparison takes place in the quotient by the further central involution. Lifting coset centralizers through that involution can cost an index two. Here the particular nonconjugacy at the field point prevents the loss. In a minimal normal subgroup every involutory fixed group is even by parity, and projecting to the common simple section rules out two distinct supporting orbits. In 34 §4 a simple factor after the central quotient corresponds to a component before it by taking the terminal derived subgroup of its inverse image. The smaller-field argument for an inner involution under odd field action uses the solved odd-field and elementary-eight cases only. One can avoid using the resulting additional restriction altogether by 45. In particular the numerical test in 45 never inducts on a comparable simple section of unknown maximality.

**36–37.** When the supporting factors are interchanged, the perfect lifts and their central kernels matter. In the simple-pair analysis of 37 §1, a representative inducing simultaneous determinant actions might interchange the two factors. Multiplication by the swapping involution repairs the action on the pair but can change a label calculation. This was an actual omission in the initial version. The revised argument tracks the outer reflection lifts before assigning their parities, separating the two cases by the determinant-action ambiguity. The subsequent square calculations and the characteristic subgroup used in normalizer growth were checked with both dihedral orders, including $m=4$. The difference subgroup of a translated four is invariant even when individual points are moved.

**38.** A regular cyclic order-four group on the four labels in $Z(J)$ does not give all translations. Section 2 treats this case separately. Under transitivity of the action on eight labels the pure-field stabilizer controls the Sylow order in the intersection. In particular the whole field image cannot be substituted when only the pure half occurs.

**39–40.** The support theorem used here is [LocalTransfer](../outer/LocalTransfer.md). In this case a relabelling in a four-space can multiply members of its four by the central involution. Such shifts vanish on the simple component quotient, but one must allow $[F:F_1]=2$ on the fixed subgroup. The smaller kernel bound for outer $x$ is used only where established. I checked the changed hypothesis in [LineCentralizers](../outer/LineCentralizers.md) against $|O_2(F)|\le4$, including the larger unipotent radical for the nonalternating form. The order argument comes from [LineBounds](../outer/LineBounds.md). The two small Lie exceptions at $r=5,7$ require the extra lift conditions. [SevenLine](../outer/SevenLine.md) supplies those exclusions for 34. In the seven calculation in 40 the center of a single supporting component need not initially be cyclic. The projective involution tests use the actual intersection $F_1$ before passing to the larger $F$. The graph-field test requires checking the possible index four in addition to the index two test. Both were checked before the final Sylow comparison.

**41.** Section 2 now counts the two-part $d_0$ of the *pure* field subgroup. A cyclic determinant twist may have entire field projection of order twice that two-part at two. In particular using the latter order unconditionally would give a false fixed-group count. The correction applies at the conjugate label as well. Controlling preservation of the two component coordinates and the two possible positions of the central four is necessary before the displacement test.

## 3. Paired alternatives and fixed calculations

**42 and the shorter local route.** Sections 2–4 of [42](42-four.md) give local identities reused by PF. The common identities have to precede any use of a paired centralizer specific to 42. I checked the group laws, cyclic case and residual enlargements in PF and [PureAxis](../balance/PureAxis.md). In an earlier mixed-twist proof a missing square term made a claimed inconsistency into an identity. In the attempted shorter repair the square of the acting element could still shift the second generator by the central involution. The present proof [PureMixed](../balance/PureMixed.md) keeps the full eight-element automorphism quotient. I checked the choice of the representative called $b$ there, the order in its commutator, and the allowed lift adjustments. The replay of the three field scripts passed, including the eight order-$1024$ groups and sixteen order-$2048$ tests per group in the repaired mixed case. For the determinant branch I also checked [HSPure](../balance/HSPure.md), including the transvection with nontrivial square. The other steps giving the recognition at nine are supplied by H.

**43 and the three tori.** The arguments with $m\ge8$ start only after both the single and the simple-pair alternatives have been disposed of at the relevant points. Under the remaining double-pair hypothesis, [ThreeTori](../outer/ThreeTori.md) constructs three rotations $v_c,v_d,v_z$ with half-turns $c,d,z$, where $d=cz$. Their only relation beyond the cyclic orders is the product of these three half-turns. I checked the rotation identifications conjugating one component at a time, the passage through the common odd kernel, the control of the central kernel by its involution centralizer, and the odd exponents acting on the rotations. The distinction between the even-sum torus $T^+$, the torus $T$ and its possible abelian extension $D=C_W(T^+)$ affects both order and parity. The pure-field transfer in 43 requires $D=T$. The field change may shift a chosen reflection by an even rotation; its parity is unchanged. The proof of the ambient Sylow assertion uses 31 with the strict excess of the candidate subgroup order over the largest centralizer order of a label, rather than simply inferring Sylow order from the embedding in a normalizer.

**44.** The total determinant at a point is the sum of the two determinant bits. Its comparison with a transported value uses a common point of the two planes. Preservation of the full plane by a normalizer element fixing one point follows from the order-two subgroup intersections on the component product. It is unnecessary to claim that the whole normalizer fixes the point. The transfers on abelian subgroups discard an orbit only with the stated cycle-length or cyclic-quotient condition. For the larger abelian extension I also checked [LongTransfer §§1–5](../outer/LongTransfer.md), in particular the order bound on nearly maximal abelian subgroups and the boundary $m=8$ with scalar order two. For the last field transfer in 44 the quotient exponent bound is used before inferring membership in $T$. In scalar order two an exterior element of order four can square into $tT$ instead. The determinant parity there puts that involution in the label class, which cannot contain a transported half-turn. Thus this exception contributes nothing on the long cycles.

**45.** I checked the prime-power enumeration and the product of the J4 order and index bound, including the distinction between an exact order and a divisor. For M12 I enumerated the $95040$ permutations, the two order-four classes and the four possible third images of the generating triple. For the order-five argument I checked the five fixed points on the literal degree-$8330$ image and the induced three-cycle. I tested the truncated stabilizer lists in the three binary rows and the two closed orbits in dimension $248$. The latter outputs were $1024$ and $59049$; the five word orders were $7,10,13,19,31$. The bound in 45 §5 uses a minimal lift and a potential noncentral Frattini kernel. Treating a simple section as a faithful subgroup without this argument would be invalid. No positive external assignment was assumed in these four binary calculations after the indicated relator tests.

The group arguments use subgroup masks, power calculations and Sylow matching on the input tables, finite field extensions bounded by the exponents tested, and enumerations on explicit fixed instances. The finite tests are mathematical checks with their displayed caps. This is a paper argument, with the still required numerical hypotheses in §1.

## 4. Source versions

SHA-256 of the local files at this audit, in projective, outer and balance respectively. The ledger covers the portions described above.

~~~text
29-diagonal.md  AA60B178ECC03AC8AC95EE1519113B4D56EB744C070F3C8F27EBF49F79B62818
30-four.md  3CB397F98DB26BBAF9CFEDB4A42999D90A2C35ACE72E2815922B7ADF84E005B5
31-transfer.md  45348CD895A2529528F8B521494CF458D25FD84AAC358F4F664A7A049F7C717B
32-field.md  8D617F53323FB73BFC4F1C9946E07E42473F733987895CDD8ED7989D486302F5
33-fours.md  7ED8DF733F21996CDED03BD06350C1876EC45BF76C55F4EF39F4FD217E173743
34-descent.md  6205BDE92B6AD38AAE7149480BC5DA3D58F535912947D72E465A93213617325A
35-sections.md  19D4AD5AAD135D653BDBEA8748ACB581CE008A012616FCBAC8CF47D784981ADE
36-pair.md  B8DCA7D4800B70A33047E1F2067CFA2E0F7A97CACBE8FBE6A334330CEA8939E5
37-split-pair.md  DC426DA102B980CB2C05919707DC0511696514A08454D729FADDBF4DF912E7F8
38-eight-labels.md  E5E802F7A1C82D4AD5036F9CC66B3866A527A7F00280414976F914EA31DCC648
39-support.md  350E10F952D2FFCD94DBE227717B2F78B574A471186DF8885982E18009A5A162
40-seven.md  C6E85B9E7B6AD7100464D1859B7B62061B6EF91C5A0176141047933BB4B6053B
41-split.md  1ED500988474830F3761E842D2A73B3A5FB2594BBC2787F5F51E82EB48CD6BEB
42-four.md  942AF178C93C2ECD6E10A2C747FF1DC1D17484D8E028851341ECC95942EAA526
43-parity.md  4104BE68928E1A1F51EFAC7B99D81626350CA22868538EE71950127313C7E9ED
44-determinant.md  29D8811FBF1DE4AAA0E135F2240A2698B7D7F22899940DE4CD894731EBBB023B
45-orders.md  156F9459133CE0EFBEE30BBA990EB8D26AFBBDFA83314B5668F9FB3BC16FC22D
LineBounds.md  CFE292ACB88F95BCA301BBB18022144E8B1B85B089FB489C0AB5CA5D2FBA6DFB
LineCentralizers.md  2085204DD1BBD97E312DD74E9575D34A991FD7B8FEC288D0916A078609EA1A3E
LocalTransfer.md  A906EEA43FDBB0461B3395C69DDAAFF3987D4FD2BE4804ACED995EA890907388
LongTransfer.md  553E6446903191488FAADE215117264A95D15E277E2B09A72C9039AFDB944368
SevenLine.md  4F3A76C49D5B26EE73F53A2C445424123771AD8CC80B7F62CECB04684BEED0EA
ThreeTori.md  31059DE54BD0FFD255D637269BEC41DF7267F8516D7CFF7BC80754C80538A6FE
field_axis.py  EF4834F430A324AB469CB22F55969EC7343E4AACEBD499692F3D736C103227F0
field_four.py  27074A15401897288BBC2C5116577D64323E772E0F51D33BD11430DF4BEF8610
field_mixed.py  90756A7EECCC8EC814677D86BECA25B28EDDBB555E09F39BBC866FB4040ECAC5
hs_fusion.py  1660BD62D544EC6B96E582D8CF293E7E1D2DD61AF14ED8CC25378AF5E16E2A47
HS.md  6FA5E58CF2F8240F421D52881D1EA3191716162DB50AA92BBB793C3C5F61D10E
HSPure.md  328571C10FC483209B9A660AB94EB38F4266ADF9D0D8AF68FCE5355754AE2F6A
PureAxis.md  F70785898C694AF158E6E86F37FA9CD6B5FB8FB49DA39E8E1E1A5F42AA44A296
PureFour.md  BDD41773F4784E58940D60C04AB26FF9BC65D38FCE7D68988FCC05E85A425F49
PureMixed.md  2315B166AD1E96E63B22555E8477DBFF39750781701DFBD31EB7BDBA281EAB05
~~~

