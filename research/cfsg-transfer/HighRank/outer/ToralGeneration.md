# A four in a perfect fixed subgroup on an exceptional coordinate

## 1. Statement

Let $S$ have an ordinary exceptional index in odd characteristic
$$
            G_2,\ F_4,\ E_6,\ E_7,\ E_8,\ {}^2E_6,\ {}^3D_4
$$
or the odd half index $ {}^2G_2$. Let $V=\langle f,g\rangle$
be an inner four in $S$. Assume
$$
             g\in C_S(f)^{(\infty)},\qquad
                       C_S(V)\ \text{nonsolvable}.              \tag{1}
$$
Here the superscript denotes the terminal derived group.
The hypotheses hold, for instance, if $g$ is nonidentity in
a perfect subgroup of $C_S(V)$. Then
$$
          p\mid |C_S(V)|,\qquad
     S=\langle C_S(a):a\in V^\#\rangle                         \tag{2}
$$
where $p$ is the matrix characteristic. In the generating
formula it suffices to use $p$-elements of the three fixed
groups. In $F_4$ and all the $E$ rows the second hypothesis
of (1) can be dropped. In the half row (1) cannot hold.

We use the cells and the three finite geometric lemmas
specified in [OddGeometry](OddGeometry.md). In its notation
write $\mathbf G$ for the geometric group, $\mathbf T$ for
the torus and $\phi$ for the defining endomorphism. Write
$H=\mathbf G^\phi$. We have $S=H/Z(H)$, with $Z(H)$
geometrically central, by [OddFour](OddFour.md) and
[OddRee §1](OddRee.md) including the half case.

## 2. A common torus

Lift $f$ to $t$ and conjugate it into $\mathbf T$ by
OddGeometry §1. The lift has central square and order prime
to $p$. Write $\Phi_0=\{\alpha:\alpha(t)=1\}$ and let
$\mathbf D=C_{\mathbf G}(t)^\circ$ be the group of the torus
and these roots, by §2 there. The group
$$
         J=\{h\in\mathbf G:t^h\in t Z(\mathbf G)\}
$$
has solvable quotient by $\mathbf D$. Indeed component
comparison in a cell for $t h=h t z$ gives
$$
     J/\mathbf D\simeq
     \{w\in W:w(t)\in t Z(\mathbf G)\}/W(\Phi_0).
$$
Here the unipotent factors only use the roots trivial on
$t$, and the torus normalizer in $\mathbf D$ has Weyl
group $W(\Phi_0)$. The numerator preserves $\Phi_0$ and
the quotient is realized by the elements preserving its
positive system, since its reflection group acts regularly
on the chambers. These elements permute its simple roots,
with kernel fixing their span pointwise.

By [OddFour §1](OddFour.md) one may arrange just a single
negative simple sign on $t$, using [OddRee §1](OddRee.md)
in the half case. Thus $\Phi_0$ has rank at least $r-1$
in absolute rank $r$, and the kernel has order at most
two. Its diagram has at most four connected parts. Indeed
the simple roots other than the negative node already form
at most three connected pieces after deletion, each lying
in one component of $\Phi_0$ by nonorthogonality along its
edges. These roots span a subspace of codimension one. At
most one more component can be perpendicular to them all.
Each component has solvable diagram group. To see this,
the graph on unit simple roots is a forest of maximum
valency three. A cycle or four neighbors at one vertex
give a vector of nonpositive square, by summing around
the cycle or by weighting the vertex twice, using the
bound $-1/2$ for adjacent inner products. A tree of this
valency has solvable automorphism group by taking its
central vertex or central edge and then moving out
successively, permuting at most three branches at any
vertex. The permutation group on at most four components
is solvable as well.

Consequently the lift of the perfect group in (1) obtained
by taking the terminal derived subgroup of its preimage is
in $\mathbf D$. Choose the lift of $g$ there, say $s$.
Its square is central, so it has order prime to $p$.
The conjugation proof of OddGeometry §1 works inside
$\mathbf D$ using its own simple root groups, the same
torus and the subsystem cells of §2 there. Indeed the
torus has centralizer itself by comparison of those cells.
The conjugates of the positive triangular subgroup in
$\mathbf D$ form a closed set by successive rank-one
saturation for the subsystem simples. They contain a
nonempty relative open set by torus density, hence give
all of $\mathbf D$ by irreducibility. In one triangular
group use Hall conjugacy over the finite coefficient
field. Thus conjugation in $\mathbf D$ puts $s$ in the
same torus as $t$, fixing $t$. This argument needs no
assumption about lifts of arbitrary commuting projectivities.

## 3. The surviving roots

In this frame let
$$
             \Psi=\{\alpha:\alpha(t)=\alpha(s)=1\},\qquad
      \mathbf D_1=\langle\mathbf T,X_\alpha:\alpha\in\Psi\rangle .
$$
The simple sign deletion for $t$ leaves an edge in every
$E$ diagram and in $F_4$. For the two adjacent remaining
simples either one has value one on $s$ or both have value
minus one and their sum is a root of value one. This proves
$\Psi\ne\varnothing$ in those rows.

In the remaining absolute rows $G_2,D_4$ the Weyl groups
are solvable. The first is dihedral of order twelve, and
the second acts by permutations and even sign changes on
four orthonormal directions. If $\Psi$ is empty, every
element centralizing $s,t$ modulo the geometric center
lies in $N_{\mathbf G}(\mathbf T)$ by the same two cell
comparisons. This would make $C_S(V)$ solvable. In the
half row specifically, the two lifts are involutions by
the trivial geometric center. They span all the torus
involutions, and every root is nontrivial on that group
by the determinant one Cartan matrix and the simple root
orbits. Thus (1) is impossible there. We can now assume
an ordinary row and $\Psi\ne\varnothing$.

Just as for one torus element,
$\mathbf D_1=C_{\mathbf G}(t,s)^\circ$. Indeed the two
cell comparisons give finite index and the subsystem
group is irreducible and closed. Transport $\phi$ in the
chosen coordinates. It fixes $s,t$ and preserves this
connected centralizer. The two adjustments of OddGeometry
§2 apply inside $\mathbf D_1$, first aligning the torus
and then making the action preserve the positive system
in $\Psi$. Their product is realized by a change of
coordinates from $\mathbf D_1$ by Lang's equation, so
both $s,t$ stay fixed. The new map on roots is a Weyl
element times the original diagram permutation, and on
parameters it is the $q$th power times nonzero constants.
There is now a nontrivial fixed positive unipotent in
$\mathbf D_1$ by OddGeometry §3 on any orbit of subsystem
simples, including a paired edge orbit. This proves the
first assertion of (2), since the central quotient is
prime to $p$.

## 4. A rational Levi subgroup and generation

The adjusted root permutation fixes
$$
                         \lambda=\sum_{\alpha\in\Psi^+}\alpha^\vee .
$$
This vector is nonzero since it pairs positively with any
strictly dominant vector. Conjugate the frame by a Weyl
representative to bring $\lambda$ to the closed dominant
chamber for the entire system. Then $s,t$ are still toral
and the new defining map is $\operatorname{Int}(d)\phi$,
where $\phi$ denotes the original pinned map and $d$ is
in the torus normalizer. Its root permutation $w\sigma$
fixes $\lambda$, where $\sigma$ is the original diagram
permutation. Since $\sigma\lambda$ is also dominant and
in the same Weyl orbit, it equals $\lambda$. Thus $w$
belongs to the parabolic Weyl subgroup on
$$
                  I=\{i:(\alpha_i,\lambda)=0\}.
$$
These chamber assertions follow from the length and inversion
argument of [RootMatrices §1](RootMatrices.md). In detail,
if $v$ is dominant then $v-wv$ is a nonnegative sum of
simples by telescoping a reduced word, since the successive
transformed simple roots are positive. Apply this in both
directions for uniqueness. Equality forces each simple in
the reduced word to have zero pairing. The subset $I$ is
proper and $\sigma$-invariant.

The geometric Levi $\mathbf L$ generated by $\mathbf T$
and the root groups on the span of $I$ is closed and
irreducible by the same subsystem cells. It contains $d$.
Apply Lang there to choose $z\in\mathbf L$ with
$z^{-1}\phi(z)=d$. Conjugating the present group by
$h\mapsto zhz^{-1}$ changes $\operatorname{Int}(d)\phi$
back to $\phi$ and takes both $s,t$ into $\mathbf L^\phi$.
Consequently the four normalizes both of the fixed
unipotent groups $U_+,U_-$ on roots with strictly positive
and strictly negative pairing with $\lambda$, respectively.
Normalization is immediate from the degree rule, since
adjoining zero-pairing roots cannot change the strict sign
of the pairing.

The groups $U_\pm$ are $p$-groups normalized by this
four, so each is generated by the fixed subgroups at the
three involutions by coprime generation. Their images lie
in the right side of (2), even when using only $p$-elements.
Moreover $\mathbf L^\phi,U_+,U_-$ generate $H$. Indeed
triangular collection and uniqueness split the fixed full
positive group into its positive Levi part and $U_+$, and
similarly on the negative side. Together with the fixed
torus these supply all step representatives by the rank-one
and paired-node rank-one computations of
[FixedCells](FixedCells.md), and hence all cells. Thus
$\langle U_+,U_-\rangle$ is normal in $H$.
It is nontrivial modulo the center, since a simple root
orbit outside $I$ supplies a nontrivial positive block.
Simplicity proves (2).

## 5. Interpretation in a larger component

If a four acts on a component with simple quotient $S$
through inner automorphisms and has nonfaithful projection,
one member fixes the entire component by central
displacement. If the projection is faithful and satisfies
(1), use (2). In a central $2$-cover of $S$ the $p$-elements
used there have unique $p$-element lifts. These are fixed
by the corresponding involution, so the actual fixed
groups generate the component by perfectness. This last
argument is valid even if some other lifts of the four
itself might have nontrivial squares.

All geometric arguments use the finite-extension
interpretation of OddGeometry §5. The adjustments by
Lang use root lists of size at most 240, with the same
power hypothesis as there. Subsystem triangular saturation
uses the ambient letter in each subsystem direction by a
Weyl conjugation, and the number of steps is bounded by
the same absolute number of positive roots. The only
diagram calculation beyond the earlier papers is the
finite tree induction above.
