# T23 checks and transfer ledger

**Status.** Conditional arguments under [the project hypotheses](PROJECT.md)
and the internal inputs below. The whole assignment remains open.
The demonstration on small matrices below is supplementary. It is
not a test over all candidate finite groups.

## 1. Logical inputs

* Begin with the **given** local plane containment of [B7, §4](../../B7/B7.md),
  strong 3-embedding, the given ranks and the proper-section predicate.
  No proof here produces these hypotheses. In particular the plane
  must normalize a nontrivial 2-subgroup, or lie in a specified
  full 2-local, before that local can be put in $H$.
* For odd centralizer use [Abelian](../../HighRank/three/Abelian.md)
  §§1–3 with the exclusions it cites, including
  [Five](../../HighRank/three/Five.md) for the odd prime five.
  The elementary and two independent square cases rely on
  [ThreeSpace](../../HighRank/three/ThreeSpace.md) and
  [Squares](../../HighRank/three/Squares.md).
  The new case is [M](Mixed.md), with subsidiary claims
  [N](Natural.md) and [S](Strict.md).
  It starts with a normal Sylow three in $D$ and does not
  require that subgroup to be elementary. The lift in M §1
  uses Sylow conjugacy twice and cuts away an odd kernel.
  It does not produce a complement in $H$.
* For M keep [VisibleSquare](../../HighRank/three/VisibleSquare.md),
  [Twice](../../HighRank/three/Twice.md) and
  [SquareCrossing](../../HighRank/three/SquareCrossing.md)
  as inputs, as well as the moving-center and transfer arguments
  at the specific steps linked in M. For N keep the local
  $K/Q$ tests [Binary](../../HighRank/three/Binary.md) and
  [Subspace](../../HighRank/three/Subspace.md).
  For S use the small-excess bounds and exclusions of
  [ExcessRows](../../HighRank/three/ExcessRows.md) and the
  indicated central involution tests of
  [CentralCosts](../../HighRank/three/CentralCosts.md).
  The exponent changes in N and S are proved at the steps of use.
* Both parities rely on [Primitive](../../HighRank/three/Primitive.md)
  and the strong-embedding offender conclusion of
  [CentralStrict](../../HighRank/three/CentralStrict.md), with
  their catalogue and arithmetic inputs. In each use first obtain
  $N_G(T)\le H$ or use the specific escape hypotheses in N and S.
  For $X$ in a proper 2-local its nonabelian simple sections are
  sections of a proper subgroup of $G$. The section bounds used
  on $D$, on a component there and on $N_H(U)/U$ likewise refer
  to sections of $H<G$. A witness for such a section is used with
  its quotient map. This is never an application of the catalogue
  to the unidentified ambient group.
* For even centralizer [E](Even.md) specifies the extra VI
  input at the local eight, in particular the R1 alternative.
  This is a genuine condition until the reduction to that
  alternative is supplied. The elementary 3-layers in its
  alternating-form argument apply to the central preimages,
  not just the simple quotients. The lift of E §3 is in
  $N_H(U)/U$. Involution types upstairs must still be witnessed.
* The current even-centralizer arguments are
  [I](Intersection.md), [R](Return.md), [W](Weights.md),
  [P](Projection.md), [M1](Markers.md),
  [T](Tensor.md), [C](Cost.md), [B](Modules.md),
  [K](Kernel.md), [S1](Singer.md), [K1](OneKernel.md),
  [TC](TorusCrossing.md) and [F](Factor.md).
  W excludes simultaneous $J(T)\le U$ and $C_G(Z_T)\le H$.
  M1 assumes faithfulness on $\Omega_1 Z(U)$.
  T requires the indicated tensor as a submodule.
  C requires a Sylow-three kernel of rank at most one on the
  submodule, with a separate centralizer test at equality.
  These are different restrictions. No inference here assumes
  faithfulness on a central layer from that on $U$.
  K and K1 use the sign-class identities of
  [Ratios](../../HighRank/three/Ratios.md) only for an actual
  epimorphism to $S_3\times S_3$. K uses the primitive central
  involution test in [FourSpace](../../HighRank/three/FourSpace.md)
  when a selected regular four-space lies inside $U'$.
  TC uses the simple-section eliminations of Hyperplane and
  ExcessRows before their small-displacement conditions, and
  proves its larger displacement allowance separately.
  F is conditional on a ratio $\mu$ on elementary subgroups of
  $UR/R$ and does not assert that every such subgroup has
  elementary preimages.

The baseline linked notes and their dependencies are conditional
mathematical inputs. This ledger does not certify a release of
those chapters. No external classification theorem for arbitrary
simple groups is used.

## 2. Arithmetic

Use [I, Chapter 1](../../OddOrder/01-arithmetic.tex) throughout
in the form of induction for primitive recursive tests and bounded
lists. With the table order $n$ fixed, subgroups and normalizers
use masks of $n$ bits. For quotients choose the least representative
of each coset. Use $n$ rounds for strict closure on the group and
$n$ steps for subgroup descent. For paths among labels one may take
the number of possible labels as bound, by removing closed walks.
A label specified by a conjugating element needs at most $n$
choices. Tuples of a fixed number of such labels use the
corresponding power of $n$. An orbit of subgroups can alternatively
be indexed by at most $2^n$ masks. Conjugate subgroups with
additional projections are distinguished by storing the maps.

All ranks are computed by subgroup lists, or by finite linear
elimination on the indicated elementary quotients. Each binary
subgroup or section in $G$ has dimension at most $n$. A family of
at most $2^n$ such spaces before taking sums has total dimension
at most $n2^n$. Pairings and alternating forms use at most the
square of that dimension in coordinates per scalar output.
Taking all maps between specified tables of sizes $a,b$ uses
$b^a$ entries in the list of maps. The repeated constructions
in these proofs compose these bounds a fixed number of times.
For finite fields one can adjoin roots of irreducible factors
by quotient rings. Roots of unity for odd orders at most $n$
can all be taken over the extension of degree $n!$ of the binary
field, since the order of two modulo each such order divides $n!$.
For supplied field indices include their product in the degree.
To split the action on a module of dimension $m$ one may perform
at most $m$ further extensions of degree at most $m$ by the
endomorphism test of [B6](../../B6/ThreeModules.md) §1.
The extension degree thus increases by a factor at most
$\max(1,m)^m$. Composition series and invariant subspaces may
be found by enumerating lists of vectors over this field.
The arguments also apply to the larger bounded direct sums just
described. Integer comparisons and sign tests in the class
calculations use the cited chapters' stated character arithmetic.
These bounds concern the local constructions here. The uniform
proofs of the upstream primitive and catalogue inputs are still
required independently.

## 3. Replay and negative controls

From this directory run `python -B -X utf8 checks.py`
with Python 3 and its standard library. The input of
[checks.py](checks.py) is the three matrices in P §1 at eleven
and the two displayed forms below, all included in the file.
Observed output follows.

```text
p=11 product (5, 6, 5, 4) projective order of generated group 660
rejected determinant
rejected quaternion relations
rejected projective unipotent
binary six-space zero counts (36, 28)
```

For the first test identify a determinant-one matrix with its
negative and multiply by each of four generators until the list
is closed. This is bounded by $11^4$ entries. P §1 gives the
generation proof independently. The negative tests respectively
change a matrix entry, repeat a quaternion generator, and replace
the conjugator by the identity. Each must fail at the indicated
test. For comparison with N the last test counts the zero sets,
including zero, on the 64 vectors $(a,b,c,d,e,f)$ of
$ab+cd+ef$ and $ab+cd+ef+a+b$. The counts are also given by
multiplying the differences between zero and one counts on the
three orthogonal pairs, giving $2^3$ and $-2^3$ respectively.

