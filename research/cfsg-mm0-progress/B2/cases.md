# The cases for the two-point stabilizer

Use [root.md](root.md), [field.md](field.md) and [higman.md](higman.md). We obtain the following alternatives.

| Regular group | Two-point data | Distinguished pair |
|---|---|---|
| $Q=U$ | handled by [elementary.md](elementary.md) | $\lvert st\rvert=3$ |
| $Q$ nonabelian of order $q^2$ | $W=1$ | $\lvert st\rvert=5$, $c^2=s$ |
| $Q$ nonabelian of order $q^3$ | $W\ne1$ | $\lvert st\rvert=3$, $c=s$ |

Here $s,c$ are defined by $tst=c^{-1}tc$. The order-three condition is equivalent to $c=s$ by uniqueness. The case $W\ne1$ follows already from [higman.md §6](higman.md) and the elementary case from [elementary.md](elementary.md). For $V=1$ we use a character bound in the abelian case and a calculation with the two Bruhat cells in the nonabelian case. Compare [Baumeister and Grüninger, §§3 and 5](https://arxiv.org/pdf/1011.5836) for the corresponding Moufang set identities.

## 1. Nontrivial field action with $W=1$

Suppose $W=1$, $V\ne1$, and take $P\le V$ of odd prime order $p$. By [field.md (S5), (S6)](field.md),
$$
\ell=|C_U(P)|>2,\qquad q=\ell^p,\qquad |Q|=|C_Q(P)|^p .
$$
The possibilities for $C_Q(P)$ are the three rows of [root.md §3](root.md). The linear row gives $|Q|=q$. In the Suzuki row $|Q|=q^2$, $Q$ contains a nonabelian subgroup and $|st|=5$. The equality $c^2=s$ follows in that row by injection of $C_Q(P)$ into the model and the matrices for the distinguished pair.

The unitary row cannot occur. Its projective pair stabilizer has a nonidentity element fixed by $t$ and centralizing $C_U(P)$ in the model. In fact the norm-one parameters of $T(d)$ in [models.md §4](models.md) have this property, and their projective image has size $(\ell+1)/\gcd(3,\ell+1)>1$. Lift such an element to the pair stabilizer of $F_P$ in [transfer.md §1.1](transfer.md), taking a $t$-fixed lift by the odd size of the kernel. The lift centralizes $C_U(P)$ since the quotient is injective on $C_Q(P)$, which the pair stabilizer normalizes. Thus it belongs to $V$ and fixes the subfield of size $\ell$ pointwise. Since $V$ acts faithfully by field automorphisms, the subgroup doing so is exactly $P$. But $P$ fixes every point of $\mathrm{Fix}(P)$ and so has trivial image there, a contradiction.

## 2. The abelian case with $V=1$

Now $D=K$ is cyclic of order $k=q-1$. Suppose $Q$ abelian and $Q>U$. Put $M=|Q|$. By §2 of [higman.md](higman.md) applied to $Q$ itself, $M\ge q^2$.

The calculation in [mixed.md §§3.1–3.2](mixed.md) needs only the free action of $K$ on $Q\setminus\{1\}$, its inversion by $t$, and double transitivity. Here all $d_i=1$, with $(M-1)/k\ge q+1$ indices. Choose the first linear character of $Q$ to be nonprincipal and trivial on the nonidentity subgroup $Q^2$, using the elementary quotient $Q/Q^2$. Thus (5) there follows at once from the norm-two calculation. Its distinct irreducibles $\xi_i$ all have the same degree $b$. The multiplicity calculation in §3.4 there gives
$$
b=a_0(M-1)+\varepsilon k,\qquad a_0\ge0,\quad \varepsilon\in\{1,-1\}.
$$
If $a_0=0$ then $\xi_1$ restricted to $H$ is the orbit induction $\eta_1$ of the chosen linear character. Thus $Q^2$ is in its kernel, impossible. Hence $b\ge M-q$.

There is also the irreducible of degree $M$ from the doubly transitive permutation action. It is distinct from these characters by the orthogonality in [mixed.md §3.1](mixed.md). Therefore
$$
M^2+\frac{M-1}{k}(M-q)^2\le |G|=M(M+1)k.
$$
After division by $M^2$, the left side is at least
$1+(q+1)(1-1/q)^2=1+k-k/q^2$,
whereas the right side is at most $k+k/q^2$. This is impossible since $q^2>2k$.

## 3. Three identities in the big cell

For any $V$ and $1\ne x\in Q$, use the unique expression
$$
t x t=g(x) h(x) t f(x),\qquad g(x),f(x)\in Q,\quad h(x)\in D .
\tag{1}
$$
Use right actions on the points for this calculation, $p^u=u^{-1}p$ in left-action notation. Label $b^x$ by $x$. Then $f$ is the permutation induced by $t$ on $Q\setminus\{1\}$, as seen by acting on $a$ in (1). In particular $f^2=1$. Taking inverses gives $g(x)=f(x^{-1})^{-1}$. Also $t f(x)t=(g(x)h(x))^{-1} t x$. Conjugating $x$ by $k_0\in K$ and using that $t$ inverts $K$ gives
$$
f(x^{k_0})=f(x)^{k_0^{-1}},\qquad
h(x^{k_0})=k_0 h(x)k_0,\qquad
h(f(x))=h(x)^{-1}.
\tag{2}
$$
In particular $h(s)=1$ and $s$ is the unique involution of $Q$ with this property.

If $V=1$, then $h(x^{-1})=h(x)$ by inversion in (1), and for $uv\ne1$ and $u,v\ne1$ multiplication of (1) gives
$$
h(uv)=h(u)\, h\big(f(u)f(v^{-1})^{-1}\big)\,h(v).
\tag{3}
$$
In detail put $Z=f(u)g(v)\ne1$. For arbitrary $D$ we have
$$
\begin{aligned}
tuvt
 &=g(u)h(u) t Z t h(v)^t f(v)\\
 &=g(u)h(u)g(Z)h(Z)t f(Z)h(v)^t f(v)\\
 &=g(u)g(Z)^{h(u)^{-1}} h(u)h(Z)h(v)\,t\, f(Z)^{h(v)^t} f(v).
\end{aligned}
$$
Thus (3) follows even for arbitrary $V$ with the factor order shown. Moving the scalar back to the left of the reversing involution restores $h(v)$.

We also use the point form of (1). If $h(x)=1$ then
$$
f(z x)=f\big(f(z) f(x^{-1})^{-1}\big)f(x)
\tag{4}
$$
for $z,zx\ne1$, by acting with (1) on the point labelled $f(z)$.

## 4. If $V=1$ and $c=s$, the regular group has exponent two

We prove that for a noninvolution $x\in Q\setminus\{1\}$ and any $u\in U\setminus\{1\}$,
$$
h(x)=h(xu)\quad\Longleftrightarrow\quad h(x)=h(u).
\tag{5}
$$
By (2) we may normalize $h(x)=1$ throughout. First suppose $u=s$, the only involution of value one.

Write
$$
r=f(x),\qquad d=f(x^{-1}),\qquad
A=f(xs),\qquad B=f(x^{-1}s).
$$
Here $r,d$ have value one by (2), and both differ from $s=f(s)$. The identity $tst=sts$ gives $f(f(z)s)=f(zs)s$. Using $t f(x)t=g(x)^{-1}t x$ we also have $f(r^{-1})=d^{-1}$. Thus (4) with $z=s$ and input $r$ gives
$$
A s=f(s r)=f(s d)x=B s x,\qquad A=B x.
$$
These equations hold for every nonidentity $x\ne s$ of value one. In particular the equation $f(xs)=f(x^{-1}s)x$ applied to $r$ gives
$$
A s=f(r^{-1}s)r=B d^{-1}r,
$$
where the last equality uses (4) for $x^{-1}$ with $z=s$. Hence $d^{-1}r=s x$.

Set $X=s r^{-1}$ and $Y=s d^{-1}$. Equation (4) for $x^{-1}$ and $x$ gives
$$
f(X)=B d^{-1},\qquad f(Y)=A r^{-1},
$$
and $h(X)=h(Y)=h(xs)$ follows by applying (3) to $u=s,v=r^{-1}$ and to $u=s,v=d^{-1}$. The middle arguments are $s x^{-1}$ and $s x$, inverses of each other, and all outside factors have value one.

Now $f(X)f(Y)^{-1}=B d^{-1} r A^{-1}=s$, and $XY^{-1}=r^{-1}d=x^{-1}s$. By (3) we obtain $h(xs)=h(XY^{-1})=h(X)h(s)h(Y)=h(xs)^2$, so $h(xs)=1$, proving one direction of (5).

Conversely let $h(xu)=h(x)=1$ for an involution $u$, and write $e=f(u)$. This too is an involution since $f(s)=s$ and $K$ is transitive on the nonidentity involutions. By (3) followed by (4),
$$
h(u)=h(f(xu)r^{-1})=h(f(e d^{-1}))=h(e d^{-1})^{-1}.
$$
Thus $h(e d^{-1})=h(e)$. The direction just proved, transported by $K$ to the involution $e$, gives $h(d^{-1})=h(e)$. Since $h(d)=1$ this gives $h(u)=1$. Here $d$ is a noninvolution as $f$ permutes the involutions. This proves (5).

If $x$ had order four then $h(x)=h(x^{-1})=h(x x^2)$, so $h(x)=h(x^2)$ by (5). For $u\in U\setminus\{1,x^2\}$ the element $xu$ has the same square and consequently $h(xu)=h(x^2)=h(x)$. A second application of (5) gives $h(u)=h(x^2)$, contradicting injectivity on the involutions by (2). This excludes order four and hence every order greater than two in $Q$.

## 5. The remaining case with $V=1$

Suppose $Q$ is nonabelian. Thus $c\ne s$ by §4 and $Q$ has exponent four by [higman.md](higman.md). Every $1\ne z\in Q$ has $C_G(z)\le Q$. Indeed its centralizer fixes $a$ and no member of $H\setminus Q$ can centralize it, since each such member is conjugate under $Q$ into $K$ by the free action. Put $y=st$, of odd order since $s,t$ have distinct fixed points. The relation $tst=c^{-1}tc$ and centrality of $s$ in $Q$ give $y^c=y^2$. For any prime divisor of $|y|$, both $s,c$ normalize the subgroup of that prime order in $\langle y\rangle$. Its centralizer in $Q$ is trivial by the preceding centralizer bound. Thus $\langle s,c\rangle$ embeds in the cyclic automorphism group of a group of prime order. Since $c\ne s,1$ and $s$ has order two, we get $c^2=s$ and
$$
y^4=y^{c^2}=y^{-1},\qquad |st|=5.
$$

There is no element of order three in $K$. Otherwise it would be a product of two distinct involutions $t,t k_0$ with $k_0\in K$, and they must have distinct fixed points since point stabilizers have only commuting involutions. By conjugation we can bring the first to an involution at $a$ and the second to $t$. In fact $H$ is transitive on the involutions outside $H$. Their number is $|Q| k=|H|$, and $C_H(t)=1$ because the centralizer of $t$ is contained in the regular 2-group at its own fixed point. We would therefore have $|ut|=3$ for some $u\in U\setminus\{1\}$. Then $tut=utu$ gives $h(u)=1$, so $u=s$, a contradiction.

It follows that $n$ is odd. If $|Q|=q^3$, then $|G|=q^3(q^3+1)(q-1)$ is prime to five since the order of two modulo five is four and $n$ is odd. This contradicts $|st|=5$, leaving only $|Q|=q^2$ by (S7).

## 6. Bounds

The character calculation uses the same finite lists and degree bounds as [mixed.md](mixed.md). Each map in (1) is a table on at most $|G|$ labels, and all equations in §§3–5 are comparisons of finite products or values on those labels. The proof of (5) uses no infinite-group hypothesis.
