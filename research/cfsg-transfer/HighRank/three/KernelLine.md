# Rank-one displacements and the extra odd kernel

Use [ClassTwo](ClassTwo.md) with $U$ of class two. In particular
$$
 K=O_{3'}(H),\quad Q=O_2(H),\quad
 H/K=P\rtimes\Sigma,\quad T=UT_1,\quad A=\Omega_1 Z(U),
 \qquad V=\Omega_1 Z(Q) .
$$
Recall $T$ is Sylow in $H$, $U=T\cap K$, and $P$ is a lifted Sylow 3-subgroup of rank three which normalizes $U$. By [ClassTwo, §7](ClassTwo.md) choose $1\ne z\in Z=\Omega_1 Z(T)$ fixed by $P$. It need not be fixed by $H$. We have $Z(U)\le Q$ by characteristic two, so $A=C_V(U)$, and $[V,U,U]=1$ by class two. Also $K/Q$ is solvable. Indeed as in [Six, §3](Six.md) the action of $H/Q$ on $Q/\Phi(Q)$ is faithful, making $U/Q$ elementary by quadraticity. The only possible nonabelian simple $3'$-section would be Suzuki by [ThreePrime](ThreePrime.md), impossible since a quotient of a subgroup has abelian Sylow 2-subgroups here. Thus $K$ too is solvable.

**Theorem.** If an involution $x\in T$ acts as a transvection on $A$, its image in $\Sigma$ centralizes $\bar P=P/C_P(A)$.

The point is to permit $K>U$, including $U>Q$. The proof first records how the $3'$-condition restricts a transvection on the fixed space of a 2-group.

## 1. Odd prime layers

Let $N$ be an elementary abelian group of odd prime exponent $r\ge5$, acting on a binary module $W$. Let a 2-group $B$ normalize $N$, and suppose $[W,B,B]=0$. Suppose an involution $t$ normalizes both $N$ and $B$ and has displacement at most one on $C_W(B)$. Then
$$
                         [C_{[W,N]}(B),t]=0 .                        \tag{1}
$$
These actions can be taken in a larger group. None needs to be faithful.

Extend scalars to a finite field splitting $N$. On $[W,N]$ consider the occurring nonzero individual weights. Each $B$-orbit has size at most two. Indeed the action of $B$ on $W$ is elementary abelian by quadraticity, and an orbit with at least four members would supply two operators $b,c$ such that the four translates of a weight by $1,b,c,bc$ are distinct. On a nonzero vector at that weight, $(b-1)(c-1)$ would have four nonzero components. Each orbit gives its own nonzero summand of the $B$-fixed space by the fixed-vector argument. The summands are permuted by $t$ and by scalar Frobenius.

Every Frobenius orbit on individual nonzero weights has length at least three, since its length is the order of two modulo $r$. Thus Frobenius fixes no $B$-orbit. If $t$ moves any $B$-orbit, it moves exactly two by the displacement bound, so Frobenius must interchange them. Their union has size at most four and is a single Frobenius orbit of size four. In fact the two $B$-orbits have equal size, their union has size at least three, and a cycle of size three would leave a fixed point. Now $t$ commutes with the four-cycle and has order dividing two, hence acts trivially or by its square. In either case it preserves the two $B$-orbits, a contradiction. If $t$ preserves all $B$-orbits but acts nontrivially on a fixed-space summand, it has positive displacement also on its distinct Frobenius translate. This too is impossible and proves (1).

## 2. Two uses of the layer argument

We have
$$
 \begin{array}{ll}
 \text{(a)} & x\in T,\ x^2=1,\ d_A(x)=1
                          \ \Longrightarrow\ [A,x]\le C_V(K),\\
 \text{(b)} & x\in H,\ x^2=1,\ d_V(x)\le1
                          \ \Longrightarrow\ z^x=z.
 \end{array}                                                        \tag{2}
$$

For (a) work down a series from $1$ to $K$ of $H$-normal subgroups with elementary abelian factors. It exists by solvability of $K$, using characteristic abelian layers and prime sublayers. At stage $K_0$ use $W=C_V(K_0)$, acted on by $H/K_0$. For a 2-factor $K_1/K_0$ the image of $U$ contains the factor by Sylow conjugacy and normality in $K/K_0$. Thus $C_W(U)$ is unchanged on passing to $C_V(K_1)$. For an odd factor $N=K_1/K_0$ use
$$
                          W=C_W(N)\oplus[W,N]
$$
and (1) with $B$ the image of $U$ and $t=x$. The displacement of $x$ on $C_W(U)$ is contained entirely in $C_V(K_1)$. Hence the original displacement line remains in the fixed summand at every step. This proves (a).

For (b) keep the initially given $z$ fixed by $P,T$. At each stage we have a possibly new vector $z_0$ still fixed by $P,T$ and satisfying $[z_0,x]=[z,x]$ in additive notation. Across a 2-factor it already lies in the next fixed subspace. Across an odd factor use the same decomposition and (1) with $B=1$, so $x$ fixes the entire moving summand and we may discard the component of $z_0$ there. The projection is $H$-equivariant since $N$ is normal at that stage. At the end the projected vector is fixed by $K,P,T$, hence by $H$. This proves (b) for the original $z$. No normality of $U$ in $H$ was used in either assertion.

## 3. A normal four-group would result

Suppose an $x$ as in (a) has nontrivial action on $\bar P$ by conjugation. On $A$ write $s$ for its transvection. The conjugates $s^p$ for $p\in P$ have pairwise products in the odd group $\bar P$ since $s$ normalizes $\bar P$. There are exactly three distinct such transvections, and their displacement lines span a plane $L$. Here is the calculation. For two distinct ones $1+v_i f_i$, $1+v_j f_j$ with vector-functional notation, the two cross evaluations $f_i(v_j),f_j(v_i)$ must both be one. Otherwise their product is unipotent and has 2-power order, impossible. The conjugate of one by the other has vector $v_i+v_j$ and functional $f_i+f_j$. This transvection is in the same $\bar P$-coset. Any further distinct conjugate of $s$ under $P$ would have its vector evaluated to zero by $f_i+f_j$, so it must equal this third transvection. There are at least two since $s$ does not centralize $\bar P$, hence at least three since the orbit has odd order.

By (2a), $K$ fixes the displacement line of $s$ and thus each of its $P$-conjugates by normality of $K$. The group $T$ preserves $L$ since its action on $A$ commutes with $s$ and normalizes the action of $P$. Therefore
$$
                     L\triangleleft H,\qquad H/C_H(L)=S_3.           \tag{3}
$$
Indeed $P$ permutes the three nonzero vectors transitively and $s$ induces a transposition on them. All nonidentity members of $\langle z,L\rangle$ have centralizers contained in $H$. This is an elementary subgroup of $A$ with $z\notin L$, since $P$ fixes $z$. The kernel of $P$ on $L$ has index three, meets an elementary triple in a plane or more and centralizes each such member. Use local containment.

## 4. The reverse action on the conjugate centre

By [Dihedral](Dihedral.md) or [Lifts, §1](Lifts.md), choose a conjugate $y=z^g\in T$ acting as a transposition on $L$ in (3). Let $l$ be its nonzero fixed vector in $L$. We have $l\in C_G(y)\le H^g$. In $L^g$ choose $0\ne c$ fixed by $l$. Then $c\in C_G(l)\le H$. The elements $c,y$ commute, being transported from $L,z$. Therefore the image of $c$ on $L$ is either trivial or the same transposition as that of $y$. One of $c,yc$ centralizes $L$. Both are nonidentity members of $\langle z,L\rangle^g$, with centralizers contained in $H^g$. We conclude $L\le H^g$.

Since $y\in V^g\triangleleft H^g$ we have
$$
                    \langle l\rangle=[L,y]\le V^g,
          \qquad Q^g\le C_G(l)\le H.
$$
The plane $L$ cannot lie in $V^g$ since $y$ does not centralize it. Hence $L\cap V^g=\langle l\rangle$. The groups $L,V^g$ normalize each other, the first because $L\le H^g$ and the second because $V^g\le H$. Consequently any member of $L$ moving $y$ induces a transvection on $V^g$ with displacement line $\langle l\rangle$. Yet (2b) transported by $g$ says precisely that such an involution of $H^g$ must fix $z^g=y$. This contradiction proves the theorem.

### Checks

* Centralizer containment of the three members of the plane and their translates by $z$ replaces any assertion that $H=C_G(z)$. Only $z$ fixed by $P,T$ was needed.
* The first use of (1) is on a fixed space and needs a quadratic action of $U$. The second is on the entire module and uses $B=1$. No action of a chosen lift on the odd chief factors of its own centralizer is assumed.
* The case of a Frobenius cycle of length four is essential. Orbit counting alone would allow two fixed-space summands of dimension one interchanged by $t$. The order of $t$ on the four individual weights excludes exactly this possibility.

## 5. Vanishing of all transvections

In fact there are **no** involutions of $T$ acting as transvections on $A$. Otherwise the theorem says that $s$ centralizes $\bar P$. Hence its displacement line is fixed by $P$, and it is fixed by $T$ since the image of $T$ on $A$ is abelian. By (2a) it is fixed by $K$. This gives $\Omega_1 Z(H)\ne1$, contrary to ClassTwo.

We give a useful relative form of the argument. Take $I\le C_\Sigma(\bar P)$ such that every member of $I$ has an involutory lift in $T$, with the identity lifted to itself. Write
$$
               U_*=\pi^{-1}(I)\cap T,\qquad A_*=C_A(I)=C_V(U_*).
$$
For $s\in\Sigma\setminus I$ suppose each member of $sI$ also has an involutory lift in $T$. Then $s$ cannot act as a transvection on $A_*$. There is no simultaneous lift condition on $I\langle s\rangle$.

For the odd step of (2a) take the $U$-orbits of the nonzero weights on $[W,N]$ in §1. Denote Frobenius on these orbits by $\sigma$. For every such orbit $D$,
$$
          \sigma(D)\ne D^t \quad
           \text{for }t\in T\text{ of order at most two}.            \tag{4}
$$
Indeed equality gives $\sigma^2(D)=D$ since Frobenius commutes with $t$ and $U\triangleleft T$. Each individual Frobenius cycle has length at least three, whereas $|D|\le2$. We would have two orbits of size two interchanged by Frobenius and the four-cycle obstruction of §1, proving (4). On these $U$-orbits the whole action of $T$ factors through $\Sigma$. By (4) no $I$-orbit is preserved by Frobenius since all its operators have involutory lifts. Nor can an $I$-orbit be taken by $s$ to its Frobenius translate, since the operators in $sI$ have such lifts as well.

Group the weight spaces by $U_*$-orbits and take the nonzero fixed summand of $U_*$ on each group. A transvection cannot interchange two such summands, since Frobenius would interchange the same two. If all are preserved, any nonzero displacement occurs again on a distinct Frobenius translate. Therefore an involution over $s$ with displacement one on $A_*$ has zero displacement on $C_{[W,N]}(U_*)$. The induction of (2a), using $U_*$ in the fixed spaces, gives
$$
                           [A_*,s]\le C_V(K).
$$
In the 2-factor step the image of $U$ still contains the factor, so that step is unchanged. Now $P$ preserves $A_*$ since $I$ commutes with $\bar P$. If the transvection centralizes the image of $P$ on $A_*$ its line would be central in $H$ as above. Otherwise §§3–4 apply verbatim to this line and its $P$-orbit, using the original (2b) for the reverse action. This proves the relative form.

## 6. The displacement bound on a realized subgroup

Call $B\le\Sigma$ realized when $B=\pi(L)$ for an elementary $L\le T$. Let
$$
     I=B\cap C_\Sigma(\bar P),\quad h=r_2(I),\quad f=r_2(B/I),
               \qquad A_*=C_A(I).
$$
Then
$$
                f>0\quad\Longrightarrow\quad
                 d_A(B)\ge d_A(I)+f+1 .                              \tag{5}
$$
In particular if $B$ is faithful on $\bar P$ and nontrivial, its displacement is strictly greater than its rank. This strengthens the bound of [Strict, §2](Strict.md) for the groups realized here.

Indeed $\bar P$ remains faithful on $A_*$ by the fixed-vector argument of [CentralActive, §3](CentralActive.md). The group $B/I$ acts faithfully on $\bar P$. Take a self-centralizing invariant abelian normal subgroup there as in [Elementary, §1](Elementary.md) and use its order-three layer $D$, on which $B/I$ acts faithfully. On the individual weights of $D$ on $A_*$ over the quadratic extension, the stabilizers of the $B/I$-orbits intersect trivially by faithfulness on $D$. Write the orbit sizes as $2^{a_i}$ with common individual multiplicity $m_i$ in each orbit. The fixed codimension on this orbit is at least $(2^{a_i}-1)m_i$, since a fixed vector is determined by a single coordinate. Thus
$$
        d_{A_*}(B/I)\ge\sum_i(2^{a_i}-1)m_i\ge\sum_i a_i\ge f.
$$
The last inequality holds since the acting quotient on each orbit has rank $a_i$. If equality holds throughout, all nontrivial orbits are pairs of multiplicity one, and the $f$ signs defining the pairs are independent. Every fixed weight space is fixed pointwise. An operator switching just one pair has displacement one on $A_*$, excluded by §5 since $B$ is realized. Adding $d_A(I)$ gives (5).

## 7. A test for an operator lacking a specified involutory lift

Let $t\in T$ act as a transvection on $A$. Suppose some subgroup $B\le P$ **moves** its displacement line, and that
$$
                             [V,B,t^2]=1 .                            \tag{6}
$$
Then we again obtain a contradiction. This test does not require $t$ to have order two. For clarity, moving a line here means some element of $B$ moves its unique nonzero member.

Repeat the odd-layer proof of (2a). Although the action of $t$ on the individual weight spaces need not square to one, it squares to one on $U$-orbits since $t^2\in U$. If the displacement line occurs on $C_{[W,N]}(U)$, the only possible failure of (1) is that $t$ interchanges two $U$-orbits interchanged also by Frobenius. Otherwise positive displacement on a preserved orbit would be repeated on a distinct orbit by Frobenius. As in §1 there must be a single Frobenius cycle on four weights. Its commuting permutation by $t$ must be a shift by one or three positions, since the double shift preserves the two $U$-orbits. Thus $t^2$ moves each of these four individual weights.

For $b\in B$ the difference $v^b-v$ of a vector at one of the four individual weights is fixed by $t^2$ by (6). But $b$ normalizes $U$ and permutes all weight spaces at this layer. If it sends the chosen weight to a different $U$-orbit, the component in the first orbit is $-v$, which cannot be fixed for nonzero $v$. If it preserves the $U$-orbit then it fixes that individual weight since it has odd order. In that case the difference is supported on one weight and must vanish. Hence $B$ fixes every vector on the four spaces. Since the displacement is supported there, this contradicts the hypothesis on its line.

Consequently the original line is in $C_V(K)$ by the same induction as for (2a). Its $P$-orbit now gives the contradiction of §§3–4. Indeed $t$ normalizes the action of $P$ on $A$, and its transvection cannot centralize that action since its line is moved by $B$. The construction of the normal plane needs only this transvection, and the involution used in §4 is supplied independently by the class of $z$.
