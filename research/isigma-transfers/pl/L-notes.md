# Cyclic links, complementary trees and traces

Original mathematical working notes for the $I\Sigma_1$ transfer, 19 December 2026.
The [earlier study](FEASIBILITY.md) and the [finite PA assertion](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246)
fix the input and output tests. The [PA move argument](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L422-L491)
already gives the local reductions. These notes concern the new proof and the
converse certificate problem. The [manuscript](L.tex) and [checks](L-record.md)
give the resulting statement and its scope.

## L.N1. Changing the induction

The literal induction asserting a successful trace for every smaller input
starts with a universal quantifier over complexes. The size of the vertex
set does not bound the numbers used as names or the length of any submitted
link trace. Even a primitive recursive test for traces does not turn this
induction into an instance of the required scheme. One could renumber
vertices, bound the new states and then use a finite table. An easier
route is to follow one run, checking three local invariants on the actual
complex at each step. New witnesses for all of $C$ are unnecessary during
the reduction. Arbitrary link traces are inputs for a separate reverse run,
so their lengths need no bound in terms of the number of vertices. Treat
all run prefixes by fixed primitive recursive functions. This needs only
induction with a witnessed computation.

The proposed recognizer tests $S_0$ (two vertices), $S_1$ (connected and
2-regular), $S_2$ (connected edge graph, cyclic links, Euler number two)
after purity. The reverse implication from a move trace to each $S$ is
useful. Every move has an inverse, and an arbitrary insertion at a triangle
in dimension two just subdivides one edge in each of its three links and
adds a triangular link. This completes the list of local moves, including
arbitrary insertions that the trace builder itself never uses.

In either positive dimension connectedness follows directly over
$\mathbb F_2$. A component indicator and its complementary indicator would
give distinct nonzero rows after multiplication by the degree-zero basis
matrix. They both annihilate edge boundaries, so could both see only the
unpaired column. Two distinct nonzero bits cannot occur. This bypasses any
classification of finitely generated abelian groups. Euler number two comes
from counting pairs in dimension two.

## L.N2. Filling with two trees

In the rank proof of the older proposition the boundary from triangles has
rank $F-1$ and that from edges has rank $V-1$. A counting version would
fix a zero coefficient at one triangle, inject its $2^{F-1}$ vectors of
coefficients into cycles, then inject cycles into the $2^{E-V+1}$ bit
strings off a tree. Equality gives surjectivity by finite counting. This
is enough for a flip but gives less information than solving the equations.

Choose a spanning tree $T$ by adjoining one vertex at a time. The latest
endpoint of a nonzero tree chain in the growth order has only its parent
edge in the support, so a cycle on the tree vanishes. At each primal edge
there are exactly two incident triangles, since a neighbor in a link has
degree two. The graph on triangles joined across edges is connected by
the cyclic order at each vertex and then by edge paths. Its subgraph
using just edges outside $T$ stays connected. If it split, the binary
boundary of the triangles in one component would be supported on $T$,
yet nonzero by connectivity of the full dual graph. Since it has
$E-(V-1)=F-1$ edges the subgraph is itself a tree $T^*$.

Root this tree at a triangle $\rho$. Each other triangle $s$ has a parent
$p$ across a unique edge $e_s$ off $T$. Use increasing vertex order for
the orientation and put $\epsilon(s,e)=[\partial s:e]$. To prescribe
coefficient $\lambda$ on $\rho$ and boundary values $u$ on edges off
$T$, set

$$
a_\rho=\lambda,\qquad
a_s=\epsilon(s,e_s)\bigl(u_{e_s}-\epsilon(p,e_s)a_p\bigr).
$$

The resulting chain $A(\lambda,u)$ is unique by the parent order.
This works over the integers and modulo two. If $z$ is a cycle take
$u$ to be its restriction off $T$. Then $z-\partial A$ is a cycle on
$T$ and vanishes. No orientation on the surface was assumed. In fact
$A(1,0)$ has all coefficients $\pm1$ and is an integral cycle. For a
coordinate vector $u$ on a single edge off $T$, $A(0,u)$ is supported
on the descendant subtree beginning across this edge and has coefficients
$\pm1$ there. These are the only two kinds of nonzero input needed to
construct the matrix witnesses.

## L.N3. Reversing the certificate implication

The argument for $C\Rightarrow M$ alone would discard most of the witness.
The two-tree calculation also gives $S\Rightarrow C$ without an integral
normal form algorithm. Write $P(x,y)$ for the signed chain of the tree
path, $o$ for its root and $q$ for projection off the tree.

* At degree zero take $o$ and the boundaries of the tree edges. The
  inverse sends $x$ to the expression $o+\partial P(o,x)$. Independence
  uses coefficient sum and the absence of tree cycles.
* At degree one in dimension two take the tree edges and the vectors
  $\partial s$ for $s\ne\rho$. Each oriented edge $e=xy$ splits as
  $P(x,y)+\partial A(0,qe)$ since $e-P(x,y)$ is a cycle. The projection
  $q$ on a relation eliminates the triangle coefficients by the same
  parent equations. At degree two use all $s\ne\rho$ together with
  $A(1,0)$. To invert, replace $\rho$ by the latter chain minus its
  nonroot terms. The coefficient of each paired image in its assigned
  basis is $+1$ even when the simplex orientations disagree. All basis
  and inverse entries have absolute value at most one.
* For a cycle in dimension one there is a single edge $e=xy$ off the
  tree. Add $e-P(x,y)$ to the tree basis in degree one.
* Link certificates are already the zero and one dimensional algorithms.
  For a fundamental loop on $e_s$ expand that edge along the two other
  sides of $s$. Each further edge off the tree leads to a child triangle.
  Process the subtree in parent order. A child edge can occur only once
  because the input loop had one edge off the tree, and only its parent
  introduces that child edge. There are at most $F-1$ expansions, each
  adding one step to the initial length at most $2V-1$. The rest is a
  tree walk. Delete a spur at a vertex of greatest positive depth until
  the walk is constant. Thus each reduction has at most $F-1$ triangle
  edits and $V+\lfloor F/2\rfloor-1$ spur deletions.

## L.N4. Quantitative changes

At a vertex $v$ of degree at least four take consecutive link vertices
$a,b,c,h$. If $ac$ occurs, fill the cycle $vacv$ with binary coefficients.
At $vc$ the coefficients on $vbc$ and $vch$ differ. All triangles through
$b$ have the first coefficient and all through $h$ have the second, so
$bh$ is absent. This uses ambient incidence and works at length four,
where advancing one step wraps around the cyclic list. It does not assume
that $vac$ is a triangle. Either $vb$ can flip to $ac$ or $vc$ to $bh$.
After the flip recalculate the links, retaining the same $v$ until its
degree is three.

The average degree at a current vertex count $V$ is $6-12/V$. Below
$12$ it is strictly less than $5$, below $6$ strictly less than $4$.
Thus the total number of deletions and flips used for $V=n,\ldots,5$ is
at most

$$
(n-4)+(n-5)_+ +(n-11)_+.
$$

At $V=12$ the average is exactly $5$ and a degree-five minimum is possible.
At $V=6$ one must likewise allow a degree-four minimum. No claim of
optimality for a surface follows from the estimate. For a graph cycle
the bound $n-3$ is optimal by the net vertex change.

For an explicit upper bound under nested pair coding use
$p(a,b)=(a+b)^2+a$, $H(x)=(2x+1)^2$. A list with $k$ entries has an
outer length pair and $k$ iterated pairs terminating in zero. The largest
number occurring before pairing is bounded by $U$, the larger of $3n+2$
and the maximum input label. A state pairs a vertex list of at most $n$
entries with a list of at most $2n$ facets, each of length at most three.
Its depth is at most $2n+6$. An exchange or the terminal relabeling has
depth at most seven when tagged. There are at most $3n+2$ states. Pairing
their list with the transition list gives total depth at most $5n+10$,
so $H^{\circ(5n+10)}(U)$ suffices even for the full numerical code.
The useful size estimate for an explicit array is quadratic in $n$ label
occurrences, since every state is retained.

## L.N5. Small calculations and checks after writing the proof

Take the boundary on $0,1,2,3$, primal tree edges $01,02,03$,
root $0$ and dual root $123$. The other dual vertices are its three
children across $12,13,23$. In increasing order of labels one obtains

$$
\begin{aligned}
\partial(123)&=23-13+12,\\
A(1,0)&=123-012+013-023,\\
13&=-01+03+\partial(013).
\end{aligned}
$$

For the last edge the based walk $0130$ expands to $01030$ and then
contracts by two spur deletions. The integral sign of a boundary column
matters even when both inverse products are correct. Negating one
degree-zero partner and the corresponding row of its inverse preserves
both products and makes its paired differential coefficient $-1$.
This is one of the negative controls in the [diagnostic](L/check_trees.py).

For a nonfacial cycle example take the suspension of the triangle
boundary $012$ with poles $3,4$. The link order about $0$ is $1,3,2,4$.
The first proposed chord $12$ occurs, but $34$ does not. The cycle
$0120$ fills modulo two by $013+023+123$. In the two sectors the
triangles $032$ and $024$ have different coefficients, as predicted.
The alternative flip $02\longrightarrow34$ works. The full algorithm
could start instead by deleting a pole of degree three.

Summing cycle lengths minus three at all vertices gives
$2E-3V=3V-12$ exchanges for all link certificates. There are $F-1$
fundamental loops, each with at most $4V-8$ edits and each walk of
length at most $4V-6$. Including the full path between every two
edits gives a cubic bound in label occurrences for the complete
certificate. All integral matrices have order at most $3V$.

The [sample output](L/check_trees.txt) concerns only the new tree and
sign checks. The second labeling uses large names and, from five
vertices on, permutes the order of labels. There are
$2(4\cdot4+5\cdot6+6\cdot8+12\cdot20)=668$ choices of family,
label order, vertex root and triangle root. They exercise $10{,}188$
fundamental loops. Existence and correctness in arithmetic rely only
on the proof for arbitrary inputs.

## L.N6. The short cyclic walk

Review of the first wording of the chord lemma pointed out a necessary
qualification. If four consecutive vertices means a four-term walk,
the triangle link in the tetrahedron gives $a,b,c,a$. Both proposed
chords $ac$ and $ba$ occur. The binary filling proof uses $h$ off
the cycle $vacv$. Explicitly require link length at least four and
four distinct consecutive vertices. The reduction already branches
to deletion at degree three, so every use of the lemma meets the
repaired hypothesis.
