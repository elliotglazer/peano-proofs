# Transfer from the extraspecial normalizer

## 1. Conclusion at degree ten

**Theorem T10.** A finite nonabelian simple $G$ subject
to the smaller-section hypotheses in §5 below cannot
have a standard component $L=A_{10}$ with centralizer
of $2$-rank one.

Indeed [Roots](Roots.md), [NonSplit](NonSplit.md)
and [SmallFusion](SmallFusion.md) leave a centralizer
of the form in [SmallInterchanges](SmallInterchanges.md).
In the inner case the natural double interchanges
there and [Overlap](Overlap.md) give the seven-letter
test, already excluded in [TenOuter §2](TenOuter.md).
In the split outer case use TO, TK in
[TenKernel](TenKernel.md), MX in [TenMixed](TenMixed.md)
and TF4 in [TenForm](TenForm.md). We now derive a
contradiction in that case.

Keep the notation
$$
  M=N_G(R),\quad Z=Z(R)=\langle u\rangle,\quad
  C=C_G(R)=Z\times O(C),\quad
  \mathcal V=R/Z,\quad X=M/(R C).
$$
Here $R$ is extraspecial of order $512$, and $X$
is the full semilinear isometry group on the
determinant space of two by two matrices over
$\mathbf F_4$. The binary square form is the
trace of the determinant. Write
$\Omega=\operatorname{SL}_2(4)\times\operatorname{SL}_2(4)$.
We have two homomorphisms on $X$ to $\mathbf F_2$,
the field action and the permutation of the two
families of singular lines over the four-element
field. Their sum, inflated to $M$, will be denoted
by $\lambda$.

## 2. The odd index

Take a Sylow $2$-subgroup $S$ of $M$. We prove that
$R$ is characteristic in $S$ by comparing with
any normal extraspecial subgroup $R_1$ of $S$ of
order $512$ with center $Z$. This condition on its
center is automatic for an automorphic image, since
$Z(S)=Z$. Indeed elements of the center centralize
$R$ and $C$ has only the indicated Sylow subgroup.

Write $D$ for the image of $R_1$ in $X$, an
elementary group of rank $d$. The intersection
$R\cap R_1$ projects to a subspace of $\mathcal V$
of dimension $8-d$: the kernel on $S$ is exactly
$R$, since $R C=R\times O(C)$. As commutators of
$R_1$ with this intersection lie in $Z$, we have
$$
                           \dim\mathcal V^D\ge8-d .              \tag{1}
$$
We recall the small fixed-space bounds needed for
this inequality.

* A nonidentity involution of $\Omega$ fixes a space
  of dimension two over $\mathbf F_4$, hence four
  over $\mathbf F_2$. For action on one side use
  the fixed line of a nonidentity unipotent matrix.
  With two active factors, fixed matrices are the
  intertwiners of two single Jordan blocks.
* A field-semilinear involution has fixed binary
  dimension four, spanning the whole space over
  $\mathbf F_4$, by the two-vector descent in
  [Triangle §8](Triangle.md). A nontrivial linear
  operation has fixed binary dimension at most six.
* If $D\le\Omega$, then $d\le4$. In the equality
  case $D$ is a product of two fours and the
  common fixed matrices have dimension at most
  one over $\mathbf F_4$. Their image is in the
  fixed line of one four and they kill the
  displacement line of the other.
* Otherwise $D\cap\Omega$ has rank at most two.
  An involution interchanging the two families
  interchanges the two simple factors and has
  diagonal centralizer in $\Omega$. A semilinear
  involution preserving the families acts by two
  transpositions on their parameter sets and
  has centralizer $S_3\times S_3$ in $\Omega$.
  Since $X/\Omega$ has rank two this still gives
  $d\le4$.

Now if $0<d\le3$ with $D\cap\Omega\ne1$,
the fixed dimension is at most four, violating
(1). With $D\cap\Omega=1$ one has $d\le2$.
For $d=2$ a semilinear operation occurs, and
for $d=1$ the upper bound six suffices.
For $d=4$ inside $\Omega$ the bound two
suffices. Outside $\Omega$ a semilinear involution
and a nontrivial linear operation both occur, so
the fixed dimension is strictly below four: a
nontrivial linear operation cannot fix a spanning
set of the whole space pointwise. This proves
$d=0$, hence $R_1=R$. Consequently $N_G(S)\le M$.
The normalizer condition proves $S$ Sylow in $G$,
so $[G:M]$ is odd.

## 3. The conjugates in the kernel

No conjugate $x$ of $t$ belongs to $R C$.
Such an involution would belong to $R$. Its center
$Z$ is excluded by the fusion of §2 of TenMixed.
For $x$ noncentral in $R$, the group $C_R(x)$
modulo $\langle x\rangle$ is extraspecial of order
$128$. Indeed $C_R(x)$ projects onto the orthogonal
hyperplane of $xZ$, with radical the line of $xZ$,
and the commutator pairing on the resulting
six-dimensional quotient is nondegenerate.
At $x$ the action of $C_R(x)$ on the ten letters
has kernel exactly $\langle x\rangle$, since
$C_G(x)/O(C_G(x))=2\times S_{10}$.

But an extraspecial group of order $128$ has no
faithful permutation representation of degree ten.
Choose a point moved by its central involution.
The point stabilizer injects into the elementary
quotient and is totally isotropic for commutators,
so has order at most eight. Its orbit has length
at least sixteen, a contradiction.

## 4. The two unwanted images

For $x\in t^G\cap M$ write $\xi$ for its image in
$X$. Then $\xi$ is a nonidentity involution.
Also $C_M(x)$ is solvable. Indeed it centralizes $u$
and at $x$ the involution $u$ acts by four or
three disjoint transpositions. This follows by
transporting the class table at $t$ in
[TenMixed §2](TenMixed.md), using that $u^G$
is distinct from the other two classes and that
every involution in the centralizer is conjugate
into the five-pair elementary group. The centralizers
on the ten letters are solvable in both cases,
using only groups on at most four pairs or four
spare letters. The odd kernel is solvable by I.
We also have
$$
                        |C_M(x)|_2\le |C_G(x)|_2=512 .           \tag{2}
$$

Suppose $\lambda(x)=0$. Either $\xi$ is in
$\Omega$ or it is semilinear interchanging the
two families. In both cases its fixed subspace
and displacement space on $\mathcal V$ are equal
of binary dimension four, by the first two
bounds of §2. We record the precise lifting
consequence:
$$
 \begin{aligned}
   [C_X(\xi):\text{image }C_M(x)]&\le2,\\
                  |C_M(x)|_2&\ge16\,|C_X(\xi)|_2 .             \tag{3}
 \end{aligned}
$$
For the proof first divide out $O(C)$. This does
not affect the image or the $2$-part of $C_M(x)$,
since fixed elements in the quotient lift after
adjustment by the odd kernel. The coset $xR$ over
$\xi$ contains at most two $R$-classes of involutions.
In fact $xr$ an involution implies $rZ$ fixed,
so we can conjugate by $R$ to remove it modulo
$Z$, using the displacement space. This leaves
$x$ or $xu$. The index in (3) is the size of the
orbit of this $R$-class under $C_X(\xi)$. The
preimage in $R$ of the fixed four-space has order
$32$ and its commutator map with $x$ has image in
$Z$. If the image is trivial then $|C_R(x)|=32$
and the index bound gives the second assertion.
Otherwise $|C_R(x)|=16$ but $x,xu$ are conjugate
under $R$, so the index is one. This proves (3)
in both cases.

If $\xi$ interchanges families its centralizer
contains a diagonal $A_5$. If it belongs to one
simple factor only, its centralizer contains the
other $A_5$. Either is impossible by solvability
and the first bound in (3), since the index-two
subgroup would still contain the perfect $A_5$.
For an involution in $\Omega$ with both factors
active the centralizer in $\Omega$ has order $16$.
Moreover the centralizer in $X$ maps onto both
binary parameters. To verify this, all such pairs
are conjugate in $\Omega$, as each factor has one
class of involutions. Thus applying field
conjugation or transpose can be corrected by
conjugacy under $\Omega$. We get
$|C_X(\xi)|_2=64$. Now (3) gives $|C_M(x)|_2\ge1024$,
contradicting (2).

We conclude that every $x\in t^G\cap M$ has
$\lambda(x)=1$. Transfer to $G$ at $t$ gives one
in $\mathbf F_2$ by the odd index and the fixed
coset formula of [I.2](../../OddOrder/02-solvable.tex).
This contradicts perfectness, proving T10.

## 5. Dependencies and boundary

The first smaller-section tests are Seven and Eight
in [TenOuter §1](TenOuter.md). The enlarged test in
[TenKernel §§6–7](TenKernel.md) uses only the actual
normal $A_8$, the fixed-group bounds and a conjugacy,
via the indicated matrix proofs,
[AlternatingTest §7](../outer/AlternatingTest.md)
and the conditional [sporadic tests](../balance/Normal.md).
The final extra input is
[TenLocal §§1–6](../balance/TenLocal.md) for the
specified smaller image at index nine. Its finite
tests and their source assumptions are separate
from the ordinary table assumptions. Thus the result
is conditional on the indicated smaller catalogue
and finite data hypotheses. No assumption about an
ambient sporadic group, its character table, or
its involution centralizers is used. In particular
the order $512$ and the field action were obtained
from the smaller data and the binary subgroups,
and the normalizer need not be the full centralizer
of $u$.

All linear operations after forming $R$ take place
on a space of $256$ vectors, and all other steps use
the bounded tables, maps and finite transfers of
[I.1–2](../../OddOrder/01-arithmetic.tex). The use
of the two possibilities in (3) matters. Taking
only a lower bound on the fixed subgroup in $R$
and separately allowing index two in the image
would lose the strict order contradiction.
