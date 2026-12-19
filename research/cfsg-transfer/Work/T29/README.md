# T29. Fixed tests for the literal sporadic catalogue

[Table L](Catalogue.md) is the interface. Read its L1–L5 before using
an entry. In particular, a test on a **supplied** answer for a simple
table can identify a generated image even when the reverse presentation
comparison is open. An abstract order match with a named group never
produces a tuple by itself.

* [Sources](Sources.md) audits the actual indices, signs, compilers and
  bytes. It includes the exceptional rewrite at 20.
* [Small images](SimpleSmall.md) proves simplicity at 0–6, 9 and 10
  via an involution class of odd length. The tests include three
  products taking that class to a different involution class.
* [Ranks](Ranks.md) gives the exact input order at 8, a fixed rank
  obstruction there and the sharp cyclic odd Sylow test on a simple
  input at **all** positions. The latter permits only position 5.
  [Janko four](JankoFour.md) proves the full comparison at 8 using
  3795 involutions, 1771 sextets and a 20-row coset upper bound.
  It includes simplicity and the lower bound from the earlier binary
  verification, rerun here.
* [Central](Central.md) proves an upper-bound criterion using one
  centralizer coset calculation and linear equations on Sylow subgroups.
  [Held](Held.md) and [Conway](Conway.md) apply it at 11 and 16.
  Both 22-dimensional models
  at 16 and 17 are now proved simple and equal to the literal
  presentations, independently of outside multiplier theorems.
* [Signed coset deductions](Cosets.md) give the upper at 17 and
  new exact simple comparisons at [13](Suzuki.md) and [14](ONan.md)
  directly on the lists, including independent lower bounds by the
  resulting actions.
* [Rudvalis](Rudvalis.md) gives the exact simple comparison at 12,
  with an upper by four conjugate involutions and a subgroup on
  24 permutations. [Automorphisms](Automorphisms.md) proves that
  automorphisms of a Sylow 2-subgroup at 13, 17 and 18 are solvable
  by an invariant on the 16-element Frattini quotients.
* [Fischer](Fischer.md) proves the exact simple comparison at 18.
  Two distinct odd product relators eliminate the two central factors
  seen in the T11 and T10 representations of the nine-letter group.
* [Harada–Norton](HaradaNorton.md) proves exact simplicity at 21.
  The 33 surviving rows give all 1539000 cosets of an involution
  centralizer. The replay also checks the resulting action.
* T04 gives [explicit transition circuits](../T04/J1.md) at 5.
  T27 supplies the [signed construction](../T27/Conway.md) at 15.
  T11 and T10 give the [diagram comparisons](../T11/Diagrams.md),
  [even presentation](../T10/EvenPresentation.md), [numerical
  estimates](../T11/Orders.md) and [Thompson tests](../T11/Thompson.md).
  For 24 and 25 the full quotient comparisons use the published result
  specified by T11. Other references in Table L are to the indicated
  earlier proofs and computations. They are distinguished from the
  local replays here.

## Reproduction

In this folder run the following with a reviewed local Python and Node.js.
The observed replay used Python 3.12 with NumPy 2.3.5 for the Held
permutations, and Node.js 24, default assertions
enabled. The committed data files are read without line-ending conversion.

~~~text
python -B -X utf8 replay.py
python -B -X utf8 replay.py --node NODE_EXECUTABLE --tau TAUCETI_ROOT
~~~

The first command checks all local tests against [results.txt](results.txt)
except the original source reread. The second includes the byte-for-byte
recompilation with a previously obtained Tau Ceti source tree at the
[S1 pin](Sources.md), preserving original line endings. A directory
containing just the 29 files arranged as in [tau-objects.txt](tau-objects.txt)
also works. No external checkout is needed for the fixed mathematical
tests using the compiled data. No network or repository modifications
are performed. Each program can also run individually, with the source
path required as the sole argument for [sources.py](sources.py).

The [controls](controls.py) check the counts in Table L, the five
signed replacements and the long word at 15. They reject altered
signs and damaged lists. For the linear extension test each elementary
plane has three unconstrained parameters before conjugations. At odd
$p=3,5,7$ inversion of one axis leaves one parameter, and inversion of
the second kills it. At two the indicated order-three action leaves
one. In this last case a false splitting assertion would contradict the
quaternion extension with a cycling automorphism. Incorrect products,
non-normal words, missing or duplicated rules, unequal endpoints,
unpaired conjugation lists and two invalid pivot tests are rejected.
The separate scripts include the damaged matrix, relation, order, orbit,
coset table, rank, input hash and source controls in the record.
Rejected operations are in addition to positive checks on the full lists.

## Limits

Table L now has an output comparison at every position. At 0–23
the listed proofs give exact simplicity directly. At 24–25 the
isomorphism is from the published quotient comparison. A consumer must
prove the actual assignment or isomorphism to the ambient object, and
all proper-section restrictions in L5. This row does not assert a
classification of arbitrary simple groups. Formation of the three
lists on a new table uses the fixed-model argument L3–L4. No list of
trillions of paths, internal unrestricted search procedure or formal
verification of this research note is claimed.
