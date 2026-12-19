# The six plane groups for a square projective line

Continue [LineOdd](LineOdd.md). Here $r=p^f\ge5$,
$\delta=\pm1$, $r\equiv\delta\bmod4$,
$m=(r-\delta)_2$ and $n=(r+\delta)/2$ is odd.
For an involution $h$ set $H_h=C_G(h)$ and
$B_h=O(H_h)$. For $h$ nonred we have
$$
    B_h\simeq C_n,\qquad
    D_h=F_h^+ F_h^-\triangleleft H_h,\qquad
    F_h^+,F_h^-\cong\operatorname{SL}_2(r),
    \quad [F_h^+,F_h^-]=1,\quad
    F_h^+\cap F_h^-=\langle h\rangle.                          \tag{1}
$$
These are actual groups by LineOdd §6. The two labels
at $h$ are called opposite and the signs are initially
arbitrary. The unordered pair is intrinsic and transported
under conjugacy. Indeed its projective images are the
two simple factors of the terminal derived group after
removing $B_h\langle h\rangle$, by [LinePair §§6–7](LinePair.md),
and the actual lifts are determined there by taking
terminal derived groups of preimages. The kernel of
the action of $H_h$ on the product of the two projective
groups is $B_h\langle h\rangle$, which centralizes
$D_h$. For the subgroup preserving both factors the
determinant signs match, and the field projections have
odd order. These assertions follow from LinePair §§7–8.

## 1. Three nonred letters

Recall the Sylow group $S$ at $z=td$ of [LineSylow](LineSylow.md).
Use the commuting dihedral factors $A_t,A_d$ with
centers $\langle d\rangle,\langle t\rangle$. Take
reflections $x,y$ in the respective factors of
**different** parities. Set
$$
 W=\langle d,x\rangle\times\langle t,y\rangle,\qquad
 v=xy,\qquad w=zv,\qquad E_0=\{1,z,v,w\}.
$$
The nonzero elements of the two coordinate planes of
$W$ are red, their nine cross products nonred, and
$E_0$ is the graph of an isomorphism of the planes.
The action induced on $W$ contains the independent
symmetric groups on the two triples by LineSylow §§3–4.
In particular all permutations of $z,v,w$ are realized
preserving $W$.

At $z$ both $v,w$ preserve the two factors in (1)
and have simultaneous nonsquare determinant, with
no field projection. Indeed the product of the
mismatched reflections represents the rotation
coset of LinePair §§1,7. On $B_z=L_t\cap L_d$ the
reflections $x,y$ each induce inversion by LineOdd (3).
Consequently $E_0$ centralizes $B_z$. The analogous
statements hold at $v,w$ by transport.

In each plane $F$ at $h\in E_0^\#$ one has
$$
              R_F=C_F(E_0)\cong C_{2n}.                       \tag{2}
$$
To check this at $z$, the action of $v$ is represented
by a trace-zero matrix of nonsquare determinant. Its
two eigenlines are rational when $\delta=-1$, conjugate
over the quadratic extension when $\delta=1$. Commuting
with that matrix inside the special linear group gives
the determinant-one preserving torus of order
$r+\delta=2n$. One can interchange the two eigenlines
by a determinant-one matrix. In the split case take
the signed interchange. In the nonsplit case use
field conjugation on the quadratic space, multiplied
by a field scalar of norm $-1$. In either case this
inverts the torus and its square is $-I$. More precisely
it anticommutes with the trace-zero matrix. Thus in the
actual group the commutator with $v$ is $z$. The elements
of $F$ interchanging $v,w$ form exactly that coset of
$R_F$. We call them exchanges. In particular each has
square $z$. This gives the same statement at all three
letters, even though the acting involution on a plane
is projectively outer.

## 2. Generation

The six groups in (1) for $h=z,v,w$ generate $G$.
Let $M$ be the normalizer of their generated subgroup.
It contains $D_z$ and $N_G(E_0)$. At $z$ we claim
$$
                      H_z=D_z C_G(E_0).                        \tag{3}
$$
For any conjugate of $v$ under $H_z$ its two projective
actions are nonsquare linear involutions. Such involutions
are conjugate by the projective special linear group
since the linear conjugacy class is determined by the
eigenlines and the centralizer contains a nonsquare.
Thus an adjustment in $D_z$ identifies both actions
with those of $v$. The two involutions now differ by
an element of $B_z\langle z\rangle$. As $v$ centralizes
this kernel the only possibilities are $v,w$, and
an exchange in a plane brings $w$ back to $v$. This
proves (3), hence $H_z\le M$.

Form the graph on all nonred involutions where distinct
vertices are adjacent when they commute and their
product is nonred. All neighbors of $z$ are conjugate
to $v$ in $H_z$. In fact a neighbor may be taken into
$S$ by Sylow conjugacy inside $H_z$. By LineSylow §6
the only possibilities are mismatched pairs of
reflections, which are conjugate by the two dihedral
groups and interchange. The exchanges at the other
letters conjugate $v$ to $z$ in $M$. Consequently the
whole connected component of $z$ is in $z^M$, and
each of its vertices has centralizer in $M$.

Any two commuting nonred involutions belong to a common
component. Conjugate the first to $z$ and put the other
in $S$ as above. If their product is red, then up to
factor interchange the other element is $tx$ for a
reflection $x\in A_t$. Choose $y\in A_d$ of the
opposite parity. The intermediate element $dxy$ commutes
with both, and its products with them are $txy$ and
$zy$, both nonred. Here multiplying a reflection by
the central half-turn leaves its parity unchanged.

The commuting graph on the involutions of $L_t$ is
connected. Otherwise by [II.12, e12:read](../../Embedding/12-recognition.tex)
its connected components would be complete. Two
noncommuting reflections of its Sylow dihedral group
are both adjacent to the central involution of that
group, a contradiction. For every involution $d'$ of
$L_t$, the product $td'$ is nonred by conjugacy in
$L_t$. Multiplying the vertices of the connected graph
by $t$ sends each edge to a commuting pair, hence
all $td'$ lie in the component of $z$. Thus $z^{H_t}$
is in $z^M$. Since $H_z\le M$, adjusting transporters
gives $H_t\le M$. Similarly $H_d\le M$. LineOdd (1)
now gives $M=G$, and simplicity gives generation.

## 3. The three odd kernels

Put $D=C_G(E_0)$. Each $B_h$ for $h\in E_0^\#$
lies in $D$ and is normal there. They form a direct
product
$$
             T_o=B_z\times B_v\times B_w,\qquad
             T=E_0\times T_o,\qquad |T|=4n^3.                 \tag{4}
$$
Indeed $W$ acts on $B_z$ fixing it pointwise under
$d,t$ and by inversion under $x,y$. This is a
nontrivial sign on $W/E_0$ with kernel represented
by the direction $dE_0$. Transport by the simultaneous
permutations of the two red triples gives the two
other distinct signs on $B_v,B_w$. Pairwise
intersections are therefore trivial by oddness. By
normality the groups commute, and the product is direct
since no nonzero element in the product of two can
transform by the third sign. This last assertion
also follows by projecting onto both coordinates.

For each letter $h$ one has
$$
            T=B_h R_{F_h^+}R_{F_h^-}\langle j\rangle,
              \qquad j\in E_0^\#-\{h\}.                       \tag{5}
$$
For example $t$ induces inversion on $B_v,B_w$, so
these groups map into the normal product of the two
simple projective groups at $z$ by taking commutators
with $t\in D_z$. The membership follows from LinePair
(1) and the fact that both $B_z$ and its product with
$\langle z\rangle$ centralize $t$. More explicitly,
$t$ initially lies in the preimage $B_zD_z$, whose
odd direct factor commutes with $D_z$, so the
involution belongs to $D_z$ itself. The image of
$B_v B_w$ has order $n^2$ by (4). In either projective
factor it centralizes the nonsquare involution induced
by $v$, so lies in the odd preserving torus of order
$n$. Here interchange is excluded by oddness. Thus
the image fills the product. The full preimage of
this product has order $2n^3$ and contains
$\langle z\rangle T_o$, hence equals it. The odd
parts of both actual tori in (2) therefore lie
in $T_o$. Their images already fill the product,
giving (5) at $z$, and the other letters follow.

Every exchange normalizes $T$ by transport of
$E_0$ and of the kernels $B_h$. At $z$ it fixes
$B_z$ pointwise and interchanges $B_v,B_w$. It
inverts the torus in its own factor, so the odd
part of that torus projects isomorphically onto
both $B_v,B_w$ and trivially onto $B_z$. Indeed a
fixed coordinate of an inverted element has to be
trivial, and the two exchanged coordinates determine
one another. The two odd plane tori together fill
$B_v B_w$ by (5). Conversely each of $B_v,B_w$
projects isomorphically onto each of the odd plane
tori at $z$. For a direct argument the two plane
tori have trivial intersections with both $B_v,B_w$,
as just proved, and all four cyclic groups have
order $n$.

The following two consequences will be used in
the comparison of plane groups.

* If $F,F'$ occur at different letters, their
  tori $R_F,R_{F'}$ are disjoint. Their involutions
  are different, and the supports of their nonidentity
  odd elements in (4) are different. At $z$ the
  projection of any such torus from another letter
  onto **each** of the projective linear actions
  at $z$ is the full preserving torus of order $2n$.
  This follows on the odd part by the last paragraph,
  and on the involution by the nonsquare determinant.
* The centralizer of $R_F R_{F'}$ for different
  letters is exactly $T$. Take the first letter
  to be $z$. A centralizer preserves both planes
  since the first torus is fixed pointwise. By the
  first assertion it fixes the two full projective
  preserving tori pointwise. A field power $p^l$
  with $0<l<f$ would therefore satisfy
  $p^l\equiv\pm1\bmod (r+\delta)$, on comparing
  eigenvalue ratios of generators. This is impossible
  since $1<p^l\le r/3<r-2$. The linear centralizer
  is just the preserving torus in each factor,
  since $2n>2$. The matched determinant cuts the
  product order in half. Including the kernel of
  order $2n$ gives an upper bound $4n^3$, attained
  by (4)–(5).

## 4. The fields and the exchanges

For elements of $H_z$ preserving the two factors,
**trivial field action on one implies trivial field
action on the other**. If the first field part is
trivial we may arrange that the action there is
the identity. Indeed multiplication by $v$ if
necessary first removes both nonsquare signs and
the first plane then removes the first inner
action. These corrections have no field part on
the second plane. As in (3) the conjugate of $v$
can now be brought back to $v$ by the second plane
alone, since the first projective action is already
correct. The resulting element centralizes $E_0$
and the first plane. It therefore centralizes
$B_v,B_w$ separately, since the first odd torus
projects onto both and conjugation preserves these
coordinates. It fixes the full second torus by
(5) and the support description of §3. Comparing
eigenvalues of order $2n$ as above excludes a
field action there. This proves the assertion in
both directions.

An exchange in a plane at $z$ fixes the opposite
plane pointwise, fixes $B_z$ pointwise and swaps
the pairs at $v,w$. Its square acts trivially on
all six labels since $E_0\le T$ preserves them.
The exchanges from the opposite planes give
different permutations. Indeed their product
centralizes $E_0$, inverts $B_v B_w$ and fixes
$B_z$ pointwise by (5). It is an involution. In
$H_v$ an involution preserving both factors
centralizes $B_v$. Its field parts are trivial
by oddness, and one may remove the simultaneous
nonsquare sign by $z$, which centralizes $B_v$.
The remaining inner actions are removed by $D_v$,
leaving $B_v\langle v\rangle$, which also
centralizes $B_v$. Thus the product interchanges
the opposite planes both at $v$ and at $w$.
This uses $n\ge3$.

We conclude that the six plane groups admit labels
$F_{ij}$ for the unordered pairs in $\{1,2,3,4\}$,
with opposite pairs disjoint as sets of indices,
so that the exchange in $F_{ij}$ induces $(ij)$.
Indeed the six distinct permutations each fix
two opposite labels and interchange the other
pairs by two transpositions. They are the six
transpositions of $S_4$ in its faithful action on
the six two-subsets. The labels may be matched
with their own transpositions by the equivariance
argument of [quaternion/21 §1](../quaternion/21-triangles.md).
For a triangle on three indices the exchanges
generate $S_3$ modulo $T$ after adjoining $T$.
Their squares lie in $T$ and conjugation transports
each exchange to one in the transported plane,
a unique coset of its torus. These relations give
the upper bound six and the label action attains it.
