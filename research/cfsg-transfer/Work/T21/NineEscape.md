# Removing a nine-letter escape when its 2-core lies in the other kernel

Assume the B7 competing local case and use a maximal escape over a triple as in [Escape §2](Escape.md). We also allow the choice maximizing $|X|_p$ first as in [Constrained §1](Constrained.md). In either case $M$ is maximal among 2-locals over the selected local weak core. Put
$$
\begin{gathered}
 Q=O_2(M),\quad L=O_{p'}(M),\quad W=M/L,\quad
 R=O_2(X),\quad X=N_G(R),\\
 K=O_{p'}(X),\quad Y=X/K,\quad B=M\cap X,\quad B_0=B/K,\qquad
 \bar R=RL/L .
\end{gathered}
$$
As before $T$ is Sylow at $p$ in $X$, contained in $B$, with an elementary triple $E\le T$. We identify $T$ with its images across $p'$-kernels.

**Theorem.** If $Y$ is almost simple with alternating socle, then $p=3$, $Y=A_9$ or $S_9$, and $B_0$ is the block stabilizer on three triples. Necessarily $\bar R\ne1$ and $W$ is almost simple. In particular this escape is excluded when $W$ is constrained. The theorem uses the indexed hypotheses of B7 on proper sections, including a section of a centralizer in §3.

## 1. The block data

The alternatives for $Y,B_0$ and $O_{3'}(B_0)=1$ follow from [Alternating §3](Alternating.md) and $A_Y(T)\le B_0<Y$. In particular
$$
 Q<R,\qquad R\cap L\in\operatorname{Syl}_2(L),\qquad
 N_W(\bar R)=BL/L,\qquad B\cap L\le K,\qquad [K:R]\ \text{odd}.        \tag{1}
$$
Use (3),(5) of [Escape](Escape.md), with the $T$-invariant Sylow adjustment in [Constrained §1](Constrained.md) if necessary.

In $B_0$ the base rotations on the three triples form $E$. They are the unique elementary triple of a Sylow $T$, since a block cycle centralizes only a line in the base. We have $T=E\rtimes C_3$ permuting the three coordinates cyclically, $T'$ the plane of coordinate sum zero, and $Z(T)$ the diagonal line inside it. The quotient $B_0/E$ acts by all signed permutations, restricted to determinant one in $A_9$ by permutation parity. This action is irreducible, since the even sign changes split the three axes and the block rotations permute them transitively. The $3$-core of $B_0/E$ is trivial, since it centralizes the normal group of even sign changes but a nontrivial block cycle does not. Hence $O_3(B_0)=E$.

## 2. Suppose $R\le L$

By (6) of Escape we have
$$
      K=N_L(R),\quad M=LB,\quad W\cong B_0,\quad
           T\in\operatorname{Syl}_3(M)\subseteq\operatorname{Syl}_3(G).
$$
Apply [Commutator (2)](Commutator.md) to the actions of $T$ on $L/Q$ and $K/R$. The rank bounds at every other odd prime use selection of three, and both 2-cores vanish as there. Thus $T'$ centralizes both sections. Since its $B_0$-conjugates span $E$ by irreducibility, and $B$ acts on both sections, this gives
$$
                         [L,E]\le Q,\qquad [K,E]\le R.                 \tag{2}
$$
Here are the lifting details. For $b\in B$, the conjugate of $E$ has the same image in $B_0$, so is carried back to $E$ by some member of $K$, by Sylow conjugacy in $EK$. Thus $N_B(E)$ induces every signed action in $B_0/E$ and normalizes both sections. This proves (2) on the actual $E$.

## 3. A single-coordinate centralizer

Take $t\in E$ projecting to a single three-cycle. Put $C=C_G(t)$, $I=C_M(t)$ and $K_t=O_{3'}(C)$. We claim
$$
                             C_L(t)=K_t.                              \tag{3}
$$
For this, $E$ is Sylow at three in $C$. Indeed any Sylow subgroup of $G$ at three containing $E$ lies in $M$ by [Graph §§4–5](../../B7/Graph.md), since $E$ is a triple in $M$. The image of $C_M(t)$ in $B_0=W$ is precisely the stabilizer of $t$ there by $N_B(E)$ in §2. A nontrivial block cycle does not fix $t$, so the Sylow assertion follows. The subgroup $I<C$ is proper. The image of $C_X(t)$ in $Y$ is $C_Y(t)$, by Sylow conjugacy in $\langle t\rangle K$ and faithfulness on $\langle t\rangle$. This contains the alternating group on the other six letters, which does not preserve the two remaining blocks.

Now $I/\langle t\rangle$ is strongly 3-embedded in $C/\langle t\rangle$. Every nontrivial subgroup of $E/\langle t\rangle$ lifts in $E$ to a plane or triple, whose normalizer in $C$ lies in $M$ by the weak-core condition. These normalizers suffice, since any common nontrivial Sylow part of an intersection of conjugates grows in its normalizer if it is proper in either Sylow subgroup, and equal Sylows are dealt with by their own normalizer. More explicitly this is the argument of [Sections §3](Sections.md). The $3'$-core of $C/\langle t\rangle$ is $K_t\langle t\rangle/\langle t\rangle$ by transfer on the central Sylow of its preimage. Thus by [Intersections §2](../../B7/Intersections.md)
$$
           N=C/(K_t\langle t\rangle)
$$
is almost simple with socle $F$ divisible by three, $K_t\le I$, and $I_0=I/(K_t\langle t\rangle)$ strongly 3-embedded in $N$. In fact $K_t\le L$ by [Escape (2)](Escape.md), since it is normalized by $E$, maximal elementary in $M$, and $W\cong B_0$ is constrained.

Write $P_0$ for the Sylow of $N$ given by $E/\langle t\rangle$. The image of $N_{I_0}(P_0)$ on $P_0$ is the full signed permutation group on two coordinates or its determinant-one part. Indeed the image of $C_M(t)$ in $B_0$ acts that way and $N_B(E)\cap I$ supplies the whole action. Conversely projection onto $C_{B_0}(t)/\langle t\rangle$ embeds $P_0$ and intertwines every normalizer action. This signed group is intransitive on the eight vectors other than zero and contains the quarter-turn with irreducible polynomial $x^2+1$ over $\mathbf F_3$. Thus $P_0\cap F\ne1$ implies $P_0\le F$. The intersection is nontrivial by $3\mid |F|$ and Sylow normal intersection.

Set $J=I_0\cap F$. Then $J$ is strongly 3-embedded in $F$, and $N_F(P_0)\le J$ acts intransitively. Also $J/O_{3'}(J)$ is solvable, since $I_0$ maps onto the solvable $C_{B_0}(t)/\langle t\rangle$ with $3'$-kernel $C_L(t)/K_t$. The simple group $F$ has its indexed answer because it is a section of $C<G$ by simplicity of $G$. By [the Sylow-nine proposition](Nine.md), $F=A_6$, $J=N_F(P_0)$ and $C_{\operatorname{Aut}(F)}(P_0)=P_0$. In particular $O_{3'}(J)=1$, since it would centralize the normal $P_0$ of $J$. Now $C_L(t)/K_t$ and $J$ are normal in $I_0$ with trivial intersection. Thus the former centralizes $P_0$ in $N\le\operatorname{Aut}(F)$ and has order prime to three. It is trivial, proving (3).

## 4. Joining the coordinate commutators

For any $x\in X$ and single-coordinate generator $e$ in $E^x$ set $D_e=[R,e]$. By (2) conjugated by $x$, and $R\le L^x$,
$$
                       D_e=[Q^x,e]\le Q^x .
$$
Indeed $e$ centralizes $R/Q^x$ and the fixed coset count gives $R=C_R(e)Q^x$. The commutator subgroup $D_e$ is normal in $R$ by the commutator identity, and normalized by $L^x$ by the equality and $L^x=C_{L^x}(e)Q^x$. This latter equality follows by the same count in the $3'$-group $L^x$.

Fix one of the original coordinate generators $t$. For every $x\in C_X(t)$, (3) gives
$$
                       C_L(t)=K_t=C_{L^x}(t)
$$
since $K_t$ is normal in $C_G(t)$. Hence $L=Q C_L(t)$ normalizes all $D_e$ obtained from those $E^x$, using $Q\le R$. The images of the $e$ so obtained include the three-cycles on every support disjoint from the support of $t$, by the map of $C_X(t)$ onto $C_Y(t)$ and transitivity of $A_6$ on triples of the other six letters. Use all three original coordinates as $t$. The resulting supports form a connected collection on nine letters, since they include the triples on each union of two original blocks.

Let $H$ be generated by all the actual $e$ just used and $D$ by the corresponding $D_e$. Then $H$ maps onto $A_9$ by [Alternating §3](Alternating.md), and $L$ normalizes $D\triangleleft R$. Also $H$ acts trivially on $R/D$, since each generator does. By (2) conjugated as above, $H$ centralizes $K/R$. Thus $HR/R$ is normal in $HK/R$ with $3'$-quotient. Every 3-element of $X$ lies in $HK$ by its image in $Y$, hence in $HR$. Its action on $R/D$ is therefore inner in this 2-group, and trivial by its order. Consequently
$$
                    D=\langle[R,y]: y\text{ a 3-element of }X\rangle
                                \triangleleft X.
$$
This is nontrivial by characteristic two type, since $C_G(R)\le R$. Its full normalizer is a 2-local containing $X$ and $L$, and thus containing $M=LB$. This contradicts maximality of $M$, since $X$ escapes. We have proved $\bar R\ne1$.

## 5. The other side

Let $U=O_3(W)$. By [Escape (1)](Escape.md) the $E$-invariant $\bar R$ centralizes $U$, since $E$ has full rank three. Thus $U\le N_W(\bar R)=BL/L$, which maps onto $B_0$ with $3'$-kernel by (1). The image of $U$ is normal in $B_0$, so is either trivial or $E$ by §1. In the latter case $U$ is a normal elementary triple of $W$. Every order-three element of $C_W(U)$ must belong to $U$ by the rank bound. The [normal complement lemma](../../B7/Intersections.md) now puts $\bar R$ in a characteristic $3'$-complement of that centralizer, impossible since $O_{3'}(W)=1$. Hence $U=1$.

Finally the proof of [Constrained §4](Constrained.md) applies to $W$ with $Z(T)$ the diagonal line in §1. The conditions used there are $O_3(W)=O_{3'}(W)=1$, an elementary triple in $T$ with $Z(T)$ of rank one, and the odd-prime rank bounds on $M$ coming from the selection of three. They give one simple socle factor with trivial centralizer, proving the theorem.

All constructions beyond the indexed test in §3 use section, normalizer, action and subgroup masks on the original finite table, coset transfer and permutations of at most nine letters. The fixed coset arguments count sets of order prime to three. These are uniform primitive recursive computations as in [Escape §6](Escape.md). No lifting across an unrelated section kernel is required. The case $\bar R\ne1$ with $W$ almost simple is still a possible test.
