# Five-dimensional unitary recognition from a single centralizer

## C1. Stronger theorem

Let $q=2^f\ge2$ and $K=\mathrm{PSU}_5(q)$. Let $G$ be a nonabelian
simple group of characteristic two type with connected involution graph.
It suffices that **one 2-central involution $t$ have abstract centralizer
isomorphic to the centralizer in $K$ of a transvection**. Then
$G\cong K$, giving tag 2 at $(1,4,2,f)$. No fusion or normalizer
hypothesis is imposed. A 2-central involution means one lying in the
center of a Sylow 2-subgroup of $G$.

We prove this by strengthening the hypotheses-to-chart argument of
[Polar](Polar.md). The proof also gives the following variant. In the
notation of its P1–P2 for $K$, the single assumption
$P=N_G(U)$ isomorphic to the model point parabolic, with $U$ its flag
kernel, suffices without either test 1 or test 2. Section C6 gives this
reduction.

## C2. The given centralizer and its flag kernel

Use the coordinates of [P1–P2](Polar.md). Put $H=C_G(t)$ and
$X=T_e$. In the given model for $H$, $H=U\rtimes M_1$ where $M_1$
consists of the blocks of $M_0$ with $\lambda\bar\lambda=1$.
On $U/X$ the blocks act by $a\mapsto\bar\lambda h a$ for $h$ the
middle unitary block, as is seen by applying the conjugate to $f_0$.
The action is faithful modulo the projective scalars. It contains
$\mathrm{SU}(W)$ on the unitary three-space $W$ and is irreducible
even as an additive action. Indeed a nonzero invariant additive group
contains a nonzero singular vector by taking a difference under a
transvection with nonzero pairing. It then contains every singular
vector by P2, and these span additively. A normal 2-subgroup of the
acting group has a nonzero fixed space by counting orbits, and must
therefore be trivial. Thus $O_2(H)=U$. The commutator pairing on $U/X$
has value $B(a,b)+B(b,a)$ in $X$; its radical is zero by the trace map.
Consequently $C_H(U)=Z(U)=X=Z(H)$, and $t$ is a nonidentity member of $X$.
Scale the representative for $e$ to arrange $t=T_e(1)$.

Write $D=t^G$. For $y\in D\cap H$ with $y\notin X$ we have $t\in H_y=C_G(y)$
and $t\notin Z(H_y)$. Indeed otherwise $H_y\le H$ and equality of orders
gives equality, forcing $y\in Z(H)$. We compare the exact same group
$C=C_G(t,y)$ in the charts $H$ and $H_y$.

## C3. Sylow subgroups rule out extra fusion

Lift all 2-subgroups uniquely as in P1. In the first chart $y=1+N$,
$N^2=0$. Since $y$ is its own inverse the difference is self-adjoint,
so its image is totally singular of dimension one or two. In dimension
one it is a transvection with axis different from $e$ and perpendicular to
$e$. In dimension two the image lies in $e^\perp$ and contains $e$
since dimension three is impossible for a totally singular subspace.
In either case let $L$ be the singular plane spanned by $e$ and the
other axis, or the whole image in the rank-two case. The common
centralizer preserves $L$ and $e$.

In the basis of $L$, then a perpendicular residual unit vector, then dual
isotropic vectors, take the flag kernel
$$
 R=\left\{\begin{pmatrix} I_2&a&B_0\\0&1&a^\dagger\\0&0&I_2\end{pmatrix}:
           a\in k^2,\quad B_0+B_0^\dagger=aa^\dagger\right\},
       \qquad k=\mathbf F_{q^2},
$$
where $\dagger$ means conjugate transpose. These are precisely the
block unitriangular isometries by multiplying with the pairing matrix.
Their order is $q^8$, by the surjective trace on the diagonal and free
choice of one off-diagonal entry. The map to $a$ has central kernel the
hermitian two-by-two matrices in the top right block. Commutators there
are $ab^\dagger+ba^\dagger$, so the kernel is the entire center by
choosing a scalar multiple of a nonzero $a$ with multiplier of nonzero
trace. Squares are $aa^\dagger$, of rank at most one.

In these coordinates $t$ and $y$ are central members of $R$, represented
by their top right blocks. This follows from image in $L$ and kernel
containing $L^\perp$. The first has coefficient one on the first diagonal
and zero elsewhere. Write the second as
$$
                     J=\begin{pmatrix}u&b\\ \bar b&v\end{pmatrix}.
$$
The only possible extra Sylow factor of $C$ is the group of shears on
$L$ with matrices $d(c)=I+c E_{12}$, acting contragrediently on the
dual. Indeed the subgroup on $L$ is upper triangular, the residual scalar
and both diagonal entries have odd order, and the kernel on these
diagonals modulo $R$ is exactly such a shear group. Its test for centralizing
$y$ is $d(c)Jd(c)^\dagger=J$. Projective centralization gives actual
centralization on involution lifts. Thus:

* If $v\ne0$, the off-diagonal equation forces $c=0$ and $R$ is Sylow
  in $C$. This includes the rank-one case since the axis then differs
  from $e$.
* If $v=0$, then $b\ne0$ since $y\notin X$, and $y$ has rank-two
  difference. The remaining equation is $c\bar b+b\bar c=0$,
  giving $c\in b\mathbf F_q$. A Sylow subgroup is
  $S=R\rtimes\{d(c):c\in b\mathbf F_q\}$ of order $q^9$.

In the first case $t$ is a square in a Sylow subgroup of $C$. This is
also true for the distinguished central transvection in the chart at $y$
when the common Sylow order is $q^8$. Since $y$ is central in $C$,
conjugating Sylow subgroups shows $y$ is a square in $R$. Thus it cannot
have rank-two difference. In the second case the image of $S'$ on the
parameter $a$ is exactly $k e_1$, the span of the differences of the shear
action. Here $S'\le R$, and the commutator formula yields
$$
                            S''=X.
$$
In detail the coefficients on $e_1$ in the first derived group run through
all of $k$, and their pairwise commutators fill the first diagonal
$\mathbf F_q$ by trace. Consequently the second derived subgroup of
**every** Sylow subgroup of $C$ is $X$, since $C$ centralizes $X$.
The chart at $y$ has the same Sylow order and gives $S''=Z(H_y)$.
This is impossible since $y\notin X$. We have proved that every member
of $D\cap H$ is a transvection. The proof is symmetric and applies in
every conjugate chart.

## C4. Recovering the points and their whole transvection groups

The graph on $D$ is connected by [T28, N1](../T28/Normalizer.md) and
2-centrality. Some neighbor of $t$ lies outside $X$. Otherwise conjugation
inside the class and connectivity would give $D\subseteq X$: for
$d\in D\cap X$ one has $C_G(d)=H$ by the centralizer orders, hence
the same neighborhood. But $D$ generates the simple nonabelian group.
Choose such a neighbor $y$ with axis $v$. Then
$$
                        Z(C_G(t,y))= X\times T_v.                     \tag{1}
$$
To check this use the basis $e,v$ for $L$ in C3. The common centralizer
consists of $R$ and the diagonal operations scaling $e,v$ independently
by norm-one scalars $\alpha,\beta$ and their dual vectors by the same
scalars, with residual scalar $(\alpha\beta)^{-2}$. Indeed an element
centralizing both transvections preserves each axis. The action of
the diagonal on the column $a$ is by the ratios of the first two
scalars to the residual one, hence faithful modulo the projective
kernel. Thus the center is in $Z(R)$ and consists of diagonal hermitian
matrices by invariance under the independent scalars. This proves (1).

All of $T_v^\#$ lies in $D$, since $H$ is transitive on noncentral
transvections by the residual special unitary group and the flag kernel
as in P2. In the chart at $y$, equation (1) instead decomposes the
same center as $Z(H_y)\times T'$ for the group $T'$ on the axis of $t$.
By C3 every member of $T_v^\#$ belongs to one of these two factors,
as a diagonal hermitian matrix with both entries nonzero has rank two.
A subgroup in the union of two subgroups lies in one of them (multiply
a member exclusive to each otherwise). Since $y$ is not in $T'$, this
gives $T_v=Z(H_y)$ by order. Interchanging the charts gives $X=T'$.
In particular **every member of $X^\#$ is in $D$** and has centralizer
$H$.

We now have points the conjugates of $X$, distinct ones intersecting
trivially since a member of $D$ determines the center of its centralizer.
For each point $Z$ write $H_Z$ for its pointwise centralizer and $P_Z$
for its normalizer. Then $[P_Z:H_Z]=q-1$, since the action on $Z^\#$
is transitive by conjugacy and the stabilizer of each element is $H_Z$.
These are the same indices as for the model. The charts currently identify
$H_Z$, and we need no identification of $P_Z$ as an abstract group.

## C5. Applying the geometric proof with pointwise charts

Here are the details of every adjustment to [P2–P8](Polar.md).

1. The point and neighborhood statements use $H_X=H$. A commuting member of
   $D$ gives the whole neighboring point in $H_X$ by C4. The transitivity on
   neighbors and ordered nonorthogonal pairs in P2–P3 uses only $U$ and
   the residual special unitary group, already in $H_X$. An isometry matching
   normalized hyperbolic pairs in the residual three-space can correct its
   determinant on the remaining unit line. Every 2-element in $P_Z$ belongs
   to $H_Z$ by the odd index. The intrinsic lines use only commuting points.
2. In [U1–U3](UnitaryFive.md) the torus $E$ is in $H_X\cap H_Z$ since it
   centralizes both points pointwise. All the matrix computations are
   inside these two charts. More precisely the products of the two
   transvection groups still give Sylow subgroups in $C_G(E)\cap P_X$
   and $C_G(E)\cap P_Z$, since the latter stabilizers differ from their
   intersections with the pointwise charts by odd indices. The possible
   exchange in U2 is reduced to a 2-element fixing a point and hence in
   its pointwise chart. In U3 conjugating to a Sylow subgroup within a
   point stabilizer still preserves the point as a set, as required.
   The two exchanges of singular axes in the final paragraph of U3 act as
   the identity on the perpendicular pair, so they are in the indicated
   pointwise charts. This establishes the same quadrangle.
3. The order-$q^3$ subgroup of P4 is a 2-group, hence belongs to $H_X$.
   The projection and the whole section argument in P4–P5 therefore apply,
   using $U$ for the final adjustment. In P6 first count the full
   stabilizer $P_X\cap P_Y$ of the opposite pair. It is transitive on the
   common neighbors by their transvections. The order of the triple
   stabilizer is the same as in the model by transitivity on ordered
   nonorthogonal neighbors in a pointwise chart and the known size
   $|P_Z|=(q-1)|H_Z|$. Thus $|P_X\cap P_Y|=|M_0|$ as before. Its action
   on $X^\#$ is transitive by the diagonal torus in
   $\langle X,Y\rangle=\mathrm{SL}_2(q)$, acting by all nonzero squares.
   Consequently $H_X$ is transitive on opposites, and
   $|H_X\cap P_Y|=|M_1|$.
4. In the $H_X$ chart this last intersection preserves the normalized
   common neighbors, hence lies in $X\times M_1$ and intersects $X$
   trivially by the opposite-pair calculation. Its graph homomorphism
   $M_1\to X$ kills all transvections on $W$ as well as all odd-order
   elements. At $q=2$ P6 proves it trivial. For $q>2$ the quotient
   of $M_1$ by the image of $\mathrm{SU}(W)$ has odd order by the scalar
   on $e$. The special unitary three-group is perfect here. Indeed in
   a hyperbolic pair and perpendicular unit coordinate its opposite flag
   kernels generate by [Types, §5](../../B7/Types.md). Pair scaling by
   $s,s^{-1}$ with $s\in\mathbf F_q\setminus\{0,1\}$ acts on the additive
   parameter and its central coordinate by $s$ and $s^2$. Their nonzero
   differences put the whole kernel into the derived group, and likewise
   for the opposite kernel. Thus $H_X\cap P_Y=M_1$.
5. Index opposite points by $H_X/M_1$ in P7. Projection on the line
   $XV$ modulo $V$ can equivalently be defined by taking images in
   $H_V/O_2(H_V)$. Indeed every root group on that line lies in $H_V$
   and its image is given by the transvection modulo the $V$ axis, with
   identity scalar on that axis. The map to that quotient is injective
   on $X$ and every such image lies in the image of $X$. Thus P7a is
   intrinsic under chart changes without assuming the full stabilizer
   has been identified. The special isometries used in (2) there and all
   the products of P7b lie in the pointwise charts wherever computed.
   This verifies the same exchange $w$ and the adjacency and uniqueness
   proofs of P7–P8.
6. Finally $\langle H_X,w\rangle$ contains $\langle X,Y\rangle$, whose
   diagonal torus realizes the full index $q-1$ on $X^\#$. Thus it contains
   $P_X$, and the corresponding statement holds for the model. The
   transitivity and faithful action in P8 now give the same isomorphism.
   The parameter and certificate proofs are exactly P9.

The comparisons involved only finite matrix groups, the two Sylow
possibilities of C3, and the common centralizer as a subgroup of the input
table. In particular $q\le |H|$ and all the bounds of P9 apply. This proves
the first claim of C1 over $I\Sigma_1$.

## C6. A full 2-local as alternative input

Suppose now that $P=N_G(U)$ is given as in the second claim of C1, with
its parabolic chart. Set $t=T_e(1)$ and write $H_0=C_P(t)$, a group of
the form in C2 with $Z(H_0)=X$ and $O_2(H_0)=U$. Also $O_2(P)=U$,
since the same faithful irreducible module argument applies.

Here is a useful general observation. If $U$ is a 2-subgroup of $L$
such that $O_2(N_L(U))=U$, then $O_2(L)\le U$. In fact set $R=O_2(L)$.
If $U<RU$ then $N_{RU}(U)=U(R\cap N_L(U))>U$ by the normalizer
condition in a 2-group, but $R\cap N_L(U)$ is a normal 2-subgroup of
$N_L(U)$. This is impossible.

Apply the observation to $L=N_G(X)$ and $L=C_G(t)$ in turn. The two
normalizers of $U$ within these groups are $P,H_0$ respectively.
In either case $R=O_2(L)\le U$ is normal in $H_0$. It cannot lie in
$X$ since $U$ would then centralize it, contradicting characteristic
two of the full 2-local $L$. By C2 its image on $U/X$ is all of that
additive group. Therefore $U=RX$ and $X=[U,U]=[R,R]\le R$ by the
commutator formula of C2. We get $R=U$ and $L\le N_G(U)=P$ in both
cases. Thus $N_G(X)=P$ and $C_G(t)=H_0$.

For $S$ Sylow at two in $P$, $Z(S)=X$ by C2 since $S$ centralizes
$X$ and contains $U$. Its normalizer is contained in $P$, so $S$ is
Sylow in $G$. This gives 2-centrality and all hypotheses of C1.
This proof uses neither a maximal-subgroup assumption on $P$ nor an
initial Sylow hypothesis on $U$ or $P$.
