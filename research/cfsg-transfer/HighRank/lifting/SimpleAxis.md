# A torus element on an odd-characteristic module

## 1. One nonprojective summand

Here is a small relative-projectivity argument used below. Work
over a finite field $k$ of characteristic $p$. A projective module
means a direct summand of a finite sum of copies of the regular
module. We allow finite scalar extension.

Let $P$ be a nontrivial Sylow $p$-subgroup of a group $L$,
with $P\cap P^g=1$ whenever $g\notin N=N_L(P)$. If $V$ is
a simple $kL$-module, $V$ restricted to $N$ has at most one
indecomposable summand that is not projective.

We give the details. A module free or projective on restriction
to a Sylow group is projective. Indeed for any subgroup $H$ of
index prime to $p$, the natural map
$$
 kL\otimes_{kH} V\longrightarrow V,\qquad g\otimes v\longmapsto gv
$$
splits by
$$
 v\longmapsto [L:H]^{-1}\sum_{gH\in L/H}g\otimes g^{-1}v.
$$
This is independent of the representatives and equivariant.
Induction takes a free module to a free module and respects
direct sums. Restriction of a projective module is projective
by coset decomposition.

Suppose $V$ is not projective. Decompose its restriction to $N$
as a sum of indecomposables by successive splitting. With $H=N$
the preceding maps produce a sum of endomorphisms of $V$,
one through the induction of each summand, adding to the
identity. A nonzero summand endomorphism is invertible by
simplicity. Thus $V$ is a summand of the induction of some
indecomposable $N$-module $U$. On restriction to $N$ this
induction is $U$ plus projective terms. Indeed split the
space on the $N$-orbits of left cosets in $L/N$. At $N$
itself we have $U$. Each other orbit gives the induction
from $N\cap gNg^{-1}$ of the copy $g\otimes U$ with that
stabilizer action. This stabilizer has order prime to $p$,
since the two normalizers each have a unique Sylow group
and the two Sylow groups intersect trivially. Every module
of the stabilizer is projective by the displayed splitting
with trivial subgroup, giving the assertion.

For completeness, an indecomposable summand $U$ can contain
at most one nonprojective contribution in any decomposition
of $U$ plus a projective module. The endomorphism ring of a
finite indecomposable module has the property that a sum
equal to $1$ has a unit term. Indeed for each endomorphism
the kernel and image of a sufficiently high power are
complementary, so the endomorphism is invertible or nilpotent.
Hence $1-f$ is invertible when $f$ is not. If two nonunits
had invertible sum, multiplying by its inverse would give two
nonunits adding to $1$. Proceed by induction on the number of
terms. Now if a nonprojective indecomposable $W$ is a summand
of $U$ plus a projective module, its identity splits as a sum
through those two terms. The projective contribution cannot
be invertible. Consequently projection $W\to U$ is a split
injection, hence an isomorphism onto $U$ by indecomposability.
The complement of $W$ is isomorphic to the original projective
module, by taking the quotient by this graph. This proves the
assertion for $V$ on restriction.

For cyclic $P$ of order $m$ a projective $kP$-module is free.
For a generator $g$, decompose $g-1$ in nilpotent chains.
Their lengths are determined by the successive kernel
dimensions. In the regular module there is just one chain
of length $m$, since $kP=k[t]/(t^m)$ with $t=g-1$. In a
direct summand of a free module each chain therefore has
length $m$.

## 2. The inner involution test

Let $L=\mathrm{PSL}_2(q)$ for $q\ge5$ odd. Let $x\in L$ be an
involution and let $c\in C_L(x)$ have odd prime order $p$.
For a finite $kL$-module $V$ in characteristic $p$,
$$
          [C_V(x),c]=0\quad\Longrightarrow\quad [V,L]=0.
                                                               \tag{1}
$$
The assertion is also valid if $c$ has nontrivial $p$-power
order, by taking a power of order $p$.

The involution is represented by a nonscalar trace-zero
matrix in the determinant-one cover. Its projective centralizer
is the normalizer of the preserving torus $T$, with the other
coset acting by inversion. Thus $c\in T$, and $p$ divides
$|T|=(q-\epsilon)/2$ where $\epsilon\equiv q\bmod4$,
$\epsilon=\pm1$. Thus $p\nmid q$ in every instance, including
when $q$ is a proper prime power. In defining characteristic
there is no element $c$ as in (1).
A Sylow $p$-subgroup $P$ of $T$ is Sylow
in $L$ by $|L|=q(q-1)(q+1)/2$. It is cyclic. A nonidentity
member has two distinct eigenlines and has odd order, so
its centralizer in $L$ is precisely $T$. Hence distinct
conjugates of $P$ intersect trivially and $N_L(P)=N_L(T)$
is dihedral. The involution $x$ is central in that normalizer.

First take $V$ simple and nontrivial. Use a finite scalar
extension splitting the part of $T$ of order prime to $p$,
taking simple constituents there if needed. The hypothesis
passes to subquotients by the projections $(1\pm x)/2$.
Write $V^+$ and $V^-$ for the two eigenspaces of $x$, both
invariant under $N_L(P)$. In a four containing $x$ the
three nonidentity elements are conjugate in $L$. Such a four
is obtained from $x$ and an interchanging involution, and
conjugacy follows from the trace-zero representatives, using
the determinant adjustment in the preserving torus. Hence
the three nontrivial sign spaces have the same dimension $d$.
We have
$$
             \dim V^-=2d,\qquad \dim V^+\ge d>0.
$$
The strict inequality uses simplicity of $L$, as $x$ does
not act identically on a nontrivial simple module.

Put $m=|P|$. Since $c$ fixes $V^+$ pointwise, this space
has no nonzero projective summand on the normalizer, by
restriction to $P$ and the chain test above. Section 1 implies
$V^+$ is indecomposable on the normalizer and $V^-$ is
projective. Thus $m\mid 2d$ and, since $m$ is odd, $m\mid d$.
Consequently $d\ge m$.

On the other hand an indecomposable normalizer module is
a summand of the induction of one indecomposable summand
of its restriction to $T$. Use the same index splitting
with index two and the endomorphism argument of §1.
On $V^+$ the action of $T$ factors through $T/\langle c\rangle$.
An indecomposable module of this cyclic group is a single
nilpotent chain on one weight of the part of order prime
to $p$. Its dimension is at most $m/p$. It follows that
$$
                  \dim V^+\le 2m/p<m,
$$
a contradiction, including when $p=3$ where the bound is
$2m/3<m$. The scalar extension in this argument is
harmless. If all the simple constituents after extension
are trivial then the group acts by upper unitriangular
matrices, hence trivially since it is perfect. This proves
(1) for arbitrary $V$ by the same flag argument.

## 3. The rank-one strengthening

In (1) it suffices to assume
$$
                  \dim [C_V(x),c]\le1.                       \tag{2}
$$
Again it suffices to prove the assertion on a nontrivial
simple constituent. The rank cannot increase on passage
to a subquotient of the positive space. Keep the previous
notation and let $c$ have order $p$.

On each free $kP$-summand the rank of $c-1$ is
$m-m/p\ge2$. Thus the same reasoning as before gives
an indecomposable $V^+$ on the normalizer, a projective
$V^-$ and $\dim V^+\ge m$. On restriction to $T$, all the
nilpotent chains of $V^+$ on $P$ have the **same** length
$l$, and there are at most two. Indeed $V^+$ is a summand
of the induction from a single indecomposable $T$-module.
The restriction of that induction is the sum of this module
and its conjugate by inversion. Their single $P$-chains
have equal length, since the inverse generator gives the
same successive kernel dimensions. Any summand has a
submultiset of these lengths by the kernel count.

On a chain of length $l$, the rank of $c-1$ is
$\max(0,l-m/p)$, by taking the $m/p$-th power of a
generator and its corresponding nilpotent operator. With
two chains the rank must be zero by (2), and the dimension
is at most $2m/p$. With one it is at most $m/p+1$. Both
bounds are less than $m$, including for $p=m=3$.
This proves (2).

One more version permits a long action on the positive
space. If $2l<p$ and $(c-1)^l=0$ there, (1) still holds.
Indeed that condition excludes a projective summand and
each of the at most two chains now has length at most
$lm/p$. Their sum is less than $m$. More generally, in
testing a nontrivial simple constituent, if
$(c-1)^l=0$ there for some $l<p$, one must have
$$
          \dim V^+\ge m,\qquad
          \dim V^+\le 2lm/p,
$$
and $\dim V^+$ is the sum of two equal chain lengths.
Only one chain could not reach $m$. All the statements
apply also to a $p$-power element after taking a power of
order $p$, which does not increase ranks or nilpotence
indices.

## 4. All shorter chains

There is a stronger consequence of the dimension test.
Suppose $V$ is a nontrivial absolutely simple module as in
§2, $c$ has order $p$ and
$$
                     (c-1)^{p-1}V^+=0.
$$
Then necessarily
$$
      q=4p-1,\qquad m=p,\qquad \dim V=4p-2,
      \qquad \dim V^+=2p-2 .
$$
In particular on $V^+$ the operator $c-1$ has two chains
of length $p-1$ and $(c-1)^{p-2}$ has rank two.

Indeed §3 gives $\dim V^+<2m$ and this dimension is even.
As $d$ is a positive multiple of $m$ and $d\le\dim V^+$,
we have $d=m$. Thus
$$
                       3m<\dim V\le4m-2.              \tag{3}
$$
Consider the upper translation subgroup $U$ of order $q$.
It has order prime to $p$ as seen in §2. The diagonal
projective torus of order $(q-1)/2$ acts freely on the
nonprincipal linear weights of $U$, since a nonidentity
multiplier minus the identity is invertible on the additive
field. At least one such weight occurs by faithfulness.
Consequently
$$
                       \dim V=a(q-1)/2+b,
        \qquad a\ge1,\quad b=\dim C_V(U)\le2.         \tag{4}
$$
To justify the last bound when $b>0$, extend scalars to
split both $U$ and the diagonal group. Choose in the fixed
space a common eigenvector for the diagonal group. The
point stabilizer $B$ then acts on this line through a
linear character. Its induced module maps onto $V$ by
simplicity. It has at most two dimensions of $U$-fixed
vectors since $U$ has two orbits on the cosets indexed
by the projective line and one coordinate determines
the fixed vector on each orbit. Fixed vectors lift by
averaging over $U$. This proves (4) also when the diagonal
group has order divisible by $p$.

Since $4m\mid q-\epsilon$, if $q-\epsilon\ge8m$ then
$(q-1)/2\ge4m-1$, impossible. With $q=4m+1$ the first
positive multiple of $(q-1)/2$ plus at most two is less
than $3m$ and the second is at least $4m$. With $q=4m-1$
only $a=2,b=0$ fits (3). Hence $\dim V=4m-2$ and
$\dim V^+=2m-2$. The chain bound of §3 now gives
$2m-2\le 2(p-1)m/p$, whence $m=p$, proving all the
claims. Absolute simplicity costs only the splitting
field of Part I, Chapter 3, since the result will be
applied to simple constituents after scalar extension.

## 5. Scope

The involution in (1) is inner. This qualification matters
in applying the result to pairs of involutions. For example
in $S_5$ acting on the augmentation space of five letters in
characteristic three, twist the action by the sign. A
transposition now fixes exactly the line on the difference
of its two letters. A disjoint 3-cycle fixes that line.
The alternating subgroup acts nontrivially.

All splittings above use finite cosets, modules of dimension
at most the given dimension times the group index at one
induction, and kernel chains of length at most the dimension.
Their existence and scalar extensions are in the scope of
Part I, Chapter 3. The argument avoids decomposition matrices
and requires no general correspondence theorem for modules.
