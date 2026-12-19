# T22. Strong embedding in the rank-three case

The hypotheses are in [PROJECT](PROJECT.md). Let $K=O_{p'}(H)$, $D=H/K$, $N=O_p(D)$ and $\Sigma\in\operatorname{Syl}_2(D)$. Thus $r_p(D)=3$. The letter $D$ has a different local meaning in several escape arguments. In those arguments the name for $H/K$ is $D_H$.

**Status.** This row is open. At $p\ge5$ the joint argument excludes any rank-three $p$-subgroup of $D$ normalized faithfully by $\Sigma$, and [22.17](Constrained.md) forces a nontrivial component of $D$. The conclusions are conditional on the primitive and indexed proper-section results identified below. The proof at three gives a center estimate under a faithful normalized-subgroup hypothesis. Neither argument invokes recognition of $G$ or supplies a catalogue witness for $G$.

## Results and order of implication

* [22.1](Sectional.md) and [22.5](FourGenerators.md) give elementary and sectional generator estimates for coprime actions. [22.3](TransportPlane.md) gives a transport argument with a normalizing plane, under its line-centralizer hypothesis.
* At three, [22.2](TwiceAny.md) assumes a rank-three $3$-subgroup normalized faithfully by $\Sigma$ and an involution of $\Sigma$ moving $A=\Omega_1 Z(T\cap K)$, where $T$ lifts $\Sigma$ to a Sylow $2$-group in $H$. Some nonzero elementary image $B$ of an elementary subgroup of $T$ satisfies $\dim A/C_A(B)<2r_2(B)$. The input at three is P1–P3 in §1 there, with U2 as specified. This is a necessary condition even for nonabelian $\Sigma$.
* At $p\ge5$ take a rank-three subgroup $P_D$ normalized faithfully by $\Sigma$, and its lift $P$ at $U=T\cap K$. [22.6](Active.md) and [22.7](Kernel.md) force a plane in $C_P(\Omega_1 Z(U))$. Take the escaping subgroup $X$ of [N](../T26/Normalizer.md), $R=O_2(X)$ and $E=\langle(\Omega_1 Z(T))^X\rangle$. [22.4](Inactive.md) and [I](../T26/Cubic.md) give $E\le U$.
* In strict displacement [22.8](OneMore.md) constructs the quadratic subgroup. [22.9](Rotations.md), [Q](../T26/Quadratic.md), [Q continuation](../T26/QuadraticRows.md) and [22.11](Ratios.md) leave $UR/R$ abelian. [22.10](Layers.md) excludes this. The displacement dichotomy uses [M1–M2](../T26/Module.md).
* In equality use [C2](../T26/Coordinates.md) with [22.12](Opposite.md) in one coordinate, then [D2](../T26/DoubleDrop.md) to remove multiple coordinates. [22.13](Radical.md) places the natural plane in $O_2(H)$, [H3](../T26/FieldThree.md) excludes a field action by $U$, and [22.14](Return.md) excludes the remaining case. The precise verification at rank three is [K §1](../T26/KernelRank.md). Its later contradiction using rank four is inapplicable here.
* [22.15](Plane.md) and [22.16](PlaneLines.md) permit a normalized subgroup of rank two fixing the specified center, with an enlarged $U$ and the indicated restriction on normalizers of planes in the quotient. The residual subgroup must be cyclic by cyclic and the Sylow $2$-image abelian. [22.17](Constrained.md) applies this to the exponent-$p$ subgroup of order $p^3$ in K §2. The other case of 22.17 uses separate rank-three groups for each elementary operator group.

## Remaining issues

For $p\ge5$ the nontrivial layer remains, including the analysis of the interaction of a rank-two normal $p$-subgroup with a commuting component. In 22.16 a cyclic normalizing group may replace the plane required for transport. For $p=3$ and nonabelian $\Sigma$ the low-displacement cases, the case of an inactive center and the absence of a common faithful rank-three subgroup all need further work. The abelian case at three belongs to T23. The construction of $H$ and the check against proposed models are separate questions in T21 and T24.

The [check record](Checks.md) gives the sources, transfer boundary and replay.
