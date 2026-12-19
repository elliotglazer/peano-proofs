# C. Completing larger intersections

Throughout T06 write $H_a=C_G(a)$, $U_a=O(H_a)$, $X_a=H_a/U_a$
for involutions of a finite group. An action on a component means the
induced action on its simple quotient unless otherwise specified.

## C1. Descent from subspaces of codimension two

Let $E$ be elementary abelian at two of rank $n$ and $1\le k\le n-2$.
For $A\le E$ of rank $k$ put

$$D(A)=\bigcap_{a\in A^\#} U_a.$$

Assume just the following balance condition

$$C_{D(A)}(c)\le U_c\qquad(c\in E\setminus A). \tag{C1}$$

Then

$$
 W(E,k)=\langle D(A): A\le E,\ \dim A=k\rangle
$$

is odd, is normalized by $E$, satisfies $C_W(a)\le U_a$ for $a\in E^\#$
and $C_W(A)=D(A)$ for every such $A$. Every $(k+1)$-space in $E$
suffices in the generating formula. Consequently $U_a$ normalizes $W$
at each $a\in E^\#$, and two systems for the same $k$ sharing a
$(k+1)$-space give exactly the same subgroup of $G$.

**Proof.** For $B\le E$ downwards in dimension define $D_B=D(B)$
at dimension $k$ and $D_B=\langle D_C:B<C,\ \dim C=\dim B+1\rangle$
otherwise. Inductively these are odd groups normalized by $E$ and
centralized by $B$, with

$$ C_{D_B}(x)=D_{B+\langle x\rangle}\qquad (x\in E\setminus B,\ \dim B<k). $$

Indeed assign to each nonzero coset $xB$ its odd value
$D_{B+\langle x\rangle}$. For independent cosets $xB,yB$ the $y$-fixed
subgroup of this value is contained in the value for $x+y$ and in the
one for $y$. At the first step an element of the fixed subgroup
centralizes $B+\langle x,y\rangle$ and belongs to all the corresponding
$U_z$ by (C1). At every later step use the already proved equality,
obtaining $D_{B+\langle x,y\rangle}$. Use a complement to $B$ in $E$
for the action and apply the [odd-span theorem](../../B4/OddSpan.md#1-precise-domain-and-odd-order-hypothesis)
at rank three. At higher rank every three-space gives the same odd
completion. Two such spaces meeting in a four give the same group,
by generation of an odd group by fixed groups of a four and the
prescribed fixed groups on that four. Connect any two three-spaces
by successively replacing one basis vector (extend a basis of their
intersection). This gives the inductive claim. No centralizer-normality
condition on the values is required by odd span.

Each $D_B$ with $B\ne0$ is contained in all $U_b$ for $b\in B^\#$
directly from its generators. Take $W=D_0$. Iterating the fixed-group
equalities gives the stated fixed groups. More generally for an odd
group under an elementary abelian action the fixed groups of the
hyperplanes generate. If the rank is at least two, first use a four,
then apply the assertion to the quotient action on the group fixed by
each nonidentity element of the four. The rank-one case is tautological.
Apply this to any $(k+1)$-space acting on $W$. Finally $U_a$ is generated
by fixed groups of hyperplanes through $a$ by the action of
$E/\langle a\rangle$. Each of those fixed groups normalizes all
$D(A)$ from its hyperplane, hence normalizes $W$.
This proves C1. Here and below odd-span and odd-order results are the
internal finite-table results of B4 and Part I.

## C2. A comparison criterion

Two subgroups $E,E'$ with the same $k$ as in C1 need not commute
elementwise. Suppose $P\le E'$ has rank $k+1$ and normalizes $W(E,k)$.
If for every $c\in P^\#$ one has $C_{W(E,k)}(c)\le U_c$, then

$$ W(E,k)\le W(E',k). \tag{C2} $$

Indeed generate $W(E,k)$ by fixed groups of hyperplanes of $P$, all
contained in $D(A)$ for the corresponding $A$. To check the fixed-group
inclusions when $c$ centralizes $E$, one may choose for each hyperplane
$D\le E$ a $k$-space $A\le D$ and prove $C_{D(A)}(c)\le U_c$.
Use hyperplane generation on $C_{W(E,k)}(c)$ and C1.
A variant only uses a $(k+1)$-space $P_0\le E$ centralized by $c$.
Then $c$ normalizes $W(E,k)$ by the generating formula, and one checks
the same inclusion for all hyperplanes $A$ of $P_0$.

## C3. Locating an obstruction

Use $A$ of rank $k\ge2$ in $H_c$. The centralizer map
$H_c\cap H_f\longrightarrow C_{X_c}(f)$ is onto by odd-fiber lifting,
so the image $y$ of a member of $C_{D(A)}(c)$ belongs to

$$\bigcap_{f\in A^\#} O(C_{X_c}(f)).$$

We allow $c$ in $A$, in which case the required conclusion is immediate.
Suppose that some nonidentity $f\in A$ maps into $Z(X_c)E(X_c)$,
the product of the center with the layer. This includes a pure layer
element, or its product with a central correction.
If $y\ne1$, there is a component $L$ of $X_c$ satisfying all of the
following.

* Every element of $A$ preserves $L$, and $A$ acts faithfully on
  $J=L/Z(L)$. Thus any nonidentity member of $A$ known to lie in the
  layer induces a nonidentity inner involution on $J$.
* For each four $V\le A$ containing such a member there is an intermediate
  group $J\le J^*\le\operatorname{Aut}(J)$ with
  $\bigcap_{v\in V^\#}O(C_{J^*}(v))\ne1$.

Here $J$ is a nonabelian simple section of $H_c$. In a simple nonabelian
$G$, this upper group is proper.

**Proof.** Put $X=X_c$. A central correction does not change the
action on any subgroup of $X$. The specified $f$ centralizes $O_2(X)$, so $y$
centralizes it by coprime normality in $C_X(f)$. If some $v\in A^\#$
centralizes a component $L$, then $y$ centralizes $L$ by the component
dichotomy in $C_X(v)$. If $v$ moves $L$, the derived group of the fixed
subgroup on the pair is the perfect diagonal image of $L$. It is a
component of $C_X(v)$ by intersecting subnormal chains, and is centralized
by $y$. The diagonal has intrinsic simple support that pair. Since $y$
has odd order it preserves each member, then centralizes both by simple
projection and perfectness. Hence a component not centralized by $y$
has the faithful action asserted above. Such a component exists by
self-centralization of $O_2(X)E(X)$, whose center is a 2-group.

For any $V$ as in the second bullet, [RootFrame §2](../../HighRank/lifting/RootFrame.md#2-passing-to-an-individual-simple-group)
now applies verbatim. In particular $y$ normalizes $L$: for an inner
nonidentity action from the layer take its noncentral 2-element
representative $z$ in $L$. It commutes with that member of $A$.
Moving $L$ by $y$ would give $[z,y]$ nontrivial of even order on the
$L$-coordinate, impossible in the odd core. For each $v\in V^\#$
the image $P$ of $C_L(v)$ in $C_J(v)$ is the kernel of the displacement
into $Z(L)/[Z(L),v]$. The action of $y$ on that quotient is trivial
because $Z(L)\le O_2(X)$. Thus for $y^*$ induced on $J$, the subgroup
$P\langle y^*\rangle$ is normal in
$C_{J^*}(v)=C_J(v)\langle V,y^*\rangle$ with
$J^*=J\langle V,y^*\rangle$. Intersecting $O(C_X(v))$ with
$\langle C_L(v),y\rangle$ and projecting puts $y^*$ in the odd core of
this normal subgroup, hence in $O(C_{J^*}(v))$. By perfectness $y^*\ne1$.
This proof needs no assertion that all fixed elements lift through an
even central kernel.

The contribution of C1–C3 is that a surviving simple coordinate must
receive a **faithful action of rank $k$**, although the actual balance
test on the simple group still needs only a four.

## C4. Arithmetic

In a table of size $g$, use masks of length $g$ for subgroups, lists
of at most $2^g$ masks and closure by at most $g$ strict enlargements.
The descending recursion has at most $g$ stages. The odd-span applications
have the bounded action descriptions of B4, with a complement chosen
inside the displayed elementary abelian group. Orbit tests on components
and canonical lifts use [LocalTransfer §7](../../HighRank/outer/LocalTransfer.md#7-finite-interpretation-and-checks).
For a simple coordinate its automorphisms are searched among at most $g!$
permutations. C1–C3 apply to any finite group, using the proper
upper-group assertion in C3 only for a nonabelian simple ambient group.
These are primitive recursive bounds within Part I, Chapter 1.
No induction on truth of the catalogue predicate is used.

## C5. Propagation from a previously tested element

The faithful-action conclusion of C3 can be extended beyond $A$.
Suppose that $e$ is an involution commuting with $c$ and normalizing
$D(A)$, and that

$$                C_{D(A)}(e)\le U_e .                         \tag{C3} $$

For example $e$ can centralize $A$ and (C3) may have been proved
at an earlier step of a test of (C1). Then **no active component**
in C3 can be centralized by $e$.

Indeed let $L$ be such a component in $X_c$ and $J=L/Z(L)$.
Consider the members of $C_{D(A)}(c)$ whose images normalize $L$.
They form an odd group $P$, stable under $e$. The action map
$P\to\operatorname{Aut}(J)$ is constant on $e$-orbits if $e$
centralizes $L$. Every fiber has odd size, so each image element
has an $e$-fixed representative in $P$. By (C3) this representative
lies in $U_e$. Its image in $X_c$ therefore lies in $O(C_{X_c}(e))$
by the centralizer lifting used in C3. This odd core centralizes
$L$ since $L$ is a component of $C_{X_c}(e)$ by intersection of
the subnormal chain. This contradicts the nontrivial action in C3.
Acting trivially on $J$ is enough, since any such automorphism of
the perfect group $L$ is trivial by central displacement.

In particular a list of commuting basis signs can be tested first.
At any remaining row each tested sign must act nontrivially on the
active component if it preserves that component. A sign in a
supported lift in the layer preserves each component and centralizes
every component outside its support. Thus **every side containing
a tested sign in its lift is required**. This implication also
holds for tests on a second system provided the individual signs
commute with the first system and (C3) has been checked for the
same $D(A)$. Neither an inclusion $e\in A$ nor an assumption that
the whole of $D(A)$ acts on $J$ is required.
