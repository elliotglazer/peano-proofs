# Involutory automorphisms with a fixed group of rank one

## 1. Statement and a lift test

Let $M$ be finite quasisimple and put $S=M/Z(M)$. Suppose
$Z(M)$ has a unique involution $z$. Take an involution $x$ of
$\operatorname{Aut}(M)$. We also use $x$ for its action on $S$.
This action is faithful by perfectness and the central
displacement homomorphism.

Assume that $S$ is one of the following simple groups over an
odd parameter $q$.

* $\operatorname{PSL}_n(q)$ or $\operatorname{PSU}_n(q)$, $n\ge3$.
* $\operatorname{PSp}_n(q)$, $n\ge4$.
* A simple projective orthogonal group with $n\ge7$.

If $C_M(x)$ has $2$-rank one, then
$$
             S\simeq\operatorname{PSp}_4(q).
$$
In its symplectic coordinates $x$ is induced by a linear
similitude $A$ with
$$
          A^2=\lambda I,\qquad \lambda\notin(\mathbf F_q^\times)^2,
          \qquad (Au,Av)=\lambda(u,v).                       \tag{1}
$$
Two further conclusions are useful.

1. The action $x$ is **not a square** in $\operatorname{Aut}(M)$,
   or even in $\operatorname{Aut}(S)$.
2. There is a perfect subgroup $L\le C_M(x)$ whose image in
   $S$ is $\operatorname{PSL}_2(q^2)$ and in which $z$ is a
   square. Consequently any permutation of a pair induced by
   $C_M(x)$ is trivial on this entire perfect subgroup,
   including on the square root.

We use [Linear §1](../balance/Linear.md),
[Unitary §§1–3](../balance/Unitary.md),
[Symplectic §§1,5](../balance/Symplectic.md) and
[OrthogonalGeometry](../balance/OrthogonalGeometry.md)
for the automorphisms of the simple groups. In split dimension
eight the order-two action on the three families fixes a family.
Use it as the point family, by changing the identification of
$S$ by a triality if necessary. This transports the projection
from $M$ and needs no lift to $M$ of that change of coordinates.

Here is the lift test we will use repeatedly. Suppose there
is an $x$-invariant copy $J\simeq\mathrm{SL}_2(b)$ in $S$,
$b$ odd, possibly three. Choose an $x$-invariant Sylow
$2$-subgroup $P$ of $J$ by parity. It is generalized quaternion.
Indeed the sole involution of $J$ is $-I$ by diagonalization,
and its Sylow group is noncyclic by the quaternion eight in
[FourAxes §1](FourAxes.md). Use II.1. In the full preimage
$\hat P$ in $M$ the derived subgroup is cyclic and maps
isomorphically to $P'$. To see this lift its standard generators
to $r,s$ with
$$
     r^s=r^{-1}c,\qquad s^2=r^{m/2}d,\qquad c,d\in Z(M),
$$
where $m\ge4$ is the rotation order downstairs. Conjugating
the second equation by $s$ gives $r^m=c^{m/2}$. Thus
$[r,s]=r^{-2}c$ has order exactly $m/2$, by projection.
It generates $\hat P'$ since it is centralized by $r$, inverted
by $s$, and the other generators are central. The involution of
$\hat P'$ is fixed by $x$ and projects to $-I$ in $J$, hence
gives a four with $z$. In particular the test requires only
preservation of $J$, including when $x$ is nontrivial there.

## 2. Two-dimensional blocks

Use $k=\mathbf F_q$ except on a hermitian space, where the
matrix field is $k=\mathbf F_{q^2}$. In linear type a
decomposition into a plane and its nonzero complement invariant
under the inducing semilinear map supplies a supported special
linear group. On a unitary or symplectic space an invariant
nondegenerate plane and its perpendicular complement supply
respectively a special unitary or symplectic plane group.
All give the required actual $\mathrm{SL}_2(q)$ in $S$,
since the complement prevents loss of the central sign.
For the unitary plane one can take an alternating matrix
multiplied by a nonzero trace-zero scalar as a hermitian
matrix. Its determinant-one isometries have entries in the
fixed field by the alternating determinant identity.

For a nontrivial field involution $\sigma$ and a semilinear
map $A$ inducing $x$, the square is scalar with that scalar
fixed by $\sigma$ by commutation. Rescale by surjectivity
of the norm so that $A^2=1$. There is a basis of fixed
vectors over $k$, since $v+Av$ and $\alpha(v-Av)$ are fixed
for $\alpha^\sigma=-\alpha\ne0$, and together span all $v$.
In this basis $A$ acts as $\sigma$ on coefficients.

In particular the linear case admits the required decomposition.
In symplectic and orthogonal type the form in such a basis is a
scalar multiple of a matrix over the fixed field, since all
nonzero entries have the same ratio to their conjugates.
Choose a nondegenerate plane for the alternating form by a
symplectic basis. The orthogonal case will be used in §4.
On a hermitian space the only nontrivial involutory field
action is the conjugation in its definition. Its multiplier
belongs to the fixed field $ \mathbf F_q$ and has square one.
The matrix on the fixed space is symmetric over $\mathbf F_q$
for multiplier one, and a trace-zero scalar times an alternating
matrix over $\mathbf F_q$ for multiplier minus one. In either
case choose a nondegenerate plane in that space and extend
scalars.

In ordinary linear type an automorphism involving inverse
transpose has the form
$$
                         g\mapsto B(g^\sigma)^{-\mathsf T}B^{-1}.
$$
Here $\sigma^2=1$ and $B^{\sigma\mathsf T}$ is a scalar
multiple of $B$, by the square of this map and faithfulness
of projective changes of basis. Thus the duality is given by
a nondegenerate symmetric or alternating form when $\sigma=1$,
and by a hermitian form otherwise after scalar adjustment.
In the latter case the ratio has norm one, so the adjustment
exists by cyclicity of the units. Choose a nondegenerate plane
and its perpendicular complement. In an adapted basis the
adjoint inverse operation preserves the special linear group
supported on this plane, as required.

It remains in linear type to consider an ordinary linear map
with square $\lambda I$. The square polynomial is separable.
For a square $\lambda$ take two directions of an eigenbasis.
Otherwise decompose over $k[A]$, a quadratic field, and choose
one dimension over that field and a complement. Here $n$ is
even and at least four. In unitary type with $A$ linear and
multiplier $\nu\in\mathbf F_q^\times$, we have
$\lambda\bar\lambda=\nu^2$. The norm induces an isomorphism
of the two square class groups by cyclicity, so $\lambda$
is a square. Rescale $A$ to have square one. Its multiplier
is then $1$ or $-1$. In the first case the eigenspaces are
nondegenerate orthogonal summands and in the second they
are totally isotropic and perfectly paired. Choose two
orthogonal nonsingular basis vectors in the first case and a
dual pair in the second. This finishes both types.

## 3. Symplectic spaces and the genuine exception

Write $(\ ,\ )$ for the alternating form. Now $A$ is linear
with $A^2=\lambda I$ and multiplier $\nu=\pm\lambda$.
If $\lambda$ is a square, rescaling gives the same orthogonal
or paired decompositions as in the unitary calculation. Take
a symplectic plane in one eigenspace or a dual pair.

Suppose $\lambda$ is nonsquare. For $\nu=-\lambda$ the
form $(u,Av)$ is symmetric and nondegenerate, so by odd
characteristic there exists $u$ with $(u,Au)\ne0$.
The plane on $u,Au$ gives the test. Otherwise $A$ is
self-adjoint. Regard the space as a vector space over
$k'=k[A]$ of degree two over $k$. It carries a nondegenerate
alternating form $\beta$ over $k'$ specified by
$$
          \operatorname{Tr}_{k'/k}(c\,\beta(u,v))=(cu,v)
                         \qquad(c\in k').
$$
The trace pairing is nondegenerate, and self-adjointness of
all elements of $k'$ gives bilinearity and alternation.
Thus the $k'$-dimension is even. A symplectic plane for this
form supports $\mathrm{SL}_2(q^2)$ commuting with $A$. If
$n>4$ it has a nonzero complement and gives the lift test.

For $n=4$ this action is on the entire space, with image
$J=\operatorname{PSL}_2(q^2)$ in $S$. The multiplier of
a semilinear similitude modulo squares is a well-defined
homomorphism on $\operatorname{Aut}(S)$ since the matrix
field automorphisms preserve square class and projective
rescaling changes the multiplier by a square. Its value
on $x$ is nontrivial by (1). This gives the nonsquare
conclusion. Since $J\le C_S(x)$, the displacement on
its preimage in $M$ is a homomorphism to $Z(M)$.
The terminal derived subgroup $L$ of this preimage is
therefore fixed by $x$, and covers $J$ by perfectness.
Under the assumed rank one, its Sylow group is noncyclic
since it maps onto a Sylow subgroup of $J$ containing a
four. Hence it is generalized quaternion and its unique
involution is a square. This involution equals $z$, since
$z$ is central, fixed by $x$ and any other involution of
$C_M(x)$ would give a four.

This exception really occurs locally. On a $k'$-symplectic
plane take the alternating form over $k$ obtained by trace.
Take $A$ to be scalar by a square root in $k'$ of a
nonsquare $\lambda\in k^\times$. On $M=\mathrm{Sp}_4(q)$
its conjugation is an automorphism of order two, and
$C_M(x)=\mathrm{Sp}_2(q^2)$. Indeed a commuting transformation
is $k'$-linear and preserves the $k'$-form by the defining
trace identity. Conversely every such isometry commutes.
Thus the rank-one fixed group cannot just be excluded by
the local hypotheses.

## 4. Orthogonal spaces

It suffices to find an invariant split four-space $W$ such
that the inducing map preserves each of the two families
of totally singular planes of $W$. To check this assertion
write $W$ as the space of two by two matrices with determinant
form, up to scale. The maps by left and right special linear
multiplication give two individual subgroups isomorphic to
$\mathrm{SL}_2(q)$ supported on $W$. Both are in the derived
orthogonal group since they are generated by elements of odd
order and orthogonal abelianization has exponent two by
reflection generation. They project injectively because of
the nonzero perpendicular complement.

A linear similitude of $W$ preserving the two families is a
left and right multiplication. Indeed the families are the
rank-one planes with column or row direction fixed, since
the sum of two rank-one matrices with both directions
independent has rank two. Choose two independent column
and row directions. After left and right multiplications
the four coordinate matrices are each preserved up to
scalars. Their scalars form a rank-one two by two array
by applying the transformation to the all-ones matrix,
so diagonal multiplications suffice for the remainder.
Such a similitude normalizes both individual subgroups.
It has determinant equal to the square of its multiplier.
Transposition interchanges the families and has determinant
minus one and multiplier one. Thus equality of determinant
with multiplier squared is enough for the required test.

For semilinear $A$ use the fixed basis in §2. The quadratic
form descends up to scale, so we can choose a split four-space
over the fixed field, on which the field change preserves
the two families separately by the matrix description.
Here and below every nondegenerate space in dimension at
least five contains a split four-space. Indeed every ternary
form is isotropic by diagonalizing and intersecting two sets
of size $(q+1)/2$ in the equation $a x^2+b y^2=-c$, and
one splits off hyperbolic pairs.

Now let $A$ be linear of square $\lambda I$ with multiplier
$\nu=\pm\lambda$. For square $\lambda$ rescale to an isometry
or negative similitude of square one. In the negative case
take two dual pairs in the paired eigenspaces. The determinant
on them is one. In the isometry case use a split four-space
in an eigenspace of dimension at least five. If neither
eigenspace has this size, the two dimensions must be
$4,3$ or $4,4$ in some order. Take a hyperbolic plane
in each eigenspace. Again the determinant is one.

For nonsquare $\lambda$ and $\nu=\lambda$, repeat the trace
argument of §3 with a symmetric form over $k'$. The dimension
over $k'$ is at least four. Take a hyperbolic pair there.
It spans a split four-space over $k$ since either $k'$-line
is totally singular for the trace form. On this four-space
$A$ has determinant $(-\lambda)^2=\nu^2$.
Finally for nonsquare $\lambda$ and $\nu=-\lambda$, take
a nonsingular $u$. Then $u,Au$ are perpendicular since
$A$ is skew-adjoint, with diagonal norms proportional to
$1,-\lambda$. Repeat in the invariant perpendicular
complement. The sum of the two planes is split. For
example the binary form $x^2-\lambda y^2$ is a field norm
and can be multiplied by any nonzero scalar by a linear
change of variables. Hence the two planes can be identified
with opposite forms, giving a totally singular diagonal
plane. Again the determinant is $\lambda^2=\nu^2$.
This constructs the desired subgroup in every orthogonal
case and completes the proof.

All field changes use quadratic algebras over the fields of
the original spaces. No list of covering groups is needed.
The only search in a possibly larger central extension is
for a subgroup of the actual table of $M$ and lifts of two
elements of it. In particular the order bounds in
[FixedGeneration §9](FixedGeneration.md) suffice with the
same bounded subgroup and finite-matrix searches.
