# Eliminating the moving spaces

Use [StrongLocal](StrongLocal.md) and [StrongOrbits](StrongOrbits.md).
In particular $L$ is the automizer of a strongly closed elementary
abelian subgroup $A$ of a Sylow 2-subgroup $P$ of $G$.

## 1. Transfer through point stabilizers

Suppose $\lambda:L\to C_2$ is a homomorphism whose restriction
to $N\cap H_a$, via the action on $A$, extends to $H_a$ for
all $a\in A^\#$. Then $\lambda=0$.

To prove this, take $x\in P$ and a conjugate $y\in P$ with
$|C_P(y)|$ largest. This centralizer is Sylow in $H_y$ by
conjugating a Sylow subgroup of $H_y$ into $P$. We may choose
$g$ with $x^g=y$ and $C_P(x)^g\le P$ by adjustment in $H_y$.
There exists $a\in C_A(x)^\#$ by parity. Then $a^g\in A^\#$
by strong closure, so choose $n\in N$ with $a^n=a^g$.
The element $gn^{-1}$ centralizes $a$, and $x,y^{n^{-1}}$
both belong to $N\cap H_a$. The extension of $\lambda$ gives
the same value on these elements, hence on $x,y$. Comparing
with the same $y$ gives constancy on all fusion classes in $P$.

Transfer from $P$ to $C_2$ via $\lambda$ now has restriction
$[G:P]\lambda$ on $P$. Indeed on each coset orbit the return
element is conjugate to the corresponding power, on which
the value is known. Simplicity and the odd index give zero,
and $P$ covers a Sylow subgroup of $L$.

Here is the extension test we use. Put $R_a$ equal to the
preimage in $H_a$ of the product of moving components of
$X_a$. Then $R_a$ is normal, and
$$
                  H_a=R_a (N\cap H_a)
$$
by StrongLocal (2) and Sylow adjustment over $U_a$. If
$\lambda$ vanishes on $R_a\cap N$, it extends by zero on
$R_a$. The kernel $U_a\cap N$ centralizes $A$ by coprimality
and normality of $U_a$.

If there are exactly two summands in StrongOrbits (1), take
$\lambda$ to be the permutation action on those two. This is
nonzero. An element of $R_a\cap N$ preserves each moving
component in $X_a$ individually, and so preserves its
nonzero intersection with $A$, lying in just one summand by
StrongOrbits §4. Even one such component suffices to rule out
interchange. In the absence of such a component the element
centralizes $A$. This proves the extension test and gives a
contradiction.

We will also need the variant when there is no moving component
at any $a$. Here $R_a=U_a$, so $L$ has no quotient of order
two. Moreover **two conjugate elements of $P$ have actions
conjugate in $L$**. Indeed in the preceding comparison write
$gn^{-1}=u h$ with $u\in U_a$, $h\in N\cap H_a$. In $X_a$
the action on the embedded copy of $A$ is then transported
by $h$, proving the assertion.

## 2. The common odd images

Assume there are at least three summands. We use the proof of
[ClosedMany §§3–5](../outer/ClosedMany.md), specifying the changes
required when $A$ is not central in $P$. The first change
concerns an odd normal subgroup $R$ of $C_{X_b}(x)$ for
$x,b\in A^\#$. It centralizes $D=O_2(X_b)$ even though $x$
need not do so.

Indeed $R$ centralizes $C_D(x)$ since they are normal and of
coprime orders. Put $D_1=C_D(R)$. If $D_1<D$, choose a nontrivial
coset $zD_1$ fixed by $x$ in $N_D(D_1)/D_1$. Write $z^x=zd$
with $d\in D_1$. Then $z^s z^{-1}$ is fixed by $x$ for all
$s\in R$, so belongs to $D_1$. Thus $zD_1$ is $R$-stable and
has an $R$-fixed representative by coprime fixed lifting on
$N_D(D_1)$ (Part I, Chapter 2). This is impossible, proving
the assertion.

All moving components now have trivial center by StrongOrbits.
The remaining action argument of
[ClosedCoordinates §5](../outer/ClosedCoordinates.md) applies:
the components fixed pointwise by $x$ are centralized by $R$,
and the nonzero inner labels on the other components generate
a normal elementary abelian subgroup of $C_{X_b}(x)$. Therefore
$R$ fixes each label individually and preserves its component.
Here even if $x$ has a coordinate in $D$ the labels are
intrinsic by their induced inner automorphisms. The individual
fixed-group and automorphism calculations there show that
$R$ centralizes all the components except possibly projective
ones of odd parameter greater than five with Sylow four.

In particular this applies to the image of $C_{U_x}(b)$ by
normality and fixed lifting. For an internal plane component
at $b$ use $c\in B_i^\#$ for its original summand $V_i$.
The action is supplied by $C_{U_x}(b,c)$ since $c$ acts
trivially on the target and the fibers are odd. At $c$ the
full component is centralized in the quotient, so the action
on the retained plane is trivial at $b$ by the common group.

## 3. Completion and the normalizers

For clarity we record the exact uses of ClosedMany. For a full
projective coordinate as in §2 the maps on $C_{U_x}(b)$ for
$b\in B_i^\#$ still coincide on simultaneous fixed groups by
StrongLocal §4. They are $A$-equivariant and $B_i$ acts trivially
on the target. Hence ClosedMany §3 gives the unique maps
$f_{x,i}$ on $U_x$ and
$$
       Y_x=\bigcap_i\ker f_{x,i},\qquad
       C_{Y_x}(b)\le Y_b,\qquad
       W=\langle Y_x:x\in A^\#\rangle\text{ odd}.
$$
As there, take $Y_x=U_x$ if there are no maps. The map extension
uses [WeakBalance (1)](WeakBalance.md) and the completion uses
[OddSpan](../../B4/OddSpan.md) on an eight. The argument for
each uses just the action of $A$ on the odd groups. The
resulting $W$ is normalized by $N$.

Every $C_G(B_i)$ preserves $W$ by ClosedMany §4. In detail,
for $b\in B_i^\#$ the $i$ coordinate is trivial there. For
each other coordinate $j$ choose $c\in(B_i\cap B_j)^\#$.
Fixing $V_j$ pointwise preserves the component at $c$,
since that component contains $V_j$ and distinct components
cannot meet it noncentrally. The kernel on $U_b$ is therefore
preserved by the decomposition $U_b=[U_b,c]C_{U_b}(c)$.
The generation in ClosedMany (6) then puts $U_x$ in the
normalizer at every point. Each moving component at $x$
centralizes some $B_i$ in the quotient, and its elements
therefore lift to $H_x\cap C_G(B_i)$ by parity in odd
fibers. Together with StrongLocal (2) this puts every
$H_x$ in the normalizer of $W$.

If $W\ne1$ the normalizer is proper. By ClosedCoordinates §6
the action of $L$ is then transitive on $A^\#$, contradicting
the invariant set of vectors supported on a single summand.
That argument uses only strong closure and control on $A$:
each conjugate of a nonidentity member of $A$ fixes a unique
coset since the normalizer contains $N$ and every $H_x$.
Two such involutions fixing different cosets have odd product.
Otherwise its involution power is the product of two commuting
such involutions, hence also lies in a conjugate of $A$ by
Sylow matching, and fixes both cosets.

For $W=1$, use exactly the terminal derived lifts $K_i$ of
ClosedMany §5 in $C_G(B_i)$, where $K_i$ covers the indicated
simple component simultaneously at all $b\in B_i^\#$. They
centralize $U_b$ there because they preserve each of the
values of $f_{b,j}$ by comparison at $c$ as above. The maps
are jointly injective. Thus each $K_i$ is also the terminal
derived lift in $H_b$, and the lifts commute pairwise by
comparison at a shared point followed by perfectness.

The second change concerns the normalizer of their product.
For $g\in C_G(B_i)$ and $b\in B_i^\#$ the images of $A,A^g$
both lie in
$$
              C_{D E(X_b)}(B_i)
$$
by StrongLocal (2). Inside this group match $A^g$ to $A$
by putting it in a Sylow subgroup through $A$ and using
strong closure. The adjustment preserves the indicated
component $J_i$ at $b$ because every component and $D$
normalize it. The adjusted element fixes $B_i$ pointwise
and normalizes $A$, so it preserves the unique moving
component whose intersection with $A$ is not contained in
$B_i$, namely $J_i$. Hence $g$ itself preserves that
component and its terminal derived lift. For every other
lift use the shared point as above. Thus all $C_G(B_i)$
normalize the product of the lifts.

This product is nontrivial and proper since it has several
commuting nonabelian factors normal in it. Its normalizer
contains $N$ and, by the same generation with $Y_x=1$,
every $H_x$. We obtain the same transitivity contradiction.
This proves that **there are no moving components at any
$a\in A^\#$**.

All the orbits in StrongOrbits and here can be formed on the
elements and subgroups of the given elementary section and
their action tables. The orders of $A$, $L$ and each image
used in the adjustments are bounded by the input group order.
No classification of linear groups with an irreducible action
containing an element of large odd order is required.
