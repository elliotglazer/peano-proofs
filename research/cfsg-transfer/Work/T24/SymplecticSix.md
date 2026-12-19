# The six-dimensional symplectic point parabolic suffices

## S1. Theorem and the two local kernels

Let $G$ be nonabelian simple of characteristic two type with connected
commuting involutions. Let $q=2^f\ge4$. Assume a subgroup $P$ of $G$ is
isomorphic to the point stabilizer in $\mathrm{Sp}_6(q)$ and
$P=N_G(O_2(P))$. Then $G\cong\mathrm{Sp}_6(q)$ with tag-2 tuple
$(2,3,2,f)$. In particular there is no assumption about fusion inside $P$.
Sections S7–S8 strengthen the hypothesis to either one model centralizer
at a 2-central involution or one full 2-local of the indicated parabolic
type, with no condition on which 2-group it normalizes.

We first work with the stabilizer of a point in $\mathrm{Sp}_{2m}(q)$
for $m\ge3$, allowing $q=2$ for this step. Use [Polar, P1–P2](Polar.md).
The translations $U$ are elementary abelian: the addition law on $(a,c)$
has the extra central term $B(a,b)$, symmetric in the alternating case
in characteristic two and zero on the diagonal. They are self-centralizing
in $P$, since the action on $U/X$ of the pair scaling and the symplectic
group on $W$ is faithful. Here $X=T_e$ and $t=T_e(1)$. Write
$H=C_P(t)=U\rtimes\mathrm{Sp}(W)$, since pair scaling fixes $t$ only at
one. The module $U/X$ is irreducible as an additive module by transitivity
on its nonzero vectors. Consequently $O_2(P)=O_2(H)=U$ by the fixed-space
test on that module, and $Z(H)=X$.

Suppose $P=N_G(U)$. For $L=C_G(t)$ or $N_G(X)$ the normalizer of $U$
within $L$ is $H$ or $P$ respectively. By the normalizer observation
of [UnitaryCentral, C6](UnitaryCentral.md), $R=O_2(L)\le U$.
As $U$ centralizes $R$, characteristic two of $L$ gives $U\le R$.
Thus $L\le N_G(U)$, proving $C_G(t)=H$ and $N_G(X)=P$.

Distinct conjugates of $X$ intersect trivially, since $P$ is transitive
on $X^\#$ and every member has centralizer $H$. For $D=t^G$ we have
$D\cap P=D\cap H$, as $P/H$ has odd order. We will derive the second
test of P1.

## S2. Squares

No member of $D$ is a square in $G$. A square root of $t$ would belong
to $H$. For a symplectic matrix $g=1+N$ with $g^2=t$ one has
$N^2=t-1$ of rank one and $N^4=0$, so $N$ kills its invariant
one-dimensional image $\operatorname{im}N^2$ and $N^3=0$.
The adjoint of $N$ is $g^{-1}-1=N+N^2$. Thus
$B(v,N^2v)=B(Nv,Nv)=0$, impossible for a transvection.

Conversely every member of $U\setminus X$ is a square in $H$. We detail
this as well as two reusable matrix conventions. For a maximal totally
isotropic space $L$ through $e$ use coordinates $L$ and its hyperbolic
dual. A symmetric matrix $M$ on its basis labels the shear
$\left(\begin{smallmatrix}1&M\\0&1\end{smallmatrix}\right)$.
These shears form an additive elementary group $V$. A change of basis $d$
on $L$ with contragredient on the dual acts by $M\mapsto dMd^t$.
Write $i^2$ for $ii^t$ and $i*j$ for $ij^t+ji^t$ on column vectors.
Any member of $U\setminus X$ has a matrix
$a e^2+b(e*v)$ for independent $e,v\in L$ and $b\ne0$, by choosing
$L$ through its two image directions. For $a\ne0$ take
$d:v\mapsto v+(a/b)e$ fixing the other basis vectors and put
$M=(b^2/a)v^2$. The product of the shear $M$ and that change of basis
squares to the shear $M+dMd^t=a e^2+b(e*v)$. If $a=0$, use a third
basis vector $w$, change $w$ to $w+e$, and take $M=b(w*v)$.
All factors fix $e$. The same proof applies in each conjugate chart.

## S3. The common centralizer in dimension six

Henceforth $m=3$, $q\ge4$. Take $y\in(D\cap H)\setminus X$,
$H_y=C_G(y)$, $Y=Z(H_y)$, $U_y=O_2(H_y)$ and
$C=C_G(t,y)$. In the chart of $H_y$ one has $t\notin Y$ by the trivial
intersections of the conjugate centers. We may therefore compare both
orientations of the pair, in the very same $C$.

In the first chart, $y-1$ has totally isotropic image $E\le e^\perp$
and kernel $E^\perp$ by adjointness. Inside $\mathrm{Sp}_6$ the
stabilizer of $E$ acts on this difference by congruence on the
nonsingular symmetric matrix on $E$; this follows from the duality of
$E$ with the quotient by $E^\perp$. If $\dim E=1$, $y$ is an ordinary
transvection. When $\dim E=2$ and $e\in E$, in a basis $e,v$ the
second diagonal entry must be nonzero by S2. Changing $v$ by a multiple
of $e$ removes the off-diagonal entry. When $\dim E=2$ and $e\notin E$,
a nonalternating coefficient matrix is impossible: after a change of
basis on $E$ its form is
$\left(\begin{smallmatrix}a&b\\b&0\end{smallmatrix}\right)$, $ab\ne0$.
Indeed the square root of its diagonal quadratic function is a nonzero
linear form, giving the isotropic basis vector, and nonsingularity gives
the off-diagonal entry. The first square construction of S2 on those two
directions fixes $e$ and rules it out.

The possible shapes are consequently the following, with $L$ a maximal
totally isotropic three-space when $V$ occurs. Write $J$ for the ordinary
symplectic group on a two-space, isomorphic to $\mathrm{SL}_2(q)$.

| Case | $y$ as a shear in a suitable basis | $C$ | Order |
|---|---|---|---|
| A | $a e^2+c v^2$, $c\ne0$ | pointwise stabilizer of the two independent vectors $e,v$ | $q^8(q^2-1)$ |
| B | $a e^2+u*d$, $a$ arbitrary, basis $e,u,d$ | $V\rtimes J$ acting on $u,d$ | $q^7(q^2-1)$ |
| C | nonsingular three-by-three, distinguished vector not proportional to $e$ | $V\rtimes(\mathbf F_q,+)$ | $q^7$ |

Here and below letters labeling a case are distinct from $C$ denoting
the centralizer. We verify the table. In A preserving the matrix and
fixing $e$ forces $v$ fixed, since the coefficient $c$ is nonzero. This
also holds when $a=0$. In the decomposition by the plane $\langle e,v\rangle$,
a symplectic two-space and the dual plane, the flag kernel $Q$ has order
$q^7$. To see this write the matrices as
$$
        \begin{pmatrix}1&D&B_0\\0&1&J_0D^t\\0&0&1\end{pmatrix},
         \qquad B_0+B_0^t=D J_0 D^t
$$
where $J_0$ has ones on the antidiagonal and zero elsewhere.
There are four entries of $D$ and three free entries of $B_0$.
The quotient is the symplectic group of the middle block, of order
$q(q^2-1)$ by choosing a hyperbolic pair, and has trivial 2-core by
irreducibility. Thus $Q=O_2(C)$. The commutator on the $D$ parameters
is $D J_0 D'{}^t+D' J_0 D^t$. Its values generate exactly the one
alternating coefficient line, and any nonzero $D$ has nonzero pairing
with some $D'$ by taking one appropriate row. Thus
$$
                Z(Q)=\operatorname{Sym}_2,\qquad Q'=\operatorname{Alt}_2.
                                                                        \tag{3}
$$
In B with $a=0$ the plane $E=\langle u,d\rangle$ and $e$ are preserved,
and their direct sum is $L$. The alternating form on $E$ has stabilizer $J$.
The kernel on $L$ is exactly $V$ by the shear equations.

For a nonsingular three-by-three coefficient matrix $M$, use on $L=E$
the symmetric bilinear form $F$ with matrix $M^{-1}$. Its distinguished
vector $z$ satisfies $F(z,w)^2=F(w,w)$ for all $w$. It exists uniquely
by linearity of the square root in characteristic two. Its norm is one:
it is nonzero as an odd-dimensional alternating form is singular, and
if $F(z,z)=0$ the alternating plane $z^\perp$ would have radical of
dimension one, impossible. The equation at $z$ now gives one.
Thus $L=kz\perp z^\perp$ for $k=\mathbf F_q$, with a symplectic plane
as complement. Isometries are precisely the $J$ on the plane. If $e$
is on the first line this is B with $a\ne0$ after a hyperbolic choice
$u,d$ for the plane. Otherwise write $e=\alpha z+u$, $u\ne0$ in the
plane, and choose $d$ with $F(u,d)=1$. The extra condition of fixing $e$
reduces $J$ to $d\mapsto d+b u$, $b\in k$. This gives C. The kernel on
the three-space in both cases is $V$ of order $q^6$. Thus the orders
distinguish all three cases in a reverse chart as well.

## S4. The two-dimensional image in A cannot be mixed

In A the subgroup $Z(Q)$ of (3) contains $y$ and $X$. The chart at $y$
must again give A, so in that chart $y$ is a transvection along the first
basis direction of this same two-space shear group. Among the elements
of the coset $y Q'$ exactly **one** belongs to $D$. Indeed varying the
alternating coefficient adds a shear supported between that distinguished
direction and its partner. Every other element belongs to
$U_y\setminus Y$ and is a square by S2.

If $a\ne0$ in the original chart, every matrix on $e,v$ with diagonal
$a,c$ and off-diagonal entry $b$ satisfying $b^2\ne ac$ is conjugate
to $y$ by an element of $P$. Replace $v$ by $v+(b/c)e$ and scale $e$
independently so that its contribution to the first diagonal is
$a+b^2/c\ne0$. These operations extend contragrediently on the duals.
They give $q-1>1$ members of $D$ in the coset, a contradiction.
Thus only a genuine transvection can survive A.

## S5. Excluding B

Here $V=O_2(C)$ since $J$ has no normal 2-subgroup. It is therefore
the same in the reverse chart. In the current basis
$$
           Z(C)=\langle e^2,u*d\rangle_k,\qquad
           U\cap V=\langle e^2,e*u,e*d\rangle_k .
$$
Indeed the $J$ action on $V$ is faithful, its fixed space on the middle
symmetric two-by-two matrices is the alternating line (use both elementary
shears), and it has no fixed vector on the two cross terms with $e$.
Moreover $C'$ has zero $e^2$ coefficient on its intersection with $V$,
as this coefficient is a homomorphism on $C$ by the block action.
The same assertions in the reverse chart give
$$
          V_0:=U_y\cap V\triangleleft C,\qquad
          |V_0|=q^3,\qquad V_0\cap C'\cap Z(C)=1,\qquad Y\cap C'=1.
                                                                        \tag{4}
$$

For $M\in V_0$ write $\mu$ for its $d^2$ coefficient and $\sigma$ for
the $e*d$ coefficient. Taking the difference under $d\mapsto d+b u$
gives
$$
            w(b)=b^2\mu\,u^2+b\mu\,(u*d)+b\sigma\,(u*e)\in V_0\cap C'.
                                                                        \tag{5}
$$
If $\mu\ne0$, conjugate $w(1)$ by the scaling $u\mapsto s u$,
$d\mapsto s^{-1}d$, $s\ne0,1$, and add $w(s)$. The result is the
nonzero central element $(1+s)\mu(u*d)$, contradicting (4).
Thus every such $\mu$ is zero and likewise the $u^2$ coefficient by
exchanging $u,d$. Since $|V_0|> |Z(C)|$, some cross coefficient with
$e$ is nonzero. Arrange $\sigma\ne0$ by an exchange. Then $w(1)\ne0$
and $y+w(1)$ is conjugate to $y$ under $P$ by the change
$d\mapsto d+\sigma e$. But $w(1)\notin Y$ by (4), so $y+w(1)$ is in
$U_y\setminus Y$ and a square by S2. This excludes B. Addition of shears
here means their group product.

## S6. Excluding C

In the basis $z,u,d$ of S3 the matrix of $y$ is $z^2+u*d$ and $C/V$
acts by the shears $d\mapsto d+b u$. In this case $V$ is characteristic
in $C$: it is the unique abelian subgroup of order $q^6$. An abelian
subgroup not in $V$ meets $V$ in the fixed group of some nonzero shear
or a subgroup thereof. That fixed group has order $q^4$ by (5) with
$z$ in place of $e$, so the abelian group has order at most $q^5$.
Also
$$
                   C'=\langle u^2,u*d,u*z\rangle_k .
$$
Formula (5) gives this equality: with $\mu$ and $\sigma$ arbitrary,
two distinct nonzero values of $b$ separate the $u^2,u*d$ coordinates
by an invertible two-by-two coefficient matrix. In particular $y\notin C'$.
By the reverse chart $t\notin C'$ either, so in $e=\alpha z+u$ we
have $\alpha\ne0$; the same nonzero condition holds in the reverse chart.

In the basis $e,u,d$ replace $d$ by $d+\alpha^{-2}e$ to cancel the
$u*e$ term of $z^2$. In the resulting basis (using $d$ for the new
vector) the action is still $d\mapsto d+b u$, and
$$
                 y=a e^2+a u^2+u*d,\qquad a=\alpha^{-2}\ne0 .
$$
Now $V_0=U_y\cap V$ is again normal in $C$, $Y\cap C'=1$, and some
element of $V_0$ is moved by the shear group. For the last two statements
use the reverse chart: its distinguished transvection has a nonzero
coefficient along its own first square, and the cross term between its
first and last directions belongs to its translation group and moves.
Choose such a moved $M$ in the original coordinates. In (5),
$(\mu,\sigma)\ne(0,0)$. Choose $b\ne0$ such that
$$
                    1+b\mu\ne0,\qquad a+b^2\mu\ne0 .
$$
At most two of the $q-1\ge3$ choices fail. Then $w(b)\ne0$,
$w(b)\notin Y$, and $y+w(b)$ is conjugate to $y$ by an element of $P$.
Indeed scale $u$ to obtain the desired nonzero $u^2$ coefficient, then
scale $d$ and add a multiple of $e$ to it to obtain the two desired
cross coefficients. As in S5 this contradicts S2 in the chart at $y$.

Thus the only surviving possibility in $D\cap P$ is a transvection.
Apply [Polar, P1–P9](Polar.md). The full rank at the measured odd primes
dividing $q-1$ is three, with Part II at $q=4$ and Part I at $q\ge8$.
The indexed and arithmetic conclusions are those of P9. In the additional
arguments here $q\le n=|G|$ by $X$; all changes of basis and shear
choices use matrices of size at most six and lists over the same field.
The common centralizer, its two cores and its derived group are computed
inside the given table by bounded subgroup and commutator operations.
In particular the two orientations never identify arbitrary copies of
the elementary kernel. They coincide by the intrinsic descriptions
proved separately in S4–S6.

## S7. One 2-central involution centralizer also suffices

We now drop the whole point stabilizer from the assumptions. Keep
$q\ge4$ and the assumptions on $G$ of S1. Suppose a 2-central involution
$t$ has centralizer $H$ isomorphic to the transvection centralizer of
$\mathrm{Sp}_6(q)$. Again $G\cong\mathrm{Sp}_6(q)$.

Use the chart of S1, taking $t=T_e(1)$ by scaling $e$ since $Z(H)=X$.
Set $D=t^G$. A Sylow 2-subgroup $S$ of $H$ is Sylow in $G$. All
$z\in X^\#$ are nonsquares in $G$. Indeed $S$ is Sylow in $C_G(z)$
and a square root would be a 2-element conjugate into $S$ in that
centralizer, contrary to the symplectic calculation in S2. Conversely
$U\setminus X$ consists of squares in $H$. For later use,
$$
                 C_G(z)\le N_G(U)\le N_G(X)\quad(z\in X^\#).          \tag{6}
$$
In fact $O_2(C_G(z))\le S\le H$ and is normal in $H$, so is contained
in $U$. By characteristic two and commutativity of $U$ it equals $U$.
Now the square test on $U$ gives the second containment.

For $y\in (D\cap H)\setminus X$ we have $t\notin Z(C_G(y))$, since
otherwise $C_G(y)\le H$ and equality of orders would force $y\in X$.
Thus S3 applies to the same pair in both centralizer charts. Cases B
and C are impossible by S5–S6. Both conjugations used there fix $e$,
so belong to $H$ even under the weaker hypothesis. Such a $y$ exists by
[T28, N1](../T28/Normalizer.md). Indeed if $D\cap H\subseteq X$, all
its members would have centralizer $H$ by order, and connectivity would
put $D$ inside $X$, impossible as $D$ generates $G$.

### S7a. The one possible offset

For any occurrence of A, the first part of S4 still works. Exactly one
element of $yQ'$ lies in $D$, since the others are squares in the reverse
chart. By transitivity on nonzero residual vectors and the translation
formula, $H$ is transitive on all $v\in e^\perp\setminus\langle e\rangle$.
Hence for some $a\in k$ we have
$$
           (D\cap H)\setminus X
                =\{ T_e(a)T_v(1): v\in e^\perp\setminus\langle e\rangle\}.
                                                                        \tag{7}
$$
Indeed S3 gives a union of such sets by absorbing each nonzero $c$ in
the vector. If both $a,a'$ occur and differ, replace $v$ in the second
set by $v+s e$ with $s^2=a+a'$. This supplies two different elements of
$D$ in the same coset of the alternating coefficient line $Q'$ of (3).

The offset in (7) can be removed by a change of the **abstract**
centralizer chart. This point is needed since the stabilizer of $t$
cannot scale $e$ arbitrarily. If $a\ne0$, take any quadratic form $F$
with polar form $B$ and $F(e)=1/a$, by prescribing its values on a
basis. For every nonzero $v\in W$ take $s_v$ with
$s_v^2=a(1+F(v))$. The elements
$$
                      j_v=T_e(a)T_{v+s_v e}(1)
$$
are products of two orthogonal symmetries for $F$, since
$F(v+s_v e)=1$ and $F(\sqrt a\,e)=1$. Thus the subgroup $J$ they
generate preserves $F$, and every element $g$ of $J$ has even
$\operatorname{rank}(g-1)$ by the single-symmetry parity calculation
of [Types, §2](../../B7/Types.md). This calculation needs no generation
theorem for this orthogonal group.

Projection to $H/U=\mathrm{Sp}(W)$ sends these elements to $T_v(1)$
and is surjective by [Classical, §4](../../B7/Classical.md). Its kernel
on $J$ is trivial. A translation $n(b,d)$ preserving $F$ on $W$ must
have $b=0$, since adding $B(b,w)e$ to $w$ adds $B(b,w)^2/a$ to its
value. Testing $f_0$ now gives $d^2/a+d=0$, and the nonidentity
possibility $T_e(a)$ has odd difference rank. Thus $J$ is a complement
to $U$. The isomorphism of the original complement onto $J$ given by
the same projection extends by the identity on $U$ to an automorphism
of $H$. Indeed the two actions on $U$ agree because $U$ is abelian.
Under this automorphism the original single $H$-class of noncentral
transvections goes to the class in (7), by checking $T_v(1)$ for
$v\in W$. Invert that automorphism when identifying $H$ with the
model chart. It fixes $t$, and (7) now has $a=0$. Transport the amended
chart to all conjugate centralizers.

### S7b. All nonzero central parameters occur

Take $y\in (D\cap H)\setminus X$ and write $H_y=C_G(y)$,
$Y=Z(H_y)$, $U_y=O_2(H_y)$. In the two charts the common group
$Q=O_2(C_G(t,y))$ of S3 has center the symmetric plane shears and
derived group the alternating line. Let
$$
                 A=Z(Q)/Q',\quad E=XQ'/Q',\quad F_1=YQ'/Q'.
$$
These are intrinsic additive groups, with $|A|=q^2$ and
$|E|=|F_1|=q$. Both embeddings of $X,Y$ into $A$ are injective.
Also $yQ'\notin E$ by its second diagonal entry in the first chart.
Every coset outside $F_1$ in $A$ contains an element of $D$ by the
second chart. Indeed for any diagonal pair with second coordinate
nonzero, its coordinatewise square roots give a vector whose rank-one
symmetric square has those diagonal entries and is a noncentral
transvection.

Suppose $z\in X^\#\setminus D$. The other elements of $zQ'$ are
squares by S2, so this coset misses $D$ entirely. Hence $zQ'\in F_1$.
In the second chart with first vector the axis of $y$ and second vector
the axis of $t$, take the whole group of linear changes adding an
arbitrary multiple of the first vector to the second, extended by the
contragredient on the duals. These elements lie in $U_y$, normalize
$Q$, and fix $YQ'$ pointwise, as follows by multiplying the two-by-two
shear coefficients. Thus they centralize $z$, so normalize $X$ by (6).
On $A$ they preserve $E$. But on the diagonal pairs in this chart
their action is
$$
                       (u,v)\longmapsto (u+s^2v,v)\quad(s\in k).
$$
Every element outside $F_1$ has orbit of size $q$ avoiding zero.
There is an element of $E\setminus F_1$ by the equal orders and
$yQ'\notin E$. Such an orbit cannot fit in $E^\#$. This contradiction
proves $X^\#\subseteq D$.

Thus $Y^\#\subseteq D$ as well, and $Y\le H$ since $t\in H_y$.
All its nonidentity elements are transvections in the first chart.
They have the same axis, since the product of two commuting ones
with distinct axes has difference rank two. Their order gives
$Y=T_v$ for the axis $v$ of $y$. This proves all the point and
neighbor assertions of [Polar, P2](Polar.md) with pointwise charts.
Every member of $X^\#$ has centralizer $H$ by order. It determines
its point, the center of that centralizer. Its conjugacy class fills
$X^\#$, so $[N_G(X):H]=q-1$ with transitive action there.

### S7c. From the pointwise charts to the whole group

Use [Polar, P3–P8](Polar.md) with the adjustments in
[UnitaryCentral, C5](UnitaryCentral.md). We spell out why the
adjustments apply. The pointwise charts contain both $U$ and the
whole residual symplectic group, hence are transitive on neighbors
and on ordered nonorthogonal pairs of them, by extending a hyperbolic
pair and adjusting the two $e$ coefficients. All 2-elements in each
point stabilizer are in its pointwise chart since the index is odd.
For P4 use the rank-at-least-two part, and for P5 use the alternating
case. Thus no unitary rank-one result is required. P6 counts the full
opposite-pair stabilizer using the known full point-stabilizer order.
Its action on $X^\#$ is transitive via the torus of $\langle X,Y_0\rangle$
for an opposite $Y_0$. Consequently the pointwise chart $H$ is
transitive on opposites and its intersection with the stabilizer of
$Y_0$ has order $|\mathrm{Sp}(W)|$. After P5 normalization this
intersection contains all the residual transvections, so equals the
residual symplectic group. Use that group as the stabilizer when
labeling opposites by $H$ in P7. The projection of P7a can be taken
modulo the pointwise chart's intrinsic 2-core, with the line groups
mapping to the residual transvections exactly as in C5. Thus the swap
calculation and uniqueness of P7–P8 apply. The swap and $H$ generate
the full point stabilizer as well, by the same torus. This proves the
isomorphism and the indexed conclusion of S1. The extra chart change
and parity test use matrices of dimension six and finite lists of
subgroups inside $H$, with the same bounds over $I\Sigma_1$.

## S8. If the supplied parabolic is a full 2-local

Return to the assumption that $P$ is a model point stabilizer, now
only requiring $P=N_G(T)$ for some nontrivial 2-group $T$. This also
suffices for $\mathrm{Sp}_6(q)$, $q\ge4$, and for the point stabilizer
of $\mathrm{Sp}_8(2)$ with the last step by [Binary, B1](Binary.md).

We have $T\le U$. The irreducibility of $U/X$ and transitivity on
$X^\#$ leave only $T=X$, $T=U$, or an invariant complement.
A complement would be given by $n(v,c(v))$ for all $v\in W$ with
$c(v)$ constant on nonzero vectors by residual transitivity.
The equation $c(v+w)=c(v)+c(w)+B(v,w)$ is impossible on independent
pairs with varying pairing. Thus S1 handles $T=U$.

Suppose $T=X$. We give the Sylow detail needed to use (6). In an
ordered hyperbolic basis with first half $e,v,w,\ldots$, take $S$ the
symmetric shears extended by upper unitriangular changes on that half.
It has order $q^{m^2}$, the full 2-part by counting hyperbolic bases
successively, with $(q^{2i}-1)q^{2i-1}$ choices at remaining dimension
$2i$. Hence $S$ is Sylow in $P$ and in $H=C_P(t)$. Since $S$ contains
$U$, its center lies in $U$. The residual unitriangular group fixes on
$W$ only the line of $v$. Indeed diagonal symmetric shears eliminate
all dual coordinates and upper elementary changes eliminate all remaining
coordinates except the first residual one. Thus each central translation
outside $X$ has shear form $a e^2+b(e*v)$ with $b\ne0$. Both square
constructions of S2 now take place **inside $S$**, using the indicated
third basis vector $w$ when $a=0$. No element of $X^\#$ is such a square.
Therefore $X$ is characteristic in $S$ as the nonsquares of its center
together with the identity. So $N_G(S)\le N_G(X)=P$ and $S$ is Sylow in
$G$ by the normalizer condition.

As in (6), $O_2(C_G(t))\le S\le H$ is normal in $H$ and hence equals
$U$ by characteristic two. All nonidentity members of $X$ are nonsquares
in $G$ by the same Sylow argument. Hence $C_G(t)\le N_G(U)\le N_G(X)=P$.
This gives the centralizer required for S7 or B1.

For the two unitary families the same full 2-local assumption suffices
by [UnitaryCentral, C6](UnitaryCentral.md) and B1. Indeed $T\le U$,
and if $T$ maps onto $U/X$ then $U=TX$ gives $[T,T]=[U,U]=X$.
Otherwise $T\le X$ by irreducibility and $T=X$ by transitivity.
In this case $X=Z(U)$ is characteristic in $U$ so $N_G(U)\le P$
directly. All arguments use only subgroup masks, centralizers, and
the matrix and orbit bounds of [Polar, P9](Polar.md).
