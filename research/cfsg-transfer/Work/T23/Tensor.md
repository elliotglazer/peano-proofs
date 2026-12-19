# Two equal linear factors and the natural tensor

Use [E](Even.md) with $Y=N_H(U)$.
Suppose two of the simple factors have the same even field
size $q=2^d$ and are linear groups of dimension two, including
the even model at five. Then $d$ is odd and at least three
by the two Sylow normalizers and the first assertion of
[OddNormalizer](../../HighRank/three/OddNormalizer.md).
Write $F=\mathbf F_q$.

**Theorem T.** There is no binary submodule $D_0$ of
$A=\Omega_1 Z(U)$ for the lifted product in E on which those
two factors act by the tensor over $F$ of their natural
two-dimensional modules, with the remaining factors trivial.
Independent changes of field coordinates on the two factors
are allowed. This statement concerns an actual submodule.
It does not automatically apply to a subquotient.

Indeed such a submodule has Sylow-three kernel of rank one,
and strict displacement above rank by the translation costs
in §3 below. Apply [C, §2](Cost.md). Thus $C_G(Z_T)\not\le H$,
$J(T)\le U_*=\ker\sigma$ with $\sigma$ defined in §1,
$N_G(J(T))\le H$ and $T$ is Sylow in $G$.

## 1. The affine part

Realize $D_0$ as the space of polynomials
$$
                a+b x+c y+e xy,\qquad a,b,c,e\in F ,
$$
where $\sigma:T\to F^2$ is the projection to the two translation
groups, acting by shifts of $x,y$. Put $Z_0=F\cdot1\le Z_T$,
$D_2=F+Fx+Fy$. We list the centralizer tests used here.

* Both $F+Fx$ and $F+Fy$ have full normalizer in $H$.
  Each is preserved by one of the simple factors and by an
  independent three from the remaining rank of the product.
  The plane lifts through $U$ and the local containment applies.
* Each vector $a+b x+c y$ with $bc\ne0$ has centralizer in $H$.
  In the matrix model of the tensor its determinant is $bc$.
  The stabilizer of an invertible matrix in the two factors
  contains a diagonal copy of $\operatorname{SL}_2(q)$, by
  taking the inverse transpose conjugated via that matrix
  in the second factor. Again use the remaining independent
  three and lift the plane.
* For every nonzero $t\in F^2$, $C_G([D_0,t])\le H$.
  Indeed its displacement is the span over $F$ of the constants
  and one linear function, so one of the preceding tests applies.

Take $X$ minimal escaping over $T$ in $C_G(Z_T)$ by
[Primitive, §4](../../HighRank/three/Primitive.md).
Write $R=O_2(X)$ and $M=X\cap H$. We have $D_2\le R$.
Indeed each member changes $R$ by the central space $Z_0$
fixed pointwise by $X$. On $R/\Phi(R)$ its conjugates all
act trivially on the image of $Z_0$ and modulo that image.
This is a normal 2-group action, and the kernel of $X$ on
the Frattini quotient is a 2-group by $C_X(R)\le R$ and
the Frattini kernel test. Thus $D_2\le O_2(X)$.

## 2. A scalar forced by a crossing

Suppose $D_0\nleq R$. By
[III, the elementary pair lemma](../../RankTwo/06-fusion.tex#L215)
there is $g\in X$ with $\langle D_0,D_0^g\rangle$ not a 2-group.
Since $D_0\le Q=O_2(H)$ by characteristic two, $D_0\le O_2(M)$.
Thus $D_0^g\nleq H$ and $D_0\nleq H^g$.
Write a superscript $g$ on the transported groups and maps.
Put $D_1=D_0\cap R$ and $a=\dim D_0/D_1$, so $0<a\le d$.
The constants $Z_0$ and their $F$-coordinates are fixed by $g$.

The kernel of $\sigma$ on $D_2^g$ centralizes $D_0$.
It cannot contain either of the transported full axes of §1
or any vector with both transported linear coefficients nonzero,
since otherwise $D_0\le H^g$. Modulo constants it must therefore
lie properly in one axis. Indeed a subspace contained in the
union of two subspaces is contained in one of them. Thus
$\dim\sigma(D_2^g)>d$, and this image spans $F^2$ over $F$.
The reverse statement holds for $\sigma^g(D_2)$.

It follows that $C_{D_0^g}(D_2)=Z_0$ by the polynomial action.
The kernel of $\sigma$ on $D_1^g$ centralizes $D_2$, so it is
exactly $Z_0$. Thus $3d-a\le2d$, giving
$$
       a=d,\qquad D_1=D_2,\qquad
       \sigma(D_2^g)=F^2,\quad \sigma^g(D_2)=F^2 .                 \tag{T1}
$$

The group $D_2 D_2^g$ is normalized by $D_0,D_0^g$ because
the respective first differences lie in the respective
affine parts. Modulo $Z_0$ it is a direct sum of two spaces
$B=D_2/Z_0$ and $B'=D_2^g/Z_0$. Their commutator is the
perfect pairing into $F$ of linear functions with translation
parameters, by (T1). In fact this pairing is $F$-bilinear
for the two **original** field structures on $B,B'$.
Linearity in the first variable follows by the first action,
and in the second by the transported action with the same
coordinates on $Z_0$. Thus the displayed translation parameter
maps from either space to the dual of the other are $F$-linear.

The action of $D_0$ on this direct sum adds to the first
coordinate all alternating shears from the second. Indeed a
translation $(u,v)$ on $e xy$ gives the linear part
$e(vx+uy)$. The map is alternating relative to the pairing,
and as $e$ varies these are all alternating maps in dimension
two. The opposite statement holds for $D_0^g$. Choose dual
bases. The shears are the scalar multiples of the interchange
matrix in the two directions. After interchanging the two
entries in the second basis this is the action of the two
opposite translation groups of $\operatorname{SL}_2(F)$
on a pair of copies of its natural module. In particular
$\langle D_0,D_0^g\rangle$ contains an element $h$ inducing
on $B,B'$ the two scalars $\lambda,\lambda^{-1}$ respectively,
where $\lambda$ has prime order $p\mid q-1$. This follows
also by ordinary row reduction in the two-by-two matrices.
The element normalizes $D_2$ and $D_2^g$ and fixes $Z_0$
pointwise. It preserves the first full axis in $D_2$ and
hence belongs to $H$ by §1.

This is impossible, as follows. In the quotient $H/K$ its
conjugation on the two simple factors normalizes their full
translation groups and multiplies the two parameters by the
**same** scalar $\lambda^{-1}$, by the action on $B'$ and
(T1). Use consistent left conjugation for the operator $h$ and
these parameters. In a projective semilinear group an
automorphism normalizing the translations and acting on them
by a scalar is inner, given by an upper triangular matrix.
Indeed the field part would have to fix every element after
normalizing at one. The corresponding diagonal entries on
the natural fixed lines are the common square root of that
scalar, since a diagonal $(u,u^{-1})$ acts by $u^2$ on
translations. These statements are in the independently
chosen field coordinates, including the case of a field twist.
Choose $\tilde h\in Y$ over just this pair of inner
automorphisms in the lifted product, with trivial remaining
coordinates. On $Z_0$ it acts by $\lambda^{-1}$, the product
of the two fixed-line multipliers.

In $H$ the preimage of the common centralizer of the two
simple factors in $H/K$ has order prime to $p$. To see this
first take a plane at $p$ in the two split tori of the lifted
copy modulo $U$ and lift through $U$. Here $p\ne3$ since $d$
is odd. If $p\mid|K|$, the plane acting on $K$ has fixed
subgroup of order divisible by $p$ by orbit counting.
A $p$-element of order $p$ there enlarges the plane to a
triple, impossible. With $K$ now prime to $p$, a $p$-element
of order $p$ centralizing the two factors in $H/K$ would also
give a triple there, lifting through $K$ by Sylow projection.
This proves the assertion. But $h\tilde h^{-1}$ lies in
this preimage and induces an operator of order $p$ on $Z_0$.
This contradiction proves $D_0\le R$.

## 3. The span of the tensors and the second differences

Write
$$
             V=\langle D_0^X\rangle,\qquad V_2=\langle D_2^X\rangle .
$$
The group $V$ is elementary. For any two translates, both in
$R$, a member of the first in the kernel of the other
projection centralizes the second. Thus the displacement on
the first by the second is at most the rank of the first
image at the second label. But every nonzero projection costs
strictly more than its rank on the corresponding tensor.
Indeed an additive subgroup of $F^2$ spanning a line costs
$2d$ and has rank at most $d$. One spanning $F^2$ costs $3d$
and has rank at most $2d$. The two opposite inequalities force
zero images and commutation.

Since $J(T)=J(U_*)$ has normalizer in $H$, choose a largest
elementary $L$ of $T$ outside $R$. Put
$$
 B_0=L\cap R,\qquad j=r_2(L/B_0)>0,\qquad
 k=r_2(B_0/C_{B_0}(V)).
$$
Here $L\le U_*$ and $D_0\le L$. We have
$$
               d_V(L)\le k+j,\qquad d_{V_2}(B_0)\ge k .             \tag{T2}
$$
The first compares $L$ with $C_L(V)V$. For the second successively
kill the action of $B_0$ on each affine translate. At a given
step the common fixed space grows by at least the displacement
on that affine translate of the preceding kernel, since the
new kernel fixes the entire translate. A subgroup of translation
parameters spanning an $F$-space of dimension $h$ costs $dh$
on this affine part, at least its binary rank. The final kernel
centralizes $V$ since a translation fixing all the affine
functions is trivial.

If $\sigma(R)$ does not span $F^2$, choose $t\ne0$ spanning
a line containing it. Then $[D_0,t]$ centralizes $R$.
Its $X$-span in $\Omega_1 Z(R)$ has kernel in $M$ by §1.
Comparison with $(L\cap R)$ times that span gives an offender,
hence $LR=T$ by [RegularSigns, §1](../../HighRank/three/RegularSigns.md).
This is impossible since $\sigma(L)=0$. Thus $\sigma(R)$
spans $F^2$.

The second differences on $V$ define an $X$-equivariant
binary linear map to alternating forms on $R/\Phi(R)$ with
values in $Z_0=F$, by
$$
                 v\longmapsto ((r,s)\mapsto [[v,r],s]).
$$
Indeed on each tensor translate the value is its highest
coefficient times the determinant of the two corresponding
parameter vectors. The values multiply additively on $V$
and $X$ fixes $Z_0$ pointwise. Write $\mathcal D$ for the
image. It is a quotient of $V/V_2$ and $R$ acts trivially on it.

Suppose first that the action on $\mathcal D$ is by a 2-group.
Then $X$ fixes the original determinant since $T$ fixes it
and $T$ surjects onto every 2-group image. Its radical in
$R$ is $R_0=R\cap\ker\sigma$ by the spanning assertion.
Hence $R_0$ is normal in $X$. The action on $R/R_0$ is
trivial since $T$ is in the kernel and no proper normal
subgroup contains $T$ by the core calculation. Thus $R_0$
centralizes every tensor translate, $k=0$, and $[R,X]$
centralizes $V$. On $V$ there is exactly one simple factor
with action larger than a 2-group, by (T2) and RegularSigns,
§1, since $C_X(V)\le M$ by §1. Hence $LR=T$.
Each $r-1$ on $V$, $r\in R$, is now an $X$-endomorphism
with square zero. Its image cannot contain that active factor
since it is a quotient of $V$ by a submodule containing the
image. Thus $O^2(X)$ centralizes $[V,R]$ by triangularity.
Since $R$ projects onto the full translation pair by $LR=T$,
this puts $O^2(X)$ in $H$ by §1, impossible.

## 4. Contractions with moving labels

The action on $\mathcal D$ is therefore larger than a 2-group.
Using RegularSigns, §1 and (T2) gives
$$
       k+j\ge d_V(L)\ge d_{V_2}(L)+d_{\mathcal D}(L)\ge k+j .
$$
Thus $C_{V_2}(L)=C_{V_2}(B_0)$ and $d_{\mathcal D}(L)=j$.
The offender conclusion gives $LR=T$,
$X/R=\operatorname{SL}_2(2^j)$ and $M=N_X(T)$.
On the resulting $2^j+1$ labels the kernels $R_0^x$ are
well defined, since $M$ preserves the projection kernel in
$T$ by the normality of each simple factor in the quotient.
Choose any representatives for transporting the tensors.

At any point other than the original one, the transported
parameters of $B_0$ must span $F^2$ over $F$. Otherwise they
lie in a line, so the corresponding displacement of §1 is
centralized by $B_0$, hence by $L$ since it is in $V_2$.
This puts $L$ in the other label, impossible as it acts by
the full translations. Thus the kernel at each of these
points differs from the original one, which contains $B_0$.
All are distinct by double transitivity.

Restrict the first variable of the second difference map to
$B_0$. Each of the $2^j$ other determinants gives a nonzero
binary bilinear map with right radical the corresponding
$R_0^x$, by the spanning just proved. The maps are therefore
distinct and their binary span has dimension at least $j+1$.
This restriction kills both $V_2$ and $C_V(B_0)$. It follows
that $d_V(B_0)\ge d_{V_2}(B_0)+j+1\ge k+j+1$, contradicting
(T2).

This proof uses the contraction idea of
[ThreeSpace, §§3–4](../../HighRank/three/ThreeSpace.md).
Here the transported forms have values in a fixed additive
field of size $q$, and the kernels at a point are independent
of the particular field coordinates chosen there. No extension
of the translation projections to abelian quotients of $H$
has been assumed. The field arithmetic, generated subgroups,
pair search and form ranks are finite table calculations bounded
by the sets of subgroups, field matrices and maps between the
displayed spaces.
