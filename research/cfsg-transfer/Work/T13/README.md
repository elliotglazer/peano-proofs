# T13. Alternating components

Read [the assignment](PROJECT.md), [the common plan](../../PLAN-30.md)
and [Guide §1](../../HighRank/standard/Guide.md) for the definitions.
Here $G$ is a finite nonabelian simple table,
$H_t=C_G(t)$, $B_t=O(H_t)$ is its odd core and
$X_t=H_t/B_t$. Use $K_C(G)$ for the indexed acceptance
of nonabelian simple sections of proper subgroups.
The maximum hypothesis is
$$
 \tag{M} |D/Z(D)|\le |A_m|
 \quad (u\text{ an involution},\ D\text{ a component of }X_u).
$$

## Proof interfaces

* For an actual standard component with simple quotient
  $A_m$, $m\ge7$, the case $r_2(C_G(L))\ge2$ gives
  $G=A_{m+4}$ and tag $1$ by [AS §§3–4](Simple.md).
  The lower degrees five and six use the projective-line
  isomorphisms and [T12](../T12/PROJECT.md).
* At $r_2(C_{X_t}(M))=1$ and $M/Z(M)=A_m$, $m\ge8$,
  the nontrivial-center case gives the two signed
  outputs at positions $10,22$ by
  [DQ §§1–7](DoubleQuotient.md), without (M), $K_C(G)$
  or an actual lift at the input. At seven a normal
  component of either type is impossible by
  [SQ7](SevenQuotient.md). For a permuted double
  $2.A_7$ at maximum see [T12 Q](../T12/04-Quaternion.md).
* At this same rank with $M=A_m$ simple, $m\ge8$,
  [AS §1](Simple.md) reduces the possibilities to
  $X_t=\langle\bar t\rangle\times T_m$, $T=A,S$.
  Assume $K_C(G)$ in the following statements.
  For $m=10,11$ and $T=S$, [SC](Singleton.md) excludes
  the case under (M) regardless of the odd kernel.
  Otherwise [AS §§1–2](Simple.md) gives exclusion with
  an actual normal lift centralizing $B_t$, independently
  of (M). This uses [ND](Natural.md) for the simultaneous
  five-set arguments, [OS](OuterSylow.md) for an outer
  involution at that section and [LS](LiteralFive.md)
  for the literal signed comparisons. In particular
  the eight-letter argument in ND §3 retains the
  given five-set subgroups and the whole spare centralizer.
* For $m\ge12$ the **lift can be dropped** under (M).
  Use [LSg](LargeSingleton.md) at $T=S$ with $m=2,3$
  modulo four. In all other cases
  [RP §§2–6](Planes.md) constructs the simultaneous
  groups at the regular fours through $B_t$.
  For a component supported on one coordinate, the
  orbit count in [LSg §1](LargeSingleton.md) suffices
  for $m\ge16$. Use [RW](Window.md) for $12\le m\le15$.
  The interchanged case is excluded by
  [TT §§1–6](TwinTransfer.md), including the separate
  dihedral normalizer when individual signs occur.

The rank-one simple cases still requiring a lift or
further work in this assembly are $m=8,9$ with either
$T$ and $m=10,11$ with $T=A$. For these,
[RP §§2–4](Planes.md) still constructs the two order-sixteen
groups through an arbitrary odd kernel. By
[HC](Homocyclic.md) they must be elementary, so the
remaining case has $R$ of rank eight. The use of a
third plane in TT is essential to that proof. No claim
here of lifting in general, or of standardness at
larger rank before the selection arguments, is implicit.

## Checks and sources

The baseline and indexed references are in
[PROJECT](PROJECT.md). Each proof links the internal
results used, retaining the hypotheses for their
application and giving uniform arithmetic bounds.
All three checkers take no arguments and are run from
the transfer directory. The literal checker, its
input hashes, negative tests, commands and observed
output are in [LS §7](LiteralFive.md). For the other
two use Python 3.12, standard library only.

~~~text
python -B -X utf8 Work/T13/double_check.py
python -B -X utf8 Work/T13/window_check.py
~~~

[double_check.py](double_check.py) uses all matchings
on the initial eight, a fixed matching against all
supports, and transitivity on pairs of supports.
At eleven it lists equivariant bijections of the
four-orbits to compute the ordinary even centralizer,
then obtains central displacements from the square
rule for lifts in [V.2](../../Double/02-covers.tex).
At nine it enumerates generator images for the two
abelian groups of order nine. In particular omitting
the displacement correction or asserting connectivity
at nine would fail. Observed output follows.

~~~text
n=8 neighbors by intersection [(8, 12)], components [105]
n=9 neighbors by intersection [(8, 12)], components [105, 105, 105, 105, 105, 105, 105, 105, 105]
n=10 neighbors by intersection [(6, 24), (8, 12)], components [4725]
n=11 neighbors by intersection [(6, 72), (8, 12)], components [17325]
shape=(4, 2, 2, 2, 1) neighbors=72 |C_A|=16 displacements=4 |C|_2=8
shape=(4, 4, 1, 1, 1) neighbors=12 |C_A|=96 displacements=4 |C|_2=16
n=12 neighbors by intersection [(4, 18), (6, 144), (8, 12)], components [51975]
C9 automorphisms=6 regular normalizer 2-part=2
C3xC3 automorphisms=48 regular normalizer 2-part=16
negative controls ok: nine disconnected, no intersection seven, uncorrected 2-parts false
~~~

[window_check.py](window_check.py) uses the literal
orders from [Table L](../T29/Catalogue.md), with
only the common lower divisor at the four specified
diagram positions. The pairs printed are the index
and 2-part for every position surviving the size and
divisibility test alone. The final factorial loop
checks sample degrees for the general inequalities
proved in LSg and TT. Its controls distinguish the
threshold in LSg, the need for a second conjugate set
at eleven spare letters, the insufficient bare power
$7^{12}$, and the extra swap in TT §4. Observed output
follows.

~~~text
singleton 8 [(2, 128), (6, 128)]
singleton 9 []
plane 8 316 37 [(3, 128), (9, 512)]
plane 9 1324 12 [(10, 128)]
plane 10 5356 4 []
plane 11 18316 1 [(13, 8192), (17, 1024)]
G2 at 4,5,7 [251596800, 5859000000, 664376138496]
LSg and TT factorial comparisons at k=3..32
negative controls ok: threshold 11, single orbit, q=7, missing swap at k=3
~~~
