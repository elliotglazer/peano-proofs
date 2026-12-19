# Minimal normal odd subgroups at an inner line

## 1. A test before either component lifts

Use the conclusion of [Quaternion](Quaternion.md). We need only
that at each point $i$ the group $X_i=H_i/O_i$, where
$H_i=C_G(i)$ and $O_i=O(H_i)$, has the two specified normal
special linear factors of odd field sizes $q,r$ with common
central involution $iO_i$, simultaneous determinant and odd
field group. We allow $r=3$. We use no lifts of the factors.

Fix an inner line $E=\langle i,j\rangle$. In particular $j$
induces a nontrivial inner involution on each projective
factor at $i$. Put $D=C_G(E)$. Let $p$ be odd and let
$Y\le O_p(D)$ be a minimal nontrivial normal subgroup of
$D$, thus elementary abelian. Then

1. $Y$ has no field projection at any point of $E$.
2. At each $i\in E^\#$, $Y$ centralizes **every** chief
   section of $H_i$ of characteristic $p$ inside $O_i$.
3. If $Y$ projects nontrivially to a projective factor of
   order parameter $s\ge5$ at $i$, the canonical last
   derived lift of that factor centralizes every one of
   these $p$-chief sections.

A chief section inside $O_i$ here is a pair $K<L\le O_i$
normal in $H_i$ with no intermediate $H_i$-normal subgroup.
It is elementary abelian by Part I. The third conclusion
concerns the action on these sections, without any claim
that the lift is quasisimple.

## 2. Removing the field part

Fix a point $i$ of $E$ and use the other generator $j$.
The image of $D$ in $X_i$ is the full centralizer of
$jO_i$, by lifting fixed representatives in odd fibers.
For a side of field size $s$, put
$\sigma=\pm1$ with $\sigma\equiv s\bmod4$. The preserving
torus of the order-four root representing the action of $j$
in that special linear group is cyclic of order $s-\sigma$.
It centralizes $jO_i$ and is normal in its centralizer,
being the actual fixed subgroup in the normal factor.
Thus the image of $Y$ centralizes the part of this torus
of order prime to $p$, by commutation of disjoint normal
subgroups.

Suppose an element of $Y$ projects to a field power of order
$p$ on this side, so $s=u^p$ with $u$ odd. A power of
that element has field action by raising to $u$. On
eigenvalues, centralizing the indicated part requires
$(s-\sigma)_{p'}$ to divide $u-1$ or $u+1$. In fact
$$
              R=(u^p-\sigma)/(u-\sigma)
$$
is odd, with $R_p\le p$. If $p\nmid u-\sigma$ this follows
from reduction modulo $p$, and otherwise expanding
$(\sigma+(u-\sigma))^p$ gives valuation one for $R$.
Further $R>p$, since $R\ge (u^p-1)/(u+1)>p$ for
$u\ge3,p\ge3$. The last inequality holds at $u=p=3$
and the left side increases with $u$ and grows by more
than a factor of two with each increase of the exponent.
An odd prime divisor of $R$ different from $p$ cannot
divide $u-\sigma$ by substitution, or $u+\sigma$ by
reducing the numerator there. This is the required
contradiction.

Consequently $Y$ has only inner projections, since the
determinant group has order two. In the inner projective
centralizer of $j$ it projects into the preserving torus.
At $s=3$ and $s=9$ that torus has 2-power order, so the
projection there is trivial. This proves the first claim.

## 3. The action on an arbitrary chief section

Take $V=L/K$ as in §1 of characteristic $p$. The group
$C_L(j)$ maps onto $C_V(j)$ by odd lifting. Since $C_L(j)$
is normal in $D$, either $Y\le C_L(j)$ or
$[Y,C_L(j)]=1$ by minimality. In either case $Y$ centralizes
$C_V(j)$, in the first case since $V$ is abelian.

Let $\rho$ be the action on $V$, put $H=\rho(H_i)$,
$R=\rho(O_i)$, $X=\rho(j)$ and for $y\in Y$ put $c=\rho(y)$.
The normal $p$-subgroup $O_p(R)$ of $H$ is trivial by
irreducibility of $V$, using its nonzero fixed space. Put
$F=F(R)$, so $F$ has order prime to $p$. The group
$C_F(X)$ is normalized by $\rho(D)$ and contained in it,
since $C_{O_i}(j)$ maps onto $C_R(X)$. It therefore
centralizes $c$ by normality of $\rho(Y)$ in $\rho(D)$.
In particular $c$ fixes $C_F(X)$ and $C_V(X)$ pointwise.

We claim $[R,c]=1$. If $c$ acts nontrivially on $F$, it
moves a Sylow subgroup of $F$ in the sense of inducing a
nonidentity automorphism. Apply
[OddAxis §§2–3](OddAxis.md) starting at the smallest
$X,c$-invariant moved subgroup of this Sylow subgroup.
That argument uses only that $X$ and $c$ commute, $c$ has
$p$-power order, the Sylow prime is odd and different from
$p$, and $c$ centralizes the fixed groups on this Sylow
subgroup and on $V$. It does not require $c\in R$.
Consequently $[F,c]=1$. Thus $[R,c]\le C_R(F)\le F$ by
the Fitting centralizer theorem for the soluble group $R$.
Iteration of $a^c=a[a,c]$ for $a\in R$ gives
$[a,c]^{|c|}=1$ since $c$ fixes $F$, so $[R,c]=1$.

## 4. The active projective factor

The homomorphism $H_i\to H/R$ factors through $X_i$ modulo
its central involution since $i$ centralizes $O_i$.
The images of the two inner projective groups commute.
For $s\ge5$ such an image is trivial or isomorphic to
$\mathrm{PSL}_2(s)$. Assume that $y$ has a nonidentity
projection $t$ to a side with nontrivial image $M$. The
small field sizes excluded in §2 do not occur on this side.

In $H$ let $N$ be the preimage of $M$ modulo $R$. Since
$c$ centralizes $R$, the normal subgroup $N\cap C_H(R)$
of $H$ maps onto $M$. Indeed it contains $[N,c]$, whose
image is nontrivial by the noncentral action of $t$ and
the normal image must be all of $M$. It follows that
$J=N^{(\infty)}$ lies in $C_H(R)$, since the remaining
quotient is soluble. This perfect group has central odd
kernel over $M$. By the odd central kernel argument of
[Quaternion §2](../../B5/Quaternion.md), the kernel is
trivial since $s\ne9$. Equivalently one may first pull
back along $\mathrm{SL}_2(s)\to\mathrm{PSL}_2(s)$ and
apply the same argument to the last derived group. The
full pullback has central kernel of order two over $J$,
so its derived terminal group still covers $J$.

We have $J\simeq M$ normal in $H$. Let $a,b\in J$ induce
the actions on $J$ of $X,c$ respectively, by taking the
preimages of their coordinates on the side $M$. Thus $a$
is an involution, $b$ has order $p$, and they commute.
Write
$$
                      X=aX_0,\qquad c=bc_0.
$$
All four operators commute with one another, and $X_0,c_0$
centralize $J$. Here $X_0^2=1$ and $c_0^p=1$.

The space $U=C_V(X_0)$ is nonzero. Otherwise $X_0=-1$ is
a central involution of $H$ and still an involution modulo
the odd group $R$. But its image comes from the other
inner projective group, as $j$ is inner on both sides.
An image of a simple centreless projective group, or of
$A_4$ in the soluble case, has no central involution.
For $A_4$ its proper quotients have odd order.

On $U$ use the filtration by the successive kernels of
$(c_0-1)^d$. It is $J$-invariant and exhaustive. On each
successive quotient $X$ acts as $a$ and $c$ as $b$.
Since $c$ centralizes $C_V(X)$, $b$ fixes the positive
space of $a$ there by lifting with $(1+X)/2$. Now
[SimpleAxis §2](SimpleAxis.md) makes $J$ trivial on each
quotient, hence on $U$ by perfectness and the soluble
flag kernel. This gives $C_V(J)\ne0$, impossible since
$V$ is irreducible for $H$ and $J$ is a nonidentity normal
subgroup of this matrix group.

Thus every side to which $y$ projects nontrivially has
trivial image in $H/R$. The remaining coordinate at size
three is already trivial. Hence $c\in R$ and $c$ centralizes
$R$, so $c=1$ by $O_p(R)=1$. The asserted canonical lift
on a side killed modulo $R$ is itself killed on $V$ since
its image is perfect and contained in the soluble $R$.
This proves claims 2 and 3.

All subgroups used above are images, preimages and derived
terms of the given finite groups, apart from the indicated
central pullback of at most doubled order. Chief sections
are tested by bounded normal-subgroup searches. The two
module arguments are uniform over the finite fields in
Parts I and III.
