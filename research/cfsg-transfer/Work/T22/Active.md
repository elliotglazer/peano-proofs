# 22.6. The active case at rank three

We use [PROJECT](PROJECT.md) at $p\ge5$, with the escape and primitive module inputs [N](../T26/Normalizer.md), [M1 and M2](../T26/Module.md). Here N is used at elementary $p$-rank **three**. Indeed its proof after $N_G(T)\le H$ uses only conjugacy of the maximal $2$-locals of $p$-rank at least two, and $e_3(G)\le3$. Under [PROJECT](PROJECT.md) a $p$-plane moves into the Sylow of $H$ and containment gives that conjugacy. An escaping maximal local over $T$ exists by the same [U3](../../HighRank/large/UniqueThree.md) argument since every such local has $3$-rank at most three. The remaining applications of N use just the core and characteristic-two conclusions. All proper-section witnesses in M1 and M2 are for sections of this escaping proper local. The rank-three proof below does not assume a rank-four group of odd order in $G$.

Write $Q=O_2(H)$, $T\in\operatorname{Syl}_2(H)$, and suppose
$$
  Q\le U_*\triangleleft T,\quad S=T/U_*,\quad
  \sigma:T\longrightarrow S,\quad A=\Omega_1 Z(U_*).
$$
Then $A\le Q$ by characteristic two. Suppose a $p$-group $P\le H$ of elementary rank three normalizes $A$, with the action on $A$ extending to an action of $P\rtimes S$, agreeing with $T/U_*$ on $A$. The action of $S$ on $P$ is part of this hypothesis. Put $P_0=C_P(A)$ and assume

$$
        S\ \text{acts faithfully on}\ P/P_0.                       \tag{1}
$$

Suppose also one of the following holds.

* An elementary $p$-group of rank three in $H$ normalizes $U_*$.
* A plane $F$ at $p$ in $H$ normalizes $U_*$, with $r_p(\langle B,C_H(A)\rangle)\ge2$ for every line $B\le F$.

**Theorem 22.6.** These hypotheses are impossible.

In particular (1) does not require $P$ to be elementary abelian or a Sylow subgroup. The action of $S$ on $A$ is faithful by (1). We will arrange this hypothesis in [22.7](Kernel.md) by enlarging the kernel, without assuming a splitting in $H$.

## 1. Weights and the cost of an elementary subgroup

Call a nonzero subspace of $A$ controlled if normalized by a $p$-plane of $H$. By containment its normalizer in $G$ lies in $H$. We will transport this terminology by conjugation. Set
$$
              m=\min\{j>0:2^j\equiv\pm1\bmod p\}.
$$
Thus $m\ge2$, and $m=2$ only for $p=5$. For each elementary $B\le S$ of rank $b$ we have
$$
                          d_A(B)\ge m b .                           \tag{2}
$$

To see this take an abelian normal subgroup of $P/P_0$ maximal subject to $B$-invariance. On its order-$p$ layer $B$ acts faithfully by [22.1](Sectional.md). This step uses just the elementary subgroup argument there, valid in any rank. The layer acts faithfully on $A$. Its individual weights on extension to a splitting field therefore span its dual over $\mathbf F_p$. On an orbit of $2^h$ weights a fixed vector is determined by its component at a single weight. Thus the displacement is at least $2^h-1$ times the multiplicity. When $h>0$ there are at least $m$ distinct such orbits among the Frobenius translates, since the only scalar multiples in an orbit can be the weight and its negative by exponent two. Take one orbit per Frobenius class. Their permutation actions together are faithful on $B$, with ranks $h$ because $B$ is abelian. Hence $\sum h\ge b$, proving (2) by $2^h-1\ge h$.

We give three refinements. All descents of weight subspaces below are by adding the Frobenius translates. A Frobenius-invariant space is defined over the binary field by uniqueness of its reduced echelon basis. The binary dimension of that descent equals the dimension over the splitting field.

* For a nonidentity involution $u\in S$, $[A,u]$ contains a controlled subspace. Take a $u$-invariant elementary triple of $P$ by [22.1](Sectional.md). Some weight has nonzero difference by $u$. Its weight and its transform agree on a plane, which therefore normalizes this image of the weight space by scalar action, also after descent.
* For any $B$, take a $B$-invariant elementary triple $E\le P$ with faithful $B$-action. Such a choice is made in 22.1 by keeping the order-$p$ layer of the maximal $B$-invariant normal abelian subgroup of $P$ inside the triple. If an orbit of weights of $E$ has length one or two, the fixed space $C_A(B)$ contains a controlled subspace. Indeed $B$ has a nonzero fixed vector on that sum of weight spaces. On the plane where the weights agree, the action is by one scalar, giving the required subspace after descent. In particular this works if $d_A(B)=2b$. For $b>0$ equality in (2) implies that the layer used in proving (2) has only orbits of size one or two, with the stabilizer acting trivially on every corresponding weight space by equality of fixed dimensions. Hence $[A,B,B]=0$. On the triple $E$, an orbit of length at least four would then be impossible. Indeed two independent displacements applied to a vector in one weight space have four distinct weight components. At $b=0$ the assertion is immediate.
* On any $B$-orbit of $E$-weights of length $k\ge4$, the displacement **on $[A,B]$** costs at least $k-2$ dimensions. In fact on the corresponding sum of weight spaces, of dimension $kt$ at multiplicity $t$, the common fixed space and the coinvariant quotient each have dimension at most $t$, by the same single-coordinate calculation also on the dual. Thus the cost is at least $(k-2)t$. Including Frobenius translates gives at least $2(k-2)\ge4$.

## 2. The first reduction in the escape

Write $J=J(T)$ for the group generated by largest elementary subgroups. Equation (2) gives $J=J(U_*)$. Indeed an exception $L$ to containment in $U_*$ could be enlarged in rank by replacing it with $(L\cap U_*)A$, since $A\cap L\le C_A(\sigma L)$ and $d_A(\sigma L)\ge 2r_2(\sigma L)$. The normalizer of $J$ therefore lies in $H$ by either normalizer assumption. In particular $N_G(T)\le H$.

Take the minimal escape $X$ over $T$ of N, and put
$$
      M=X\cap H,\quad R=O_2(X),\quad C=\operatorname{core}_X(M),
      \quad O=O^2(X),\quad Z=\Omega_1 Z(R).
$$
Here $O$ is generated by odd-order elements and $X=OT$. Some largest elementary subgroup of $T$ crosses $R$, since otherwise $J=J(R)$ is normal in $X$. We claim
$$
                                  A\le R .                           \tag{3}
$$
Suppose the contrary. Then $O$ centralizes $Z$. Indeed otherwise the kernel of the $X$-action on $Z$ lies in $C$ by N, so $C_T(Z)=R$. The comparison in M2 makes $(L\cap R)Z$ largest for a largest $L$ crossing $R$, so $Z\le J\le U_*$. Thus $A\le C_T(Z)=R$, impossible.

Consequently $Z$ contains no controlled subspace of $A$, since otherwise $O\le H$ and $X=OT\le H$. This rules out $r_p(P_0)\ge2$ at once, since $\Omega_1 Z(T)\le Z\cap A$ by $C_X(R)\le R$ and $C_H(Q)\le Q$. Hence $P_0$ is trivial or cyclic. The latter assertion follows from the elementary odd $p$-group argument at the end of §6 below.

Put $A_0=A\cap R$ and $a=\dim A/A_0>0$. We have
$$
                   a\le d_{R/\Phi(R)}(A)\le d(\sigma R),            \tag{4}
$$
where $d(J_0)$ denotes the number of generators of a $2$-group. The action of $X/R$ on $R/\Phi(R)$ is faithful by characteristic two and the Frattini kernel bound, so M1 gives the lower bound on the elementary image $AR/R$. For the upper bound, $A$ centralizes $R\cap U_*$ and the remaining quotient is a quotient of the Frattini quotient of $\sigma R$.

## 3. Two labels

By the elementary pair lemma of [Chapter 6](../../RankTwo/06-fusion.tex#L215) used in [C §1](../T26/Crossing.md), some $x\in X$ has $\langle A,A^x\rangle$ not a $2$-group. Since $A\le Q\cap X\le O_2(M)$, each of $A^x\not\le M$, $A\not\le M^x$ holds. Use the conjugate notation $\sigma_x$ on $T^x$. Put
$$
 S_0=\sigma R,\qquad B=\sigma A_0^x,\qquad B'=\sigma_x A_0,
 \qquad b=r_2(B),\quad c=r_2(B').
$$
Both images are elementary of rank at most three by [22.1](Sectional.md), as (1) implies faithfulness on $P$. Also $B$ is normal in $S_0$ since $A_0^x$ is normal in $R$. All assertions have corresponding reversed forms. The subgroup $A_0\cap U_*^x$ has codimension $c$ in $A_0$, contains no controlled subspace at this label since $A^x$ centralizes it, and centralizes $A_0^x$. We have
$$
 \begin{split}
            m b&\le d_A(B)\le a+c,\qquad d_{A_0}(B)\le c,\\
            [A,B]&\le A_0,\qquad
               [A_0,B]\le A_0\cap A_0^x\le A_0\cap U_*^x .           \tag{5}
 \end{split}
$$
For the commutators use lifts in $A_0^x$, normality of $A$ in $T$ and of $A_0,A_0^x$ in $R$. In particular the third refinement of §1 gives **only orbits of length one or two** on the occurring weights of the chosen triple $E$, since $c\le3$.

Not both $b,c$ vanish. Otherwise $A$ centralizes $A_0^x$ and $A^x$ centralizes $A_0$. Since $[R,A]\le A_0$ and $[R,A^x]\le A_0^x$, both products of differences on $R/\Phi(R)$ vanish and the images there commute. The kernel of the action in $X$ is a $2$-group, contrary to the choice of $x$. More generally if $b>0$, then
$$
                            d_{A_0}(B)>0 .                           \tag{6}
$$
In fact take $1\ne u\in B\cap Z(S_0)$. If $B$ fixes $A_0$, then $[A,t,u]=1$ for all $t\in S_0$ since $[A,S_0]\le A_0$. Commutation gives $[A,u]\le Z$, contrary to the first refinement of §1.

## 4. The extraspecial alternative

Apply [22.5](FourGenerators.md) to $P,S$. In its extraspecial alternative let $D$ be the $S$-invariant group there, with $Z_D=Z(D)$. Then $a\le7$ by (4).

First suppose $Z_D$ acts nontrivially on $A$. For $1\ne u\in B$ we claim $d_A(u)>10$. Interchange the labels if needed so $b>0$. On any nontrivial $Z_D$-weight space the dimension is at least $p^2$. Indeed choose a symplectic basis on $D/Z_D$, and diagonalize the lifts of the first two mutually orthogonal vectors of a maximal isotropic plane on that space. Their two dual vectors translate the eigenvalue pair independently through all $p^2$ possibilities by commutation. If $u$ inverts $Z_D$, it exchanges two such spaces. Otherwise it acts nontrivially on $D/Z_D$ by faithfulness in 22.5. Choose a nonzero vector it negates and an exactly inverted lift $v$, by taking the difference of any lift and its transform, with nonzero projected multiple since $p$ is odd. On the nontrivial $Z_D$-weight space the $p$ eigenvalues of $v$ have equal multiplicity at least $p$, since $v$ has a conjugate $vz$ with $z$ generating $Z_D$. Their inverse pairs give displacement at least $p(p-1)/2$. There are at least $\operatorname{ord}_p(2)\ge3$ such $Z_D$-weight spaces by Frobenius. This proves the claim, contradicting $d_A(B)\le a+c\le10$.

Thus $Z_D\le P_0$. Since $P_0$ is cyclic and $D$ has exponent $p$, $P_0\cap D=Z_D$. The elementary four-space $D/Z_D$ acts faithfully on $A$ with $S$-action. Choose $1\ne u\in B\cap Z(S_0)$ as before. For any $t\in S_0$, the displacement $[A,t,u]$ is zero. Otherwise its image from some individual weight space of $D/Z_D$ is nonzero and has support on at most four weights. On some line of the four-space these four weights agree, since at most three differences must vanish. That line therefore normalizes the image and the same holds after descent. Its preimage in $D$ is an actual elementary plane. This gives a controlled subspace of $[A_0,B]$, impossible by (5). As before $[A,u]\le Z$ follows by commutation, a contradiction. This use of four dimensions is entirely in a quotient of $D$.

## 5. The four-generator alternative

Now $a\le4$. For $m\ge3$, (5) and its reverse imply $b,c\le2$, and equality with two on either side forces $b=c=2$, $a=4$, $d_A(B)=6$. Thus $A_0\cap U_*^x=C_A(B)$ by equality of dimensions. The latter contains a controlled subspace by the orbit assertion following (5) and §1, impossible.

Suppose $m=2$, so $p=5$. We show that $b\ge2$ implies the existence of a binary plane
$$
        W_0\le [A,B]\cap C_A(B)
$$
each of whose nonzero vectors is centralized by a $p$-plane. Work with the faithful $B$-triple $E$ of §1. Its image on $A$ is $E/(E\cap P_0)$ with kernel of dimension at most one. The action of $B$ on this quotient has kernel of rank at most one by simultaneous signs. Thus some occurring weight of $E$ is moved by $B$. We already know all orbits have size at most two.

If any orbit consists of $\lambda,-\lambda$ with $\lambda\ne0$, take on that pair a nonzero $B$-fixed vector in the displacement subspace. Such a vector exists by the $2$-group action on the nonzero displacement space of the pair. Adding the Frobenius translates and descending gives at least two binary dimensions, since $2\lambda\ne\pm\lambda$ at five. The plane killing $\lambda$ centralizes that sum, as required.

Otherwise a moving orbit has two independent weights. Indeed any proportional pair exchanged by an involution would be opposite. Its four Frobenius translates are distinct. The sum on these orbits costs at least four dimensions per unit of multiplicity. By (5) the whole displacement is at most seven, so the multiplicity is one. The stabilizer of either weight has rank $b-1$ and acts trivially on all four orbits, since a $2$-group acts trivially on a one-dimensional weight space. By (2) the remaining spaces must therefore cost at least $2(b-1)$. At $b=3$ this is impossible. This proves the assertion for $b=3$, and now (5) would give $d_{A_0}(B)\le c-2\le1$, contradicting $d_A(B)\ge6$ and $a\le4$. Indeed $W_0\le A_0$ projects injectively under $\sigma_x$ since each of its nonzero vectors is controlled. Its span with $A_0\cap U_*^x$ is fixed by $B$. Thus $b,c\le2$ by symmetry.

Return to the independent pair for $b=2$. Here $d_A(B)\le6$, so the remaining spaces cost exactly two, already on the rank-one stabilizer. No other nonzero $E$-weights can contribute. Any nontrivial action on a fixed nonzero weight costs at least four by Frobenius, and another independent pair does so as well. On the zero-weight space, therefore, that involution has displacement two and the same fixed space as $B$. Its two-dimensional image is fixed by $B$ and centralized by $E$. This gives $W_0$ also in this case. The same injectivity now yields $d_{A_0}(B)\le c-2\le0$, impossible by (6).

It follows for every $p\ge5$ that $b,c\le1$. Take $b=1$ by reversing if necessary. Then $d_{A_0}(B)=c=1$ by (5) and (6), so
$$
        [A,B]\le A_0\cap C_A(B)=A_0\cap U_*^x
$$
by the involution action. The first refinement of §1 is a final contradiction. This proves (3).

## 6. Ending the argument

We include the assembly to specify the use of [S §§1–3](../T26/Strict.md). With $A\le R$ the two rank inequalities (5) with $a=0$ show $V=\langle A^X\rangle\le U_*\cap R$ elementary abelian. This deduction uses the projection inequalities for every $x$, independently of the noncommuting pair chosen in §3. Choose a largest elementary $L\le T$ outside $R$. Write $B_0=L\cap R$, $j=r_2(L/B_0)$ and $k=r_2(B_0/C_{B_0}(V))$. The successive kernels and replacement proof of [22.2 §4](TwiceAny.md) gives
$$
                 2k\le d_V(B_0)\le d_V(L)\le j+k.
$$
If $k=j$, take any $A^x$ first in that kernel calculation. Its fixed codimension under $B_0$ is twice the rank of the action and $C_V(L)=C_V(B_0)$. Thus $L$ centralizes a controlled subspace there by §1. This puts $L\le H^x$ for every $x$, hence $L\le C\cap T=R$, a contradiction.

As $k<j$, the single-factor argument of [22.2 §7](TwiceAny.md) through $[V,R,O]=1$ applies without change. Its cost input per nontrivial simple factor is M1, and the nontriviality input is that $A$ is normalized by $P$. If $\sigma R\ne1$, lifting an involution of this image gives $[A,u]\le[V,R]$. The controlled subspace in §1 puts $O\le H$, impossible. Thus $R\le U_*$. Now $A\le\Omega_1 Z(R)$ and [T](../T26/Transport.md) under the first normalizer hypothesis or [22.3](TransportPlane.md) under the second gives $[A,O]=1$. Again $O\le H$, proving the theorem.

For clarity, the elementary odd $p$-group fact used in §2 follows also from 22.1 with trivial acting group. At rank one a maximal abelian normal subgroup $F$ is cyclic and self-centralizing. The quotient embeds in the cyclic $p$-part of $\operatorname{Aut}(F)$ as computed there. If nontrivial, choose $x$ over an order-$p$ subgroup in this quotient. Its conjugation on $F$ is raising to $1+k p^{a-1}$ with $p\nmid k$ and $|F|=p^a$, $a\ge2$. Then $x^p\in C_F(x)=F^p$, and $(xv)^p=x^p v^p$ on $F$ by the sum of the $p$ exponents modulo $p^a$. Adjusting $x$ gives an order-$p$ element outside $F$, which commutes with the order-$p$ line in $F$, impossible.

The field, subgroup, composition series and quotient calculations are bounded by [22.4](Inactive.md) and [22.2 §8](TwiceAny.md). The additional extraspecial calculations use matrices of size four over $\mathbf F_p$ or the given $A$ after that same scalar extension. The pair lemma is used in its internal finite form, without a classification theorem for the ambient group.
