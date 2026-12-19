# A single natural block determines the Sylow group

Keep the hypotheses of [Blocks.md](Blocks.md) and assume the one remaining block $L$ is natural for $F=\mathbb F_q$, $q=2^n>2$. We use $J=LS$, $P=O_2(J)$, $Q=O_2(L)$, $U=[Q,L]$, $Z=C_U(L)$ and $L/Q\cong\mathrm{SL}_2(F)$. Fix $x\in N_T(S)-S$ with $x^2\in S$ and put $V=U^x$.

**Theorem.** With $R=UV$ and $B=U\cap V$ we have
$$
  P=Q=U,\qquad R=S\cap L,\qquad [T:S]=2,\qquad
  Z(R)=R'=B,\qquad Z(L)=Z .
$$
The groups $U,V$ are exactly the elementary abelian subgroups of largest order in $T$, and $R$ is characteristic in $T$. The quotient $S/R$ is cyclic, acting by field automorphisms up to scalar on $U/B$. The quotient $T/R$ is abelian. There are two shapes.

* If $Z=1$, then $|R|=q^3$, and in suitable additive coordinates $U/B=F$, $V/B=F$, $B=F$ the commutator is $(b,t)\mapsto bt$.
* If $Z\ne1$, then $|Z|=q$, $|R|=q^4$, $B=F\oplus F$ and the commutator is $(b,t)\mapsto(bt,b\sqrt t)$. The two coordinate axes in $B$ are $Z^x,Z$ respectively. The quotient $T/R$ is cyclic of order $2n_2$, with $n_2$ the largest power of two dividing $n$.

Here $U,V$ are elementary abelian in both descriptions, so these data give the group law on $R$ by choosing additive sections and commuting the middle pair of factors in a product.

This treats part of [the source linear configuration, in particular 2.4.8](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Lin2/Statements.lean). We prove the stated conclusions directly from the local block and the assumptions in [Unique.md](Unique.md), §1.

## 1. The possible central extensions of the module

By (17) and (18) of Blocks.md, $P=C_J(U)=C_J(U/Z)$ and $VP/P$ is the full translation group on $U/Z$. Moreover $C_U(V)$ is exactly the preimage of the fixed line. Write $r_t$ for the action $(a,b)\mapsto (a+tb,b)$ of a translation. We use left actions for matrices and modules, taking inverse elements if necessary. On an abelian group of exponent two the displacements for the involutory translations are independent of that convention.

Choose additive lifts $e(a),f(b)$ of the two coordinates so that the diagonal torus $h_\lambda=\operatorname{diag}(\lambda,\lambda^{-1})$ acts on them by the indicated scalars and the Weyl involution exchanges them. Indeed average a section of the first coordinate over the odd torus and transport it by the Weyl involution for the second. All these are actions of $L/Q$, since $Q$ centralizes $U$. The group $r_t$ fixes $e(F)\oplus Z$ pointwise. Write
$$
      r_t f(b)= f(b)+e(tb)+z(t,b),\qquad z(t,b)\in Z .
$$
The error is biadditive by the translation law and the fixed-space assertion. Conjugation by the torus gives $z(\lambda^2 t,\lambda^{-1}b)=z(t,b)$. Thus with $\phi(a)=z(1,a)$ we obtain
$$
                     z(t,b)=\phi(b\sqrt t).
$$
The additive map $\phi:F\to Z$ is onto. Indeed all displacements of the translations and their Weyl conjugates lie in $e(F)+f(F)+\phi(F)$, which is stable under both groups. Together they generate $\mathrm{SL}_2(F)$ by elementary row operations. Now $[U,L]=U$ by Blocks.md.

The set of nonzero commutators $[u,v]$, $u\in U,v\in V$, is precisely
$$
                \{e(w)+\phi(a): w,a\in F^\times\}.           \tag{21}
$$
Indeed $w=tb$ and $a=b\sqrt t$ range independently over the nonzero elements since $\sqrt t=w/a$. Varying $w$ alone shows that their span contains all $e(F)$, using $q>2$. Thus
$$
       [U,V]=e(F)\oplus Z=C_U(V)=U\cap V=C_V(U).
$$
Here the commutators lie in the intersection by normality in $S$, and the final equality follows by transport by $x$. This gives $R'=B=Z(R)$ because $U,V$ are abelian. An element $uv$ has square $[u,v]$ up to inversion. Its square is one precisely when $u\in B$ or $v\in B$. Consequently every elementary subgroup of $R$ lies in $U$ or in $V$.

If $1<|Z|<q$, the elements of $B$ missed by (21) are exactly $Z$, since every element of $Z$ has a nonzero preimage under $\phi$. Thus $x$ normalizes $Z$, impossible by (5) of Unique.md because $Z\triangleleft J$. If $|Z|=q$, identify $Z$ with $F$ via $\phi$. Now the missed set is the union of the two axes, whose maximal additive subgroups are precisely those axes. Again (5) forces $x$ to interchange them. This proves the two displayed commutator descriptions.

## 2. Counting inside the opposite centralizers

Put $K=P\cap P^x=C_S(R)$, $D=C_J(L)$ and $S_0=PV$. The group $D$ is a normal 2-subgroup of $J$ since $D\cap L=Z(L)\le Q$ and $J/L$ is a 2-group. For $p\in P$ we have $[p,L]\subseteq U\le \Omega_1 Z(P)$ by (17) and its proof. Thus $P^2,P'\le D$, by expanding squares and commutators after conjugating by any $\ell\in L$. Moreover
$$
                      D\cap D^x=1,
$$
since the intersection is normalized by $S,x$ and centralized by $L$, so a nontrivial intersection violates (5). As $K^x=K$, it follows that $K$ is elementary abelian.

The group $P^x$ centralizes $V$. Its image on $U/Z$ therefore centralizes all translations. As in Blocks.md, §2, such a semilinear map is linear, and the linear subgroup of $S/P$ consists exactly of the translations. Hence $P^x\le S_0$. Since $V\le P^x$, we get $P^x=VK$, and transporting by $x$ gives
$$
               P=UK,\qquad S_0=RK,\qquad K=Z(S_0).            \tag{22}
$$
In particular $P$ is elementary abelian, and $S/S_0$ is cyclic of order dividing $n_2$ by the field action. Also $S_0=P(S\cap L)$ as $S\cap L$ induces the full translation group. Thus $D$ centralizes $V$ and lies in $K$.

For $k\in K$ the map $\ell\mapsto k^{-1}\ell k\ell^{-1}$ takes values in $U$ and is an additive cocycle for the left $L$-action. It factors through $L/Q$ since $Q\le P$ is centralized by $P$. It vanishes on a Sylow 2-subgroup there since $k$ centralizes $S_0$. Such a cocycle is a coboundary. In fact the corresponding affine action on $U$ has orbit of zero of odd size, and its sum is fixed by every affine transformation in the action, since the number of summands is odd. Thus multiplying $k$ by an element of $U$ puts it in $D$. The multiplying element then belongs to $U\cap K=B$. We have proved
$$
                  K=BD,\qquad B\cap D=Z,\qquad |K|=q|D|.
                                                               \tag{23}
$$
Both $D,D^x$ lie in $K$ and have trivial intersection. Hence $|D|\le q$. If $|Z|=q$ we already have $D=Z$ and $P=U$.

In either case $Q=U$. Indeed $Q/U$ is central in $L/U$. Its Sylow overgroup $(S\cap L)/U$ is elementary abelian, by (22) since $[P,V]\le B$ and $P,V$ are elementary. Transfer from $L/U$ to this Sylow subgroup sends every central element in it to itself by odd index, as is immediate from the coset formula of Unique.md. Perfectness of $L$ forces $Q/U=1$. In particular $Z(L)=Z$.

## 3. Largest elementary subgroups and the index of $S$

Write $|D|=2^d$. By (22) and (23) every elementary subgroup of $S_0$ lies in $P$ or $P^x$. Indeed the square of $uvk$ for $u\in U,v\in V,k\in K$ is $[u,v]$, so each involution lies in their union. A subgroup in a union of two subgroups lies in one of them. Both $P$ and $P^x$ have order $2^{2n+d}$.

An element $s\in S-S_0$ acts on $P/D=U/Z$ by a semilinear map with nonidentity field action. The number of fixed vectors is at most $2^n$. To see this, take a maximal family of fixed vectors linearly independent over $F$. Every fixed vector has coefficients in the fixed field relative to that family, and the field has order at most $\sqrt q$. On $K/D=B/Z$ the same bound is $\sqrt q$. The identical estimates hold for $P^x$ after transport by $x$, since $S_0$ is normalized by $x$. Consequently an elementary subgroup of $S$ outside $S_0$ has order at most $2^{n+d+1}$, using cyclicity of $S/S_0$.

Consider $T_*=\langle S,x\rangle$. An elementary subgroup $A$ of $T_*$ outside $S$ has $A\cap S_0\le K$, because an element outside $S$ interchanges $P,P^x$ and centralizes $A$. If $A\cap S\le S_0$ then $|A|\le 2^{n+d+1}$. Otherwise its intersection with $K$ is fixed by a member of $S-S_0$, giving $|A|\le 4\sqrt q\,2^d$ by the fixed-field estimate. Both bounds are strictly less than $2^{2n+d}$ for $n\ge2$.

Thus $P,P^x$ are the only elementary subgroups of largest order in $T_*$. Its normalizer in $T$ permutes them, and the stabilizer of $P$ in $T$ is exactly $S$ by (5). Therefore $N_T(T_*)=T_*$ and the normalizer condition gives $T=T_*$. In particular $S_0$ is characteristic in $T$.

## 4. Removing $D$ when $Z=1$

In this case $B\cong F$. An element $x$ interchanging $U,V$ induces additive bijections $A:V/B\to U/B$, $A':U/B\to V/B$, and $C:B\to B$ with
$$
                         C(bt)=A(t) A'(b).
$$
Taking $b=1$ and $t=1$ shows $C(w)/C(1)$ is multiplicative and additive, hence is a field automorphism. Thus all three maps are given by the same field automorphism up to nonzero scalars.

Lift the diagonal torus to a cyclic group $\Theta\le L$ of order $q-1$, by taking a suitable 2-power of a lift of a generator. It normalizes $S_0=P(S\cap L)$, as $S\cap L$ is the preimage in $L$ of the translations. It normalizes $P$ and permutes the two largest elementary subgroups of $S_0$, so it also normalizes $P^x$. Put
$$
                Y=N_G(S_0)\cap N_G(P).
$$
Then $S,\Theta,\Theta^x\le Y$ and $S$ is Sylow in $Y$ by (5). The subgroups $B=S_0'$ and $K=Z(S_0)$ are characteristic in $S_0$. Hence $C_Y(B)$ has Sylow subgroup $C_S(B)=S_0$, by the faithful field action on $B$. Its action on $K$ has odd order since $S_0$ centralizes $K$.

On $B$ the group $\Theta$ realizes all field scalars, and so does $\Theta^x$ by the formula for $C$. Both act trivially on $K/B$, by (23) for $\Theta$ and by transport for $\Theta^x$. For each member of $\Theta^x$ choose a member of $\Theta$ with the same action on $B$. Their quotient belongs to $C_Y(B)$ and acts trivially on both $B$ and $K/B$. Such a map of $K$ has square one, so it is identity by the odd-order assertion. Thus the actions of $\Theta$ and $\Theta^x$ on $K$ have the same fixed subgroup. But these subgroups are $D$ and $D^x$ respectively by (23), as the scalars fix no nonzero vector of $B$. Since $D\cap D^x=1$, this gives $D=1$.

Consequently $K=B$, $P=U$ and $S_0=R=S\cap L$ in both cases. In the last equality, $P=Q\le L$ is used.

## 5. The field action outside $R$

Suppose $|Z|=q$. Use the coordinates from (21). The maps $A,A'$ as in §4 now satisfy
$$
       A(t) A'(b)=C(b\sqrt t),\qquad
       A(t)\sqrt{A'(b)}=C'(bt)
$$
for additive bijections $C,C'$ between the axes, since $x$ interchanges those axes. Taking $b=1$ and $t=1$ in the first equation gives a field automorphism $\sigma$ with
$$
            A(t)=a\,\sigma(\sqrt t),\qquad A'(b)=a'\,\sigma(b)
$$
for nonzero $a,a'$. Thus $x^2$ acts on $U/B$ by a scalar times the Frobenius power $2h-1$ if $\sigma$ is the $h$-th power of Frobenius. The integer $2h-1$ is odd, so the field component has order divisible by $n_2$. Since $x^2\in S$ and $S/R$ embeds in the field group, $x^2R$ generates $S/R$ and has order $n_2$. Thus $T/R$ is cyclic of order $2n_2$.

When $Z=1$, the field components of an element of $S$ on $U/B$, $B$ and $V/B$ are the same. The first two come from its semilinear action on $U$, and the third follows by applying it to $bt$. As $x$ interchanges $U/B,V/B$ by semilinear maps and field automorphisms commute, it centralizes $S/R$. Thus $T/R$ is abelian. If it is noncyclic, $n$ is even and $T/R$ is a product of $S/R$ with an order-two group. Indeed $x^2R$ is then a square in the cyclic group $S/R$, so adjust $x$ by a member of $S$ to obtain a coset of order two outside $S/R$.

All coordinates and cocycles above range over subgroups, quotient tables or functions on finite groups of size bounded in terms of $|G|$. Affine orbit sums and transfer use at most $|G|$ terms. The field computations use $q^2\le |G|$, so the arguments fit the bounded arithmetic convention of [B6.md](B6.md), §5. The theorem gives the structure needed for a fusion argument. It does not rule out a completion in $G$.
