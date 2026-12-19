# N. Exact residual tests

Use the zero-based tag-3 indices and the supplied signed witnesses.
The following numerical premise is sufficient. It is always applied to
the order of the **actual simple group** $J$ of a component of an $X_c$
or a proper normalizer quotient specified in the proof.

## N1. Premises

For the large frames U and H, only the first line is required.

1. For $p$ the odd defining prime of the tested classical label require
   $v_p(|J|)\le20$. In M5 impose this bound at every odd prime
   dividing $|J|$, for the exceptional dimension-six displacement.
2. For frames M and M5 at $q\ge5$, sharpen this for $p\ge5$ to
   $v_p(|J|)\le9$, and to $v_p(|J|)\le6$ for $p\ge7$.
   At $q=9$ require in addition that if $v_3(|J|)\ge16$, then
   $|J|$ is divisible by none of $61,73,1181$.
3. For frame M with source $S=\operatorname{PSp}_{10}(5)$ and
   **only for $J$ at an involution** require $v_5(|J|)\le7$.
   It suffices that any offending $J$ have order strictly larger
   than $|S|$, by the maximum in this application.

For clarity, line 1 by itself need only exclude $v_p\ge21$. Line 3
will not be required on a proper normalizer when it is not also an
involution centralizer. The signed-row source status is in [the ledger](README.md).
These are sufficient numerical hypotheses. Nothing in the proof obtains
the order of a simple table merely from a presentation label.

## N2. Dimensions used for balance and displacement

Write $h$ for natural dimension, $q=p^f$ the parameter and $R$ the
projective simple quotient on a block. The $p$-valuations are $f$ times

$$
 A:\ h(h-1)/2,\quad C:\ h^2/4,\quad
 O:\ r^2\ (h=2r+1),\quad r(r-1)\ (h=2r)
$$

by [TypeAFactors §2](../../HighRank/outer/TypeAFactors.md#2-classical-calculations-in-odd-characteristic).
Here A includes the unitary case and O includes both quadratic types.
For the frames in [F1](Frames.md) the test for an individual large
block uses the following bounds.

| Frame | A | C | O |
| --- | ---: | ---: | ---: |
| M, $q\ge5$ | $h\ge5$ | $h\ge6$ | $h\ge9$ |
| M, $q=3$ | $h\ge9$ | $h\ge10$ | $h\ge17$ |
| M5 | — | $h\ge8$, $q=5$ | — |
| H | $h\ge9$ | $h\ge10$ | $h\ge17$ |
| U | $h\ge11$ | $h\ge12$ | $h\ge11$ |

The test is that $|R|$ does not divide $|J|$. For H or U the
$p$-valuation is at least 25, and for M5 it is at least 16.
At M with $q\ge5$ and $p\ge5$, use the valuations $10,9,16$.
The only possible equality under N1.2 is C at $q=5$, $h=6$.
Frame M at this parameter and family is used only at $d=10$.
Use N1.3. At $p=3,\ q\ge9$ only $q=9$ at A of dimension 5 or
C of dimension 6 needs checking. In the linear order the factor
$9^5-1=8\cdot11^2\cdot61$ remains divisible by 61 after scalar
projection, and in the unitary order $9^5+1=50\cdot1181$ remains
divisible by 1181. In the symplectic order $9^6-1$ contains
$9^3+1=10\cdot73$ and only a central factor two is lost.

The reverse diagonal comparison in F4 uses a pure $k$-space.
In particular it does not need a second test at smaller dimensions.

All proper normalizer tests involving the **full source** $S$ in M
or M5 use $v_p(|S|)\ge25$. For two fixed factors in
[MarkedRecovery](../../HighRank/lifting/MarkedRecovery.md) use the
individual valuations $18$ at $p=3$ and $9$ at $p\ge5$. Thus one
source or the product of two such factors is excluded on all literal
indices under the first two valuation bounds alone.

## N3. What is required for the Lie and alternating indices

Each individual large block in N2 is divisible by five. In
characteristic five this is immediate. Otherwise use the factors at
degrees 2 and 4 in A or the $q^4-1$ factor on formed groups. A scalar
divisor in A divides $q\mp1$ and can be absorbed at degree 2.

Such a block has the rank-one version of a mark in
[MarkedClassical §1](../../HighRank/lifting/MarkedClassical.md).
In A and C choose a proper plane at $q\ge5$ and a proper four-space
at $q=3$. In O choose a split four-space at $q\ge5$ and a split
eight-space at $q=3$. The latter fits already in dimension 9.
Within the special group on the chosen space use the quaternion central
sign. In a split four-space take the left $\operatorname{SL}_2$
acting on determinant matrices. The projective centralizer preserves
the two sign eigenspaces, up to an interchange. Within their stabilizer
the chosen perfect group is subnormal (also for the two split factors).
It is a component and its image remains one modulo the odd core.
In particular the projected sign lies in a canonical lift.

Here is the consequence needed in [F6](Frames.md).
Suppose a nonabelian simple $J$ with alternating or indexed Lie witness
has a canonical lift over $R$ in $C_J(v)$, $v$ an automorphism of
order dividing two. Lift the rank-one sign through this component
and its odd kernel. The quaternion commutator gives an involution
in the central cover. It belongs to a canonical lift of its own
centralizer there, by lifting the perfect block through a central
kernel (central displacement vanishes on a perfect group).
Subnormality passes to the ambient centralizer by intersection.
On lifting through the odd kernel use surjectivity of the centralizer
map by odd fibers and membership by odd index. This produces an
inner involution $e$ in a canonical lift in $C_J(\langle e,v\rangle)$,
where $e$ acts by conjugation. Thus [MarkedAction §§1–5](../../HighRank/outer/MarkedAction.md)
applies with its two precise hypotheses and proves that the original
canonical lift over $R$ in $C_J(v)$ is quasisimple. In particular
this use requires no perfect plane group over the field of three
elements. The alternating and even Lie cases are in fact excluded by
[MarkedAction §2](../../HighRank/outer/MarkedAction.md#2-the-inner-element-test).
For projective lines the rank-one mark would yield a nontrivial perfect
group in an inner involution centralizer, impossible by
[RootFrame §3](../../HighRank/lifting/RootFrame.md#3-why-the-alternating-and-projective-line-exceptions-disappear).

In balance at a coordinate receiving two intermediate blocks,
a single mark on either block suffices for the alternating and
projective-line exclusions. The remaining indexed Lie families
satisfy the four-intersection theorem as in
[RootFrame §4](../../HighRank/lifting/RootFrame.md#4-remaining-inputs-and-completion).
