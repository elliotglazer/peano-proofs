# Numerical outer bounds after the chamber calculation

The action estimates obtained while proving the four-subgroup tests strengthen [OrbitFlags](OrbitFlags.md). In fact **every certified exceptional or half row satisfies**
$$
                   |\operatorname{Out}(S)|<|S| ,
$$
and its outer group is solvable. Together with the generating pairs in [the row map](README.md), the numerical bound applies to all the v2 simple indices. Thus even a subgroup of the outer group whose total order is at least $|S|$ is ruled out.

Here is the argument with dependencies separated. It uses the opposed-pair calculations, not the conclusions about odd cores of involution centralizers.

## 1. Ordinary exceptional rows

First exclude the small triality row at $q=2$. In the other rows $H'=H$, by [FixedCells §4](FixedCells.md). Write $A$ for the stabilizer of a standard ordered opposed pair in $\operatorname{Aut}(S)$, $A_0$ for the subgroup preserving the step labels. By [Crossing §§1–2](Crossing.md) at two and [OddCoordinates §2](OddCoordinates.md) at odd primes, $A$ surjects onto the outer group, $[A:A_0]\le2$, and $A_0$ acts on each signed step group by scalar times field powers on its additive parameter. These actions are jointly faithful, by generation by the signed step groups. In odd characteristic this last fact follows directly by the diagonal rank-one words on the commuting simple orbits. At two the same generation proof is available. No compatibility among different field powers is needed for this estimate.

Let $q=p^f$, and let $r$ denote the absolute rank. For an orbit of size $d$ put $Q=q^d$. Its unsigned parameter field has $df$ field automorphisms and $Q-1$ possible nonzero multipliers. In particular $df<Q$, since $2^n>n$ for $n\ge1$. Summing all the $d$ gives $r$, and counting both signs gives
$$
                |A|\le 2\prod_D ((Q_D-1)|D| f)^2 < 2q^{4r}.
$$
The product groups are solvable, being extensions of cyclic groups by cyclic groups. Hence $A$ and its quotient are solvable.

Write $N$ for the number of positive absolute roots. We have $|U_0|=q^N$ by the inversion blocks along the longest word of [FixedCells §2](FixedCells.md). The point stabilizer contains $U_0$ and the point set has strictly more than $|U_0|$ members, so $|S|>q^{2N}$. In rank two, $N=6$. In the other ordinary rows $r\ge4$ and $N\ge 3r-3\ge2r+1$. Count the $r$ simples, the sums along the $r-1$ edges and the sums along the paths of two edges. The latter number is at least $r-2$ by summing $\binom{\deg(i)}2\ge\deg(i)-1$ over the diagram tree. The sums are roots by the successive negative-pairing test. This proves the strict bound, including $G_2(3)$ and the lowest permitted powers in all the other rows.

## 2. Half rows with $q>2$

For the Suzuki row [Crossing §4](Crossing.md) gives a faithful action of $A$ on the two additive layers of the positive step group alone. Indeed the proof there that the layer kernel is trivial on this group uses only those two layers: the first detects all torus coordinates, and the two distinct scalar types kill any central displacement. An automorphism fixing the opposite chamber and centralizing the positive group then fixes every chamber by regularity. Thus $A$ embeds in two scalar-times-field groups, giving $|A|\le((q-1)f)^2<q^4<|S|$.

For the half $F_4$ row use both signs. There are three such layers per sign, an outside additive and two inside. Their joint kernel is trivial by the same calculation and generation. The order bound is $((q-1)f)^6<q^{12}$. The positive group already has size $q^{12}$, since the eight alternating steps give four each of sizes $q,q^2$, by the reflection calculation of FixedCells §6, independent of the field size. Both groups here have solvable outer group by the same embeddings.

In the half $G_2$ row [OddRee §§1–2](OddRee.md) gives a cyclic outer quotient of order at most $f$, already less than $q$.

## 3. The small polygons

For the Tits row, [Polygon §3](Polygon.md) gives $\operatorname{Aut}(S)=M$, and $M/S$ is abelian of order at most eight. For triality at two we have $[M:S]\le2$. The standard apartment has twelve roots, six of each type. Its opposed-pair stabilizer $A$ in $\operatorname{Aut}(S)$ acts faithfully on their groups, the groups of order two trivially and those of order eight by scalar times field automorphisms. In particular it is solvable. Moreover $A$ normalizes the same cyclic torus of order seven on all six larger groups. Its kernel on that torus acts on each of them by a scalar, since a linear map commuting with every multiplication map is multiplication by the image of 1. Consequently
$$
    [\operatorname{Aut}(S):S]
       \le 2|A|\le 2\cdot6\cdot7^6
       =1\,411\,788 <2^{21}<|S|,
$$
where the last inequality is [FixedCells §6](FixedCells.md). The quotient by $M$ is an image of $A$ by transitivity on opposed pairs and $M$ is normal by Polygon §2. This gives solvability as well.

All inequalities use finite order parameters and the explicit table actions already bounded in the indicated notes. The proof for the exceptional rows is independent of the presentation-tag arithmetic checks.
