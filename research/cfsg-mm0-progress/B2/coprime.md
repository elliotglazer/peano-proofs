# Coprime actions used in the normal-complement proof

We give the particular finite action facts needed below. Their classical sources include [Peterfalvi, Appendices I and VII](https://www.numdam.org/item/AST_1986__142-143__141_0.pdf#page=77) and the fixed-point-free automorphism theorem of Thompson. The middle lemma uses a counting argument on the finite endomorphism space in the original characteristic, so it requires neither a lifting theorem for characters nor the classification of extraspecial groups.

## 1. Fixed sets, Hall subgroups and commutators

Suppose a group $P$ of prime order $p$ acts by automorphisms on a finite $p'$-group $A$. For every invariant normal subgroup $B$ the $P$-fixed elements of $A/B$ lift to $P$-fixed elements of $A$, by the action on a coset of $p'$ size. In particular for $D=[A,P]$, which is normal in $A$ and $P$-invariant, we have
$$
A=C_A(P)D,\qquad [D,P]=D.
$$
Indeed $P$ acts trivially on $A/D$, and writing $a=cd$ with $c$ fixed shows that $a^{-1}a^x=d^{-1}d^x$ for $x\in P$.

Suppose also that $A$ is solvable and $C_A(P)$ is a Hall $\pi$-subgroup of $A$. Then $D$ is a normal complement to $C_A(P)$. Induct on $|A|$. When $A\ne1$ take a nontrivial elementary abelian $P$-invariant normal subgroup $Y$ of $A$ by using the last nonzero derived subgroup and taking the elements killed by one of its primes. In $A/Y$ the image of $C_A(P)$ is the fixed subgroup and remains Hall at $\pi$. By induction $DY/Y$ is a $\pi'$-group. This proves the result if the prime of $Y$ is outside $\pi$. Otherwise $Y\le C_A(P)$ by normality and the Hall property. The differences generating $D$ centralize $Y$ since $a$ and $a^x$ act identically there. Hence $D\cap Y$ is central in $D$ and a Sylow subgroup for that prime. Transfer to it is surjective and $P$-equivariant by [transfer.md §3](transfer.md). But $[D,P]=D$ and the target is fixed, so $D\cap Y=1$. This proves the claim.

## 2. A fixed-point-free prime action in a semidirect product

Suppose $Q\rtimes P$ acts on a finite solvable group $A$, with
$$
|P|=p\text{ prime},\quad |Q|\text{ odd},\quad p\nmid |Q|,\quad
\gcd(|A|,p|Q|)=1,\quad C_A(P)=1 .
$$
Then
$$
[Q,P]\le C_Q(A).
\tag{1}
$$

First reduce to $A$ elementary abelian. For an invariant normal subgroup $Y$ of $A$, both $A/Y$ and $Y$ inherit the fixed-point-free action by §1. If an element $x\in Q$ centralizes both, then $a^x=ay$ for some $y\in Y$ fixed by $x$. Iterating to the order of $x$ shows $y=1$. Thus induction on invariant factors, using the characteristic elementary abelian subgroup in §1 when necessary, gives the reduction.

Write $A$ as a vector space in characteristic $\ell$ and extend scalars to a finite field $F$ splitting $X^{p|Q|}-1$. These roots are distinct. No nonzero $P$-fixed vector appears by extending scalars since matrix rank is unchanged. We may replace $Q$ by its image on the space. If $P$ acts nontrivially on this image, take a minimal $P$-invariant subgroup on which its conjugation action is nontrivial and denote it by $Q$ again. This $Q$ is a $q$-group for an odd prime $q\ne p,\ell$. Indeed there is a $P$-invariant Sylow subgroup at every prime by orbit counting, and such a collection generates the group. Every proper invariant subgroup of $Q$ is centralized by $P$, and $[Q,P]=Q$ by the second equality in §1.

The representation of $Q\rtimes P$ on the extended space splits as a sum of simple invariant subspaces. For this, obtain invariant complements by averaging a projection over the acting group and iterating on dimensions. Select a simple summand $M$ on which $Q$ acts nontrivially. On replacing $Q$ once more by its image on $M$ the two properties at the end of the preceding paragraph persist, since an invariant proper subgroup has invariant proper inverse image. We now have a faithful action of $Q$ on $M$, irreducibility for the joint action, and still no $P$-fixed vector.

If $Q$ is abelian, its action is simultaneously diagonalizable. A nontrivial weight, meaning a homomorphism $Q\to F^\times$ occurring on a common eigenspace, has orbit length $p$ under $P$, since a fixed weight kills $[Q,P]=Q$. A nonzero vector in this weight space summed over its $P$-translates gives a nonzero fixed vector. Thus $Q$ must be nonabelian.

Let $Z=Z(Q)$. The subgroup $Q'$ is proper, so $P$ centralizes it. The elements $a,a^x$ for $a\in Q$, $x\in P$ therefore induce identical conjugations on $Q'$. Since $[Q,P]=Q$ it follows that $Q'\le Z$. Also $P$ centralizes $Z$. Each element of $Z$ acts by a scalar on $M$, as its eigenspaces are invariant under the joint action. The resulting scalar character is faithful.

Write $\rho$ for the matrix action, $m=\dim_F M$, $h=|Q/Z|$, and set
$$
\mathcal T=\mathrm{End}_Q(M),\qquad e=\dim_F\mathcal T .
$$
We count the eigenspaces of the conjugation action on $\mathrm{End}_F(M)$.

**First, $\mathcal T$ is fixed by $P$ and every nonzero element of it is invertible.** For a generator $x$ of $P$ diagonalize its conjugation action on $\mathcal T$. A nonzero eigenoperator has kernel and image invariant under the joint action, so it is invertible. If its eigenvalue were a nontrivial $p$-th root of unity, it would carry the eigenspaces of $\rho(x)$ isomorphically around an entire cycle of $p$ eigenvalues. This would include the forbidden eigenvalue one of $\rho(x)$. Hence all these eigenoperators are fixed. In particular every nonzero operator of $\mathcal T$ is invertible with inverse in $\mathcal T$.

**Next, the endomorphism space splits into $h$ weight spaces of equal dimension $e$ for $Q/Z$.** The action is by commuting diagonalizable conjugations, so there is a weight decomposition. For each $aZ$, the invertible operator $\rho(a)$ has a weight, because each commutator of $a$ with $Q$ acts by a scalar. Different cosets have different weights by faithfulness, since equal weights make their ratio commute with all of $Q$. An abelian group of order $h$ has at most $h$ homomorphisms into $F^\times$. For example, successively adjoin generators with cyclic relative factor of order $d$, allowing at most $d$ choices for the image of each new generator. These are thus all the weights. Multiplication by $\rho(a)$ takes the trivial weight space bijectively to the weight space of $\rho(a)$. It follows that $m^2=he$.

The nontrivial weights have orbits of length $p$ under $P$ by $[Q,P]=Q$. On the direct sum for each such orbit the fixed space of $P$ has dimension $e$, since a choice in one summand determines all the others. For the eigenspace dimensions $m_0,\ldots,m_{p-1}$ on $M$ for $\rho(x)$, indexed with $m_0=0$ for the trivial eigenvalue, its centralizer on the endomorphism space has dimension $\sum_i m_i^2$. We have now shown
$$
\sum_i m_i^2=e+e(h-1)/p,\qquad
\sum_{i<j}(m_i-m_j)^2=p\sum_i m_i^2-m^2=e(p-1).
$$
Each $m_i$ is a multiple of $e$. Indeed each eigenspace is stable under the division ring $\mathcal T$, and taking nonzero vectors successively outside the previous span adds a direct summand of dimension $e$ each time. If exactly $d$ of the $m_i$ are positive, where $1\le d\le p-1$, the left side is at least $d(p-d)e^2\ge(p-1)e^2$. Consequently $e=1$, equality holds, $d=1$ or $p-1$ and the positive $m_i$ all equal one. This gives $m=1$ or $p-1$. But $m^2=h$ is odd and greater than one. For odd $p$, $p-1$ is even, and for $p=2$ it equals one. This contradiction proves (1).

## 3. Nilpotence for an odd solvable group

Let $A$ be odd and solvable with a fixed-point-free action by $P$ of prime order $p$. Then $A$ is nilpotent. Indeed $|A|\equiv1\bmod p$ by the orbits. Put $F=\prod_r O_r(A)$, a direct product since distinct normal prime-power factors commute. For a $P$-invariant Sylow $s$-subgroup $S$ of $A$ we have $[S,P]=S$ by §1. For $r\ne s$, apply (1) with $S$ in the role of $Q$ and $O_r(A)$ in the role of the acted-on group. We conclude that $S$ centralizes $O_r(A)$.

If $A/F\ne1$ take a nontrivial normal $s$-subgroup there by solvability, and let $B$ be its preimage. Choose a $P$-invariant Sylow $s$-subgroup $S$ of $A$. Then $B=F(B\cap S)$ by orders and normality. The $s$-part of $F$ lies in $B\cap S$ and its other factors centralize this Sylow subgroup of $B$ by the preceding paragraph. Thus $B\cap S$ is normal and hence characteristic in $B$, forcing $B\cap S\le O_s(A)\le F$. This contradicts $B>F$ and proves nilpotence.

## 4. Bounds

The groups here are given by finite tables and actions by lists of permutations. The only use of a splitting field can be obtained by factoring a polynomial of degree $N=p|Q|$ over the initial field and adjoining missing roots one at a time. Each adjunction has degree at most $N$ and at most $N$ are required, so a crude upper bound for the field size is $\ell^{N^N}$. All diagonalizations use linear systems over this finite field. Matrices have size at most the squared dimension of the original elementary abelian section. The choices of factors and minimal invariant subgroups can be made on masks in the input groups and their sections. This suffices for bounded trace inductions in v2.
