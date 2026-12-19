# Recognition of the projective unitary group

This proves the last row of [cases.md](cases.md), using [charts.md](charts.md). We first recover the field structure of the quadratic map on $Q/U$ and remove the possible field factor in (S9) together, by comparing two coefficients over a quadratic extension. We then recover the full permutation $f$. The use of the distinguished inverse pair is related to [Peterfalvi, Chapter VII §§3–4](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=41).

## 1. Scalar conventions

Write $F=\mathbf F_q$, $E=\mathbf F_{q^2}$, $\bar z=z^q$ and $\pi\colon Q\to M=Q/U$. Keep $u(z)\in U$ and $k_z\in K$ for the additive parameter and multiplication by $z$ on $U$ respectively. By [higman.md §§5–6](higman.md) choose coordinates with $M=F^2$, $K$ acting by all scalars $a$ there and by $a^{1+\theta}$ on $U$, where $\theta$ is a Frobenius power of odd order, possibly the identity. In particular $(1+\theta,q-1)=1$. Put
$$
L(z)=z^{2/(1+\theta)}\quad(z\in F^\times),\qquad L(0)=0,
$$
where the denominator is inverted modulo $q-1$. Thus $k_{z^2}$ acts on $M$ by $L(z)$.

Use the inverse pair in (S9), writing its noncentral element as $\omega$:
$$
\omega^2=u(\alpha),\quad
f(\omega)=(\omega^{-1})^w,\quad h(\omega)=w^3\eta,\quad
[\eta,\omega]=[\eta,w]=1,\quad \eta\in V .
\tag{1}
$$
Here $w$ has odd prime order $r$ in $W$, and $\alpha\ne0$. This $w$ has no invariant line in $M$, and generates a quadratic field of linear operators. Identify $M$ additively with $E$ so that $w$ is multiplication by $\zeta\in E^\times$. Then $\zeta\notin F$ and $\bar\zeta=\zeta^{-1}$ since $r\mid q+1$. Put $\epsilon=\zeta+\zeta^{-1}\in F^\times$.

The action of $\eta^{-1}$ on $M$ is semilinear with companion its field action on $U$. Indeed it conjugates the scalars $a$ on $M$ to the corresponding new scalars, determined by their powers $a^{1+\theta}$ acting on $U$. Since it commutes with $w$ and fixes $\pi\omega\ne0$, we have
$$
\pi\big(y^{\eta^{-1}}\big)=(\pi\omega)\left(\frac{\pi y}{\pi\omega}\right)^\tau
\tag{2}
$$
for a field automorphism $\tau$ of $E$ fixing $\zeta$. To see this directly, use the basis $\pi\omega,\zeta\pi\omega$. The induced map on the coefficients fixes the polynomial relation of $\zeta$, since it commutes with multiplication by $\zeta$. Thus the map on the ratio is multiplicative as well as additive. Its order is odd.

## 2. Two formulas on the same central coset

Define the nonzero values
$$
Y(z)=\frac{\pi f(\omega u(z))}{\pi\omega}\qquad(z\in F).
$$
The element $f(\omega u(z))$ is noncentral by [charts.md §1](charts.md). By (1) and [charts.md (3)](charts.md),
$$
Y(0)=\zeta,\qquad
Y(z)=\zeta L(z)^{-1}Y(\alpha+1/z)\quad(z\ne0).
\tag{3}
$$

For the second formula note
$$
f(\omega^{-1})=\omega^{w^{-1}},\quad
g(\omega^{-1})=\omega^w,\quad
h(\omega^{-1})^t=h(\omega)^{-1}.
$$
These follow from $f^2=1$, commutation with $w$, and inversion of the big-cell expression. Compute $f(\omega^{-1}u(1/z))$ for $z\ne0$ in two ways. By [charts.md (3)](charts.md) applied to $\omega^{-1}$ it is the left side of
$$
f(\omega u(z))^{w^{-1}k_{z^2}}u(z)
  = f(\omega u(z))^{w^{-2}\eta^{-1}}\,\omega^{w^{-1}} .
\tag{4}
$$
On the other hand use $u(1/z)\omega^{-1}=\omega^{-1}u(1/z)$ and the calculation immediately after [charts.md (4)](charts.md). This gives
$f(u(z)g(\omega^{-1}))^{h(\omega^{-1})^t}f(\omega^{-1})$,
the right side of (4). Projecting (4) to $E$, using (2) and multiplying by $\zeta/(\pi\omega)$, gives
$$
L(z)Y(z)=1+\zeta^{-1}Y(z)^\tau.
\tag{5}
$$
This holds at zero as well by $Y(0)=\zeta$ and $\zeta^\tau=\zeta$.

## 3. The field factor and the quadratic exponent

Take $z\ne0$ and set $X=L(1/z)$, $b=\alpha+1/z$, $D_0=L(b)$ and $A=Y(b)$. Equation (5) at $z,b$, using (3), becomes
$$
\zeta A=1+X^\tau A^\tau,\qquad D_0 A=1+\zeta^{-1} A^\tau .
$$
Consequently
$$
(1+D_0 X^\tau)A=\zeta^{-1}+X^\tau,\qquad
(1+D_0 X^\tau)A^\tau=D_0+\zeta .
$$
The common coefficient is nonzero since $\zeta\notin F$. Applying $\tau$ to the first and comparing with the second gives
$$
(1+D_0 X^\tau)(\zeta^{-1}+X^{\tau^2})
   =(1+D_0^\tau X^{\tau^2})(D_0+\zeta).
$$
Since $\zeta^{-1}=\epsilon+\zeta$, comparison in the basis $1,\zeta$ gives
$$
D_0 X^\tau=D_0^\tau X^{\tau^2},\qquad
D_0=\epsilon+X^{\tau^2}.
\tag{6}
$$

In particular, putting $R=X^\tau$ and using $\epsilon^\tau=\epsilon$, we have
$$
(\epsilon+R^\tau)R=(\epsilon+R^{\tau^2})R^\tau
$$
for all nonzero $R\in F$ by bijectivity of $L$, and trivially also for $R=0$. Add the same identity evaluated at $R+1$. This gives $R=R^{\tau^2}$ on $F$, hence $\tau$ is trivial on $F$ by odd order. Thus $\eta\in W$, and since it fixes the noncentral $\omega$, [higman.md (S8)](higman.md) gives $\eta=1$.

By (6) now $L(\alpha+x)=\epsilon+L(x)$ for all $x\ne0$. At $x=\alpha$ this gives $L(\alpha)=\epsilon$, extending the formula to zero. Divide by $L(\alpha)$ and use multiplicativity to obtain $L(1+x)=1+L(x)$ everywhere. Scaling by arbitrary nonzero entries shows $L$ is additive, hence a field automorphism. If $L(x)=x^{2^i}$ and $\theta=2^j$, then
$$
2^i+2^{i+j}\equiv2\pmod {2^n-1},\qquad q=2^n.
$$
Reducing the exponents modulo $n$ gives two powers at most $2^{n-1}$ with sum between $2$ and $2^n$, forcing both equal to one. We have proved
$$
\theta=1,\quad L(z)=z,\quad \alpha=\epsilon,\qquad
Y(z)=\frac{1}{z+\zeta^{-1}}
\tag{7}
$$
by (5).

## 4. The group law

Write the square map on $M=E$ as $\delta\colon E\to F$, so $y^2=u(\delta(\pi y))$ for $y\in Q$. It is binary quadratic by (S7), satisfies $\delta(a x)=a^2\delta(x)$ for $a\in F$, and is invariant under multiplication of $x$ by $\zeta$. Expand the binary coordinates as linearized polynomials on $E$ as in [higman.md §1](higman.md). As a polynomial on $E$, $\delta$ is a sum of terms $x^{2^i+2^j}$ including linear terms by doubling an exponent. Take $0\le i,j<2n$ and reduce positive powers modulo $q^2-1$. For each nonzero coefficient, homogeneity under $F^\times$ forces $2^i+2^j\equiv2\bmod q-1$, by uniqueness of the reduced polynomial and the root bound. The last argument of §3 gives $i,j\equiv0\bmod n$. Thus only
$$
x^2,\quad x\bar x,\quad \bar x^2
$$
can occur. Invariance under $\zeta$ kills the first and last terms. Hence $\delta(x)=b x\bar x$ with $b\in F^\times$. Rescale $\pi$ to make $b=1$, using surjectivity of the norm by cyclicity of $E^\times$. This leaves all ratios in §2 unchanged.

Now identify
$$
\begin{aligned}
Q &= \{(x,y)\in E^2:\ y+\bar y=x\bar x\},\\
(x,y)(a,b)&=(x+a,y+b+x\bar a),\\
u(z)&=(0,z),\qquad
(x,y)^{k_{a^2}}=(a x,a^2 y)\quad(a\in F^\times),\qquad
(x,y)^w=(\zeta x,y).
\end{aligned}
\tag{8}
$$
In this identification $\pi$ is projection onto the first coordinate. Indeed the law is associative by bilinearity and closed by expansion of the norm. Its central copy of $F$ is the kernel of the projection, and its squares and commutators are exactly the prescribed quadratic map and its polarization. The normal-expression proof and odd-group averaging of [higman.md §5](higman.md) give an isomorphism inducing the given coordinates and respecting $K\langle w\rangle$. No choice of cocycle compatible with a larger field group is required.

## 5. The permutation on the central coset

Write $\omega=(a,b)$, so $a\bar a=b+\bar b=\epsilon$. By (7) write
$$
f(\omega u(z))=\left(\frac{a}{z+\zeta^{-1}},\,C(z)\right).
$$
Equating second coordinates in (4) with $\eta=1$, using (8), gives
$$
(1+z^2)C(z)= b+z+\frac{1+\zeta^{-2}}{z+\zeta^{-1}}
\qquad(z\ne0).
$$
Indeed the product term on the right is
$\zeta^{-1}a\bar a/(z+\zeta^{-1})$.
Putting $z=1$ gives $b=\zeta^{-1}$. The right side is now $(1+z^2)/(z+b)$, proving $C(z)=1/(z+b)$ except possibly at $0,1$. At zero the same formula follows directly from (1). To recover the missing value, replace $\omega,w$ by $\omega^{-1},w^{-1}$. The distinguished pair relation and $h(\omega^{-1})=w^{-3}$ hold again. The new second coordinate of the starting element is $\zeta$, so the only possible exception is now $\zeta+1$ instead of $\zeta^{-1}+1$. These are distinct. We have proved
$$
f(a,y)=(a/y,1/y)
\tag{9}
$$
throughout the coset of $\omega$ modulo $U$.

## 6. Every other coset

The formula holds on the whole line of $\omega$ in $M$ lifted to $Q\setminus U$, using (8) and $f(x^k)=f(x)^{k^{-1}}$ for $k\in K$. By [charts.md §2](charts.md), every other line contains the image in $M$ of some $z=f(y)$ with $y$ on the known line. By involutivity (9) holds for $z$ as well. Write $z=(a_0,b_0)$. For $c\in F^\times$ the element $f(z)u(1/c)$ is on the known line. Therefore [charts.md (3)](charts.md) gives
$$
\begin{aligned}
f(z u(c))
 &=f(f(z)u(1/c))^{k_{c^{-2}}} u(1/c)\\
 &=\left(\frac{a_0 c}{b_0+c},\frac{b_0 c}{b_0+c}\right)^{k_{c^{-2}}} u(1/c)
 =\left(\frac{a_0}{b_0+c},\frac1{b_0+c}\right).
\end{aligned}
$$
Scaling again covers the whole new line. Finally the formula on nonidentity central elements holds by inversion on $U$. Thus (9) describes all of $f$.

## 7. Identifying the matrix group

By simplicity $G$ is generated by the conjugates of $Q$. Since $G=H\cup HtQ$ and $H$ normalizes $Q$, all these conjugates lie in $\langle Q,t\rangle$. Hence $G=\langle Q,t\rangle$.

Use the matrices of [models.md §4](models.md), matching $(x,y)$ with $U(\bar x,y)$ and $t$ with the reversing matrix $J$. The multiplication of these root matrices agrees with (8). With right action by inverses, the translate of the last end line by $(x,y)$ has normalized column $(\bar y,\bar x,1)^t$. Reversing the entries and normalizing gives exactly (9), and $J$ interchanges the two end lines. Thus the two actions have the same generating permutations.

For completeness, the root matrices and $J$ generate the full special unitary group. The action on the isotropic lines is doubly transitive by [models.md §4](models.md), and the stabilizer of the first end line is the product of the root group and the diagonal group $T(d)$ there. Hence every matrix moving the first end line has an expression $U_1 T(d)J U_2$ with the $U_i$ root matrices. The lower left entry in this expression is $1/\bar d$. For $J U(a,b)J$ this entry is $b$, which ranges over all nonzero entries of $E$ since one can solve $a\bar a=b+\bar b$ by the norm map, allowing $a=0$. Thus every $T(d)$ belongs to the subgroup generated by the roots and $J$.

The kernel on lines fixes both end lines, so it is diagonal. Commuting with the regular root action is then forced by fixing all translates of the last line. A diagonal commuting with all the roots has equal successive diagonal entries by the matrices with $a\ne0$, hence is scalar. Conversely each scalar acts trivially. The faithful projective group is therefore exactly $\mathrm{PSU}_3(q)$. The original action is faithful by simplicity, proving $G\cong\mathrm{PSU}_3(q)$.

## 8. Arithmetic bounds

All field identities here use tables of size at most $q^2$, exponents of nonzero elements reduced modulo $q^2-1$ and linearized polynomials on a binary space of dimension $2n$. Central extension isomorphisms use the ordered products and odd averages in [higman.md §5](higman.md). Projective identification uses only finite permutation comparisons and the three-by-three matrix bounds in [models.md §6](models.md). These steps give primitive-recursive finite traces.
