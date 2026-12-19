# The commuting graph from the eleven-letter involution centralizer

## 1. Result and input

Let $G$ be finite nonabelian simple with $C_G(t)=2.A_{11}$.
Use [D11](DoubleEleven.md), [L5](LyFive.md),
[LyClasses](LyClasses.md), [McLShort](../balance/McLShort.md)
and [C11](../transfer/FortyTwo.md). Thus
$$
       |G|=51765179004000000,\qquad
       M=C_G(a)/\langle a\rangle,\qquad |M|=898128000
$$
for a single three-cycle $a$ of the eleven-letter
centralizer, using its odd lift. We use the identification
of $M$ with the explicit $275$-letter image of McLShort,
as well as its representation of degree $22$.

A **point** is a cyclic subgroup of order three generated
by an element of class $3A$ in LyClasses. Write $\Omega$
for the set of points, with distinct points adjacent when
they commute. Write $\Lambda(A)$ for the set of neighbors
of $A$ and
$$
            C_A=C_G(A),\qquad N_A=N_G(A),\qquad
            M_A=C_A/A,\qquad \widehat M_A=N_A/A .
$$
For two or more subscripts take the intersection of
the indicated groups. Individual points are denoted by
capital letters and their generators by the corresponding
lower case letters. For example $a$ generates $A$.

**Theorem LG.** The commuting graph is connected of
diameter two. It has $9606125$ vertices and the following
five orbits of $N_A$ on points $X$.
$$
\begin{array}{c|r|r|r|l}
 j &\text{size}& |N_{A,X}| &|\Lambda(A)\cap\Lambda(X)|&
                             \langle A,X\rangle\\ \hline
 0&1&5388768000&15400&C_3\\
 1&15400&349920&90&C_3^2\\
 2&534600&10080&35&2.A_4\\
 3&1871100&2880&20&2.A_5\\
 4&7185024&750&25&5^{1+2}:3
\end{array}                                                   \tag{1}
$$
The last column specifies actual subgroups. The proof
below also identifies the action of each $N_{A,X}$
on $\Lambda(A)$.

Two subsequent notes establish [transport](LyTransport.md)
and [the triangle calculation](LyTriangles.md). Together
they give a direct uniqueness theorem. The argument does
not identify the ambient group by recognizing a name in
a list of possible subdegrees.

## 2. The smaller normalizer

We have
$$
                      \widehat M_A=\operatorname{Aut}(M_A).
                                                                  \tag{2}
$$
Indeed the action on $M_A$ is faithful by simplicity and
the outer action in D11. To see there is no larger
automorphism group take in $M_A$ the involution centralizer
$H_0=2.A_8$. Every automorphism can be adjusted to fix
the involution by its one class. Its restriction to $H_0$
acts by letter permutations downstairs. There is no
further action inducing the identity on the eight
letters, by perfectness of the cover. All letter
permutations occur by $H_0$ and the inverter in D11.

An automorphism fixing $H_0$ pointwise leaves invariant
the ordinary irreducible character of degree $22$
distinguished in [McLShort §3](../balance/McLShort.md)
by its degree and involution value. Represent it by
an intertwiner on that faithful representation over
a splitting field of characteristic zero. The restriction
to $H_0$ has exactly two irreducible summands, of
dimensions fourteen and eight, by
[McL §7](../balance/McL.md). Thus the intertwiner is
a scalar on each summand. Their ratio is $1$ or $-1$,
since the invariant bilinear form is unique up to scalar
and nondegenerate on each summand, the two eigenspaces
of the central involution. Hence this automorphism is
inner by that involution or the identity. This proves (2).

We also record
$$
       \text{every automorphism of }N_A\text{ is inner},
                     \qquad Z(N_A)=1.                          \tag{3}
$$
The line $A$ is $O_3(N_A)$ and $C_A=N_A'$ by D11.
An automorphism of $N_A$ acts on $M_A$, so by (2) can
be adjusted to induce the identity on $M_A$. It then
induces the identity on $\widehat M_A$ by the faithful
action there. On $C_A$ the displacement is in $A$,
thus a homomorphism from a perfect group to the central
line. This is trivial. A fixed inverter of $A$ changes
by a member of $A$ and can be restored by conjugation
in $A$, proving (3). The center must centralize $M_A$
and fix an inverter, so is trivial.

## 3. The neighbors

In $C_A/A$ the elements of order three are precisely
the two types of [D8](DoubleEight.md). Representatives
can be chosen as a single or double triple in $H_0$.
Over a line of the first type the preimage is an
elementary plane. Besides $A$, precisely one of its
lines is a point, by the single and double fusion
calculation of D11. Over a line of the second type
there is no further point, since the possible
projections on eleven letters use two or three
triples. It follows that $\Lambda(A)$ identifies
equivariantly with the cyclic subgroups of the
single type in $M_A$. Their number is
$$
                       898128000/(2\cdot29160)=15400 .
$$
The factor two follows from inversion on the letters.
In particular an adjacent pair $A,B$ has representatives
on disjoint triples in an eleven-letter centralizer.
We use $a=(123)$ and $b=(456)$.

The group $D=N_{A,B}$ is the preimage in $N_A$ of
the corresponding line stabilizer in $\widehat M_A$.
Write $P=AB$ and take $Q$ of D11. By D11 §§4–5,
$$
      P=Z(Q)=Q',\quad Q=O(C_{A,B}),\quad
      C_{A,B}=Q\rtimes L,\qquad L=2.A_5
                                                                  \tag{4}
$$
on the spare five letters. Here $Q$ has order $3^6$
and exponent three. We have
$$
                  D=Q C_D(t),\qquad |D|=349920 .              \tag{5}
$$
Indeed $C_D(t)$ already realizes both independent
inversions by correcting parity off the six letters.
The action on $T=Q/P$ has two independent alternating
commutator forms, one for each coordinate of $P$.
Every nonzero combination is nondegenerate by
[D11 (7)](DoubleEleven.md) and the argument of
[LyPowers §3](LyPowers.md). In particular $[v,T]=P$
for every nonzero $v\in T$. The involution $t$ acts
by inversion on $T$.

No point of $Q$ other than $A,B$ occurs. In the
center this is immediate. If $x\in Q-P$ generated
another, $x$ and $xa$ would be conjugate by the
surjective pairing. Yet the preimage over their
common image modulo $A$ contains at most one
point other than $A$, a contradiction.
For an element of order three outside $Q$ in
$C_{A,B}$, its image in $L$ is one of twenty
single triples on the spare letters. In each coset
there are nine $3A$-elements, all conjugate under
$Q$ to that triple, by
[D11 §6](DoubleEleven.md) and [LyPowers §3](LyPowers.md).
Thus $|\Lambda(A)\cap\Lambda(B)|=90$ and $D$ is
transitive on it. Every triangle therefore has a
model on three disjoint triples of an eleven-letter
centralizer. The ten lines of the spare $A_5$ form
one orbit of $L$ on those ninety vertices.

There is a useful additional consequence. The graph
on $\Lambda(A)$ is exactly commutation of the
corresponding lines of $M_A$. Indeed if the two
lines commute in the quotient, a lift from one
conjugates the other lifted point to a point in the
same fiber. The point there is unique and the induced
action of a three on a three is trivial. The reverse
implication is immediate.

## 4. Two overlaps on letters

For an involution $t$ of $C_A$, the points commuting
with $t$ are exactly the triples on eleven letters.
The number of these involutions is $22275$, since
each involution of $M_A$ has a unique involution lift
in the central fiber and $|H_0|=40320$.

Take among the points of $C_G(t)$ those $X$ whose
support meets the support of $A$ in two letters,
or in one letter. The generated group projects to
$A_4$ or $A_5$ respectively on the union. Indeed
two triples with this intersection generate the
alternating group on their support, by conjugating
one triple by the other. In the first case this
already gives all four support triples. In the
second, from $(123),(145)$ obtain $(245),(345)$,
hence $A_4$ on the last four letters, and then all
of $A_5$. In either case the presence of double
transpositions forces the full double cover, with
$t$ its unique involution by the number of letters.
Thus the same $X$ cannot occur for another $t$.

All choices are transitive by $N_A$, first moving
the involution then using the letter action
$$
   C_{N_A}(t)/\langle t\rangle
          = (S_3\times S_8)\cap A_{11}.                        \tag{6}
$$
The counts are $22275\cdot3\cdot8$ and
$22275\cdot3\cdot\binom82$. Any common neighbor of
$A$ and $X$ centralizes $t$, and its supporting
triple must avoid their union. This gives respectively
$\binom73=35$ and $\binom63=20$ common neighbors.

The image of $N_{A,X}$ on $\Lambda(A)$ is precisely
the preimage in $C_{\widehat M_A}(t)$ of the stabilizer
in $S_8$ of one letter or of an unordered pair,
respectively. Here and below $t$ in $\widehat M_A$
also denotes the image of the involution chosen
above it. To check the assertion, $X$ determines
$t$ and its one or two outside letters. Conversely
any permutation preserving those outside letters
can be combined with a permutation on the triple of
$A$ of prescribed parity preserving the overlap,
and the two lifts differ by $t$. The kernel $A$
does not stabilize $X$. This gives exactly the
orders in (1).

## 5. The two perpendicular planes at five

Use a single five-line $F=\langle f\rangle$ centralizing
$A$. Such lines are conjugate by $C_A$ and there are
$898128000/3000=299376$ of them. Indeed, in $M_A$
they are precisely the centers of the Sylow five-groups
by L5 §9. In that group the four automorphisms of
the line occur on the letters and the centralizer
has order $750$. Lifts of order five are unique over
the central line at three.

Choose representatives $a,b$ on the two disjoint
triples spare at the five-cycle in the letters at
$t$. Write
$$
    C_G(f)=P_f\rtimes L_6,\quad L_6=2.A_6,\qquad
             W=P_f/F,\quad Z(P_f)=P_f'=F
$$
as in L5. This time $B=\langle b\rangle$ is also
a point. The plane $W_A=C_W(A)$ is a nondegenerate
two-space for the commutator form. In fact $A$ acts
fixed-point-freely on its moved complement and the
two are perpendicular. The plane $W_B=C_W(B)$
equals that moved complement. To see this, $B$
centralizes $W_B$ and acts on the $A$-eigenspace
decomposition. Its own fixed plane meets $W_A$
trivially by L5 §3, so it is the moved complement
by projection onto $W_A$.

Put $U_A=C_{P_f}(A)$ and $U_B=C_{P_f}(B)$. These
are the full preimages of the two planes by odd
coprime lifting, are extraspecial of order $125$
and commute with each other. Also
$$
          [P_f,A]=U_B,\qquad [P_f,B]=U_A .                    \tag{7}
$$
For example the image of the first commutator
covers $W_B$ and generates $F$ by nondegeneracy.

Take $X=A^u$ for $u\in U_B-F$. There are $24$ such
points, since the stabilizer of $A$ in $U_B$ is $F$.
For any of these choices
$$
              \langle A,X\rangle=U_B\rtimes A ,
              \qquad Z(\langle A,X\rangle)=F .                 \tag{8}
$$
Indeed this generated group contains a nonzero
displacement on $W_B$. Its $A$-images span that
plane since the order-three action is irreducible
over $\mathbf F_5$. The commutators again give $F$.
The assertion about the center follows at once.
Thus no two five-lines account for the same $X$.
The description in (7)–(8) depends only on $A,F$.

The centralizer of $\langle A,X\rangle$ is exactly
$U_A\rtimes B$. Indeed a centralizing element must
centralize $F$, and
$$
               C_G(f,a)=U_A\rtimes\langle a,b,t\rangle .
$$
This uses $C_{2.A_6}(a)=\langle a,b,t\rangle$ of
order eighteen. On $W_B$ the kernel of the last
factor is precisely $B$ since $a$ has order three
there and $t$ inverts. All the common neighbors
are therefore the $U_A$-conjugates of $B$, of which
there are $25$ since $C_{U_A}(B)=F$.

To check transitivity on the $24$ choices, act on
$W_B$ by $N_{C_A}(F)$. The action centralizes that
of $a$, so is in the cyclic group $\mathbf F_{25}^\times$.
It contains $a$ and has all four determinants by
the action on the commutator $F$. In detail every
powering on $F$ in the letters is allowed after parity
correction on the triple of $b$. A scalar on the
two-space acts by its norm, the sixth power.
Full norm image thus requires the full $2$-part
eight, and the three from $a$ gives all $24$.
This proves transitivity and establishes the last
orbit of (1), with $299376\cdot24=7185024$ points.

Here is also the exact local choice of the stabilizer
needed for the triangle calculation. In the eight-letter
quotient at $A$ choose an inverter of $f$ with odd
permutation sign and with involutory lift in
$C_{\widehat M_A}(t)$. Such an element is represented
upstairs by an involution $d$ on the eleven letters
inverting $a,b,f$, using one flip on each triple
and two on the five letters. Conversely any of these
inverters in $C_{\widehat M_A}(t)$ has this form after
lifting through $A$. Its action on $W_B$ has determinant
$-1$ and hence a fixed line. Choose $uF$ nonzero on
that line. Then $X=A^u$ is fixed by $d$ as a subgroup,
since $F$ centralizes $A$. We have
$$
                        N_{A,X}=U_A\langle b,d\rangle .       \tag{9}
$$
Inclusion follows from (7)–(8) and the choice.
The right side has order $750$, the full stabilizer
by the orbit size. In particular its projection into
$\widehat M_A$ is injective. In $M_A$ the image of
$U_A$ is precisely the Sylow group of the five-centralizer
of (2) in L5. Thus (9) can be recognized in the
small permutation calculation without constructing
the triple cover of $M_A$.

## 6. Exhaustion

The class of a point has size
$|G|/(6|M_A|)=9606125$ by C11. Adding the five
sizes in (1) gives exactly this number. The generated
group and center tests prove pairwise disjointness.
This proves Theorem LG. In particular no point at
distance three needs to be analyzed.

For comparison, the use of the three-centralizer and
its line normalizer is related to the three-local
geometry in [the construction using Ly-amalgams,
§7](https://users.math.msu.edu/users/meierfra/Preprints/Ly/ly.pdf#page=35).
Here the ambient order is already available from
the first forty-two columns. The proof obtains
the orbits, common neighborhoods and the five-line
case directly by counting. It will use neither the
existence nor the universal completion theorem for
that amalgam.
