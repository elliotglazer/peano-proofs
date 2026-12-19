# Replaying the B6 finite checks

Run these from the workspace root. The scripts use Node's built-in strict assertions and need no package installation. All completed successfully on Node v24.22.3. These are consistency checks and small examples. No script verifies the general deductions in the paper notes.

~~~powershell
node outputs/B6/locals.mjs
node outputs/B6/translate.mjs
node outputs/B6/modules.mjs
node outputs/B6/blocks.mjs
node outputs/B6/oddlinear.mjs
node outputs/B6/production.mjs
node outputs/B6/exceptional.mjs
node outputs/B6/special.mjs
node outputs/B6/octagon.mjs
~~~

## 1. Group checks

[locals.mjs](locals.mjs) enumerates the generated permutation groups and the indicated subgroups.

| Group | Observed values | Purpose |
| --- | --- | --- |
| Native $M_{11}$ on eleven letters | Order 7920, 2-rank 2, one maximal 2-local of order 48 through the Sylow, maximal intersection 2-part 4 | The rank assumption in [Unique.md](Unique.md) is material. The escaping normalizer has order 24 with quotient pair of orders 2 and 6. |
| $M_{11}$ local group | $\lvert J\rvert=24$, $\lvert S\rvert=8$, $\lvert P\rvert=4$, $(n,\ell)=(3,2)$ | The shifted intersections and commutator bounds of [Dihedral.md](Dihedral.md). |
| Duality of pairs and perfect matchings on six letters | Ambient order 1440, $\lvert J\rvert=48$, $\lvert S\rvert=16$, $\lvert P\rvert=8$, $(n,\ell)=(4,3)$ | The next possible shifted-intersection sizes, in a group without the simple-group hypothesis. The duality is built from the six partitions of all fifteen pairs into five matchings. |
| $S_4\wr C_2$ on eight letters | Order 1152, $\lvert S\rvert=128$, $\lvert D(S)\rvert=64$, images of the four largest elementary subgroups have sizes $1,2,2,4$ | The local double-block model of [Production.md](Production.md). The explicit involutory automorphism exchanges the two fours in each dihedral factor. |
| Same double-block model | Four subgroups of the base are simultaneously normal in the base and invariant under the chosen automorphism and the opposite $A_4$. All commute with its 3-cycle. | The last intersection test of [Double.md](Double.md) with trivial $D=C_J(L)$. This does not assume a simple completion. |
| $\mathrm{GL}_3(2)$ | Order 168, two maximal 2-locals of order 24, each with 2-core order 4 and trivial terminal derived subgroup | An example with several maximal 2-locals. |
| $\mathrm{GL}_4(2)$ | Order 20160, one maximal 2-local of order 576 with core order 16 and trivial terminal derived subgroup, two perfect maximal 2-locals of order 1344 with core order 8 and nontrivial action on its central involutions | The perfect residual and action calculations in [B6.md](B6.md), §4. This checks those quantities on the maximal locals through a fixed Sylow. |
| Odd central products for $p=3,5$ | Order $p^4$, largest elementary order $p^2$, elementary quotient order $p^3$ | Sharpness of the odd sectional-rank estimate. |

For the maximal 2-local count, any entire normalizer through $T$ normalizes a nontrivial 2-subgroup contained in $T$, since its product with $T$ is a 2-group. Thus enumeration of the $T$-normal subgroups suffices, and inclusion is compared among all the resulting normalizers.

## 2. The obstruction when translates stay inside

[translate.mjs](translate.mjs) constructs $H_0=(C_4)^2\rtimes S_3$ using the coordinate-sum-zero plane over $\mathbb Z/4$, and a Sylow group $S_0$ of order 32. Put $H=H_0\times S_0$ of order 3072 with Sylow $B=S_0^2$ of order 1024 and 2-core of order 512. The four in the first coordinate lies in the characteristic subgroup $\Omega_1 Z(\Phi(B))$ of order sixteen, contained in that 2-core and normal in $H$. Thus the no-characteristic-subgroup hypothesis of [Translate.md](Translate.md) fails here, as required for an example in which every translate stays inside. The two labels interchanged by the coordinate swap have distinct $Y_i,Y_j$. The script checks their common hull and the replacement and double-transport calculations for all six largest elementary subgroups outside the first core.

## 3. Module checks

[modules.mjs](modules.mjs) uses binary polynomial fields of orders 4, 8, 16 and 64. It tests Frobenius displacement lengths, and for nontrivial 2-power field automorphisms tests the fixed symmetric displacements and the full column groups of [Critical.md](Critical.md) and [Quadratic.md](Quadratic.md).

| Field order | Automorphism order | Fixed symmetric matrices | Full columns | Elements per column |
| --- | --- | --- | --- | --- |
| 4 | 2 | 8 | 7 | 4 |
| 16 | 2 | 64 | 21 | 16 |
| 16 | 4 | 8 | 7 | 4 |
| 64 | 2 | 512 | 73 | 64 |

There is also a group of order 256 with law
$$
   (x,y,w)(a,b,c)=(x+a,y+b,w+c+x\otimes b)
$$
for $x,y\in\mathbb F_2^2$, $w\in\mathbb F_2^2\otimes\mathbb F_2^2$. The two subgroups given by $x=0$ and $y=0$ have order 64 and commutator of order 16. Using the two rows or the two columns of the tensor to supply coordinates over $\mathbb F_4$ yields opposite images of order four, each commuting with componentwise Frobenius. The script checks associativity on every triple and both actions. This shows that the exceptional numerical bounds at the end of Critical.md can be realized at the level of mutual actions alone. The extra copies used in Quadratic.md give additional restrictions. There is no claim that this group satisfies the pushing-up hypotheses.

## 4. Blocks, Sylow groups and fusion

[blocks.mjs](blocks.mjs) enumerates the seven nonidentity elementary 2-subgroups of $S_4$ normalized by the regular four. Exactly the three groups of disjoint transpositions pass both the quadratic and fixed-index tests on the deleted module. The opposite triple gives the required even-weight four and the cycle with the dihedral subgroup generates $S_5$, checking the calculations of [Blocks.md](Blocks.md).

For $q=4,8,16,64$ the script checks (21) with one coordinate projection $\phi$ of each possible rank. It enumerates the independent scalar pairs in the two-axis case and tests the exceptional additive graph in [Fusion.md](Fusion.md), §1. Only $q=4$ passes, and the centralizer polynomial for that field is checked for every $c\ne0,d$.

The script constructs both group laws of [Natural.md](Natural.md) for $q=4,8,16$. Each map is checked on the multiplication of every element by each binary generator. The center, squares, fixed elements, coset involutions and their $R$-conjugacy orbit are checked by enumeration. The following are the observed pairs of centralizer and involution counts.

| $q$ | $\lvert R\rvert$ | Linear interchange | Field involution | Twisted interchange |
| --- | --- | --- | --- | --- |
| 4 | 64 | 4, 16 | 8, 8 | 8, 8 |
| 8 | 512 | 8, 64 | | |
| 16 | 4096 | 16, 256 | 64, 64 | 64, 64 |

For the two-axis shape the graph map has order $2n_2$. The field involution has counts 16, 16 at $q=4$ and 256, 256 at $q=16$. At $q=8$ the axis-interchanging involution has counts 64, 64. These checks use explicit automorphisms and do not assume any simple completion.

## 5. Primitive socle calculations

[oddlinear.mjs](oddlinear.mjs) constructs fractional linear permutations over the fields of order 7, 9 and 11, and adds Frobenius for the nine-element field. It finds the five pairs of overgroups in [OddLinear.md](OddLinear.md), §4 by closing explicit generating sets, verifies the interchange of the two inner fours at 7 and 9 and checks the absence of involutions in the mixed outer class at 9. It also verifies the subgroup of order 60 at 9 used for the alternating group of degree six.

[production.mjs](production.mjs) checks the prime powers from [PairedProduction.md](PairedProduction.md), §1 for $1\le n\le32$, including the order-six action on ninth roots of unity for $n=3$. It verifies the three closure sizes of 168 for the identification in [EvenThree.md](EvenThree.md), and then the digit rank bounds of [ThreeModules.md](ThreeModules.md) through $n=7$. For the linear and unitary cases at $q=4,8$ the full tensor orbit matrices in ThreeModules.md, §3 have respective sizes $64$ and $512$ and both are nonsingular in each case. Their indicated coordinate sums equal one. For [EvenFour.md](EvenFour.md) the script checks the symplectic exterior action in dimension four, finds 111 and 959 involutions in the two Sylow groups at $q=4,8$, and checks both full tensor column sums. It computes rank 256 at $q=4$ only.

[exceptional.mjs](exceptional.mjs) reconstructs the seven integral tables of [Exceptional.md](Exceptional.md), including graph permutations, isolated entries and characteristic-two rotations. The function rootData in the same script checks [RankTwo.md](RankTwo.md) using 120 and 528 ordered root pairs, with Weyl orders 12 and 192 and fixed Weyl orders 12 and 12. The function smallSylow constructs 4096 distinct positive products in each of $G_2(4)$ and $\,{}^3D_4(2)$. It finds 256 products on the four derived coordinates in each case and checks that commutators of the binary generators generate this subgroup, which they normalize. The center orders of the Sylow and derived groups are $(4,16)$ and $(2,4)$ respectively. It verifies the two indicated normalizer actions by conjugation. These field checks supplement the universal coefficient identities.

## 6. The four special rows

[half-data.json](half-data.json) contains the coefficient and weight lists for the three charts in [the audit table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/lie/half/half-certificate.json), with the intertwining bases omitted. The two scripts in this section read this local extract. The paper notes use the specified endomorphism on generators proved in v2 §23.

[special.mjs](special.mjs) checks the two smallest allowed fields for [Special.md](Special.md), with the polynomial $x^3-x-1$ at both primes. Over eight elements it verifies the fixed equations, all products in the positive group, the diagonal actions and three products of involutions of order 13. Over 27 elements it checks the longest-element interchange, action on all 26 torus elements, scalar order 13, the full additive subgroup law and the indicated nine coefficient evaluations.

[octagon.mjs](octagon.mjs) checks [Octagon.md](Octagon.md) in both binary models. The ordinary root counts are 8 and 48, ordered pair counts 48 and 2208, Weyl orders 8 and 1152, and fixed Weyl orders 2 and 16. At two the folded 26-dimensional generators give 4096 positive elements and 8775 flags. Their 16 orbit sizes are computed directly and compared with the inversion sets. The subgroup in the derived group generated by conjugate generator differences and commutators has order 2048 and 18 flag orbits in this calculation.
