# Semidihedral triangle groups

Use the six actual planes of [LineTori](LineTori.md).
Write
$$
      \epsilon=-\delta,\qquad a=r-\epsilon=2n,\qquad
      m=(r+\epsilon)_2 .
$$
Let $L_j$ be the determinant-one group in dimension
$j$ over $\mathbb F_r$ for $\epsilon=1$ and the
determinant-one unitary group for the identity
Hermitian form over $\mathbb F_{r^2}$ for $\epsilon=-1$.
In the latter sign a hyperbolic basis with Gram matrix
a trace-zero scalar times the alternating two by two
matrix identifies $L_2$ with $\operatorname{SL}_2(r)$,
as in [quaternion/18 §1](../quaternion/18-models.md).
The possible determinants in the full group form
a cyclic group $T_1$ of order $a$.

**Theorem LT.** For each three distinct indices, the
three corresponding plane groups generate a copy of
$L_3$. They can be identified there with the three
coordinate plane groups, their tori with the
corresponding diagonal groups, and their centers
with the three sign changes on pairs of axes.

We give the reductions explicitly because the Sylow
group and determinant of the involutions differ from
those in [quaternion/21](../quaternion/21-triangles.md).

## 1. Selecting the three planes

In a fixed triangle write $F_z,F_v,F_w$ for its
three planes, and $F_h^*$ for the opposite of $F_h$.
They are indexed by the three involutions of $E_0$.
Their exchanges induce $S_3$ on $B_z,B_v,B_w$
modulo $T$ by LineTori §4. An exchange in $F_h$
fixes $B_h$ pointwise and generates the stabilizer
of $h$ modulo $T$. Thus the identifications between
the three cyclic groups of odd order $n$ by transport
are unambiguous. Use them to form
$$
                    \Omega=\{(b,b,b)\}\le T_o .
$$
It is fixed pointwise by the exchanges in the triangle.
Its action on $F_h$ lies in the preserving projective
torus, inverted by the exchange there. Hence the
action on $F_h$ is trivial by oddness. On $F_h^*$
it is faithful, since the kernel on both planes
inside $T_o$ is $B_h$, disjoint from this diagonal.
In particular the action there is nontrivial since
$n\ge3$.

Let
$$
             L=\langle F_z,F_v,F_w\rangle,\qquad
             M=C_G(\Omega).
$$
Then $L\le M$. At $z$ the group $M\cap H_z$ preserves
the two planes individually by the two actions just
found. Its projectively linear action on $F_z^*$
centralizing the odd torus of order $n$ belongs to
the full preserving torus of order $2n$. Indeed
the nonidentity odd element has two distinct eigenlines
and inversion would change it. The full action there
lies in its semilinear normalizer, which is soluble
by the cyclic field group and the two eigenlines.
Thus
$$
          (M\cap H_z)/F_z\text{ is soluble},\qquad
                        |M\cap H_z|_2\le4m .                    \tag{1}
$$
For solubility also use that the outer group on the
first plane is abelian and the common kernel is
$B_z\langle z\rangle$. For the bound remove the
odd field projections. The two linear actions have
two-parts at most $2m$ and $2$. In their respective
ambient groups the signs are surjective and must
match, dividing the product bound by two. The kernel
has two-part two.

## 2. A semidihedral Sylow group

The subgroup $F_z\langle v\rangle$ lies in $L$, and
its projective action on the plane $F_z$ is the full
$\operatorname{PGL}_2(r)$ with kernel $\langle z\rangle$.
In fact $v$ acts by a nonsquare determinant involution
and is the center of $F_v$. Take a Sylow two-group
of the projective action containing that involution.
It is dihedral of order $2m$, with cyclic rotations
of order $m$. To see this use a torus of order
$r-\delta$ and its interchanging involution, then
Sylow conjugacy. A generator of the two-primary
rotations has nonsquare determinant, and the
half-turn has square determinant since $4\mid m$.
Thus the image of $v$ is a reflection.

Choose an adjacent reflection of square determinant
in that dihedral group, so their product generates
the rotations. Its lift $b$ in $F_z$ has square $z$
since the only involution in $\operatorname{SL}_2(r)$
is its central sign. For $c=vb$ we have
$$
                |c|=2m,\quad c^m=z,\quad
                       c^v=z c^{-1}=c^{m-1}.                  \tag{2}
$$
Indeed $c^{m/2}$ lifts the half-turn and belongs to
$F_z$ because $m/2$ is even. Its square is $z$.
Now $v^2=1$ and $b^2=z$ give the claimed action.
Thus $\langle c,v\rangle$ is semidihedral of order
$4m$. It has unique central involution $z$. Its
normalizer in $M$ is contained in $M\cap H_z$,
so (1) and normalizer growth in a larger two-group
show it is Sylow in $M$ and in $L$.

## 3. Removing the odd kernel

Put $O=O(L)$. In $C_L(z)$ the subgroup $C_O(z)$
centralizes $F_z$ since the two are normal and
their intersection is trivial. On the opposite
plane its action centralizes the odd subgroup
induced by $\Omega$. It thus normalizes the linear
preserving torus there and fixes that torus's
unique involution, the action of $v$. On the first
plane the action of $v$ is unchanged as well. Hence
conjugation under $C_O(z)$ changes $v$ by at most
an element of $B_z\langle z\rangle$. This group
is centralized by $v$ by LineTori §1. The only
possible involutions in that coset are $v,zv$,
and an odd group fixing $z$ cannot interchange
them. Thus $C_O(z)=C_O(E_0)$, and the same holds
for $v,w$. Coprime generation by the centralizers
of these three involutions gives $O=C_O(E_0)$.
The three plane groups therefore all centralize
$O$, giving $O\le Z(L)$.

Every nonidentity normal subgroup of $L/O$ has even
order, hence meets the center of its Sylow two-group
nontrivially by the class equation applied to the
normal intersection. It contains the image of $z$
and by exchange those of $v,w$. At each plane the
other letters induce nontrivial automorphisms of its
simple projective quotient. Commutators with the
plane therefore meet the plane noncentrally, forcing
containment of that entire quasisimple group. This
proves that $L/O$ is nonabelian simple and $O=Z(L)$.

The centralizer of $zO$ in $L/O$ is $C_L(z)/O$ by
the central odd kernel. Its terminal derived group
is the image of $F_z$ by (1). Apply
[IV.22, f22:identify](../../FinalRank/22-catalogue.tex)
using (2). The degree-eleven permutation case has
soluble involution centralizer $\operatorname{GL}_2(3)$,
as do the field-three alternatives. They are impossible
since $F_z$ is perfect and nontrivial. In the other
cases the terminal derived subgroup of the displayed
centralizer is the special linear plane group. Indeed
the scalar denominator of odd order divides three,
so misses its central sign, and the determinant gives
an abelian quotient. Comparison of the strictly
increasing orders $r(r^2-1)$ identifies the field
as $\mathbb F_r$. The semidihedral congruence gives
the sign $\epsilon=-\delta$. We have proved
$$
                         L/O\cong L_3/Z(L_3).                   \tag{3}
$$

The center of $L_3$ is scalar of order $(3,a)$,
as is seen by the plane groups. Lift $E_0$ through
that center by its Sylow two-group. Its two generators
are simultaneously diagonalizable with eigenvalues
$\pm1$. Their determinant-one sign changes fill the
four diagonal signs in three coordinates. The three
common eigenlines are orthogonal and nondegenerate
in the unitary case, hence can be normalized. For
each of the three nonidentity signs the terminal
derived subgroup of its projective centralizer is
exactly the determinant-one group on the two equal
negative coordinates. This realizes the three
specified planes and labels in (3), with their
tori $R_{F_h}$ the diagonals on the corresponding
planes. Their projections there are injective.

## 4. The central extension

We check the central lift of (3). This is the transfer
argument of quaternion/21 §4 with $a_2=2$. Set
$$
                    R=R_{F_z}R_{F_v}.
$$
It is abelian of order $a^2$ and $C_G(R)=T$ by
LineTori §3. Consequently $O\le T$ and every prime
dividing $O$ divides $a$. The possible difference in
the two-parts of the diagonal torus has no effect on
these odd primes.

For an exchange $s\in F_z$ and $b\in R_{F_v}$,
$b^{-1}b^s$ belongs to $F_z$ since $b$ normalizes
that plane. It belongs to $T$ by transport, hence
to $T\cap F_z=R_{F_z}$. Thus $R$ contains $R_{F_w}$
as well and is normalized by all three exchanges.
Choose exchanges in two planes corresponding to
signed coordinate interchanges in (3), and let $u$
be their product. Then $u^3\in O$, since its image
is a signed three-cycle of determinant one. Modulo
the two-primary subgroup of $R$, the exchanges
are involutions, so $u$ is conjugate there to
its inverse. Since $u^3$ is central of odd order,
this implies $u^3=1$.

The determinant-one group has order
$r^3(r^2-1)(r^3-\epsilon)$ by counting bases,
using the norm counts in quaternion/21 §4 in
the unitary case. For each odd prime $\ell\mid a$
the quotient of this order by $a^2$ has $\ell$-part
one except when $\ell=3$, in which case it is three.
Indeed $r^2+\epsilon r+1\equiv3\bmod\ell$ and it
is $3\bmod9$ if $3\mid a$. The projection of $R$
is the full projective diagonal torus since its
two coordinate planes supply independent generators
in the determinant-one group. Consequently $OR$,
or $OR\langle u\rangle$ when $\ell=3$, contains
a Sylow $\ell$-subgroup of $L$. The commutator
group of that Sylow subgroup is in $R$. The group
$L$ is perfect since the planes are perfect.
Transfer at central elements now puts the $\ell$-part
of $O$ in $R$ by [Quaternion §1](../../B5/Quaternion.md).
This proves
$$
                         O\le R,\qquad |O|=(3,a).
$$

Identify $R$ with the full diagonal determinant-one
torus using the two coordinate generators. This
identifies the kernels and the third torus as well.
Indeed $b^{-1}b^s$ above is uniquely determined
by its projective image in the first torus, on
which the projection is injective. The same
identity in the matrix torus therefore identifies
$b^s$ as $b$ varies over the second torus.
Transport among the three tori consequently identifies
the action of $u$ with that of the signed three-cycle.
For $(3,a)=3$ this identifies the preimages of a
projective Sylow three-group, by adjoining that
order-three lift to the three-part of the diagonal
group. The central extension comparison by transfer
of Quaternion §1 gives the isomorphism of the full
groups over (3). When $(3,a)=1$ equation (3) already
suffices. The isomorphism on the three planes is
the required one since two lifts of the same map
on a perfect group across a central kernel coincide.
This proves LT for every triangle, including $r=5$
where $a=6$ and the lift has nontrivial center.
