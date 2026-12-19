# Ordinary inputs and arithmetic for the large local notes

[X1–X6](LargeLocal.md) and [Y1–Y5](BabyD.md) record additional working proofs conditional on the following fixed inputs. The original projective estimates use none of these additions.

* **LX1.** For X1–X3 use Ivanov 1999 as in [O2](Orders.md), pp. 427–431, Figure 11 and Lemma 3.8, for the antipodal lift, product labels, valency via long triangles and Monster stabilizers. A. A. Ivanov, [A geometric characterization of Fischer's Baby Monster](https://link.springer.com/content/pdf/10.1023%2FA%3A1022433314190.pdf), J. Algebraic Combin. **1** (1992), 45–69, §7 pp. 61–62 before Lemma 7.1, supplies the five orbitals and stabilizers. The last product is $2C$ by the notation immediately below. The perfect $2\cdot{}^2E_6(2)$ uses the ordinary graph-field fold on the simple quotient and [Crossing](../../HighRank/outer/Crossing.md), §§1–2.
* **LX2.** R. L. Griess Jr., [The Friendly Giant](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46608/222_2005_Article_BF01389186.pdf), Invent. Math. **69** (1982), 1–102, Lemma 2.40(b) pp. 26–27 for the four centralizer shapes, applied to the transpositions in LX1. The orders of the last two are $8|F_4(2)|$ and $2^{26}|\Omega_8^+(2)|$. For X4, X6 use Corollary 2.30, Lemma 2.41, §4 pp. 28–29 and §12, especially the fusion in the proof of Lemma 12.5 and the generating pair in Proposition 12.6. X6 avoids the width-twelve criterion in Lemma 2.16. The reference attached there points to a different-width title and the provenance of the early order argument remains uncertain.
* **LX3.** J. Müller, [On the Action of the Sporadic Simple Baby Monster Group on its Conjugacy Class 2B](https://doi.org/10.1112/S1461157000000504), LMS J. Comput. Math. **11** (2008), Table 1 and §§4.1–4.4. The corrected $4G$ length is $470060236800$. Use the actual orbit lengths, with $2B$ split into two, for X2, X4 and Y3.
* **LX4.** D. M. Musyoka, A. L. Prins, L. N. Njuguna and L. Chikamai, [The character table of a subgroup $2^{16}:Sp_8(2)$ of $E_6(2)$](https://www.scielo.cl/pdf/proy/v43n6/0716-0917-proy-43-06-1389.pdf), Proyecciones **43** (2024), 1389–1411, p. 1390, displays for the maximal subgroup of $B$ and quotient by the center of its normal 2-subgroup. Use only the shape in Y1. Y2–Y5 avoid the separate assertion of character-table equality. The digit string for the order in the extracted text differs from the factored expression. Direct multiplication gives $3104939232460800$ for the quotient.
* **LX5.** T. Gannon, [Moonshine beyond the Monster](https://doi.org/10.1017/9781009401548.008), Cambridge University Press, ch. 7, pp. 403–405 and §7.3.6 p. 430, for orders, centralizers and the explicit two-class statement. Use only the fixed Monster of Griess. See also Griess p. 87. The two-class assertion is published as a fact there and in Gannon. This note does not reconstruct a proof from Griess's unpublished references. No claim about how many simple groups exist is used.
* **LX6.** J. H. Conway and others, [Atlas of Finite Groups](https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf), Clarendon Press, 1985, Conway group $\mathrm{Co}_1$ entry, Leech lattice modulo two and stabilizers of a minimal vector and a frame. They give $\mathrm{Co}_2$ and $2^{11}:M_{24}$. Use indices from the orders and the two nonzero singular orbits of the plus form. The larger length is $8292375$, also by subtraction. The extracted text reads $8282375$, inconsistent with both tests. The invariant Leech norm agrees with the extraspecial norm by LX2. The usual simple orthogonal group $\Omega_8^+(2)$ of index two and $F_4(2)$ are used with their ordinary root conventions. The Y3 parabolic check uses [FixedCells](../../HighRank/outer/FixedCells.md) §§1–4. Missing underlying proofs of ordinary fixed data, including the source history in LX2 and LX5, are separate from the finite implications here. A full corrections audit of these supplementary inputs has not been made.

## Replay

Run `python -B Work/T11/large.py` from the transfer root, with assertions enabled. It checks the orders, orbit sums, all 81 half-orbit and 512 and 256 whole-orbit masks, all four proper maximal parabolic cell sums, and both binary computations in Y3 and Y4. For the cells, reflect the six simple roots to closure, close the permutations on 72 roots by the surviving folded steps, and weight each by two to the number of positive roots it sends negative. The full fixed Weyl group has size 1152.

Observed output and SHA256 of the script

~~~
B on 2A degrees 1 13571955000
nontrivial subdegrees 3968055 2370830336 11174042880 23113728
B on 2B degrees 1 11707448673375
nontrivial subdegrees 93150 7286400 262310400 4196966400 9646899200 470060236800 537211699200 4000762036224 6685301145600
M on 2A degrees 1 97239461142009186000
nontrivial subdegrees 27143910000 11707448673375 2031941058560000 91569524834304000 1102935324621312000 1254793905192960000 30434513446055706624 64353605265653760000
proper maximal parabolic cell sums 16065 105 315 93555
Leech singular orbits 98280 8292375
Sp8, Omega8+, C_B(2D) 47377612800 174182400 11689182992793600
rotation edges and components 32640 1
quadratic orbits 120 136
6A462D03882014AB010C26CAF78AC1FB54D88855C1B344C15119313EAAD06FF9
~~~

Negative tests include the older 4G length, a proper divisor in a toy block test and the disconnected graph on omitting all three mixed rotations. An auxiliary check first had an extra two in the ratio from the order of Fischer's group at 19 to the order of the double cover at 18. It was corrected to a ratio of 31671 and the whole script replayed.
