# A signed comparison at 21

**Theorem.** The presentation $P=P_{21}$ is nonabelian simple of order
$273030912000000$. The action below identifies the entire presentation.
Consequently [L2–L4](Catalogue.md) apply to any nontrivial table
generated subject to its 19 words.

[hn.mjs](hn.mjs) contains the computation. The two steps of the proof
are a coset upper bound by signed deductions, then a check that the
surviving table carries a sufficiently large action. The row method
adapts [T11, Thompson T3–T5](../T11/Thompson.md). Here there are
two extra generators and two different rules for passing the subgroup
through an edge. The action of a central involution on an element of
order five affects the necessary path equations.

## H1. The small subgroups

Use $a,b,c,d,t$ in the given order. In the program $e$ denotes $t$.
Uppercase denotes inverse, with the two signs of $d$ identified by its
square as in [A1](Cosets.md). The complete list after this operation,
checked at startup, is

~~~text
aaaa abababaBBBabababaBBB abbabbabbabb adad AAababbbababbbababbb
AABaab ACac Aeaee babbbcbabbbcbabbbc bbbbbbb bCBCdcbcBcdcdcd
BABCbabc Bdbd ccaa CecEE dd dedede eeeee EBeb
~~~

Write $V,U,H$ for the groups on successive initial segments of length
two, three and four, retaining every supported word. Until the lower
bound, each use in a larger group means the natural image. By A1 the
three upper bounds are

| Letters | Subgroup | Allocated | Live |
|---|---|---:|---:|
| $ab$ | trivial | 13799 | 10080 |
| $abc$ | $ab$ | 185 | 50 |
| $abcd$ | $abc$ | 523 | 352 |

In particular $|U|\le504000$ and $|H|\le177408000$. Use the 50-label
action of $U$ from [A2](Cosets.md) together with the scalar character
$\chi:U\to\mathbf F_5^\times$ taking $a,b,c$ to $3,1,2$. Check each
supported word in both factors. Starting at identity, multiply on
the right by the three generators and retain the first occurrence
of each signature, in discovery order. A signature consists of the
six images at positions $2,0,1,3,4,6$ numbered from zero, and the scalar.
Retaining 504000 signatures proves equality in the upper bound and
uniqueness of each element given its signature. Thus multiplication
and inversion by signature lookup are exact. This argument only uses
the signatures to distinguish elements until the bound is attained.
The recorded permutations are entire permutations on 50 labels.

Enumerate $V$ by $a,b$ inside this model. It has size 10080 and fixes
0. Therefore it is the stabilizer, since the 50-label action is
transitive by the words used to create the labels. The involution
$z=a^2$ is central in $U$. The relations involving $d$ besides $d^2$
and the long word with four occurrences of $d$ give
$$
 a^d=a^{-1},\qquad b^d=b,\qquad z^d=z
$$
where $x^g=g^{-1}xg$. The automorphism $\delta$ of $V$ induced by this
rule has square one. In the enumeration send a positive generator on
the right to its displayed image, checking consistency at every reached
vertex. This verifies the rule on all of $V$, including
$$
 \delta(v)=v z^{\epsilon(\chi(v))},\qquad
 \epsilon(1)=\epsilon(4)=0,\quad \epsilon(2)=\epsilon(3)=1.
$$
The remaining five words yield
$$
 t^5=1,\qquad t^u=t^{\chi(u)}\quad(u\in U),\qquad (dt)^3=1.
$$
In particular $z$ inverts $t$. All equalities so obtained remain
valid if the small subgroup collapses in the full presentation.

## H2. The index bound

An entry $(r,u)$ stands for an actual right coset $X_r u$ of $H$ in
$P$, where $X_1=H$. The row carries a subgroup $S_r\le U$ already
proved to fix $X_r$, starting with $S_1=U$. Hence the row uses at
most $[U:S_r]$ cosets. The other rows start with trivial subgroup.
No distinctness between any rows or between any cosets is required.

Use the first element $p$ in each coset $uV$, indexed by the image
$0^{u^{-1}}$. Thus $u=pv$ with $v\in V$. A row has 54 slots,
giving the targets of $X_r p d$ for these 50 choices and of $X_r t^k$
for $1\le k\le4$. For an arbitrary source use
$$
 (X_r u)d=(X_r p d)\delta(v),\qquad
 (X_r u)t^k=(X_r t^{k/\chi(u)})u.
$$
Exponents here and below are read modulo 5. A missing slot is
unspecified. At the first row all 50 slots for $d$ have target $X_1$.
Each assignment installs both directions by these rules, resolving a
repeated assignment by equating its targets.

When $X_i u=X_j v$, take the larger row first and put $g=vu^{-1}$.
For unequal rows replace $X_i$ by $X_j g$, transferring its slots by
the above equations and its subgroup by $S_i\mapsto gS_i g^{-1}$.
For equal rows adjoin $g$ to $S_i$. Subgroup closure after an
adjunction extends the previous element list by whole right cosets
of the old subgroup. Multiply each new representative, starting from
1, by all current generators on the right. Whenever the result is
outside the accumulated union, take its entire old-subgroup coset.
The final union lies in the generated group and is closed on the
right under its generators, giving equality. Each new stabilizer
generator $s$ propagates existing slots by $X_r s=X_r$. Each new slot
is likewise propagated by known generators.

Here are the further deductions. Scan along a specified path from the
two endpoints as in A1. No gap forces equality, one gap forces an
assignment with its inverse, and a longer gap gives no deduction.

1. For each rotation of the long four-$d$ word or its inverse starting
   with $d$, write the word as $d u_0 d u_1 d u_2 d u_3$.
   If $y=xd$, substitution at $xv$ for every $v\in V$ gives
   $y\delta(v)u_0 d u_1 d u_2 d u_3 v^{-1}=x$.
   Start $h=\delta(v)$ and successively decompose $h u_i=p_i v_i$
   for $i=0,1,2$, replacing $h$ by $\delta(v_i)$ each time. This gives
   the path
   $$
    y p_0 d p_1 d p_2 d=x (h u_3 v^{-1})^{-1}.
   $$
   There are 168 distinct resulting paths including the endpoint.
2. Conjugate $(dt)^3=1$ by $v$ with $\chi(v)=j$. Thus
   $(d z^{\epsilon(j)} t^j)^3=1$. Moving the $z$ factors to the right
   and putting $k=(-1)^{\epsilon(j)}j$ yields
   $$
    d t^k d t^{1/k} d t^k=z^{\epsilon(k)}.
   $$
   Indeed $1/k=k$ for $k=\pm1$, and $1/k=-k$ otherwise.
   All four $k$ occur. The initial $d$ can move to the end since
   it commutes with the right hand side. Scan the first form at
   known $d$ edges and the rotated form at $t^k$ edges.
3. Use $t^k t^j=t^{k+j}$, the inverse case already included.

Process conflicts before slot scans, both last-in first-out. At each
new slot propagate stabilizers first. For $d$ scan the four equations
of step 2 then the paths of step 1 in discovery order. For $t^k$ scan
step 2 then step 3 in increasing order of the second power. On exhausting
the stacks, use the next unoccupied slot in increasing row and slot
order to name a new target row. Every new name thus denotes a genuine
coset. All deductions preserve their interpretation by the equations
just proved.

The run creates 34 rows, leaving 33 live, with 1783 directed slot
writes and 1783 scans of new slots. Every surviving slot is occupied.
All words are therefore covered by the surviving rows, by induction
on letters. The sum of $[U:S_r]$ over those rows is $1539000$.
This proves
$$
 [P:H]\le1539000.
$$

## H3. A lower bound from the action

Now take the **disjoint union** of the 33 coset spaces $S_r\backslash U$.
Within a row identify $(r,u)$ and $(r,v)$ exactly when $vu^{-1}\in S_r$.
Let $U$ act by right multiplication, and define $d$ and the powers of
$t$ by the two slot formulas of H2 after resolving all replacement
pointers. The following checks on the final data do not require the
deductions of H2 to have found every forced equality.

* For every recorded generator $s$ of $S_r$ and each $p$, the targets
  for $p d$ and $s p d$ at $X_r$ agree in this union. For each $k$
  the targets for $t^k$ and $s t^k$ also agree. The formulas extend
  these equalities to any $u=pv$ in the first case, by appending
  $\delta(v)$, and to any $u$ in the second, by changing $k$ and
  appending $u$. Induction on products of $s$ proves well-definedness.
* Check $d^2$ at every $X_r p$ and the power addition rule for each
  ordered pair of nonzero powers at each $X_r$. The first extends by
  $\delta^2=1$, the second by scaling both powers by $\chi(u)^{-1}$.
  Thus the slots act by permutations. The two defining slot formulas
  also ensure the required conjugation rules for $V$ by $d$ and for
  $t$ by $U$.
* At every $X_r p$ test the 168 paths of step 1 and the four equations
  of step 2. This gives $33\cdot50\cdot168=277200$ long path checks.
  Step 1 included all possible right factors $v$. Reversing the
  calculation of step 2 gives the original mixed relation at
  $X_r p v$ for every $v$ as well. Thus both words hold everywhere.
  As a negative control, dropping the terminal $z$ at $k=2$ fails
  at 1400 of the tested positions.
* The 54 slots connect the initial row to all 33 rows. Transitivity
  within each row under $U$ therefore gives a transitive action.
  $H$ fixes the initial point, since $S_1=U$ and all its $d$ slots
  return there.

The subgroup $S_{27}$ has order two. Its nonidentity element at
zero-based index 455345 in the $U$ enumeration does not commute with
$a$. The kernel on $U$ lies in $S_{27}$ and is normal in $U$, hence
trivial. This supplies the entire lower bound on $U$.

To find the $H$-orbits, join rows by the 50 slots for $d$.
This suffices since $U$ is transitive on each row and the factors
$\delta(v)$ do not change a row. The connected components are as
follows, with individual row sizes in [the replay](results.txt).

| Rows | Degree |
|---|---:|
| 1 | 1 |
| 2,3,4,7 | 1408 |
| 5,10,9,16 | 35200 |
| 6,11 | 2200 |
| 8,13,14,15,21 | 123200 |
| 12,19,20,27 | 354816 |
| 17,18,23,24,22,25,26,29 | 739200 |
| 28,30,32 | 277200 |
| 31,34 | 5775 |

Row 2 has length 4. Its marked point is fixed by the faithful copy
of $S_2$ of order $504000/4$. The $H$-orbit length 1408 therefore
forces an image of $H$ of size at least $177408000$. The full action
has image order at least
$$
 1539000\cdot177408000=273030912000000.
$$
This matches the upper bound, so the action identifies $P$ faithfully
and $H$ is exactly the stabilizer.

## H4. Simplicity and transfer

A block containing the first point must be an $H$-invariant set of
size dividing 1539000. Among 1 plus the sums of the $2^8$ subsets
of the other orbit lengths only 1 and 1539000 divide this degree.
The action is primitive.

The involution $z$ normally generates $P$. On killing it, the inversion
of $t$ gives $t=1$, hence $d=1$ by $d^2=(dt)^3=1$. The long word
becomes $c^3=1$, and $c^2=z$ gives $c=1$. Now on $a,b$ one has
the additional words $a^2,(bab^3)^3$ from $z$ and the word
$(bab^3 c)^3$. A1 with these words allocates 153 labels and leaves
one. Thus the quotient is trivial.

Every nontrivial normal subgroup $N$ is transitive by primitivity
and faithfulness. Then $P=NH$, so the image of $z\in Z(H)$ is
central in $P/N$ and generates it. This quotient has order at most
two. But $z$ is a square, hence trivial in that quotient. This proves
simplicity, and the order proves noncommutativity.

The calculation is fixed. Signatures are below $5\cdot50^6$, and
coordinates use row multiplier $2^{19}$ exceeding 504000. All
integers stored as binary64 in the replay are exact. The subgroup
closures add at most 504000 elements per row. Each new generator
strictly increases subgroup size, each row replacement reduces the
number of live rows, and each slot receives an initial target at
most once. The propagation loops are bounded by these counts and
the fixed path lengths. The upper deductions, the final action and
the simplicity checks thus give fixed finite tests. The transition
lists and their uniform use in $I\Sigma_1$ follow by [L2–L4](Catalogue.md)
with the just-identified presentation. No prior order or simplicity
assumption on an independently named Harada–Norton group enters.
