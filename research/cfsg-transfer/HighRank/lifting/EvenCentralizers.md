# Inner involutions in the classical groups in characteristic two

## 1. The test

Let $J$ be a nonabelian simple projective classical group
in characteristic two. For every inner involution $e$,
$$
  O(C_J(e))=1,\qquad E(C_J(e))=1.                            \tag{1}
$$
In particular $C_J(e)$ has no canonical lift. This is
the fact used for test 4 of [MarkedPairs](MarkedPairs.md),
and also excludes any inner projection satisfying
[RootFrame (5)](RootFrame.md), by LocalTransfer (2)
with the remaining operators acting on $C_J(e)$.

Use the models of [Generators](../../B5/Generators.md),
[Orthogonal §§1–2](../../B5/Orthogonal.md) and
[Symplectic §5](../balance/Symplectic.md). In odd quadratic
dimension use the symplectic quotient. In even quadratic
dimension use the derived isometry group in the exterior
rows, so its dimension is at least eight. The projective
line has elementary abelian involution centralizer in this
characteristic by a direct two-by-two calculation. For
the small derived symplectic group identified with $A_6$
the centralizer is a group of order eight.

We prove that $C_J(e)$ has a normal 2-subgroup whose
centralizer contains no nonidentity element of odd order.
This gives (1), since the odd core and components centralize
every normal 2-subgroup. Work first in the natural group.
The scalar kernel is odd and each involution has a unique
involutory lift. Its centralizer covers the projective
centralizer, and the projective image of each 2-subgroup
is faithful. An element acting trivially on this image
centralizes the 2-subgroup, since displacement in the
scalar kernel is trivial for conjugate 2-elements differing
by scalars. Thus it suffices that each odd-order element
of the indicated centralizer upstairs be scalar. Odd
orders downstairs lift to odd orders here.

On the natural space $V$ write $e=1+N$ and set
$$
                 I=NV,\qquad K=\ker N .
$$
Thus $0\ne I\le K<V$. The full centralizer preserves
these spaces, and $N:V/K\to I$ is equivariant and
invertible. In a formed space use the alternating or
Hermitian form $B$, or the polar form of the nonsingular
quadratic form $Q$. We have $N$ self-adjoint since $e$
is an involutory isometry. Hence $K=I^\perp$.

In the linear case take all unitriangular additions
$V/I\to I$. They commute with $N$ and form a normal
2-subgroup of the centralizer. A centralizing matrix
acts on $V/I$ and $I$ by the same scalar since it
commutes with all rank-one maps between them. Its
scalar correction is unipotent, proving the assertion.

## 2. Totally singular image

Suppose the space is formed and $I$ totally singular.
This always includes the alternating and Hermitian cases.
Write $W=I^\perp/I$ with its nonsingular residual form.
Take as normal 2-subgroup those isometries in the natural
group inducing the identity on the three successive spaces
$I,W,V/I^\perp$. They centralize $e$ because $N$ factors
from the last to the first.

If $W\ne0$ this subgroup induces all maps $V/I^\perp\to W$
in the first off-diagonal block. In a quadratic space
take the operations
$$
 T_{u,w}:x\mapsto x+B(u,x)w+B(w,x)u+Q(w)B(u,x)u
                    \quad (u\in I,\ w\in I^\perp).           \tag{2}
$$
They lie in the derived group by Orthogonal §1 after
choosing a hyperbolic pair through $u\ne0$. A multiple
of $u$ added to $w$ has no effect. In a symplectic
space take the same formula omitting the last term.
In a Hermitian space take $B$ linear in the second
variable and replace $Q(w)$ by a scalar $d$ with
$d+\bar d=B(w,w)$, using trace surjectivity.
In each case substitution gives an isometry and its
off-diagonal map is $x\mapsto B(u,x)\bar w$ with $\bar w$
denoting here the class in $W$. These maps span all such
maps. Thus a centralizing matrix acts on $V/I^\perp$
and $W$ by a common scalar and on $I$ by that scalar
via $N$. The assertion follows as before.

When $W=0$ write $d=\dim I$. In the symplectic case
the central additions $V/I\to I$ include all the
transvections $x\mapsto x+B(u,x)u$ for $u\in I$.
In the Hermitian case the same maps are unitary and
have determinant one. Centralizing them preserves each
line of $I$, hence acts by a scalar on $I$ and by
the same scalar on $V/I$ via $N$. In the quadratic
case the maps (2) for independent $u,w\in I$ have
displacement image exactly $\langle u,w\rangle$.
Here $d\ge4$, so preservation of all these planes
implies preservation of every line by intersection.
This proves the same conclusion.

## 3. The nonsingular values on the image

It remains to consider the quadratic case with
$Q|_I\ne0$. Then
$$
       I_0=\{u\in I:Q(u)=0\}
$$
is a hyperplane, since the square root of this
restriction is linear. In particular it is preserved
by the centralizer. We have $I_0\ne0$. Indeed if
$I=\langle v\rangle$ with $Q(v)\ne0$, the isometry
is the symmetry $x\mapsto x+B(v,x)v/Q(v)$, which
does not belong to the derived isometry group.

Here is a parity proof of this last point. Pass if
necessary to the quadratic field extension to split
the whole space. In dimension $2d$ consider the graph
of totally singular $d$-spaces, adjacent for intersection
of dimension $d-1$. It is connected. To approach one
space $Y$ from another $X$, choose $y\in Y-X$, and
adjoin $y$ to the hyperplane $X\cap y^\perp$, retaining
$X\cap Y$. This strictly increases the dimension of
intersection with $Y$. For any adjacent pair with common
hyperplane $D$, exactly one of the two has intersection
dimension with $Y$ one greater than $\dim(Y\cap D)$.
Indeed $Y\cap D^\perp$ projects to a singular line in
the hyperbolic plane $D^\perp/D$, by
$\dim(Y\cap D^\perp)=1+\dim(Y\cap D)$. The two spaces
give precisely the two singular lines. Thus intersection
parity with $Y$ gives the bipartition of a connected
graph. A symmetry takes every vertex to a neighbor,
since a nonsingular vector cannot be perpendicular to
the entire vertex. It interchanges the two parts,
whereas the derived group preserves them.

Use the normal 2-subgroup of the centralizer inducing
identity on all three factors of the flag
$I_0\le I_0^\perp$. It contains every (2) with
$u\in I_0$, $w\in K$. Indeed $e$ fixes both vectors,
so commutes with (2). The induced maps
$$
              V/I_0^\perp\longrightarrow K/I_0
$$
again span the whole space of such maps. Thus the
centralizing matrix acts on both spaces by one scalar.
Its action on $I_0$ is inverse scalar by duality.
Choose $v\in I$ of nonzero norm. Its class in $K/I_0$
has a well-defined nonzero norm, so this scalar squares
to one and is one. It follows that the matrix acts
unipotently on $K$ and hence on $I$. Via $N$ it acts
unipotently also on $V/K$. An odd-order such matrix
is identity. This completes the proof.

All spaces, maps and isometries are over the given
finite fields except for one quadratic extension in
the parity argument. Its paths have length bounded
by half the dimension. The subgroup and scalar
arguments use the list bounds of I.1–3.
