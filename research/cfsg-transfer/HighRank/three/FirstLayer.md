# A first central layer detects translations

Retain the strong elementary hypotheses and notation of [ClosePair](ClosePair.md), including $[P,Z]=1$ for $Z=\Omega_1 Z(T)$. In particular $P$ fixes $A=\Omega_1 Z(U)$, $Y=UPT_1$ contains $T$ and $P$, and every escaping group $X$ over $T$ as in [Primitive, §4](Primitive.md) gives strict displacement on
$$
                  E=\langle Z^X\rangle\le U,\qquad R=C_T(E)=O_2(X).
$$
Set $Q=O_2(H)$, $E_Q=E\cap Q$ and
$$
                   L=\{e\in E_Q:[e,T]\le Z\}.
$$
Here $Z\le Q$ by characteristic two, $Z\le L$, and all these groups are $T$-invariant.

**Theorem.** The quotient $X/R$ cannot be $\operatorname{SL}_2(2^n)$ for any $n\ge1$. In the solvable primitive case $|T:R|=2$ is also impossible. The proof works on a possibly much smaller subspace than $E$, without asking that this smaller subspace be $X$-invariant.

## 1. A criterion with two different subspaces

Suppose
$$
                            C_T(L)=R,                               \tag{1}
$$
and every nontrivial elementary subgroup $B$ of $T/R$ satisfies
$$
                            d_{E_Q}(B)>r_2(B).                       \tag{2}
$$
These two assumptions are incompatible.

First $W=\langle E^P\rangle$ is elementary by the reciprocal strict comparisons of [Strict, §1](Strict.md). Indeed each $E^p$ is normal in $U$, and the actions of the two groups on one another would each have fixed codimension strictly greater than the rank of the other modulo its centralizer. Those two ranks are the same two codimensions with their roles interchanged. Thus they commute and the proof applies to the full orbit by conjugation. We have $C_P(W)=1$ since $C_G(E)$ is prime to three by control at different labels. Both $W$ and
$$
                        W_1=\langle L^P\rangle
$$
are normal in $Y$, since $U$ normalizes every generator and $T_1$ normalizes $P,E,L$. Clearly $W_1\le Q$ and $[U,W_1]\le Z$.

In fact $C_P(W_1)=1$ as well. Condition (1) gives
$$
              C_U(W_1)=\bigcap_{p\in P} C_U(L)^p
                       =\bigcap_{p\in P} C_U(E)^p=C_U(W).
$$
Thus $C_P(W_1)$ acts trivially on $U/C_U(W)$, by comparing the actions on $W_1$. Its image on $W$ commutes with the image of $U$. A nonzero subspace $[W,C_P(W_1)]$ would then have a nonzero $U$-fixed vector. Such a vector belongs to $A$ and is fixed by $P$, impossible by coprime decomposition for $C_P(W_1)$. This proves the assertion. Consequently
$$
                         C_T(W_1)\le R\cap U                         \tag{3}
$$
by (1) and the faithful action of $P$ on $W_1/Z$, as in ClosePair, §3.

Use the graph of ClosePair, §3 with $W_1$ at the $Y$-vertices. The edge subgroup is $T$ because $X\cap Y$ is a subgroup over $T$ in $X$ and $[Y:T]=|P|$. In this application one needs $3\nmid|X\cap H|$ for this argument, or more directly $X\cap Y=T$. Here is the exact check when $X/R=\operatorname{SL}_2(2^n)$ or $|T:R|=2$ in the solvable primitive case. In the linear row $M/R$ is the point stabilizer and $n$ is odd by strong embedding at the common torus, as in Gap, §3. Hence $M$ has order prime to three. In the solvable row the action is cyclic inversion on a group of odd prime-power order by Primitive, §2 before the offender test: the complement of order two acts faithfully and irreducibly on the elementary primitive kernel, forcing dimension one, so its full preimage is cyclic by the Frattini test. The subgroup in the core is of order prime to three by strong embedding. The maximal subgroup over $T$ is the preimage of the complement in this primitive quotient, so again $M$ has order prime to three. More generally one can use the coset incidence with edges indexed by $T$ even when the same endpoints occur more than once, since passage between incident edges uses only the containment of $R$ or $U$ in the kernel of the relevant local action.

A pair of closest noncommuting groups exists as before, and each passes along the path to the last edge of the other. At a $Y$-vertex this uses (3). At an $X$-vertex choose the incoming edge and take the transport of $L$ according to that edge. It is contained in the previous $W_1$ and thus centralized by the passing group. Condition (1) puts the passing group in the normal subgroup $R$ of this vertex, so it belongs to the next edge as well. This uses no independence of $L$ from the choice of incoming edge.

Thus [ClosePair, §2](ClosePair.md) applies to the two groups unless their $H$ labels coincide. Since the groups do not commute, the labels must coincide. By $N_G(H)=H$ and generation there are noncommuting $L,L^h$ with $h\in H$. Then $E_Q,E_Q^h$ do not commute. Both are elementary subgroups of $Q\le U\cap U^h$. Condition (1) gives $C_T(E_Q)=R$. Thus by (2) the reciprocal strict inequalities for $E_Q,E_Q^h$ contradict one another just as in the first paragraph. This proves the criterion.

## 2. Detecting the first layer

In the linear row write $q=2^n$, $D=T/R$ the additive group of the field of order $q$, and $M=X\cap H$ as before. The torus in $M/R$ is transitive on $D^\#$, including the trivial case of one nonzero vector. It follows that a proper $M$-invariant subgroup of $T$ containing $R$ equals $R$.

We have
$$
                           m=\dim E/E_Q\le n/2 .                     \tag{4}
$$
As in [Natural, §3](Natural.md), apply [Binary](Binary.md) to $K/Q$ on $Q/\Phi(Q)$, faithful by characteristic two and the Frattini action test. The elementary subgroup $EQ/Q$ fixes the image of $Q\cap R$, of codimension at most $n$. The same proof gives $m=0$ whenever $|T:R|=2$ without any restriction on the torus or the remainder of $X$.

Suppose (2) holds. Then $T$ acts nontrivially on $E_Q$. Its fixed space is $Z$, so $E_Q/Z$ has nonzero fixed space under the 2-group $T$, giving $L>Z$. The group $M$ normalizes $T$ in the linear case and normalizes $E_Q,Z$, so it normalizes $C_T(L)<T$. This centralizer contains $R$, hence equals $R$ as observed above. For $|T:R|=2$ the same follows by index alone, and strictness (2) already holds by $m=0$. This proves the solvable assertion and handles $n=1$.

## 3. Cost on the subgroup inside $Q$

Assume $n\ge3$ odd in the linear row. Use [Gap, §§3–4](Gap.md), whose polynomial-module calculation applies to every odd $n>1$. The assumption of rank at least five there was only needed to reach that row in the other catalogue comparisons. The argument excluding a single natural orbit with trivial factors needs only that $C_E(X)=1$, $E$ is generated by the translates of $Z$, and a natural module is already excluded. These hold here.

For any nonidentity translation, the displacement on $E$ is therefore at least $2n$ except possibly in the following case. On extension to $\mathbf F_q$ the nontrivial composition factors consist of one Frobenius orbit of length $f=n/3$ of three-fold tensors of distinct natural twists. Indeed for a digit set of size $u$ in an orbit of length $f$, the integer $l=n/f$ divides $u$ and is odd. The orbit costs $f\,2^{u-1}$. Two nonempty orbits cost at least $2n$, counting multiplicities. For a single one with $u\ge2$ this lower bound holds if $l=1$, or $l\ge5$, or $l=3$ and $u>3$. Only $l=u=3$ remains.

In the ordinary case each nonzero element of $B\le D$ has displacement on $E_Q$ at least $2n-m>n$ by (4), proving (2). In the exceptional case the displacement on $E$ of one such element is at least $4f$. If $r_2(B)\le2f$, then
$$
                         4f-m\ge(5/2)f>2f
$$
settles (2). If $r_2(B)>2f$, choose parameters $a,b\in B^\#$ with $b/a$ outside the subfield of order $2^f$. These exist because even the entire $a\mathbf F_{2^f}$ has dimension only $f$.

On any of the three-fold tensors, the three digits are $i,i+f,i+2f$ modulo $n$. The displacement of translation $a$ is four. The fixed codimension of the two translations together is at least five. Write $x_j,y_j$ for a basis of the $j$th natural twist in which translation $c$ fixes $x_j$ and takes $y_j$ to $y_j+c^{2^j}x_j$. The three tensors with $y$ at one position and $x$ at the others are sent by the difference operator into the all-$x$ line with row of coefficients
$$
                   (c^{2^i},c^{2^{i+f}},c^{2^{i+2f}}).
$$
The rows at $a,b$ are independent by the choice of $b/a$. Thus some vector fixed by $a$ is moved by $b$, proving the additional dimension. Fixed codimension on the entire module is at least the sum over its composition factors by intersecting a filtration with the fixed space. Consequently
$$
                 d_{E_Q}(B)\ge 5f-m\ge(7/2)f>3f=n.
$$
This proves (2) in the exceptional case as well. Sections 1–2 now exclude the linear row.

### Checks

* The comparison in §1 uses strict displacement on $E_Q$ in the same $H$ label and central displacement on $L$ at different $H$ labels. Strict displacement on the larger $E$ alone would not justify the first comparison, because the common $H$ need not transport $U$ to itself.
* The integer $m$ in (4) is a codimension inside a single module. It bounds the loss of fixed codimension upon restriction to $E_Q$ even when $E_Q$ is not an $X$-module.
* At $n=3$ the exceptional tensor costs four on one translation and at least five on the pair, with $m\le1$. Thus the smallest periodic digit set has been included.
