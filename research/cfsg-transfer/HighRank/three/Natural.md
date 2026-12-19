# A natural action forced by the fixed centre

We keep the hypotheses of [IndexTwo](IndexTwo.md) and the notation in [Hyperplane, §4](Hyperplane.md). In particular $P$ is abelian of 3-rank three, $T=U\langle t\rangle$ with $t$ inverting $P$, and
$$
       A=\Omega_1 Z(U)=\Omega_1 Z(T),\qquad
       Q=O_2(H),\quad K=O_{3'}(H),\quad C_P(A)=P.
$$
Write $Y=UP\langle t\rangle$, a subgroup of $H$. For any minimal escaping $X$ over $T$ inside an escaping 2-local, put
$$
             R=O_2(X),\qquad M=X\cap H,\qquad E=\langle A^X\rangle .
$$
By Hyperplane the elementary abelian group $E$ lies in $U\cap Z(R)$. The action of $T/R$ on $E$ is faithful. We continue to assume that any 2-local whose intersection with $H$ has 3-rank at least two lies in $H$. In particular $N_G(A)\le H$.

**Theorem.** The quotient $X/R$ is $\operatorname{SL}_2(q)$ for $q=2^n$ with $n$ odd, allowing $q=2$. The action on $E$ is natural, $A$ is the translation-fixed line and $E\le Q$. We have $T=RU$, $R\not\le U$ and $M/R$ is the point stabilizer. Every member of $E\setminus A$ has centralizer of order prime to three in $H$.

## 1. The case of no offender

Suppose that every nontrivial elementary abelian subgroup $F$ of $T/R$ has $d_E(F)>r_2(F)$. We will show this is impossible.

Every largest elementary abelian subgroup of $T$ lies in $R$, by the comparison with $(B\cap R)E$ for such a subgroup $B$. Thus $J_T=J_R$ is normal in $X$. Not all these largest subgroups can be contained in $U$, since otherwise $J_T=J_U$ also, and $X\le N_G(J_U)\le H$. Fix one $B$ not contained in $U$ and put $B_0=B\cap U$. In particular $B$ centralizes $E$ and contains it by maximality.

For any $p\in P$, $E$ and $E^p$ normalize one another by normality in $U$. The element $tp$ interchanges them, since $t$ normalizes $E$ and inverts $P$. Hence
$$
            d_E(E^p)=d_{E^p}(E)
                     =\log_2|E^p:C_{E^p}(E)|.
$$
This contradicts the strict inequality above unless they commute. It follows that
$$
                            W=\langle E^P\rangle
$$
is elementary abelian. It is normal in $Y$, and every $E^p$ is invariant under $U$.

Set $D=B_0/C_{B_0}(W)$, of rank $k$. For each nontrivial $F\le D$,
$$
                       d_W(F)\ge r_2(F)+1 .                         \tag{1}
$$
Indeed on each $E^p$ the image of $F$ is represented by an elementary abelian subgroup of $(T/R)^p$ since $U\le T^p$. Choose a $p$ with nontrivial image and put $F_0=C_F(E^p)$. As $E^p\le C_W(F_0)$, we get
$$
       d_W(F)\ \ge\ d_W(F_0)+d_{E^p}(F)
                       \ \ge\ d_W(F_0)+\log_2|F:F_0|+1.
$$
Induction proves (1). If $F_0\ne1$ the bound has an extra unit.

The action of $P$ on $W$ has kernel of rank at most one. Otherwise that kernel normalizes $E$ and so does $X$, giving $X\le N_G(E)\le H$ by the local containment hypothesis. In particular
$$
                          r_3(N_P(E))\le1.
$$
In fact the same proof works directly with the normalizer as written. On $W$, an element $b\in B\setminus U$ has displacement rank at least two. To see this, take a composition series for $Y$ on $W$. The normal 2-group $U$ acts trivially on each simple factor by the fixed-vector argument. The kernel on their direct sum is a 2-group in the faithful image on $W$, by triangularity. Therefore $\Omega_1 P$ still acts with rank at least two there. Inversion by $b$ on those factors exchanges at least two distinct inverse pairs of weights, each costing one. Fixed-space codimension on $W$ is at least the sum on the factors.

On the other hand, $C_B(W)W$ is elementary abelian and $B\cap W\le C_W(B)$. Thus
$$
              d_W(D)\le d_W(B)\le \log_2|B:C_B(W)|\le k+1.
$$
The preceding lower bound excludes $k=0$. By (1) there is equality throughout and $C_W(B_0)=C_W(B)$. Write $Z=C_W(B)$. For every $p\in P$ with $E^p\ne E$ the action of $D$ on $E^p$ is nontrivial. Otherwise $E^p\le Z$ and conjugation by $b$ carries it to $E^{p^{-1}}$, giving $E^p=E$ by odd order. So for all such $p$ the equality in (1) forces $C_D(E^p)=1$ and $d_{E^p}(D)=k+1$. Equivalently,
$$
                   W=E^p+Z\qquad (p\in P\setminus N_P(E)).          \tag{2}
$$

## 2. The dual argument

In the binary dual $W^*$ choose a minimal $Y$-submodule $S$ moved by $\Omega_1 P$. If $S_0$ is a maximal proper submodule of $S$, then $\Omega_1 P$ is trivial on $S_0$ and nontrivial on $S/S_0$, by odd order. This simple factor has trivial $U$-action. Upon extending to $\mathbf F_4$ and taking weights of $\Omega_1P$, the only weights that occur are one pair of nontrivial inverse weights. Indeed the sum for each inverse pair is defined over the binary field, is preserved by $P$ by commutation and by $t$ by inversion, and the same holds for the fixed space. Simplicity therefore gives the assertion.

The plane in $\Omega_1P$ killing that pair centralizes all of $S$, since it acts trivially on subspace and quotient. Choose $p$ in the plane outside $N_P(E)$. The element $b$ exchanges the two weights on the quotient, so $[S,b]\ne0$. Every member of this last subspace annihilates $Z$, hence also $E\le Z$. But $p$ fixes it, so it annihilates $E^p$ as well. This contradicts (2) and proves that there is an offender on $E$.

## 3. The natural module

By [Primitive](Primitive.md) we have either a cyclic 3-group extended by inversion or $\operatorname{SL}_2(q)\rtimes\Gamma$, with $q>2$ even in the latter case. In that case $M/R$ is the extended point stabilizer by uniqueness of the maximal subgroup over $T$ and double transitivity. Its intersection with the opposite point stabilizer contains the torus of order $q-1$. Since $H$ is strongly 3-embedded, $3\nmid q-1$. Thus $n$ is odd and $\Gamma=1$. In both cases $M$ has order prime to three. In the cyclic case $M/R$ is the normal subgroup of index three in the rotation subgroup extended by the reflection if the rotations have order bigger than three. Such a nontrivial rotation kernel would lie in $M\cap M^x$ for $x\in X\setminus M$, contrary to strong embedding. Thus in that case $X/R=S_3=\operatorname{SL}_2(2)$ and $M=T$.

In the case $q>2$ we have $C_E(X)=1$ since $C_X(a)\le H$ for every $a\in A^\#$ and $3\mid |X|$. The translation-offender conclusion of Primitive gives the natural module. For $q=2$ the subgroup of order three in $X/R$ has zero fixed space in $E$, since otherwise that $T$-invariant space would meet $A$ and again a three would lie in $M$. The reflection has rank one on $E$ by the offender condition, and exchanges the two inverse weights. Therefore $E$ is the natural binary plane. Thus in all cases $A=C_E(T)$ is a line of order $q$ and $C_T(E)=R$.

If $R\le U$, for $q=2$ this gives $R=U$ and $X\le N_G(U)\le H$, impossible. For $q>2$ the torus lifts in $M$ normalize $T,U$ and permute the nonzero translations transitively, incompatible with a subgroup $U/R$ of index two in $T/R$. Thus $R\not\le U$ and $T=RU$.

As $A\le Q$, torus transitivity on $E/A$ shows either $E\le Q$ or $E\cap Q=A$. This dichotomy also holds for $q=2$. In the second case $EQ/Q$ has rank $n$ and acts on $Q/\Phi(Q)$ with fixed-space codimension at most $n$ since $Q\cap R$ is fixed and $|Q:Q\cap R|\le q$. The action of $K/Q$ is faithful and satisfies [Binary](Binary.md) by [OneLine, §3](OneLine.md). Thus this second case is impossible.

Every $v\in E\setminus A$ is conjugate to a member of $A^\#$ by some $x\in X\setminus M$. Indeed the determinant-one group is transitive on nonzero vectors and $M$ preserves $A$. Thus $C_G(v)\le H^x$ and $C_H(v)$ has order prime to three. This proves the theorem.

## 4. Boundaries

The dual argument requires a strict displacement inequality on every nontrivial elementary image, including those obtained on $E^p$ by restrictions from $U$. It uses a composition factor of a *minimal* moved submodule of the dual. An arbitrary weight of a quotient of the dual would give fixed vectors only modulo a subspace, insufficient for (2).

The point-stabilizer intersection at $q=4$ already contains a three, so no deleted-module qualification is needed in §3. In particular the passage to odd $n$ comes before the module identification. All the scalar extensions in the dual argument have degree two. The hyperplanes, module minimization, group choices and quotient actions are bounded by finite subgroup and binary subspace tables.
