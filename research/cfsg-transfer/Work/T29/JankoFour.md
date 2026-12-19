# From twelve signed words to a simple group at index 8

**Theorem.** The group $P=P_8$ on the twelve words is simple of order
$86775571046077562880$. Evaluation identifies it with the binary group
of degree 112 in [J4 §2](../../HighRank/quasithin/J4.md). Thus any
nontrivial table generated subject to the words admits all three
lists of [L2–L4](Catalogue.md).

We first prove the upper bound in the abstract group. The new steps
are to find an elementary abelian subgroup normalized by the first
two letters and then count cosets using 20 rows. For the reverse
inequality we use the seven weighted double cosets already checked
in the matrix image. Neither argument assumes a simple input table.

## J1. The first two letters and the 3795 involutions

Write $a,b,t$ in the order in [S1](Sources.md). In [janko.mjs](janko.mjs)
$t$ is called $c$ and uppercase denotes inverse. The seven words on
$a,b$ alone are byte for byte the words of row 4. By the
[coset upper bound at 4](../../HighRank/transfer/Presentations.md#3-five-short-subgroup-bounds)
they define a group $U$ of order at most 244823040. The program checks
the words in the two [degree-24 permutations](../../B5/eights.json)
under M24, multiplying as functions, rightmost first. Their generated
order is 244823040 by the elementary stabilizer test below, so they
realize the entire group $U$. We use the natural map from $U$ into
$P$ without presuming injectivity.

Code permutations by images on $0,\ldots,23$ using the digits
$0,\ldots,9,a,\ldots,n$ respectively. At level $i$ of a chain
keep generators fixing the earlier points and representatives
$r_j$ sending $i$ to $j$, initially $r_i=1$. To strip an element
$g$ already fixing earlier points, replace it by $r_{g(i)}^{-1}g$
and proceed to the next level. On finding a missing representative,
put the current residue into the generator lists down to and
including the current level. Close the affected orbits, setting
$r_{u(j)}=u r_j$ at a new target for generator $u$.
Test that each edge element $r_{u(j)}^{-1}u r_j$ strips to identity
at the later levels. Repeat after inserting any unmet residue.
Each new generator lies in the subgroup being formed, and each
insertion enlarges at least one orbit. On success the edge elements
generate the stabilizer by writing a positive word fixing $i$ along
its successive images of $i$ and inserting representatives and their
inverses. Positive words suffice in a finite permutation group.
The product of orbit lengths therefore gives the order. To add a
generator to an existing chain, strip and proceed as above.
A generator already stripping to identity belongs to the subgroup.

A *trio* is a partition of the 24 letters obtained by applying $U$
to the following three sets, given in the digit convention above.

~~~text
1278cfil   359abdjm   046eghkn
~~~

Number the trios from zero in order of discovery, starting here.
Process each in turn by $a,b$ in that order, recording a permutation
$p_i$ taking trio 0 to trio $i$, with $p_0=1$. This gives 3795 trios.
For lookup, the least and greatest of the three 24-bit masks suffice
since the third is the complement of their union.

By closure of 64512 elements,
$$
           V=\langle a,\; bab(ab^{-1})^2(ab)^3\rangle
$$
is the full stabilizer of 0. The generators stabilize 0 and the
orbit length times 64512 is $|U|$. Two mixed words say exactly
that $t$ centralizes these generators, and $t^2$ is listed.
Consequently the involutions or identities
$$
       t_i=p_i t p_i^{-1},\qquad u t_i u^{-1}=t_{u(i)}
$$
are well defined in $P$ for $u\in U$ mapped there.

In a mixed word collect $U$ letters on the right. If the current
final permutation is $g$, the next $t$ contributes $t_{g(0)}$ before
that permutation. The last two remaining relations give
$$
 \begin{aligned}
 t_{60}t_{77}t_{47}&=1,\\
 t_0t_{2250}t_0t_{547}&=h_*,\qquad h_*=\text{418d0bgf29a5c3n76kijhlme}.
 \end{aligned}
$$
These equations are checked by direct conversion on the numeric
lists. The right side is the **inverse** of the final permutation.
For later use put
$$
       d=(ba)^4 b^{-1}a,\qquad Z=(b d^{-1}t d)^3
                     =t_{162}t_{142}t_{126}.
$$
This is the word defining the third subgroup generator in J4 §2.

## J2. Short identities between trios

Use the least label of the $V$-orbit of $p_i^{-1}(j)$ as the type
of the ordered pair $(i,j)$. The following lengths result.

| Type | 0 | 1 | 4 | 7 | 15 |
|---|---:|---:|---:|---:|---:|
| Length | 1 | 1008 | 2688 | 56 | 42 |

For the first mixed equation of J1 move the first label to 0 by
left conjugation by $p_{60}^{-1}$, then conjugate by $V$. The
second labels fill type 15. Thus $t_i t_j=t_k$ for every pair
of this type with a specified $k$. In particular the factors
commute. For the second equation, conjugation by $V$ covers type
1 and gives
$$
                  t_i t_j t_i=t_k h.
$$
Here $h^2=1$ and $h$ fixes $i,j,k$ by permutation checks. For either
rule first store a result with initial label 0 for each second label,
using the first occurrence in closure order of $V$ by its displayed
generators. General pairs follow by conjugating by $p_i$.

The type 7 pairs also commute. For $(0,7)$ write $t_0=t_{15}t_{481}$
by type 15. Apply the type 1 rule to $t_7 t_{15}t_7$ and
$t_7 t_{481}t_7$. Moving the two permutation factors to the right
gives $t_{3401}t_{1033}$ with final permutation 1. Type 15 gives
$t_{3401}t_{1033}=t_0$. This proves the claim by conjugation. We
use no rule for type 4.

## J3. The 1771 letters and the elementary abelian subgroup

A *sextet* is a partition into six sets of four in the $U$-orbit
of the six nonempty intersections of trios 0 and 7. Use discovery
order starting at 0 with $a,b$ as before. There are 1771 sextets.
For each, pair its six parts in all 15 ways and take the three
unions in each pairing. These are distinct trios from J1. Among
the corresponding 15 letters $t_i$ every distinct pair has type
7 or 15. Hence they commute. On 15 binary coordinates impose the
linear relations $e_i+e_j+e_k=0$ from the type 15 rule within
these trios. The quotient has dimension five at each sextet.
Equality of vectors there suffices to deduce equality of products
in $P$.

Set $z_0=t_0t_7t_{1664}$. Assign a three-letter word $z_s$ at
each new sextet $s$ by transporting the three labels along its
discovery edge. For each of the $2\cdot1771$ edges from any sextet
to the next under $a,b$, test that the transported word and the
assigned word have the same vector in the indicated quotient
at the target. This proves
$$
                   u z_s u^{-1}=z_{u(s)}\quad(u\in U).
$$
Each $z_s$ squares to one. The same quotient test on $162,142,126$
shows that $Z$ is one of them.

The following quotient tests permit short representatives of
three different letters.

| Sextet | Product of trio letters |
|---:|---|
| 0 | $0,319,583,712$ |
| 98 | $0,284,920,29$ |
| 272 | $103,660,450$ |

For the second and third sextets use the intersections from pairs
$(0,8)$ and $(0,460)$ respectively. Multiply the first two words
and collect to the last word as follows. Every letter used is either
0 or shares a block with trio 0. Give 0 priority zero and the rest
priorities 1,2,3 by the order of the three sets displayed in J1,
using the shared block. At the leftmost adjacent pair of nonincreasing
priorities, cancel equal letters or replace distinct letters of the
same priority by the type 15 product. For decreasing priorities,
interchange commuting letters of type 7 or 15. In type 1 use
$t_i t_j=t_k t_i h$ by J2 and apply $h$ to later labels before
collecting the permutation on the right. This reaches the last
displayed word with final permutation 1. Thus $z_0z_{98}=z_{272}$.

Transport this unordered triple by $a,b$ to obtain 26565 triples,
called lines below. Since the letters square to one, on any line
$\{i,j,k\}$ we have $z_i z_j=z_k$ in either order, with any two
letters on the left. Each vertex has 90 neighbors. No pair occurs
on two lines.

For fixed $i\ne0$ start with the ordered pair $(0,i)$. From
$(j,k)$ take any common neighbor $m$. If the two lines through
$m,j$ and $m,k$ have third entries $u,v$ respectively, pass
to $(u,v)$. This preserves the ordered product, since
$$
             z_j z_k=(z_j z_m)(z_m z_k)=z_u z_v.
$$
Close the set of pairs under these steps. The table counts
initial choices of $i$.

| Number of pairs reached | Reaches $(i,0)$ | Choices |
|---:|---|---:|
| 90 | yes | 90 |
| 20 | yes | 240 |
| 4 | no | 1440 |

Include 0 with the 330 positive cases in a set $D$. Each $z_m$
for $m\in D$ centralizes $z_0$. On the 1440 remaining vertices
join $j,k$ when their line has third entry $m\in D$. This graph
is connected by closure from the first remaining vertex. Hence
$z_0^{z_j}$ is constant there, since $z_k=z_m z_j$ across an
edge, writing $x^g=g^{-1}xg$. The line $\{4,57,673\}$ lies
entirely in this connected set. It follows that
$$
       z_0^{z_{673}}=(z_0^{z_4})^{z_{57}}
                     =(z_0^{z_{57}})^{z_{57}}=z_0.
$$
Thus $z_0$ commutes with all $z_i$, and by conjugation these
letters commute pairwise.

The 26565 binary relations on 1771 letters have rank 1760.
The program eliminates by greatest nonzero index, using the
first available pivot at each index. We conclude that
$$
 E=\langle z_s:s\text{ a sextet}\rangle,\qquad
 K=\langle U,Z\rangle=EU,\qquad
 |E|\le 2^{11},\qquad |K|\le501397585920.
$$
Here $E$ is elementary abelian and normalized by $U$. The
equality for $K$ follows from transitivity on the sextets.

## J4. The twenty rows

Count right cosets of $K$ in $P$. Represent a row by a coset $X_r$,
and its points by $X_r g$ for $g\in U$. Initially $X_1=K$. Keep a
subgroup $S_r\le U$ proved to stabilize $X_r$. Thus the row uses
at most $[U:S_r]$ cosets. A row has 3795 slots for $X_r t_i$
with targets $X_s h$. The rule at an arbitrary point is
$$
                  (X_r g)t_i=(X_r t_{g(i)})g .
$$
Use the following deductions.

* The initial row has $S_1=U$ and the others start with trivial
  subgroup. A missing edge can always be given a fresh row denoting
  its end coset. Enter an edge and its inverse using the slot formula.
  Two known targets of one slot give equal cosets. They always have
  the same row number in this run. For an equality $X_s g=X_s h$
  adjoin $h g^{-1}$ to $S_s$ by the J1 test.
* A new stabilizer generator $v$ and a known slot $X_r t_i=y$
  give $X_r t_{v(i)}=yv^{-1}$. Apply this for each existing slot
  at generator insertion and also for each newly recorded slot with
  all current generators.
* Given $x t_i=y$, replace $x,y$ by $x p_i,y p_i$ so that
  $x t_0=y$. For each type 15 pair $(0,j)$ use $y t_j=x t_k$.
  Either known edge forces the other.
* Use quadruples $(j,l,k,h)$ for equations
  $t_0 t_j t_l t_k=h$. For type 7 take $(j,0,j,1)$.
  For type 1 take $(j,0,k,h)$ from J2 at $(0,j)$, and
  $(j,l,j,h')$ from $t_j t_0 t_j=t_l h'$ at $(j,0)$.
  These are valid since the respective final permutations have
  square one and fix the labels in the equation.
  With $x t_0=y$ there is a path of three edges from $y$ to $x h$.
  Follow its known prefix and reverse suffix. One missing edge is
  forced by the other two. The last slot lookup may omit the extra
  $h$ on the source since $h$ fixes its label $k$, but its target
  is multiplied by the whole tail including $h$.

Perform the type 15 scans in increasing order of $j$. Then use
the first 160 quadruples, all 56 from type 7 followed by both
quadruples in the displayed order at the first 52 type 1 choices.
Use increasing $j$ within each type. Skip paths with no missing
edge. Scan both orientations of explicitly entered edges when they
fill new slots. Stabilizer propagation need only queue a new slot
for further propagation. Use last-in first-out stacks, processing
conflicts first, new slots second and scans third. Within a scan
install a forced edge in path order, forward then backward.

Begin with $X_1 t_0=X_2$ and drain the stacks. The equation
$z_0=t_0t_7t_{1664}\in K$ now gives $X_2 t_7=X_1 t_{1664}$.
Enter it and drain again. Whenever a slot is missing in increasing
row and label order, introduce a fresh row and drain before
continuing. The program checks an allocation cap of 20 rows.
The counts are 64 stabilizer enlargements, 75900 filled slots and
6378 explicit scans. Every slot in every row is filled. The
successive row bounds $[U:S_r]$ are

~~~text
1 3795 318780 5100480 1912680 81607680 15301440 40803840
1275120 7650720 478170 12241152 2550240 2550240 212520
967680 53130 11385 26565 1771
~~~

All recorded facts are consequences of actual coset equalities in
$P$. A fresh row never asserts inequality with an old one. Induction
on word length covers all cosets since each row contains its full
$U$-orbit and the slots account for $t$. Summing gives
$$
                        [P:K]\le173067389.
$$

## J5. Lower bound and identification

Use the independent [matrix check](../../HighRank/quasithin/j4/verify.mjs)
with [its input and replay record](../../HighRank/quasithin/J4-review.md).
Here are the precise parts of [J4 §§1–3](../../HighRank/quasithin/J4.md)
used in this direction. Form $A$ generated by $X,Y,T$ in binary degree
112. The twelve words hold there, giving an evaluation $P\to A$ onto
this generated image. Its subgroup $K_0$ generated by $X,Y$ and the
evaluated $Z$ has order $501397585920$ by the paired stabilizer
calculation with 38978 final edges. Membership by the translation
test rejects $T\in K_0$. These are numerical assertions about the
matrices. The initial simple-table identification in J4 §2 is
unnecessary.

The 61 checked seeds, stabilizers and plane partitions in J4 §3
supply the hypotheses of the integer weight argument of J4 §1.
By [R1](Ranks.md), since $T\notin K_0$ the 64-subset test gives
$[A:K_0]=173067389$. This matches the upper bound in J4 above and
the subgroup order matches J3. Hence evaluation is an isomorphism,
$U$ embeds, $E$ has order $2^{11}$ and $K=E\rtimes U$.
The order of $P$ is the claimed product.

Moreover the seven double cosets have actual right-coset counts
$$
       1,\ 15180,\ 3400320,\ 32643072,\ 28336,\ 54405120,\ 82575360.
$$
Indeed the positive constant weight identity covers all cosets.
The displayed numbers are upper bounds from the checked subgroup
indices, and their sum is the actual total. Thus the orbits are
distinct with equality in each bound. Any subgroup between $K$ and
$P$ would have index over $K$ the sum of a selection including
1 and dividing the total. The same 64-subset test leaves only the
two endpoints. Hence $K$ is maximal.

## J6. Simplicity

In the paired affine model the first two generators of $K$ are
linear and the third is translation by the first basis vector.
Thus $E$ is the entire translation subgroup. Its centralizer in $K$
is itself since conjugation on translations is the linear part.
The nonzero columns in dimension 11 form two orbits under the
first two generators, of sizes 1771 and 276 by direct closure.
Neither size plus one is a power of two. Hence $E$ is irreducible
under $U$.

The subgroup $E$ normally generates $P$. To see this, the sextet
numbered 1 in J3 has representatives
$$
              z_1=t_{403}t_{844}t_{879}
                 =t_{1972}t_{844}t_{1073}.
$$
Conjugate the first product by $t_0$. J2 applied separately to its
factors, moving final permutations to the right, gives the second
product followed by
$$
                     h=\text{412503h78a9dcbnfk6imglje}.
$$
Thus $t_0 z_1 t_0=z_1 h$. The first seven left conjugates of $h$
generate $U$ by the J1 order test. Here the list starts with $h$
and appends $a v a^{-1},b v b^{-1}$ for each entry $v$ in turn.
Thus killing $E$ kills $U$. The first mixed equation of J1 then
forces $t^3=1$, so $t=1$ by its square.

Consider the action on cosets of $K$. Its kernel meets $E$ either
trivially or in $E$, and the latter would kill the whole action.
In the former case the kernel centralizes $E$ since both are normal
in $K$. It therefore lies in $E$, so is trivial. The action is
faithful and primitive by maximality.

Every nontrivial normal subgroup $N$ of $P$ is now transitive.
If proper, then $N\cap E=1$ by irreducibility and normal generation.
As before $N\cap K$ centralizes $E$ and is trivial. This would give
a regular normal subgroup of order
$$
           173067389=11^2\cdot29\cdot31\cdot37\cdot43.
$$
Among the divisors of $11^2\cdot29\cdot31\cdot37$ the only one
congruent to 1 modulo 43 is 1. The unique Sylow 43-subgroup would
be characteristic in $N$, hence normal in $P$, but too small to
be transitive. This contradiction proves simplicity.

## J7. Replay and arithmetic

Run [janko.mjs](janko.mjs) and
[the earlier verifier](../../HighRank/quasithin/j4/verify.mjs).
Both are included in [replay.py](replay.py) with observed outputs
in [results.txt](results.txt). The new program rejects changing
one sign of the centralizing word, applying a type 15 rule to a
type 1 pair, a damaged sextet word and an insufficient row cap.
The matrix verifier has six further controls in its record. The
proof requires no external presentation comparison.

The chains have 24 levels with at most 24 orbit entries per level.
Each insertion strictly enlarges an orbit. Each slot receives an
initial target at most once, each stabilizer enlargement is strict,
and each pair of slot and generator receives at most two propagations.
Every explicit scan has 202 tests of bounded length. This bounds
the queues by primitive recursive functions of the displayed constants.
Trio lookup uses integers below $2^{48}$. The 1771-column elimination
uses binary integers of at most 1771 bits. The final order product is
an ordinary integer, never computed in floating point. See
[J4-B](../../HighRank/quasithin/J4-review.md) for the matrix bounds.
The two signed comparison directions and their fixed transition
witnesses now use [L1–L4](Catalogue.md).
