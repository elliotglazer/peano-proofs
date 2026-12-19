# The strict case forces a central subgroup to cross the Sylow kernel

Use all the hypotheses and notation of [Interlock](Interlock.md). Thus $H/K=P\rtimes\Sigma$, $\Sigma$ elementary of rank $s=2$ or $3$, and $P$ fixes $A=\Omega_1 Z(U)$ and $\Phi(U)$ pointwise for the chosen lifts. For every escaping subgroup $X$ over $T$ in [Primitive, §4](Primitive.md) we have $R=O_2(X)$, $M=X\cap H$ and $E=\langle Z^X\rangle\le\Omega_1 Z(R)$ with $Z=\Omega_1 Z(T)$.

**Theorem.** For every such $X$ we have $E\not\le U$.

We will only use the conclusion of Interlock that on $E$,
$$
                  d_E(B)\ge5j/4\qquad
         (B\le T/R\text{ elementary of rank }j).                    \tag{1}
$$
As in Interlock we have $C_T(E)=R$ by the core calculation and $C_G(E)$ is a $3'$-group by the two different local centralizer containments.

## 1. A strict upper bound from two labels

Suppose $E\le U$. For $p\in P$, the groups $E,E^p$ normalize each other since each is normal in $U$. By (1),
$$
                  d_E(E^p)\ge5d_{E^p}(E)/4 ,
$$
since $E^p\cap R=C_{E^p}(E)$. The reverse inequality with the same factor follows by conjugation. Thus
$$
                     W=\langle E^P\rangle
$$
is elementary abelian and normal in $U P T_1$. We have
$$
        W\le D=C_U(W)\le R_0=R\cap U,\qquad
                  k=\log_2 |R_0:D|,\qquad h=\log_2 |R:R_0|.
$$
Here $h\le s$ is the rank of the image $\Sigma_0$ of $R$ in $\Sigma$.

Use the labels given by the cosets of $M$ in $X$, transporting the maps $R\to\Sigma$ as in Interlock. This does not require a natural action. The map at the original label is reduction modulo $KP$ and $M$ fixes it since $\Sigma$ is abelian. The kernels at the labels are $R_i=R\cap U_i$, with $R_0$ at the original label. Distinct labels correspond to distinct copies of $H$ since $N_G(H)=H$. For any other label $i$ put $B=R_0\cap R_i$. This group is elementary by Interlock, (2). Put
$$
              e=\log_2|W:W\cap B|,\qquad l=\log_2|B:C_B(W)|.
$$
Then
$$
                  \frac{5l}4\le d_W(B)\le e .
$$
For the lower bound, an acting subgroup of $B$ moving $E^p$ acts through the transported $T^p/R^p$ there, since $B\le U\le T^p$. Passing to its kernel on $E^p$ increases the fixed space on $W$ by at least $5/4$ times the drop in rank by (1). Continue to the kernel on $W$. For the upper bound use $W\cap B\le C_W(B)$ by elementarity of $B$. As $|R_0:B|\le2^h$ and $W\le D$, we obtain
$$
                 k\le h-e+l\le h-e/5 .                              \tag{2}
$$
Indeed the index of $BW$ in $R_0$ is at most $2^{h-e}$ and its image on $W$ has rank $l$.

## 2. A lower bound using the 3-group

Let $F=[U,P]$ and $C=C_U(P)$. The proof of Interlock, §1 for a triple works for the entire $P$ through (3) there, giving $U=FC$, $[F,C]=1$, $\Phi(F)=Z(F)\le A$. On
$$
                            V=F/C_F(W)
$$
we therefore have a binary action of $P\rtimes\Sigma$, since $U$ acts trivially on this quotient. The action of $P$ is faithful. Indeed if $p\in P$ acts trivially on $V$, then $p$ centralizes every member of $U$ modulo $C_U(W)$ since it fixes $C$. As $[W,U]\le\Phi(U)$ is fixed pointwise by $P$, the commutator identities give
$$
                    [w^p,u]=[w,u^{p^{-1}}]^p=[w,u]
                           \quad(w\in W,\ u\in U).
$$
For the last equality write $u^{p^{-1}}=d u$ with $d\in C_U(W)$. Thus $[W,p]$ lies in $W\cap Z(U)\le A$ and is fixed by $p$. Oddness shows that $p$ fixes $W$. The $3'$-centralizer of $E$ proves the assertion.

We use an elementary rank inequality. If an elementary 2-group $S$ acts faithfully on an odd 3-group $P$ and a binary module $V$ of $P\rtimes S$ is faithful on $P$, then
$$
                              \dim[V,S]\ge r_2(S).                    \tag{3}
$$
Choose an $S$-invariant normal abelian subgroup $L$ of $P$ which is self-centralizing, as in [Elementary, §1](Elementary.md). The action of $S$ on $L$ is faithful there. Extend scalars to split $L$ and take the occurring weights of $L$. Their pointwise stabilizer in $S$ is trivial by faithfulness of $V$ on $L$. On an orbit of length $2^a$, passage to coinvariants loses at least $2^a-1$ dimensions since the whole orbit is represented by a single weight space. Since $S$ is abelian its image on this orbit has rank $a$. The sum of these ranks is at least $r_2(S)$, proving (3).

Apply (3) with $S=\Sigma_0$. Since $[F,R]\le F\cap R$ by normality of both groups in $T$, the space $[V,\Sigma_0]$ is contained in the image of $F\cap R$ there. Hence
$$
                     h\le\dim[V,\Sigma_0]\le k .
$$
We have equality in (2), at **every** other label. Thus $e=l=0$ and $B\le D$ with equal index, so
$$
              R_0\cap R_i=D,\quad |R_0:D|=2^h,\quad
                              R_0=(F\cap R)D .                      \tag{4}
$$
We also have $\dim V\ge6$ by restricting its faithful action to a triple in $P$, whose three independent opposite weight pairs are required.

## 3. The common intersection

Put $J=\bigcap_i R_i$. By (4) this is $D$, so $X$ normalizes $D$. But $D=C_U(W)$ contains $W\ne1$ and is normalized by $P$ since $U,W$ are. Therefore $N_G(D)\le H$ by local containment, impossible since $X$ escapes. This argument also applies when $h=0$.
