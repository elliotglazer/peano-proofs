# The orthogonal recognition tests from a full 2-local

## H1. Reduction

Use the forms, points and notation of [Orthogonal, O1–O2](Orthogonal.md).
Let $G$ be nonabelian simple of characteristic two type, with connected
commuting graph on involutions. Suppose that **one full 2-local** $P$ is
isomorphic to the stabilizer of a singular point in one of
$$
                         O_8^-(q)',\qquad O_8^+(2)' .
$$
Here $q$ is a power of two, set equal to two in the plus case. In the
plus case suppose also that $N_G(S)\le P$ for $S$ a Sylow 2-subgroup
of $P$. Then $G$ is the indicated group, with the catalogue list and
prime parameters of O9. No Sylow hypothesis is needed in the minus
case. The proof supplies all the centralizer and fusion tests of O1,
allowing a change of the local chart in the binary plus case.

Write $k=\mathbf F_q$. On an even-dimensional nonsingular quadratic
space use $\Omega$ here for the isometries whose difference from the
identity has even rank. In dimensions six and eight under consideration
these are the derived groups by O2. We use the parity definition in
dimension four, by extending isometries by the identity on a hyperbolic
pair. In particular this definition does not require a perfection
claim in dimension four.

## H2. Two stabilizers within the local group

The additive $W$ is irreducible for $\Omega(W)$. In fact the singular
vectors span additively. With a hyperbolic pair split off, a vector
in the complement becomes singular after adding one first basis
vector and a suitable multiple of the second. The singular orbit thus
suffices. Any nonzero invariant group containing a nonsingular vector
also contains a nonzero singular one. Add a nonzero perpendicular
singular vector to the given vector and use transitivity on vectors of
that same norm, from O2. Such a singular vector exists even by taking a
perpendicular vector independent of the given vector and adjusting by
a multiple of the latter, since squaring is bijective.

The faithful action of $P/A$ on $A$ and irreducibility imply $O_2(P)=A$.
Indeed a normal 2-subgroup in $P/A$ has nonzero fixed vectors, hence
fixes everything. As $P=N_G(Y)$ for some nontrivial 2-group $Y$, it
follows that $Y\le A$ and by irreducibility $Y=A$. Thus $N_G(A)=P$.
We call the conjugates of $A$ points even before knowing any incidence
relations.

Choose $s=n_a$ with $Q(a)=1$. We have
$$
                  C_P(s)=A\rtimes\Omega(W)_a,\qquad
                  \Omega(W)_a\simeq\mathrm{Sp}_4(q).
$$
The scalar on $e$ must equal one by taking norms. On $a^\perp/ka$ the
stabilizer preserves the nonsingular alternating pairing. In the kernel
it fixes $a^\perp$ pointwise since adding a multiple of $a$ changes the
norm unless this multiple is zero. Hence its difference has rank at
most one, necessarily zero by parity. Every symplectic transvection
on the quotient lifts. For nonzero direction represented by $w$,
multiply the symmetry in $w+ca$ by the symmetry in $a$, choosing $c$
so $1/Q(w+ca)$ is the desired nonzero coefficient. These transvections
generate by the elementary symplectic argument of
[Classical, §§4–5](../../B7/Classical.md). They give an irreducible action
on the additive quotient since any nonzero vector can be taken to any
other via nonperpendicular steps. Thus $O_2(C_P(s))=A$. The 2-part of
its order is $q^{10}$, counting symplectic bases by choosing the two
successive pairs in $(q^4-1)q^3$ and $(q^2-1)q$ ways.

Apply [UnitaryCentral, C6](UnitaryCentral.md) with $L=C_G(s)$,
$U=A$. Its normalizer in $L$ is $C_P(s)$, so $O_2(L)\le A$. The
abelian group $A$ now centralizes $O_2(L)$, forcing $A=O_2(L)$ by
characteristic two. Thus $C_G(s)=C_P(s)$.

Take $t=n_v$ with $v$ nonzero singular, and write
$$
                W=kv\oplus Z\oplus kv',\qquad \beta(v,v')=1
$$
using a hyperbolic pair perpendicular to $Z$. Denote $n_{av+b+cv'}$
by $x(a,b,c)$ for $a,c\in k,\ b\in Z$. Write $m_d$ for the translation
on $W$ at $v$ of parameter $d\in Z$, extended identically on $e,f_0$.
Set
$$
 \begin{split}
 M&=C_P(t)=Q_0\rtimes(k^\times\times\Omega(Z)),\\
 Q_0&=A\rtimes\{m_d:d\in Z\},\\
 m_d x(a,b,c)m_d^{-1}&=x(a+\beta(d,b)+cQ(d),\, b+cd,\, c).
 \end{split}                                                         \tag{1}
$$
This follows from the same hyperbolic pair calculation as O2 inside
$W$. The scalar $\lambda$ on $e$ pairs with $\lambda^{-1}$ on $v$,
so scales $b,c,d$ by $\lambda,\lambda^2,\lambda^{-1}$ respectively.
The last factor acts on $b,d$ by its natural representation.

## H3. The four-space and the Sylow condition

For minus type identify $Z$ with the hermitian two-by-two matrices over
$\mathbf F_{q^2}$, with determinant norm. This is a hyperbolic pair
and the anisotropic norm plane. The group $\mathrm{SL}_2(q^2)$ acts
faithfully by $X\mapsto hX\bar h^t$, since the rank-one directions
$u\bar u^t$ detect the projective action on every line and a scalar
of determinant one is trivial. This group is perfect. Each elementary
addition is a commutator with a diagonal scaling having square different
from one, and additions generate by elimination. Hence it lies in
$\Omega(Z)$. The nonzero singular vectors number $(q-1)(q^2+1)$,
by the rank-one description and surjectivity of the norm. A fixed
one has $q^2$ singular partners paired to one by the hyperbolic pair
formula. The residual norm plane has $2(q+1)$ isometries since the
image of one can be normalized by a norm-one multiplier, leaving the
identity and conjugation by trace and norm. Thus halving the full
order by parity gives $q^2(q^4-1)$, exactly the order of the displayed
linear group. It is transitive on the nonzero singular vectors by
transport of $u$, and on vectors of each nonzero norm since diagonalizing
two nonsingular hermitian matrices of the same determinant gives a
congruence with multiplier of norm one on determinants. One can cancel
that determinant by a norm-one scaling on one orthogonal axis. Here
diagonalization uses a vector of nonzero norm, which exists by the
trace pairing on the off-diagonal entry if both diagonal entries vanish,
then its perpendicular and norm surjectivity.

In binary plus type the determinant on ordinary two-by-two matrices
models $Z$, and left and right $\mathrm{SL}_2(2)$ give
$\Omega(Z)\cong S_3\times S_3$. Indeed the elementary additions have
rank-two differences, the action of the product has trivial kernel,
and counting the nine nonzero singular vectors, four partners and two
residual plane isometries gives full order 72. The two nonzero norm
orbits, of sizes nine for norm zero and six for norm one, follow
directly by matrix rank. We will also use an orthogonal decomposition
into two anisotropic binary planes. Independent order-three rotations
on them lie in $\Omega(Z)$ by parity.

In both cases $\Omega(Z)$ thus acts irreducibly on the additive group,
by the singular-vector argument in H2. Consequently $Q_0=O_2(M)$ by
(1). Moreover
$$
                   |M|_2=q^{10}q^2=q^{12}=|P|_2 .
$$
For the last equality the singular orbit of $v$ in $W$ is odd by the
quadratic zero count of [LocalRanks, §3](../../B7/LocalRanks.md).
Comparing $C_P(s)=C_G(s)$ shows that $s,t$ are not conjugate. By
transitivity in O2, any member of $s^G$ lies in exactly one point,
and its centralizer normalizes that point.

Take $S$ Sylow at two in $M$, thus in $P$. In minus type we now prove
$N_G(S)\le P$. If a point $F\ne A$ lies normally in $S$, then
$K=A\cap F$ has only root elements off the identity by the uniqueness
just proved. Its additive span over $k$ is totally singular since sums
of its elements are singular. Thus $|K|\le q^2$. For the projection of
$F$ on $\Omega(W)$, all differences have image in this span because
$[F,A]\le K$. The projection to $k^\times$ is trivial. A difference
supported on a fixed totally singular plane has only one free parameter
by the rank-two calculation of O2, including the zero difference.
Indeed any nonidentity projection has even positive rank at most two
and the plane prescribes the image. Therefore $|F|\le q^3$, impossible.
Apply this to any image of $A$ by $N_G(S)$.

In both cases $N_G(S)\le P$ now holds, by hypothesis in plus type. By
the normalizer condition in a 2-group, $S$ is Sylow in $G$. In particular
$t$ is 2-central.

## H4. Recovering the root centralizer radical

We will use the following observation about distinct points $B,C$ with
$B\cap C=1$. There cannot be commuting nonidentity elements $u\in B$,
$y\in C$ such that $C_G(u)\le P_B$ and $C_G(y)\le P_C$, where
$P_B=N_G(B)$ and similarly for $C$. In fact $y\in P_B$ acts on $B$
with difference of rank two. It acts nontrivially since $C_{P_B}(B)=B$,
and the difference of an involution on the six-space has rank at most
three by square zero, and even by parity. Thus $|C_B(y)|=q^4$ and
likewise $|C_C(u)|=q^4$. Each of these two groups normalizes the
opposite point, so their commutators lie in $B\cap C=1$. Each nonidentity
member of $C_C(u)$ therefore acts on $B$ with the same four-dimensional
kernel of its difference, and the same image plane by self-adjointness.
The rank-two calculation in O2 permits at most $q$ actions including the
identity even when the plane is of the second type. This contradicts
faithfulness on $C_C(u)$.

Set $H=C_G(t)$ and $R=O_2(H)$. We have $R\le S\le M$, whence $R\le Q_0$
by normality in $M$. If $R\le A$ then $A$ centralizes $R$ and hence
$R=A$ by characteristic two, implying $H=M$ and $R=Q_0$, a contradiction.
Thus $R$ projects onto all the $m_d$ by irreducibility in H3.
Commuting with $A$ now gives
$$
                  A^-=\{x(a,b,0)\}\ \le [R,A]\le R
$$
by (1). Modulo $A^-$ we have the direct sum of the additive $c,d$
coordinates. Commuting with $\Omega(Z)$ gives the full $d$ summand
by irreducibility and nontriviality. The scalars $\lambda^2$ are all
nonzero field elements, so either $R=Q_0$ or
$$
          R=R_0=\{x(a,b,0)m_d:a\in k,\ b,d\in Z\}.
$$

Here $X=\{x(a,0,0):a\in k\}$ is the center of $R_0$, and on
$R_0/X=Z\oplus Z$ the square and commutator have formulas
$$
 (b,d)\longmapsto\beta(b,d),\qquad
 ((b,d),(b',d'))\longmapsto\beta(b,d')+\beta(b',d).
                                                                    \tag{2}
$$
Hence an elementary abelian subgroup of $R_0$ has size at most $q^5$
by the totally singular span of its image in the split eight-space.
An involution outside $R_0$ in $Q_0$ must have $d=0$ by the term $cd$
in (1). It lies in $A$ and has centralizer $A$ in $Q_0$. Thus $A$ is
the unique elementary abelian subgroup of size $q^6$ in $Q_0$.
If $R=Q_0$ it follows that $H=M$.

But $H=M$ would make each member of $t^G$ belong to a unique point,
by the same orbit adjustment as for $s$. All distinct points would
then have trivial intersection. There are at least two points by
simplicity. Since $t$ is 2-central, [T28, N1](../T28/Normalizer.md)
gives a connected commuting graph on $t^G$. Following a path between
different points contradicts the observation at the start of H4 at
the first change of point. Thus $H>M$ and $R=R_0$.

## H5. The family of singular four-spaces

The points $B$ containing $t$ form one $H$-orbit by the orbit
adjustment, with stabilizer $M$ at $A$. Put
$$
    U_B=B\cap R,\quad E_B=U_B/X,\quad D=H/R,\quad T_B=BR/R\le D .
$$
Indeed $U_A=A^-$ contains $X$ and has order $q^5$, so the same holds
at every $B$ since $X=Z(R)$. By (2) the image $E_B$ is a maximal
totally singular $k$-space of dimension four. Its additive image has
the size of its totally singular $k$-span and so equals that span.
On $E_A=Z\oplus0$ the vectors represented by members of $t^G$ away
from zero are precisely the nonzero singular vectors of $Z$ in its
original norm. This description transports under $H$, since the
elements of any one nonzero coset all have the same type. In particular
$E_B$ determines $B$ by the uniqueness of a point containing any of
the second-type representatives.

The action of $D$ on (2) is additive and faithful. In the kernel one
must stabilize $E_A$, hence belong to
$$
                     D_{E_A}=M/R=(k\rtimes k^\times)\times\Omega(Z),
$$
where the action is faithful directly by (1). In fact $T_A$ acts by
$(b,d)\mapsto (b+cd,d)$ for $c\in k$, the scalings are reciprocal on
the two coordinates and $\Omega(Z)$ acts diagonally. Every nonidentity
element of $T_B$ has difference with image and kernel $E_B$ by
conjugation, and $T_B$ is normal in $D_{E_B}$. Only additivity of the
ambient action is needed here.

We claim that distinct $E$'s have zero intersection. For $B\ne A$ let
$I=E_A\cap E_B$, regarded as a subspace of $Z$. Every nonzero member
has root type by uniqueness for $s$, so $I$ is totally singular for
the norm on $Z$. Its dimension $i$ is at most one in minus type, at
most two in plus type. The projection of $E_B$ on $d$ is $I^\perp$
by (2) and dimension, in particular it contains $I$. For any nontrivial
shear in $T_A$ the intersection of $E_B$ with its transform consists
precisely of the vectors in $E_B$ with $d\in I$. Its dimension is $2i$.
Thus $i=1$ would produce two distinct spaces meeting in dimension two,
impossible in minus type and reducing plus type to that case after a
conjugation.

For $i=2$ in binary plus type $T_A$ stabilizes $E_B$. The involutions
generating $T_A,T_B$ then commute, since $T_B$ is normal of order two in
the stabilizer. The centralizer of the generator of $T_A$ in $D$ is
$D_{E_A}$ by its difference kernel and normality. A Sylow 2-subgroup
there is elementary abelian of order eight by H3, and Sylow in $D$ by
the Sylow condition. Choose one $S_0$ containing both involutions.
Since they are conjugate in $D$, they are conjugate by $N_D(S_0)$.
Indeed both $S_0$ and its transported copy are Sylow in the centralizer
of the target involution, so adjust the transporter in that centralizer.
Lifting gives a normalizer of a Sylow 2-subgroup of $M$ in $G$, hence
one lying in $P$ by H3 and conjugacy in $P$. But it also centralizes
$t$, so lies in $M$ and fixes $T_A$. This is impossible since $E_B$
differs from $E_A$. The claim follows.

## H6. The transverse graphs in minus type

The spaces other than $E_A$ are graphs $b=F d$ for $k$-linear maps on
$Z$ with $\beta(Fd,d)=0$. Equivalently the pairing with $F$ is
alternating, in particular $F$ is self-adjoint. Two distinct such maps
in our family have invertible difference by H5. The family is nonempty
by H4, and invariant under adding $cI$ for any $c\in k$ by $T_A$.
There are at most $q^3$ graphs. The number of nonzero singular vectors
in (2) is $(q^4-1)(q^3+1)$ by counting first $d=0$ and then $d\ne0$.
Each space including $E_A$ accounts for $q^4-1$ distinct vectors.

In minus type the induced permutation action of
$L=\mathrm{SL}_2(q^2)$ on the graphs modulo scalar additions has degree
at most $q^2$. We prove it is trivial. Write $r=q^2\ge4$ and take
the upper unipotent subgroup $V$ of order $r$. If $V$ acts nontrivially,
all $r-1$ nontrivial sign characters occur in the rational permutation
module. Indeed the commuting involutions are simultaneously diagonalized
by successively splitting into their plus and minus spaces. The diagonal
torus acts transitively on nonzero binary linear forms on $V$, since a
nonidentity scaling fixes none by invertibility after subtracting one.
Thus the
module has dimension exactly $r$, with the fixed space of $V$ of
dimension one. It follows that $V$ is transitive and regular. Every
involution in $L$ is conjugate into $V$ by Sylow, so a point stabilizer
has odd order $r^2-1$.

Any nontrivial odd subgroup $J$ of $L$ is cyclic of order at most $r+1$.
On the projective line over $\mathbf F_{r^2}$ each nonidentity element
has exactly two fixed points, by diagonalization and determinant one.
A point stabilizer in $J$ is cyclic by taking the eigenvalue on the
line, whose kernel is unipotent. Count nonidentity fixed pairs across
orbits with nontrivial stabilizer orders $m_i$. This gives
$$
                    \sum_i(1-1/m_i)=2-2/|J| .
$$
Since each $m_i\ge3$, there are exactly two terms and each $m_i=|J|$.
Thus $J$ is cyclic. The eigenvalues for a generator are either in
$\mathbf F_r^\times$ or interchanged by $r$-power and reciprocal, proving
the bound. This contradicts $r^2-1>r+1$. Hence $V$ acts trivially and
its conjugates generate $L$.

For each $F$ now $hFh^{-1}-F$ is scalar for $h\in L$. The scalar
displacement is an additive homomorphism and is zero by perfection.
In the hermitian model $F$ must therefore be scalar. Indeed the
stabilizer of the matrix with first diagonal entry one and all else zero
fixes only its $k$-line. Its upper unipotents already force the second
diagonal entry zero by the off-diagonal change, and then the other two
entries off the diagonal zero by the trace pairing. Thus $F$ has this
singular vector as eigenvector, and by transitivity all the nonzero
singular vectors with the same eigenvalue. They span $Z$ by H2.
Consequently the family is exactly the $q$ scalar graphs.

## H7. The binary plus graphs and the chart ambiguity

We make the two anisotropic planes of H3 concrete. Identify $W$ with
the even subsets of eight letters modulo complementation, using symmetric
difference and norm half the weight modulo two. The radical of the dot
pairing on even vectors is spanned by the all-ones vector. The norm
descends and has 35 nonzero singular vectors, so this is the required
plus form by the count in [LocalRanks, §3](../../B7/LocalRanks.md).
We have $\Omega(W)=A_8$ in this representation. Permutations act
faithfully by the pairs, and transpositions have rank-one differences.
Moreover the full isometry group has order $35\cdot16\cdot72=40320$
by hyperbolic pairs and H3.

The vector $v$ gives a partition into two blocks of four. The space
$Z=v^\perp/kv$ is the orthogonal sum $Z_1\perp Z_2$ of the even subsets
in either block modulo the all-ones vector there, two anisotropic
planes. The subgroup of the stabilizer of $v$ acting trivially on $Z$
is the product of the two Klein fours of double transpositions within
the blocks. These act trivially and have the required order sixteen by
(1) on $W$. Thus this is exactly the group of $m_d$.

In this decomposition write
$$
                 F=\begin{pmatrix}aI&B\\B^\dagger&bI\end{pmatrix}
$$
by the alternating condition in H6, where the dagger means the adjoint
for the two alternating pairings. Conjugate $F$ by an order-three rotation
$j$ on the first plane. The difference has zero diagonal blocks, with
upper right block $(1+j)B$ and lower left its adjoint. Rank one for
$B$ gives a nonzero singular difference, impossible. If $B$ is invertible
then so is $(1+j)B$, which must preserve the alternating pairing in two
binary dimensions. Thus the difference squares to one. Adding the
identity gives a nonzero singular difference, again impossible since the
graph family admits this scalar shift. Hence $B=0$. The graphs are
either $0,I$ or $J,J+I$ where $J$ is the projection to the first plane,
since the two pairs cannot be mixed by invertibility of differences.

In the second case change the chart on $P=A\rtimes A_8$. Pick a letter
$p$ of the first block and let $e_p$ be its binary singleton. Use the
automorphism
$$
                 (x,h)\longmapsto (x+h e_p+e_p,h)
$$
with the even vector taken modulo complementation. This is involutory
and multiplicative by the addition rule for $h e_p+e_p$. It fixes $A$
pointwise. On $R/X$ it changes $(b,d)$ to $(b+Jd,d)$. Indeed
$d=m_d(v')+v'\pmod{kv}$ and $v'$ has odd weight on each block.
Within a block such a vector is a singleton modulo complementation, and
its difference under a fixed double transposition is independent of the
singleton modulo complementation. The first component of $d$ is thus
exactly the change in the formula. This reduces the second family to
the first with all named elements of $A$ unchanged. Hence in the new
chart the graphs are scalar in both cases.

## H8. Fusion and the conclusion

We have $[H:M]=q+1$. For every other point $B$ through $t$,
$$
        B\cap P=U_B=\{x(a,c d,0)m_d:a\in k,\ d\in Z\}
$$
for a scalar $c$ by H6–H7. Indeed $U_B\le R\le P$ and a nonidentity
member of $T_B$ cannot preserve $E_A$, since its difference has image
and kernel $E_B$ disjoint from $E_A$ off zero. For $d\ne0$ conjugation
by $x(0,0,c)$ changes the displayed member to $x(a',0,0)m_d$ for some
$a'$. This is the translation at $v$ with parameter $d+a'e$,
by the formula in O1. Thus its rank is two and its type depends exactly
on whether $Q(d)=0$.

This agrees with the $G$-classes measured using $B$. In fact
$\Omega(Z)\le M$ preserves the scalar graph and acts naturally on its
$d$ coordinate, also in the adjusted chart. It has the nonzero singular
orbit of size $(q-1)(q^2+1)$ in minus type. Each nonzero norm orbit
has size $q(q^2+1)$ by H3 and counting, strictly larger. The set of
nonzero vectors on the graph having root representatives has the
former size by transport from $E_A$, so is exactly the singular orbit.
In binary plus type the orbit sizes nine and six give the same conclusion
since this time the set must have size nine. The $d=0$ case is in $X$.
The description applies to any shared root of $A$ and $B$ by transitivity
in $P$, and at any point by transport of the chart.

Consider $y\in s^G\cap P$ outside $A$ and let $B$ be its unique point.
Its fixed space in $A$ has dimension four by the parity argument in H4,
hence contains a second-type element $u$ by the Witt index bound.
Now $C_G(u)\le P$ and $C_G(y)\le P_B$, so H4 forces $A\cap B\ne1$.
It follows that $y$ has the correct type by the preceding description.

Finally take $y\in t^G\cap P$ outside $A$. Again $C_A(y)$ has size $q^4$,
and it acts on the $q+1$ points containing $y$, so fixes one such point
$B$. A second-type $u\in C_A(y)$ thus belongs to $P_B$. Its unique
point is $A\ne B$, so the preceding paragraph with chart at $B$ shows
that $A\cap B\ne1$. We conclude that $y$ is a root element in the
chart at $A$. This proves the full fusion test. Now apply O1–O9.

All these reductions are bounded for $I\Sigma_1$. In addition to O9 the
only larger field for the orbit argument is $\mathbf F_{q^4}$, which
can be constructed by two quadratic steps, using $X^2+X+a$ for an
$a$ missed by the two-to-one additive map. For the sign characters one
may simply list the binary linear forms on $V$ and use the projections
$\sum_{v\in V}\chi(v)v/|V|$ on the permutation module. The numerators
have absolute entries bounded by $|V|$, the sum of projections is the
identity and different projections have zero product by cancellation
under a sign change. The fixed dimension is the orbit count directly
on permutation vectors. This gives the dimension argument with bounded
rational arithmetic. Other groups, their actions and any adjustments of
the chart use lists of the sizes in O9 and subspaces in dimension at
most eight. There is no recognition assumption on an unlisted section.
