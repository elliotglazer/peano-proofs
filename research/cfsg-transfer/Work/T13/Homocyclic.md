# Two homocyclic blocks at the short degrees

## 1. The assertion

**Theorem HC.** In [RP](Planes.md) with $k=2$,
the case $R=C_4^4$ is impossible. This needs
neither (M) nor a catalogue hypothesis.

Use the notation of RP and set $D=C_G(V)$. Thus
$V=V_1\oplus V_2$ and
$$
       C_D(t)=E\times B_0,\quad E=\langle t\rangle V,\quad
       |V|=16,\quad |B_0|\text{ odd}.
$$
The group $W_*$ in (2) of RP is $W=S_3\wr S_2$
or its subgroup $W_0$ of even internal sign. Both
contain the independent rotations, the simultaneous
internal transvections and the block interchange.
Their binary action on $V$ has the following properties.

1. It is irreducible, by independent rotations and
   interchange. Its endomorphism ring is binary scalars,
   since an endomorphism preserves each rotation image,
   commutes with the full plane group there and respects
   the interchange.
2. Every equivariant alternating bilinear map
   $V\times V\to V$ vanishes. On one plane use the
   fixed exterior square and the absence of fixed
   vectors in either output plane under the two
   rotations. On mixed pairs rotate the input plane
   different from the output plane.

In particular $t$ inverts $R$. Indeed in (1) of RP
both doubling and displacement from $R/V$ to $V$
are equivariant isomorphisms. We shall extend this
calculation to a terminal subgroup $A$.

## 2. Growth and the kernel over $V$

Use additive notation on homocyclic subgroups.
Starting at $A=R$, suppose
$$
          A=C_{2^e}^4,\quad A[2]=V,\quad
          t|_A=-1\ \text{or}\ -1+2^{e-1},\qquad e\ge2,
                                                                  \tag{1}
$$
with inversion at $e=2$. Require the action $W_*$
on $V$ realized in $N_{H_t}(A)$. This holds initially
by RP. Put $C=C_G(A)$. Its $t$-fixed subgroup is
$V$ times an odd group by the formula for $C_D(t)$.
In $C$ take those $x$ with $[x,t]\in A$, writing
$[x,t]=x^{-1}x^t$. Displacement there is a
homomorphism since $A$ is central. Its kernel is
$C_C(t)$ and its image contains $2A$.

If $A$ is not Sylow in $C$, the image is larger
than $2A$. Indeed take an invariant Sylow subgroup
and a nontrivial fixed coset modulo $A$. Displacements
in $2A$ could be removed by adjustment in $A$, and
every fixed 2-element already belongs to $V$.
By irreducibility on $A/2A\simeq V$, displacement is
onto $A$. Thus $t$ inverts $A$ since it inverts all
displacements. As in [OS §4](OuterSylow.md) take a
Sylow group $A_1$ of the domain of this homomorphism.
It contains $A$ centrally, is normalized by $t$, and
the isomorphism $A_1/A\to A/2A$ by displacement is
equivariant for the realizations of $W_*$ after
adjusting them to normalize $A_1$. The adjustment
is available in $C_C(t)$ by Sylow conjugacy, since
that kernel and $A_1$ exhaust the domain. Commutators
give an equivariant alternating map on $A_1/A$ into
$V$ and vanish by §1.

For $x\in A_1$, $q=[x,t]$, we have $2x\in A$
and $-2x=2x+2q$ in additive notation. Thus
$2x=-q\bmod V$ and $2A_1=A$, since $V\le2A$
and doubling covers $A/2A$. Lifting a basis under
doubling proves $A_1=C_{2^{e+1}}^4$ by order.
The map $1+t$ on $A_1$ kills $A$, has values in
$V$ and is equivariant. It is zero or multiplication
by $2^e$, by §1. This proves (1) at the next step.

Stop with $A$ Sylow in $C$. Then
$C=A\times O(C)$ by transfer. Write
$$
      M=N_G(A),\qquad L=M/C,\qquad
      P=(M\cap D)/O(C),\qquad K=P/A.
$$
In the last two groups identify $A,t$ with their
images. The group $K$ acts faithfully on $A$ by
matrices congruent to the identity modulo two. Thus
$K,P$ are 2-groups by reduction through successive
powers of two. Also $tA$ is central in $L$ by its
scalar action. For $x\in P$ the displacement gives
an equivariant homomorphism
$$
        \delta:K\longrightarrow A/2A,\qquad
              xA\longmapsto [x,t]+2A .                        \tag{2}
$$
Indeed $t$ is central modulo $A$ and the action on
$A/2A$ is trivial in $P$. Its kernel is
$\langle tA\rangle$ by correction in $A$ and odd
lifting into $C_D(t)$. Its image is zero or all
of $V$ in the standard identification. In the latter
case $t$ must act by inversion.

Let $\widetilde W$ be the image in $L$ of the
members of $N_{H_t}(A)$ whose central coordinate
at $t$ is zero. This is a copy of $W_*$ mapping
faithfully onto that group on $V$. Indeed on the
kernel one has an element of $E\times B_0$ whose
2-part is in $V\le A$ by the coordinate restriction.
Its odd part normalizes $A$ and acts trivially
since it acts trivially on $V$. Conversely the whole
action on $V$ is available, removing a central
coordinate by $t$ if necessary. Thus the full
image of $N_{H_t}(A)$ is
$\langle tA\rangle\times\widetilde W$. These
assertions refer to the chosen splitting of $X_t$.

## 3. The possible extra kernel

Suppose $\delta$ is onto. Then $L=K\widetilde W$.
Indeed any element of $M/O(C)$ commutes with $t$
modulo $A$. Multiply by a member of $P$ to correct
its displacement modulo $2A$ by (2), then by a
member of $A$ to centralize $t$. Lift through the
remaining odd kernel. The resulting action on $V$
is in $W_*$.

The group $K$ is elementary. Its squares and
commutators lie in $\langle tA\rangle$, and the
first matrix term $(\alpha-1)/2\bmod2$ on $A$
is additive on $K$, with nonzero value $1$ on $tA$
by inversion. The independent rotation group
$C_3^2\le W_*$ has a canonical nontrivial part on
$K$, the kernel of the averaging projector. This
part is invariant under $\widetilde W$, and maps
isomorphically under (2) to $V$. Thus
$$
                   K=\langle tA\rangle\oplus V.                \tag{3}
$$
We use the second summand in (3) as a group of
matrices $\alpha_v$, distinguishing its parameter
$v$ from elements of $V\le A$.

Take the greatest $h<e$ for which all the $\alpha_v$
are the identity modulo $2^h$. Then
$$
           \alpha_v=1+2^h M_v\bmod 2^{h+1}
$$
gives a nonzero equivariant additive map to
$\operatorname{End}(V)$. It is block diagonal.
For $v$ supported on $V_i$ use the rotation on
the other plane to kill off-diagonal blocks and
the rotation on $V_i$ to kill the other diagonal
block. On $V_i$ it is exactly the nonzero map in
[OS §5](OuterSylow.md), since $W_*$ induces all
of $S_3$ there and the interchange forces both
maps nonzero. In a basis $p,q$ of $V_i$ its value
on $p$ is
$$
                 M_p=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
Indeed commute with the transvection fixing $p$,
interchange the coordinates to obtain $M_q$ and
compare determinants of the three conjugate matrices
$M_p,M_q,M_p+M_q$. Hence each nonzero block is
invertible and not idempotent.

If $e\ge3$ then $h\ne1$ by squaring modulo eight.
For $h\ge2$ squaring similarly gives $h=e-1$.
Take $v$ nonzero on both planes, let $x\in P$
represent $\alpha_v$, and put $q=[x,t]$, $b=x^2$.
The fixed group of $x$ on $A$ is $2A$, so $b\in2A$,
whereas $q\notin2A$ by (2). Squaring $x^t=xq$
gives $-b=b+\alpha_v(q)+q$. This is impossible
modulo $4A$. Thus the extra kernel requires $e=2$.

## 4. No enlargement over the trivial displacement case

Suppose $\delta=0$. Then $K=\langle tA\rangle$.
Write $L_0=L/K\le \operatorname{GL}(V)$.
We prove $L_0=W_*$.

First we record the obstruction over modulus four.
Suppose $L_0$ contains the alternating group on
some five letters in the identification
$\operatorname{GL}_4(2)=A_8$ of [OS §3](OuterSylow.md).
Suppose also a double of these five letters has
a lift of order two in $L$. Every double on the
five letters then has both lifts of order two,
by conjugacy and the central involution $tA$.
Take a regular four of such doubles. Two different
nonidentity elements have commuting involution lifts
since their product lifts a third double.

On reduction modulo two this four commutes with the
three-cycle on the three complementary letters.
This three-cycle is fixed-point free on $V$ by
OS §3, hence defines a scalar $\mathbf F_4$ action.
On the resulting two-space over $\mathbf F_4$,
commuting nonidentity involutions have the same
fixed line. In a suitable binary basis the two
involutions therefore reduce to
$$
     \begin{pmatrix}1&I\\0&1\end{pmatrix},
     \qquad
     \begin{pmatrix}1&B\\0&1\end{pmatrix},
     \qquad B^2+B+I=0,
$$
where each block has size two. The action on
$A/2A$ is identified with that on $V$ by multiplying
by $2^{e-1}$. Reduce the actual commuting lifts on
$A$ modulo four, lifting this basis. For an upper
block $C=I,B$, lift its entries arbitrarily and
write the matrix as
$$
       \begin{pmatrix}
        I+2a&C+2b\\ 2c&I+2d
       \end{pmatrix}.
$$
Squaring gives $c=0$ and $d=I+C^{-1}aC$ over the
binary field. Denote the two first diagonal parameters
by $a,a'$. Comparing the upper right blocks of the
two products now gives
$$
        aB+Ba+B+I+B^{-1}a'B+a'=0 .
$$
Over $\mathbf F_4$ diagonalize $B$. The two terms
$aB+Ba$ and $B^{-1}a'B+a'$ have zero diagonal in
that basis, but $B+I$ has both diagonal entries
nonzero. This is the desired obstruction.

To use it, let $a_1,a_2$ be the independent rotations
of $V_1,V_2$. The products $a_1a_2,a_1a_2^{-1}$
are two independent commuting fixed-point-free
elements of order three. They are disjoint triples
in $A_8$. Their generated group has normalizer
of order $6^2\cdot2=72$ there, namely $W$, the
stabilizer of the unordered pair of triples with
parity corrected on the two spare letters. The
subgroup $W_0$ is the stabilizer of both triples
individually, as seen on these two products.
It permits independent transpositions on the triples
with parity corrected on the spare letters.

Every involution in $W_*$ has an involutory lift
in $\widetilde W\le L$. If $L_0$ moved either
triple outside the pair, some new triple would
overlap an original one. The subgroup generated
by all single three-cycles in $L_0$ contains the
alternating group on each connected union of their
supports by [OS §3](OuterSylow.md). A union joining
the two triples contains a five-set with two letters
from each, hence with a double from $W_0$. A union
enlarging only one triple contains both spare letters,
since $W_0$ fixes the original triple as a set and
interchanges those two spare letters. Again we have
five letters with a double from $W_0$. Either
possibility contradicts the obstruction. Thus
$L_0\le W$.

Finally consider the orbit of the $A$-conjugacy
class of $t$ under $M/O(C)$. Since $t$ is central
modulo $A$, all these classes are in $tA$ and
parametrized by their shifts modulo $2A$. The
stabilizer of the class is $A$ times the centralizer
of $t$. By the lifting in §2 its index is
$[L_0:W_*]\le2$. But $\widetilde W$ acts linearly
on the shifts with no nonzero fixed point. Thus the
index cannot be two, proving $L_0=W_*$.

## 5. A Sylow group of $G$

We have in both cases
$$
       L=K\rtimes\widetilde W,\qquad
       K=\langle tA\rangle\quad\text{or (3)}.
$$
Choose $S$ Sylow at two in $M$ through $A,t$.
We identify $S$ with its isomorphic image modulo
$O(C)$, containing $P$. Its action on $V$ has
image a Sylow subgroup $W_2$ of $W_*$. The order
of $W_2$ is four for $W_0$ and eight for $W$.
We show that $S$ is Sylow in $G$.

If $K=\langle tA\rangle$, then $A$ is characteristic
in $S$. Let $B\le S$ be abelian, $|B|\ge|A|$ and
consider its image in $S/A=\langle tA\rangle\times W_2$.
If this image contains $tA$ then $B\cap A\le V$
and the image has order at most eight since a Sylow
group in $W$ is dihedral of order eight. This gives
$|B|\le128<|A|$. Otherwise the image injects into
$W_2$. An action having difference rank $h$ on $V$
has fixed group of index at least $2^{eh}$ on $A$,
by a unit $h$-minor modulo two. An image of order
two thus gives too small a $B$. An abelian image
of order four contains an element of difference
rank at least two. Indeed a block interchange has
at least this rank, and the independent internal
flips together have rank two. Again the bound is
strict. Thus $B=A$, proving the assertion. Then
$N_G(S)\le M$ and normalizer growth suffices.

Now suppose (3) holds, so $e=2$. In $P$ let $U$
be the preimage of the second summand in (3).
Then
$$
        P'=A,\qquad [U,U]\le V,\qquad
        [x,U]V/V=A/V\quad(x\in P-U) .                         \tag{4}
$$
Indeed all commutators of $P$ lie in $A$, central
modulo $V$. The commutator on $U/A$ modulo $V$
is an equivariant alternating map into $A/V$, zero
by §1. The commutator with $t$ covers $A/V$ by (2)
and $[A,t]=V$, proving (4).

The group $V$ is characteristic in $S$. More exactly
it is generated by involutions having at most four
conjugates in $S$. The elements in either single plane
have this property, since a Sylow group of $W$ has
orbits of size at most four on those six vectors.
For the converse an element in $P-U$ has at least
sixteen conjugates by (4), using the commutator
homomorphism modulo $V$. An element in $U-A$ has
at least four conjugates by $A$ from a nonzero
block $M_v$ in §3. Conjugation by $t$ gives a
different class modulo $V$, hence at least eight
in total. An element outside $P$ has at least four
conjugates by $A$, since its action on $A/2A$
is nonidentity. Its image in $S/A$ also has at
least two conjugates by $K$, by the faithful action
of $W_2$ on the second summand in (3). Thus it too
has more than four. In $A$ all involutions lie in
$V$. This proves characteristicity, and then
$P=C_S(V)$ and $A=P'$ are characteristic by (4).
Again $N_G(S)\le M$ proves the Sylow assertion.

## 6. Which red classes can contribute to transfer

On $M$ take the binary character $\chi$ projecting
in $L$ onto the $tA$ summand, zero on $\widetilde W$
and on the second summand of (3) when present.
The splitting and invariance proved above make this
a homomorphism. We claim
$$
     x\in S\cap t^G,\qquad |C_M(x)|_2=|H_x|_2
                   \quad\Longrightarrow\quad\chi(x)=1.         \tag{5}
$$
No member of $A$ is red, since its involutions are
in $V$, pure even at $t$.

Suppose first $x\in P$ and $\chi(x)=0$.
Only (3) is possible, with $x\in U-A$. It centralizes
$V$. At $x$ the image of $V$ on the letters is
faithful of rank four, since $x\notin V$ and the
projection kernel is the product of the central
line with an odd group. Its permutation centralizer
in $T_m$ has 2-part sixteen. For $m=8,9$ equality
in the elementary orbit bound leaves products of
pairs and regular fours, self-centralizing in the
symmetric group, with pairs excluded at $T=A$.
For $m=10,11$ here $T=A$, and the rank-four list
of [AS §2](Simple.md) gives the same bound. In
the cases with pairs the even flips on three or
five pairs distinguish the pairs, so the centralizer
has just the full block flips subject to parity and
the regular fours. Hence $|C_{H_x}(V)|_2=32$.

This is impossible. If the parameter $v$ of $x$
in (3) has just one active plane, $C_A(x)$ already
has order $4\cdot16=64$. Otherwise the commutator
with $x$ maps $A$ onto $V$ by §3. Since $[x,U]\le V$
by (4), every coset of $A$ in $U$ has a representative
centralizing $x$, giving $|C_U(x)|=16\cdot16$.

For $x\notin P$, let $b$ be its action on $V$.
This is an involution in $W_*$ of difference rank
one or two. At rank one the group $C_A(x)$ has rank
three and contains an element of order at least four.
Indeed its involutions are the fixed hyperplane in
$V$, and some $a+a^x$ is nonzero modulo $2A$ by
the action of $b$. This abelian group maps faithfully
to the letters at $x$ and is normal in $C_M(x)$.
Under the equality in (5) it is therefore an abelian
normal subgroup of a Sylow group of $T_m$, of rank
three and exponent at least four. Rank one for $b$
requires $W_*=W$, so the letter Sylow group is
$D_8\wr C_2$ on the eight letters, with parity
correction on the spare pair if $T=A$.
An abelian normal subgroup of this wreath group
lies in the base. An element interchanging the
factors would give commutators with the first factor
projecting onto the entire nonabelian first factor.
Inside the base the projections are exchanged and
both are cyclic of order four if either contains
an element of order four. Hence rank three is impossible.

Let $b$ have rank two after subtracting the identity.
If $\chi(x)=0$ then, by conjugating by $P$, the
image of $x$ in $L$ may be assumed the element
of $\widetilde W$ over $b$. Indeed any parameter
in the extra summand of (3) must be fixed by $b$
by squaring, and all such parameters are differences
since rank two gives equality of image and kernel.
There is an involution $x_0\in N_{H_t}(A)$ with
this same image in $L$ and pure even permutation
at $t$. To check existence note that its prescribed
action is either two internal transvections or an
interchange by mutually inverse plane isomorphisms.
On the letters both are induced by even involutions
on the eight letters alone, using a transposition in
each four or a matched block exchange. The image
of $N_{H_t}(A)$ in $X_t$ contains the whole kernel
$V\times\langle t\rangle$ of the normalizer action
except possibly the spare odd rotations. Thus it
contains a lift of $b$ with the prescribed action
on the eight letters and central coordinate zero.
Its spare permutation has even sign since at
$m=10,11$ we have $T=A$. If necessary cube to
remove this odd spare part, then lift to an involution
through the odd kernel. This proves existence, and
$x_0$ is nonred.

Modulo $O(C)$ the elements $x,x_0$ now differ by
$A$. They are conjugate by $A$ there. Indeed
a lift of $b$ acting as an involution on $A$ has a
basis of two exchanged pairs over $\mathbf Z/2^e$.
Choose two vectors and their images forming a basis
modulo two, possible by the rank-two condition.
Their lifts and corresponding images still form
a basis by the odd determinant. Thus every inverted
element is a difference. Odd lifting makes $x$
conjugate to $x_0$ in $G$, a contradiction. This
finishes (5).

Evaluate transfer from $G$ to $M$ followed by $\chi$
at $t$. The fixed cosets giving one $M$-class with
representative $x\in t^G\cap M$ number exactly
$|H_t|/|C_M(x)|$, by counting transporters. Only
classes with the equality in (5) can contribute.
Each has a representative in $S$ and contributes
one per fixed coset. Since $[G:M]$ is odd by §5
and all other coset cycles have length two and
trivial transfer, the result is one. This contradicts
simplicity and proves HC.

## 7. Finite interpretation

The tower of (1) increases order by a factor sixteen
and can have at most $n=|G|$ stages. The entries of
the matrices on $A$ are residues bounded by $n$, and
all reductions modulo two and four in §§3–4 are in
dimension four. The identification with $A_8$ and
the overlapping triple argument are proved directly
in OS. The conjugacy class and normalizer calculations
are bounded enumerations on sections of the table of
$G$ with at most $2^n$ subgroup masks. The final
transfer uses the coset products in
[Part I](../../OddOrder/02-solvable.tex), so gives the
uniform implication in $I\Sigma_1$.
