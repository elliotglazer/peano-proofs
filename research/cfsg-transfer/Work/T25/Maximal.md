# Maximal nonconstrained centralizers

Use [Selection](Selection.md) and the notation $X_B,K_B,Y_B,P_B,D_B,Z_B,V_i,S_i$ there, now for any nontrivial elementary $p$-subgroup $B$ of $G$. A subgroup $B$ is constrained if $D_B\le P_B$. All statements below concern odd $p$. Neither locality of the weak core nor any parity test is needed.

## M1. From a larger constrained centralizer

Take a nonconstrained $B$. Let $x\in Y_B\setminus\bar B$ have order $p$. The elementary group $\langle\bar B,x\rangle$ lifts through the $p'$-kernel $K_B$ to an elementary $F$ containing $B$, by taking a Sylow subgroup through $B$. The map $X_F\to C_{Y_B}(x)$ is onto by fixed lifts through $K_B$ as in [Constrained C1](Constrained.md). Consequently if $F$ is constrained, $C_{Y_B}(x)$ has self-centralizing $p$-core after removal of its normal $p'$-core. Indeed quotients by normal $p'$-subgroups have the same final quotient on removing their normal $p'$-core, by inverse images.

Such a centralizer cannot have a nontrivial normal perfect central extension $J$ of a product of nonabelian simple groups of order divisible by $p$, with central kernel a $p$-group. Its normal $p'$-core would meet $J$ trivially by projection and the kernel order. In the quotient the normal $p$-core centralizes the image of $J$ modulo its center, by mutual normality and the absence of normal $p$-subgroups in the simple product. It then centralizes that image by perfection, impossible. This is also the local test used in [T26, Constrained §1](../T26/Constrained.md).

We deduce the following implication:
$$
 F\text{ constrained}\quad\Longrightarrow\quad
   x\text{ fixes each }i\text{ and acts nontrivially on every }S_i .
                                                                    \tag{1}
$$
For each factor on which $x$ acts trivially, it centralizes $V_i$ by perfection. For any orbit of length $p$, take the image of
$$
               V_i\longrightarrow \prod_{j\in i^{\langle x\rangle}} V_j,
       \qquad v\longmapsto v v^x\cdots v^{x^{p-1}}.
$$
This is a homomorphism since distinct lifted factors commute. Its image is independent of the starting index, fixed by $x$, and projects to a simple diagonal on that orbit with central $p$-kernel. Take together all such images and all the centralized $V_i$. Their product is normal in $C_{Y_B}(x)$, since the centralizer permutes the orbits preserving lengths and the trivial-action condition. The product is perfect and projects onto the direct product of the corresponding simple diagonals and factors, with kernel inside $Z_B$. If nontrivial it contradicts the preceding test. This proves (1) even for nonsplit central products.

## M2. Maximality inside a fixed elementary group

Let $B$ be maximal by inclusion among the nonconstrained nontrivial subgroups of an elementary $E\le G$. This is possible whenever $E$ has any nonconstrained line, by finite maximization. Then $E$ stabilizes every factor and acts on each $S_i$ with kernel precisely $B$, by applying (1) to actual images of $E\setminus B$. In particular the rank of the induced elementary automorphism group on each factor is $r_p(E)-r_p(B)$, and all the associated canonical $p$-components are $E$-invariant.

If $E$ is maximal by inclusion in $G$, every order-$p$ element of $C_{Y_B}(\bar E)$ lies in $\bar E$ by Sylow lifting through $K_B$. Thus the order-$p$ elements of $C_{P_B}(\bar E)$ lie in $\bar B$. Indeed they centralize all $V_i$ and (1) applies. In particular if $B<E$ and $u$ is a noncentral element of order $p$ in some $V_i$ fixed by $\bar E$, then there is exactly one factor. Otherwise $u\in\bar E\setminus\bar B$ centralizes another factor, contradicting (1). When at least one $V_i$ is centerless, the required element exists by the orbit count on $V_i$ and Cauchy's theorem. In all these conclusions with $E$ maximal, even $Y_E$ itself is a $p$-group when $E$ is constrained. In that case every element of prime order different from $p$ in $X_E$ lies in $K_E$ by Constrained C3, so Sylow lifting for primes dividing the quotient, or taking the prime-to-$p$ part of a lift, gives the assertion. More explicitly, every cyclic $p'$-subgroup of $X_E$ is $E$-invariant and C3 applies to the entire cyclic subgroup.

## M3. Maximality among all elementary groups

Suppose every elementary $F>B$ in $G$ of rank $r_p(B)+1$ is constrained. Thus (1) applies to every $x$ of order $p$ outside $\bar B$ in $Y_B$. Every element of order $p$ of $P_B$ consequently belongs to $\bar B$, since it centralizes the lifted components.

There is exactly one $V_i$. Indeed in each $V_i$ there is a noncentral element of order $p$. If all elements of order $p$ were central, the normal-complement proof of [Intersections §3](../../B7/Intersections.md) would give a normal $p'$-complement in this perfect group of order divisible by $p$, impossible. Such an element lies outside the central $\bar B$ and would centralize every other factor. This proves uniqueness. Denote the lift by $V$. It is normal in $Y_B$.

In fact
$$
          C_{Y_B}(V)=P_B,\qquad
          V/Z(V)\le Y_B/P_B\le\operatorname{Aut}(V/Z(V)).             \tag{2}
$$
All elements of order $p$ of $P_B$ lie in $\bar B\le Z(Y_B)$. By the odd-prime automorphism proof of [Intersections §3](../../B7/Intersections.md), the action of $Y_B$ on $P_B$ has $p$-power order. The intersection $C_{Y_B}(V)\cap D_B$ is $Z_B$ by faithfulness on the socle in Selection V1. Thus $C_{Y_B}(V)$ is a normal $p$-group, equal to $P_B$. Perfection of $V$ now proves (2).

## M4. A line maximal among elementary groups

For a nonconstrained line $B$ all of whose containing planes in $G$ are constrained, $P_B$ has a unique subgroup of order $p$ by M3 and therefore is cyclic. By (2) and [Lines L3](Lines.md) the canonical $p$-component $J$ over $V$ has every $p$-subgroup of $C_G(J)$ cyclic. Whenever a realizing elementary $E$ contains that line one has $\widehat S$, and if $J\cap K_B\le Z(J)$, also $S^*$. This route does not require an escaping line, the plane-extension assumption of Lines L1, or strong embedding.

In particular the parity selection of [Selection V3–V4](Selection.md) followed by M4 works if every elementary plane containing the resulting nonconstrained line is constrained. Constraint on just the planes inside the chosen $E$ yields M2 instead and does not imply M4 here. When the maximal nonconstrained subgroup has higher rank, the kernel in M2 or M3 can have that higher rank. No change to a line kernel is inferred.

All lifts and socle tests have the bounds of Selection V5. The orbit products have length $p\le n=|G|$, and maximality is checked by enumeration of at most $2^n$ subgroup masks. The normal-complement and automorphism arguments in Intersections §3 are bounded by induction on group order and finite transfers. No use of an unrestricted simple-group catalogue is made.
