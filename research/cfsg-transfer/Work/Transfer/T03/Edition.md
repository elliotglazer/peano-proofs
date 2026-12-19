# Tori, geometric conjugacy and the two rational centralizer calculations

This note concerns §§4 and 7 and the torus input to §35 in the
[assembled paper](../../Papers/transfer.tex), version
`21115db5cceb25fff3bce4fcfbb27600ee69eb6c`. The application numbers
refer to [the inventory](../APPLICATIONS.md). References to the
matrix arguments use the [fixed source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG).
The claims about algebraic varieties below are ordinary mathematics
over algebraic closures of prime fields. We specify which point
statements pass to the arithmetic argument.

## 1. Edition and hypotheses

The text used is J. S. Milne, *Algebraic Groups. The Theory of Group
Schemes of Finite Type over a Field*, Cambridge Studies in Advanced
Mathematics **170**, Cambridge University Press, 2017,
[DOI 10.1017/9781316711736](https://doi.org/10.1017/9781316711736),
ISBN 9781107167483. The links below give the author's copy of the
2017 book with that imprint. The [edition history](https://jmilne.org/math/Books/iag.html)
distinguishes the preliminary draft and the corrected 2022 printing.
The comparison uses the [2017 corrections](https://www.jmilne.org/math/Books/iag2errata.html)
and the [further corrections to the reprint](https://jmilne.org/math/Books/iagerrata2022.html).
The statements used are those of the 2017 text with the following
qualification to 1.45.

* [Theorem 1.45](https://www.jmilne.org/math/Books/iAG2017.pdf#page=31)
  with its correction takes a closed subgroup of the group of
  \(k\)-points to the reduced algebraic subgroup supported on its
  closure in the scheme, with just those \(k\)-points. Here the
  ambient group is \({\rm GL}_N\) over an algebraically closed field.
  The corrected formulation specifies the support and gives geometric
  reducedness. [Proposition 1.26](https://www.jmilne.org/math/Books/iAG2017.pdf#page=25)
  identifies such a group with a smooth group variety. In particular
  no smoothness of the original centralizer equations is presumed.
  The product property and closedness from §4 give an irreducible reduced
  group for each component in use. Indeed two proper closed subsets
  covering its points would give two nonzero polynomial functions
  with zero product. The points are dense in the indicated support.
* The criterion in [9.19, p. 171](https://www.jmilne.org/math/Books/iAG2017.pdf#page=183)
  tests semisimplicity in a faithful representation over a perfect
  field. Every element used with order \(d\) prime to the
  characteristic is diagonalizable since \(X^d-1\) has simple roots.
  The same observation applies in every representation.
* [Corollary 17.36, p. 363](https://www.jmilne.org/math/Books/iAG2017.pdf#page=375)
  puts a semisimple point in a maximal torus.
  [Theorem 17.10, p. 354](https://www.jmilne.org/math/Books/iAG2017.pdf#page=366)
  conjugates any two maximal tori by a point of the group. The
  standing hypotheses in [§17b](https://www.jmilne.org/math/Books/iAG2017.pdf#page=365)
  and [§17c](https://www.jmilne.org/math/Books/iAG2017.pdf#page=373)
  are a connected group variety over an algebraically closed field.
  The proof of 17.36 puts the point in a Borel and uses the torus
  result in the solvable group. It does not assert a rational
  conjugator. Neither correction list changes 17.10 or 17.36.
  In particular the deleted Exercise 17-7 on fixed Borels is unnecessary.

In [§7, Contraction in type \(E_6\)](section.tex), use 17.36 on
\(C_G(A)^\circ\) in characteristic two, after proving \(e\) belongs
to that group. Since \(e^3=1\), a torus there contains \(e\).
Its points centralize \(A\) and \(e\) and are connected through 1.
Consequently
\[
        e^3=1,\quad e\in C_G(A)^\circ
        \ \Longrightarrow\ e\in (C_G(A)\cap C_G(e))^\circ .
\]
This is the entire sentence needed in [Amendment C](Centralizers.md).
It makes no claim that the initial family \(A\) is toral.
The span of the matrices in \(A\) takes at most \(78^2\) parameters
of matrix type. The bounded component formula of §7 applies twice.

The transfer uses only the displayed implication.
For the fixed sentence, elimination with all coefficient branches
gives a Boolean combination of tests on integers, in this case
reduced modulo two. In variable characteristic only divisors of
a fixed finite list of nonzero integers and the case where all are
units need be distinguished. Ordinary proofs in the indicated
characteristics show the corresponding closed arithmetic tests are
true. Each is a fixed numeral calculation provable in the base
theory. This argument neither assumes a software test succeeded
nor applies to assertions with a variable Frobenius exponent.

For §4 itself the ingredients are the finite residue constructions,
univariate gcd and grid arguments, evaluation ranks and finite
counting in that section. In particular the Lang assertion is proved
there for constructible graphs with the stated iterate, using the
product property and the semilinear bound. The component proof uses
the dimension of constructible fibres and the equation bound, including
monic projection with multiplicity. It does not appeal to a published
Lang theorem, a general rational parametrization theorem, a
characteristic-zero classification of finite subgroups, or an
arithmetic soundness theorem for algebraic geometry. See
[Amendment L](Lang.md) and [the component check](Reading.md).

## 2. The chosen torus and the Bruhat comparison

For the six adjoint matrix systems in [Blueprint/Chevalley 9–146](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Chevalley.lean#L9-L146)
let \(T\) be the root diagonals with independent simple labels in
\(k^\times\), and \(U\) the positive root group. This \(T\) lies
in \(G\). The simple coroot words act by the Cartan matrix on
labels. Its adjugate realizes all tuples of determinant powers,
and taking roots in \(k\) suffices even if the characteristic
divides that determinant. The simple labels recover the parameters
on the simple root lines, so \(T\) is a split torus. The root
curves give the product property for \(G\) by §4.

Here and below the Bruhat inputs are the matrix arguments in
[PositiveRootCollection 51–122](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/PositiveRootCollection.lean#L51-L122),
[BruhatDecomposition 60–147](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/BruhatDecomposition.lean#L60-L147)
and [BruhatCellFactorization 102–250](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/BruhatCellFactorization.lean#L102-L250).
They collect positive roots by the higher commutator roots,
cover by cells under simple multiplication, separate distinct
cells by descent, and give one expression \(t u\dot w v\),
where \(v\) uses the inversion set of \(w\). Uniqueness within
the cell uses the trivial intersection of \(TU\) with the opposite
unipotent group. All words and their comparisons can be enclosed
in a common finite layer.

If \(h=t u\dot w v\) satisfies \(h d_i=d'_i h\) for toral
tuples, compare the torus factors and the two unipotent factors.
Then \(w(d_i)=d'_i\), \(u\) centralizes every \(d'_i\) and \(v\)
centralizes every \(d_i\). In particular \(h=m\dot w\) with
\(m\) generated by \(T\) and the roots killed by the target
family. For the last assertion move \(v\) across \(\dot w\).
This gives the transporter version of
[FamilyBruhat 168–274](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Timmesfeld/Torality/FamilyBruhat.lean#L168-L274).
Varying a single \(d_i\) through \(T\) for the same centralizer element shows
\(C_G(T)=T\), by faithfulness on the root lattice and distinction
of Laurent characters over the closure. Hence \(T\) is maximal.
The two Milne results now put a semisimple point in this particular
\(T\), and the cell comparison already gives Weyl equivalence
of toral representatives. Equivalently, if two toral points are
conjugate then the two transported maximal tori in the centralizer
of the target are connected through 1 and are still maximal in
its identity component. Theorem 17.10 there gives a normalizing
conjugator. For a common centralizer the root and
torus subgroup just described is its component by the finite
coset cover in §7.

For application 7.14, \(x^2=1\) in odd characteristic gives sign
labels. Its rationality makes the Weyl orbit stable under the
diagram. The remaining choice of a diagram-fixed mask uses
[the sign calculation](Twists.md) with its [replay](sign_diagrams.py)
and [recorded values](../Checks/expected/T03-sign_diagrams.py.txt).
A stable orbit is not sufficient without that calculation.
With \(gxg^{-1}=t\) fixed, use the factorization
\(gF(g)^{-1}=m v\) at \(t\), with \(m\in C_G(t)^\circ\)
and \(v\) monomial. Put \(S=\operatorname{Int}(v) F\).
The power given by the diagram order is conjugated entrywise
powering by a positive field power. Solving \(z^{-1}S(z)=m\)
on the component gives \((zg)F(zg)^{-1}=v\).
Thus the same conjugation by \(zg\) identifies the two full
rational centralizers and transports their subgroup inclusions.
The further finite component comparisons are separated in
[Twists §4](Twists.md).

## 3. Graph representatives and the odd four-group

Here is a direct monomial reduction for the two involution
applications. In odd characteristic let \(x\) be either an inner
involution or an element \(x_0P\) of square one in the diagram
coset of \(E_6\). Write \(x=u n v\) with \(u,v\in U\) and \(n\)
monomial, including the diagram factor if present. This form
comes from the preceding cell by moving the diagonal and diagram.
If \(x\) is inner and centralizes a sign diagonal, all three
factors can be taken in its centralizer by §2 above.

Comparing the cells of \(x=x^{-1}\), after removing the same
right diagram factor when present, shows that the extended Weyl
element of \(n\) squares to one, hence \(n^2\in T\).
Conjugation by \(u^{-1}\) gives \(n r\) with \(r=v u\in U\).
Then \(n r n^{-1}=r^{-1}n^{-2}\). The left side is unipotent.
The triangular right side therefore has trivial diagonal, so
\(n^2=1\). The order of \(r\) is odd. Take the square root \(s\)
in \(\langle r\rangle\). Since \(n\) inverts \(s\),
\(s(nr)s^{-1}=n\). This gives the monomial needed in
[E7PairAdditiveCurve 32–67](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7PairAdditiveCurve.lean#L32-L67)
inside the prescribed centralizer.

If the extended Weyl involution inverts a root \(\beta\), the
conjugation on its rank-one group interchanges the two elementary
lines with reciprocal multipliers. For multiplier \(c\) from
upper to lower this is conjugation on the rank-one cover by
\(\left(\begin{smallmatrix}0&1\\ c&0\end{smallmatrix}\right)\),
scaled to determinant one. Call this matrix \(A\). Thus \(A^{-1}n\), using the rank-one image of
\(A\), centralizes this group. Diagonalize \(A\) within
\({\rm SL}_2(k)\), possible in odd characteristic. The new
monomial has Weyl action multiplied on the left by \(s_\beta\).
The negative eigenspace loses exactly the line of \(\beta\).
For the \(E_7\) pair use only inverted kernel roots of the first
sign, as in applications 7.23–24. This leaves the first element
fixed. The two intervals on the four-node path and the additive
curve argument in [the four-group calculation](Reading.md)
then apply, including in characteristic three.

In \(E_6\) use all inverted roots. When none remain, the fixed
space contains a regular vector. Otherwise some root vanishes
on that space, since a finite union of proper rational subspaces
cannot cover it, and the involution would invert that root.
Move the vector into the positive chamber by the finite Weyl
group. Its stabilizer there in the extended group preserves the
simple system, so in the graph coset only the diagram remains.
This gives \(tP\). In the numbering of the source the diagram
\(\delta\) interchanges \(0,5\) and \(2,4\), fixing \(1,3\).
The square-one relation gives reciprocal labels in each pair.
Torus conjugation sets both pairs to one. On the two remaining
sign bits the reflections in nodes \(1,3\) give the two elementary
shears, after again removing paired labels. Their pinned lifts
commute with \(P\). This gives the two representatives \(P,DP\)
with \(D=(1,-1,1,1,1,1)\) in simple labels, as in
[E6GeometricGraphInvolution 11–47](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/E6GeometricGraphInvolution.lean#L11-L47).

## 4. Both diagram centralizers

For applications 7.15–16 and [§35, the plane calculation](../T28/Seitz.md),
the unsigned assertion below works also in characteristic two. The
signed case uses odd characteristic. Write \(\theta=\operatorname{Int}(t) \delta\)
on \(G\), with \(t=1,D\) respectively.

For the length and positive system convention see [the finite root argument](../T28/Root.md).
The fixed Weyl group \(W^\delta\) is generated by the products
of simple reflections over the node orbits. Indeed a nonidentity
fixed element has a simple right descent, and every node in that
orbit is a descent. The nodes are orthogonal, so multiplying by
the orbit product drops length by its size. Each product has a
\(\delta\)-fixed lift using the pinned rank-one representatives.
Every root orbit is a translate of a simple orbit under this group.
For a nonsimple positive root \(\alpha\) use
\((\alpha,\alpha+\delta\alpha)>0\). Expanding the first argument
in simple roots gives a simple orbit whose pairings with \(\alpha\)
have positive sum. Its product of reflections lowers height,
keeping the root positive because a nonsimple root cannot be
supported just on mutually orthogonal simple roots. Negatives
are reached by reflecting the simple orbit. Consequently paired
roots are orthogonal and \(\delta\) acts trivially on every
singleton root group, by the fixed lifts.

A fixed Bruhat cell has \(w\in W^\delta\). Using a
\(\delta\)-fixed lift to compare torus factors gives the condition
that \(w\) fix the class of \(t\) modulo
\(\{c\delta(c)^{-1}:c\in T\}\). On the classes represented by
\(t\delta(t)=1\) this is just the action on the two sign bits.
Indeed the paired label products are one, and the single labels
are the bits. The paired simple reflections act trivially on
these classes, since a fixed neighbor sees the product of paired
labels. In the unsigned case all four orbit generators have lifts
in the identity component of the fixed group. For a singleton use the fixed
rank-one curves, and for a pair use their commuting simultaneous
curves with the two parameters matched by \(\theta\).

For the signed case the kernel of the action on bits is generated
by the conjugates in \(W^\delta\) of the two paired generators.
After killing these conjugates the quotient is generated by
\(s_1,s_3\), two involutions whose product has order dividing
three, and their two shears already give a group of order six.
The stabilizer of the bit vector \((1,0)\) is therefore generated
by this kernel and \(s_3\). The latter has a fixed rank-one lift
because the sign at 3 is positive. Every conjugate of a paired
generator is the reflection product for two orthogonal exchanged
roots. For such a pair the homomorphism
\(h\mapsto h\theta(h)\) from the first rank-one group has fixed
image and supplies a representative of this product. Its image
lies in the component by the generating root curves. This also
explains the paired generators in the unsigned case.

We now have a lift in the component for every possible \(w\).
Use that lift in the cell. Uniqueness makes the remaining torus
and both unipotent factors fixed separately. The fixed torus has
four free labels. For either unipotent factor choose the ordering
by height with exchanged roots adjacent. Exchanged entries commute.
Each fixed tuple thus uses simultaneous paired curves, and the
singletons on which \(\theta\) acts trivially. For a negative
sign on a singleton only the zero parameter is fixed. All these
curves are connected through one. This proves the two connectedness
assertions of [E6GraphCentralizerLang 38–125](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E6GraphCentralizerLang.lean#L38-L125)
without a fixed Borel theorem. For the odd graph coset both
representatives are fixed under \(F=\delta^\epsilon{\rm Fr}_q\).
The discrepancy of a geometric conjugator lies in this connected
centralizer, so the preceding Lang adjustment with \(v=1\) gives
the rational conjugator.

## 5. Single toral centralizers and the simultaneous pair in §35

Here is a short proof of the needed stabilizer fact. Let \(Q^\vee\)
be the coroot lattice, \(P^\vee\) the lattice dual to the root
lattice. The index is the absolute Cartan determinant. Suppose
\(a\in T\) has finite order \(d\) coprime to that index.
Using a primitive \(d\)-th root, express its simple labels by a
column modulo \(d\). Lift it to \(\lambda\in Q^\vee\), possible
by the adjugate identity. Put \(v=\lambda/d\). For \(w\in W_a\),
\(wv-v\in P^\vee\) and \(d(wv-v)\in Q^\vee\), so \(wv-v\in Q^\vee\).
Thus \(w\) lifts to an element fixing \(v\) in \(Q^\vee\rtimes W\).

For completeness the affine reflections in the walls
\(\alpha(x)=j\), \(j\in\mathbb Z\), generate this last group.
Parallel walls at distance one in the \(\alpha\)-coordinate give
translation by \(\alpha^\vee\). The arrangement is invariant, and
in any bounded box only finitely many walls occur. Pick one chamber.
Its wall reflections act transitively on the chambers, by following
a segment crossing one wall at a time, with generic endpoints.
Each wall reflection of the arrangement is therefore conjugate to
a generating one. The action is free. In a shortest word in the
initial wall reflections, consecutive prefix chambers cross the
walls obtained by carrying the respective initial walls by the
previous prefixes. If a wall repeats, equality of the two conjugate
reflections deletes the corresponding two letters. A nonempty such
word cannot return to the original chamber, since at least one wall
separates the ends. Two chambers incident with \(v\) can be joined
by crossings in a small box about \(v\) missing the walls not through
\(v\). Freeness now gives that the point stabilizer is generated by
the reflections through \(v\). These arguments use only rational
segments, with a finite avoidance of intersections of walls in
the box. Projecting to \(W\) shows that \(W_a\) is generated by
the reflections in roots trivial on \(a\).

By §2 above their rank-one lifts belong to the root kernel group,
so \(C_G(a)=C_G(a)^\circ\). This proves the assertion in
[§35 at \(E_8\) and \(F_4\)](../T28/Seitz.md) for the elements
of orders five and three, both Cartan determinants being one.
It also applies to the split sign cases in [Twists §5](Twists.md).
No such criterion is asserted here for a pair of independent
characters.

For [application 35.18](../APPLICATIONS.md#section-35) take
\(q=2^f\), \(f>0\), \(G\) of type \(E_7\) or \(E_8\), and
\(a,b\in G^F\) commuting with \(a^p=b^p=1\), \(p\) an odd prime
not dividing \(q^2-1\). The geometric claim holds even for arbitrary
commuting diagonalizable \(a,b\) in \(G(\overline{\mathbb F}_2)\).
Every such \(a\) has odd order, being diagonalizable over a finite
extension. Take it into \(T\) by 17.36 and 17.10. The determinants
are two and one respectively, so its centralizer is connected by the
preceding proof. The same two Milne results in that centralizer
conjugate \(b\) into \(T\) while fixing \(a\), since \(T\) is still
maximal there. This transfers as a **fixed** sentence in characteristic
two using matrix diagonalizability. There is no quantifier over
orders of elements in that sentence.

Keep the actual \(F={\rm Fr}_q\) for the next step. Write
\(a'=g^{-1}ag,\ b'=g^{-1}bg\) in \(T\). The element \(g^{-1}F(g)\)
transports \(F(a'),F(b')\) to \(a',b'\). By §2 write it as \(m n_w\)
for the canonical representative \(n_w\), with
\(m\in M=C_G(a',b')^\circ\). Then
\(\sigma=\operatorname{Int}(n_w)F\) fixes both targets and
preserves \(M\). Solve \(z^{-1}\sigma(z)=m\) in \(M\) by §4.
For \(g_0=gz^{-1}\),
\[
              F(g_0)=g_0 n_w,\qquad
       g_0^{-1}(a,b)g_0=(a',b') .
\]
Conjugation by \(g_0^{-1}\) maps \(G^F\) onto \(D=G^\sigma\).

The full \(G^F\) equals the rational root-generated group here.
Unique Bruhat coordinates put the unipotent parameters and simple
torus labels in \(\mathbb F_q\). The Cartan determinant is prime
to \(q-1\), so the coroot words now realize all such labels over
this same field. In either simply laced system each simple root
is a sum of two roots, using a neighboring node and its negative,
and likewise for each negative simple root. The corresponding
commutator coefficient is \(\pm1\) and no higher root occurs.
Thus this group is perfect, even at \(q=2\). It follows that the
image is exactly \(\Gamma=D'\).

This supplies the data in [LangPairAt 315–322](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGExcLangPairAt.lean#L315-L322)
used at [GGExcCompLiftRestInputProof 196–235](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/StandardType/GGExcCompLiftRestInputProof.lean#L196-L235).
In [LangTorus/Defs 27–83](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/HardMathSupport/Timmesfeld/LangTorus/Defs.lean#L27-L83)
take the untwisted field map \(F\), the above \(n_w,g_0\), root
permutation \(w\), and all elements killed by \(p\) in
\(T^\sigma\cap\Gamma\). For \(t\in T^\sigma\) one has
\((w\alpha)(t)=\alpha(t)^q\). Finiteness follows from the displayed
conjugacy, and \(p\ge5\) since \(3\mid q^2-1\). This gives the
specified model without a separate Sylow table computation for
placing the pair. The later rational component and field restrictions
in §35 remain as stated there.

Within these applications the only outside algebraic group results
needed here are those identified in §1. The ordinary matrix
identities use the linked root arguments. The sign calculation uses
the existing finite replay. No further edition or computation check
is outstanding for these geometric steps.

## 6. Addendum on the revised §7, 19 December 2026

The preceding record concerns the assembly named at the head of this
file. This addendum gives the Protocol_A tracked author verification
of the changes in [the section source](section.tex). The SHA-256
of the revised file is
`58c052299f5d381e90b51c6d1d25594ce6712565363cb2cb328d60a836839e60`.
The prior section had SHA-256
`120ec89b61b0d35d087201801e6b3f7441c4b01b6540848ff19cdae1a4594014`.
The text above this addendum had SHA-256
`30a96832e7dd98f6a2925ab6b6d4ba08b7df29b1946680345c51c7560c0f33f8`.
The section retains its 498 lines, three labels and 26 source
application locations. The recheck concerns the following arguments.

* [Lines 205–218](section.tex#L205-L218), applications 7.06, 7.08–09.
  Rechecked the [2017 text](https://www.jmilne.org/math/Books/iAG2017.pdf)
  at 1.26, 1.45, 9.19, 17.10 and 17.36 and both correction lists
  in §1. Use the [corrected 1.45](https://www.jmilne.org/math/Books/iag2errata.html)
  on the closed point subgroup in the general linear group. Its
  reduced structure is smooth by 1.26. The product property gives
  connectedness of the component as in §1. In characteristic two
  the matrix \(e\) has the separable annihilator \(X^3-1\). The
  torus through \(e\) in the identity component of the hyperplane
  centralizer lies in the common centralizer of the hyperplane
  and \(e\). This justifies the second component membership
  in [Amendment C](Centralizers.md). Only that implication, for
  the bounded spanning tuple, passes by fixed field elimination.
* [Lines 266–300](section.tex#L266-L300), applications 7.14 and 7.20.
  The target tuple determines the kernel roots after moving the
  right unipotent factor across the Weyl representative. The resulting
  group \(M\) has the product property and finite index in the common
  centralizer. The product property puts \(M\)
  inside one closed coset of \(Z^\circ\), hence inside \(Z^\circ\).
  Conversely \(Z^\circ\le M\) by minimality among constructible
  finite-index subgroups of \(Z\). For the whole torus no
  nontrivial root survives.
  Thus 17.36 and 17.10 apply in \(G\) to move the involution into
  this particular maximal torus, with no connectedness assumption
  on its full centralizer. For the diagram action the stable
  orbits have representatives with masks \(0,4\) for triality
  \(D_4\), \(0,20,2\) for \(E_6\), and \(0,1,2,3\) for split
  \(E_7\), by [the sign argument](Twists.md) and its unchanged
  [recorded calculation](../Checks/expected/T03-sign_diagrams.py.txt).
  For each representative \(z\in M\le C_G(t)\) preserves the target
  under conjugation. From \(z m=S(z)\) we get
  \(zgF(zg)^{-1}=z m v F(z)^{-1}=v\).
  In the exceptional map application at [lines 345–353](section.tex#L345-L353)
  the constructible inverse image of \(M\) under the twisted map on
  \(Z\) has finite index, so contains \(M\). The square of the
  twisted map is conjugated positive powering, also for \(a=0\).
* [Lines 307–322](section.tex#L307-L322), applications 7.15–16.
  Sections 3–4 give the reduction to the two classes by torus
  conjugation and the two shears, and fixed lifts for their stabilizers.
  The paired generators lift by multiplying commuting rank-one
  elements interchanged by the involution. The signed case uses
  odd characteristic, whereas the unsigned lift works also at two.
  Both representatives and the source involution are fixed by
  the stated rationality map. Hence \(gF(g)^{-1}\) centralizes
  the target and \(F(zg)=zg\) follows by Lang there.
* [Lines 394–410](section.tex#L394-L410), applications 7.21–26.
  The reduction in §3 keeps both the unipotent conjugator and
  the odd-order square root inside \(C_G(x)\). Each subsequent
  rank-one operation uses a root trivial on \(x\). The
  [additive curve calculation](Reading.md) therefore applies to
  the original pair by conjugation, including at three. The
  finite rank argument still requires only the transferred
  surjectivity of one coordinate in a suitable basis.
* [Lines 302–305](section.tex#L302-L305), the torus steps in
  applications 35.13 and 35.17–18. The comparison used
  [the plane and pair arguments](../T28/section.tex#L277-L337)
  at SHA-256
  `1b1e86b66ed59510319c7ce988f456506499cf2de3b63f4cf282395d9fbea69d`
  and [the field conditions in S5](../T28/Seitz.md). The orders
  five and three are prime to the respective Cartan determinants
  in \(E_8,F_4\). The unsigned \(E_6\) case uses §4 of this note.
  For the pair in characteristic two, the first semisimple
  element has odd order, coprime to the determinants \(2,1\).
  Its connected centralizer contains the same maximal torus,
  so the second element can be moved there while fixing the first.
  The assertion with two commuting diagonalizable matrices has
  fixed size. The separate step with variable \(q=2^f\), \(f>0\),
  uses Lang on the identity component of their common centralizer.
  For \(g^{-1}F(g)=m n_w\) and \(z^{-1}\operatorname{Int}(n_w)F(z)=m\)
  this gives \(F(gz^{-1})=gz^{-1}n_w\), the orientation required
  in §35. The root descent and perfectness check in §5 covers
  \(q=2\) as well.

The references to §4 use its component and Lang arguments with
unchanged hypotheses. No new finite computation is required. The
scope is the revised section and its indicated applications. The
assembled manuscript and the release have separate records.
