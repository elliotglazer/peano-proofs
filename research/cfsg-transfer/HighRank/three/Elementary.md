# The solvable action at an elementary abelian Sylow subgroup

Assume the hypotheses of [Cyclic](Cyclic.md), put $D=H/O_{3'}(H)$, $R=O_3(D)$, and suppose $\Sigma\in\operatorname{Syl}_2(D)$ is elementary abelian, of currently unrestricted rank. This note distinguishes the action on $R$ from the full group $D$.

**Theorem.** The image $D_1=D/C_D(R)$ is solvable, with normal odd complement to the image $\Sigma_1$ of $\Sigma$, and $r_2(\Sigma_1)\le3$. If $C_D(R)$ has odd order, then $D$ itself is solvable. In this case either the alternatives of [Four](Four.md) hold, or $D=R\rtimes\Sigma$ with $\Sigma$ elementary abelian of order eight. In the latter case
* the nontrivial signs on $R/\Phi(R)$ include three independent ones, contain no dependent triple of distinct signs, and belong to the affine plane of signs inverting a single involution of $\Sigma$,
* there is another description using a normal abelian subgroup $A$ of rank three with $C_R(A)=A$, on which $\Sigma$ induces all diagonal signs. An involution $t\in\Sigma$ inverts $A$ with $[R,t]=A$ and $R=A\rtimes C_R(t)$.

The two choices of involution in these descriptions need not coincide.

## 1. Bounding the rank of the image

The following works for an elementary abelian 2-group $S$ acting faithfully on any odd $p$-group $P$. Choose an abelian subgroup $A$ normal in $P$, invariant under $S$, maximal with these properties. Then $C_P(A)=A$. Otherwise the centralizer modulo $A$ is a nontrivial normal subgroup of $P/A$. Its intersection with $\Omega_1 Z(P/A)$ has a nonzero simultaneous sign vector for $S$, since it is an $S$-invariant space over the odd field. The preimage of this line is abelian because it is cyclic over its central subgroup $A$, and it is a larger invariant normal subgroup, impossible.

Any member of $S$ fixing $A$ pointwise has all its differences in $C_P(A)$ since conjugate elements induce the same action on $A$. The differences lie in $A$ and are inverted, hence trivial. Thus $S$ acts faithfully on $A$ and also on $\Omega_1 A$ by the successive powers argument for abelian groups. Simultaneous signs give
$$
                       r_2(S)\le r_p(A)\le r_p(P).                  \tag{1}
$$
In the case of equality throughout, all diagonal signs occur as transformations of $\Omega_1 A$ in a suitable basis. Choose $t$ inducing the negative identity. It inverts all of $A$ by sign splitting, so centralizes $\operatorname{Aut}(A)$ in the sense that its restriction commutes with every automorphism. Therefore $[P,t]\le C_P(A)=A$ and equality holds by inversion on $A$. Fixed-point lifting gives $P=A C_P(t)$ and the intersection is trivial.

Apply (1) with $S=\Sigma_1$, $P=R$. We have $r_3(R)\le3$ by the hypotheses, so $r_2(\Sigma_1)\le3$.

## 2. Solvability of the action

First, any odd-order normalizer action $N_{D_1}(\Sigma_1)/C_{D_1}(\Sigma_1)$ has order dividing $21$, since it acts faithfully over $\mathbf F_2$ in dimension at most three and the Sylow subgroup is abelian. An element of order seven in that action would be transitive on the seven nontrivial signs. Use the first upper central layer of $R$ moved by $\Sigma_1$ as in [Four, §1](Four.md). A nontrivial weight forces all seven there. If the layer is central this contradicts rank immediately. Otherwise the lifts of distinct signs commute and have order three by the calculation there, also impossible. Thus the action has order one or three.

If the action has order one there is a normal odd complement in $D_1$ by transfer to the abelian Sylow subgroup as in Four, §2. In particular $D_1$ is solvable by Odd Order. Suppose the action has order three. A lift of a generator normalizes a four-group $B\le\Sigma_1$ and cycles its three nonidentity elements, by the moving plane over $\mathbf F_2$. It acts compatibly on $R$. By faithfulness of $\Sigma_1$ on $R$ and Four, §1, $\Omega_1 Z(R)$ has rank three. Thus every three of $R$ lies in the centre. The kernel on $\Omega_1 Z(R)$ in $D_1$ is a 3-group by [Intersections, §3](../../B7/Intersections.md), using faithfulness on $R$. It remains to see that a subgroup of $\operatorname{GL}_3(3)$ with elementary abelian Sylow 2-subgroup of order at most eight is solvable.

Otherwise take a nonabelian simple section $L$ in such a subgroup, so $|L|$ divides $2^3\cdot3^3\cdot13$. By solvability of groups with just two prime divisors in this case [II, Chapter 5](../../Embedding/05-frobenius.tex), thirteen occurs. The number of Sylow 13-subgroups is greater than one, divides $216$ and is one modulo thirteen. The only possibility is $27$, as seen from $1,2,4,8$ times $1,3,9,27$. Thus the normalizer of a Sylow 13-subgroup in $L$ has the full 2-part of $L$, at least four by Odd Order and transfer. But in $\operatorname{GL}_3(3)$ the centralizer of the irreducible element of order thirteen is $\mathbf F_{27}^\times$, with normalizer inducing only the exponents $1,3,9$. Its 2-part is two. This bound passes to $L$ since the normalizer in a subgroup giving the section maps onto the quotient normalizer by Sylow conjugacy inside the preimage. This contradiction proves solvability of $D_1$.

## 3. Removing the normalizer action

A solvable group $B$ with elementary abelian Sylow 2-subgroup $S$ has $S O_{2'}(B)$ normal. Indeed modulo the odd core the Fitting subgroup is the 2-core and contains the abelian Sylow group by self-centralization. Thus $B/O_{2'}(B)$ is an extension of this elementary Sylow subgroup by an odd group acting faithfully. This odd group is an image of $N_B(S)$ by Sylow conjugacy inside $S O_{2'}(B)$. Its action is induced by the action on $S$ since $S$ injects modulo the odd core.

Apply this to $D_1$. By §2 the odd group has order at most three, and order three is impossible since $D_1$ is a quotient of $D$, which has no quotient of order three by [Three, §1](Three.md). Hence $D_1$ has normal odd complement to $\Sigma_1$ as asserted.

## 4. The self-centralizing case

If $C_D(R)$ is odd it is solvable by Odd Order and lies in $O_{2'}(D)$. Thus $D$ is solvable with normal odd complement $J$ obtained by lifting the one in $D_1$. Equivalently $C_D(R)\le R$ by self-centralization of the Fitting subgroup since $O_{3'}(D)=1$. The rank of $\Sigma$ is two or three by [Quaternion](Quaternion.md) and (1). At rank two apply [Four](Four.md).

Suppose the rank is three. If $J>R$, [Four, §4](Four.md) gives an irreducible prime-order group of order thirteen or five in the linear image of $D/R$, normal there. At thirteen $\Sigma$ would lie in a cyclic centralizer. At five it would act on the group of order five through a group of order at most two since it is elementary. The kernel would have rank at least two in a cyclic centralizer. Both are impossible. Hence $D=R\rtimes\Sigma$.

On $R/\Phi(R)$ the signs are nontrivial since there is no three-quotient, and they span the dual of $\Sigma$ by faithfulness. A dependent triple of distinct signs would give the quotient of [ThreeSigns](ThreeSigns.md), impossible. Choose three independent signs. A further sign can only be their sum in additive notation over $\mathbf F_2$, since each sum of two would give a dependent triple. Thus all signs take negative value on the unique involution sent to $-1$ by all three chosen signs. This gives the first description. The second follows from equality in (1).

## 5. The residual even centralizer

When $C=C_D(R)$ is even the solvability proved above concerns only $D/C$. In this case $O_{2'}(C)=Z(R)$. Indeed $J=O_{2'}(D)$ is solvable and has Fitting subgroup $R$, so $C_J(R)=Z(R)$. The odd core of $C$ lies there by characteristicity. Also $C/Z(R)$ has no nontrivial solvable normal subgroup. Its odd core is trivial. A nontrivial normal 2-subgroup would lift to a central extension by $Z(R)$, a direct product of $Z(R)$ and its Sylow 2-subgroup by centrality. Taking the full 2-core in the quotient would therefore give a nontrivial characteristic 2-subgroup of $C$, impossible by $O_{3'}(D)=1$. This excludes any solvable normal subgroup by its Fitting subgroup.

Consequently a nontrivial even centralizer supplies a normal product of simple groups in $C/Z(R)$, all with elementary abelian Sylow 2-subgroups, while the rest of the action on $R$ is solvable. We have not excluded such a product. All the rank descents above concern elementary subgroups of 3-groups or the stated odd abelian sections. They do not assume monotonicity of elementary rank under general quotients.
