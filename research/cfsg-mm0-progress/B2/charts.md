# A projective line from the noncentral elements

We treat the last row of [cases.md](cases.md). Thus $Z(Q)=U$ consists of the identity and the involutions, $|U|=q\ge4$, $Q/U=M$ has order $q^2$, and $W\ne1$ is cyclic of order dividing $q+1$. By [higman.md §§5–6](higman.md), on the two-dimensional space $M$ over $F=\mathbf F_q$ the group $K$ acts by all scalars, and $W$ acts freely on its lines. We have $s=c$ and $tst=sts$. Keep the right-action convention of [cases.md §3](cases.md), in particular
$$
t x t=g(x)h(x)t f(x),\qquad x\in Q\setminus\{1\}.
$$

We will produce $x\in Q\setminus U$ and $w\in W$ of odd prime order $r$ such that
$$
f(x)=(x^{-1})^w,\qquad
h(x)=w^3\eta,\qquad
\eta\in V,\quad \eta^r=1,\quad [\eta,x]=[\eta,w]=1 .
\tag{S9}
$$
The possible $\eta$ allows a field action. For comparison, [Peterfalvi, Chapter VII §§1–2 and §4](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=34) builds sequences of field elements for the fixed-point-free case and then uses a smaller unitary centralizer. Here a projective line puts both cases in the same calculation. Its coordinates will be constructed using $f$ itself.

## 1. A map for every noncentral element

Use $u(z)$ for the element of $U$ with coordinate $z\in F$, where $s=u(1)$. To avoid confusing scalars on $U$ with scalars on $M$, write $k_z\in K$ for the element acting on $U$ by multiplication by $z\in F^\times$. For $v\in V$ let $\gamma_v$ be its field action on $U$. Conjugation by $D$ permutes the lines of $M$, since these are the zero vector adjoined to individual $K$-orbits. Denote the set of lines by $Y$. For $x\in Q\setminus U$ write $[x]\in Y$ for its line.

The identity $tst=sts$ gives $f(u(z))=u(1/z)$ for $z\ne0$. In particular $f$ permutes $Q\setminus U$. From (1)–(2) of [cases.md](cases.md) and direct conjugation for $v\in V$ we have
$$
f(x^a)=f(x)^{a^t}\quad(a\in D),\qquad h(x^v)=h(x)^v .
\tag{1}
$$
Define $P_x\colon\mathbf P^1(F)\to Y$ for each $x\in Q\setminus U$ by
$$
P_x(\infty)=[x],\qquad P_x(z)=[f(x u(z))]\quad (z\in F).
$$
Use composition of functions from right to left, $T_z(y)=y+z$, $S_z(y)=z y$ and $J(y)=1/y$ on the projective line. For $v\in V$ denote its action on $Y$ by $v_Y$, sending $[x]$ to $[x^v]$. Then
$$
\begin{aligned}
P_{x u(z)}&=P_x T_z, &
P_{x^{k_z}}&=P_x S_{1/z}\quad(z\ne0),\\
P_{x^v}&=v_Y P_x\gamma_v^{-1},&
P_{f(x)}&=P_x J .
\end{aligned}
\tag{2}
$$
Here powers of Frobenius fix $\infty$. The first three identities follow from (1). For the last, use $t u(z)t=u(1/z) k_{z^2}t u(1/z)$ for $z\ne0$ in the product $(t x t)(t u(z)t)$ to get
$$
f(x u(z))=f\big(f(x)u(1/z)\big)^{k_{z^{-2}}} u(1/z).
\tag{3}
$$
Passing to lines gives the result at nonzero finite entries. The other two use $f^2=1$.

## 2. The maps are precisely the projective coordinate changes

First, for $z\ne0$ we have
$$
f(xu(z))U\ne f(x)U.
\tag{4}
$$
Indeed $f(x^{-1})^{-1}=g(x)$ by inversion of the big cell. Acting with $t x t$ on the point labelled $f(u(z))$ gives
$$
f(u(z)x)=f\big(u(1/z)g(x)\big)^{h(x)^t} f(x).
$$
The first factor is noncentral since $g(x)$ is noncentral. This proves (4).

In fact $[f(x)]\ne[x]$. Otherwise $f(x)=(x u(z))^k$ for some $z\in F$, $k\in K$. By (1) and involutivity, $f(xu(z))=x^k$. Now (4) forces $z=0$. But $f(x)=x^k$ would make the odd-sized $K$-orbit of $x$ invariant under $f$, giving a noncentral fixed point. The only fixed point of $t$ is labelled by $s$, since $f(s)=s$ and this involution fixes exactly one point.

Thus $P_x(\infty)\ne P_x(0)$ for every $x$. By (2) this also holds after precomposition by any element of $\mathrm{PGL}_2(F)$, since translations, nonzero scalings and $J$ generate it by fractional linear elimination. This group is transitive on ordered distinct pairs, so $P_x$ is injective and hence bijective. Fix any one of the maps to identify $Y$ with $\mathbf P^1(F)$. The precompositions already account for
$$
|\mathrm{PGL}_2(F)|=q(q^2-1)=|Q\setminus U|
$$
distinct maps. The order follows by counting independent columns and dividing by the scalar order. Consequently the $P_x$ are all distinct and exhaust precisely this set of projective coordinate changes.

In particular (2) shows that $w_Y$ for $w\in W$ is a projectivity, and $v_Y$ is semilinear with companion $\gamma_v$ for $v\in V$. These descriptions extend to $\mathbf P^1(E)$ for $E=\mathbf F_{q^2}$. To extend the odd-order field actions, the preimage in $\mathrm{Aut}(E)$ of a cyclic subgroup of odd order $d$ in $\mathrm{Aut}(F)$ is cyclic of order $2d$ and has a unique subgroup of order $d$ mapping isomorphically onto it. All the identities between projectivities and these semilinear maps persist on the extension since the companion maps compose compatibly and a projectivity is determined by three distinct values.

## 3. Normalization by an element of prime order

Fix $w\in W$ of odd prime order $r$. The projectivity $w_Y$ has order $r$ and no fixed point in $Y$. Take its unique determinant-one representative, possible since squaring is bijective in $F$. Its trace $\alpha$ is nonzero since trace zero would make its square the identity. Its characteristic polynomial is irreducible since it has no invariant line. It is conjugate over $F$ to
$$
A=J T_\alpha=\begin{pmatrix}0&1\\1&\alpha\end{pmatrix}
$$
by taking a nonzero vector and its image as a basis. Thus one of our charts has $P_x^{-1} w_Y P_x=A$. Call these charts normalized. There is exactly one for each possible line $P_x(\infty)$. Indeed the centralizer of $A$ in the projective group has order $q+1$ and acts freely on the $q+1$ lines. To check this, projective commutation is ordinary commutation for the determinant-one representatives, by uniqueness. All invertible commuting matrices are the multiplicative group of the field $F[A]\cong E$ by the cyclic basis argument, and the quotient by $F^\times$ is regular on the lines.

For each normalized $P_x$ we have by (2)
$$
P_{f(x)}=P_x J=w_Y P_x T_\alpha=P_{(x u(\alpha))^w},
\qquad
f(x)=(x u(\alpha))^w.
\tag{5}
$$
We next prove
$$
h(x)^r=1,\qquad [h(x),w]=1.
\tag{6}
$$
The group element $t u(\alpha)$ has order $r$. On the points labelled by $Q\setminus U$, its right action takes the chart $P_y$ to $P_y J T_\alpha=P_y A$. On the other points, labelled by $\infty$ and $U$, its action is $T_\alpha J=A^{-1}$. Thus the assertion follows from faithfulness. It commutes with $w$, so $t u(\alpha)w^{-1}$ has order dividing $r$. Conjugating this last element gives
$$
t x\,(t u(\alpha)w^{-1})\, x^{-1}t
   =g(x)h(x)w^{-1}
$$
by (5). Passing from $H$ to $D$ shows $(h(x)w^{-1})^r=1$. This element normalizes $\langle w\rangle$ since that subgroup is characteristic in $W\triangleleft D$. It centralizes it since $|\mathrm{Aut}(C_r)|=r-1$. This proves (6).

## 4. Choosing a normalized chart fixed by a field action

If all the $h(x)$ for normalized charts belong to $W$, set $v=1$. Otherwise choose a subgroup of order $r$ with nontrivial field action inside $V$, with generator $v$. Such a choice is possible by (6), since $K$ has order prime to $r$, $D=K\rtimes V$, and every element of $KW$ of order dividing $r$ lies in $W$. Any such $v$ centralizes $w$ as above. The field action $\gamma_v$ fixes $\alpha$, by conjugacy of the determinant-one matrix of $w_Y$ to its $\gamma_v$ image. Since the extension of $\gamma_v$ to $E$ has odd order, it also fixes both roots of $T^2+\alpha T+1$.

There is a line in $Y$ fixed by $v$. This is immediate for $v=1$. Otherwise [field.md (S6)](field.md) gives $|C_Q(v)|=q^{3/r}$ and $|C_U(v)|=q^{1/r}$, so a noncentral element is fixed. For any fixed line its normalized chart $P_x$ has $x^v=x$, by (2), commutation with $w$, invariance of $\alpha$, and uniqueness on that line.

For each such normalized $x$, the element $h(x)$ belongs to $V$ and its field action belongs to $\langle\gamma_v\rangle$. This is immediate in the case $v=1$. Otherwise $[h(x),v]=1$ by (1). Write $h(x)=k_z v_0$ with $v_0\in V$. Commutation shows $z$ fixed by $\gamma_v$, and $\gamma_{v_0}\in\langle\gamma_v\rangle$ by (6) and cyclicity of the field automorphism group. Hence $v_0$ commutes with $k_z$, so $k_z^r=1$ and $k_z=1$ by coprimality.

## 5. Recovering an inverse

Choose one such $v$-fixed normalized element $x$. Let $\rho\in E$ be either root of $T^2+\alpha T+1$ and put $\xi=P_x(\rho)$ on the extended projective line. Both roots $\rho,\rho^{-1}$ are fixed by $A$, and every projectivity commuting with $A$ fixes each of them, by the commuting-matrix calculation in §3. Thus every normalized chart takes $\rho$ to the same $\xi$. It is fixed by $w_Y$ and by $h(x)_Y$. For the latter assertion, in the chart $P_x$ the map induced by $h(x)$ has companion $\gamma_{h(x)}$ fixing $\rho,\alpha$, so its linear projective part centralizes $A$ by (6).

For noncentral $y$ define
$$
B(y)=P_y^{-1}(\xi)\in E\setminus F,\qquad
y^2=u(\delta_y),\qquad j(y)=y^{-1}=y u(\delta_y).
$$
By (2),
$$
B(f(y))=1/B(y),\qquad B(j(y))=B(y)+\delta_y,\qquad
B(y^{h(x)})=B(y)^{\gamma_{h(x)}} .
\tag{7}
$$
The condition $B(j(y))=B(y)^q$ is equivalent to $\delta_{y_0}=\alpha$ for the normalized element $y_0$ on the line of $y$. In fact $y=y_0^{k_z}u(b)$ for some $z\in F^\times$, $b\in F$, so $B(y)=z\rho+b$, $\delta_y=z\delta_{y_0}$ and $B(y)+B(y)^q=z\alpha$.

For any noncentral element the big-cell identity $t f(x)t=h(x)^{-1}g(x)^{-1}t x$ gives
$$
(j f)^2(x)=\big(f j(x)\big)^{h(x)}
\tag{8}
$$
using $g=j f j$. Let $y=f j f(x)$. By (5), $\delta_{f(x)}=\delta_x$. The value $\delta_x$ is fixed by $\gamma_v$ since $x^v=x$. Therefore (7) and (8) give
$$
B(y)=\frac1{\rho^{-1}+\delta_x},\qquad
B(j(y))=\left(\frac1{\rho+\delta_x}\right)^{\gamma_{h(x)}}=
\frac1{\rho+\delta_x}=B(y)^q .
$$
The normalized element $\omega$ on the line of $y$ now has $\delta_\omega=\alpha$. It is fixed by $v$ since $f,j$ commute with $v$ and $x^v=x$. By (5), $f(\omega)=(\omega^{-1})^w$. In particular $j f(\omega)=\omega^w$, so $(j f)^3(\omega)=\omega^{w^3}$ by commutation with $w$. Applying $j f$ to (8) for $\omega$ gives $(j f)^3(\omega)=\omega^{h(\omega)^t}=\omega^{h(\omega)}$, since $h(\omega)\in V$ by §4. By (6), $\eta=w^{-3} h(\omega)$ has order dividing $r$, centralizes $w$ and fixes $\omega$. This proves (S9) with $x=\omega$.

## 6. Bounds

The charts use $q(q^2-1)$ domain labels and $q+1$ values each. They are defined by products in the input group and comparison of $K$-orbits. Every projectivity, centralizer and conjugacy calculation is on pairs or two-by-two matrices over fields of size at most $q^2$. Orders and fixed sets are finite table calculations, and the order-$r$ descent in §4 uses [field.md](field.md) only on a subgroup of $V$ in the input. This gives bounded traces for all constructions.
