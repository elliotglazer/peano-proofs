# Equality on several coordinates

Keep the hypotheses of [Theorem Z](Signs.md), including $p\ge5$, $r_p(P)\ge4$ and the faithful action of $\Sigma$ on $P$, except that now some nonidentity elementary subgroup $B\le W=T/R$ satisfies
$$
                           d_E(B)=r_2(B) .
\tag{1}
$$
Here $E=\langle(\Omega_1 Z(T))^X\rangle\le U$ by [I](Cubic.md), $C_T(E)=R$, and all nonzero elements of $A=\Omega_1 Z(U)$ have centralizer in $H$. As in Z put $D_0=UR/R$, $R_0=R\cap U$.

**Proposition C2.** With the primitive inputs of [M1](Module.md), one has $[E,E^a]=1$ for every $a\in P$. Thus $V=A\langle E^P\rangle$ is elementary and normal in $Y=UPT_1$.

## 1. Equality data on the simple space

The module $E$ is simple. Indeed it has a nontrivial constituent by control, and has at most one by M1 applied to (1). There is no nonzero fixed vector, by control in $\Omega_1 Z(T)$, and no trivial quotient by the odd orbit sum of [22.4 §5](../T22/Inactive.md). These two exclusions prove simplicity.

We detail the equality inputs since here (1) is not assumed to come from a largest subgroup. The alternatives are as follows.

* The action is a signed product of natural binary planes, with independent cyclic threes and all individual shears, and the transitive permutation group of coordinates in $W$. This is [StrongSolvable §§2–3](../../HighRank/large/StrongSolvable.md) up to the last use of largest subgroups. The fixed space of the ternary normal subgroup is zero by simplicity. Its independent inverted threes give at most three coordinates by the original lift test in M2, so there are one or two by transitivity.
* The action is on a direct sum of one or two natural two-spaces over $k=\mathbf F_q$, $q=2^f>2$, with the independent special linear groups, possibly with 2-power field actions and permuting the planes transitively. Or there is a direct sum of one or two deleted five-letter spaces with independent $S_5$ actions. Indeed use [StrongLine §§1–2](../../HighRank/large/StrongLine.md) on (1), and then in §3 use $W$-conjugates of this single subgroup to cover the transitive factors. The independent-factor argument there applies unchanged. The fixed part and the central submodule of the sum vanish by simplicity.
* The deleted nine-letter action of $S_9$ is the remaining case of [StrongAlternating §§3–5](../../HighRank/large/StrongAlternating.md). A nontrivial equality group has an individual transposition by its orbit count, forcing the full symmetric group. The constructed deleted submodule is all of $E$ by simplicity.

These are precisely the retained alternatives of M1. The action group is $X/C$ in each case, by the affine Frattini calculation, the triviality of the odd line kernels or the explicit deleted action, respectively. For a symmetric summand use the paired letters of the Sylow subgroup with one last fixed letter. The even-weight space is the sum of the binary planes on the pairs, with the last coordinate determined by parity. Use $q=2$ for all binary planes. In the natural case with one factor, including the affine case of one plane, the point stabilizer is $M/C$ since the translations are transitive on the other points and the full stabilizer contains $W$. This gives exactly the case of [O](Opposite.md).

In all cases with $n$ planes we have $n\le4$. Each has a distinguished first line $\Delta_i$ over $k$, the pair sum in a deleted action. In $W$ the product $F$ of independent shear groups is normal, with $W$ acting by semilinear maps and permutations, transitively on the planes. Every nontrivial equality group is a subproduct of full shear groups, by the same citations above, including the orbit calculation for symmetric summands. On $E$ the shear with parameter $t$ at $i$ adds $t$ times the second coordinate to the first. The centralizer of $F$ in $W$ is $F$ itself: a centralizer preserves each plane and its shear labels, has trivial field action and lies in the upper 2-group there.

## 2. Transitivity for the smaller normal subgroup

For $n>1$ the subgroup $D_0$ is transitive on the planes. Suppose it has a proper orbit. On the sum of the first lines of that orbit there is a nonzero fixed vector $v$ of the 2-group $D_0$. Then $v\in A$. But $v$ has a centralizer in $X$ escaping $H$. In the natural or signed case use an independent factor on an omitted coordinate. This cannot lie in $M/C$ since its $W$-translates and $W$ generate $X/C$. For the symmetric actions take the symmetric group on the omitted pair and the last letter of its summand. The vector $v$ has zero last coordinate there since it is a sum of pair sums. The translates of this triple group by $W$ give every transposition from the last letter in each summand, so again it cannot lie in $M/C$. This contradicts control of $v$.

## 3. The reciprocal shear groups

Suppose $B'=E^a$ does not commute with $E$ for some $a\in P$. These groups normalize each other inside $U$. The rank of the action of one on the other is the fixed codimension in the first, with the roles reversed. Thus M1 gives equality for both actions. Their shear supports are nonempty and invariant under the action of $U$, so are full by §2, also at the conjugate label since $U^a=U$. Consequently
$$
             [E,B']=\Delta=\bigoplus_i\Delta_i=\Delta^a,\qquad
                        E\cap B'=\Delta .
$$
Indeed each image consists of all the shears, and their common fixed spaces on the respective planes are just the first lines.

Put $J=C_U(E)=R_0$ and $J'=C_U(B')=J^a$. Since $J'$ centralizes $B'$, its image on $E$ centralizes $F$ and hence is contained in $F$. As it contains $B'$, the image is all of $F$. Reversing this argument gives
$$
    J J'=J B'=J'E,\qquad
    J=E K,\quad J'=B' K,\quad K=J\cap J',\qquad
                         [J,B']\le\Delta .
\tag{2}
$$
The group $J J'$ is the preimage of $F$ in $U$ in each of the two actions, so is normalized by $a$.

## 4. Comparing centralizers on a different module

Assume $n>1$. We show $O^2(X)$ centralizes $R/E$. Otherwise by the Frattini kernel argument there is a nontrivial simple binary $X$-factor $D$ of $(R/E)/\Phi(R/E)$. Its action kernel contains $R$ and is contained in $C$ by [N](Normalizer.md).

Choose an involution $b\in B'$ acting on just one plane by a nonzero shear. Choose $t\in U$ sending this plane to a different one. By (2), $[R,t]\le R\cap U=J$ and $[J,b]\le E$. Hence
$$
                           [D,t,b]=0 .
$$
In particular $C_D(b)$ is $t$-invariant, so it equals $C_D(b^t)$. In $X/C$ choose an element centralizing the image of $b$ but conjugating the image of $b^t$ to a noncommuting involution. In the natural case use an opposite-line interchange in the other factor, in the signed case the other rotation, and in the deleted case change one letter of the second pair to the last letter of that summand. In all cases these operations preserve the first shear.

Lift this conjugator to $g\in X$ with $b^g R=bR$. Indeed the two involutions in $X/R$ project to the same involution in $X/C$ and are conjugate by $C/R$ inside its preimage over the odd kernel. Therefore $g$ preserves $C_D(b)=C_D(b^t)$, making $b^t$ and $(b^t)^g$ involutions with identical fixed space on $D$. Two such operators commute, since the image of each difference lies in its own kernel. Their images in $X/C$ would commute by the kernel condition on $D$. This contradicts the choice of $g$, proving the assertion.

Since $E\le J$, the assertion implies $J\triangleleft X$, using $J\triangleleft T$ and $X=T O^2(X)$. By (2) the group $B'$ centralizes $\Phi(J)$: the displacements of $J$ lie in $E\le Z(R)$ of exponent two. The normal closure of $B'$ therefore centralizes $\Phi(J)$. If $\Phi(J)\ne1$, it meets $\Omega_1 Z(T)$ nontrivially, so this normal closure is in $H$ by control. That would put $B'$ in $C$ since it lies in an $X$-normal subgroup of $M$, impossible. Hence $J$ and $J'$ are elementary.

## 5. The square calculation

Now $K$ is central elementary in $J J'$. Modulo $K$ choose the two axes $J/K$ and $J'/K$ with coordinates $x_i$ the second entries of $E$ and $t_i$ the parameters of $B'$ on $E$. By (2) the square of a lift is the vector
$$
                            (x_i t_i)_{1\le i\le n}\in\Delta .
$$
The maximal elementary subgroups of $J J'$ all contain $K$. Their images are exactly the $2^n$ choices of one axis in each coordinate. In fact a subspace with zero squares has each coordinate projection contained in the union of the two axes, hence by addition in one axis. Conversely the preimage of any full choice has exponent two.

For two such choices the codimension of their intersection in either group is $f$ times the number of differing choices. Thus every automorphism permutes the choices preserving these distances. Such permutations have order group dividing $2^n n!$: switches of individual bits move any vertex to the all-zero vertex, whose stabilizer permutes its $n$ neighbors faithfully since distances to the vertex and those neighbors determine every bit. Here $n\le4$ and $p\ge5$. The $p$-element $a$ must therefore fix each choice, contrary to $J^a=J'\ne J$. This excludes noncommutation for $n>1$. Proposition O covers $n=1$. Conjugating by $P$ proves the claimed elementary join, since $A$ centralizes $U$, and its normality follows from normalization by $U,P,T_1$. $\square$

The new argument only passes to an elementary quotient of $R/E$ and to binary simple factors thereof, with the kernel comparison in N on the original $X$. The last distance test has at most sixteen vertices. The bit switches in its count concern the permutation group of the choices, with no assumption that they lift to automorphisms of $J J'$.

