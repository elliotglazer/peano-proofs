# Cross-checks of related arguments

This is a mathematical review of the indicated steps of other
rows. The hashes identify binary file contents at review. It
does not certify the other rows or their later edits.

## T05.N and T05.R

* [NormalClosure](../T05/NormalClosure.md) §§1–7,
  SHA-256 c39c6e415ac8fc69b77db458b1d2342405eb22df9032029a56edfc8581ed9170.
* [Reduction](../T05/Reduction.md) §§1–7,
  SHA-256 3294f7c4fc58a5d893d2ec6d5e1923fdff8f311ef66144470d1f23eb4c8b4d31.

The implication N1 uses the singular simple input S only on
the actual moving quotients. Intersecting the strong closure
subgroup with an arbitrary subnormal component alone would not
prove nontrivial projection. The semidirect product argument
in N §3 supplies precisely this point. If $a$ is a power
chosen to induce order two, $a^{-1}a^h$ is a member of the
component whose projection is the specified nonzero Sylow
element. Its membership in the Sylow preimage uses that the
central kernel is a 2-group. Then $a^h$ belongs to the common
Sylow group and closure applies even for $|a|>2$.

The pointwise automorphism assertion for an abelian Sylow
subgroup in N §3 is independent of S. In the faithful extension
by the given automorphism, the Sylow group is abelian, controls
its fusion by its normalizer, and has cyclic quotient by its
intersection with the simple group. Multiplying over the odd
automizer retains the nonzero coset, and taking the involution
power of that fixed element then contradicts III.1. This
verifies the use in [H §3](06-Pairs.md), without invoking N1.

The root action coefficients in N §§3,5 agree with
[II.2, two torus factors](../../Embedding/02-models.tex#L749).
For the unitary scalar $\lambda=d^{2q-1}$ its norm exponent
$(2q-1)(q+1)$ reduces to $q+1$ modulo $q^2-1$.
For the Suzuki pairing, cyclic binary carrying of three
digits can give residue zero only for $n=3$ in the stated
range. There the determinant of the three Frobenius rows
is nonzero on a basis by the polynomial root bound, and
is fixed by squaring. The trace constraint thus leaves at
most two binary dimensions on the dual of the central
commutator group. Killing this commutator group leaves
the central extension used for the final transfer, with
the indicated averaging projection. The elementary, central,
and general versions have the same bounded action tests.

In R §2 I checked the simultaneous comparison via the moving
product. The image of a component at a common subgroup which
lies outside this product centralizes the generators of $A$.
This uses both $A\cap O_2$ and the moving-product terms of
N1. For the nonsoluble eight the required local group is
exactly [VI.1.3](../../Abelian/01-reduction.tex#L103).
A further independent nonzero label on the surviving
projective factor has soluble centralizer. In R §3 the
translation difference calculation gives a proper invariant
space when $0<|Y|<2^d-1$. In the partition case reversal of
odd orbits must exchange the two ordered-pair orbits, forcing
equal sizes. Both conclusions use irreducibility of the
normalizer action, which follows by its control of fusion
on the elementary subgroup.

In R §§4–7 the extension of an action map to each odd group
uses [VI.9.2](../../Abelian/09-kernels.tex#L107) at rank at
least two. The necessary agreements are on simultaneous fixed
groups, before any generation of actual lifts. Once the common
kernel is trivial, preservation of these action maps by the
other lifts gives exact centralization of the odd groups.
The final normalizer argument then applies to actual subgroups.
No use of a quotient component as an actual lift was found.
The reduction retains its stated inputs, including T05.F,
T05.T and the subsequent point-action analysis. This check
does not independently review those proofs or the later
TeX assembly. No blocking gap was found in the implications
reviewed here.

## T15.I

[Internal](../T15/Internal.md) §§1–8,
SHA-256 c64afbfcb3dc82804d30f8aca4a96a09ba8a12acc529c3df6d4c0f96f7bfe051.

I checked the passage to [G](05-Reciprocal.md) under the
stated linear automorphism, fixed centralizer and model inputs.
At a crossing where $a\in K_b$, $C_{R_b}(a)$ projects onto
$Q_b$. This makes the odd intersection project to a **normal**
odd subgroup there. The vanishing is essential for placing
the perfect residual in $M_b$ in (25). At full rank the
two displayed matrices are invertible and trace zero, and
only the permutation matrix has eigenvalue one. The
rank comparison in the second component uses equality of
the conjugacy class at that component, giving the contradiction
without transporting a rank label between distinct components.
In the rank-one case the directions $E_{12},E_{3n},E_{1n}$
commute, and the first two become independent ordinary
transvections after a choice of basis. Two such directions
on the opposite component lift through the odd fibres while
centralizing the full three-space because that three-space
already acts trivially on the quotient. The replacement of
$b$ by $b'$ in §7 is valid by (C1) and transports generation
as well as the two subgroups. Thus the resulting ranks are
three and two in (G1), with (G2), so [H](06-Pairs.md) applies.
No blocking gap in the interface was found. The full proofs
of the upstream linear and quadratic automorphism results
are outside this check.
