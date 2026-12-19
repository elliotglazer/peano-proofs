# Fixed spaces over the binary field

This argument applies to a finite group $J$ acting faithfully on a finite-dimensional binary vector space $V$. We assume

* $O_2(J)=1$,
* no order-three element of $J$ is conjugate to its inverse, and
* every nonabelian simple section of $J$ is a Suzuki group $\operatorname{Sz}(2^f)$ for $f\ge3$ odd.

The second hypothesis can hold when three divides $|J|$. The third hypothesis is automatic for solvable $J$.

**Fixed-space theorem.** If $1\ne A\le J$ is elementary abelian of order $2^m$, then
$$
                     \dim V-\dim C_V(A)\ge 2m.                           \tag{1}
$$
An elementary abelian 2-group acting faithfully with fixed-space codimension at most its rank is often called an offender. This stricter bound excludes all offenders under the stated hypotheses.

## 1. A maximizing subgroup

Suppose (1) fails. Fix $c=2-1/(|J|+1)$. Then $c m$ exceeds the integral defect of any counterexample, since $m<|J|+1$. Among the elementary abelian 2-subgroups, including $1$, choose $A$ maximizing
$$
                    h(A)=c\log_2|A|+\dim C_V(A)
$$
and then maximizing $|A|$. Thus $A\ne1$. If $B\le A$, we have
$$
          \dim C_V(B)-\dim C_V(A)\le c\log_2|A:B|.                      \tag{2}
$$
If a conjugate $A^j$ commutes with $A$, then $A^j=A$. Indeed $A A^j$ is elementary abelian and
$$
        h(A A^j)+h(A\cap A^j)\ \ge\ h(A)+h(A^j),
$$
by the dimension formula for the two fixed spaces, since their sum is fixed by the intersection. Maximality of $h$ and then of the order gives the assertion.

## 2. An odd element with an inversion action

There cannot be $x\in J$ of odd prime order $r$ and $B<A$ of index two such that $B$ centralizes $x$ and $a\in A\setminus B$ inverts $x$. Indeed $W=C_V(B)$ is $x$-invariant and $x$ acts nontrivially on it. To see this, $[V,x]$ is nonzero by faithfulness. It is $B$-invariant, so has a nonzero fixed vector under the 2-group $B$. The action of $x$ on $[V,x]$ has zero fixed space by coprimeness. Thus $x$ acts nontrivially on $W$ as claimed.

As $a$ inverts $x$, on extending the scalars its action interchanges eigenvalues $\lambda,\lambda^{-1}$ of $x$. There is a nonidentity eigenvalue of order $r$. By the no-inversion hypothesis $r\ne3$. The orbit of this eigenvalue under squaring has at least three members, since an odd prime dividing $2^2-1$ must be three. Hence at least two distinct pairs of mutually inverse nonidentity eigenvalues occur. Each pair contributes at least one to the codimension of $C_W(a)$ in $W$. Nullity is unchanged by field extension. This contradicts (2).

It follows that $A$ centralizes the Fitting subgroup $F$ of $J$, the product of its normal Sylow cores. In fact $F$ is odd since $O_2(J)=1$. For a prime $r\mid |F|$ put $R=O_r(J)$. If $A$ acts nontrivially on $R$ it acts nontrivially on the Frattini quotient by [I, Chapter 2, the Frattini quotient](../../OddOrder/02-solvable.tex). The commuting involutions are simultaneously diagonalizable there over $\mathbf F_r$. Take a nontrivial sign character with kernel $B$, and $a\in A\setminus B$. Lift a corresponding nonzero eigenvector to $y\in C_R(B)$ by counting $B$-orbits on its coset. Then $y^{-1}y^a$ is nontrivial, fixed by $B$ and inverted by $a$, as is a suitable power of order $r$. This is impossible by the preceding paragraph.

In the solvable case the theorem already follows from $C_J(F)\le F$ by [I, Chapter 2, the Fitting subgroup](../../OddOrder/02-solvable.tex). The remaining argument is for nonsolvable groups.

## 3. Three facts on Suzuki groups

Write $S=\operatorname{Sz}(q)$, $q=2^f$, $f=2b+1\ge3$, $\theta=2^{b+1}$. We use [II, Chapter 2, the Suzuki action, the root law and the distinguished relation](../../Embedding/02-models.tex). Let $U=\{u(a,d)\}$ be a Sylow 2-subgroup, $Z=\{u(0,d)\}$, $T=\{h(t)\}$ its cyclic multiplier group of order $q-1$, and $w$ the reversal interchanging $\infty$ and $0$. The laws read
$$
 u(a,d)u(x,y)=u(a+x,d+y+a x^\theta),\qquad
 u(a,d)^2=u(0,a^{1+\theta}),\qquad
 h(t)u(a,d)h(t)^{-1}=u(ta,t^{1+\theta}d).
$$
Thus every elementary abelian 2-subgroup of $U$ lies in $Z$. The exponent $1+\theta$ is coprime to $q-1$, since $t^\theta=t^{-1}$ would give $t^2=t$ by applying the field automorphism twice. In particular $T$ is transitive on $Z\setminus\{1\}$.

**Two opposite centers generate $S$.** Put $z=u(0,1)$. By the distinguished relation, $zw$ has order five. Then $zz^w=(zw)^2$, so $w\in J_1=\langle Z,Z^w\rangle$. Moreover $T$ normalizes $J_1$ since $w$ inverts $T$. The $J_1$-orbit of $\infty$ contains $0$, its $Z$-translates, and one point with first root parameter nonzero, obtained by applying $w$ to the translate with second parameter one. This last assertion follows at once from the right-action coordinates in II.2, where reversal sends $(0,1)$ to $(1,0)$. The orbit is invariant under $T$, which fixes $\infty$. The multipliers and $Z$ now give every point. Thus $J_1$ is transitive. The point stabilizer $UT$ normalizes $Z$, so $J_1$ contains every $S$-conjugate of $Z$. In this use $S$ is simple, and hence $J_1=S$.

**Every 2-subgroup of $\operatorname{Aut}(S)$ acts by inner automorphisms.** Indeed the Sylow 2-subgroups are naturally indexed by the points of the doubly transitive action, because a nonidentity 2-element fixes exactly one point and the point stabilizer has a normal Sylow 2-subgroup. Thus automorphisms permute these points. After an inner automorphism we may fix $\infty,0$, preserving $U,T$ and $Z$. On $U/Z$ the action is an additive bijection $l$ satisfying $l(ta)=\beta(t)l(a)$, where $\beta$ is the induced automorphism on the multiplicative group $T$. Hence $l(a)=l(1)\sigma(a)$ with $\sigma$ a field automorphism, by setting $\sigma(0)=0$ and $\sigma(t)=\beta(t)$ for $t\ne0$. After a multiplier and a field automorphism we may suppose $T$ and $U/Z$ are pointwise fixed. Field automorphisms here act entrywise on the matrices and form a cyclic group of order $f$ by the finite-field argument of II.2. The squares give pointwise fixation of $Z$. The remaining action has the form
$$
                  u(a,d)\longmapsto u(a,d+l_0(a))
$$
where $l_0$ is additive and $l_0(ta)=t^{1+\theta} l_0(a)$ by the group laws. This forces $l_0=0$, since $t\mapsto t^{1+\theta}$ is not additive. Translation by one gives the discrepancy $t+t^\theta$, which is nonzero for some $t$. We now fix $U$ pointwise and fix $0$, so the permutation of all points is trivial by regularity of $U$. Faithfulness of the action implies that the automorphism itself is trivial. Thus the quotient by inner automorphisms has odd order dividing $f$.

**Every nontrivial binary action of a perfect central extension of $S$ has dimension at least $4f$.** We mean a perfect group $L$ surjecting onto $S$ with central kernel. The kernel of a nontrivial action of $L$ is central, since a normal subgroup surjecting onto $S$ gives an abelian quotient of $L$ and therefore equals $L$. Hence the order of the image is divisible by $|S|=q^2(q^2+1)(q-1)$. We show $2^{2f}+1$ has a prime divisor $r$ with $\operatorname{ord}_r(2)=4f$. Such an element of prime order in the image forces dimension at least $4f$ by the orbit under squaring of a nonidentity eigenvalue.

Here is the elementary prime-divisor argument for these exponents. Use the integer
$$
            B_f=\prod_{d\mid f}(4^d+1)^{\mu(f/d)} .
$$
For an odd prime $r$ occurring in any factor, the order of $2$ modulo $r$ is $4e$ with $e\mid f$. The prime divides $4^d+1$ precisely for $e\mid d$ among divisors of $f$. By the binomial expansion, for odd $k$,
$$
                 v_r(4^{ek}+1)=v_r(4^e+1)+v_r(k).
$$
Indeed an odd power prime to $r$ preserves the valuation by the alternating geometric sum, and taking the $r$th power adds exactly one. Inclusion-exclusion over $d=e k$ therefore gives valuation $v_r(4^e+1)$ in $B_f$ if $e=f$, valuation one if $f/e$ is a positive power of $r$, and zero otherwise. This also proves integrality. In the second case $4e\mid r-1$, so $r$ is the largest prime divisor of $f$. Hence if no prime has order $4f$ then $B_f$ is at most the largest prime divisor $s$ of $f$. But
$$
 B_f \ \ge\ 4^{\varphi(f)}\big/\prod_{d=1}^f(1+4^{-d})
          \ >\ 4^{\varphi(f)}/2\ >\ s .
$$
The product has reciprocal at least $\prod(1-4^{-d})\ge1-\sum4^{-d}>1/2$, and $\varphi(f)\ge s-1$ by its prime-factor formula. This gives the required prime.

These same facts apply to a perfect central extension with **odd** kernel as follows. The inverse image of $Z$ has a unique Sylow 2-subgroup mapping isomorphically to $Z$, since its kernel is central and odd. Its conjugate by a lift of $w$ and itself generate all of $L$ since their image generates $S$ and $L$ is perfect. An automorphism of $L$ trivial modulo its center is trivial by perfection, so 2-subgroups of $\operatorname{Aut}(L)$ act by inner automorphisms. The lifted multiplier acts transitively on the nonidentity elements of the lifted $Z$.

## 4. Passing to one diagonal subgroup

Return to $A\le C_J(F)$. Put $D=C_J(F)$ and $Z_0=Z(F)$. The Fitting subgroup of $D$ is $Z_0$, since it is characteristic in $D$ and normal in $J$, and $Z_0$ is central in $D$. There is no nontrivial abelian normal subgroup of $D/Z_0$. Its preimage would be nilpotent of class at most two and normal in $D$. Hence the socle of $D/Z_0$ is a direct product of nonabelian simple groups and has trivial centralizer, by the minimal normal argument of [Descent, §4](Descent.md). Each simple factor is a Suzuki group by hypothesis.

Lift each factor to the last derived subgroup $L_i$ of its preimage in $D$. These subgroups are perfect central extensions with odd kernel, commute pairwise and are permuted by $A$. As $A$ is a nontrivial 2-group acting faithfully on the socle modulo $Z_0$, some factor is either moved to another factor or acted on nontrivially.

First suppose a factor $L_i$ is preserved and acted on nontrivially. By §3 its induced automorphisms are inner, and after choosing a Sylow 2-subgroup in $L_i$ those automorphisms are induced by members of the lifted center $Z_i$ there. In particular $A$ centralizes $Z_i$. Conjugating by any lift $t\in L_i$ of a multiplier gives $A^t\le A Z_i$. Indeed each $a\in A$ acts on $L_i$ as some $z_a\in Z_i$, so its commutator with $t$ is the commutator of $z_a$ with $t$. Thus $A^t$ commutes with $A$, forcing $A^t=A$ by §1. Since some $z_a\ne1$ and the multipliers are transitive on the nonzero elements of $Z_i$, these commutators generate $Z_i$. For example the subgroup they generate is multiplier-invariant by taking the differences of two translates, and nonzero. Hence $Z_i\le A$. We have obtained
$$
                A=Z_*\times C_A(L_*),\qquad L_*=L_i,\quad Z_*=Z_i.   \tag{3}
$$

Next suppose $A$ moves $L_i$. Write $A=B\times E$ where $B$ stabilizes $L_i$ and $E$ acts regularly on its orbit. Indeed $A$ is elementary abelian and the stabilizers throughout one orbit coincide. The action of $B$ on $L_i$ is induced by a subgroup of the same kind of $Z_i$ as above, possibly the trivial subgroup. Set
$$
    \delta(x)=\prod_{g\in E} x^g\quad(x\in L_i),\qquad
              L_*=\delta(L_i),\quad Z_*=\delta(Z_i).
$$
The map $\delta$ is a homomorphism since distinct factors commute. Its kernel is central of odd order by projection to the original simple factor. Thus $L_*$ is again a perfect central extension of $S$ with odd kernel and $Z_*$ is its full lifted center of a Sylow 2-subgroup. The subgroup $E$ centralizes $L_*$ by permuting the factors of the product, and $B$ acts by conjugations from $Z_*$ since $A$ is abelian.

Choose an index-two subgroup $E_0<E$. For $z\in Z_i$ put $b=\prod_{g\in E_0}z^g$. The group $B$ fixes $b$, and a member of $E$ either fixes $b$ or carries it to the product over the complementary half. Hence the commutators of $b$ with $A$ are $1$ or $\delta(z)$, with the second value attained. Since $A$ centralizes $Z_*$, the conjugate $A^b$ commutes with $A$. Again §1 gives $A^b=A$. Thus $Z_*\le A$ and (3) holds in this case too. The directness in (3) follows because the center of $L_*$ is odd.

## 5. The fixed-space contradiction

Let $B=C_A(L_*)$, $W=C_V(B)$. Then $W$ is $L_*$-invariant and $L_*$ acts nontrivially on it. Indeed choose any element $x$ of odd prime order in $L_*$. The fixed-vector argument on $[V,x]$ in §2 applies since $B$ centralizes $x$ and $V$ is faithful.

Now $\bar W=W/C_W(L_*)$ still has nontrivial $L_*$-action. Otherwise $L_*$ acts trivially on a subspace and on its quotient, hence through an abelian group of shears, impossible by perfection. By §3,
$$
                     \dim W-\dim C_W(L_*)\ge4f .
$$
But $L_*$ is generated by $Z_*$ and an opposite conjugate of $Z_*$. Intersecting their fixed subspaces gives
$$
       2\bigl(\dim W-\dim C_W(Z_*)\bigr)
          \ \ge\ \dim W-\dim C_W(L_*)\ \ge\ 4f .
$$
By (3) the left-hand half-difference is $\dim C_V(B)-\dim C_V(A)$, which is at most $cf<2f$ by (2). This contradiction proves (1).

Only subgroup, coset, field and finite-module calculations enter this proof. For the prime-divisor calculation every factor has size at most $4^f+1$ and there are at most $f$ factors. The group orders bound the dimensions of the composition series and all subgroup searches. The proof uses neither a general classification of offenders nor a classification of automorphisms of arbitrary simple groups.

## 6. Allowing an elementary 2-core

Suppose now that $F$ acts faithfully on a binary space $E$, that $D=O_2(F)$ is elementary abelian and that the fixed-space theorem holds with constant two for every faithful binary module for $F/D$. Write $d_E(A)=\dim E-\dim C_E(A)$. Assume
$$
                  d_E(B)\ge 3r_2(B)\qquad(B\le D).                   \tag{4}
$$
Then $F$ has no nontrivial elementary abelian offender on $E$.

Indeed take an $F$-composition series of $E$ and let $E_*$ be the direct sum of its factors. The kernel on $E_*$ is exactly $D$. It contains $D$ because a normal 2-group fixes a nonzero subspace in each factor and the fixed subspace is $F$-invariant. Conversely the kernel acts by block unitriangular matrices, so is a normal 2-group. For elementary abelian $A\le F$ of rank $m$ put $k=r_2(A\cap D)$. Intersecting the fixed space with the series shows that
$$
       d_E(A)\ \ge\ \max\{d_E(A\cap D),d_{E_*}(A)\}
                    \ \ge\ \max\{3k,2(m-k)\}.
$$
For $m>0$ this maximum is strictly greater than $m$.

Here is a useful criterion for (4). Suppose $E$ is spanned by $D$-stable subspaces $V_i$ on each of which the image of $D$ has order at most four, and any element acting nontrivially there has fixed-space codimension at least six on $V_i$. For $1\ne B\le D$, choose a $V_i$ moved by $B$ and set $B_0=C_B(V_i)$. Since $V_i\le C_E(B_0)$,
$$
 d_E(B)-d_E(B_0)\ \ge\ d_{V_i}(B)\ \ge\ 6\ \ge\ 3\log_2 |B:B_0|.
$$
Induction on $|B|$ proves (4). One can even omit the advance assumption that $D$ is elementary abelian if all the images on the spanning subspaces are elementary abelian. Indeed the homomorphism from $D$ to their product is injective.
