# Allowing a moving centre over an elementary complement

Keep the hypotheses of [Lifts](Lifts.md) with $\Sigma$ elementary of rank two or three. Use $K,U,P,T_1,T$ as in [Bridge](Bridge.md). We assume only
$$
                          [P,\Phi(U)]=1 .                           \tag{1}
$$
The action on $A=\Omega_1 Z(U)$ may be nontrivial. Let $\pi:T\longrightarrow\Sigma$ denote projection through the 3-kernel quotient of $H$, with kernel $U$. As in Lifts, $[P,\Sigma]=P$ for the lifted action and $\Sigma$ acts faithfully on $P$. The local containment and strong embedding assumptions of [Cyclic](Cyclic.md) are retained.

## 1. The group with a quadratic map

Put
$$
      F=[U,P],\qquad C=C_U(P),\qquad V=F/Z(F).
$$
We have $U=FC$, $F=[F,P]$ by coprime action. The first comparison in [Interlock, §1](Interlock.md) uses only (1). Explicitly, $F$ centralizes $\Phi(U)$ by comparing the conjugations of members of $U$ and their $P$-translates there. Thus for fixed $c\in C$ the map $f\mapsto[f,c]$ on $F$ is a homomorphism into $\Phi(U)$ constant on $P$-orbits. This gives $[F,C]=1$.

We have $F'\le\Phi(U)\cap Z(F)$ and $F/F'$ has no nonzero fixed points of $P$ by abelian coprime decomposition. Hence all squares of $F$ lie in $F'$. The class-two commutator identity makes $F'=\Phi(F)$ elementary abelian. Moreover $Z(F)\le A$. Indeed its fixed part lies in $F'$ and its commutator part with $P$ has exponent at most two since all squares in $Z(F)$ are fixed. The square map on $V$ is therefore defined, with values in $F'$ and polar form the commutator $\beta$ with zero radical. Both maps are $P$-invariant. We allow $V=0$ in this discussion. The same assertions through this point hold if $P$ in the definitions of $F,C,V$ is replaced by any subgroup of $P$.

There are binary $P\rtimes\Sigma$-actions on $V$ and $A$. Indeed $T_1$ normalizes $P$, $T=UT_1$ normalizes $F$, and $U$ acts trivially on the two spaces. The common kernel in $P$ is trivial since a member trivial on both acts trivially on $F$ by coprime action and fixes $C$, whereas $C_G(U)\le U$. For any $x\notin H$,
$$
          \Phi(U)\cap\Phi(U^x)=1,\qquad U\cap U^x
                              \text{ is elementary abelian}.         \tag{2}
$$
This is (2) of Interlock, which used just (1). In particular the centralizer of each nonidentity member of $\Phi(U)$ lies in $H$ by local containment.

## 2. The normalizer of the full Sylow subgroup

**Proposition.** We have $N_G(T)\le H$. Thus $T$ is Sylow at two in $G$ and [Primitive, §4](Primitive.md) applies.

Suppose $x\in N_G(T)\setminus H$. Let
$$
     U_1=U^x,\quad J=U\cap U_1,\quad S=\pi(U_1),
     \quad h=\log_2|U:J|=r_2(S).
$$
Here $h>0$ since $N_G(U)\le H$ by local containment. Put $\bar P=P/C_P(V)$, $I=C_S(\bar P)$, $f=r_2(S/I)$, $g=h-f$. By [Code, §§3–4](Code.md),
$$
         \log_2|A:A\cap J|\ge g,\qquad
                      \log_2 |U:AJ|\le f .                         \tag{3}
$$
The subgroup $AJ$ is elementary abelian by (2), so $f=0$ would contradict [Lifts, §3](Lifts.md). The image in $V$ of $F\cap AJ$ is a totally singular subspace of codimension at most $f$ since $Z(F)\le A$.

A complement to $I$ in $S$ acts faithfully on $\bar P$. Take an invariant self-centralizing abelian normal subgroup of $\bar P$ as in [Elementary, §1](Elementary.md), and in its order-three layer choose $f$ sign lines with independent signs, spanning $B$. Some element $\tau$ of the complement inverts all of $B$. Here $B$ is taken in the quotient $\bar P$ and is faithful on $V$. The decomposition into nontrivial opposite weight pairs for $B$ and its fixed space is orthogonal by $B$-invariance of the form. Within any nonzero weight-pair summand choose a vector with nonzero square, possible by zero radical. Its $B$-orbit spans a plane whose three nonzero vectors have equal nonzero square. Three distinct weight pairs thus give three such mutually orthogonal planes. As in Interlock, §1, the maximum dimension of a totally singular subspace in their sum is two, allowing dependence among the three square values. This uses only distinctness of the pairs. A single plane has no nonzero singular vector.

Thus $f=1$ and $f=3$ are impossible by faithfulness on $B$, and at $f=2$ exactly two nontrivial pairs occur. In the last case $\tau$ has totally singular displacement on $V$, since it lifts to an element of $U_1$, and
$$
                    [F,U_1]\le F\cap J
$$
by normality in $T$. In either of the two pair summands $H_0$ choose $c\in B$ acting nontrivially. Then
$$
 D=[H_0,\tau]=C_{H_0}(\tau),\qquad H_0=D\oplus D^c
$$
since $\tau$ exchanges the two opposite weight spaces over $\mathbf F_4$. Indeed an element of $D^c$ fixed by $\tau$ would give $v^c=v^{c^{-1}}$ for $v\in D$, forcing $v=0$. Both summands are totally singular. On $D$ the form
$$
                             (v,w)\mapsto\beta(v,w^c)
$$
is alternating since $v+v^c=v^{c^2}$ and each of the three vectors is singular. It is nonzero by zero radical of $\beta$ on $H_0$.

Select one nonzero value from each of the two alternating forms. A binary functional on $F'$ can be chosen nonzero on both, whether equal or independent. For this functional the scalar polar form has rank at least four on each summand $H_0$, since the alternating cross pairing has rank at least two. Thus the scalar polar form has rank at least eight on $V$. A totally isotropic subspace has codimension at least four, by passage to the quotient by the radical. This contradicts (3) also at $f=2$ and proves the proposition.

## 3. The escaping module

Use $X,R,M$ from Primitive, §4, and set
$$
       Z=\Omega_1 Z(T),\qquad E=\langle Z^X\rangle .
$$
We have $Z\le A$ by $C_G(U)\le U$, and $1\ne Z\cap\Phi(U)$ since $\Phi(U)\ne1$ by Lifts and $T$ normalizes it. Thus $C_G(Z)\le H$ without any assertion for individual elements of $Z$ outside $\Phi(U)$. Since $C_X(R)\le R$, we obtain $E\le\Omega_1 Z(R)$ and the kernel of $X$ on $E$ lies in the core of $M$ in $X$. In particular
$$
                       C_T(E)=R,\qquad 3\nmid |C_G(E)| .            \tag{4}
$$
For the latter use $C_G(E)\le H\cap H^x$ for any $x\in X\setminus M$, and strong embedding.

Subsequent use of [Gap](Gap.md) requires care. Its original pointwise centralizer premise is stronger than (4). The comparisons below will explicitly state the displacement premise where it is needed.
