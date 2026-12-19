# Independent review of VI.15–16

I read [the single-prime theorem](../../Abelian/15-defect.tex) and
[the characteristic-eleven recognition](../../Abelian/16-janko.tex)
on the [VI.14 input](../../Abelian/14-five.tex). I checked the
companion results at their uses and ran the calculations below.
The baseline is `a353e318d13a88a08780c78c7e65853d8389bec6`.
The [companion source list](../../Abelian/sources.tex) specifies
the editions. The [manifest](SHA256SUMS) records the files read
for the comparisons. This review concerns the two chapters with
the stated VI.14 conclusions. It does not repeat the whole proof
of the preceding centralizer reduction.

**Result.** I found no outstanding error in the modular construction
or in the identification with the signed row. I independently
recovered the six surviving orders of restrictions, the generator
matrices, the matrix group of size $175560$ and its full centralizer
of size $120$. A direct comparison on five Sylow fours also verifies
the identification of the order-sixty factor. The additional
checks on the signed transitions are described in [J1.md](J1.md).

## 1. Inputs and use of the companion parts

| Location | What was checked |
| --- | --- |
| [I.1.2 and I.1.4](../../OddOrder/01-arithmetic.tex) | Table masks, bounded choices, integer and coefficient operations on finite lists and the arithmetic witness encoding. The uniform single-prime statement takes actual matrices or the data of its sufficient criterion. |
| [I.2.1–2 and I.2.11](../../OddOrder/02-solvable.tex) | Orders, orbits, Sylow conjugation and complements. The kernels at the three complement uses are normal Hall subgroups, respectively a group of order $p$ in its normalizer, the eight in its normalizer, and the group of order seven in its normalizer. The Sylow conjugation to include $\tau$ is inside the last normalizer. |
| [I.3.1–6](../../OddOrder/03-characters.tex#L47) | Rank under extension, averaging when the group order is invertible, absolute simplicity after splitting the modular regular flag, and simultaneous weights on the eight. I.3.5 covers fields of positive characteristic dividing the group order. In that case it proves the full matrix action on a simple by independent vectors and scalar commutant, without using an invariant complement. |
| [I.3.11–16](../../OddOrder/03-characters.tex#L747) | Power basis and residue fields at the prime, ordinary character basis, regular decomposition and degree divisibility. Apply the common field construction to the multiple $NM$ of the group order for ordinary comparisons. The chosen $M$-th roots are then powers of the root of order $4NM$. |
| [I.3.24–27](../../OddOrder/03-characters.tex#L1359) | Elementary induction with integer coefficients, linear sources, minor descent and the common-order comparison. I checked the replacement by the affine augmentation at the prime separately below. |
| [III.8.10](../../RankTwo/08-four-recognition.tex#L646) | The input is the simple **factor** of order $60$ obtained inside the matrix centralizer. Its Sylow subgroup at two is a four because it lies in a group with elementary Sylow eights. The theorem gives an odd $q\ge5$ with $q(q^2-1)/2=60$, hence $q=5$. The optional direct calculation below reaches the same conclusion without this invocation. |
| [V.1.3–6](../../Double/01-transfer.tex#L77) | The fixed bound is on the entire marked centralizer. The affirmative test includes the order, table isomorphism and all three signed word lists. The hypothesis, markings and transport under relabelling satisfy the finite test requirements. |
| [V.11.2](../../Double/11-mcl-words.tex#L164) | Use just the row at zero-based index $5$. I checked the invariant in Section 2 of that chapter and reran its bounded coset calculation at that index. The literal words used in the matrix and upper-bound checks are the same. |

Parts II and IV are not additional recognition inputs to these two
chapters. Their earlier uses in Part VI are carried by [the reduction
and conventions](../../Abelian/01-reduction.tex) and [the ordinary
columns](../../Abelian/11-columns.tex). For the return to a coded
arithmetic input, [IV.22.4](../../FinalRank/22-catalogue.tex) uses
the normalized product table. The optional signed generator in this
directory also uses the right-coset idea of IV.22.2. No classification
on arbitrary proper sections is assumed. The [prior reading](../../Closure/PartVI/14-16.md)
and [earlier mathematical check](../../HighRank/balance/JankoReview-by-b8.md)
are useful for comparing versions. The deductions below use the
current chapter texts.

## 2. Ordinary models with unramified coefficients

Write $N=pm$ with $p$ odd and $p\nmid m$. For the sufficient
criterion, if $p$ divides the order of an element, the subgroup
of order $p$ that it generates with a suitable power is Sylow.
The element centralizes this subgroup, hence belongs to it by
self-centralization. The full automizer then gives one singular
class. An elementary subgroup containing a Sylow $p$-subgroup
is a product of primary groups. Every other primary group
centralizes that Sylow subgroup, forcing the elementary subgroup
to have order $p$. The other elementary subgroups have order
dividing $m$.

The induction proof in I.3.24–25 therefore has only one kind of
source that can require a $p$-th root, a nontrivial linear
character of $P_0$ of order $p$. On inducing this to its
normalizer, the values on $P_0$ sum the $p-1$ nonprincipal
characters, giving $p-1,-1$ at the identity and other elements.
It vanishes off $P_0$ by normality. A complement of order $p-1$
acts faithfully by all multipliers. Each affine transformation
with multiplier different from one fixes exactly one point.
Thus the augmentation of this permutation action realizes the
induced character over the rationals. The replacement preserves
the dimension of each final induced summand. Every remaining
linear inducing character has matrices over $K=\mathbf Q(\zeta_M)$
for $m\mid M$, $p\nmid M$.

The difference of the two resulting actual modules has the
desired irreducible character. Over the common splitting field
the negative summand embeds into the positive one by the ordinary
multiplicities. To descend that injection the intertwining linear
system keeps its rank and its solution basis under extension.
For negative summand dimension $v>0$ some $v$-row minor is
nonzero as a polynomial of degree at most $v$ in each variable.
Successive univariate interpolation gives a nonzero evaluation
on the grid from $0$ to $v$ in the ground field of characteristic
zero. At $v=0$ take the zero map. Averaging gives a complement
over $K$. This provides the actual matrices needed for the
lattices. The argument uses no claim that character values alone
give a realization over their field of values.

## 3. The power order and the coefficient pairing

For $A=\mathbf Z[\zeta_M]$, the power basis is obtained by monic
division. The cyclotomic polynomial modulo $p$ divides the
square-free $Z^M-1$. The resulting decomposition of $A/pA$
into fields gives an idempotent modulo $p$ supported on the chosen
factor $k$. Any lift of it is a unit in the localization $R$.
Multiplying a numerator mapping to zero by this lift makes it
divisible by $p$ in $A$. This proves the kernel assertion for the
localization, including arbitrary permitted denominators.

For nonzero $a\in A$ the determinant $D_a$ of multiplication
is a nonzero integer and belongs to $aA$ by the adjugate applied
to $1$. If $ba\in p^j A$ and $b$ has nonzero image, then
$bD_a\in p^jA$ while some coefficient of $b$ is a unit modulo
$p$. Hence $p^j\mid D_a$. This gives a bound on the valuation
and a finite membership test by enumerating $b\bmod p^jA$.
A successful test supplies an actual fraction for $a/p^j$.
Using the largest such $j$ makes that fraction a unit. A field
element uses the two tests on its numerator and denominator.
For a matrix model the orbit of the original basis contains that
basis. A full minor of minimum valuation among the $Nd$ vectors
gives coordinates of every vector in $R$ by Cramer's rule.
Their span is stable because each group matrix permutes the
list of orbit vectors. This also proves the asserted freeness
in the chosen basis.

The simultaneous ordinary map $KX\to\prod_i M_{d_i}(K)$ has
zero kernel by the regular decomposition after extension and
equal dimensions by the sum of squares. In its coordinates the
coefficient pairing is $\sum_i (d_i/N)\operatorname{tr}(x_i y_i)$
by the regular trace. The group basis pairs with its inverse
basis, so its image $L$ is selfdual. Matrix units give dual
factor $(N/d_i)M_{d_i}(R)$ for the product lattice $\Lambda$.
Since $d_i\mid N$ and $v_p(N)=1$, this is the whole factor at
$p\mid d_i$ and $p$ times the factor otherwise. The inclusion
$\Lambda^*\subseteq L$ therefore separates each full factor,
with a matrix-algebra reduction whose identity acts by zero
on every other reduction. The same argument on any subgroup
of order prime to $p$ has every factor full. Its order divides
$m$, so linear induction and the grid argument give the ordinary
models over $K$. Reduction gives the entire product over $k$
and $k'$. Lifting the distinct roots of the characteristic
polynomial with their multiplicities recovers the ordinary
characters on this subgroup. This checks the subgroup assertion
used to constrain the paths.

On deleting the full factors, the selfdual image retains
$p\Lambda\subseteq L\subseteq\Lambda$ and the denominator
$N$ in the pairing. The reduction of $pB$ is now nondegenerate
because the weights $d_i/m$ are units. For $x\in\Lambda$ to be
orthogonal modulo $p$ to $L$ is exactly $B(x,L)\subseteq R$.
Hence the algebra of half the remaining dimension is the image
$L/p\Lambda$ in the reduced matrix coordinates. Using $L/pL$
for this dimension would be unjustified. Field extension to
$k'$ preserves this dimension by rank.

## 4. The forest and the selfdual comparison

* The regular flag over $k'$ supplies all simple modules since a
  nonzero vector in any simple defines a surjection from the
  regular module. The first flag term with nonzero image gives a
  factor isomorphic to the given simple. The full matrix images
  from I.3.5 have distinct maximal kernels for distinct types.
  In any chosen coordinate each other kernel maps onto the
  whole matrix algebra. Taking products of preimages of the
  chosen identity isolates that coordinate. Thus a trace-one
  unit there and zero in every other coordinate are available.
* This proves independence of the simple trace functions in
  characteristic $p$. Restriction to the regular classes
  preserves it since the commuting unipotent part has trace
  equal to the dimension on each regular-part eigenspace.
  The opposite bound follows over characteristic zero from
  the ordinary class basis restricted to these classes.
  The $m$-th roots have distinct reductions, so every such
  restriction is the sum of the lifts of the modular factors
  with their multiplicities. Consequently the two bounds are
  equalities. The decomposition matrix has full column rank
  in characteristic zero, including after deletion of the
  isolated pairs. The lift counts are independent of the
  chosen stable bases and flags for the given residue map.
* Project a simultaneous trace-one unit from the modular group
  algebra to the remaining ordinary reductions. Its pairing
  with their identity gives
  $\sum_i d_i m_{ij}=0\bmod p$ after multiplying by $m$.
  Full rank rules out a zero column and this congruence rules
  out a singleton. In the upper block triangular space the
  linked diagonals contribute $\sum_j b_j^2$ and the arbitrary
  strict upper blocks contribute
  $\frac12\sum_i(d_i^2-\sum_j m_{ij}b_j^2)$.
  The selfdual half-dimension forces every column sum to be
  two and the entire space of allowed matrices to be attained.
  Both occurrences in a single row would require $p\mid2d_i$,
  impossible since $p$ is odd.
* The degree residues at adjacent vertices are opposite and
  nonzero, so the graph is bipartite. Full column rank excludes
  repeated edges and bounds the number of edges in a component
  by its vertex count minus one via the signed vertex sum.
  Connectivity gives the reverse bound. Every row has positive
  dimension and hence an incident edge. The total vertex excess
  counts exactly the singular conjugacy classes.
* Under inverse fusion each ordinary simple and each modular
  simple is selfdual. In characteristic zero an isomorphism
  descends by the intertwining equations and simplicity. In
  characteristic $p$ the independent modular traces distinguish
  dual labels. For a remaining row, its labels are pairwise
  distinct. Equality in the matrix inclusion permits arbitrary
  upper block triangular matrices on that row despite the
  shared diagonal blocks elsewhere. Thus every invariant
  subspace is a prefix of its chosen flag.
* Transporting and scaling the dual lattice gives $T'\subseteq T$
  with one unit coordinate. The operators $pE_{ij}$ lie in the
  projected algebra over $R$ and preserve $T'$. Applying them
  to a vector with that coordinate and rescaling by the unit
  shows $pT\subseteq T'$. Then $T'/pT$ is a prefix, while
  multiplication by $p$ identifies $T/T'$ with $pT/pT'$.
  Over $k'$ these exact sequences give a cyclic shift of the
  original label sequence. Annihilator duality gives the unique
  flag in reverse order. Distinct labels allow both descriptions
  only at length at most two. Thus the trees are paths and a
  single singular class gives a single path. The degree-one
  principal row is an endpoint.

The dimensions in these steps are bounded by the input regular
order and the field extension bound of I.3.5. The power basis
has length at most $M$, the valuation search uses at most
$p^{jM}$ coefficient vectors at level $j$ and the minor search
at most $(Nd)^d$ ordered selections. The determinant bound above
applies also to the entries used to scale the transported dual.
The image, orthogonality and flags are tests in finite linear
algebra or tests of basis entries in $R$. The proof needs no
quantification over a completed local field or enumeration of
all possible lattices.

## 5. The application at eleven

Here $N=175560$, $p=11$ and $m=15960$. By VI.14 eleven divides
$N$ just once, $c_{11}=11$ and $a_{11}=10$. Every element is
conjugate to its inverse, including at nineteen where the
automizer of order six contains inversion. This verifies the
sufficient criterion and the single path. Removing the degree
$209$ and three degree $77$ rows leaves eleven vertices.
The principal row and labels $1,2,6,7,8$ have degree $1$
modulo eleven. The labels $3,4,5,5,5$ have residue $-1$.
The edge next to the principal vertex is its trivial reduction.
The other edges are distinct nontrivial simples and therefore
faithful by simplicity. On the eight, a nonprincipal weight must
occur. The order-seven rotation is transitive on these weights
since its difference from the identity is invertible on the
eight and on its dual. Each such edge therefore has degree at
least seven.

For a separate check I decomposed every restriction on
$H=C_2\times A_5$ by rational row reduction. For the eight
coordinates of VI.14, the two projected local characters at
signs $\eta=\pm1$ have coordinate rows

$$
\tfrac12(d+\eta t_0,(1+\eta)t_0,z+\eta h,a+\eta w,b+\eta u).
$$

The second coordinate uses fusion of the two involutions.
The last two are the coefficients of $1,X$ on one five-class.
I solved for the multiplicities against the five columns of
the local table independently for each sign. The path recurrence
now takes differences of ten ordinary integer multiplicities.
I kept all three copies of label five distinct, giving $14400$
orders. Exactly $36$ passed, falling into the six printed orders
with multiplicity six each. For each I reconstructed the eight-coordinate
list of $v_6$ by an alternating sum and checked it
back against the modular edge multiplicities. The two vectors
are exactly those of VI.16. The degree is seven, the involution
trace is $-1$, and the lifted traces at the two five-classes
are $X,-1-X$ in some order. Their reductions are $3,7$, which
are distinct and exchanged by squaring the underlying element.
These are necessary tests. Nothing requires that each surviving
path be realizable.

## 6. Generator comparison over an arbitrary residue extension

In [VI.11](../../Abelian/11-columns.tex) the common odd factor
in $C_G(P)$ has size $g=1$ at five. Thus $N_G(P)$ has order
$168$, with complement of order $21$ acting by the seven-cycle
and the squaring automorphism. The normalizer of the seven has
order $42$ with centralizer seven, so its complement of order
six is cyclic. Conjugating it to include $\tau$ supplies an
inverting involution $y$ centralizing $\tau$. The action of
$\tau$ on the seven nonidentity members of $P$ has one fixed
point, since it conjugates the regular cycle to its square.
That member $s$ cannot equal $y$ because $N_P(\langle c\rangle)=1$.
In $C_3\times D_{10}$ two distinct involutions have product of
order five. The subgroup generated with $y$ has index dividing
$209$. It contains the whole seven-normalizer, so the index
is one modulo seven by comparing the two Sylow counts. The
other divisors $11,19,209$ have residues $4,5,6$. This proves
generation.

The seven distinct weights give lines, and the chosen fixed
line under $\tau$ gives the common scalar in the cyclic basis.
Its cube is one. The permutation part has two three-cycles,
hence determinant one. Since the group is perfect the seventh
power of the scalar is also one. The scalar is therefore one.
The three positive signs of $s$ form one cycle, which can be
moved to indices $1,2,4$ by changing $c$ to a generating power.
The relations with $c,\tau$ force the antidiagonal pattern
$(a,b,b,e,b,e,e)$.

I recomputed the convolution of the seven diagonal signs,
$(-5,-1,-1,3,-1,3,3)$. Using the involution trace and the
diagonal of $Y^2$ gives the two traces
$1+6b,-5+b^2+2e^2$ at $DY,(DY)^2$. Their sum is $-1$ and
they take the two values $3,7$. Thus $b=4$ or $1$ and
$e^2=9$ in either case. Substituting $a=-1-3b-3e$ gives

$$
e^2+(6+7b)e+b^2+6b=0.
$$

At $b=4$ this would give $e=6$ with square $3$, impossible.
At $b=1$ it gives $e=3$, then $a=9$. This argument works
in every extension of the residue field. The exhaustive
prime-field check only confirms the resulting coefficients.
There is no appeal to a descent theorem for a modular simple.

## 7. Concrete image and the signed comparison

The separate matrix code uses a tuple of seven packed columns
and ten bits per entry. Right multiplication combines those
columns with nonnegative coefficients at most ten. Each temporary
entry is at most $7\cdot10^2=700<1024$, so reducing the digits
modulo eleven recovers exactly the matrix product. For
$h=cDY$ it verifies $hb=\tau h$ and $b^3=1$.
The five signed words have lengths $2,14,70,68,3$.
All evaluate to the identity. Breadth-first closure under the
two right multipliers returns $175560$ matrices including
$c,\tau,Y$ at $88363,73475,95613$. The seven conjugates of $D$
and the identity form a closed group of exponent two and order
eight. Sylow conjugacy gives one involution class.

The entire centralizer has $120$ members by the exact sign
condition. The two specified indices give elements of orders
two and three. Their closure $J$ has order $60$, misses $D$,
and the centralizer is exactly $J\cup DJ$. The computed class
sizes are $1,12,12,15,20$. No nonempty proper choice from the
last four sizes gives a divisor of $60$ upon adding one.
This gives the hypothesis on $J$ in III.8.10. Independently,
I formed the five distinct centralizers of its fifteen
involutions, each a four, and computed the action on them by
conjugation. It gives all sixty even permutations. The same
calculation starting from the determinant-one matrices over
$\mathbf F_5$ modulo $\pm I$ gives the identical permutation
image. Both actions are faithful by their image sizes, verifying
the required isomorphism without recognition.

The literal relations include $a^2,b^3,(ab)^7$. Killing $a$
therefore kills $b$. A proper normal subgroup of the matrix
group is odd since any involution normally generates. Its
centralizer at an involution is normal in that involution's
centralizer and odd, hence trivial. For completeness if $t$
acts without nonidentity fixed points on a finite group $O$,
then $x\mapsto x^{-1}x^t$ is injective by the fixed-point test
on a quotient of two inputs. It is surjective and all its
values are inverted by $t$. Two distinct commuting involutions
therefore both invert $O$, forcing their nonidentity product
to fix $O$ pointwise. Thus $O=1$. This checks occurrence
independently of an input simple group.

For V.11.2, the cyclic subgroup generated by $ab$ has order
dividing seven. The initial loop is this literal word. The
successive blocks of three right cosets respect $b^3=1$.
The $a$-edges and their reverses respect $a^2=1$.
Merging a pair transfers the same equality through one $b$
step and through every installed edge. A cyclic shift of a
relator or its inverse is still trivial, so a completed scan
equates endpoints and a one-gap scan gives a valid edge.
The final checks at $25080$ live labels include compatibility
of the block successor through all parent identifications.
Induction over words now bounds the index in the actual word
group, even if the construction assigned equal cosets distinct
labels. Multiplication by seven and the surjection onto the
matrix image prove equality of orders. The signed generator
in [J1.md](J1.md) gives another verification of this bound,
by proofs of the individual transitions.

The order bound in V.1.5 comes from V.1.3 at the actual
involution centralizer of order $120$. It bounds the table
size by $(120^2)!$. The hypothesis at five and its marks are
finite tests. The ordinary result on the bounded list gives
the required fixed instances as in V.1.4. For V.1.6 every
signed transition is an equality in the group of words modulo
the prescribed moves. Its derivation exists by that definition.
Searching by increasing depth is only an ordinary terminating
generator at the fixed table. One may instead use the explicit
finite proof sequence in this directory. The final arithmetic
proof uses the fixed instances and the finite checking test.
The transport to an arbitrary input sends generator images by
the inverse isomorphism, and reindexes word and derivation
lists by the forward map. These operations preserve all signed
products and the empty identity word under the original
[specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L573).

## Replay and limits

Run in this directory. The observed versions were CPython 3.12.16
and Node 24.24.0.

~~~text
python -B -X utf8 replay.py
python -B -X utf8 review_janko.py
node ../../HighRank/transfer/cosets.mjs ../../Shared/catalogue_data/words.json 5
~~~

The first compares [the VI.14 and VI.16 integer search](../../HighRank/balance/janko_one.py)
and [the original matrix check](../../Abelian/seven.py) with
their complete saved outputs. It also runs the independent
transition generator. The [second](review_janko.py) uses only
the printed vectors, coefficient equations and exact
[word file](../../Shared/catalogue_data/words.json), pinned in
[Checks.md](Checks.md). It imports no other group calculation.
Its [observed output](review_janko.txt) includes the six paths
and four rejection tests for a perturbed character, the wrong
second generator, a wrong relator and a too-small closure cap.

The [coset program](../../HighRank/transfer/cosets.mjs)
returned exactly these lines at the indicated index, matching
the corresponding entry of [the prior log](../../HighRank/transfer/cosets.txt).

~~~text
negative checks 6
index name exponent loops shifts allocated adjoins writes live
5 J1 3 1 50 25866 8620 25546 25080
~~~

Its array cap at this index is $30000$. The weighted word
derivations of [the alternative construction](j1_moves.py)
use a different initial $b$-block edge, and need $25869$
allocated labels for the same $25080$ live roots. That check
verified all compressed derivations and two literal expansions.
It did not traverse every primitive move of the full lists.
