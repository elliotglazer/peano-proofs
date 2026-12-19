# Strict displacement for an arbitrary odd group of prime-power order

Use [S](Strict.md) with just the following change. Replace the elementary $P$ by a possibly nonabelian $p$-group $P\le H$ of elementary rank at least four, with $p\ge5$. Keep the action on $A$ through $P\rtimes S$ and faithfulness of $S$ on $\bar P=P/C_P(A)$, and keep one of the two normalizer conditions of S.

**Theorem P.** The hypotheses are still impossible.

In particular there is no assumption of a common large elementary subgroup invariant under the Sylow 2-group. The argument selects an elementary subgroup separately for each elementary 2-group $B\le S$ being tested. The action of $S$ on $\bar P$ is enough. This is useful even when its action on $P$ contains no given natural linear representation.

## 1. Choice of elementary subgroup

Write $K_0=C_P(A)$. For any elementary $B\le S$ choose a normal elementary $B$-invariant subgroup $\bar D$ of $\bar P$, maximal by order. By [F §1](Four.md) the action of $B$ on $\bar D$ is faithful. Thus the cost calculation of [W1](Weights.md) gives $d_A(B)\ge2r_2(B)$ without any rank restriction on $\bar D$, and the same holds on the binary dual. In particular

$$
                    \dim[A,B]\ge 2r_2(B)
\tag{1}
$$

by duality. If $r_p(K_0)\ge2$ then every subspace of $A$ is centralized by a plane of $P$. This gives the needed control in equality in W1, and control on every nonzero involution displacement.

Otherwise $K_0$ is cyclic or trivial, by the elementary odd $p$-group result of [I, Chapter 2](../../OddOrder/02-solvable.tex). We can arrange a group $D$ elementary of rank $r\ge4$ acting on $A$, normalized by $B$, such that

* $B$ acts faithfully on the occurring weights of $D$,
* for every plane in $D$, a plane of $P$ acts through it on $A$.

If $r_p(\bar P)\ge4$, take $D=\bar D$ using F. The preimage of a plane in $P$ is noncyclic and contains a plane, proving the second part. Otherwise $r_p(\bar P)=3$, since an elementary rank-four subgroup of $P$ loses at most a line. Use F in $P$ itself to choose $D$ normal, elementary and $B$-invariant of rank at least four. Its image in $\bar P$ has rank three and hence is maximal among normal elementary $B$-invariant subgroups there. Fact 2 of F §1 again gives faithfulness on the image, as required.

Thus W1 in equality, W2 for each involution, and W3 for **two members of $B$** apply with this $D$. In particular if all the relevant weights together span a space of dimension at most $r-2$ over $\mathbf F_p$, the entire corresponding binary subspace, including any Frobenius conjugates, is centralized by a common plane of $P$.

## 2. Two labels

Repeat [C §1](Crossing.md) supposing $A\nleq R$. Interchange the two labels if needed so their elementary images $B,B'$ have ranks $j,c$ with $j\ge c$ and $j>0$. Retain $A_0=A\cap R$ and $S_0=\sigma(R)$ there, so $B\triangleleft S_0$.

The following consequences will be used together.

1. $[A,B]\le A_0$. Every subspace of $[A,B]$ **centralized** by a plane of $P$ projects injectively under $\sigma_x$, since $A_0\cap U_*^x$ contains no nonzero vector with that property. Its dimension is at most $c\le j$.
2. $[A,S_0,B]\le A_0\cap A_0^x$ by normality in $R$ of both subgroups. More precisely for every $t\in S_0$ and $b\in B$, the subspace $[A,t,b]$ here cannot contain a nonzero subspace **normalized** by a plane of $P$.
3. No nonidentity $b\in B$ can have $[A,b]$ centralized by a plane of $P$. Indeed otherwise item 2 gives $[A,S_0,b]=0$. The subgroup of $B$ centralizing $[A,S_0]$ is then a nontrivial normal subgroup of $S_0$, so contains $1\ne z\in Z(S_0)$. Commuting $z$ with $S_0$ now gives $[A,z,S_0]=0$. Hence $[A,z]\le\Omega_1 Z(R)$, impossible by W2 and C §1. The same argument works for any nonzero involution displacement when $r_p(K_0)\ge2$.

If $r_p(K_0)\ge2$, item 1 and (1) already give a contradiction. Fix $D$ as in §1 otherwise. If $j\le2$, take any weight moved by $B$. If moved to an independent weight, W2 gives at least $\operatorname{ord}_p(2)\ge3$ dimensions in item 1, impossible. Otherwise every moved weight is moved to its negative. Each such pair gives at least $\operatorname{ord}_p(2)/\gcd(2,\operatorname{ord}_p(2))\ge2$ dimensions of displacement including Frobenius translates. At $j=1$ this suffices. At $j=2$ use two different nontrivial sign characters on moved weights, necessary by faithfulness. Their weights span at most two dimensions, so their combined displacement of dimension at least four contradicts item 1.

## 3. Choosing a single involution

Thus $j\ge3$. Decompose the $r$-space $D^*$ into the simultaneous signs of $B$ over $\mathbf F_p$. They span the binary character space $B^*$ by faithfulness. For an occurring weight $\lambda$, let $h$ be the rank of the signs occurring on its nonzero components. The $B$-orbit of $\lambda$ has size $2^h$.

If $r\ge5$, item 2 and W3 give $[A,B,B]=0$, whence every weight orbit has length at most two. Indeed four distinct weights in a square give a nonzero mixed displacement. On a weight orbit of length two the stabilizer in $B$ fixes each corresponding weight space pointwise. Otherwise a nonzero displacement on that space followed by the involution exchanging weights gives a nonzero mixed displacement.

At $r=4$ the following two assertions suffice.

* On an orbit of length two its stabilizer fixes its weight spaces pointwise, for exactly the same reason. Now the mixed displacement would be supported on just the two weights, so is impossible by W3 and item 2.
* If some $h\ge2$, then $h=2$, $j=3$, and the four sign characters on $D^*$ consist of the three nonzero characters in one plane and one independent character $\delta$. Every orbit of length greater than two is supported on the three characters in that plane.

For the second assertion take $b$ moving $\lambda$. For any $t\in B$ with $\lambda^t\notin\{\lambda,\lambda^b\}$, the square has four different weights and must be affinely independent by W3. On the signs contributing to $\lambda$ all three nontrivial patterns of $(b,t)$ must occur, since the three differences from $\lambda$ are linear combinations of the sums of its components on those patterns. As in [C §3](Crossing.md), the $b$-positive signs must separate every nonidentity element of $B/(C_B(\lambda)\langle b\rangle)$, and pairwise differences of negative signs must also do so. Thus at least $2h-1$ different signs occur. Hence $h=2$, and all three nonzero characters of a plane occur. With $j\ge3$ this leaves exactly the indicated fourth character. The plane is unique because the dependent triple in this list is unique. The same reasoning applies to every long orbit.

In this exceptional list take $b$ dual to $\delta$, trivial on the other three signs. It fixes every weight of every long orbit. In fact it fixes their spaces pointwise. If a nonzero displacement remained on one of those spaces, applying any member of $B$ exchanging that weight with a different one would give a nonzero mixed displacement supported on two weights, impossible as above. There are no nonzero $B$-fixed weights since the list has no trivial sign. Thus $[A,b]$ is supported on the $\delta$-line and possibly the zero weight. It is centralized by a plane, contradicting item 3.

In all remaining cases every weight orbit has length at most two. Choose $1\ne b\in B$ killing $j-1$ independent signs on $D^*$. Any nonzero weight displacement by $b$ is supported either in the $B$-fixed space of $D^*$ or on weights of the form

$$
                         \lambda_0+\lambda_\chi ,
$$

with $\lambda_0$ a fixed component and $\chi$ a sign negative on $b$. This follows from the length bound and the pointwise action of the stabilizers. The sum of the fixed space and all the negative sign spaces has dimension at most $r-(j-1)\le r-2$, since the $j-1$ chosen signs are nontrivial and positive on $b$. Therefore all of $[A,b]$ is centralized by a plane. This final contradiction to item 3 proves $A\le R$.

## 4. Conclusion

Now [S §§1–3](Strict.md) applies as written from the formation of $V$ onwards. The cost and equality assertions and the final control of an involution displacement all follow from §1 here. In particular a single elementary subgroup may be chosen after fixing the elementary image to test in each of those comparisons. This proves P.

The extra finite operations involve only the groups in F, the two $X$-labels of C, the quotient of $P$ by the action kernel, and individual weight spaces over the field of W1. No invariant subgroup under the whole Sylow group was inferred from choices invariant under its elementary subgroups.
