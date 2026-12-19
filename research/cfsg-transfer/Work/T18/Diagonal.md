# Simultaneous signs in the pointwise stabilizer

Use [Moving](Moving.md). The additional input here is the **equality description** in [T17, Primitive, (R1)](../T17/Primitive.md). We give the argument on the original groups, adapting the commutator pairings and first transport of [T17, Tensors](../T17/Tensors.md) and [T17, Transport §§1–2](../T17/Transport.md). There is no assumption here that $M$ has no transvections. In fact it has both individual signs.

**Theorem D.** Let $H$ be minimal escaping and $H\le N_G(U)$, with all the inputs above. Set $H_0=C_H(U)$, $Q=O_2(H)$ and $Q_0=Q\cap S$, where $S=C_T(U)$. Then
$$
                           \rho(Q_0)=\Sigma .
$$
In particular only the independent two-sign case remains.

## 1. The joint evaluation

Here $H=H_0T$, $H_0$ has index two in $H$ and $Q_0=O_2(H_0)$ since $H_0\triangleleft H$. Write $L=O^2(H)$, so $L\le H_0$ and $H_0=SL$. By Pairs, §4, $\rho(Q)$ is a nontrivial normal subgroup of $\Delta$ and therefore contains $d$. Consequently $\rho(Q_0)$ is either $\langle d\rangle$ or $\Sigma$, as it is normal under $T$. Assume the former for contradiction.

The group $L$ centralizes $\Omega_1 Z(Q_0)$. Indeed $L$ centralizes $\Omega_1 Z(Q)$ by Pairs, §4. If $Q>Q_0$, on the first space $Q/Q_0$ acts by an involution or trivially and the fixed subspace belongs to the second space. The image of $H$ commutes with this operator because it normalizes a group of order at most two. The displacement operator embeds the quotient by the fixed space into that fixed space. Hence odd-order elements of $H$ centralize the whole first space by iteration.

Put $X=\langle V^H\rangle$ and $X_i=\langle V_i^L\rangle$. These groups are elementary abelian in $Q_0$ by (9), (11) of [Pairs](Pairs.md), and $X=X_1+X_2$. For $h\in L$ let $\lambda_h:Q_0\to\mathbb F_2$ be the form recording the diagonal sign on $V^h$. Thus for $b\in Q_0$,
$$
                        [v_i^h,b]=\lambda_h(b)u_i .
$$
The sign coordinates agree for both $i$. Let $W=\langle\lambda_h:h\in L\rangle$. This is an $H$-module for conjugation, since $T$ permutes the two initial coordinate planes and preserves the diagonal sign. Each $\lambda_h$ is fixed by $Q$, since $Q\le T^h$ and the diagonal sign is central in $\Delta$. The initial $\lambda_1$ is fixed by $T$.

The commutator map into functions on $Q_0$ is linear on $X$ because its displacements belong to $U$. Its image in $\operatorname{Hom}(Q_0,U)$ and its kernel are
$$
                     W\otimes U,\qquad F=C_X(Q_0) .
$$
Here $H_0$ fixes the second tensor factor and $T$ permutes the two basis vectors. The kernel $F$ is fixed by $L$ by the first paragraph. The module $W$ must have a moving factor since otherwise all odd-order elements fix $X$ by iteration, contrary to $H\nleq M$.

## 2. Equality and the two copies

For every largest elementary $A$ of $T$ we have $A\le S$. Indeed comparison with $C_A(V)V$ requires its image on $V$ to have rank at least its fixed codimension, which by Pairs, §2 gives only the trivial group, an individual sign or $\Sigma$. Put $B_*=A\cap Q=A\cap Q_0$ and use $a,b$ of Moving, §1. If $m$ is the number of moving factors of $W$, the evaluation map and (R) give
$$
                2ma\le d_X(A)\le a+b,\qquad
                2b=d_X(B_*)\le d_X(A).
$$
Indeed $A$ fixes $U$ and the two tensor coordinates are acted on in the same way. Restriction of $W$ to $B_*$ has rank $b$ by duality with the action of $B_*$ on $X$. The upper bound is (12).

There is a largest $A$ outside $Q$. Otherwise all are in $P$ because their images lie in $\langle d\rangle$, so $J(T)=J(P)=J(Q)$ would be normal in $H$ and $N_M(P)$, impossible. Hence $m=1$, and for every largest $A$,
$$
                 a=b,\quad d_X(A)=2a,\quad d_W(A)=a,\quad
                             C_X(A)=C_X(B_*).                     \tag{14}
$$
In fact all largest subgroups lie in $P$. An individual sign image would give $B_*\le P$, so $V\le C_X(B_*)$ contradicting (14). For image $\Sigma$ replace $A$ by $C_A(V_2)V_2$. This has the same order since both the loss and gain are factors of two, and has just the first sign as image, already excluded.

Put $J=J(T)=J(P)$, $E=\Omega_1 Z(J)$. We have $X\le J$ since $C_A(X)X$ is largest by (14). Set $W_0=C_W(L)$. The quotient $D=W/W_0$ is moving irreducible. To see this, it has no nonzero $L$-fixed vectors, by iteration for odd elements lifting a fixed coset. Any simple submodule therefore uses the unique moving factor. The quotient by that submodule has trivial $L$-action. The projected $\lambda_1$ generates $D$ under $H$ and is $T$-fixed. If it were nonzero in this latter quotient, summing its $H$-orbit in $D$, which has odd cardinality, would give a nonzero $L$-fixed vector there. This is impossible. Thus $D$ is simple. Writing $X_0=C_X(L)$, we have
$$
                      X/X_0=D\otimes U,\qquad V\cap X_0=U.       \tag{15}
$$
Indeed the preimage of $W_0\otimes U$ is fixed by $L$ by the same odd iteration. The projection $e$ of $\lambda_1$ in $D$ is nonzero, and $V$ projects to $e\otimes U$. Also $X_0\le E$: all largest actors fix it by (14) because (15) accounts for their full fixed codimension. In (15) the entire preimage of $C_D(A)\otimes U$ in $X$ is $C_X(A)$ for each largest $A$, again by equality of codimensions.

## 3. The possible moving modules

We detail the exact use of the equality input (R1). The moving module $D$ attains equality for the nontrivial projections of largest groups, and $T/Q$ acts faithfully on $D$ by the kernel test in Moving. Its description is one or two binary planes in the solvable case, otherwise one or two separate natural modules for $\mathrm{SL}_2(2^n)$ or the five-letter deleted modules. More than one coordinate is permuted transitively by $T/Q$.

In the larger-field natural case take the normalizer of the product of the inner translation groups in $H/Q$. It contains $T/Q$ since these are its intersections with the simple factors, and is proper since the opposite inner translations do not preserve the chosen lines. Thus its preimage lies in $I=H\cap M$ and fixes $\lambda_1$ since $I$ acts on $V$ through $\Delta$. But the torus in each coordinate acts by all nonzero field scalars on the translation-fixed field line there. The vector $e$ would be zero, impossible.

In the binary plane case $e$ has as its coordinate on each plane the fixed vector of the corresponding sign. In the five-letter case it has the vector of four ones omitting the letter fixed by the Sylow group in that coordinate. To check the second assertion, the image of $J$ includes both disjoint transpositions on every coordinate. This follows from the equality description of the largest groups, conjugating by $T$ to cover the coordinates and both transpositions. Thus the group contains each full $S_5$ in the action on $D$. The product of the four-letter stabilizers on those coordinates is normalized by $T/Q$ and with it generates a proper subgroup, hence fixes $e$ as before. Its fixed vectors on the even-weight module are the stated line. In both cases transitivity makes all coordinate projections nonzero.

Index the individual sign vectors by $k$, one on each binary plane or the two disjoint pair indicators on each deleted module. Write $e_k$ for these vectors. With the natural alternating form on a plane and the dot product on the even-weight space, the corresponding signs act as
$$
                         y\longmapsto y+(y,e_k)e_k .
$$
The forms are nonsingular and the $e_k$ span a totally isotropic space of half the dimension. These signs together give the image of $J$. In particular $e=\sum_k e_k$. There are at least two indices. Indeed in the single plane case $|T/Q|=2$ by (R1) and $JQ=T$ because $J\nleq Q$. But $J\le P$ and $PQ<T$, since its intersection with $S$ has only diagonal signs. This is impossible.

## 4. The action on $X$ and the tensor subgroups

Let $H_*=\langle J,L\rangle$. This group fixes $X_0$ and $U$ pointwise. It induces on $D$ the product of the separate $S_3$ or $S_5$ actions. On $X$, after choosing a suitable linear complement to $X_0$, its action consists of these coordinate actions and displacements
$$
                 y\otimes u\longmapsto (y,r)u\in U\le X_0,
                         \qquad r\in D .                           \tag{16}
$$
Here and below the displacements are added to the original vector.

We justify this splitting in the action, following [T17, Tensors §1](../T17/Tensors.md). In the kernel on $D$ the displacement group lies in $\operatorname{Hom}(D\otimes U,X_0)$ and is a $2$-group. Its elements are induced already by members of $Q\cap H_*$ by Sylow lifting, because the kernel on $D$ modulo $Q$ is odd by the core test. Since $H_*\le H_0$, their maps are precisely of evaluation type (16) by the construction of (15). Conversely the evaluations furnished by all $B_*$ and their $H$-conjugates span the entire space of such evaluations, since at least one is nonzero by $a=b>0$ and $D^\vee$ is irreducible under $H$. They lie in $H_*$ because $H_*$ contains $L$, hence is normalized by $H$ when the image of $J$ modulo $L$ is normal in $H/L$. For this last normality, $H/L$ is a $2$-group generated by the image of $T$, which normalizes $J$.

Choose any linear complement to $X_0$. The off-diagonal blocks of lifts, multiplied on the right by the inverse of the quotient action in left-action notation, give a crossed homomorphism modulo (16) on the product of the coordinate groups. This follows by block multiplication. The coefficient module is a sum of copies of the separate dual coordinate modules, since $H_*$ fixes both $U,X_0$ and (16) embeds a copy in the multiplicity space of each coordinate. Choose a basis extending its multiplicity vector to see the quotient decomposition directly. These crossed homomorphisms are principal. For the planes, average on the normal product of rotations. For a deleted coordinate, restrict to the normal product of alternating groups. A cocycle into the permutation space at that coordinate, evaluated at one letter on its stabilizer, gives a homomorphism to the additive binary group which vanishes since the stabilizer is generated by elements of order three. Choose $g$ taking that letter to $i$ and define $x_i$ to be component $i$ of the value at $g$. The cocycle identity gives independence of the choice and shows the values are $x+hx$ at $h$. Add a constant vector to achieve even weight. In either calculation after subtracting the principal cocycle, the remaining one vanishes on a normal subgroup with zero fixed space, hence vanishes by comparing the values at $hn$ and $(hnh^{-1})h$. Adjusting the complement proves (16).

Choose $f_k$ dual to $e_k$ and perpendicular to all other $e_l$. With the chosen complement define
$$
       Y_k=E+(f_k\otimes U),\qquad
       C_k=[Y_k,J]=U\oplus(e_k\otimes U).
$$
Here $+$ denotes the product of commuting elementary groups. We have
$$
 \begin{gathered}
 Y_k\le J,\quad Y_k\triangleleft J,\quad C_k\le E,\quad
           C_k\cap V=U,\\
     (Y_k/E)\otimes(J/C_J(Y_k))\ \simeq\ C_k
           \quad\text{by commutation}.                           \tag{17}
 \end{gathered}
$$
Indeed $C_X(J)$ is exactly the preimage of the sum of the $e_k\otimes U$ by (14)–(15). For a largest $A$ whose projected signs have support $I_A$, its subgroup $B_*$ has $|I_A|=a$ independent evaluations by (14), vanishing on the fixed space of those signs. Thus they are exactly the evaluations in the span of the corresponding $e_k$. Displacements of lifts of the signs in $A$ must also vanish on that fixed space, so can be canceled by $B_*$. This gives independently each pure sign and its evaluation in the image of $A$. On $f_k\otimes u$ they give respectively $e_k\otimes u$ and $u$. These computations prove the tensor assertion. The intersection with $V$ follows from (15) and $e=\sum e_l$ with at least two summands.

## 5. Transport through the normalizer of $P$

Allow as labels $i$ now all the $Y_k,C_k$ just constructed and all their simultaneous transports by $N_M(P)$, using the same $J,E$ since $J=J(P)$. Each distinguished plane $D_i=C_i\cap V$ is the transport of $U$. It is obtained by fixing the second factor of the commutator tensor, namely the individual evaluation in (16).

Any two $Y_i,Y_j$ commute. Otherwise the pairing in (17) forces $[Y_i,Y_j]=C_i=C_j$ with the two tensor factors interchanged. Indeed any nonzero image of $Y_j$ in $J/C_J(Y_i)$ has common kernel exactly $E$ on $Y_i$, so $Y_i/E$ maps injectively and then bijectively onto $J/C_J(Y_j)$. Interchanging roles gives the opposite map. In the commutator tensor the planes $D_i,D_j$ obtained by fixing opposite factors meet in a line, since the two factors have dimension two. This contradicts $D_i=C_i\cap V=C_j\cap V=D_j$. We shall also use this elementary tensor argument inside two conjugates of $J$. If each tensor subgroup lies in the other's domain and they fail to commute, the full commutator spaces must coincide. The same proof applies since the respective kernels are precisely the centralizers within the tensor subgroups.

For every largest $A$ and every label $i$, either $Y_i\le A$ or $[Y_i,A]=C_i$ and $|A:C_A(Y_i)|=4$, $A\cap Y_i=E$. This follows for the initial labels from the supports in §4, and transports because $N_M(P)$ preserves the largest groups of $P$, which are exactly those of $T$. Thus $C_A(Y_i)Y_i$ is always largest. Put $J_i=J(C_J(Y_i))$. It is generated by the largest groups containing $Y_i$, and $Y_i\le Z(J_i)$. Each $Y_j$ lies in $J_i$: take a largest subgroup containing $Y_j$ by replacement there, then replace with $Y_i$ using commutation.

For clarity we give the first transport on an initial $i$ explicitly. Choose $A$ and $a\in A$ inducing the pure sign at $i$ on $X$. There is an involution $g$ conjugate to $a$ in $H_*,$ with $ag$ of odd order, interchanging the fixed sign line with an opposite one in that coordinate. In the deleted case choose a three-cycle on the pair of the transposition and the omitted letter in the quotient $H/Q$. In the binary case work in the normal $3$-subgroup of $H/Q$ from (R1), choosing a lift of a rotation at $i$ modulo its Frattini subgroup fixed by the other signs by odd fiber size. Replacing the lift $b$ by $b^{-1}b^a$ makes it inverted by $a$ without losing that direction. In both cases lift this odd element into $H$, again take $b^{-1}b^a$ and raise to the full $2$-part of its order to get an odd $c$ inverted by $a$, still inducing a nonzero rotation. Put $g=ac$. The new sign moves $e$ in (15), so $g\notin M$.

We have
$$
                  Y_i\triangleleft\langle J,g\rangle,\qquad
                       J_i^g=J_i,\qquad C_i^g\ne C_i .
$$
To see the first assertion put $Z_*=\Omega_1 Z(J(C_T(X)))$. The group $C_T(X)=C_Q(X)$ is normal in $H$ by the core test. Its largest elementary groups are largest in $T$ by (14). They all contain $X$ and $E$, hence $Y_i\le Z_*$. Since $Z_*$ belongs to the largest $C_A(X)X$, we have $[Z_*,a]=[X,a]$. Conjugating from $a$ to $g$ inside their dihedral group, $[Z_*,g]$ is contained in $Y_i$: modulo $X_0$ it is in the opposite sign plane tensored with $U$, and this sign vector pairs trivially with all $e_l$ except $e_i$. Here $X_0\le E$ and $C_X(J)$ contains the lifts of all the $e_l\otimes U$. This proves $g$ preserves $Y_i$. Every largest subgroup in $J_i$ projects modulo $Q$ into the other signs. Therefore its conjugate by $g$ still lies in $T$ by commutation in that quotient and centralizes $Y_i$, proving $J_i^g=J_i$. The inequality of the commutator spaces follows already on $X/X_0$.

Suppose $g$ does not centralize some $C_j$. Then $C_j^{ga}\ne C_j^g$. Otherwise $a^g$ preserves $C_j$ and $a$ centralizes it. Since $a,a^g$ generate $\langle a,g\rangle$ by odd order of $ag$, both act trivially by conjugacy, a contradiction. Now $Y_j^g,Y_j^{ga}$ are inside $J_i$ and commute by the tensor comparison in $J^g,J^{ga}$ and inequality of their commutator spaces. Put $A'=C_A(Y_i)Y_i$. The centralizers of these two groups in $A'$ agree because $[A',a]\le Y_i\le Z(J_i)$. If $A'$ acts nontrivially on them then $C_{A'}(Y_j^g)Y_j^g$ is largest by transport of replacement, since $(A')^g\le J_i$. This largest subgroup centralizes $Y_j^{ga}$, so contains it. Consequently $[A',Y_j^{ga}]\le[A',Y_j^g]$, contrary to the two full four-spaces being distinct. Thus $Y_j^g\le A'$, giving $[Y_j,A^g]\le Y_i$. Together with $[Y_j,J]\le E$ this proves
$$
                            [Y_j,\langle J,g\rangle]\le Y_i
$$
since $a,a^g$ generate the dihedral group.

As $Y_i\le Z(J_i)$, the last containment makes $[Y_j,J_i]$ invariant under $g$. If nontrivial it would be $C_j$ by the largest groups generating $J_i$, contrary to $C_j^{ga}\ne C_j^g$ and $a$ centralizing $C_j$. Thus $Y_j$ centralizes $J_i$. For any largest $A''$ this puts $Y_j$ in $C_{A''}(Y_i)Y_i$ by maximality, so $[Y_j,A'']\le C_i$. Hence $C_j=C_i$. This proves that $g$ centralizes $C_j$ whenever $C_j\ne C_i$.

For every $m\in N_M(P)$ moving $U$, the corresponding $C_i^m$ is different from $C_i$ by (17), so $g$ fixes $U^m$ pointwise. Those planes span $V$: each of the nonzero vectors of either coordinate plane occurs in a pair other than the initial pair, by the independent rotations. Thus $g\in C_G(V)\le M$, the final contradiction.

## 6. Arithmetic and interfaces

The only new catalogue input is the equality part of (R1), with the same hypotheses as Moving, §1. The rest consists of bilinear maps on the displayed binary spaces, the cochain adjustment by explicit finite averaging or point stabilizers, and subgroup and conjugation computations in the given group of order $n$. Odd fibers are subsets of quotients of that group. The tensor spaces are coded by matrices with dimensions at most $n^2$ and all cochain choices by functions on sets of size at most $n$ into those finite spaces. These as well as the normal subgroup and maximal elementary tests admit primitive recursive bounds. The argument therefore gives the same conditional implication over $I\Sigma_1$ and excludes the diagonal case on the original group.
