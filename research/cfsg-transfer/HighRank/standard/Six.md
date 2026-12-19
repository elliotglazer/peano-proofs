# A six-letter component centralized by a four-group

## 1. Statement

**Theorem S6.** Let $G$ be finite nonabelian simple
and $L$ perfect with central quotient $A_6$. Let
$C=C_G(L)$ be tightly embedded, $N_G(L)=N_G(C)$,
$r_2(C)\ge2$, and assume no conjugate of $L$ commutes
with $L$. Then
$$
              G=A_{10},\qquad L=A_6,\qquad C=A_4
$$
on complementary sets of letters. The same conclusion
with degrees eleven and seven holds for central
quotient $A_7$ by [Seven](Seven.md) and
[QuaternionFour](QuaternionFour.md).

The proof needs no classification assumption on smaller
sections. We use the notation of [Seven](Seven.md) for
points, attachments, components and their normalizers.
[QuaternionFour](QuaternionFour.md) rules out an even
central kernel because a Sylow two-group of $A_6$ is
dihedral of order eight. Thus we can use unique
involution lifts in $L$ as in Seven. The outer order
bound for [Four](Four.md) holds by §2 below, so its
Theorem F gives two different points $i,j$ and a four
$U\le C_i\cap N_j$. Its faithful action on
$S=L_j/Z(L_j)$ satisfies
$$
                    \langle C_S(u):u\in U^\#\rangle<S.        \tag{1}
$$
Indeed these centralizers lift to fixed groups by
odd parity. A subgroup of $L_j$ projecting onto $S$
is the whole group by perfectness.

## 2. Which automorphisms can occur

Identify $A_6$ with $\operatorname{PSL}_2(9)$ by
[III.15](../../RankTwo/15-indices.tex#L65).
By [III.8](../../RankTwo/08-four-recognition.tex#L148)
the automorphism group is the projective semilinear
group. In particular the outer group has order four
and the subgroup of automorphisms induced by ordinary
letter permutations has index two. Indeed projective
linear transformations and the coordinate field map
give all the stated automorphisms, and the action of
$S_6$ by conjugation on $A_6$ is faithful.

We first distinguish the involutory automorphisms.
A projective linear involution outside $S$ has
centralizer of order ten in $S$. For completeness a
trace-zero representative has nonsquare determinant
and $-1$ is square, so its two eigenlines are conjugate
over the quadratic extension. The projective centralizer
has order $2(9+1)$ by the two eigenline actions and
the norm torus. Both determinant square classes occur
on that torus. An odd letter involution, either a
single transposition or three disjoint transpositions,
has centralizer of order $24$ in $A_6$. Hence these
odd letter involutions have nontrivial field projection.

All involutions with nontrivial field projection are
conjugate in the projective semilinear group. Write
$\bar x=x^3$ on $\mathbf F_9$. For a matrix $R$ with
$R\bar R=\lambda I$, conjugating the product to
$\bar R R$ gives $\bar\lambda=\lambda$. Rescale by
a scalar of norm $\lambda^{-1}$ to obtain a semilinear
involution on the vector space. Its two eigenspaces
over $\mathbf F_3$ are interchanged by multiplication
by a nonzero $z$ with $\bar z=-z$, so a basis of its
fixed two-space over $\mathbf F_3$ is a vector-space
basis over $\mathbf F_9$. In this basis the map is
the coordinate field map. Since the letter subgroup
has index two, all these involutions are therefore
in the letter subgroup.

If $U$ is outside the letter subgroup, it contains
a projective linear outer involution. It also contains
an inner involution. Indeed the other two nonidentity
elements cannot both have nontrivial field projection,
since then they would be in the letter subgroup, as
would their product. The two centralizers have orders
ten and eight, so the subgroup in (1) has order divisible
by forty. No proper subgroup of $A_6$ has that property.
The only possible proper indices are three and nine.
Index three contradicts simplicity and at index nine
a subgroup of order forty would have a normal Sylow
five-group. Its normalizer in $A_6$ has order ten.

Suppose now $U$ lies in the letter subgroup but contains
odd involutions. There are two such involutions. Each
has centralizer in $A_6$ a maximal subgroup of order
$24$, since the index is fifteen and proper indices
three and five are impossible by simplicity. The two
centralizers are different. For a transposition the
centralizer preserves its pair and is the symmetric
group on the spare four letters with parity correction
on that pair. Its centralizer in $S_6$ consists of
the original transposition and the identity. For a
triple transposition the even flips distinguish the
three pairs, so a permutation centralizing the entire
centralizer must preserve every pair separately.
Permuting the pairs transitively leaves only the full
flip and the identity. Thus again (1) is impossible.

It follows that $U$ is inner. On six letters an inner
four is either regular on four letters or the even
flips on three disjoint pairs. This follows by looking
at the orbits of sizes two and four. The two types
are interchanged by a suitable automorphism. Indeed
any automorphism preserving the type of a regular
four carries its normalizer, a four-letter symmetric
group corrected on the spare pair, to another such
group. All its order-three elements are single triples.
Thus the automorphism preserves single triples and
comes from permutations by
[Alternating §1](Alternating.md). There exist
automorphisms not so induced by the index calculation.
After choosing labels independently at the point,
we may assume $U$ acts as a regular four $V_B$ on
a four-set $B$.

Then the centralizers of its three involutions generate
$$
                 N_S(V_B)=(S_B\times S_{B^c})\cap A_6
                             \cong S_4 .                       \tag{2}
$$
Indeed each is a Sylow eight containing $V_B$ and
induces the transposition fixing its own nonzero
member and interchanging the other two. This also
shows that $[U,N_S(V_B)]=V_B$ in this action.

## 3. The actual fours and the common quotient

Let $D,M$ be the projections of $C_i\cap L_j,N_i\cap L_j$
on $S$. As in [Seven §2](Seven.md), $D\lhd M<S$.
The argument for properness uses only Four §5 and
perfectness. By the fixed lifts in (1) we have
$N_S(V_B)\le M$ and $V_B\le D$. Indeed for an
individual $u\in U^\#$ the fixed lifts belong to
$N_i$ and their commutators with $U$ belong to
$C_i\cap L_j$. The three fixed groups each normalize
$U$ on the letters by (2), and their commutators
supply the whole four. Maximality now gives
$M=N_S(V_B)$. In particular every other four in
$C_i\cap N_j$ must act as the same four on $S$,
since by (2) its normalizer must be this same $S_4$,
whose only normal four is $V_B$.

The lifted $V_B$ in $L_j$ belongs to $C_i$. Hence
$C_j\le N_i$ and interchanging the points gives
$C_i\le N_j$. Each involution of $C_i$ belongs to
a four. All these fours project to $V_B$ and must
coincide with its lift, since the kernel $T=C_i\cap C_j$
is odd and centralizes the lift. Thus they give the
single characteristic four $V_i=V_B$. Similarly obtain
$V_j=V_A$ on the other side. We have $N_i=N_G(V_i)$,
and similarly for $j$.

The image of $C_i/T$ on $S$ preserves the regular four
$V_B$, so is induced by letter permutations by §2.
In $S_B\times S_{B^c}$ it contains $V_B$ and has no
further involutions by odd-order lifting. A point
stabilizer in $S_B$ splits the map onto $S_B/V_B$,
so the quotient by $V_B$ has odd order, as in Seven §3.
This restricts the image to $A_B$, since $|B^c|=2$.
On the other hand $N_i$ acts as $S_3$ on $V_i^\#$
by (2). Since $N_i/L_i C_i$ has order dividing four,
the image of $C_i$ must contain a rotation, hence is
all of $A_B$ on the letters of $L_j$. Moreover
$C_i\cap L_j$ already has this image by taking
commutators with the group over (2). We use the
following consequence frequently.
$$
 \begin{gathered}
 n\in N_i,\quad n\text{ inducing a transposition on }V_i^\#
          \quad\Longrightarrow\quad
          n\text{ acts by an outer automorphism on }L_i/Z(L_i).
 \end{gathered}                                                \tag{3}
$$
Indeed the inner preimage $L_i C_i$ induces at most
rotations. No assumption that all of $N_i$ acts by
letter permutations is needed in (3).

Join points by $V_j\le L_i$ as in Seven §3.
The argument applies on every such edge by taking
the initial four $V_j$. Adjacency is symmetric. At
each point the neighboring fours project to **one**
of the two classes of fours on its six letters.
For every regular four once one has been chosen,
the $L_i$-conjugates give all the regular fours.
Every double belongs to exactly one regular four.
A neighboring four of the other type would share
a nonidentity element with a regular one, contrary
to uniqueness of attachment. Thus we may choose
letters separately at each point so all neighboring
fours are regular. There are fifteen neighbors,
permuted transitively by $L_i$.

The proof of Seven §3 now gives the same odd subgroup
$T=C_i\cap C_j$ throughout the connected component
$\Sigma$. It contains $Z(L_i)$ and $Z(L_j)$ by the
trivial center of the letter images of the two
centralizers. The group $H$ generated by the components
of $\Sigma$ centralizes $T$ and is normalized by $N_i$.
Pass to $HT/T$ as there. Write $L_i,V_i$ for the
images and $K_i=C_i/T=A_B\le L_j$, likewise
$K_j=A_A\le L_i$. These equalities inside the
quotient use the already proved assertions on
$C_i\cap L_j$ and $C_j\cap L_i$. Lifts of normalizers
of the fours normalize the original fours by uniqueness
of the involution lifts over $T$. Thus (3) still
holds there. In particular any element in this
quotient normalizing $V_i$ normalizes its component
and $K_i$.

## 4. A rectangle of mixed doubles

For the initial edge put $D_0=\{1,2\}$ and write
$$
               L_i=A_{A\cup D_0},\qquad L_j=A_{B\cup D_0},
                  \qquad |A|=|B|=4 .
$$
The common symbols $1,2$ initially record just the
two unused letters on either side. If $U\subset A$
and $W\subset B$ are pairs, put
$$
 X_U=(U)(1\,2)\in L_i,\qquad
 Y_W=(W)(1\,2)\in L_j ,
$$
where $(U)$ exchanges the pair. The element $X_U$
normalizes $V_j$ and acts on its three involutions
by a transposition. It induces a letter permutation
on $L_j$ since it centralizes $K_i=A_B$ and so
fixes its regular four. By (3) this is an odd
permutation, necessarily $(1\,2)$ there. The
symmetric statement holds for $Y_W$. Thus $X_U,Y_W$
commute.

Let $L_U$ be the component at the attachment of
$X_{A-U}$ and $L^W$ the one at the attachment of
$Y_{B-W}$. They have labelings
$$
                   L_U=A_{B\cup U},\qquad
                   L^W=A_{A\cup W}                             \tag{4}
$$
with the actual $K_i=A_B$ in the first, $K_j=A_A$
in the second. To obtain the first labeling, conjugate
the edge $i,j$ by $L_i$ taking the support $A$ of
$V_j$ to $(A-U)\cup D_0$. This leaves $K_i$ pointwise
fixed. Use the same argument at $j$ for the other.
The order of the two symbols of $U$ in (4) is for
now free, as is the order of $W$ on the other side.

We claim
$$
               X_U Y_W=(U)(W)\quad\text{in both groups of (4)}.
                                                                  \tag{5}
$$
In $L_U$ the element $X_U$ induces the transposition
$(U)$ by the preceding action rule transported to
that edge. Indeed its action on $L_i$ preserves
$(A-U)\cup D_0$ and exchanges the two letters of $U$.
The element $Y_W$ acts on $L_i$ by $(1\,2)$, so it
also normalizes the regular four on $(A-U)\cup D_0$
and induces a transposition on its three involutions.
It acts on $L_U$ as a letter permutation since it
normalizes $V_i$ there, and on $B$ as $(W)$ by
its action on $K_i$. By (3) it acts by an odd
permutation on $L_U$, so its action is precisely
$(W)$.

The product now agrees on $L_U$ with the mixed double
of (5). Its possible discrepancy lies in the centralizer
of $L_U$, the group $K$ at the attachment of $X_{A-U}$.
This is precisely $A_{(A-U)\cup D_0}$ inside $L_i$.
Both $X_U$ and $Y_W$ act on this group by $(1\,2)$,
so their product centralizes it. The mixed double
in $L_U$ centralizes it as well. It has trivial center,
so the discrepancy vanishes. Interchanging the
two sides gives (5) also in $L^W$.

Inside either group of (4) the whole alternating group
on $U\cup W$ is consequently the **same** subgroup
$K_{UW}$. In fact the involution (5) has a unique
attachment, and at an edge the group $K$ belonging
to that attachment is exactly the alternating group
on the four letters of its support. This uses the
quotient lifting in §3 to identify the attachment
independently of which component contains the double.

## 5. Aligning the labels

The identification of the two copies of $K_{UW}$
is induced by a unique permutation on $U\cup W$.
Indeed the automorphisms of $A_4$ are given by the
letter action on its four Sylow three-groups, and
its centralizer in $S_4$ is trivial. The identification
must preserve $U,W$ separately. In the first group
of (4), $X_U$ acts on $K_{UW}$ by $(U)$, and in
the second it does too by the symmetric action
calculation of §4. Thus the identifying permutation
centralizes $(U)$, giving the assertion.

For a fixed $U$ the discrepancy on its two letters
is independent of $W$. Conjugate by a member of
$A_B$ taking $W$ to $W'$. This acts naturally on
$L_U$ fixing the letters of $U$. On the second
side it takes $L^W$ to $L^{W'}$ by the formula for
$Y_{B-W}$ and centralizes $A_A$. The resulting
bijection of the two six-letter actions is a
relabeling by §2 since it takes the regular four
$V_j$ to the regular four. It fixes every letter
of $A$, by centralizing $A_A$. Thus the discrepancy
on $U$ indeed stays the same. The symmetric argument
makes the discrepancy on $W$ independent of $U$.
Choose the order of $U$ in each $L_U$, and of $W$
in each $L^W$, to remove all discrepancies at once.

Fix $W=\{b_1,b_2\}$. In $L^W$ take generators
$p_u=(b_1\,b_2\,u)$ for $u\in A$. In $A_B$ take
the analogous generators $p_v$ for $v\in B-W$.
For each pair $U\subset A$ containing $u$, $p_u$
is the same triple in $L_U$ by the alignment of
$K_{UW}$. Hence the relations on each pair $p_u,p_v$
hold in $L_U$ and all remaining relations hold on
the original two sides. The common-pair presentation
of [Alternating §5](Alternating.md) gives the group
$$
                             H_8=A_{A\cup B}.                 \tag{6}
$$
It contains the indicated copies of $A_A,A_B$ and
all $L_U$ with their labels. Indeed each $L_U$
is generated by the generators for its six letters.
In particular (6) uses the actual mixed four-set
subgroups for every $U,W$, by looking in $L_U$.

## 6. Adjoining the last pair

Use $p_d=(b_1\,b_2\,d)$ for $d=1,2$ in $L_j$.
We prove
$$
                      [p_d,A_{(A\cup B)-W}]=1.                \tag{7}
$$
The element already centralizes $A_A$. For each
$U\subset A$ of size two put $W_0=B-W$.
The mixed double $X_UY_{W_0}$ acts on $L_j$ by
$(W_0)$ and so centralizes $p_d$. Consequently
$p_d$ normalizes its attachment and the associated
$K_{UW_0}$. On the regular four of this group it
fixes the mixed double, so its order-three action
on the four is trivial. The automorphisms of $A_4$
centralizing the normal four pointwise form a
four-group. Hence $p_d$ centralizes $K_{UW_0}$
itself. These groups together with $A_A$ generate
the alternating group in (7) by their intersecting
supports, proving (7).

The group in (7) moves any letter $u\in A$ to a
letter $v\in B-W$ while fixing $b_1,b_2$. Thus it
conjugates the relation $(p_vp_d)^2=1$ from $L_j$
to the required one with $p_u$. All common-pair
relations now hold. This gives an $A_{10}$ containing
$H_8$ and $L_j$. A permutation in $H_8$ exchanging
$A,B$ carries $V_i$ to $V_j$, so it also conjugates
$L_i$ to $L_j$ by attachment. Hence the constructed
group contains both. As in Seven §6 neighbor
transitivity along paths now gives $HT/T=A_{10}$.

The perfect group $H$ therefore has an odd central
kernel over $A_{10}$. It vanishes by [Covers §2](Covers.md).
Thus $H=A_{10}$, $C_G(H)=T$ is odd, and the centralizer
of each of the three doubles in $V_i$ normalizes $H$
through $N_i$. Apply [ShortOvergroup](ShortOvergroup.md)
to obtain $G=H$. The displayed embeddings in (6)
and the choice of the two final letters give precisely
the required complementary $A_6$ and $A_4$.

This proof uses the same finite list bounds as
[Seven §7](Seven.md), with fields of orders three
and nine for the automorphism check. No untested
lookup of the exceptional six-letter automorphisms
or of the ambient group is required.
