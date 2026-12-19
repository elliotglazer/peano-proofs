# Isolation at a mixed point of a reciprocal projective grid

## G1. Statement

Use the singleton and reciprocal grid hypotheses of
[T12 07 §§1–3](../T12/07-ReciprocalGrid.md). Thus $G$ is as in
[T08 Theorem C](../T08/04-Singleton.md), $M=\operatorname{PSL}_2(q)$
simple of odd parameter, $b,f\in\Delta$ crossed, and
$b\in K_f,\ f\in K_b$. There are commuting fours through $b,f$
in $R_b\cap K_f$ and $R_f\cap K_b$ respectively. Use the notation
$B_i=O(H_i),\ X_i=H_i/B_i$ there, with $O=O_{2'}$. Assume
$$
           n=(q-\eta)_2/2\ge8,\qquad q\equiv\eta\bmod4,
                     \qquad\eta=\pm1 .
$$
There is no restriction on the field degree. Put
$$
    v=bf,\quad V=\langle b,f\rangle,\quad H=H_v,\quad
    D=H_b\cap H_f=C_H(b),\qquad S\in\operatorname{Syl}_2(D)
$$
through the grid.

**Theorem.** $X_v$ is a two-group. This holds at all nine mixed
points of the grid, giving the premise of
[T12 09](../T12/09-GridCompletion.md).

We use three facts established in T12 07. First $D/O(D)$ and
$Q_b,Q_f$ are two-groups by (3) there, with $R_i/B_i=Q_i$.
Second, the two actions $\alpha_b,\alpha_f$ are jointly injective
on $S$. On the $b$ side the group $S\cap K_b$ maps isomorphically
to an inner dihedral group with rotation order $n$ and half-turn $f$.
Its rotation squares and the grid reflection are in $R_f$, by
[V4](Relative.md), and likewise on the other side.
Third, any product of nonidentity elements of the two grid fours
is outside $\Delta$, by 07 §5. By transport these facts hold also
at a pair conjugate in $H$ to $b,f$.

We first prove
$$
                    b^H\cap D\subseteq\{b,f\}.                   \tag{1}
$$
If this fails, conjugation in $D$ puts a counterexample $y$ in $S$.
Write $y'=yv$. The pair $y,y'$ is the conjugate of $b,f$ by a
single element of $H$.

## G2. The four crossings

All four pairs between $\{b,f\}$ and $\{y,y'\}$ are crossed.
For instance suppose $b,y$ matched. Then $f\in K_b$ implies
$f\in K_y$ by the comparison (C1) of T08 §2, since $f$ commutes
with both. Also $y'\in K_y$. Now $fy'=by$ belongs to $K_y\cap R_y$,
which is odd by simplicity of $M_y$, impossible. Interchanging
the names within either pair gives all the assertions.

In the $b$ coordinate $\alpha_b(y)$ centralizes $\alpha_b(f)$
and is neither trivial nor that half-turn. Hence it is an inner
or exterior reflection, or has field part of order two.
The same options hold on all four crossings. In fact either every
cross action has nontrivial field part or none has. Indeed for
one crossing $i,j$, the group $H_i\cap H_j$ is soluble in the
projective case. The action kernel is contained in $R_i$, soluble
since $Q_i$ is a two-group and $B_i$ odd. The projective
centralizer preserves the eigenline pair and the field quotient is
cyclic. With a field involution the common centralizer has a section
$\operatorname{PSL}_2(\sqrt q)$, by the fixed basis and odd lifting
of [34 §2](../../HighRank/projective/34-descent.md). Here $q=9$
is ruled out by $n\ge8$. This detects field type symmetrically.
Multiplication by $v$ does not change the field projection at
the opposite pair, since $v$ acts there by an inner involution.
This proves the dichotomy.

In the field alternative we will use
$$
                      |C_{R_i}(j)|_2=2                           \tag{2}
$$
at any of the four crossings. In fact its image at $j$ is soluble
normal in $\alpha_j(H_i\cap H_j)$, a group containing the normal
simple subgroup $\operatorname{PSL}_2(\sqrt q)$ from the derived
fixed linear group. This image centralizes that simple subgroup.
The full automorphism centralizer of the smaller group has order
two. To see this in its fixed basis, preservation of the two
translation groups forces preservation of their respective fixed
points, and pointwise commutation with the translations forces
the projective multiplier to be one and the field power trivial on
the smaller field. The remaining field kernel has order two.
The projection kernel in $C_{R_i}(j)$ is odd since $R_i\cap R_j$
is odd. Finally $i$ itself belongs to the centralizer, proving (2).

## G3. No inner reflection in the projective alternative

Suppose, exchanging the two pairs or their members if necessary,
that $\alpha_f(y)$ is an inner reflection. Lift it to
$x\in S\cap K_f$. The commutator with $y$ lies in the odd
$K_f\cap R_f$, hence is trivial in $S$. Then $xy\in R_f$.
Also $x$ belongs to $\Delta$ and $Q_x$ is a two-group,
by conjugacy in $H_f$ to $b$ through the odd kernel.

On the other coordinate $\alpha_b(x)$ centralizes the inner grid
four through $f$ because $S\cap K_f$ centralizes $S\cap R_f$.
If $\alpha_b(x)$ is projective it is trivial, by the argument of
T12 07 §4 which only needs trivial field projection of this one
reflection. Explicitly it lies in the projected four, so choose
$c$ in that grid four with $\alpha_b(x)=\alpha_b(c)$. Then
$\langle b,xc\rangle$ is a matched four in $R_b$ acting faithfully
by inner elements at $f$. Apply the inner displacement calculation
of 07 §2 to get $xc\in K_f$. This gives $c\in K_f\cap R_f$,
whence $c=1$. In particular $\alpha_b(x)$ is trivial or has field
part. It follows that $fxy\ne1$, since $\alpha_b(y)$ is projective
and differs from $\alpha_b(f)$.

Now $x$ is the half-turn of a dihedral Sylow subgroup of
$C_{K_f}(y)$ with rotation order $n$. Indeed projection to
$C_{M_f}(\alpha_f(y))$ is onto with odd kernel by odd lifting,
and one can take a Sylow lift through $x$. If $p$ generates its
rotations then $p^2$ belongs to its derived subgroup. Under
$\alpha_y$ this square therefore projects to a projectivity
centralizing $\alpha_y(f)$, since the field group is cyclic.
The projectivity preserves an eigenline pair. A reflection has
order two and is killed by raising to $n/4$. A rotation has at
most one possible nonidentity involution power, the half-turn
$\alpha_y(f)$. Thus
$$
         \alpha_y(x)=\alpha_y((p^2)^{n/4})
                         \in\{1,\alpha_y(f)\}.
$$
In the second case $fxy$ belongs to $R_y\cap R_f$, contradicting
its nontriviality and odd intersection. Hence $x\in R_y$.

If $\alpha_b(x)=1$ then $x\in R_b\cap R_y$, again impossible.
Otherwise $x$ has field action at $b$, so $H_b\cap H_x$ is
nonsoluble by G2. But $x$ is matched with $y$, and $b$ commutes
with both. By (C1), the actions of $b$ on $M_x,M_y$ are
identified. The latter is projective. Hence $H_b\cap H_x$
is soluble since $Q_x$ is a two-group, a contradiction.

Thus every cross action in the projective alternative is an
exterior reflection, contrary to [E1–E6](Exterior.md).
This eliminates the projective alternative.

## G4. The field alternative

Here $q$ is a square. In either original coordinate, use the signed
field and rotation coordinates of
[32 §2](../../HighRank/projective/32-field.md).
Write $p_i$ for an inner generating rotation and $s_i$ for the
chosen pure grid reflection on that coordinate, with $i=1,2$
corresponding to $b,f$. Thus $p_i$ has order $n$. We use these
letters for projected rotations and also for the independent
elements where their presence has been proved. The projected grid
reflection is on the inner dihedral group. The signed field
involution $h_i$ centralizes this whole dihedral group. Every field
involution in the projected two-group has the form $h_i w_i$
with $w_i^2=1$ in the inner dihedral group. This follows by
embedding the projection in a Sylow subgroup of the automorphism
centralizer of the half-turn, and the mixed-label exclusion in
32 §2. The assertion holds in any such coordinates, with the
reflection of the grid used to measure parity.

In fact the coordinates of $y$ are
$$
                Y_i=h_i p_i^{j_i}s_i,\qquad j_i\text{ odd}.       \tag{3}
$$
If $w_i$ is a rotation or an even-parity reflection, $Y_i$
centralizes an available pure reflection on that side. Indeed
the rotation is then trivial or the half-turn, and every
even-parity reflection belongs to the independent subgroup generated
by the grid reflection and the rotation squares. Together with
the half-turn this would give a four in $C_{R_f}(y)$ for side
one or $C_{R_b}(y)$ for side two, contrary to (2).
The same argument applies to the conjugate pair $y,y'$ in its
own Sylow group through $W=\langle b,f,y\rangle$.

We give the details permitting use of the extraspecial group
argument of E2–E5 without exterior determinant. In either coordinate
a quarter rotation exists independently since $n/4$ is even.
It changes $Y_i$ by the corresponding half-turn. The reverse
pair supplies exactly the other two changes of E2. Hence
$N=N_H(W)$ has the same induced order-$24$ group on $W$.
Let $C=C_H(W)$ and $T=C/O(C)$, again represented by $C_S(W)$.

On each side a member of this centralizer has trivial determinant.
Indeed write a projected element as $B^j s^\epsilon\phi^k$
where $B$ is the full rotation of order $2n$, $s$ the original
coordinate reflection and $\phi$ the signed field generator of 32.
The reflection in (3) is $B^{2a}s$ in these coordinates. Its
change under this element has rotation exponent $2j$ modulo four
up to sign, since $B$ maps to an odd power under $\phi$.
The change of $h_i$ is at most a half-turn, with rotation exponent
zero modulo four. Commutation with $Y_i$ therefore forces $j$ even.
Consequently the element centralizes $h_i$ and the inner reflection
in (3) separately.

It follows that each projection of $T$ lies in the automorphism
centralizer of an inner four, abelian by the central-four and cyclic
field argument of V4. Thus $T$ is abelian. A quarter rotation has
commutator with any member of $T$ in the corresponding half-turn,
by odd powers on the rotation subgroup. Therefore it acts trivially
on $T/W$. Its conjugates generate the order-$24$ action on $W$,
so $N$ centralizes $T/W$. These are the only structural facts about
$T$ needed in E4. In particular no assertion that $\Omega_1(T)=W$
is needed here.

Use E4 with these quarter rotations. The two axes at each pair are
independent **on rotation squares**, which suffices for the chosen
quarters and their transporters. Thus there is an extraspecial
$Q=\langle W,x,g\rangle$ of order $32$ with the relations in E4,
whose normalizer induces all permutations of $W/\langle v\rangle$
fixing its zero at the subgroup $W$. The involution $g$ interchanges
$b,f$ and commutes with $y$. In the simultaneous Sylow lift described
at the end of E4, choose $s_2=s_1^g$, using the actual pure grid
reflections. This is legitimate since $g$ interchanges the component
and kernel conditions and the argument for (3) works with that
choice of grid.

Set $u=y s_1s_2$. Its projections are field involutions times
odd powers of inner rotations, commuting with those rotations.
Thus $|u|=n$, $u^{n/2}=v$, $u^{n/4}\in\{x,xv\}$ by the two equal
coordinates under $g$. It centralizes $b,g,x$ and is inverted by $y$.
The element $r=u^{n/8}$ therefore acts on $Q/\langle v\rangle$
by the very same transpose as in E5. This includes $n=8$ since
$u$ itself is available. By the nine singular vectors calculation
in E5, $g\sim_H b$. This contradicts
[T12 08 S1–S5](../T12/08-Swaps.md). Its direct conjugation
in S5 uses two diagonal quarter rotations and the absence of the
mixed grid point, independently of this field argument.
This completes (1).

## G5. Isolation and the mixed quotient

Work in $\bar H=H/\langle v\rangle$. If a conjugate of
$\bar b$ centralizes $\bar b$, lift a conjugator to $H$. The
resulting conjugate of $b$ either centralizes $b$ or sends it to
$f$. The second case is excluded by T12 08. In the first case
(1) makes its image exactly $\bar b$. Apply
[III.1, isolated-involution theorem](../../RankTwo/01-isolation.tex).
The image of $\bar b$ is central modulo $O(\bar H)$.
Now $O(\bar H)=O(H)\langle v\rangle/\langle v\rangle$, since the
preimage of the odd core has central Sylow subgroup $\langle v\rangle$
and hence a characteristic odd complement by transfer. Therefore
$V B_v/B_v\triangleleft X_v$.

The action on this four fixes $v$ and has order at most two.
Its kernel $C_{X_v}(b)$ is the image of $D$ by odd lifting,
hence has two-group quotient by its odd core. This core is trivial
by normality in $X_v$ and $O(X_v)=1$. Thus $X_v$ is a two-group.
The argument applies at each of the nine mixed points by T12 07 §3.

All conjugations and lifts here take place in the input groups
or explicit subgroups and quotients. Odd-kernel matching uses a
Sylow conjugation on the specified preimage. The field and matrix
operations are as in E7, and the additional rotation powers
are bounded by $2n$ in each projected torus. In particular
$n/8=1$ is allowed in G4. The isolation theorem is used on a
specific quotient table. Together with the finite inductions
of the cited chapters these operations give a uniform proof
in $I\Sigma_1$.

## G6. Rotation order four and odd extension degree

The theorem holds also for $n=4$ if the field degree of $q$ is odd.
Here are all the changes, including those to the interchange lemma.

* There is no field action by any two-element, so $q\ne9$ and
  [T12 07 §4](../T12/07-ReciprocalGrid.md) gives independent full
  inner dihedrals on both axes at every transported grid. Thus
  order-four rotations can be taken independently, including in a
  Sylow group through $W$ at the second pair after matching grids
  by Sylow conjugacy. The no-mixed-point argument of 07 §5
  requires only $n\ge4$, $q\ne9$.
* In G3, the image of the dihedral Sylow of $C_{K_f}(y)$ lies in
  the **projective** dihedral centralizer of $\alpha_y(f)$ by odd
  field degree. Its derived subgroup therefore lies in the rotations.
  In particular $p^2$ projects to a rotation and $x=p^2$ has image
  trivial or the unique rotational involution $\alpha_y(f)$.
  This replaces the use of even $n/4$. All remaining steps of G3
  apply. G4 is absent.
* The exterior proof E2–E6 uses both pairs of quarter rotations,
  Euclidean powers in the two rotation groups and the same
  extraspecial group. In E5 the rotation $u$ has order eight,
  $u^{n/2}=u^2\in\{x,xv\}$ and $r=u$ itself gives transpose.
  The rotation subgroup in E6 is cyclic by odd field degree.
  Thus the proof applies at $n=4$.
* [T12 08 S2–S5](../T12/08-Swaps.md) applies directly. On
  the diagonal subgroup of S3 the two order-four rotations are
  projective. The pure diagonal reflection inverts them in
  either set of coordinates, as checked in S4. S5 gives the
  forbidden mixed-point conjugacy.

The isolation in G5 now gives the result. For $n=4$ in even
extension degree with $q\ne9$ see [FourGrid](FourGrid.md)
for the weaker conclusion needed at the mixed point.


