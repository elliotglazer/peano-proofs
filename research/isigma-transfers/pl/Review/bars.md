# Uniform lower bounds for collar bars and the last seam

This checks the tensor and lower-bound steps for the dimension-four obstruction
in first-order $I\Sigma_1$. The issue is a **variable** number of copies in a
single bar layer. The final number of seam changes is fixed.
The transfer of this step holds. It uses the mixed module map at sewing and the
ordinary-base truncation argument, including for unbounded inputs.

## Texts and scope

All unqualified line numbers refer to
[PL4 v1.27.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex).
The table gives SHA-256 of the checked reading copies. For the developing
section it fixes the stated proof locations, independently of later additions.
In the expanded `D.tex` with SHA-256
`4a6fa6a0bda3110c2a7044fd57cf35d59e1e76ac55eb601a55a58ad2b110938b`
the same 397 lines through the seam argument agree verbatim.

| Text | SHA-256 |
|---|---|
| PL4, commit `6edd00c8bd8b5f804e899241593ad09293353378` | `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e` |
| [D.tex](../D.tex), through the paragraph after `D:seam` | `3905a15badcddc200a1a88b293cf341dcb4dfa76a6c3b531fdee717a748ad229` |
| [D-notes.md](../D-notes.md), especially “Iterating a relative bound” | `6004c3769dafb22a200b4d2c2a0e06d3fa83a33df3daa4cf8b7d7162916e193b` |
| [Proposed insertion after the seam lemma](bars.tex) | `014ea48712dabdc263aba2273eaeb78f371cf22fe68e622a9ca533c774696ba2` |

The internal inputs are the dg and coherent word models, the indicated
single-factor estimates and the monoidal and geometric identifications of PL4.
The proofs below check how these estimates combine. In particular this does
not independently prove the jet representation calculations, the planar
decomposition or the geometric and width estimates in the page proof.
No external theorem or computational search is used here.

### 1. The induction and the truncation

Write $\delta=h+q$, with the differential of bidegree $(1,0)$ and signs
from $h$. The shift $[r]$ lowers $\delta$ by $r$. All tensor totals are
direct sums. In lines 4636–4652 putting all tested prefixes on one table
gives a common expression for their vanishing, but “every cycle below
the bound has a primitive” still has a universal input followed by an
existential output. The PA induction there does not itself transfer.
It suffices to replace the words at 16928–16940, 19848–19865 and 20377–20393.
In particular we need no induction on arbitrary chains of strict maps.

Here is the ordinary calculation of [D.tex](../D.tex), `D:ordinary`,
with the support and sign details. Let $S$ be in $\delta=0$ with even
$h$, and $X$ a left complex, retaining a right $S$-action when needed.
Suppose $M\otimes_S^{\mathsf L}X\ge b$ for each ordinary graded right
module $M$. The module tests here and below are schemes on the given
positive presentations. Resolve $X$ by free cells over $S$ or $S^e$.
Forgetting the right action, each graded piece is flat on the left.
For a bimodule cell this follows by tensoring over the field with the
passive coefficient, using `D:fieldtensor`. Cell filtration also compares
ordinary tensor of $X$ with derived tensor for every right complex.

Let $Q$ be the quotient truncation with $Q^b=X^b/dX^{b-1}$, and
$L=\ker(X\to Q)$. The regular test shows $X\simeq Q$. For each $M$
the inclusion
$$
       M\otimes_S dX^{b-1}\longrightarrow M\otimes_S X^b
$$
is injective. A kernel element lifts to $M\otimes_S X^{b-1}$, where it
is a cycle. It is a boundary by the assumed test, so its image in the
left side is zero. Thus $M\otimes_S L$ is acyclic, including surjectivity
at its last term by right exactness. The same injections for $M\subset M'$
and flatness of $X^b$ give flatness of $L^b$. All earlier terms of $L$
are already flat.

For any right complex $P$ take a written cycle of degree $t$ in
$P\otimes_S L$. Start at a lower support bound $j$ read from the finite
sum, allowing the term there to be zero. In particular the procedure
never has to decide a negative equality test in a quotient. By flatness
the leading class lies in $H^{t-j}_\delta(P)\otimes_S L^j$. In the
next component its $L$-differential is zero modulo $P$-boundaries.
The tensor sign here acts on the $P$ entries by $(-1)^h$, an invertible
map on their cohomology which commutes with $S$ because $S$ is even.
Apply the ordinary test to $H^{t-j}_\delta(P)$ shifted to degree zero,
keeping the internal grading. Exactness of its tensor with $L$ gives a
preimage one $L$-degree earlier. Lift it to $P$-cycles and include the
tensor sign. Subtracting the total differential produces nothing at
$j-1$ and leaves a $P$-boundary at $j$. Remove that boundary too.
This increases the lower support bound until it exceeds $b$.

In this descent the ordinary test module has names consisting of cycles
with their equations, modulo witnessed boundaries. The tensor equations
involving kernels, images and cokernels use finite sums of their defining
relations. Thus the increasing-support history tests only equations
and positive membership data. No upper bound on $P$ is needed.
The termwise exact sequence of ordinary tensors for $L,X,Q$ and the
corresponding field bars now give
$P\otimes_S^{\mathsf L}Q\simeq P\otimes_S Q$. In a word with initial
$P\ge a$ and bounds $b_i$ replace the factors simultaneously by $Q_i$
and the first input by its quotient truncation at $a$. The field bars
preserve these replacements by the total length filtration. Augment
left to right using the just-proved comparison with an arbitrary prefix,
keeping the later field bars. The final ordinary tensor has no terms
below $a+\sum_i b_i$. A cycle and any boundary correction travel through
the list by the positive comparison rule of `D:positive`.

A test showing the need for the unbounded comparison is
$S=k[t]/t^2$, $P^i=S$ for every integer $i$, $Q^j=S$ for $j\ge0$
and zero below, all available differentials multiplication by $t$,
with $q=0$. Here $P$ is acyclic and $Q$ is termwise free.
In total degree zero the entry $t$ in $Q$-degree zero is a cycle.
A primitive would have scalar parts $a_j$ in the entries of degree
$(-1-j,j)$. Then $a_0=1$ and $a_j+(-1)^j a_{j-1}=0$ for $j>0$,
impossible for a finite sum. Thus mere termwise flatness of a
bounded-below cochain complex would give an incorrect comparison.
This example does not satisfy the ordinary **derived** tests with
bound zero. For instance $Q\simeq k$ and the free resolution of $k$
with multiplication by $t$ in nonpositive degrees gives negative
cohomology after tensoring with $k$.

### 2. Normalizing all junctions

For the relative bar in lines 3106–3165 and `D:seam` see the detailed
[TeX insertion](bars.tex). In brief, replace $A\to B$ by a free
extension, and the modules after the initial right input by semi-free
modules. The graded $A$-complement of $A$ in $B$ consists of words
with at least one new letter. Thus the normalized interior entries
model $C=\operatorname{cofib}(A\to B)$. A whole ordinary suffix of
module factors over $B$ preserves equivalences on its left. The same
holds over $A$ for suffixes containing the $C$ factors. Filter by the
sum of the letter weights, including the new algebra letters in the
second case. At fixed weight a free left module with passive field
factors remains, so killing a cycle in a tested cone needs just one
descent. This uses lines 3042–3066, 3083–3096 and `D:fieldtensor`.

Contract the rightmost remaining relative diagonal, using the whole
preceding part as the input. The extra unit homotopy need only be
$A$-linear. Its augmentation is $B$-linear and the suffix preserves
the equivalence. Hence the augmented words are linked by a list of
equivalences, each known by the same single calculation. The regular
diagonal with base field gives the comparison to derived tensors.
The normalized simultaneous bar is filtered by the **sum** $r$ of
lengths, with the signs of 3114–3123 and 3167–3169. At each fixed length
tuple the ordinary word over $A$ also computes the derived one by
the suffix argument over $A$. In particular when $A=S$, $B=U$,
$S\to U$ strict and the $s$ module factors $X$ each have relative
bound one over $S$, a layer on $P\ge0$ has lower bound
$$
                  s+r-r=s.
$$
This applies to $s=0$ without inserting any junction. For a single
$U$-junction and last factor of bound $b$, the same argument gives
$b+r-r=b$, proving passage of its bound from $S$ to $U$.

All replacements here are simultaneous on specified words. No stage
presupposes contraction of a shorter suffix of unknown support. For
length $r$ at $s$ junctions the length tuples lie among $(r+1)^s$
lists, including the empty list convention. Differential dependencies
of each free letter are in its finite derivation. The weights and the
initial maximum are read from the input. For actual lifts a new weight
or subsidiary length can be chosen inside the proved single transition.
The number of nested transitions in these proofs is fixed.

## Applications before restoring the seam

The following uses are distinct. In particular the called result about
ordinary rings is not being applied directly to a sewn algebra.

* **§25, 16082–16147, 16367–16389, 16417–16451, 16507–16541, 16778–16786,
  16893–16955.** The inputs are strictness of the individual
  $J_i\to C_i\to E_i$ and the stated tested degree-one calculations.
  The first two pants extensions $S\to S^*,S\to S^\#$ use a
  fixed list of at most three changes at separate factors.
  For $T=J_I$, $D=C_I$, $F=E_I$ the factor $D/T$ has bound one
  over $T$. The same holds for $F/D$ by first inducing a
  nonnegative $T$-test to $D$. Thus the later layers at 16928–16933
  have bound $b+1-b=1$ by the ordinary calculation. Their quotient
  cannot kill $H^1_\delta$ of the leading layer. In the transverse
  comparison both units identify $H^0_\delta$ with the original
  ordinary test and the map on $H^1_\delta$ is injective by the
  transverse gauge calculation. The cone has lower bound one.
  This gives the ordinary $S$-tests for $S^*\to S^\#$.
  For $S^\#\to R_U$ the tests are those of the entire boundary
  calculation, with the proper-subset hypothesis or the required
  first-jet inversion for all three cuffs. Pass from ordinary
  tests over $S$ to arbitrary nonnegative ones by §1 above,
  then from $S$ to the relevant source by §2. Reverse the bars
  for the other side. The proof thus avoids using arbitrary-length
  strictness composition in deriving the single-seam premises.

* **§§26–28, 17029–17102, 17185–17219, 18180–18191, 18317–18341,
  18367–18424, 18428–18479.** For the collar diagonal over the placed
  objects, the normalization at 17058–17070 uses the same relative
  diagonal. In a category, use the matching object indices at
  each junction and representables in place of the outer free
  factors. The extra identity is at the exposed object and each
  cell tests by evaluation. The alternating normalized quotient
  can be retained as the indicated cube of linear kernels. In a
  layer with $n$ reduced kernels use the sum $m$ of all subsidiary
  tuple lengths. There are $n$ lower bounds one and $m$ reduced
  factors of lower bound one, against $[n+m]$. An unreduced or
  transported coefficient contributes at least zero. At fixed
  tuple lengths the coefficients are over the field and the
  linear functor acts on the remaining variable, so apply
  `D:fieldtensor` directly to the coefficients together with the
  fixed tested term. This replaces the arbitrary splitting
  at 17096–17098. A finite vector needs only finitely many block
  strings and finitely many retraction witnesses. In the cable
  calculation the two band tests and scalar comparisons are a
  fixed number. The unit cofiber on the special block uses one
  reduced factor without its shift and hence has bound one there.
  The other blocks only require bound zero. No further lower
  bound on a cable algebra is used to prove its own exterior
  bound. The first exterior comparison is on the two bands.

* **§29, 18587–18624 and 19589–19593.** At this step only ordinary
  fractions have been taken. Their degrees are $(0,0)$.
  With $H^{h>0}(R'_{\mathrm o})=0$, use the subalgebra truncated
  at $h=0$ with cycles there and restrict the test module to it.
  Good upper truncation in $h$ at $j$ is a submodule, since
  algebra elements have $h\le0$ and those at zero are cycles.
  It preserves the vanishing at $\delta<0$ by the componentwise
  cohomology calculation. A finite tested cycle and its equations
  use finitely many module entries, so take $j$ strictly above
  their $h$ values, with $j\ge0$. Any primitive obtained in this
  test maps back. This does not require uniform upper bounds as
  $j$ varies. In particular do not impose an upper truncation as
  a module over the later inverse of $t_1$, which raises $h$.
  The page estimate for the images of pure labels, including its
  width argument, is a separate input to this passage.

* **§30, 19684–19740, 19792–19846, 19848–19884.** Keep the eleven
  $J_l$ separate in the ordinary base $J_{\rm m}$. The repeated
  series are part of its map to $J_P$. On the other side the
  three charts are free with bases $1,d,z,dz$ before matching,
  and their additional denominators and the two cable denominators
  are ordinary localizations. This proves flatness of
  $S_H\otimes J_{\rm c}$ over $J_{\rm m}$ by clearing a finite
  list of denominators, without needing flatness of $P_{\rm f}$
  over that ring. Write $D=E_{\rm m}/J_{\rm m}$ for the cofiber.
  Testing over separate tensor factors uses eleven fixed steps
  for the unit comparison, giving relative bound one on $D$.
  The factor $V=Q\otimes R_{\rm c}$ has relative bound zero by
  the product and cable tests. In the length-$s$ layer start
  with $P_{\rm f}\ge0$, apply §1 to the $s$ copies of $D$ and
  $V$, and subtract $s$ for the suspension. The resulting bound
  zero gives injection from length zero. In that length the
  first comparison in 19868–19871 has nonnegative cofiber and the
  second tests the polygon cofiber of intrinsic bound one against
  $V$. Thus the two maps inject at zero, as required for the
  matched scalars.

For each increasing length filtration here, if an element of the
initial layer has degree $d$ and a proposed primitive in the whole
bar, pass the primitive to the quotient by the initial layer. It is a
cycle of degree $d-1$. A lower bound $d$ in all later layers allows
one to remove its top component by a lifted primitive and descend
through the quotient. The remaining primitive belongs to the initial
layer. This proves the asserted injections by positive histories.

### 3. Finite chart tests used in §25

Two further checks bear on the test by **arbitrary** ordinary modules
at 16518–16529. In the all-module variant of 16632–16786, take any
module over the chosen ordered chart. The Laurent identity in
16653–16674 requires only $r(D+1)$ consecutive powers starting at
zero, where $r$ is the number of distinct Laurent exponents in the
displayed expression and $D$ bounds all polynomial degrees.
Indeed for exponent $a$ apply
$\prod_{b\ne a}(T-\alpha^b)^{D+1}$ where $T$ is forward shift.
There remain $D+1$ evaluations. On the chosen coefficient polynomial
the individual operation is
$p(x)\mapsto\alpha^a p(x+1)-\alpha^b p(x)$,
upper triangular with diagonal $\alpha^a-\alpha^b$. These are
units by the norm computation in 16585–16594. The remaining
Vandermonde differences are nonzero integers, also units.
Thus this finite argument works with coefficients in an arbitrary
module, even with torsion. The case of no terms is vacuous.

There is an explicit way back from the all-module invariant test
to the left inverse required at 16765–16774. Write $R$ for the
frame ring, $H:F\to G$ for the displayed map
$v\mapsto((A-1)v,(B-1)v)$ on the finite free coefficient.
Given injectivity after every tensor, apply it just to
$W=\operatorname{coker}(H^\vee:G^\vee\to F^\vee)$.
The tensor $\sum_i e_i\otimes[\epsilon_i]$ in $F\otimes_R W$
for dual bases maps to zero. Indeed each coordinate is the class
of one row of $H$. Injectivity implies every $[\epsilon_i]=0$.
Choose the finitely many lifts of $\epsilon_i$ through $H^\vee$.
They are the rows of a left inverse. This application needs only a
finitely presented test module and the positive witnesses for the
zero classes. The rank-zero case has the empty left inverse.
The underlying direct stabilizer argument for the all-module
test is the separate annular chart calculation. These observations
do not require a choice of residue fields.

## The right action after sewing

The required comparison at 19954–19977, stronger than a left-module
equivalence by itself, is
$$
     V\otimes_U^{\mathsf L} U'\longrightarrow V'
                      \qquad\text{in }(V,U')\text{-bimodules}.
$$
Here the square is the algebra change at one seam, with the same
ordered collars and the specified algebra comparisons. Use its
balanced **multiplication** map. The left $V$ and right $U'$ actions
come from multiplication on the outside. In a coherent model retain
the two exterior bars and the given comparison along $U$.
The map is the composite induced by the square into
$V'\otimes_{V'}^{\mathsf L}V'$ followed by regular contraction.
This construction keeps both actions, as in 4174–4241.

To check equivalence it suffices to forget the left action. In the
right $U$-module description of $V$ the changing factor is regular,
with the incident collars acting on its other side (16122–16147).
Tensor the entire sewing bar with $U'$ over $U$. At a fixed sewing
word the extra bar with regular end augments to $U'$, contracted by
a unit. The attaching face is the induced collar action on $U'$,
because the seam map is a map with these actions. The other faces
are unchanged. This calculation is right $U'$-linear, and the
comparison is an equivalence by the total sewing length filtration.
It agrees after forgetting the left action with the balanced map
above. Indeed by extension and restriction its adjoint is the map
$V\to V'|_U$ inserting the unit of $U'$ in the new factor and
multiplying. This is exactly the original sewn map on the ordered
strings, also the adjoint of the balanced multiplication. The
adjunction here follows by the regular bar contraction. Hence the
balanced map itself is an equivalence of mixed bimodules. The same
proof in reverse order gives the opposite comparison.

Use the incident inversions needed for the single-seam estimate first.
For remaining common graph denominators write $\ell$ for localization.
There is a factorization
$$
 V_\ell\otimes_U^{\mathsf L}U'
 \simeq V_\ell\otimes_V^{\mathsf L}
             (V\otimes_U^{\mathsf L} U')
 \longrightarrow V_\ell\otimes_V^{\mathsf L} V'
 \longrightarrow V'_\ell .
$$
The last map is 11017–11028, explicitly left $V_\ell$- and right
$V'$-linear. It applies by 19623–19655. Slot actions on opposite ends
agree by balance, distinct slots commute, and representing a parameter
at the same end on the two sides gives locally nilpotent commutator
by length descent. All joint denominators are common at this step.
They need not be elements of $U$. Restricting the right action
to $U$ gives exactly `D:change`. Taking the cofiber of the two
unit arrows therefore gives
$$
 \operatorname{cofib}(V_\ell\to V'_\ell)|_{V_\ell,U}
 \simeq V_\ell\otimes_U^{\mathsf L}\operatorname{cofib}(U\to U').
$$
In the power of this graph cofiber restrict the output to $U$,
replace the last copy and contract the adjacent regular $V_\ell$.
Repeat at the last remaining copy. These are equivalences on
mixed words, each retaining the action needed by the suffix.
The resulting $U$-word has the bound of §2. For the last test
by a left $V_\ell$-module, use the bound on the underlying
complex of the **original** right $V_\ell$-prefix. Its action
has never been inferred from a bound after restriction.

### 4. The actual paths and the sign

Use 19899–19948 and 19979–20013 with the collar conventions of
16104–16147. The needed individual changes are the following.

| Graph step | Original seam changes | Base for §2 |
|---|---|---|
| $F_0\to R'$ | For each of the three neighbors in $H$, $E_I\otimes_{C_I}S\to R_U$ on its two $b$-cuffs. The opposite piece accepts the full collars. | The ordinary pant $S$, proper subset |
| $F_1\to F_2$ | $C_a\otimes_{J_a}S_A\to E_a\otimes_{C_a^A}S_A\to R_A$ over the $H$ axes. These are independent of the axes of $A$. | $S_A$, transverse comparison then full cuffs |
| $F_2\to R$ | On each neighbor $E_I\otimes_{C_I} S\to R_U$ for the three incident cuffs. Both adjoining pieces now accept the full collars. | The ordinary pant $S$, full cuffs |

Every full-cuff step has the required first-jet inversion, since the
final system inverts it on all slots. The displayed source at each
individual seam is strict over its ordinary pant by 16114–16118.
In forming the graph, an extra regular collar is absorbed by
associativity and the bar contraction. For instance sewing the first
source in the middle row to $F_0$ over $C_a$ gives $F_1$. This
verifies the hypotheses for the preceding mixed comparison, without
asking that an entire graph algebra be ordinary.

In 20346–20375 take $T\ge0$ over $F_0$. The first path induces to
$R'$ preserving nonnegativity and $H^0_\delta$. The page estimate
applies after the final fractions by restriction to its ordinary
version. All slots already occur on $R'$ and the restriction of
the localized cap is extension from that ordinary restriction,
by 19646–19655. Hence $K$ has relative bound zero over $F_0$, and
$H^0_\delta T\to H^0_\delta(T\otimes_{F_0}^{\mathsf L}K)$ is
injective. The direct summand $K^+$ inherits the bound and the
injection, since the empty class lies in it and is the image of
the free generator (20075–20082, 20109–20114).

For the second path use $F_0\simeq F_1^+$ from 20089–20105.
For any nonnegative right $F_1$-test its induction to $F_1^+$
is nonnegative by the two projections. Hence $K^+$ has relative
bound zero over $F_1$. On $N^+,K^+$ the map from the tensor over
$F_0$ to the one over $F_1$ is an equivalence. Both map by
equivalences to the tensor over $F_1^+$, respectively by the algebra
equivalence and by the localization of the diagonal (11030–11042).
The identifications preserve the given length-zero maps.

Work on the second path with the **unsplit** intermediate algebras.
At each step $V\to V'$ and for any $M\ge0$ over $V'$, the prefix of
length $s$ on the graph cofiber has bound $s$. Tensoring this
prefix over $V$ with $K^+$ preserves that bound by the preceding
relative-zero assertion after shifting. Thus the shifted relative
bar has nonnegative layers and length zero injects at zero.
This proves relative bound zero over $V'$ and passes on the
injection for $M=N^+$ in the same step. There are two changes
at $A$ and three at its neighbors. Finally the tensor over $R$
is the one over $R^+$ by the same diagonal localization. No
idempotent on the intermediate graph algebras was needed.
The composites in 19940–19948 agree with the balancing homotopies,
so this proves the injection of 20337–20344 for the original empty
map. This replaces the single long bar at 20377–20393.

**Disposition.** The proof gaps under the weaker induction at
4636–4652 and in the naive power iteration are resolved for the
specified applications. The previously stated left-module test
19954–19973 suffices there for one tensor. The argument above supplies
the additional right action for the new iterated proof. For the
working paper the proposed insertion is after `D:seam`. At the
last seam retain the balanced multiplication comparison and take
the sign projections at the two ends of the second path as above.
No other hypothesis about arbitrary chains of strict maps is used.
