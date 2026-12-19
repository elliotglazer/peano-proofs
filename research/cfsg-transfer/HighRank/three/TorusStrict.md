# A torus in the escaping point stabilizer

Use [CentralStrict](CentralStrict.md) with the strong elementary quotient hypotheses through the definition of $Z$. Thus $U$ is a Sylow 2-subgroup of $K=O_{3'}(H)$, $A=\Omega_1 Z(U)$, $T=UT_1$ is a Sylow 2-subgroup of $H$, $Z=\Omega_1 Z(T)$ and $\pi:T\to\Sigma$ is the elementary quotient map with kernel $U$. The Sylow 3-subgroup $P$ of rank three normalizes $U$, with $UPT_1/U=P\rtimes\Sigma$.

**Theorem.** Suppose $C_A(P)\ne0$ and $[A,P]\ne1$. Let $U\le U_*\le T$ with
$$
       \Omega_1 Z(U_*)=A,\qquad r_3(N_H(U_*))\ge2,\qquad \dim A\ge2 .
$$
Then some elementary abelian subgroup of $T$ has nontrivial image $B$ in $T/U_*$ and
$$
                             d_A(B)\le r_2(B).                        \tag{1}
$$
In particular the extra odd part of $K$ does not permit strict displacement in this situation. This theorem allows all classes of $U$.

## 1. A single prime for the torus

If $n\ge3$ is odd there is a prime $\ell$ with $\operatorname{ord}_\ell(2)=n$. We give the estimate at base two since the simple lower bound using $(b-1)^{\varphi(n)}$ at larger bases would not suffice.

For an odd prime $r$ dividing $\Phi_n(2)$ put $d=\operatorname{ord}_r(2)$, where $\Phi_n$ denotes the cyclotomic polynomial. By the product identity for $2^m-1$, $d\mid n$. The binomial formula, first for powers prime to $r$ and then for successive $r$th powers, gives
$$
             \nu_r(2^{da}-1)=\nu_r(2^d-1)+\nu_r(a).
$$
Comparing the contributions at the divisors of $da$ which are multiples of $d$, by induction on $a$, shows that if $n>d$ then $n=d r^j$ with $j\ge1$, and $r$ occurs in $\Phi_n(2)$ exactly once. Such $r$ must be the largest prime divisor $p$ of $n$, since $d\mid r-1$.

On the other hand the elementary product formula with Möbius exponents gives
$$
       \Phi_n(2)=2^{\varphi(n)}\prod_{d\mid n}(1-2^{-d})^{\mu(n/d)}
             \ \ge\ 2^{\varphi(n)}\,\frac12
                      \bigg(1-\sum_{d=3}^{n}2^{-d}\bigg)
             \ \ge\ 3\cdot2^{\varphi(n)-3}.
$$
Here we omit the reciprocal factors and include all other factors from $d=3$ onwards in the lower bound since $n$ is odd. As $\varphi(n)\ge p-1$ this exceeds $p$ for $p\ge5$. For $p=3$ use $\Phi_3(2)=7$ and $\varphi(3^a)\ge6$ for $a\ge2$. Thus there is a prime of the stated order, necessarily at least seven.

## 2. A coprime actor on a group of small elementary rank

Let $P\rtimes\Sigma$ act on an $\ell$-group $L$ of elementary rank at most two, $\ell\ge5$. Then the image of $P$ on $L$ is cyclic.

First $P'$ centralizes $L$. Otherwise take a least-order $P$-invariant subgroup $D\le L$ moved by $P'$. We have $[D,P']=D$ by coprime action and minimality. Also $P'$ centralizes $\Phi(D)$ pointwise. Compare the conjugations of elements of $D$ and their $P'$-translates on this characteristic subgroup. This gives $[D,P']\le C_D(\Phi(D))$, hence $\Phi(D)\le Z(D)$. All commutators have exponent dividing $\ell$. Powering to $\ell$ is then a homomorphism into $\Phi(D)$ by the class-two identity at odd $\ell$, and it kills $[D,P']=D$. Thus $D$ has exponent $\ell$.

If $D$ is abelian it has dimension at most two. Otherwise its centre has dimension one by the elementary rank bound and adjoining a noncentral member. The alternating scalar commutator form on $D/Z(D)$ is nondegenerate. Its dimension is two since in dimension at least four two independent perpendicular vectors would give an elementary triple with the centre. Thus in either case $D/\Phi(D)$ has dimension at most two. Any 3-subgroup of $\operatorname{GL}_2(\ell)$ is abelian. Indeed the order formula puts a Sylow 3-subgroup in the split diagonal torus if $\ell\equiv1\bmod3$ or in the multiplicative group of the quadratic extension if $\ell\equiv-1\bmod3$. The Frattini action test gives that $P'$ centralizes $D$, a contradiction.

The dimension of $L/\Phi(L)$ is at most three by the odd sectional rank bound of [B6, Lemma 2](../../B6/B6.md). By [ThreeSigns](ThreeSigns.md) and [Elementary, §4](Elementary.md), one element of $\Sigma$ inverts $P/\Phi(P)$. At rank two the only two distinct top signs are independent, and at rank three all signs are simultaneously negative at the element described there. The action on any abelian image of $P$ normalized by $\Sigma$ is then inversion too, by coprime lifting or the Frattini test. Consequently the occurring individual nonzero weights of the abelian image of $P$ on $L/\Phi(L)$ occur in opposite pairs after scalar extension. There is room for at most one such pair. It is faithful on the image if nontrivial, and the action on the Frattini quotient detects the entire coprime image. This proves cyclicity.

## 3. The common intersection of central modules

Assume that (1) fails, so we have strict displacement on every nonzero realized image. Choose $1\ne z\in Z\cap C_A(P)$ by the fixed-space argument for the action of $\Sigma$ on $C_A(P)$. Then $C_G(z)\le H$ by local containment, in particular $C_G(Z)\le H$.

Apply [CentralStrict, §§1–3](CentralStrict.md) with $U_*$ in the role of $U$ for the comparisons. Here are the exact changes to the relative version in §5 there. The normalizer of $J(U_*)$ lies in $H$ by our normalizer rank premise. There is no need to make $z$ central in $H$. The centralizer condition still gives (2) of CentralStrict with
$$
       X/R=\operatorname{SL}_2(q),\quad q=2^n,\quad n\text{ odd},
         \quad M=X\cap H=N_X(T),\quad R=O_2(X).
$$
Since $U_*$ is the full preimage in $T$ of its image in the abelian quotient $\Sigma$ and $M\le H$, $M$ normalizes $U_*$ even for $q>2$. Thus the label transport is unambiguous. The maps to $T/U_*$ come from the quotient of $\Sigma$, the crossing comparison gives $E=\langle Z^X\rangle\le U_*$, and $A$ and all its translates lie in $R$ by centralizing $E$ at their own labels. The displacement comparisons (3)–(5) there apply exactly as stated. In particular $q=2$ is excluded by the codimension-one argument on $A$ with $\dim A\ge2$.

For $q\ge8$ set $C=C_E(X)$, and label the subgroups $A_i,Z_i$ at the $q+1$ points. Put
$$
                           Y=\bigcap_i A_i .
$$
For $j\ne i$ and the transported largest elementary subgroup $L_j\le U_{*j}$ crossing $R$ from CentralStrict,
$$
                        Y=A_i\cap C_G(L_j).                          \tag{2}
$$
Indeed a member of the right side lies in every $A_k$ with $k\ne j$ by transitivity of $L_j$ on these labels. Choose a third label $k$. As it belongs to $A_k$, it also centralizes $L_k$, so belongs to $A_j$ by the same transitivity. Conversely $A_j$ centralizes $L_j$. No nonzero member of $Y$ is fixed by an elementary plane of $P_i$. Otherwise its centralizer, containing $L_j$, would be in $H_i$, impossible since $L_j$ moves point $i$.

By (5) of CentralStrict and (2),
$$
           A_i=Z_i+Y,\qquad Z_i\cap Y=C,\qquad
                    A_i/Y\simeq Z_i/C.                              \tag{3}
$$
In particular $Y$ is normalized by $X$, and at the original point (3) is an $M$-equivariant identification. Here $Z/C$ is the translation-fixed line of the natural module $E/C$. Thus $A/Y$ has binary dimension $n$ and $M/T$ acts on it by the multiplicative group of the field of order $q$.

## 4. Transporting the actor at three

Let
$$
                D=N_K(U)/U,\qquad N=N_H(U)/U=D\rtimes(P\rtimes\Sigma)
$$
using the images of our lifts. This decomposition follows from $UPT_1/U$ and the surjection $N_H(U)\to H/K$ with kernel $N_K(U)$. The group $D$ is odd and prime to three. Since $M$ normalizes $U=T\cap K$, and $M/T$ has order prime to six, we have
$$
          M=T(M\cap K),\qquad (M\cap K)/U\cong M/T,\qquad
                          (M\cap K)/U\le C_D(\Sigma).
$$
For the first equality the image in $H/K$ is a 2-group since $M$ is prime to three, and contains the full image of $T$. For the last inclusion the two normal subgroups $T,M\cap K$ of $M$ commute modulo their intersection $U$.

Choose $\ell$ as in §1 and $t\in(M\cap K)/U$ of order $\ell$. It acts irreducibly on $A/Y$ by (3) since a scalar of order $\ell$ has degree $n$ over the binary field. In $D$ take a $P\rtimes\Sigma$-invariant Sylow $\ell$-subgroup and also a $\Sigma$-invariant one $L$ containing $t$. These exist by [I, Theorem on invariant Sylow and Hall subgroups](../../OddOrder/02-solvable.tex), applied to the solvable coprime actors. They are conjugate by an element of $C_D(\Sigma)$ by that same theorem with actor $\Sigma$. Lift this element to $d\in N_K(U)$, so $d$ normalizes $T$ since it centralizes its image modulo $U$. Then $P^d$ acts on $L$ together with $\Sigma$, and $z^d\in Z$ is fixed by $P^d$.

The rank at $\ell$ in $L$ is at most two. Indeed the Sylow subgroups at $\ell$ in $N_K(U)$ and its quotient $D$ correspond isomorphically by the 2-group kernel, and $\ell\ne3$ has elementary rank at most two in $H$. By §2
$$
                    P_0=C_{P^d}(L)\triangleleft P^d,\qquad
                         r_3(P_0)\ge2 .
$$
The rank follows by mapping an elementary triple to the cyclic image. The centralizer here means the kernel of the action in $N$. Thus $P_0$ and $t$ commute on $A$. We obtain
$$
                      \langle (z^d)^{\langle t\rangle}\rangle
                           \le C_A(P_0)\cap Z .
$$
The nonzero vector $z^d$ is outside $Y$ by (2), which excludes a plane of **any** Sylow 3-subgroup of $H$ by the same local containment. Therefore its $t$-orbit spans $A/Y$. But $C_A(P_0)$ meets $Y$ trivially, again by (2). Consequently
$$
                       A=C_A(P_0)\oplus Y,\qquad C_A(P_0)\le Z .
$$
Now $P_0$ is normal in $P^d$, so $P^d$ preserves $C_A(P_0)$. The action of $T$ is trivial there, hence so is the action of $P^d$ by $[P^d,T_1^d]=P^d$. This shows that every vector of $A$ fixed by a plane of $P^d$ belongs to $C_A(P_0)$. Indeed its projection to $C_A(P_0)$ is fixed by all of $P^d$, so subtracting it would leave a plane-fixed vector in $Y$.

Finally take any elementary triple of $P^d$. The vectors fixed by its planes span $A$, by coprime generation or the individual binary opposite pairs of weights. Thus all of $A$ is fixed by $P^d$. But $P^d$ is conjugate to $P$ by an element preserving $A$, so $P$ is trivial on $A$ also, a contradiction.

### Checks

* The entire torus is not asserted to normalize the chosen $P$ or a common Sylow subgroup at another prime. We use one primitive prime and conjugate the lifted actor $P$ inside $N_H(U)$ while keeping $T$ unchanged.
* A normal kernel of rank at least two, as opposed to a different plane for every vector, is needed to conclude that $C_A(P_0)$ is $P^d$-invariant. The cyclicity proof in §2 supplies normality.
* The primitive-prime comparison uses finite products, binary powers up to $2^n$ and valuations of those powers minus one. The group-theoretic uses of a quotient preserve rank by the indicated coprime kernels, except for the explicit odd sectional rank bound.

## 5. Application to all class-two kernels

**Corollary.** In the strong elementary quotient case $U$ has class at least three, whether or not $K=U$.

Class one contradicts [Frattini](Frattini.md). In class two, [ClassTwo](ClassTwo.md) and its §7 give
$$
               [A,P]\ne1,\qquad C_A(P)\ne0,
$$
so $\dim A\ge3$. By [PlaneKernel](PlaneKernel.md) the group $N_0=C_P(A)$ has rank at most one. Write
$$
       \bar P=P/N_0,\qquad I=C_\Sigma(\bar P),\qquad
           I_0=C_\Sigma(A)\le I,\qquad U_*=C_T(A).
$$
Then $r_2(I)\le1$. Indeed the order-three layer of an $I$-invariant self-centralizing normal abelian subgroup of $P$ contains $r_2(I)$ independent sign axes with nontrivial signs, by faithfulness there. Their span lies in $[P,I]\le N_0$. We have $U_*/U=I_0$, and $\Omega_1 Z(U_*)=A$ since $C_G(U)\le U$. If $I_0=1$, $P$ normalizes $U_*$. Otherwise $[P,I_0]\le N_0$ is cyclic and inverted by $I_0$ by coprime action, and $P=[P,I_0]\rtimes C_P(I_0)$. The fixed subgroup has rank at least two by projecting a triple, and normalizes $U_*$ since it normalizes $U$ and centralizes a lift in $T_1$. This verifies the normalizer condition.

Apply the theorem to obtain a nonzero realized image in $T/U_*$. In the elementary subgroup of $T$ realizing it, take a complement to the kernel of projection to $T/U_*$. Its image $B$ in $\Sigma$ then satisfies
$$
          B\cap I_0=1,\qquad B\ne1,\qquad d_A(B)\le r_2(B).
$$
Let $J=B\cap I$, $h=r_2(J)\le1$ and $f=r_2(B/J)$. If $f>0$, [KernelLine, §6](KernelLine.md) gives $d_A(B)\ge d_A(J)+f+1$. But $d_A(J)\ge h$ since $J$ has rank at most one and its action is faithful. This is impossible. If $f=0$ then $B$ has rank one with a faithful action of displacement at most one, excluded by KernelLine, §5 since $B$ is realized.

The input order for the corollary is [Frattini](Frattini.md), [CentralStrict](CentralStrict.md), [CentralActive](CentralActive.md), [ClassTwo](ClassTwo.md), [KernelLine](KernelLine.md), [PlaneKernel](PlaneKernel.md), then §§1–4 here. The six-dimensional test is no longer needed. In particular the corollary does not assume a normal Sylow 2-subgroup of $K$ or a central involution of $H$. It is still conditional on the strong elementary quotient setting and all local containment and section inputs used in Primitive.
