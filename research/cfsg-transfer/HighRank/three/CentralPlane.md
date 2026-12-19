# Central involutions and the fixed spaces of a commuting plane

Let $G$ be nonabelian simple, $H$ a strongly 3-embedded 2-local under the local containment hypothesis of [Primitive, §4](Primitive.md). In this note take
$$
       H/U=P\rtimes\Sigma,\qquad U=O_2(H),\qquad
       P=C_3^3,\qquad \Sigma=C_2^s\quad (s=2\text{ or }3).
$$
Thus in the application [Six](Six.md) we have $K=U$. Write
$$
      A=\Omega_1 Z(U),\qquad \Gamma=\Omega_1 Z(H)\le A .
$$
For the inclusion, a central involution lies in the normal 2-subgroup $U$. Choose a sign basis on $P$ as in Six. Use the action on $A$ through $H/U$. Assume each coordinate has nontrivial sign, the signs span the dual of $\Sigma$, and $\Gamma\ne1$.

## 1. Two simple fusion facts

If $z\in\Gamma^\#$, then $C_G(z)=H$ by local containment. Write $\mathcal I=z^G\cap H$. For $y=z^g\in\mathcal I\setminus\{z\}$ we have $H^g\ne H$ by $N_G(H)=H$, and
$$
                   C_G(y)=H^g,\qquad C_H(y)=H\cap H^g
                                \text{ is prime to three}.           \tag{1}
$$
More generally, two involutions of $H$ with 3-divisible centralizers in $H$ are conjugate in $G$ only if conjugate in $H$. Indeed if $x\in H$ has such a centralizer, its Sylow 3-subgroup $L$ in $C_H(x)$ is Sylow also in $C_G(x)$. Otherwise normalizer growth and strong embedding at $L\ne1$ contradict the Sylow property in $C_H(x)$. A conjugator for two such involutions can thus be adjusted by centralizer conjugation to match their Sylow 3-subgroups inside $H$, so belongs to $H$ by strong embedding.

The counts of [Ratios](Ratios.md) show that for every distinct pair of top signs all involution classes meet both mixed projections, with no presumption about other coordinates. In particular $\mathcal I$ contains a member acting nontrivially on any given coordinate of $P$ by the sign. The same fact follows from [Dihedral](Dihedral.md).

## 2. A plane cannot have both fixed spaces inside a third

Let a pair of commuting involutions $b,c$ in $H$ act on $A$. If $b$ moves an individual ternary weight of $P$ on $A$ over $\mathbf F_4$, one cannot have both
$$
                 C_A(c)\le C_A(b),\qquad C_A(bc)\le C_A(b).          \tag{2}
$$
Here elements of $H$ act on the weights through their images in $\Sigma$, since $P$ is abelian and $U$ acts trivially. Extend scalars, which preserves the fixed-space inclusions. Take a weight space $D$ moved by $b$. If $c$ preserves it, a nonzero $c$-fixed vector there cannot be fixed by $b$. Likewise $bc$ cannot preserve it. If the three spaces $D,D^c,D^b$ are distinct then $d+d^c$ for $0\ne d\in D$ is fixed by $c$ and moved by $b$, since the $D^b$ component is nonzero after applying $b$ and was zero before. These cases exhaust the possibilities.

Assume henceforth $[P,A]\ne1$. We can take $y=z^g\in\mathcal I$ moving a weight by §1, using any coordinate where the weight is nonzero. By (1) every nonzero member of $\Gamma^g$ belongs to $H$ since it centralizes $z\in H^g$. Moreover its centralizer in $G$ equals $H^g=C_G(y)$. If $\Gamma^g$ contained $c$ independent of $y$, the two elements $c,yc$ would give (2) with $b=y$. Thus
$$
                             |\Gamma|=2 .                            \tag{3}
$$

Call an involution $d\in H$ controlled here if $C_G(d)\le H$. Such control holds whenever a plane of $P$ centralizes $d$. For the chosen $y$ the element $z$ belongs to $H^g$ and $y$ corresponds in this conjugate to the original central involution. There is **no** second involution $c$ of $H^g$, distinct from $z,y$, for which $c,yc$ both have centralizers contained in $H^g$ and commute with $z$. In fact they would both lie in $C_G(z)=H$, giving (2) since $H^g=C_G(y)$. In particular, in the original coordinates, for $b=z^{g^{-1}}$ there is no plane containing $z$ in $C_H(b)$ whose three nonidentity members are controlled. We use this necessary condition only for this one $b$.

## 3. Consequences for central modules

No nonzero ternary weight on $A$ can be supported on coordinates of just one sign. Indeed the opposite pair for such a weight is stable under every sign. Its binary weight-pair space, allowing multiplicity, is also stable under $P$, so it is $b$-stable for the member $b$ of §2. Take a nonzero $b$-fixed vector $d$ in this space. Its stabilizer in $P$ contains the plane killing the weight, and the same is true of $dz$. Thus $\langle d,z\rangle$ is the forbidden plane in $C_H(b)$.

More generally the subgroup $C_A(P)$ has dimension at most two. Otherwise the fixed subspace of the involution $b$ on it has dimension at least two by the square-zero difference operator, and yields another such plane. In summary,
$$
        [P,A]\ne1 \quad\Longrightarrow\quad
        |\Gamma|=2,\quad \dim C_A(P)\le2,\quad
        \text{no moving weight supported on a single sign}.         \tag{4}
$$

For the six-dimensional action the last condition implies $Z(U)\le U'$. Indeed every nontrivial binary composition factor of $U/U'$ has one of the three individual coordinate weight pairs, by passage to successive power layers. If the image of $Z(U)$ in $U/U'$ were nontrivial, it would give such a pair in a section of $Z(U)$, hence in $A$. For the last inference use the series of subgroups killed by successive powers of two in the abelian centre, with each layer embedding in $A$ by powering, and the direct decompositions for the odd actor $P$. This contradicts (4). When $[P,A]=1$ the same conclusion follows since $P$ then centralizes $Z(U)$ and has zero fixed group on $U/U'$. Thus for class two in [Six](Six.md) we always have $Z(U)=U'$ provided $\Gamma\ne1$.
