# Completion from central involutions of local perfect groups

## 1. Data and conclusion

Use $H_T=C_G(T)$, $U_T=O(H_T)$, $X_T=H_T/U_T$ with $O$
the odd core. Use one letter in the subscript for its cyclic
subgroup. A canonical lift in any group is the terminal
derived group of the preimage of a component modulo its
odd core. Use [LocalTransfer](../outer/LocalTransfer.md).

Let $A$ be elementary abelian at two of rank at least four.
Suppose $A$ has a subgroup $B$ of index at most two generated
by involutions $e$ with the following property:
$$
      e\in J_e,\qquad J_e\text{ a canonical lift in }H_A.    \tag{1}
$$
It is enough to check actual membership in the corresponding
component of $X_A$. Indeed $e$ is central in $H_A$, and
membership modulo $U_A$ gives $e\in J_e U_A$. Since $J_e$
is normal in this product and the quotient is odd, $e\in J_e$.
As an example one can use the central signs of commuting
special linear groups on disjoint planes, with one additional
involution centralizing the system.

We assume the catalogue on the nonabelian simple quotients
of components of $X_c$ for $c\in A^\#$. See §4 for the
precise additional finite tests on some presentation rows.
The conclusion is
$$
 \begin{gathered}
  \bigcap_{f\in F^\#}O\big(C_{X_c}(f)\big)=1
       \quad(F\le A,\ |F|=4,\ c\in A-F),                    \tag{2}\\
  W(A)=\left\langle \bigcap_{f\in F^\#}U_f:
                               F\le A,\ |F|=4\right\rangle
                          \text{ is odd},                    \\
  C_{W(A)}(a)\le U_a\quad(a\in A^\#),\qquad
  C_{W(A)}(F)=\bigcap_{f\in F^\#}U_f .                        \tag{3}
 \end{gathered}
$$
In particular two systems as here sharing an eight have
the same $W$. For each $a\in A^\#$ the subgroup $U_a$
normalizes $W$. In (2) and below an element in a centralizer
argument inside a quotient denotes its image there.

## 2. Passing to an individual simple group

Here is the central-cover detail needed to use a simple
four-group test. Let $X$ have $O(X)=1$ and let $V$ be a
four in $X$ with $V\cap E(X)\ne1$, where $E(X)$ denotes
the layer. Take
$$
                          y\in\bigcap_{v\in V^\#}O(C_X(v)).
$$
Then $y$ centralizes $O_2(X)$, since a nonidentity element
of $V$ in the layer centralizes $O_2(X)$ and the two normal
subgroups of coprime orders in its centralizer commute.
In particular $y$ centralizes the centers of the components.

Fix a component $L$ with $S=L/Z(L)$. If $v\in V^\#$ centralizes
$L$, its centralizer has $L$ as a component by subnormality,
so $y$ centralizes $L$. If $v$ moves $L$, the diagonal
$\{l l^v:l\in L\}$ is a component in $C_X(v)$, as follows by
intersecting with $LL^v$ and taking the derived group there.
Thus $y$ centralizes the diagonal. Its two-coordinate support
is intrinsic, so $y$ preserves both factors individually by
odd order and centralizes $L$ by projection and perfectness.

We are left with $V$ normalizing $L$ and inducing a faithful
four $V^*$ on $S$. Choose $v\in V^\#\cap E(X)$. Its action
on $L$ is induced by a noncentral element $a\in L$, a
2-element because $a^2\in Z(L)$ and $Z(L)$ is a 2-group.
In particular $a\in C_X(v)$. If $y$ moved $L$ then
$[a,y]$ would project to an involution on its simple
coordinate, impossible in the odd group $O(C_X(v))$.
Thus $y$ induces an automorphism $y^*$ on $S$.

Put $J=S\langle y^*,V^*\rangle$ inside $\operatorname{Aut}(S)$.
We claim that
$$
                      y^*\in\bigcap_{u\in(V^*)^\#}O(C_J(u)). \tag{4}
$$
For any $f\in V^\#$ let $P$ be the image of $C_L(f)$ in
$K=C_S(f^*)$. On the preimage of $K$ in $L$ the map
$l\mapsto l^{-1}l^f$ is a homomorphism to $Z(L)$.
Factoring by $[Z(L),f]$ gives a homomorphism on $K$
with kernel $P$. Since $y$ centralizes both $f$ and
$Z(L)$, it acts trivially on $K/P$ and preserves $P$.
Thus $P\langle y^*\rangle$ is normal in
$C_J(f^*)=K\langle y^*,V^*\rangle$, since $V$ preserves
the fixed group of $f$ and centralizes $y$. Moreover $y^*$
belongs to the odd core of $P\langle y^*\rangle$ by
intersecting $O(C_X(f))$ with $\langle C_L(f),y\rangle$
and projecting. This proves (4). In particular no
surjectivity of $C_L(f)$ onto $C_S(f^*)$ was needed.

## 3. Why the alternating and projective line exceptions disappear

Fix $c$ in (2) and apply §2 with $X=X_c$, $V$ the image
of $F$. The image of $A$ in $X$ is isomorphic to $A$
since the kernel is odd. Each $J_e$ of (1) maps to a
canonical lift in $C_X(A)$. Indeed the centralizer map
from $H_A$ is onto by fixed lifting through $U_c$, with
odd kernel. Thus by LocalTransfer §§1–2 the image lies in
$E(X)$. In particular $B$ maps inside the layer and
$V\cap E(X)\ne1$.

For a component $L$ as in the last case of §2, at least
one generator $e$ of $B$ acts nontrivially on $L$, since
$V^*$ is faithful. Let $A_L$ be the stabilizer of $L$
in $A$ and let $T$ be its image in $\operatorname{Aut}(S)$.
It is elementary abelian and contains the nontrivial
inner involution $e^*$ induced by $e$. Since $e$ acts
through the image of $J_e$, the coordinate projection
of that image onto $S$ is nontrivial. By
[LocalTransfer §2, (3)](../outer/LocalTransfer.md) this
projection is a canonical lift in $C_S(T)$. In particular
$$
   e^*\in S\cap T\text{ is an involution in a perfect
                      subgroup of }C_S(T).                   \tag{5}
$$

For $S=\operatorname{PSL}_2(q)$ the centralizer of an inner
involution is soluble, by the linear calculations of
[III.4](../../RankTwo/04-tori.tex) and the elementary
upper unipotent calculation in characteristic two. Hence
(5) is impossible. The same is true in the alternating
groups on five or six letters directly from a double
transposition.

For $S=A_n$, $n\ge7$, view $T$ as permutations by
[Alternating §1](../balance/Alternating.md). We use also
that the perfect subgroup in (5) is a canonical lift $P$.
It centralizes every normal 2-subgroup of $C_S(T)$.
Indeed its component does so modulo the odd core, and
the commutators lie in the intersection of the 2-subgroup
with that odd core.

Group the $T$-orbits by their common point stabilizer
$D\le T$. The action on every orbit in such a family is
regular for $T/D$. The full permutation centralizer
permutes the orbits within a family and acts by translations
on individually preserved orbits, as one sees by choosing
one base point on each. For a family with $D<T$, the even
members of the product of its translation groups form a
normal 2-subgroup of $C_S(T)$. When the family has at
least three orbits choose the same nontrivial translation
on any two and the identity elsewhere. This is an even
permutation, so $P$ preserves every two-set of orbits and
thus every orbit. With at most two orbits preservation
follows from perfectness. Its action by translations on
each of these orbits is trivial by perfectness again.
Thus $P$ fixes every letter moved by $T$, contrary to
$e^*\in P\cap T$ nontrivial.

## 4. Remaining inputs and completion

For the remaining classical, exceptional and half rows the
following results give the vanishing in (4) directly on the
indicated simple groups and their intermediate automorphism
groups:

* [Linear](../balance/Linear.md) in dimension at least three,
  [Unitary](../balance/Unitary.md),
  [Symplectic](../balance/Symplectic.md) and
  [Orthogonal](../balance/Orthogonal.md).
* [FieldFour](../outer/FieldFour.md),
  [OddFour](../outer/OddFour.md) and [OddRee](../outer/OddRee.md).

For the sporadic presentations, [SmallImages §1](../balance/SmallImages.md)
supplies the same test at indices $0$–$6$, $9$ and $10$,
and [StrongSporadic §§3–5](../large/StrongSporadic.md)
at $7,14,22$.
At indices
$$
                   8,11,12,13,\quad 15\text{ through }21,\quad
                           23,24,25                           \tag{6}
$$
the following additional finite premise suffices where
applicable. For every simple image $S$ of the literal index
which occurs in $X_c$, and every elementary abelian
$T\le\operatorname{Aut}(S)$ of rank at most $r_2(A)$
with (5) in a canonical lift over one of the simple
quotients of $J_e$, require
$$
        \bigcap_{v\in V^\#} O(C_J(v))=1
       \quad\text{for fours }V\le T,\quad
                 S V\le J\le\operatorname{Aut}(S).            \tag{7}
$$
In this statement it suffices to take $J=S\langle V,y\rangle$
with $y$ an odd automorphism centralizing $V$, as in (4).
The two tests $|\operatorname{Out}(S)|$ a power of two
and $O(C_S(v))=1$ at every inner involution suffice,
since a four in (4) contains an inner involution.
[Sporadic §1](../balance/Sporadic.md) explains the class
calculation and the model identification still needed
when relying on published tables. The premises (6)–(7)
here are conditional until the applicable direct checks
are supplied. They impose no requirement on any row
without (5). More particularly any candidate $e^*$ in
(5) projects to a central involution in the layer of
$C_S(e^*)/O(C_S(e^*))$. Indeed apply LocalTransfer (2)
inside $C_S(e^*)$ to the remaining operators of $T$.
This is a necessary test at a single involution before
enumerating larger operator groups.

It follows that $y$ centralizes every component of $X_c$,
by (4) and perfectness. It also centralizes $O_2(X_c)$.
Self-centralization of their product puts $y$ in the center
of that product, a 2-group, giving $y=1$. This proves (2).
Together with odd lifting (2) gives
$$
             \bigcap_{f\in F^\#}U_f\cap H_c\ \le U_c .
$$
Indeed $C_{U_f}(c)$ maps into the corresponding normal odd
subgroup of $C_{X_c}(f)$. This is exactly the inclusion
used in [TripleBalance §2](TripleBalance.md) on the
three-point value of each four, in place of the stronger
independent triple premise in that note. Its two odd-span
applications therefore prove (3) and equality on sharing
an eight. Finally the fixed groups on hyperplanes of $A$
generate $U_a$, and each such group normalizes all the
three-point values on its hyperplane. That hyperplane
contains an eight, so those values generate $W(A)$,
proving normalization by $U_a$.

All hypotheses at proper simple sections refer to sections
of the supplied groups. Even for the additional finite tests
the automorphisms and operator subgroups can be searched
in the bounded permutation lists of the actual section.
The conclusion (3) uses only the two odd-span applications
over subgroups and sections of the input table.
