# T26 · Proof boundary and verification

## Status of the working draft

The starting revision is `a353e318d13a88a08780c78c7e65853d8389bec6` in the project. The [exact assumptions](PROJECT.md) are conditional on T25, with the [rank-reduction assignment](../../PLAN-30.md) as the interface. The conclusions here are mathematical deductions relative to explicitly listed earlier calculations. The general strong-embedding assertion is **open**. In particular no catalogue witness for the ambient group is reported by this row.

* For either prioritized prime [N](Normalizer.md) gives $r_p(N_H(T))\le1$ and a local escape with $r_3(X)\le3$ when $N_G(T)\le H$. [G](Gap.md) and [L](Large.md) give a further necessary condition on central displacements, also when $H/O_{p'}(H)$ has a nontrivial layer.
* For $p\ge5$, [P4](Plain.md) excludes a Sylow-two-normalized $p$-subgroup of rank at least four in $D=H/O_{p'}(H)$ with faithful Sylow action, including both strict and equality cases. [K](KernelRank.md) extends the exclusion to rank three using T22 and [H3](FieldThree.md). The same note proves $C_D(O_p(D))$ is even and $D$ has a component.
* For either prime [CL](Constrained.md) reduces the constrained-lines case to a self-centralizing $p$-core of rank at least three or an almost simple quotient. [LS](Layer.md) excludes a normal subgroup meeting its three operator tests. [SL](SplitLine.md) verifies the tests for $\mathrm{PSL}_2(q)\le D\le\mathrm{P}\Gamma\mathrm L_2(q)$, $D\cap\mathrm{PGL}_2(q)=\mathrm{PSL}_2(q)$, $q=p^e\equiv1\bmod4$, $e\ge4$. At three this includes $q=81$ using [G3](ThreeGap.md).
* The general case with a nontrivial layer in $D$ remains open, as does the general prioritized prime-three case. In particular SL does not handle the nonsplit involutions of the odd projective line or all diagonal extensions.

## Internal references

The main inherited calculations are [UniqueThree](../../HighRank/large/UniqueThree.md), [Unique §2](../../HighRank/quasithin/Unique.md), [PlaneNormalizer §2](../../HighRank/large/PlaneNormalizer.md), [VisibleKernel](../../HighRank/large/VisibleKernel.md) and the detailed row table in [M1–M2](Module.md). [Transport](Transport.md) uses the indicated portions of OneTransport and an independent last-coordinate comparison. The primitive tests in [G](Gap.md), [I](Cubic.md) and [Q](Quadratic.md) specify the changes of thresholds. In particular a displacement at most rank plus one has not been inserted as a hypothesis in a result requiring displacement at most rank. [Q continuation](QuadraticRows.md) needs the additional central-plane hypotheses there.

The current research inputs from T22 are [22.3](../T22/TransportPlane.md), [22.4](../T22/Inactive.md), [22.8](../T22/OneMore.md), [22.9](../T22/Rotations.md), [22.10](../T22/Layers.md), [22.11](../T22/Ratios.md), [22.12](../T22/Opposite.md), [22.13](../T22/Radical.md) and [22.14](../T22/Return.md), at the same working checkpoint as this note. The direction of dependency is first M1 and the one-coordinate comparison, then 22.4 and I, then 22.8, its affine and label calculations, Q, and Z. In the equality direction [O](Opposite.md) uses only the local comparison and §§1–4 of 22.12, with the rank-dependent step replaced. C2 uses that result in one coordinate and a separate argument in multiple coordinates. D2 continues C2 with the simultaneous kernel argument. H, H3 and P4 use 22.13 after reducing to one plane. The rank-three extension also needs [22.1](../T22/Sectional.md), [22.5](../T22/FourGenerators.md), [22.6](../T22/Active.md), [22.7](../T22/Kernel.md) and 22.14. The strict and equality arguments each use their own premises. No final conclusion of T22, T25 or T30 is used to justify a step inside these implications.

The revised proof of L uses [S §§1–3](Strict.md) up to $[V,R,O]=1$, then the invariant functional in L §3 on $[V,[R,O]]$. Its threshold depends on the elementary and generator ranks of the Sylow image. LS uses the smaller cost threshold of G3 at $p=3$. In G3 an escape has cyclic Sylow 3-subgroups, and the section argument uses that cyclicity before bounding the number of simple factors. The extra transfer calculation at position 14 uses the same supplied involution class and order data as M1. The applications to LS use only the specified portions of 22.4 and 22.12–14, with the full normalizer of $U$ and the replacements stated in LS. CL assumes constraint on the lines of a realizing elementary group in addition to the basic strong embedding hypotheses.

The external comparison was the public [AxiomMath/CFSG, Definitions.lean, lines 1–210](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mf4cdcdf2e013/Definitions.lean#L1-L210) at the indicated commit. It supplies no proof input. The catalogue inputs are those of the project, including the [v2 index tests](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590), [IV Chapter 22](../../FinalRank/22-catalogue.tex#L426) and the fixed-instance conventions in [Fixed](../../HighRank/transfer/Fixed.md). Reliance on those earlier calculations is conditional on the shared verification of their signed presentations, order bounds and derivations. This row does not certify their computational files independently.

## Arithmetic transfer

All new group searches are on subgroups, images and finite products of named subgroups of the input table of order $N$, or on explicit modules formed from those tables. Subgroup masks have at most $N$ entries in the original group, and intersections, cores and normal closures are computed by bounded membership scans. Increasing or decreasing chains there have at most $N$ strict steps. The incidence graph of 22.10 uses at most $2N$ vertices. At each use of the catalogue, the preimage of the particular simple factor in $X$ lies in the proper 2-local containing $X$. Thus the given proper-section hypotheses apply before evaluating its supplied witness, and conjugation transports the multiplication table and generators to the other factors. The rank comparisons at three use lifts in the original subgroup when the kernel may be divisible by three. No assertion about elementary rank monotonicity on arbitrary quotients is used.

The central and Frattini layers and their subquotients are binary spaces of dimension at most $N$. For a table under an odd group of exponent $e$ one can split the individual cyclic weights in a field of size $2^{\varphi(e)}$ with $e$ bounded by $N!$ for subgroups and images of the table. When absolute simple types are required use the bounded finite splitting procedure of [ThreeModules §1](../../B6/ThreeModules.md) as in the cited calculations. Linear maps, weight projections and their kernels are determined by finite arrays, with subspaces enumerable by masks of the resulting finite vector spaces. Equality after scalar extension is tested by the same rank equations. The elementary changes of bounds in O and Z use ordinary finite sums and products. In [F](Four.md) descent replaces a group by a strictly smaller quotient, with the original table bounding the entire induction. All auxiliary choices can be made by bounded least index. These constructions preserve the stated primitive recursive bounds and bounded induction conventions of the project. They do not give a general proof checker or a soundness principle.

## Supplemental replay

Run the following command from the transfer directory with Python 3.10 or later. The script uses the standard library and the Markdown files beside it.

```text
python -B -X utf8 Work/T26/checks.py
```

The numerical inputs are the symmetric matrices in dimension three over five in Q, the square calculation over two in C2 for one through four coordinates, and the consistency sample $1\le f\mid d\le64$ in (2) of O. The axis calculation is over the binary field as a test of the incidence count. Its proof for arbitrary fields is in C2. The first four deliberately rejected comparisons are a false fixed-matrix count, the exponent divisibility at three, extending the prime-to-five axis count to five axes, and the incorrect numerical contradiction at $d=f=r=3$. The additional sample uses split lines $p^e$ for $3\le p\le31$ prime and $4\le e\le25$, testing the divisibilities and operator bounds of SL, with the integer constants of G3. The remaining two rejected comparisons are applying the field-only estimate to rank three at 81 and claiming that 24 has a prime divisor at least five. These finite samples do not establish the general inequalities, proved in O and SL. The script also checks that relative targets exist and that display delimiters occur in pairs. It does not parse the mathematics.

The observed replay completed with exit status zero.

```text
symmetric 3x3 over F5 [1, 124, 3100, 12400] fixed [1, 28, 196, 400]
split line sample 154 orders and G3 constants passed
axis bounds [2, 8, 48, 384]
opposite sample d<=64 67 survivors 0
local targets and paired display delimiters passed
negative tests rejected 6
```
