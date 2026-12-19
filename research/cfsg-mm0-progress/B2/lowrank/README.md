# B3 support for semidihedral and wreathed Sylow subgroups

These are paper proofs for the low-rank branch [B3](../../B3/B3.md), separate from the [strong-embedding theorem](../README.md). They are designed for the finite table and character framework of [Peano Proofs v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). They have no MM0 verification.

## Current result

Let $G$ be nonabelian simple, with semidihedral Sylow 2-subgroups. Take the input of [centralizer.md](centralizer.md) with the dihedral step from [B3.17](../../B3/DihedralRecognition.md). Write $z$ for the central involution of a Sylow subgroup, $H=C_G(z)$, $O=O_{2'}(H)$ and $L=\operatorname{SL}_2(q)$ for the specified subgroup of $H/O$. For $q\ge7$ put $\delta=\pm1$ with $h=\delta q\equiv-1\bmod4$, and $k=(q-\delta)/2$.

Assume solvability of odd-order subgroups and the smaller simple SD identification specified in [sd-cover.md](sd-cover.md). Assume also
$$
                   L\le C_H(O)O/O .
\tag{C}
$$
Then there is an odd divisor $d$ of $k$ such that
$$
 \begin{split}
         [G:H]&=q^2(q^2+\delta q+1),\qquad O=C_{k/d}\le Z(H),\\
         H&\cong
              \begin{cases}
                 \operatorname{GL}_2(q)/C_d & \delta=1,\\
                 \operatorname{GU}_2(q)/C_d & \delta=-1,
              \end{cases}
 \end{split}
$$
where $C_d$ is scalar and the unitary group denotes the full isometry group. In fact $d=(3,q-\delta)$ by [the scalar-index calculation](sd-scalar.md) for $a=k/d>1$. In the positive sign [B3.21](../../B3/LinearPlane.md) gives $G\cong\operatorname{PSL}_3(q)$ and $d=(3,q-1)$. When $O=1$ only $q=7$ remains in this range and no smaller SD identification is needed. The parameters $3,5$ are handled separately in [B3.18](../../B3/SemidihedralThree.md), [B3.19](../../B3/SemidihedralFiveLocal.md) and [B3.20](../../B3/SemidihedralFive.md).

The unresolved steps here are deriving (C) in general and identifying the group for the unitary sign. For **wreathed** Sylow subgroups the common local structure and ordinary projection steps below apply. The semidihedral degree, confinement and odd-core calculations require separate arguments for the wreathed shape.

## Proof map

1. [Fusion](fusion.md) gives one involution class and a four-group with full symmetric normalizer action in both shapes. [Centralizers](centralizer.md) identifies the quotient by the odd core, including the possible odd field factor. [Sections](sections.md) and [compatible characters](compatible.md) supply ordinary character projections.
2. For semidihedral Sylows [local characters](sd-local.md) and [global columns](sd-columns.md) give all the initial degree equations without (C). [Twists](sd-twist.md) eliminates compatible odd linear characters and identifies the selected global rows on all even-order elements.
3. [Model facts](sd-models.md) and [two simultaneous layers](sd-cover.md) exclude a proper subgroup with nontrivial odd core covering two commuting involutions' layers, using the particular smaller simple section there. These steps also precede (C).
4. Under (C), [the normal layer](sd-layer.md) removes the field factor and shows that the fixed subgroup $A=C_O(y)$ of a noncentral involution $y\in H$ is cyclic of order $a\mid k$. [Confinement](sd-confine.md) proves $C_G(b)\le H$ for all $b\in O^\#$ and $O=B\rtimes A$ with $B$ abelian inverted by $y$.
5. For $a>1$, use [six torus characters](sd-six.md) and [degree determination](sd-regular.md) to obtain $X=h^3$ and $O=A$. The required coprimeness follows from confinement by §4 of the latter note. Alternatively the decomposition in the preceding step directly gives a nontrivial linear character in §2. For $a=1$ and $O\ne1$, [the inverted-core exclusion](sd-inverted.md) gives a contradiction. For $O=1$, [the trivial-core calculation](sd-trivial.md) forces the claimed parameter and degree without using step 3.
6. Thus $H\cong C_a\times Y$, $X=h^3$, and the index formula of [sd-columns.md](sd-columns.md) gives the displayed index. To check the plane description let $J$ be the indicated full plane group. Its determinant-one subgroup $L_0$ is $\operatorname{SL}_2(q)$ by [sd-models.md §1](sd-models.md). Its scalars have order $2k$ and their odd part intersects $L_0$ trivially. Take the reflection with diagonal $1,-1$ in a standard basis, orthonormal in the unitary sign. Its determinant $-1$ is a nonsquare in the determinant group, cyclic of order $2k$. Hence its projective involution is outside $\operatorname{PSL}_2(q)$, since the image of $L_0$ is precisely the square-determinant part after allowing scalars. Its conjugation action on $L_0$ is the trace-zero nonsquare-determinant action in [sd-local.md §1](sd-local.md), up to a change of basis. In the unitary sign first use the rational projective coordinates of [sd-models.md §1](sd-models.md). All outside projective involutions are conjugate by the common eigenline type, or by scaling their trace-zero representatives to have the same square and using companion bases. Thus $L_0$ and the reflection generate a copy of $Y$ meeting the odd scalars trivially, and order gives $J=C_k\times Y$. Dividing by the unique scalar subgroup of order $d=k/a$ gives $H$.

## Induction and checks

Odd solvability follows from B1 in the standalone route, or [B4 catalogue parity §1](../../B4/CatalogueParity.md) under the combined $K_C$ induction for the even input. The smaller SD hypothesis is identification of an actual simple section of a proper subgroup with order at most $|G|/2$. It must be discharged by the corresponding order induction over sections of the fixed original table. A catalogue witness by itself does not identify that section as a linear, unitary or Mathieu model with the required parameter and centralizer. The same boundary applies to the [dihedral induction](../../B3/DihedralRecognition.md).

Run `node B2/lowrank/sd-check.mjs` from the workspace. [The script](sd-check.mjs) checks all finite lists in the degree estimates and residual parameter tests, the native Mathieu count, and sample identities over a larger range. [The replay](run.txt) records the result. These checks supplement the proofs and do not establish universal group recognition by enumeration.
