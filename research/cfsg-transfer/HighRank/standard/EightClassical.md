# The eight-letter test and the field automorphism of $\operatorname{PSL}_4(4)$

## 1. Fixed subgroup test

Let $J$ be a nonabelian simple group, $\tau$ an automorphism of
order two and $A\cong A_8$ a normal subgroup of $F=C_J(\tau)$.
Assume that $A$ maps onto the pure alternating factor of
$$
           F/O(F)\cong
           \begin{cases}
                 A_8\text{ or }S_8& \tau\text{ outer},\\
                 \langle\bar\tau\rangle\times A_8
                 \text{ or }\langle\bar\tau\rangle\times S_8
                       &\tau\text{ inner}.
           \end{cases}                                        \tag{1}
$$
In the inner case identify $\tau$ with its inducing element.
Assume $\tau$ and $\tau a$ are conjugate in $\operatorname{Aut}(J)$
for at least one involution $a\in A$.

**Theorem EC.** For an alternating or classical $J$ this forces
$J=\operatorname{PSL}_4(4)$, with $\tau$ conjugate to the
entrywise squaring automorphism. In this case $\tau$ and
$\tau a$ are conjugate by $J$ for **every** involution $a\in A$.
The additional conditions from seven-letter centralizers
in §3 exclude this last case too.

The argument of [NineClassical §1](NineClassical.md) gives
$$
              F^{(\infty)}=A,\quad |O_2(F)|\le2,\quad
              |F|_2\le 2^8,\quad |A|_p\le p^2\ (p\text{ odd}).
$$
In odd characteristic a nontrivial projective representation
of $A_8$ still has dimension at least seven, by the identical
argument on the regular binary translations in eight letters.
In characteristic two the lift in
[Covers §2](Covers.md) gives an actual linear representation.
A five-cycle is conjugate to its square by an even permutation,
correcting parity on two of the remaining three letters. Thus a
nontrivial representation has at least four dimensions from
the four primitive fifth roots in its spectrum after scalar
extension. If the representation is by projective similitudes
of a nondegenerate alternating form it has dimension at least
six. The perfect linear lift consists of isometries since the
multiplier is a character. A seven-cycle is conjugate to its
square, since the multiplier two on its seven letters is a
product of two three-cycles. Its spectrum includes a primitive
seventh root together with the roots obtained by squaring and
inverting. These give all six primitive seventh roots. We use
the same observation for a projective unitary action over
$\mathbf F_4$. A perfect lift again has trivial multiplier,
and the spectrum of a seven-cycle is stable under
$\lambda\mapsto\lambda^{-2}$ by preservation of a hermitian
form. This permutation has order six on primitive seventh roots.

## 2. The classical cases

For an alternating $J$ the argument of
[NineClassical §2](NineClassical.md) gives a transposition in
$S_{10}$, whose product with any nonidentity involution on
the other eight letters is not conjugate to it. For the odd
characteristic classical groups the proof there is unchanged
since the support bound seven is unchanged. We give all
changes for characteristic two.

* A fixed special linear group on at least four coordinates
  over a field of size $b$ has unipotent subgroup of order
  at least $b^6$. For $b>2$ this already exceeds $2^8$.
  For $b=2$ and dimension at least five it has order at least
  $2^{10}$. Thus in the field case for linear groups just the
  ambient $\operatorname{PSL}_4(4)$ with the stated field
  action remains.
* A fixed special unitary group of dimension at least four
  and parameter $b>2$ has unipotent subgroup of order at
  least $b^6$ as well. On two hyperbolic pairs take the
  upper-right hermitian blocks of order $b^4$ and the
  upper unitriangular matrices of degree two over the
  quadratic field on the first summand with their dual
  action on the second. They normalize the blocks and
  have order $b^2$. For $b=2$ the preceding spectral argument
  forces dimension at least six in the fixed hermitian
  case, which has the $2^9$ subgroup of NineClassical.
  To justify that the spectral test applies to $A$, recall
  that the linear duality action defined by a hermitian
  matrix fixes only projective similitudes of that form.
* All symplectic actions of $A$ considered in the field or
  bilinear form cases now have dimension at least six by
  the seven-cycle test, also on the alternating quotient
  of a nonalternating symmetric form. In that last case the
  projective kernel on the quotient is solvable as before.
  This excludes even the ambient symplectic dimension four
  before using any information on its automorphisms.
  For a fixed symplectic form over a subfield the original
  $A$ already acts by symplectic projectivities on the
  original space of the same dimension. The indexed even
  orthogonal dimension is at least eight as before.
* In the linear, unitary and symplectic unipotent cases the
  contradiction $|O_2(F)|>2$ in
  [NineClassical §5](NineClassical.md) requires only natural
  dimension at least four. For a rank-one map there remain
  at least two coordinates on the middle flag section. The
  orthogonal unipotent argument is unchanged.

These cases exhaust the same automorphism descriptions as
in NineClassical. The exceptional linear field case is an
actual possibility for (1). Write $k=\mathbf F_2$,
$K=\mathbf F_4=k(\omega)$, $\omega^2+\omega=1$. Use the model
$$
            J=\operatorname{SL}_4(K)=\operatorname{PSL}_4(K),
          \qquad C_J(\tau)=\operatorname{SL}_4(k)=A .
$$
The first center is trivial since $(4,3)=1$. The last equality
here is with the given subgroup $A$, by inclusion and the
order $20160$ from counting bases over $k$. It therefore
requires no exceptional isomorphism as an external input.
For an involution $a=1+N$ over $k$, $N^2=0$ and
$$
        g_N=1+\omega N\in J,\qquad \tau^{g_N}=\tau a .           \tag{2}
$$
This follows by multiplying $1+\omega N$ and $1+\omega^2 N$.
Thus all the claimed conjugacies hold.

## 3. A test on seven of the letters

Keep the last model with its given eight-letter action on $A$.
Let $A_7$ fix the eighth letter. Suppose
$M\le\operatorname{Aut}(J)$ contains $A_7$ and $\tau$, with
$$
                             M\cap A=A_7.                       \tag{3}
$$
Suppose also that for every double $a$ on those seven letters
some member of $M$ conjugates $\tau$ to $\tau a$ and centralizes
the alternating group on the four letters outside its support
in the eight letters. We prove a contradiction.

The action of $C_{\operatorname{Aut}(J)}(\tau)$ on $A$
has kernel exactly $\langle\tau\rangle$ and image contained
in the letter group $S_8$. For the kernel, use the semilinear
and inverse-transpose alternatives of
[Linear §1](../balance/Linear.md). The field part already
centralizes $A$ pointwise. A linear projectivity centralizing
all the elementary matrices over $k$ is scalar, since
projective equality for these unipotents is equality on
matrices. An inverse-transpose alternative centralizing $A$
would give a nondegenerate bilinear form invariant under all
$1+E_{ij}$. Indeed there is again no projective scalar on
these unipotents. Such a form vanishes: holding a basis vector
$e_l$ with $l\ne j$ fixed and replacing $e_j$ by $e_j+e_i$
gives $B(e_i,e_l)=0$ for all $i,l$ by choosing $j$ different
from both. The image bound follows from the automorphism
description for $A_8$.

For a double $a=1+N$ in $A_7$, choose the conjugating element
from the hypothesis. By (2) it is $c_N g_N$ for some
$c_N\in C_{\operatorname{Aut}(J)}(\tau)$. Since $g_N$ is a
polynomial in $a$, it centralizes $C_A(a)$. Hence $c_N$
centralizes the same spare $A_4$ pointwise. Its permutation
is supported on the four moved letters of $a$. If it is even,
$c_N\in\langle\tau\rangle A_7$ and $g_N\in M$. By conjugacy
under $A_7$ this would give $g_N\in M$ for all the doubles.

We show that the same conclusion holds if all these
permutations are odd. For a two-dimensional subspace
$R\le k^4$ consider
$$
     U_R=\{1+N:\operatorname{im}N\le R\le\ker N\}\le A .
$$
This is elementary abelian of order sixteen. On the eight
letters it is the product of two regular fours on two
four-sets. Indeed a transitive abelian orbit on eight letters
would force the acting group to have order eight by
faithfulness. With smaller orbits, achieving rank four
requires no fixed letters and full independent action on
every orbit of size two or four. A two-orbit would violate
evenness. Thus $U_R\cap A_7$ is one regular four on a common
support. For its three nonidentity members write $1+N_i$,
$i=1,2,3$. Their pairwise products give the remaining member.
All the maps $N_i$ have rank two. In fact rank-one involutions
in $\operatorname{GL}_4(2)$ number $15\cdot7=105$, choosing
a nonzero image vector and a nonzero functional annihilating
it. They form one conjugacy class by the same flag description.
The two involution classes in $A_8$ have sizes $210$ for
doubles and $105$ for four disjoint transpositions, by direct
letter counting. Each class remains single since an odd
transposition centralizes a representative. Therefore the
rank-one class has no fixed letter.

The three $c_{N_i}$ have odd permutations of the same four-set.
They differ on the left by members of
$\langle\tau\rangle A_7$. Thus $M$ contains $c g_{N_i}$ for
one common $c$ and all three choices. Taking the quotient of
two such elements gives $g_{N_j}$ for the remaining index,
since $N_i N_l=0$ and $N_i+N_l=N_j$ when $i,l,j$ are
different. This proves that $M$ contains the elements (2)
for all doubles of $A_7$ in either case.

## 4. Rank one reappears

Fix any $R$ as in §3. The group $M$ now contains the matrices
$1+N$ for all $K$-linear combinations of $N_1,N_2$. Indeed
we already have their coefficients $1,\omega$ independently
and their multiplication adds the parameters. As maps
$k^4/R\to R$ both $N_1,N_2$ and their sum are invertible.
The binary two by two matrix $D=N_2 N_1^{-1}$ on $R$
has no eigenvalue one. Its characteristic polynomial is
therefore $X^2+X+1$. Over $K$ it has two distinct eigenlines.
The two combinations
$$
              N_2+\omega N_1,\qquad N_2+\omega^2 N_1
$$
have rank one with these two image lines, neither defined
over $k$. They give precisely the two nonrational lines
in the $K$-extension of $R$, since a projective line over
$K$ has five points and three are rational.

Any nonrational line of $K^4$ is spanned by $v+\omega w$
with $v,w\in k^4$ independent. Taking their binary span for
$R$ shows that $M$ contains a transvection centered on
**every** nonrational line. But $g_N\in M$ for some nonzero
$N$ in (2). Choose a binary vector $b$ with $Nb\ne0$. Then
$b+\omega Nb$ spans a nonrational line since $N^2=0$.
Conjugation by $g_N$ gives a transvection in $M$ on the
rational line of $b$. Write it $1+b\phi$, $\phi(b)=0$.
If the row $\phi$ is not rational, multiply the transvection
by its $\tau$-image to obtain the nontrivial transvection
$1+b(\phi+\phi^\tau)$ over $k$. In either case a rank-one
binary transvection lies in $M\cap A$, contrary to (3)
and the fixed-point-free letter action of this class.
This proves the seven-letter test.

The proof uses only the indexed classical matrix reductions
cited in [NineClassical](NineClassical.md), and matrices or
eigenspaces over finite extensions of bounded degree. For
the separate fifth and seventh root tests in §1 adjoining
all roots for each test uses a degree at most four over the characteristic-two field by
the ordinary cyclic-group calculation in [I.3](../../OddOrder/03-characters.tex).
The last two sections use just the two- and four-element
fields and the given permutation identification of $A$.
