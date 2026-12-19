# Recognition of the Suzuki group

We handle the middle row of [cases.md](cases.md). Here $Q$ is nonabelian of order $q^2$, $W=1$, $c^2=s$ and $|st|=5$. We allow $V\ne1$ initially. We use a single parametrization of products to eliminate the possible field action and determine the coordinates of $c$. Compare [Peterfalvi, Chapter VI §2](https://www.numdam.org/item/AST_1986__142-143__235_0.pdf#page=27) and [Baumeister and Grüninger, §5](https://arxiv.org/pdf/1011.5836#page=20). In the final comparison it suffices to reproduce the same products in the four-by-four matrix model.

## 1. Products from the distinguished pair

Use [higman.md (4)](higman.md), with $F=\mathbf F_q$, $\theta$ a nonidentity Frobenius power and $d=1+\theta$ coprime to $q-1$. Write $k(a)\in K$ for the element acting on $Q$ by
$$
(x,z)^{k(a)}=(a x,a^d z),\qquad (x,z)(y,w)=(x+y,z+w+x y^\theta).
$$
Normalize $s=(0,1)$ as before. Then $c=(1,j)$ for some $j\in F$, since $c^2=s$. Set
$$
c_a=(a,j a^d),\qquad s_a=(0,a^d)\qquad(a\in F).
$$
For $a\ne0$ these are the conjugates by $k(a)$ of $c,s$. Write $f,g,h$ as in [cases.md (1)](cases.md).

From $tst=c^{-1}tc$ we obtain $tct=c t s$ and $tc^{-1}t=s t c^{-1}$ by rearrangement and inversion. Conjugating as in [cases.md (2)](cases.md) gives, for each $a\ne0$,
$$
\begin{aligned}
t s_a t &=c_{1/a}^{-1} k(a^2)t c_{1/a},\\
t c_a t &=c_{1/a} k(a^2)t s_{1/a},\\
t c_a^{-1}t&=s_{1/a} k(a^2)t c_{1/a}^{-1}.
\end{aligned}
\tag{1}
$$

For $a\ne b$ write
$$
P(a,b)=c_a c_b^{-1}
  =(a+b,\ j(a^d+b^d)+(a+b)b^\theta),\qquad
L^d=a^d+b^d.
$$
Here $L\ne0$ is uniquely determined. We claim
$$
\begin{aligned}
h(P(a,b))&=k(L^2),\\
f(P(a,b))&=P\big(a/(bL),1/b\big) &&(b\ne0),\\
g(P(a,b))&=P\big(1/a,b/(aL)\big) &&(a\ne0).
\end{aligned}
\tag{2}
$$
For a zero input this follows from (1). Otherwise multiplying (1) for $c_a$ and $c_b^{-1}$ gives
$$
tP(a,b)t=c_{1/a} k(a^2) t s_{L/(ab)} t\, k(b^{-2}) c_{1/b}^{-1}.
$$
Inserting the first identity of (1), commuting the scalars past the root factors and using inversion by $t$ gives (2).

In particular $P$ is injective on ordered pairs of distinct elements. Its value determines $a+b$ by the first coordinate, $L$ by $h$, then $b^\theta$ by the second coordinate. The number of such pairs is $q(q-1)=|Q\setminus U|$, so this parametrizes **all** noncentral elements. It follows from (1) and (2) that $h(x)\in K$ for all $x\ne1$ in $Q$.

Consequently
$$
G_0=QK\ \cup\ QK t Q
$$
is a subgroup. It contains the identity, is stable under right multiplication by $Q,K$ and by (1)–(2) also by $t$. These elements generate the displayed set. It is normalized by $V$ since $V$ normalizes $Q,K$ and centralizes $t$. But $G=\langle G_0,V\rangle$ by double transitivity. Thus $G_0=G$ by simplicity, and uniqueness of the two cell expressions gives $V=1$.

## 2. Determining $c$

The fixed field of $\theta$ is $\mathbf F_2$. Otherwise choose nonzero distinct $a,b$ there. We have $L=a+b$, and (2) shows that $f(P(a,b))$ and $g(P(a,b))$ both have first coordinate $1/L$. Their product therefore belongs to $U$. Yet $tP(a,b)t=g h t f$ is conjugate to $(h t)(f g)$, where $h t$ is an involution interchanging the two base points. If $fg=1$ this element has order two. Otherwise it is a product of involutions with distinct fixed points and has odd order. Both contradict order four of $P(a,b)$.

For $a+b=1$, the second coordinate of $P(a,b)$ is
$$
j+j b+(1+j)b^\theta.
$$
This must run bijectively through $F$. If $j\notin\{0,1\}$, some nonzero $b$ satisfies $b^{\theta-1}=j/(1+j)$ because the fixed field has order two. The displayed coordinate then agrees with its value at zero. Hence $j=0$ or $1$. In the latter case change coordinates and parameter by
$$
(x,z)\longmapsto (x^\theta,z+x^d),\qquad
a\longmapsto a^\theta,\qquad \theta\longmapsto\theta^{-1}.
$$
Multiplying two elements verifies the same group law in the new coordinates, with $\theta^{-1}$ denoting the inverse field automorphism. This takes $c$ to $(1,0)$ and preserves $s=(0,1)$. Use the new notation throughout if necessary. We now have $j=0$ and
$$
P(a,b)=(a+b,(a+b)b^\theta).
\tag{3}
$$

## 3. The exponent of the Frobenius map

For $u\ne0,1$ set $X_u=c_u^{-1}c=(u+1,u(u+1)^\theta)$. Acting with $tct=c t s$ on the point labelled by $c_{1/u}^{-1}$ in the right action of [cases.md §3](cases.md), and using (1), gives
$$
f(X_u)=f(X_{1/u}) s.
\tag{4}
$$
Write $u=r^\theta$. Then by (3)
$$
X_u=P(a,b),\qquad X_{1/u}=P(b/u,a/u),
\qquad a=\frac{u+1}{r+1},\qquad b=r a .
$$
Put $m=L/a$ so that $m^d=1+r^d$. The corresponding $L$ for the second pair is $L/u$. Comparing first coordinates in (4) using (2) yields
$$
\frac{1+m}{r m a}=\frac{u(r+m)}{m a},\qquad
m=\frac{1+r^{d+1}}{1+r^d}.
$$
Raising to the power $d$ gives
$$
(1+r^{2+\theta})(1+r^{2\theta+\theta^2})
    =(1+r^{2+2\theta})(1+r^{\theta+\theta^2}).
$$
The mixed terms cancel, leaving $r^\theta(1+r^\theta)(r^2+r^{\theta^2})=0$. Thus $r^{\theta^2}=r^2$ throughout $F$. Writing $\theta=2^i$ with $0<i<n$ gives $2i\equiv1\bmod n$. Consequently $n=2m_0+1\ge3$ and $\theta=2^{m_0+1}$.

## 4. Identification on the point set

Take the matrices of [models.md §5](models.md) with this field and exponent. On their orbit of column lines use right actions by inverses and match
$$
(x,z)\longleftrightarrow U(x,z),\qquad
k(a)\longleftrightarrow D(a^{-1}),\qquad
t\longleftrightarrow J .
$$
Matrix multiplication gives exactly the law on $Q$ and the stated scalar action on it. The element $J$ inverts the diagonal group and interchanges the two end lines. Direct multiplication gives
$$
J U(0,1) J=U(1,0)^{-1} J U(1,0).
$$
In particular the calculations (1) and (2) hold verbatim for the matrices. Label the first end line by $\infty$ and the translates of the last by $Q$ using the right action. These are all the lines in the orbit by [models.md §5.3](models.md). The matrices for $Q,K$ act on the labels exactly as the corresponding elements of $G$. The action of $J$ on the remaining nonzero labels is determined by the final factor in (1) and (2), by applying both sides of each equation to $\infty$. Since these labels are exhausted by $s_a$ and $P(a,b)$, this agrees everywhere with the action of $t$.

The original action is faithful by simplicity. A matrix in the kernel of the action on the orbit fixes both end lines, hence is diagonal by [models.md §5.2](models.md) and regularity of the root matrices. The diagonal action on $U$ is faithful since $(d,q-1)=1$. Thus the two faithful actions have the same generating permutations and give the required isomorphism $G\cong\mathrm{Sz}(q)$.

All calculations here have finite bounds. The parametrization uses $q(q-1)$ pairs, all exponents can be reduced in the field, and the matrix action uses the tables and bounds in [models.md §6](models.md).
