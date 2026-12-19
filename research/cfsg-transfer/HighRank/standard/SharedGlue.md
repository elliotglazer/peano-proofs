# Identifying the group on the 315 involutions

## 1. Result and method

**Theorem JG.** In [Theorem J](SharedExchange.md),
$G$ is isomorphic to the group given by the literal
catalogue presentation of zero-based index six,
the Hall–Janko group $J_2$.

We use the two local groups of J and its order
$604800$. Our permutation set is the conjugacy class
$\mathcal X$ of $v$, of size $604800/1920=315$.
Permutations act on the left. An element $g$ acts by
$x\mapsto gxg^{-1}$ and products of permutations are
composed from right to left. In particular all
order and conjugacy tests below are in ordinary
finite groups.

The two ingredients in identification are these.

* The group $H=C_G(v)$ has a forced action on
  $\mathcal X$, with six orbits. Its abstract structure
  and the orbit stabilizers will be determined without
  search.
* We need to adjoin just one permutation $c$. Its action
  on a subgroup of $H$ of order $192$ and a further
  relation with an involution of $H$ leave $3072$
  candidate permutations on $\mathcal X$. Testing
  three element orders leaves precisely the $64$
  relabelings of one known solution.

The finite test uses the [two matrix images](../../B5/eights.json)
of the signed generators. All needed properties of
that image are tested directly. The comparison to
the word presentation uses the independent upper
bound in [SmallOrders](../transfer/SmallOrders.md).
We do not assume uniqueness from an order, a named
graph or a pair of involution centralizers.

## 2. Marked generators and the action on the common subgroup

Use the notation and coordinates from (2) of
[SharedExchange](SharedExchange.md). In particular
$$
  H=Q.A_5,\qquad P=\{(u,r,w)\},\qquad
  S=P\rtimes\langle\rho\rangle,\qquad
  M=C_G(V)\quad\text{with } |M|=192 .
$$
Here $t=(1,0,0)$, $v=(0,0,1)$, $z=(0,0,\omega)$,
$U$ is the first axis and $V=\langle v,z\rangle$
the third. Put $L=L_i=A_5$, $C=C_i=C_G(L)=A_4$,
so $N_i=C\times L$, $U\le C$, $V\le L$.
We have $N_G(U)=N_i$ by J. Choose the commuting
elements $c,d$ of order three supplied by
[SharedSylow §§6–7](SharedSylow.md), whose actions on
$P$ are
$$
 \begin{array}{ll}
 c:&(u,r,w)\mapsto(u,\omega r,\omega w),\\
 d:&(u,r,w)\mapsto(\omega u,\omega^2 r,w).
 \end{array}                                                     \tag{1}
$$
There is no residual kernel in making these choices
because $R=1$ and the kernel $T$ of SharedSylow (3)
lies in $R$. The complement chosen there is normalized
by $\rho$. In it the transformations (1) and
SharedExchange (2) give
$$
             \rho c\rho=c^{-1}d^{-1},\qquad \rho d=d\rho .      \tag{2}
$$
Both $c,d$ normalize $U$, so lie in $C\times L$.
Since $c$ centralizes $U$ and $d$ centralizes $V$,
the orders force $c\in L$, $d\in C$. Also
$$
 C=\langle t,d\rangle,\qquad M=P\langle d\rangle,\qquad
     cvc^{-1}=z,\quad czc^{-1}=vz .
$$
In particular $c$ acts on the whole of $M$ by (1)
and commutation with $d$.

## 3. Uniqueness of the marked group $H$

We give the comparison explicitly, since the possible
signs on the extraspecial group matter. Let $x_a=(a,0,0)$
for $a\in\mathbf F_4$. Use the five involutions
$$
                       z,\quad x_a\rho x_a^{-1}\quad(a\in\mathbf F_4).
                                                                  \tag{3}
$$
They lie in $Q$, with images the five nonzero
singular vectors in $Q/\langle v\rangle$. Each two
different ones have commutator $v$ by (6) of J.
Their images span the four-space with just one
relation, their total sum zero. The product in any
one fixed order therefore lies in $\langle v\rangle$.
The group $H$ acts as all even permutations on the
five lines of lifts modulo $v$. A transporter of
these lines changes the five representatives of (3)
by an even number of signs, where changing a sign
means multiplying by $v$. Indeed the image of the
fixed product must be the same, and the permutation
itself causes no change of sign by even parity.

Conjugation by $Q$ induces all sixteen even sign
changes, since the kernel is $Z(Q)=\langle v\rangle$
by nondegeneracy. Thus the subgroup of $H$ permuting
the actual five representatives of (3) maps onto
$A_5$ with kernel $\langle v\rangle$. It contains
$U$ and $d$, acting by translations and by
multiplication by $\omega$ on the four indices,
both fixing $z$. Its Sylow two-subgroup is the
elementary group $U\times\langle v\rangle$.
Transfer into that group followed by projection
onto $\langle v\rangle$ splits the central kernel.
The complement $K$ is unique, since $A_5$ has
no homomorphism onto a group of order two.
In particular $K$ contains $d$ and $U=[U,d]$.

Consequently $H=Q\rtimes K$, and the marked
configuration consisting of $P,\rho,d$ with their
coordinates is unique. To spell this out, $Q$ is
the actual subgroup (5) of J in the table (2)
there. Its isomorphism is fixed by those coordinates.
On the complement $K$ use its permutation on (3).
The resulting two maps respect the action on $Q$
because (3) generates it. They agree with the
markings on $U,d$ by the actions just described.
Finally $P$ is generated by $U$, $V$ and $\rho U\rho$.
This proves the required isomorphism on all of $H$,
with the specified action of $c$ on $M$.

We also need that **every** complement to $Q$ in
$H$ is conjugate to $K$. Work first modulo $v$.
As a module, $Q/\langle v\rangle$ is the even subspace
of the permutation space on five symbols over
$\mathbf F_2$, via (3). In fact the map sending the
five basis vectors to the five singular vectors has
kernel the all-ones line, complementary to that even
subspace. Relative to the given $K$, any other
complement modulo $v$ has the form $(b(g),g)$ where
$$
                      b(gh)=b(g)+g b(h).
$$
For a chosen symbol $i$ the coordinate $b(g)_i$
on its stabilizer $A_4$ is a homomorphism and
therefore zero. Put $w_{g i}=b(g)_{g i}$. This
is well-defined by that vanishing, and applying
the formula at $g h i$ gives $b(g)=w+g w$.
Add the constant vector to $w$ if needed to make
its sum zero. Thus conjugating by a member of $Q$
matches the two complements modulo $v$. In
$\langle v\rangle\times K$ the only complement
to $\langle v\rangle$ is $K$ itself. This proves
the claim.

## 4. The first three orbits

Join two distinct vertices of $\mathcal X$ when
they commute. The neighbors of $v$ are exactly
the ten noncentral involutions of $Q$. The group
$H$ is transitive on them, since it induces $A_5$
on the five singular vectors and the two lifts
of each are conjugate by $Q$. All vertices have
degree ten. On the ten neighbors just five pairs
commute, the pairs above a common vector.

Fix a neighbor $y$. Of the ten neighbors of $y$,
eight are outside $\{v\}\cup C_{\mathcal X}(v)$.
Here $C_{\mathcal X}(v)$ denotes all members of
$\mathcal X$ commuting with $v$, including $v$.
For each such $w$ we have
$$
                              (vw)^2=y                           \tag{4}
$$
by the extraspecial calculation at $y$. Indeed
$v,w$ are above distinct singular vectors there.
Thus there are exactly eighty vertices at distance
two, each specifying the intermediate vertex by (4).
They are transitive under $H$. At $y$ the stabilizer
of $v$ acts transitively on the other four singular
vectors by the $A_4$ action there. Representatives
fixing $v$ can always be chosen by the sign changes
of §3. These changes can also switch either lift of
a chosen other vector while preserving $v$.

Use $y=z$, $w=c\rho c^{-1}$ as a representative.
Indeed $w$ commutes with $z$ but not with $v$
by (1) and $\rho z\rho=vz$. The pair stabilizer
in $H$ is
$$
                      C_H(w)=c C_M(\rho)c^{-1}.                 \tag{5}
$$
For a member of $H$ fixing $w$ must fix $z$ by (4)
and hence belongs to $M$, which $c$ normalizes.
Thus the stabilizer is specified by the action (1)
on the common group, before any choice of permutation
on the whole class.

The graph is connected. Each connected component
contains at least $1+10+80=91$ vertices. If there
were more than one, conjugation would give a
nontrivial transitive permutation action of the
simple group $G$ on at most three symbols. Also
$$
                             G=\langle H,c\rangle .             \tag{6}
$$
Indeed the orbit of $v$ under this subgroup contains
all its neighbors by transitivity of $H$, and hence
by transport contains the neighbors of every one of
its members. Connectivity gives transitivity and
the subgroup already contains the stabilizer.

## 5. The three remaining orbits

Consider all the points $i$ of SmallFive for which
$v\in L_i$. They are transitive under $H$: transport
the component first and then match the involution
inside the target. The stabilizer of our initial
one is $H\cap N_i=C\times V$ of order $48$, so
there are forty points. At each of them mark the
involutions $w\in L_i$ not commuting with $v$.
All are in $\mathcal X$. The group $V$ is regular
on each of its orbits of such $w$, since two
different Sylow fours in $A_5$ are disjoint.
There are four $w$ with $|vw|=3$ and eight with
$|vw|=5$. For example, count in the ten order-six
normalizers of cyclic groups of order three and
the six order-ten normalizers of cyclic groups
of order five. Each contains respectively three
or five involutions and each pair with the given
product generates exactly its indicated dihedral
group. Thus on the marked pairs $(i,w)$ there
are three $H$-orbits of size $160$, one with
order three and two with order five.

For such a pair put $D=C_H(w)$. It contains $C_i$
and intersects $Q$ trivially. In fact $v\notin D$
and a noncentral involution of $Q$ in $D$ would
give a common neighbor, contrary to (4). Thus
$D$ embeds into the five-letter quotient of $H$,
where $C_i$ maps onto a point stabilizer. Hence
$D=C_i$ or $D$ is a complement to $Q$.

All marked points for a fixed $w$ are conjugate
under $D$. Each gives an $A_4$ in $D$, and all
subgroups of order twelve in $A_5$ are its conjugate
point stabilizers. Indeed each is intransitive,
and without a fixed point would lie in a stabilizer
of a pair of order six. Also $C_G(C_i)=L_i$ since
$C_G(C_i)\le N_i$ and $C_i$ has trivial center.
The $A_4$ therefore determines its point. It follows
that forgetting the mark yields three distinct
$H$-orbits, each of size $160$ or $32$.

If a complement occurred for **both** product
orders, conjugacy of complements from §3 would put
$v$ and members $w_3,w_5$ with the two respective
product orders in $C_G(D)$ for the same complement
$D$. But $C_G(D)\le C_G(C_i)=L_i$, and is proper
there since $D$ is larger than $C_i=C_G(L_i)$.
No proper subgroup of $A_5$ contains elements
of both orders three and five: an order divisible
by fifteen gives index at most four, contradicting
simplicity. Thus complements can occur for at most
one product order.

Only $315-91=224$ vertices remain after §4, disjoint
from the marked vertices by product orders. At
least two of our three orbits must have size $32$.
They must therefore be the two of product order
five, and the remaining one has size $160$.
The sum $160+32+32=224$ leaves no other vertices.

We have proved that the $H$-set is specified by
one fixed point, the action on the ten actual
involutions from (3) and their products with $v$,
and the four transitive sets with stabilizers (5),
$C_i$, $K$ and $K$ respectively. The comparison
of transitive sets uses only conjugacy of stabilizers.
The marking on the first eleven vertices is fixed.

## 6. An explicit comparison action

Here and in the next two sections the finite claims
can be checked with [shared_glue.py](shared_glue.py).
We specify the procedure, including the orbit tests
that let us transfer the marked $H$-set.

Take the two matrices of the row named J2 of
[eights.json](../../B5/eights.json). They have
size fourteen over $\mathbf F_5$. Denote their
generated group by $J_0$. With the multiplication
of [SmallImages](../balance/SmallImages.md), check
the inverses and the three relators of row six of
[words.json](../../Shared/catalogue_data/words.json).
Enumerate the class of the involution in the cyclic
group generated by $b^4a^2b^4$, and then any further
involution classes represented in its centralizer.
Centralizers are computed by taking one conjugation
transporter $s_i$ to each class member $i$ from the
starting representative and closing under the products
$s_{g i}^{-1}g s_i$ over both generators $g$. These
generate the full stabilizer by cancellation along
a word. Positive words suffice because inverses are
positive powers. The product of orbit and centralizer
sizes gives $604800$. The class sizes are $315,2520$.
Coverage is checked on the centralizer of the odd
orbit, which contains a Sylow two-group.

Distinguish the objects in this comparison copy by
subscript zero when needed. Use the centralizer of a
representative of the second class in this enumeration.
In it take the center $U_0$ and subgroup $L_0$ generated
by elements of order three. Take the first element $v_0$
of the short class in $L_0$, in lexicographic order on
the stored arrays of little-endian two-byte residues.
Take $H_0=C_{J_0}(v_0)$ and form $V_0=C_{L_0}(v_0)$,
$M_0=C_{H_0}(V_0)$, $C_0=C_{H_0}(L_0)$.
The orders in the sequence
$U_0,L_0,V_0,M_0,C_0,H_0$ are
$4,60,4,192,12,1920$.
Choose $c_0$ first of order three in $L_0$ cycling
$v_0$ to another member $z_0$ of $V_0$, and $t_0$
first nonidentity in $U_0$. Seek $d_0$ of order three
in $C_0$ moving $t_0$ within $U_0$, and $\rho_0$
of the short class in $H_0-M_0$ satisfying (2).
There are four choices of pair. Take the first.

Write the elements of $U_0$ in the order identity,
$t_0$, its conjugate under $d_0$, and their product,
as $x_0,x_1,x_\omega,x_{\omega^2}$. Similarly write
the elements of $V_0$ in the order identity,
$v_0,z_0,v_0z_0$, as $s_w$ indexed by $w$ in the
same field order. Form the list
$$
        (u,r,w)\longmapsto x_u\rho_0 x_{r^2}\rho_0 s_w .
$$
Check all $64$ images are distinct in $M_0$, all
$64^2$ products satisfy J (2), and the actions of
$\rho_0,c_0,d_0$ are the specified three actions.
Also check $C_0=\langle t_0,d_0\rangle$ and $M_0$
is generated by $d_0$ and this $P_0$. The subgroup
$Q_0^*$ corresponding to **all** of $Q$ in J (5)
is checked normal in $H_0$. On the five pairs (3)
its ambient $H_0$ induces sixty even permutations.
Thus §3 applies to this copy too, proving the
isomorphism of marked groups.

On the short class $\mathcal X_0$ check the $1920$
elements of $H_0$ act by distinct permutations.
The orbit lengths, in increasing order, are
$$
                         1,10,32,32,80,160 .
$$
Check that the first two are $\{v_0\}$ and the ten
lifts in §3, the length-eighty orbit has the point
and stabilizer of (5), the length-$160$ orbit has
a point with stabilizer $C_0$, and each length-$32$
orbit has a point whose stabilizer intersects
$Q_0^*$ trivially. These last stabilizers are thus
complements by their order. This verifies exactly
the $H$-set data of §§4–5. We may now transport
the unknown action of $G$ to $\mathcal X_0$ with
$H$ acting as $H_0$ and with the first eleven
vertices identified by the marked isomorphism.
In particular $v,z,vz$ are identified. We keep
the letters of $H$ without subscript for these
known permutations.

## 7. Exhausting the remaining permutation

The image $p$ of $c$ on this set has to satisfy
$$
\begin{gathered}
      p m=(c_0m c_0^{-1})p\quad(m\in M),\qquad
      p^3=1,\qquad \rho p\rho=p^{-1}d^{-1},\\
                  v\mapsto z\mapsto vz\mapsto v .              \tag{7}
\end{gathered}
$$
The first equation follows from (1) and $[c,d]=1$.
Test it on $t,dtd^{-1},v,z,\rho t\rho,
\rho dtd^{-1}\rho,d$, checked to generate $M$.
These tests use no unknown image on the right.
In fact $c_0$ normalizes $M$, and so any candidate
sends each $M$-orbit onto another of the same size.
The lengths are $1$ three times, $8$ three times,
$16$ six times and $64$ three times.

For every source orbit take one starting vertex.
Try all possible images of it in each equal-size
target. Propagate the first equation of (7) along
every generator edge. A conflict discards the
choice, and otherwise the propagation reaches the
whole source orbit and has image the whole target
orbit. Check bijectivity explicitly. This is the
complete list of possible maps between those orbits.

On the set of orbits a candidate fixes or cycles
three at a time. For a fixed orbit keep each map
cubing to the identity. For a cycle choose two
successive maps and use the inverse of their
composite for the third, checking that it occurs
on the list. Recurse on the least remaining orbit,
removing the one or three just covered. This gives
all permutations satisfying the first two equations.
Since $\rho$ normalizes $M$, both further conditions
of (7) can be tested separately on the union of
orbits of each length. The counts are as follows.

| Length | Before the last two tests | After |
| ---: | ---: | ---: |
| 1 | 3 | 1 |
| 8 | 4 | 2 |
| 16 | 9216 | 96 |
| 64 | 96 | 16 |

Combining the separate choices gives $3072$
distinct permutations satisfying (7). Check
each cube and the equation with $\rho$ once more
on the full set.

## 8. Order test and identification

In the lexicographically ordered array list of
$H_0$, successively take each member outside
the subgroup generated so far and close under
products. This gives three generators $h_1,h_2,h_3$.
For each candidate take the orders of $p h_j$
by cycle lengths. Discard a candidate if the
least common multiple fails to divide $604800$.
A partial least common multiple already failing
this test suffices. By J and Lagrange's theorem
no possible image of $c$ is discarded. The
successive numbers left are
$$
                           3072,\quad3072,\quad64 .
$$

For the comparison, use the orbit propagation
of §7 on $H_0$ in place of $M$, now requiring an
ordinary equivariant permutation, fixing the ten
neighbors pointwise. Keep every bijective matching
of orbits with every corresponding map, including
the possibility of exchanging the two length-$32$
orbits. For each resulting permutation $s$ form
$s c_0 s^{-1}$. Compare **sets of complete arrays**.
The $64$ distinct results are precisely the final
survivor set above.

Thus the unknown subgroup on the class is a
relabeling of $\langle H_0,c_0\rangle$ by (6).
This latter group acts transitively, checked by
orbit search. Its stabilizer of $v_0$ contains
the $1920$ distinct permutations already tested.
Consequently it has order at least
$315\cdot1920=604800$, so is the entire faithful
image of $J_0$. The action of $G$ on its own
class is faithful by simplicity and nontriviality.
This gives $G\cong J_0$. The three relator checks
and [Theorem S](../transfer/SmallOrders.md) identify
$J_0$ with the required presentation. For a word
certificate one may transport its two generators
through the isomorphism and use
[Fixed, F3](../transfer/Fixed.md). This proves JG.

## 9. Reproduction and bounds

Run the following from the workspace root, with
Python and NumPy. No group library is needed.

    python -B -X utf8 outputs/HighRank/standard/shared_glue.py

The run also tests four incorrect inputs. The
set before the order tests and the final set
with one survivor omitted must both fail the
array comparison. A repeated image must fail
inversion, and an eleven-cycle must fail the
order test. The short class is represented by
indices from $0$ to $314$. All residue dot products
are bounded by $14\cdot4^2=224$, well within
signed sixteen-bit arithmetic. The computations
can equally be done with lists and ordinary
integer arithmetic. The field operations imported
from [shared_sylow.py](shared_sylow.py) are in
$\mathbf F_2[\omega]/(\omega^2+\omega+1)$, with
field labels $0,1,2,3$ as above. Orbit searches
and positive closures need only their actual
finite universes as bounds. For example the
whole matrix space has size $5^{196}$, and maps
on the short class have at most $315^{315}$
possibilities. The code uses smaller stopping
checks that abort on overflow, never silently
truncate a list. Thus the fixed verification
uses elementary bounds.

SHA-256 of the checked sources and inputs follows.
The comparison is made on arrays after parsing,
with the file hashes used to identify versions.

    shared_glue.py
    0F3CDB7378D0D2B824B633E3C270C5A8D183907F1EE3EE9290A469A16F1B46E3
    shared_sylow.py
    AA1987D6BA46645964E9821E6EB618E64DAD411F7238B03029B734296BB8B2D8
    ../balance/small_images.py
    12E61ADCC25BAEC8AB9FC668CD6154D1F6C72C3357B26E12CEED09657169F4C1
    ../../B5/eights.json
    5D3A69D9B29B60A8B900AD3C90763C12C2DFE394E6E8B826E1A1178E5A1CE75A
    ../../Shared/catalogue_data/words.json
    49DEBA8CDF3EFDAAFBC7F5DA4C3053B41745C6AE8DBEAC0A8806197C4FB5D198
