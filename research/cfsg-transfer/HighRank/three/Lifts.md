# Separation in the whole local and a chain in the Sylow normalizer

Use the strong hypotheses of [Cyclic](Cyclic.md). This note concerns the remaining case
$$
  K=O_{3'}(H),\qquad D=H/K=P\rtimes\Sigma,\qquad
    P\in\operatorname{Syl}_3(D),\qquad
                   \Sigma\in\operatorname{Syl}_2(D)\text{ abelian}.
$$
Use the lifts $U,P,T_1,T$ of [Bridge, §1](Bridge.md), including for $\Sigma$ of rank three. Write $S=\Omega_1\Sigma$ and $\Lambda$ for the set of distinct linear signs of $\Sigma$ occurring on $P/\Phi(P)$ over $\mathbf F_3$. There is no trivial sign by [Three, §1](Three.md). For $x\in H$ define
$$
     I(x)=\{i\in\Lambda:\ i(\bar x)=-1\},\qquad
                       \bar x\in H/KP=\Sigma .
$$
Signs acting on abelian 3-groups or their ternary layers take values $\pm1$.

## 1. Separation

For any $i\in\Lambda$, the projection onto one line of that sign gives $H\to S_3$. Indeed complement an invariant subspace by averaging over the 2-group, and identify the nontrivial sign action on a cyclic group of order three with inversion. For distinct $i,j$ the two projections together give $H\to S_3\times S_3$ since the signs are independent and the two selected coordinates of $P$ are independent.

For every class of involutions in $G$ there is a representative $x$ in $T$ with $i\in I(x)$ by [Dihedral](Dihedral.md). For every ordered pair $i\ne j$ there is a representative with $i\in I(x)$ and $j\notin I(x)$ by [Both](Both.md). In passing from $H$ to $T$, conjugation within $H$ does not change the signs. In particular the restrictions of the signs to $S$ are nontrivial and pairwise distinct. This also shows that in the case $\Sigma=C_{2^a}\times C_2$ with $a\ge2$ there is at most one such sign, since the restrictions all kill $S\cap\Sigma^2$.

When $\Sigma$ is elementary the signs span its dual by faithfulness. In this case, for any fixed involution class, form the zero-one matrix with a row for each distinct support $I(x)$ occurring in $T$ in that class. The supports of its **columns** are pairwise incomparable. For example, if $\Sigma$ has rank three and four signs occur then the signs sum to zero in additive notation by [Elementary, §4](Elementary.md). All row supports have even size. The two-element row supports form the edges of a graph of minimum degree at least two on the four signs. Indeed a vertex with just one neighbor cannot be separated from that neighbor in the required order. Hence at least four distinct pairs occur in **each** class. For three independent signs at least three distinct rows are required, since there is no family of three incomparable subsets of two positions.

## 2. The opposite behavior inside $N_H(P)$

The supports $I(x)$ of all involutions $x\in N_H(P)$ form a chain under inclusion. Suppose otherwise, choosing signs $i,j$ separating $x,y$ in opposite orders. The projection of $P$ on the selected $j$ coordinate is a cyclic 3-group on which $x$ acts trivially. By odd fixed-point lifting $x$ centralizes an element of $P$ with nontrivial $j$ coordinate. Similarly $y$ centralizes one with nontrivial $i$ coordinate. This contradicts [Mixed](Mixed.md).

In particular any elementary abelian subgroup of $N_H(P)$ has image of rank at most one on these signs. Two distinct nonempty supports in a chain together with their symmetric difference cannot all belong to the chain. For elementary $\Sigma$ this gives
$$
               r_2(T_1)\le 1+r_2(C_U(P)).
$$
To check the kernel, $N_K(P)=C_K(P)$ by injectivity on $P$. The group $T_1\cap K$ lies in $U$, since $U$ is normal Sylow at two in $N_H(U)$. When at least two signs are present, $T_1\cap K$ is nontrivial. Indeed if it were trivial then $T_1$ would map isomorphically onto $\Sigma$ and all of $S$ would have involutory lifts. Two signs restrict independently to $S$ by §1 and would give incomparable supports. In the rank-three, four-sign example all nonempty supports of involutions of $N_H(P)$ lie among a single pair and the full set, so they span at most two dimensions in $\Sigma$ even if commuting is not imposed.

## 3. A nonabelian subgroup forced at a forbidden ordered pair

Fix a pair $i,j$ of different signs and choose nonzero equivariant coordinates $\pi_i,\pi_j$ on the corresponding summands of $P/\Phi(P)$. By Mixed, after ordering the pair there can be no involution in $H$ projecting to a reflection at $i$ alone among the two signs and centralizing an element of $P$ with nonzero $j$ coordinate. By §1 such a mixed involution $y\in T$ nevertheless exists, in every class. Write $y=u t$ with $u\in U$, $t\in T_1$. There is an element $c\in C_P(t)$ with nontrivial $j$ coordinate by fixed lifting, since $t$ acts on $P$ through its image. For every such $c$, put $F=[U,c]$. Then
$$
                          1\ne C_F(c)\le F' .                        \tag{1}
$$
More precisely there is $t_0\in U t\cap C_T(c)$ with $1\ne t_0^2\in C_F(c)$.

Indeed $F$ is normal in $U$ by the commutator identities, $t$ normalizes it, and $U=F C_U(c)$ by coprime lifting. Thus write $y=f t_0$ with $f\in F$ and $t_0\in C_T(c)$ in the given coset. Squaring shows $t_0^2\in C_F(c)$. If this square were trivial, the forbidden pair would have a witness. Finally $F=[F,c]$ by coprime action, so $F/F'$ has no nontrivial fixed points by the direct sum decomposition of an abelian group under a coprime cyclic action. This proves (1). The same calculation gives $C_U(c)\cap[U,c]\ne1$, a stricter conclusion than nonabelianness of $U$ or of $F$ alone.

One can choose the forbidden order uniformly for all the equivariant coordinates on each fixed pair of signs. Indeed if either direction has a witness for even one choice on the fixed sign summand, then every choice on the opposite summand works for the reflection coordinate of that witness. A witness in the opposite direction for another choice on that other summand would give a pair of coordinates violating Mixed. Thus the same ordered pair can be used for every nonzero image of $c$ in the **whole** $j$ summand, by selecting a coordinate afterwards.

In particular if $L\le C_P(t)$ is elementary and projects injectively onto a subspace of the $j$ summand, it acts freely on the involutions of $U t$ by conjugation. There is no restriction that $t$ itself have order two. For each $c\in L^\#$ we have (1). At rank at least two this shows that $[U,L]$ cannot have cyclic Frattini quotient or be abelian. Replacing the individual $c$ in the proof by $L$ gives $1\ne C_{[U,L]}(L)\le[U,L]'$ as well, since $t$ centralizes $L$.

## 4. Why these conclusions differ

The separation is about all representatives in the Sylow 2-subgroup $T$, while the chain only controls those normalizing the chosen Sylow 3-subgroup $P$. Conjugating an involution into $N_H(P)$ cannot be assumed. Even locally a coset of a 2-kernel may have involutions and none fixed by a three normalizing the coset. For example, form the central product of a quaternion group of order eight and $\langle t\rangle$ cyclic of order four, identifying their involutions. Cycle the three quaternion axes by an automorphism of order three fixing $t$. In the coset $Q_8t$ the six involutions correspond to the six quaternion elements of order four, and none is fixed by the three. Here $[Q_8,c]=Q_8$ and the fixed subgroup is exactly the derived subgroup. The example concerns the local lifting step only.
