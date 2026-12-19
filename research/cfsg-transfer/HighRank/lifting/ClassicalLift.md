# Lifting odd classical components in large dimension

## 1. Result and inputs

Let $G$ be a finite nonabelian simple group. For each
involution $t$ put $H_t=C_G(t)$, $U_t=O_{2'}(H_t)$
and $X_t=H_t/U_t$. Fix $\ell\ge4096$ divisible by
four, put $d_0=128\ell$, and suppose that every
nonabelian simple section of a proper subgroup of $G$
is alternating, has an indexed Lie witness or has order
at most $2^{\ell/8}$. On the last rows the fixed-group test
of [NaturalSections §5](NaturalSections.md) suffices instead.

**Theorem.** Suppose $X_t$ has a component over an odd
classical simple group of natural dimension
$$
                            d\ge 2d_0+8 .                     \tag{1}
$$
For **every** component $M$ of $X_t$ over an odd classical
group in natural dimension at least $d_0$, let $K$ be
the terminal derived group of the preimage of $M$ in
$H_t$. Then $K$ centralizes $U_t$ and is quasisimple.
In particular it is a component of $H_t$.

For $\ell=4096$ the first threshold is $2^{20}+8$ and
the second is $2^{19}$. The theorem uses no maximal
order bound on simple quotients, no 2-rank assumption,
no assumption that the component is normal, and no
assumption about common centers or multiplicities.
It applies to the linear, unitary, symplectic and both
orthogonal families in odd characteristic. It is a
lifting theorem and does not identify the ambient simple
group. In particular when using a formulation with
residual presentations rather than a supplied order
bound, the test just cited remains an explicit input.

## 2. A normalizer and a large component in it

By [ClassicalFrames §§4–5](ClassicalFrames.md), at every
involution $a$ with a component of the indicated families
in dimension at least $d_0$ there is an odd group $W(a)$
such that $H_a$ normalizes $W(a)$. The assignment respects
conjugation. If the available dimension is at least
$2d_0$, then for any involution $b$ commuting with $a$,
$$
                            W(b)=W(a).                        \tag{2}
$$
The same paper establishes the existence of the required
component at $b$. We shall use (2) several times. A new
dimension estimate at each intermediate point avoids
compounding the losses in that estimate.

Suppose $W=W(t)\ne1$ and set
$$
       N=N_G(W)<G,\qquad Q=O_{2'}(N),\qquad Y=N/Q .
$$
The inequality uses simplicity. In particular $Y$ and
its simple sections are covered by the proper-section
hypothesis. Denote reduction modulo $Q$ by a bar. At
every involution $a$ with $W(a)=W$ we have $H_a\le N$,
and a natural identification
$$
                  X_a\ \cong\
       C_Y(\bar a)/O_{2'}(C_Y(\bar a)).                       \tag{3}
$$
Indeed $H_a=C_N(a)$ maps onto $C_Y(\bar a)$ by odd
lifting and has odd kernel. The inverse image of the
normal odd core is then precisely $U_a$. We do not need
$Q=W$ or $C_W(a)=U_a$.

Apply [NaturalSections §3](NaturalSections.md) in $Y$
at $\bar t$, using (3) on the component in (1). Its
terminal derived preimage $D$ in $C_Y(\bar t)$ is an
actual component supported on one component $L$ of
$Y$ or diagonally on two. Fix one supporting $L$.
It has odd classical simple quotient in dimension
$s\ge d$.

Call an involution of $Y$ small on $L$ in this proof
if it preserves $L$ and acts on its simple quotient by
a natural sign on at most eight dimensions, allowing the
identity. At any $a$ with $W(a)=W$ and $\bar a$ small on
$L$, formula (3) and the natural special group on the
spare space of $L$ give
$$
             X_a\text{ has an odd classical component
                      of dimension }\ge s-8\ge2d_0 .           \tag{4}
$$
In detail, the spare block supplies a component of the
actual centralizer by NaturalSections §4. Its image after
division by the odd core is still a component with the
same simple quotient, since the kernel there is at most
central. For trivial action use $L$ itself. Thus (2)
can be used from $a$ again.

## 3. Connecting involutions in the normalizer

We describe the small signs needed in $Y$. In a large
natural special block of dimension at least $d_0$
choose a copy of $\operatorname{SL}_2$ on two coordinates
or on two positive coordinates and their two paired
partners as in [ClassicalFrames §1](ClassicalFrames.md).
Its central sign has order two and acts on at most four
dimensions. By NaturalSections §4 the corresponding
element in the actual lifted block is an involution,
on at most eight dimensions of the ambient natural
space. Indeed the action on such a coordinate stays
faithful because of the unused complement, and the
rank-one group lifts isomorphically through the central
2-kernel. On a diagonal take the product with the
corresponding sign in the other component. In particular
these constructions belong to the subgroups generated
by the supported $p$-elements and have nontrivial simple
projection.

Choose such an involution $\bar v$ in $D$ of §2. Lift
it to an involution $v\in H_t$ by odd lifting through
$Q$. Then $W(v)=W$ by (2). Its image is small on $L$,
so (4) applies.

Take **any** involution $b\in N$. We can choose
$\bar z\in C_Y(\bar b)$ small on $L$ with nontrivial
projection there. If $\bar b$ preserves $L$, choose a
large block of dimension at least $s/2$ in $C_L(\bar b)$
by NaturalSections §4 and the same supported rank-one
sign there. If $\bar b$ interchanges $L$ and $L^{\bar b}$,
choose the sign in $L$ and multiply it by its conjugate
under $\bar b$. Both constructions are permitted for
common centers.

There is a further involution $\bar w$ in $L$ small
on $L$ and commuting with $\bar v,\bar z$. Indeed each
of their actions is a sign on at most eight dimensions.
Choose a hyperbolic four-space in the common fixed
space perpendicular to the sum of their supports in
the formed cases. That common space has codimension
at most sixteen and radical of dimension at most sixteen,
so the choice is available. For a linear space choose
a two-space in both indicated complements and disjoint
from the sum of the supports. Use a complement to
the two-space containing that sum. The supported
rank-one sign in $L$ on the chosen space then commutes
with both actions even before taking the simple quotient,
since its generating $p$-elements have unique lifts.

We have obtained a sequence
$$
              \bar t,\quad\bar v,\quad\bar w,\quad
                                  \bar z,\quad\bar b           \tag{5}
$$
with consecutive involutions commuting. From $v$ choose
a lift $w$ of $\bar w$ commuting with $v$, then a lift $z$
of $\bar z$ commuting with $w$, then a lift $b_1$ of
$\bar b$ commuting with $z$. These choices inside $N$
are possible one at a time, since centralizers of lifts
surject through an odd kernel and an involution lifts to
an involution. No simultaneous choice across a noncommuting
pair of the sequence is required. By (2) and (4) we have
successively
$$
                   W(w)=W(z)=W(b_1)=W .
$$
The last step only needs (4) at $z$. Finally $b_1$ and
$b$ are conjugate by $Q\le N$, hence $W(b)=W$. In particular
$$
                 H_b\le N\quad\text{for every involution }
                                      b\in N .                \tag{6}
$$

## 4. Contradiction and scope

By (6) a connected component of the commuting involution
graph through $t$ is contained in $N$. The normal closure
of $t$ is $G$, so the graph is disconnected. By
[II, Chapter 12](../../Embedding/12-recognition.tex)
the stabilizer of this connected component is strongly
embedded and solvable. It contains $H_t$, contradicting
the component in (1). Thus $W(t)=1$.

By (5) of ClassicalFrames, $[K,U_t]=1$ for every $M$ in
the theorem. The perfect lift $K$ therefore has central
kernel over $M$. The full preimage in $K$ of $Z(M)$ is
central by the displacement homomorphism on a perfect
group. Thus $K$ is quasisimple. Its subnormality follows
from the preimage chain and the characteristic terminal
derived group in its first term.

The only step outside the individual centralizers is the
single use of a proper local normalizer, followed by the
fixed length sequence (5). Its quotients, component and
centralizer computations are finite table operations.
The sign comparisons and odd completions use
NaturalSections, ClassicalFrames and
[TripleBalance](TripleBalance.md), with the finite bounds
there. This proof needs no assertion of the B property
for the proper sections as an additional inductive premise.
