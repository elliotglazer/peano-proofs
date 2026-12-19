# A binary exit from the odd core

Assume characteristic two at every full 2-local of a finite group $G$. Fix an odd prime $p$ with $e_p=m\ge4$. Let $P$ be Sylow at $p$, $A=A(P)$ the weak core, and $\Sigma$ its component of triples, as in [Signals](Signals.md). Throughout, an elementary subgroup whose triples are in $\Sigma$ can be used without assuming it lies in $P$. Every triple of $A$ is in $\Sigma$ by Sylow conjugacy in $A$. Every triple of $\Sigma$ lies in $A$ by [Graph §§4–5](../../B7/Graph.md).

**Theorem R.** If $A$ has a nonidentity normal odd-order subgroup, then $p=3$, $e_3=4$, and every maximal 2-local $M$ realizing $e_3$ has all characteristic abelian subgroups of $O_2(M)$ cyclic. In particular this is a [T27](../T27/PROJECT.md) binary witness. No condition on the $\Delta$ groups, higher primes or catalogue sections enters this implication.

## R1. What one involution forces

Call an involution $t$ eligible here if it commutes with a triple $B\in\Sigma$. Then $t\in A$ and
$$
                  S_t=O_2(C_G(t))\le A,\qquad C_G(S_t)\le S_t.        \tag{1}
$$
Indeed $t$ belongs to a marked plane centralizer. The triple $B$ normalizes $S_t$, so coprime generation by the centralizers of its planes puts $S_t$ in $A$. The full centralizer of $t$ is a 2-local, and $t\in S_t$, so characteristic two gives the last containment.

For $1\ne F\triangleleft A$ of odd order, the subgroup $C_F(t)$ is normalized by $S_t$ and normalizes $S_t$. Thus they commute, by coprime orders, and (1) gives $C_F(t)=1$. The injection $a\mapsto a^{-1}a^t$ on $F$ is surjective by finiteness. Its values are inverted by $t$, so $t$ inverts $F$ and $F$ is abelian. No four-group can have all three of its involutions eligible, since the product of two inverters centralizes $F$.

## R2. The 2-groups seen by hyperplanes

Choose $E$ elementary of order $p^m$ in a 2-local. By conjugating, suppose $E\le P$. For each 2-local $M$ containing $E$, put $Q=O_2(M)$. It is nontrivial and the action of $E$ on $Q$ is faithful by characteristic two. The following statements hold whenever $F$ is as in R1.

1. Every $E$-invariant abelian subgroup $Y$ of $Q$ is cyclic.
2. If $D\le E$ has rank at least three, the group $C_Q(D)$ has at most one involution.

For the first, split the elementary subgroup of $Y$ killed by two as a direct sum of irreducible binary $E$-spaces. A splitting is obtained by averaging projections, since $|E|$ is odd. On each nonzero irreducible summand a hyperplane of $E$ acts trivially. For example the simultaneous eigenvalues over a finite splitting field give such a hyperplane with nonzero fixed space, hence the entire summand by irreducibility over the base. If a summand had dimension at least two it would contain a four of eligible involutions. If all summands are one-dimensional they are trivial modules, again allowing at most one dimension in total. A finite abelian 2-group whose subgroup killed by two has order at most two is cyclic, by induction on the order of its image under squaring and lifting a generator. This proves 1. For 2, a nontrivial 2-group with two distinct involutions contains a four, by taking a central involution and any other one. All involutions of $C_Q(D)$ are eligible.

In particular every characteristic abelian subgroup of $Q$ is cyclic. This is exactly [the symplectic-type condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L548-L549).

## R3. A small automorphism calculation

Let an elementary abelian group $B$ at an odd prime $p$ act nontrivially on a finite 2-group $T$ having a unique involution $z$. Then
$$
                     T\simeq Q_8,\qquad |B:C_B(T)|=3.                \tag{2}
$$
We give the proof without using a list of 2-groups with unique involution.

Choose $R\le T$ of least order invariant under $B$ with nontrivial action. Every proper invariant subgroup is fixed pointwise. In particular $\Phi=R^2[R,R]$ is fixed pointwise, since it lies in every maximal subgroup by the 2-group normalizer condition. We have $[R,B]=R$. Otherwise every $r^{-1}r^b$ is fixed by $b$ and raising the action to the odd order of $b$ gives $r^b=r$. The conjugation actions of $r$ and $r^b$ on $\Phi$ coincide, since $B$ fixes $\Phi$ elementwise. Hence $\Phi\le Z(R)$ and is cyclic, by the unique involution. It is nontrivial, since an elementary $R$ with unique involution admits no such action.

The square of a representative $r$ defines a quadratic map
$$
                  R/\Phi\longrightarrow \Phi/\Phi^2\simeq\mathbf F_2.
$$
Changing the representative multiplies its square by a central square. The polar form is the commutator modulo $\Phi^2$, biadditive by centrality. The map is one at every nonzero argument, since otherwise a central adjustment would give an involution outside $\Phi$, while $z$ belongs to $\Phi$. Its domain therefore has dimension at most two. Indeed the polar form would be one on every independent pair, impossible on a vector and two further independent vectors together with their sum. The action of $B$ on the domain is nontrivial, since if it were trivial then $[R,B]\le\Phi$. Thus the dimension is two and the image has order three by $|\mathrm{GL}_2(2)|=6$. The same argument on a single automorphism in its kernel, using that $\Phi$ is fixed pointwise, shows the action kernel is $C_B(R)$.

The nonzero polar form gives a commutator outside $\Phi^2$. Every commutator squares to one, since squares in $R$ are central. Thus $\Phi=\langle z\rangle$, and $R$ has order eight with two independent lifts squaring to $z$ and commutator $z$, the quaternion presentation.

If $R<T$, consider $N_T(R)$, strictly larger than $R$ and invariant under $B$. Its 2-group image on $R/\Phi$ is normalized by a subgroup of order three of $\mathrm{GL}_2(2)$, so it is trivial, as the three subgroups of order two are permuted transitively. An automorphism of $R$ inducing the identity on $R/\Phi$ is inner, since either lift of each basis vector can be flipped independently by conjugation by the other lift. Hence $N_T(R)=R C_T(R)$. If $C_T(R)$ is larger than $\langle z\rangle$, take in it an element of order four. Its product with an element of order four of $R$ is an involution outside $R$, impossible. Thus $R=T$, proving (2).

## R4. Selecting the prime

Coprime generation gives $Q=\langle C_Q(U):U\text{ a hyperplane of }E\rangle$. Some such centralizer is moved by $E$ by faithfulness. It has unique involution by R2, so R3 forces $p=3$. On each moved centralizer the kernel of the $E$-action is exactly its indexing hyperplane. There must be at least two distinct such hyperplanes $U,V$ by faithfulness. If $m\ge5$, then $U\cap V$ has rank at least three. Now $T=C_Q(U\cap V)$ has a unique involution and the $E$-action on it has kernel contained in $U\cap V$, contradicting (2). Thus $m=4$.

All choices of a 2-local realizing $e_p$ can be conjugated to have some realizing $E$ inside $P$. This proves Theorem R without changing the prime. The resulting $M$ at maximality is $C_G(z)$ for $z$ the unique involution of $Z(Q)$, since $M$ fixes $z$ and $C_G(z)$ is itself a 2-local.

## R5. Solvable and semisimple residuals

Suppose $W(p)$ fails, so $O_2(A)=1$. Then **any nontrivial solvable normal subgroup of $A$ gives the binary exit** above. Indeed its last nontrivial derived group is abelian and normal in $A$. Its elements of 2-power order would form a normal 2-subgroup, so it has odd order.

For a further reduction suppose $W(p)$ fails and no binary exit of R is available. If $O_{p'}(A)\ne1$, then
$$
    S\triangleleft A,\qquad S\text{ nonabelian simple of order prime to }p,\quad
    S\le A\le\operatorname{Aut}(S),\qquad
    r_p(\operatorname{Out}(S))\ge m.                                 \tag{3}
$$
Here the middle containment uses the faithful conjugation map. The group $S$ itself is a proper subgroup of $G$ since $P\le A$ and $p\nmid |S|$. On the B8 domain $K_C(G)$ supplies a literal certificate for $S$.

For the proof take a minimal nonidentity $A$-normal subgroup $N$ in $O_{p'}(A)$. It is a direct product of isomorphic nonabelian simple factors, by the elementary minimal-normal argument of [Overgroups §3](../../B7/Overgroups.md) and the solvable-normal exclusion. All factors have even order by [Part I](../../OddOrder/README.md). Pick $E\le P$ as before. If there is more than one factor, some rank-three subgroup $B$ of $E$ is intransitive on the factors. If $E$ itself is transitive, its abelian permutation image acts regularly, and the inverse image of a maximal proper subgroup of the image has rank $m-1\ge3$ and is intransitive. Otherwise any triple will do.

Let $N_1$ be the product on one $B$-orbit. The number of Sylow 2-subgroups of $N_1$ divides $|N_1|$, prime to $p$. Thus $B$ stabilizes some Sylow 2-subgroup. A fixed involution inside it does not follow by that count, and none is needed.

Take a nonidentity $B$-invariant Sylow 2-subgroup $T$ of $N_1$ by the same orbit count. Then $S_T=O_2(N_G(T))\le A$ by coprime generation with $B$, and $C_G(S_T)\le S_T$ by characteristic two, since $T\le S_T$. Write $N=N_1\times N_2$. The group $S_T$ normalizes $N$ and $T$. The support of $T$ is precisely the set of factors of $N_1$, because it contains a nontrivial Sylow 2-subgroup in each. Hence $S_T$ normalizes $N_2$. But $N_2$ centralizes $T$, so it normalizes $S_T$ as well. Their commutator lies in $S_T\cap N_2$, a normal 2-subgroup of $N_2$, necessarily trivial. This contradicts $C_G(S_T)\le S_T$. Therefore $N=S$ is simple.

Take now $T$ a nontrivial $E$-invariant Sylow 2-subgroup of $S$. Again $S_T\le A$ and $C_G(S_T)\le S_T$. The normal subgroup $C_A(S)$ lies in $N_G(T)$, so $[S_T,C_A(S)]$ is contained in $S_T\cap C_A(S)$, a normal 2-subgroup of $C_A(S)$. This is trivial since $O_2(C_A(S))\le O_2(A)=1$. Thus $C_A(S)\le S_T$, giving $C_A(S)=1$. This proves (3), since $E$ maps injectively even modulo the inner group.

## Arithmetic and applications

Use the finite subgroup, action and graph bounds of [Signals §S5](Signals.md). Every $C_Q(U)$ is found on the original table, all required small modules in R3 have dimension at most two after the quadratic argument, and the dimensions before it are at most $|G|$. Conjugation into $\operatorname{Aut}(S)$ can be represented by the induced permutations on at most $|G|$ letters, with enumeration bounded by $|G|!$. The only use of odd order in R5 is for the simple sections, within the scope of Part I. The binary witness directly satisfies [the unrestricted binary setting](../../HighRank/large/BinaryWitness.md), since $m=e_3$, $M$ is maximal among full 2-locals, and R2 gives the characteristic abelian test. A downstream proof requiring $\Delta_0(3)$ would need a separate check, since R supplies no such assumption. This argument supplies no isomorphism at the binary witness by itself.
