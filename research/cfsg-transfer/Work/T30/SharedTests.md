# Testing the shared-centre argument

The group $M$ is a quasisimple central $2$-cover of $S$ with unique central involution $c$ and some noncentral involution. Write (B), (N) for the tests of [Z4](Shared.md).

## 1. Odd classical groups

**Z6.** Both tests hold for all the odd classical simple quotients of [Z2](CentreTests.md). This includes the nonsquare self-adjoint symplectic four-space at $q\ge5$.

For (B), any kernel in the four's action gives the conclusion directly since $O(M)=1$. Otherwise use the two conditions in [CentreTests §§1–2](CentreTests.md). With $p$ the defining characteristic, the centralizing $v$ has trivial displacement on all the $p$-elements of each fixed group downstairs. Indeed these elements have unique odd lifts, and the displacement is in the odd core, of order prime to $p$ as specified there, and commutes with the given element. Generation on $S$ gives the conclusion by central displacement on $M$.

For (N) the identity is immediate. Use [FixedInvolutions §§1–4](../../HighRank/outer/FixedInvolutions.md) with its unique central involution hypothesis. A noncentral involution in the fixed group is automatic unless that group has rank one, since $c$ is fixed. In that remaining case $S=\operatorname{PSp}_4(q)$ and the involution is represented by a linear similitude $T$ of nonsquare multiplier $\lambda$ with $T^2=\lambda I$. It is outer by its multiplier, and on the extension-field plane over $k'=\mathbf F_q[T]$ in §3 of that note there is the fixed group $D=\operatorname{PSL}_2(q^2)$. Every projective element of $S$ centralizing $T$ preserves this subgroup. Indeed on representatives it conjugates $T$ to $\pm T$, so acts semilinearly on that plane over $k'$ and normalizes its special linear group. Thus the terminal derived subgroup $J$ of the preimage of $D$ is normal in the fixed group of $M$ and fixed pointwise by the involutory operator by central displacement. It is quasisimple, and contains $c$ by the rank-one result there.

We must check $Z(J)=\langle c\rangle$ and the centralizer in $\operatorname{Aut}(S)$. A central $2$-kernel over the simple projective line group $D$ in a perfect group with a unique involution in its centre has order at most two in this case. Here is the direct Sylow proof. A Sylow $2$-subgroup $P$ of $J$ has rank one and maps onto a noncyclic Sylow group of $D$ by [FixedInvolutions §3](../../HighRank/outer/FixedInvolutions.md). Thus $P$ is generalized quaternion by Part II, with centre of order two. Since $Z(J)$ is a central $2$-subgroup contained in $P$, it equals $\langle c\rangle$.

Every automorphism of $S$ is a semilinear similitude by [Symplectic §1](../../HighRank/balance/Symplectic.md). One centralizing $D$ has a representative commuting projectively with $\operatorname{SL}_2(k')$. The scalar displacements are trivial by perfectness of that group, as the conjugation of its matrices is a group homomorphism. The additive representative therefore commutes with the operators $aE_{12},aE_{21}$ for all $a\in k'$ by subtracting identity from the elementary matrices. Commuting also with their products forces $k'$-linearity and a scalar matrix by the matrix units. Thus the centralizer is abelian, which verifies the final clause of (N).

## 2. Involutions on the double alternating groups

**Z7.** Both (B) and (N) hold for $S=A_n$, $n\ge8$.

We use the double cover, lifts on disjoint supports and commutator facts of [Covers §2](../../HighRank/standard/Covers.md) and [DoubleCover §1](../../HighRank/outer/DoubleCover.md), as in [Z3](CentreTests.md). A useful convention is that if a permutation describing an automorphism agrees on a set of at least three letters with an even permutation preserving that set, the two actions agree on the full preimage of the alternating group of that set. Their difference centralizes the image, fixes the central involution, and hence has a displacement homomorphism from the alternating group there to a group of order two. This vanishes by three-cycle generation. Thus on a four-set we may change the parity of a permutation using two spare letters.

For a nonidentity involutory automorphism $s$, write its permutation as a product of $k$ transpositions with $l=n-2k$ fixed letters. We first prove a stronger individual assertion. An automorphism $v$ of order dividing two commuting with $s$ and satisfying
$$
                    [C_M(s),v]\le O(C_M(s))
$$
is $1$ or $s$.

For $l\ge4$ the fixed-letter argument of Z3 applies with $v$ in place of the other generator. It fixes all $l$ letters individually. If $k=1$ we are done. If $k=2$, $v$ is supported on the four moved letters. A lift of $s$, which is inner in this case, is in $C_M(s)$. The other double transpositions on these four letters displace it by $c$. A permutation of order two preserving $s$ which is a single transposition must swap one of its two pairs internally. It too displaces the lift by $c$, by extending it on two spare letters to a double transposition sharing one pair with $s$. These possibilities contradict the odd displacement. The only remaining actions are $1,s$.

For $k\ge3$ the pair argument of Z3 shows that $v$ on the moved letters is the identity or $s$. Indeed it must centralize each simultaneous triple-cycle on the pairs since the odd core of $C_{A_n}(s)$ acts trivially on those letters. Replace $v$ by $vs$ if necessary, which preserves the displacement condition and the involutory bound. It now fixes the moved letters pointwise. When $l\le3$ it remains to exclude a transposition $\tau$ on the remaining letters. Name three pairs of $s$ by $(a_1,a_2),(b_1,b_2),(d_1,d_2)$. Use the two disjoint double transpositions
$$
            h_1=(a_1\,b_1)(a_2\,b_2),\qquad
            h_2=(d_1\,d_2)\tau .
$$
On the support of $h_1$ the action of $s$ is another double transposition, so it multiplies a lift of $h_1$ by $c$. On the support of $h_2$ it is a single transposition and again multiplies a lift by $c$ by parity adjustment. Therefore the product of the lifts is fixed by $s$. But $\tau$ fixes the first lift and multiplies the second by $c$, impossible. This proves the assertion. For (B), a trivial action of a nonidentity four member already forces $v=1$. Otherwise the assertion at two distinct members gives $v=1$.

For (N) we give the noncentral fixed involutions explicitly. In each case a product of lifts of disjoint double transpositions is an involution, since the lifts commute and have the same central square. The resulting projection is nontrivial.

* For $k\ge4$ take the product from four pairs of $s$, grouped into two doubles. Each lift is fixed since the action on its four-set is inner by that same double.
* For $k=3$ use the two doubles $h_1,h_2$ above with any transposition $\tau$ on two fixed letters, available since $n\ge8$.
* For $k=2$ take the double of $s$ and a double on four fixed letters.
* For $k=1$ and $n\ge10$ use two disjoint doubles on fixed letters.

There remains a transposition at $n=8,9$. It is outer by [Alternating §1](../../HighRank/balance/Alternating.md). On the remaining $n-2$ letters, take the preimage $J$ of $A_{n-2}$. It is centralized pointwise by the action, and normal in $C_M(s)$ because the supporting set is invariant under the centralizer of the transposition. This is a perfect double cover. Indeed the derived subgroup maps onto the perfect alternating group, and a lift there of a double transposition has square $c$, so its order gives the full preimage. It is quasisimple with centre $\langle c\rangle$. Its image has centralizer on the original $n$ letters only the permutations of the two omitted letters, by the supports of three-cycles. This proves (N), including its exceptional clause.

## 3. The resulting joins

Let $S$ be a chosen maximum simple quotient type and $M$ a largest-order occurring cover. The following implications use the cited transfer inputs of Z1 and Z4.

* For $S=A_n$, $n\ge8$, if $M$ is nonsimple then [Covers §2](../../HighRank/standard/Covers.md) makes it a double cover. Z3 provides a noncentral involution. Z7 and Z4 give a rank-one occurrence. At this occurrence [T13 DQ](../T13/DoubleQuotient.md) gives an indexed answer for $G$, tag three at $10$ or $22$, under its stated ambient hypotheses. Neither centralization of the odd kernel nor uniqueness of a lift is a premise of this join.
* For the odd classical types of Z2 with nontrivial cyclic centre on $M$, either $r_2(M)=1$ and [T12 Q](../T12/04-Quaternion.md) applies on its domain, or there is a noncentral involution and Z6 with Z4 supplies a normal individual rank-one occurrence. The rank here is the rank of its **projected centralizer**. Recognition of $G$ at that occurrence still needs a separate argument, for example the dimension-dependent statements of T14. These implications impose no condition on the odd kernel.

Each automorphism test uses only finite matrix decompositions or permutation actions and the bounded calculations of the cited chapters. In particular the perfect preimage in the four-space is obtained by a terminal derived chain, and the ambient identification in the double alternating case passes through T13 and Part V with the original group table. The subgroup identifications in §§1–2 do not replace the answer on $G$.
