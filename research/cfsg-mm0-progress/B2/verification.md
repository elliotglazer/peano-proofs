# B2 verification record

The dependency-free programs run locally under Node.js. From this directory use

```text
node verify.mjs
node sections.mjs
node hering.mjs
node recognition.mjs
```

The scripts use only assertions and generate all their input in memory. A failed check exits with an error. [run.txt](run.txt) records the output with Node v24.22.3. The programs are finite checks of specific calculations in the paper proofs. They do not build Lean, check an MM0 derivation or prove the unrestricted statements by enumeration.

## Recognition identities

[recognition.mjs](recognition.mjs) checks the following independently of the generation tests.

* It multiplies pairs of big-cell decompositions and checks all three factors in [cases.md §3](cases.md). The test covers every ordered pair of nonidentity root elements, including a separate check when the product is the identity, at $\mathrm{PSL}_2(4,8,16)$, $\mathrm{Sz}(8,32)$ and $\mathrm{PSU}_3(4,8)$, where the parenthesized lists give field sizes. It also compares the root multiplication law to full matrix products at the smallest size of each family.
* For $q=8,32,128$ it compares both sides of the Suzuki big-cell matrix identities of [suzuki.md (1)–(2)](suzuki.md) for all $q^2-1$ nonidentity inputs, checks injectivity of the product labels and independently compares the last root factor with the action on the reversed column. The Frobenius identity in §3 is checked at every required field entry.
* For $q=4,8,16,32$ it builds the quadratic extension as $F[T]/(T^2+T+d)$, takes all $q^3-1$ nonidentity unitary root matrices, and checks their big-cell decompositions, inversion identities and [charts.md (8)](charts.md). It verifies that all the diagonal entries used in [unitary.md §7](unitary.md) occur.
* It constructs the $q(q^2-1)$ distinct maps of [charts.md](charts.md), checks each is bijective on $q+1$ points, and verifies its change under the reversing involution. For an element of prime order in the actual projective subgroup $W$ it checks that exactly $q+1$ maps are normalized and tests the inverse pair relations and [unitary.md (4)–(5)](unitary.md) at every nonzero field input. At $q=8$ the order-three field action fixes three of the normalized elements.
* For $q=4,8,\ldots,512$ it tests [unitary.md (6)](unitary.md) with $\epsilon=1$, allowing every odd-order field automorphism for $\theta$ and $\tau$ and every nonzero candidate for $\alpha$. Only $\theta=\tau=1,\ \alpha=1$ survives in each field. This search restricts $\epsilon$ in the tests only. The proof uses arbitrary nonzero $\epsilon$ fixed by $\tau$.

**Regression for the right torus factor.** An earlier draft of [cases.md (3)](cases.md) left the final $h(v)$ inverted. To see the error in $\mathrm{PSL}_2(4)$, put $F=\mathbf F_2[a]/(a^2+a+1)$. The additive root labels have $f(x)=g(x)=1/x$ and the scalar induced by $h(x)$ is $x^2$. At $u=1,v=a$ the middle label is $1+1/a=a$. The correct product gives $1\cdot a^2\cdot a^2=a=h(1+a)$ in these scalar coordinates, whereas the inverse factor gives $1$. The test retains this explicit example. It rejects the inverse-factor prediction on four of the six pairs with nonidentity product in this group. The corrected argument of §4 uses $h(X)=h(Y)=h(xs)$ to obtain $h(xs)=h(xs)^2$.

## Model comparisons

[verify.mjs](verify.mjs) checks the following.

| Family | Parameters | What was checked |
|---|---|---|
| Linear | 4, 8, 16, 32, 64 | The involutions swapping the two distinguished points have distinct fixed points. Recovered field multiplication agrees on all nonzero left factors and inversion agrees on all nonzero elements. |
| Linear | 4, 8, 16 | Enumerate the full generated group. Check determinant, trivial center, and generation by commutators. At 4 additionally check the 60 even action permutations and all 3,600 products. |
| Unitary | 4, 8, 16 | Check every proposed root matrix, diagonal matrix and the reversing matrix against determinant one and the Hermitian equation. Count isotropic lines in a separate normalization. At 8 check that there are three scalar lifts. |
| Unitary | 4 | Enumerate all 62,400 generated matrices. Check the fixed equation, center and commutator generation. |
| Suzuki | 8, 32, 128 | Check every root matrix and torus matrix and the reversing matrix against the symplectic pairing and the original four-minor equations after the coordinate swap. Check the orbit formula and reject a symplectic shear which fails the twist. |
| Suzuki | 8 | Independently count all fixed matrices and compare the exact sets of matrices. Check the generated center and generation by commutators. |

For Suzuki at 8 the second enumeration chooses columns in the original order 0, 1, 3, 2. At each stage it checks every available symplectic pairing and selected minor. There are 3,640 surviving first pairs and 29,120 surviving triples. All 29,120 completed matrices match the generated set, with each occurrence removed exactly once.

For [normal.md §4](normal.md), the script also forms the matrix field generated by a product of the reversing involution and a specified root involution. In dimensions two and four at $q=8,32,128$ it finds a norm-one generator, enumerates the norm-one subgroup and checks the symplectic pairing, inversion and fixed equations element by element. In dimension four the fixed subgroups have orders $5,25,145$ respectively. The full group in the two larger Suzuki cases is not enumerated.

## Hering calculations

[hering.mjs](hering.mjs) constructs all 168 invertible binary three-by-three matrices, all 21 flags and the 512 endomorphisms. It checks the incidence ranks, fixed-vector dimensions, ranks of the spans of opposite flags, and the conjugation and order calculations of [hering.md](hering.md). For residue exponents one through six it checks the cyclic matrix identity and the norm preimages on all vectors. The argument for unbounded exponents is given algebraically in the proof.

## Section and odd-core calculations

[sections.mjs](sections.mjs) builds a group of order 14,580. Take the sum-zero subspace of the five-coordinate permutation representation over the field of three elements. Extend it by the natural alternating group on five letters, then take the direct product with a cyclic group of order three. The strongly embedded subgroup is the preimage of a point stabilizer.

The program checks the alternating quotient's simplicity by generating from each nontrivial conjugacy class. It checks the odd intersections, the outside involution map, all outside centralizer-coset constructions for one base involution, and the sharply transitive property on the 27 base involutions for a selected outside involution. It computes the involution-generated subgroup of order 4,860. Its kernel of order 81 in the simple quotient is noncentral. This is the odd core, since it is odd and normal and every normal odd image in the quotient is trivial. The script checks the generation of this kernel from the three fixed subgroups of a four-group.

Three additional examples use the nonabelian Heisenberg groups of orders 27, 125 and 343. The script checks that each sign action preserves every product, verifies lifts of fixed cosets of the center, and checks generation by the fixed subgroups.
