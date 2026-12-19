# Large fields and bounded odd classical dimension

## 1. The range

Use [ClassicalLift](ClassicalLift.md) and its notation.
Here we give a different range, with no natural-dimension
requirement growing with a bound on the residual models.
Let $B\ge8!$ be that bound, so every nonabelian simple
section of a proper subgroup of $G$ is alternating, has
an indexed Lie witness or has order at most $B$. Put
$$
   Q=2+(512!)^2+512^{1024}+B! .
$$
Use $q$ for the parameter of an odd classical group, also
in the unitary case. We prove the following.

**Theorem.** Suppose some $X_t$ has a component over an
odd classical simple group with
$$
                   d\ge136,\qquad q\ge Q^8                   \tag{1}
$$
in its natural space. Then every component at that
same $t$ over such a group with dimension at least 64
and parameter at least $Q$ has a quasisimple canonical
lift centralizing $U_t$. As before no hypothesis of
maximal order or of rank one in the centralizer is used.

The size of $Q$ is only a finite threshold. In particular
for a fixed residual bound the ranks from 136 up to
the threshold of ClassicalLift are now covered outside
a bounded list of field sizes. The proof will use only
the actual tests of §2 in place of the witnesses if the
simple sections are specified that way.

Under the residual fixed-group test of
[SmallFields §5](../outer/SmallFields.md), the proof
below applies at the same dimensions over **every**
odd field. Use SmallFields §§2–4 in place of §2 here.
The large-field version remains available for arbitrary
fixed residual order bounds.

## 2. Natural recognition for blocks of dimension at least 32

We first establish [NaturalSections](NaturalSections.md)
for source blocks of dimension $h\ge32$ and odd parameter
$q=p^f\ge Q$. That paper's §§3–4 then apply to these
blocks. More precisely, if $J$ is the projective simple
group of the block, no $\operatorname{Out}(S)$ for a
simple section with the stated witnesses has $J$ as a
section. If $J$ is a composition factor of $C_S(\alpha)$
for an automorphism $\alpha$ of order dividing two,
then $S$ is odd classical and the factor is the indicated
natural block, in the same type, dimension and parameter
as $J$. The ambient dimension is at least $h$ and its
parameter is $q,\sqrt q$ or $q^2$ by the fixed-group table.

The outer assertion is independent of the application,
by [FixedAction §8](../outer/FixedAction.md), and follows
from the same references.
Bounded rows are excluded since $J$ has order at least
$q>B!$, for instance by its unipotent subgroups. If
$h\ge4096$ the remaining cases have already been proved
in NaturalSections without any use of $B$ on those rows.
Thus take $32\le h<4096$. We use two observations about
sections of $J$.

* There is a section $\operatorname{PSL}_2(q)$ from two
  coordinates or two hyperbolic pairs, using the ground
  field on the positive part in the unitary case.
* There is a subgroup $C_{q-1}^{13}$. Indeed use the
  determinant-one diagonal on fifteen positive positions,
  or ordinary positions in the linear case, with one
  of them kept fixed. On partners use inverse adjoints.
  These operations survive the quotient by scalars and
  belong to the special groups including in the
  orthogonal case by the elementary operations.

An alternating equality $J=A_j$ would give $j\le8h$
by LargeAlternating §2. But $|J|$ is at least
$q^{h^2/16}$ by the positive triangular group, and
$(8h)!<q^{h^2/16}$ in this range. For clarity, one
may bound $(8h)!$ by $2^{120h}$ and use $Q>2^{9216}$
from $512^{1024}$. Thus no alternating fixed group
supplies this factor.

In a matrix group of degree at most 512 outside
characteristic $p$ the first observation contradicts
[TorusRank (2)](TorusRank.md). Within characteristic
$p$, an exceptional or half row is excluded by
TorusRank (1), since a torus has rank at most eight
and $(q-1)^5>(248!)^2$. Small classical rows are
excluded in exactly the same way. For linear or unitary
dimension at most seven the full matrix torus has rank
at most seven. For symplectic and orthogonal dimension
at most fifteen the eigenvalue multisets on isometries
are closed under inversion, since the matrix is conjugate
to its inverse transpose. At most seven free reciprocal
pairs occur. For elements killed by $m=q-1$ there are
at most $2^{15}m^7$ possible multisets: order the reciprocal
pairs, leaving only the eigenvalues $\pm1$ on the remaining
positions. For example one may count
$\sum_{i=0}^7 (16-2i)m^i\le 2^{15}m^7$. The proof of
TorusRank (1) now gives the upper bound
$(15!)^2 2^{15}m^7$ on an abelian section of exponent
$m$. This falls short of $m^{13}$. These small tests
work for the ambient group or a smaller natural block
in its fixed group, and include all low-dimensional
triality issues.

For a remaining classical host use
[TypeAFactors §3](../outer/TypeAFactors.md) and
[EvenFactors §§2–4](../outer/EvenFactors.md). If a large
block of dimension $e$ has simple quotient $J$ and is
in characteristic different from $p$, then $e\le512$.
Indeed if $e\ge32$, the elementary abelian section at
its defining prime has rank at least $e^2/32$ and
embeds as a section in a matrix group of degree $h$
in the other characteristic. Thus $e^2\le64h$ by
LargeAlternating §2. The case $e<32$ already has the
bound. This excludes wrong characteristic by the first
observation above.

Now the parameter is $q$ by the Sylow center calculation
in TypeAFactors §2. The remaining numerical comparisons
in NaturalSections §2 work unchanged. In the comparison
of linear or unitary dimension $a$ with formed rank $r$,
the exponents give $r\le3a/4$ for $a\ge8$. Indeed
$(3a/4)(3a/4-1)\ge a(a-1)/2$ for $a\ge4$.
The inequality $q^{a/4-1}>64(a+1)$ follows at $a=8,9,10,11$
from $q\ge Q$ and then by steps of four. For the signs
and the odd orthogonal versus symplectic test the same
proofs need only dimension at least eight or rank at
least three. This establishes the two tests, including
the support statements of NaturalSections §4.

## 3. Smaller frames

Retain the constructions and notation of
[ClassicalFrames](ClassicalFrames.md). Use just one
component or two components with matched signs on
the fifteen summands. On each of them require

* natural dimension at least 64 and parameter at least $Q$,
* each nonzero summand in (1) there of dimension at least
  four, hyperbolic in a formed space, with at least four
  unused dimensions,
* each individual summand sign a supported lift of order
  two in its component.

The signs used in this proof have nonzero summand
dimensions four or eight. A standard choice uses fifteen
summands of dimension four, available even in a
64-dimensional nonsplit orthogonal space since its
Witt index is at least 31. Each of the two eigenspaces
of a nontrivial row has dimension at least 32. Thus for
$c$ in this frame every block needed at $X_t$ in
ClassicalFrames §2 has the dimensions and parameter
of §2 above. The transported components are naturally
identified by that section. The four simultaneous
eigenspaces used in (3) of ClassicalFrames have
dimension at least eight. In each of the fibers there
are two columns, counting the unused zero column for
the trivial fiber. That proof therefore still gives the
odd-core intersection: each of the two sign eigenspaces
has dimension at least sixteen in an active component,
and the joint spaces are large enough for the generation
argument in ClassicalFrames §3. The same proof gives
test (5) of TripleBalance. Hence [TripleBalance](TripleBalance.md)
supplies $W(E)$ and $[U_t,E]\le W(E)$.

We detail the changes in comparing these groups, since
two disjoint standard frames need not be available.
First fix one component and one standard decomposition.
Changing the lift on one summand preserves a common
eight, the rows vanishing on that summand. Hence it
preserves $W(E)$ by TripleBalance. The eights need
agree only modulo $U_t$, by odd lifting and normalization
under $U_t$ as in TripleBalance §3.

The preimage of the simple coordinate group normalizes
the resulting $W(E)$. Indeed the special group is
generated by operations supported on the sum of at
most two of the sixteen summands, counting the unused
space. For a linear space take elementary matrices,
for a unitary space take special groups on orthonormal
pairs, for a symplectic space use the one-pair and
two-pair operations. In the orthogonal spaces take
hyperbolic bases in each summand and leave the anisotropic
remainder in the unused space. Then each $X$ or $T$
operation of B5 Orthogonal §1 has the required support.
All these operations may be taken on $p$-generators.
For an operation on two summands with columns
$\lambda,\mu$, the eight on which $\lambda=\mu$
acts by scalars on their sum. It commutes with the
lifted generator by uniqueness of $p$-lifts. For one
summand take any eight. Thus each generator preserves
the completion by the common-eight rule. So do the
central corrections.

Standard decompositions are conjugate under these
operations on the simple quotient. Use bases or
hyperbolic bases, correcting the determinant in
the unused space for linear or unitary groups.
For orthogonal groups correct determinant and spinor
sign by reflections of the two norm classes there,
available since the unused space has dimension at
least four. The residual types agree by cancellation
of hyperbolic pairs. Hence the result is independent
of all standard choices in the component. Larger
summands of dimension eight can be changed to four,
one at a time by taking a hyperbolic four-space in
the summand or an ordinary four-space in the linear
case. Transfer the remaining dimensions to the
unused space. Every step preserves a common eight.

Standard frames on different single components give
the same group by the disjoint comparison (4) of
TripleBalance. Indeed the whole coordinate of a first
frame is unused by any member of the second, so the
needed blocks in the mixed test of ClassicalFrames §2
have the required sizes without any additional space.

## 4. A diagonal comparison

Suppose now that $E$ acts on two components. Let $E_1$
be its first coordinate by itself, using exactly the
chosen involutions on that coordinate. In $X_t$ these
two groups commute and intersect trivially. Use simultaneous
lifts. They normalize one another's completions by definition.
We claim
$$
                              W(E)=W(E_1).                    \tag{2}
$$

For $c\in E_1^\#$ take any hyperplane $F$ in $E$,
regarding both systems as labeled by the same four-space.
Choose $i,j\in F$ independent modulo the row labeling
$c$. This is possible since $F$ has dimension three.
Then
$$
                        U_i\cap U_j\cap H_c\le U_c .          \tag{3}
$$
In fact on the first component the signs restrict
independently on the two eigenspaces of $c$, by the
same column test as in §3. On the second component
the whole space is available. Apply the proof of
ClassicalFrames (3), using these three large special
blocks at $X_t$. It gives the required trivial
intersection of odd cores in $X_c$. Conversely
for $c\in E^\#$ and $F$ a hyperplane in $E_1$
make the same choice. Only the two eigenspaces
on the first component are used, and (3) again holds.

The proof of TripleBalance (4) now applies. Each fixed
group $C_{W(E)}(c)$ for $c\in E_1^\#$ is generated by
its hyperplane fixed subgroups under $E$. Each such
subgroup is in $U_c$ by (3) using the pair chosen for
that hyperplane. Thus $W(E)\le W(E_1)$ by hyperplane
generation under $E_1$, and conversely. This proves
(2). In particular no assertion about an arbitrary
independent pair whose restrictions could coincide
is used.

## 5. Transport and the proper normalizer

We have now obtained $W(t)$ for a component of dimension
at least 64 over parameter $q\ge Q$, with the normalization
and commutator conclusions of ClassicalFrames (5).
If $d\ge128$ and $q\ge Q^4$, then for every involution
$x$ commuting with $t$,
$$
          W(x)=W(t),\qquad X_x\text{ has an odd classical
           component with dimension }\ge d/2
                     \text{ and parameter }\ge q^{1/4}.       \tag{4}
$$
Use ClassicalFrames §5, choosing the standard frame of
§3 on a natural fixed block of dimension at least $d/2$
and parameter at least $\sqrt q$. The block is identified
on the other side by §2. Each supporting component has
at least its dimension and at least the square root of
its parameter. On either side a summand of dimension
four is transported to one of dimension four or eight,
with the unused space of dimension at least four.
In a formed ambient space the summands are hyperbolic.
For dual pairs this follows from the paired description.
For restriction of scalars a totally isotropic half-space
remains one of half the new dimension, also for a
Hermitian trace construction. Scalar extension preserves
hyperbolic pairs. All changes are among the rows of
NaturalSections §4, and in a formed ambient space a
linear unformed block occurs only with its dual. The
individual lifted signs have order two on each coordinate
by the rank-one construction in ClassicalFrames §5,
so (2) is available for the diagonal case. This proves
(4).

Finally repeat ClassicalLift §§2–4. In $Y=N_G(W)/O_{2'}(N_G(W))$
with $W=W(t)\ne1$, the component $L$ there has dimension
at least $d$ and parameter at least $\sqrt q\ge Q^4$,
by §2 above. The small signs in the chain (5) of
ClassicalLift have supports of dimension at most eight.
For each already reached involution the spare component
from $L$ in its actual centralizer modulo odd core
has dimension at least $d-8\ge128$ and the same parameter
as $L$. This permits (4) at the next step, exactly
as in that chain. For the choice of the sign centralizing
an arbitrary $\bar b$ use a natural block of dimension
at least half that of $L$ with parameter at least
the square root of its parameter. There is no separate
order assumption on $N_G(W)$. The same strong-embedding
contradiction proves $W(t)=1$ and the assertion about
the canonical lifts follows.

All arithmetic with fourth and eighth roots here is
equivalent to comparison of integer powers. The largest
new absolute constants are fixed factorials and powers
or use the supplied integer $B$. The sole additional
group searches, beyond those in ClassicalLift and
TorusRank, concern one or two systems of sixteen rows
and their three-dimensional subspaces.
