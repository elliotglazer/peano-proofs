# From the small action to the marked normalizer

The soluble-kernel argument in [§29](../T21/section.tex) at `e784089` suffices. The delicate distinction is between correcting **a** lift of a normalizer element in the weight test and using **every** lift in the final local argument. The latter needs the intervening centralization theorem. Here are additional checks of the bounds and of this change of quantifier. Source references omit `CFSG/LocalAnalysis/UniquenessCase/` and `.lean` at `a41915e0ff87cecea74bdae2913db9b498a39c90`. Write $S$ for `PartOne/Section7/`.

## 1. What can be bounded before centrality

Take $J,\phi:J\twoheadrightarrow K,B=\ker\phi,V,\rho$ as at $S$`KInputs` 11–16, with $K$ nonabelian simple. For $\rho\ne1$ the argument in [Reading](../T21/Reading.md#soluble-kernels) gives $\ker\rho\le B$. Consequently
$$
  1\longrightarrow \rho(B)\longrightarrow \rho(J)
     \xrightarrow{\ \rho(j)\mapsto\phi(j)\ } K\longrightarrow1
$$
is another instance with perfect source, soluble kernel of order prime to $2p$, and faithful action. Its source has order $<\ell^{16}$ since it embeds in $\operatorname{GL}_d(\ell)$ for $1\le d\le4$. This bounds a hypothetical obstruction **at given $\ell$**. A constant depending on $K$ alone for all $J$ is impossible even at $A_6$, by the augmentation examples in Reading. In the actual use below $J\le H<G$ and a nonvacuous test has $\ell\mid |H|$. There is no search over arbitrary extensions or primes in the classification induction.

Here are uniform scalar bounds. In $S$`SEFive/FixedFree` 11–44 one can replace the nontrivial abelian $q$-group, $q\in\{2,p\}$, by its characteristic subgroup of elements killed by $q$. The same four powers remain fixed-point-free there. Faithfulness on its lift follows from $\ker\rho\le B$. At $p=3$ all these restrictions and both four-groups and the plane at $A_6$ split over $\mathbf F_{\ell^2}$. This remains valid when $\ell$ divides the order of a normalizing element or of $B$. Only the lifted elementary subgroup is being diagonalized. For example the order-five normalizer action on $\mathbf F_4^2$ at $L_3(4)$ still permutes the nontrivial sign characters freely in characteristic five.

For $U_3(3)$ even the eigenvalues of $r$ in `UC7P3ThreeKIBU33` 30–65 can be avoided. Lift the entire displayed $3$-group isomorphically, so $s=[r,x]\ne1$ still has order three and commutes with both entries. Faithfulness gives one nonzero primitive eigenspace of $s$, and a corrected lift inverting $s$ exchanges the two primitive eigenspaces. On either one, of dimension $m$ and eigenvalue $\lambda$, the restrictions satisfy
$$
  1=\det[\rho(r)|_{V_\lambda},\rho(x)|_{V_\lambda}]=\lambda^m .
$$
Thus $3\mid m$, giving the bound six over the same quadratic extension.

The shared $p\ge5$ call ($S$`SEFive/Assembly` 63–123, $S$`SEFive/CoverLift` 67–115) also admits an absolute bound on the degree needed for this test. In a lifted nonabelian $p$-group of class $c$ choose a nontrivial commutator between $\gamma_{c-1}$ and the group. It is central, so powering one entry gives such a commutator of order $p$. One nontrivial eigenspace now suffices by the determinant calculation, since $p>4$. An elementary abelian subgroup of order $2^5$ cannot act faithfully since at most four sign characters occur. For these and the fixed-point-free alternatives only $q$-th roots with $q=2$ or $p$ are needed. An element of order $q$ in $\operatorname{GL}_d(\ell)$ has a primitive $q$-th root among its eigenvalues. Its Frobenius orbit has length at most $d$, so degree at most four suffices even with variable $p$. This argument allows $\ell=3$ when $p\ge5$.

For the correction itself, fix a Sylow lift $\widetilde A$ in $\phi^{-1}(A)=B\widetilde A$ of the test $q$-subgroup $A$. Two such lifts are $B$-conjugate by Sylow conjugacy and the product decomposition. Hence $N_J(\widetilde A)\to N_K(A)$ is onto. Each corrected lift has the required action by injectivity on $\widetilde A$. At $A_6$, for each of $g=\alpha,\alpha\gamma$ separately take a Sylow $3$-subgroup in the normalizer of the corresponding lifted four-group over $\langle g\rangle$. It projects isomorphically onto $\langle g\rangle$. The resulting lift of $g$ is $B$-conjugate to the one in the **same previously chosen plane** by applying the preceding conjugacy argument to $\langle g\rangle$ and matching the unique generator over $g$. Existence of a fixed vector is preserved by the conjugating matrix. The two vectors and conjugators can differ. A coherent section of either full normalizer is unnecessary.

## 2. Why four is enough, and necessary for this bound

In `UC7P3Good` 33–51 take an escaping $H<G$ with $r_p(H\cap M)\ge2$. Put $C=O_{p'}(H)$, $X=H/C$. Take an elementary $p$-plane $A$ in $H\cap M$. Coprime action gives $C=\langle C_C(a)\mid a\in A^\#\rangle$, with each fixed group in $M$ by strong embedding. Thus $C\le H\cap M$. If $|C|$ is even the plane fixes a Sylow $2$-subgroup $D_0$ of $C$ since their number is prime to $p$. The assumed local normalizer implication puts $N_G(D_0)$ in $M$, contradicting $H=C N_H(D_0)$ ($S$`OddCore` 19–106). The odd-order theorem now gives solubility of $C$.

For odd $\ell$, `PartTwo/Conclusion76Three` 20–46 bounds $r_\ell(C)$ by $r_\ell(M)\le e(G)=3$ in rank three. In higher rank $S$`R72/Setup4Core` 34–71 uses the earlier uniqueness and generated-core containment at $\ell$. Rank at least four in $C$ would put the normalizer of a Sylow $\ell$-subgroup of $C$ containing the witnessing elementary group in $M$. Frattini gives $H\le M$ again. This bound concerns $C$, with no corresponding upper-rank assumption on $X$.

For $1\ne R=O_\ell(C)$, $S$`Step75` 73–103 takes the invariant critical subgroup $D\le R$ of exponent dividing $\ell$ and class at most two, detecting $\ell'$-automorphisms of $R$. Here $\ell\ne 2,p$. The bound on $D/\Phi(D)$ has a short proof. The abelian case is immediate. Otherwise let $a,b,c$ be the dimensions of $Z(D),D/Z(D),D'$ respectively. Then $1\le a\le2$ by adjoining a noncentral element to the centre, and $\Phi(D)=D'$. For $a=1$ the commutator form is scalar nondegenerate alternating. A totally isotropic half-space lifts to an elementary group of rank $1+b/2\le3$, so $a+b-c=b\le4$. For $a=2$ the perpendicular to any nonzero vector in $D/Z(D)$ consists of just its line, since two independent commuting lifts with the centre would give rank four. The map to $Z(D)$ by pairing with that vector has rank at most two, so $b\le3$ and $a+b-c\le4$.

Equality occurs for triples $(u,v,z)\in\mathbf F_\ell^2\times\mathbf F_\ell^2\times\mathbf F_\ell$ with multiplication by addition and the extra central term $u\cdot v'$ in the product with $(u',v',z')$. The exponent is $\ell$ for odd $\ell$, the commutator form on the four-dimensional quotient is symplectic and the elementary rank is exactly three. A test only through dimension three would lose this case.

## 3. Which lifts still carry the original action

The proper-section hypothesis at $H<G$ supplies the K-group marking of $X$ and $N=(H\cap M)/C$ is strongly $p$-embedded ($S$`Quotient` 38–60). At three use [the full seven-row result](../T23/CoreReview.md#2-the-full-strong-three-input) on $K=F^*(X)$ as in `UC7P3ThreeKIBSmall` 105–145. A Sylow $3$-subgroup of $X$ in $N$ has rank at least two and its first generated core lies in $N$. The action conclusion is separate from the $3'$-core and centralizer conclusions paired with it in `UC7P3ThreeKIB` 101–108. This gives the same unrestricted input for [the §33 argument](../T26.md) in its discussion of Part I, §14, including `PartTwo/S23HeadsThree` 36–53, 76–90 on the fixed setup.

Let $\pi:H\to X$ and $J=(\pi^{-1}K)^{(\infty)}$ ($S$`Layer` 15–16). The derived series stabilizes by step $|H|$, and each term maps onto the perfect $K$. The actual action is conjugation by $J$ on $D/\Phi(D)$, well defined since $H$ normalizes $R$ and $N_G(R)$ normalizes $D$. Apply the small-action conclusion with $\phi=\pi|_J$ onto $K$, $B=J\cap C$. Since $B\le C$, it is soluble of order prime to $2p$. No descent of the action to $K$ is assumed. The Frattini kernel theorem now makes every $\ell'$-element of $J$ centralize $D$, hence $R$. The image on $R$ is an $\ell$-group by taking the $\ell'$-part of each element, hence trivial by perfection. Thus $J$ centralizes $F(C)$. Since $C$ is soluble,
$$
 [J,C]\le C_C(F(C))\le F(C),\qquad [J,C,J]=1 .
$$
The three-subgroup lemma gives $[J,C]=[J',C]=1$ ($S$`Step75` 243–280). Only now does $B\le Z(J)$ hold, as needed also at the separate odd central cover call $S$`Good` 81–110.

In `UC7P3Layer3` 66–181, $J$ is consequently an actual component of $H$. For a $p$-subgroup $P\le H$ with $\pi(P)\le K$, one has $P\le J$ since $\pi^{-1}K=JC$ and $JC/J$ is a $p'$-group. Thus $\pi^{-1}\pi(P)=PC=P\times C$. Its unique Sylow $p$-subgroup is $P$, so **every** lift in $H$ of a normalizer element normalizes $P$, and
$$
 \pi(J\cap N_H(P))= K\cap N_X(\pi(P)).
$$
At `UC7P3At3Lift` 16–96 the selected $P$ is Sylow in $H\cap M$ and $N$ normalizes $\pi(P)$. This gives $H\cap M=N_H(P)$ by strong embedding. A subgroup $W\le P$ invariant under the layer normalizer is invariant under $J\cap N_H(P)$. Its image therefore satisfies the quotient criterion, giving $\pi(W)\le\pi(P)'$ or $\pi(W)=\pi(P)$. Injectivity on $P$ gives $W\le P'$ or $W=P$, and transports the exponent condition as well. This argument preserves the marked $P$ without moving $H$ or $M$.

The only classification induction here is the smaller-order input on the proper sections. The local descents and ascents, including choice of a central commutator, are bounded by the size of the relevant group table. No induction on the possible sizes of soluble extensions of a fixed simple group is involved.

