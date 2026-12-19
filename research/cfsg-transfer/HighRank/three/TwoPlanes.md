# Two independent square involutions on the extraspecial group

Retain the last alternative (1) of [Abelian](Abelian.md). We write $P$ for the extraspecial group of order $3^5$ and exponent three, $\Sigma$ for the complement, $S=\Omega_1\Sigma$ for the four-group and $Z(P)=\langle z\rangle$. Thus
$$
        \Sigma=C_4\times C_4\quad\text{or}\quad C_8\times C_4.
$$
On $P/Z(P)$ the two perpendicular planes are the simultaneous sign spaces for independent nontrivial signs of $S$. Write $P_1,P_2$ for their preimages of order $27$, and $s_i$ for the involution negative on plane $i$ alone. Put $s_3=s_1s_2$. All three involutions fix $z$. Each $s_i$ for $i=1,2$ fixes $P_{3-i}$ pointwise since it induces the identity on the Frattini quotient there. The element $s_3$ inverts the whole Frattini quotient of $P$. In particular $P=[P,s_3]$.

## 1. Nonlinear movement

Let $V$ be a finite binary module for $P\rtimes\Sigma$ on which $P$ acts faithfully. Write $d_V(B)=\operatorname{codim} C_V(B)$. Then
$$
  d_V(b)\ge6\ (b\in S^\#),\qquad
  d_V(b)\ge9\ (b\in\Sigma\setminus S),\qquad d_V(S)\ge10.            \tag{1}
$$
For an element $b\in S^\#$ choose one of its negative planes. There exists a noncentral three $y$ in the corresponding $P_i$ inverted by $b$, by taking a difference, and for every such three
$$
                       \dim [[V,b]^y,b]\ge6 .                       \tag{2}
$$

In detail extend scalars to $\mathbf F_4$ and use the two nontrivial $z$-eigenspaces $V_+,V_-$, both present by faithfulness and squaring the coefficients. After interchanging the indices assume $b$ is negative on plane one. Choose a noncentral $y_1\in P_1$ inverted by $s_1$ and a noncentral $y_2\in P_2$ inverted by $s_2$. On each $V_\pm$ all nine joint weight spaces of $y_1,y_2$ have the same positive dimension. In fact each $P_i$ conjugates $y_i$ to its three central translates and fixes the other generator. Thus the two independent shifts act transitively on the nine weights. In particular $y=y_1$ moves at least twelve dimensions combining the two central weights. The inverse-pair calculation of [Inversion, §1](Inversion.md) gives (2) and the first rank bound. For the simultaneous fixed space under $S$, the action on the nine spaces has four orbits, according as each coordinate is zero or nonzero. On each orbit a fixed vector is determined by its projection onto a single weight space. The loss is therefore at least five dimensions on each $V_\pm$, proving the last bound of (1). The second follows by taking a power of order four and using the block count of [QuaternionActor, §2](QuaternionActor.md).

## 2. Three extra dimensions with a fixed space of free vectors

Let $L\le C_V(S)$ have odd dimension $n$, and suppose every nonzero vector in $L$ has trivial stabilizer in $P$. Then
$$
                         d_V(b)\ge n+3\qquad(b\in\Sigma^\#).         \tag{3}
$$
Such a space already implies faithfulness. It suffices to consider $b\in S^\#$, since every nonidentity cyclic 2-subgroup contains an involution. Use the negative plane and $y=y_1$ of §1.

Project $L$ onto $[V,y]$ along $C_V(y)$. This is injective by the stabilizer assumption and is equivariant for $S$, since $S$ normalizes $\langle y\rangle$. Thus $n\le\dim C_{[V,y]}(S)$. Over $\mathbf F_4$ the two nontrivial $y$-eigenspaces are interchanged by $b$. Write $h$ for the common dimension. Then $d_{[V,y]}(b)=h$ and projection onto one eigenspace identifies the $b$-fixed space there with that eigenspace, equivariantly for $s_2$. But $s_2$ costs at least two dimensions on that one eigenspace. Indeed on each of $V_+,V_-$ it interchanges the two nontrivial $y_2$-weights at any chosen $y$-weight. Consequently $h\ge n+2$.

We give the additional unit of displacement carefully. On $C_V(z)$ the $P$-action is through the elementary abelian quotient $P/Z(P)$. If some weight there is moved to a different weight by $b$, choose $y$ in the first plane so that this weight is trivial on $y$. This is possible since its restriction to the plane has a nonzero kernel and any such vector has an inverted lift. The other weight is also trivial on $y$ since $b$ inverts $y$. The interchange costs a further dimension on $C_V(y)$, so $d_V(b)\ge n+3$. If no weight is moved, every weight on $C_V(z)$ is trivial on the negative plane, so $[V,y]$ comes entirely from $V_+,V_-$. In that case $h$ is even. Each of $V_+,V_-$ contributes equally, by the nine equal multiplicities and the Frobenius interchange. As $n$ is odd, $h\ge n+3$ again. This proves (3).

## 3. The alternatives on an arbitrary binary module

For a binary module $A$ of $P\rtimes\Sigma$, not assumed faithful, one of the following holds.
1. $r_3(C_P(A))\ge2$.
2. $d_A(b)\ge6$ for every $b\in S^\#$.
3. $d_A(b)\ge2$ for every $b\in S^\#$, $d_A(S)\ge4$, and there is a nonzero $e\in C_A(\Sigma)$ centralized by a 3-plane in $P$.

If $z$ moves $A$ then $P$ is faithful there, since every nontrivial normal subgroup of $P$ meets its centre, and (1) applies. Otherwise take the weights on $P/Z(P)$ over $\mathbf F_4$. By [Abelian, §4](Abelian.md) the action of $\Sigma$ on each ternary plane is through field multiplications in dimension two, by a cyclic group of order at least four. This action and its dual are free on nonzero vectors modulo their respective kernels. The two kernels meet trivially. Thus a weight with both components nonzero has a $\Sigma$-orbit of size $|\Sigma|\ge16$. Each nonidentity element of $S$ interchanges at least eight pairs and we are in case 2.

If all nontrivial weights use one plane, the other $P_i$ is in the kernel and case 1 holds. Otherwise there are two separate orbits supported on different planes, each of size at least four. Every nonidentity member of $S$ moves at least one entire orbit in pairs. Simultaneous fixed vectors cost at least two dimensions on each of these two separate orbits. The sum of the weight spaces supported on the first plane is defined over the binary field, either by squaring the weights or as $[C_A(P_2),P_1]$. Its nonzero fixed space under the 2-group $\Sigma$ supplies $e$ centralized by $P_2$. This proves the alternatives.

## 4. An estimate in the escaping subgroup

Use the setting of [Square, §3](Square.md), including the actual involution lifts in the elementary subgroup of rank $j$ in $T/R$ and the presence in the escaping 2-local of a three with no involutory inverter. In addition to (3) there we may use
$$
                j\ge4\ \Longrightarrow\ d_V(B)\ge2j,\qquad
                d_V(B)\ge3j/2\quad(j\ge1).                         \tag{4}
$$
Indeed the first inequality follows by the same catalogue check in Square, §3, without making the comparison to $j+1$. The solvable case has rank at most two. Where the simple section is prime to three the bound was already $2j$. All higher-dimensional or overgroup exclusions there precede the displacement estimates. The odd linear and unitary small dimensions and the two residual sporadic rows have 2-rank at most three in the allowed automorphism groups by the rank bounds in [Hyperplane, §2](Hyperplane.md). In even characteristic the three remaining small dimensions are excluded by the inner involution and its conjugate giving product of order divisible by three. This leaves only the stated $3'$ bound when $j\ge4$. For $j=1,2,3$ the integer lower bounds from Square are $2,3,5$, sufficient for the second inequality.

All weight-space comparisons after scalar extension measure the original binary dimensions. Section 2 uses only the joint action of $S$ and $P$ and the odd dimension of $L$. No semisimplicity is assumed for the 2-group action.
