# Three-local structure from the double cover of the alternating group of degree eight

## 1. Statement

Suppose $G$ is nonabelian finite simple and
$H=C_G(t)=2.A_8$ for an involution $t$. Use $a,b$ for the
odd-order lifts of $(1\,2\,3),(4\,5\,6)$, and put
$$
                 E=\langle a,b\rangle,\qquad x=ab .
$$
We call conjugates of $a$ singles and conjugates of $x$
doubles in this paper. A double transposition always refers
to its permutation shape at two. Write $O$ for the odd core.

**Theorem D8.** The following conclusions require neither the
order of $G$ nor a catalogue assumption.

* The single and double classes are distinct and comprise
  all elements of order three. We have $|G|_3=3^6$.
* For $P=O(C_G(a))$, the group $P$ is extraspecial of
  order $3^5$, exponent three, center $\langle a\rangle$.
  Moreover $C_G(a)/P=2.A_5$ and $|C_G(a)|=29160$.
* For $Q=O(C_G(x))$, the group $Q$ is elementary abelian of
  order $81$, $C_G(x)/Q=A_4$ and $|C_G(x)|=972$.
  We have $C_G(Q)=Q$ and $M=N_G(Q)/Q$ has a normal
  $\mathrm{PSL}_2(9)$ of index two. There are two orbits
  on $Q^\#$ of sizes $20,60$ consisting respectively
  of singles and doubles.

The double cover facts and fusion of the involutions
are as in [DoubleNine §1](DoubleNine.md), deleting the
ninth letter. The proofs of the cover and rotation facts
in [DoubleCover §§1–2](../outer/DoubleCover.md) include
degree eight.

## 2. A Sylow subgroup at three has order greater than nine

Take the regular translations of a binary three-space on
the eight letters. Its full preimage $X$ in $H$ is elementary
of order sixteen, since every nonidentity translation has
four pairs. Conversely for **each** $v\in X^\#$ the image
of $X$ in $C_G(v)/\langle v\rangle$ is such a regular group.
All nonidentity images have four pairs, by the double
transposition square rule. Thus every point stabilizer
is trivial and the action is regular by order.

It follows that $C_G(X)=X$. Its image on the letters
at $t$ centralizes the regular translations, whose
permutation centralizer is their own group. In
$N=N_G(X)/X\le\mathrm{GL}_4(2)$ the stabilizer of
each $v$ has order $168$. Indeed the normalizer of
regular translations consists of translations and
linear maps by the induced automorphisms. It consists
of even permutations since the elementary linear
transvections are double transpositions. These
transvections generate by row reduction.

The stabilizer of $t$ is transitive on the other
fourteen vectors. It is transitive on the seven
translation labels. To exchange the two lifts over
one label take a linear transvection $s$ with axis
a plane $B$ and direction $w\in B^\#$ and choose
a label $v\in B-\langle w\rangle$. On the four letters
off $B$ the transvection and the translation by $v$
act as distinct doubles of the regular four. Their
lifts have central commutator $t$ since the product
also lifts a double. The other half of the translation
is disjoint and commutes with the lift of $s$. This
exchanges the lifts, as required. Since all stabilizers
have the same order the orbit of $t$ is not a singleton.
Thus $N$ has order $15\cdot168=2520$.

The group $\mathrm{GL}_4(2)$ is simple by the argument
for $\mathrm{GL}_3(2)$ in [Alternating §3](Alternating.md).
Indeed it acts doubly transitively on nonzero vectors,
the transvections towards a given vector together with
the identity form an abelian normal subgroup of its
stabilizer, and their conjugates generate the whole
perfect group. A nontrivial normal subgroup would be
transitive, so in the quotient the stabilizer fills
the group and the images of these abelian groups all
coincide, forcing the quotient trivial. The action
on the eight cosets of $N$ therefore identifies the
linear group with $A_8$ by orders and $N$ with $A_7$.

Every element $z$ of order three in $N_G(X)$ centralizes
a four in $G$. If it has a nonzero fixed vector on $X$,
the fixed dimension is at least two by the irreducible
quadratic for the other roots. Otherwise its image
in $\mathrm{GL}_4(2)$ has centralizer $\mathrm{GL}_2(4)$
of order $180$, by viewing $X$ over the field of four
elements. Of the two order-three cycle types in $A_8$
only the single three-cycle has that centralizer order.
In $N=A_7$ it thus centralizes an alternating four-letter
group, including a four. This four lifts into $C_{N_G(X)}(z)$.
Indeed its elements centralize $z$ modulo $X$ and any
conjugate of $z$ with the same image adjusts by $X$
by Sylow conjugacy over its cyclic image. The fixed
kernel here is trivial.

On the other hand $C_H(a)=\langle a\rangle\times2.A_5$
has a unique involution $t$. A Sylow $2$-subgroup of this
centralizer is Sylow in $C_G(a)$ since its normalizer
must fix $t$. In particular $C_G(a)$ contains no four.
The subgroup $N_G(X)$ has $3$-part nine and its elements
of order three cannot be conjugate to $a$. If nine were
the full $3$-part of $G$, Sylow conjugacy would contradict
this. Thus
$$
                              |G|_3>9 .                         \tag{1}
$$

## 3. The double centralizer

Put $C=C_G(x)$ and $Q=O(C)$. Let $u$ lift
$(1\,4)(2\,5)(3\,6)(7\,8)$ and $V=\langle t,u\rangle$.
Then $C_H(x)=E\rtimes V$, with $u$ exchanging $a,b$,
so $C_E(V)=\langle x\rangle$. Indeed the exchange of
the triples is corrected by the transposition on the
two spare letters. As in [DoubleNine §2](DoubleNine.md)
a rotation of $V$ adjusts into $C$ because $\langle x\rangle$
is Sylow at three in $C_G(V)$. Thus $V$ is Sylow at
two in $C$. In particular singles and doubles are
not conjugate by the four-group test of §2.

In $Y=C/Q$ the proof of DoubleNine §2 up to the
list of prime fields applies verbatim. A normal
$2$-subgroup gives $A_4$, and otherwise a simple
section containing $V$ is $\mathrm{PSL}_2(q)$ by
[III.8](../../RankTwo/08-four-recognition.tex).
Its dihedral involution centralizer has order four
or twelve since the odd part in the image of
$E\rtimes V$ has order at most three. This gives
$q=5,11,13$ and $Y$ is that simple group by the
prime field and odd index.

For $q=11,13$ we would have $C_Q(t)=\langle x\rangle$
and hence $Q=\langle x\rangle$ by four-group
generation and rotation. The image of $E$ in $Y$
is a group of order three, with cyclic torus
centralizer of order six by III.8. This would give
$C_G(E)=E\times\langle t\rangle$ by orders.
Then $N_G(E)\le H$ by the unique involution.
On the eight letters the normalizer of $E$ modulo
its rotations has order eight. It permutes two
triples and chooses the two orientation signs, with
parity corrected uniquely on the remaining pair.
Thus $E$ would be Sylow in $G$ by normalizer growth,
contrary to (1).

It follows that $Y=A_4$ or $A_5$ and $C_Q(t)=E$.
By the four-group order formula,
$$
                      |Q|=9^3/3^2=81 .
$$
It is elementary abelian by the three-line argument
of [DoubleTen §3](DoubleTen.md). Explicitly the three
fixed lines in $Q/\langle x\rangle$ are rotated, so all
three survive on its nonzero Frattini quotient. They
thus give the entire elementary quotient, and lifts
of distinct weights commute by the signs on their
central commutator. Each line lifts in a conjugate of
the elementary group $E$. In particular $Q$ centralizes
$E$. The action of $Y$ on $Q$ is faithful since $V$
acts nontrivially and a nontrivial normal subgroup would
contain $V$.

For $e=a,b$ put $P_e=O(C_G(e))$. Exactly as in
[DoubleNine §3](DoubleNine.md), using the unique
involution of $C_H(e)$ and [III.1, r01:isolated](../../RankTwo/01-isolation.tex),
$$
 \begin{aligned}
 &C_G(e)=P_e C_H(e),\qquad C_{P_e}(t)=\langle e\rangle,\\
 &P_e/\langle e\rangle\ \text{abelian inverted by }t,\\
 &C_G(E)=U\rtimes\langle t\rangle,\quad
           U=E C_{P_e}(E)=E\times D,\quad D=[U,t]\le P_e .
 \end{aligned}                                                   \tag{2}
$$
For clarity the centralizer of the other three-cycle
in $2.A_5$ is cyclic of order six, giving the third
line before decomposing $U$. We have $U'\le\langle e\rangle$
for both choices of $e$, proving that $U$ is abelian
and hence the displayed decomposition. Since $Q\le U$
and $U$ centralizes $Q$, faithfulness of $Y$ gives
$U=Q$. Thus $D$ has order nine, $C_G(Q)=Q$ by (2) and
$N_H(Q)=N_H(E)$.

## 4. The normalizer and its two orbits

Set $M=N_G(Q)/Q\le\mathrm{GL}_4(3)$. Then
$$
          C_M(t)=N_H(E)/E=S,\qquad |S|=16,                    \tag{3}
$$
by odd lifting, retaining the name $t$ for its image.
The group $S$ is semidihedral. The group on the letters
modulo the two rotations is dihedral of order eight,
acting by the signed permutations on $a,b$. One
reflection is the exchange of triples corrected on
the remaining pair, with involution lift $u$. The
other changes one orientation with the same correction,
so lifts with square $t$. The product of the two
reflections has square changing both orientations,
also lifting with square $t$. Therefore for the
product $r$ of the lifts, $|r|=8$ and $(ur)^2=t$,
giving $r^u=r^3$. In particular $Z(S)=\langle t\rangle$,
so $S$ is Sylow in $M$ by (3) and normalizer growth.

The rotation in $Y$ and conjugacy within $S$ of its
four noncentral involutions show that $M$ has one
involution class. Its odd core vanishes by inversion
under every involution, since $C_M(t)$ is a $2$-group
and the four would give incompatible inversions.
Its normal $2$-core is trivial as well, since otherwise
the center of that core would contain all involutions,
which do not commute. A minimal normal subgroup $M_0$
is therefore nonabelian simple by rank, as in DoubleNine.
It contains all involutions, hence the dihedral subgroup
of order eight they generate within $S$.

If $S\le M_0$, the quotient of the centralizer of its
central involution by the odd core has order sixteen,
impossible by [IV.1, f01:quotient](../../FinalRank/01-fusion.tex).
Thus $M_0\cap S$ is dihedral of order eight, and
$M=M_0 S$ by internal conjugacy of the involutions of
$M_0$. By [III.14](../../RankTwo/14-dihedral.tex) and
the involution centralizers in [III.8](../../RankTwo/08-four-recognition.tex)
this leaves just $\mathrm{PSL}_2(7)$ or
$\mathrm{PSL}_2(9)$. Indeed $A_7$ has centralizer
of order $24$ for a double transposition, and the linear
case requires $q\pm1=8$. Since $7$ does not divide
$|\mathrm{GL}_4(3)|$, we obtain
$$
                  M_0=\mathrm{PSL}_2(9),\qquad |M|=720.         \tag{4}
$$

Every odd subgroup of $M$ has order at most nine.
It lies in $M_0$ and its order divides $45$. A subgroup
of order $15$ or $45$ has a normal five-group by Sylow
counting, contradicting the torus normalizer of order
ten. Hence every nonzero vector of $Q$ is fixed by
an involution of $M$, since an orbit with odd stabilizer
would already have at least eighty members, whereas
some vector in $E$ has even stabilizer.

Thus every orbit meets $E$, and by the signed
permutations there are exactly two, represented by
$a$ and $x$. The stabilizer of $x$ is $Y$ since
$C_G(x)$ normalizes $Q$. Its orbit has size $60$
or $12$. The latter would leave an orbit of size
$68$, which does not divide $720$. Hence
$$
     Y=A_4,\quad |x^M|=60,\quad |a^M|=20,\quad |C_M(a)|=36 .
                                                                  \tag{5}
$$

## 5. The single centralizer

Write $P=P_a$ in (2), so $P\cap Q=\langle a\rangle D$.
We have $|N_P(Q)|=3^5$. Indeed $N_{C_G(a)}(Q)$ has
order $81\cdot36$ by (5). Its image in
$C_G(a)/P=2.A_5$ normalizes the image of $Q$,
namely the cyclic group of order three generated by
the image of $b$. Its normalizer in $2.A_5$ has order
twelve. The full order twelve is attained because the
normalizer of $\langle b\rangle$ in the spare
$2.A_5$ preserves $E$ and hence $Q$. Put
$W=N_P(Q)$. Its action on $Q$ has order nine,
with kernel $\langle a\rangle D$.

By (2) we have $P'\le\langle a\rangle$. The commutator
therefore gives a pairing
$$
                D\times W/(\langle a\rangle D)
                     \ \longrightarrow\ \langle a\rangle .
                                                                  \tag{6}
$$
Its left kernel is invariant under $N_H(E)\cap C_H(a)$.
The latter contains a lift of a double transposition
inverting $b$ and interchanging the spare two letters.
Its square $t$ inverts $D$, so its action on $D$ is
irreducible. If the left kernel were all of $D$, the
order-nine action of $W$ in $M$ would fix the
$26$ nonzero vectors of $\langle a\rangle D$.
Only the twenty singles can have stabilizer order
divisible by nine by (5), a contradiction. Thus
(6) is nondegenerate on the left and, by the orders
and the injection into the dual, perfect.

It follows that the commutator form on $W/\langle a\rangle$
is nondegenerate. An element orthogonal to $D$ lies in
the image of $D$, and then orthogonality to $W$ kills it.
This abelian quotient has exponent three by nondegeneracy,
since all cubes are in the radical. For the whole of
$P/\langle a\rangle$ the form gives an orthogonal direct
decomposition into $W/\langle a\rangle$ and its
perpendicular subgroup. Indeed any functional on the
first summand comes from an element of that summand,
so multiplying by its inverse gives existence, and
nondegeneracy gives uniqueness.

The perpendicular subgroup is $b$-invariant since $b$
normalizes $W$. Its order is prime to three. Otherwise
$b$ has a nonzero fixed element on its subgroup killed by
three, by orbit counting. But the $b$-fixed subgroup of
$P/\langle a\rangle$ is exactly $\langle a\rangle D/\langle a\rangle$.
In fact $p\in P$ fixed modulo $\langle a\rangle$ has
$b^p=b a^j$ for some $j$. The class separation of §3
gives $j=0$, since $ba$ and $ba^{-1}$ are doubles.
Now $C_P(b)=P\cap C_G(E)=\langle a\rangle D$ by (2).
This proves the assertion even though the prime of $b$
is the characteristic of the fixed group.

Finally $P$ has class at most two. Its subgroup of order
prime to three is normal and centralizes the Sylow
$3$-subgroup. In particular it centralizes every member
of $\langle a\rangle D$. At least one nonidentity member
is a double by the count $26>20$, and its centralizer
has order $|Q|\cdot12=972$, with no odd prime other than
three. Hence $P=W$, and $P$ is extraspecial. It has
exponent three since $g^3\in\langle a\rangle$ for every
$g\in P$, whereas $g^t=g^{-1}a^j$ for some $j$, so $t$
both fixes and inverts the cube.

## 6. The Sylow order and coverage of the two classes

On $P/\langle a\rangle$ the action of $C_G(a)/P=2.A_5$
is faithful since $t$ inverts this nonzero space. A
nonidentity kernel would contain $t$ by simplicity of
$A_5$ and perfectness of its double cover. In the
$3$-group $R=P\langle b\rangle$ of order $3^6$ we
therefore have $Z(R)=\langle a\rangle$. Its normalizer
in $G$ normalizes that line, so has $3$-part exactly
$|R|$, as $C_G(a)$ already has that $3$-part and
inversion has order two. Thus $R$ is Sylow by normalizer
growth.

It remains to check the order-three elements in $R$.
On $P/\langle a\rangle$ the ten subgroups of order three
of $2.A_5$ each fix exactly a plane, by the fixed-space
calculation of §5. These planes intersect trivially in
pairs. Otherwise a nonzero vector would have a stabilizer
containing two different three-groups. Such a stabilizer
is odd since $t$ is the unique involution and acts as
minus one. But its order divides fifteen, and every odd
subgroup of $A_5$ has order at most five by the
five-group normalizer. Thus the ten planes cover all
$80$ nonzero vectors. Every element of $P$ is therefore
conjugate in $C_G(a)$ into $P\cap Q$, hence into $Q$.

For the remaining cosets $Pb$ and $Pb^{-1}$ it suffices
to examine $Pb$ by inversion. Put $\bar P=P/\langle a\rangle$.
In $\bar P$ the operator $b-1$ has rank two and
$(b-1)^3=0$. We claim $(b-1)^2=0$. The rank-two
possibilities in dimension four are two blocks of length
two or blocks of lengths three and one. In the latter
case the invariant alternating commutator form would
be degenerate. Indeed for a generator $w$ of a block of
length three, $(b-1)^2w$ pairs trivially with the
one-block and with $(b-1)\bar P$, by moving the operator
across to $(b^{-1}-1)^2$. It pairs trivially also with
$w$ since $(b-1)^2=b+b^{-1}+1$ is self-adjoint in
characteristic three. This is a contradiction.

Thus $[P,b]\langle a\rangle/\langle a\rangle$ is precisely
the image of $D$. For $g\in Pb$ its cube belongs to
$\langle a\rangle$ because the norm $1+b+b^2=(b-1)^2$
vanishes on $\bar P$. Its centralizer in $P$ projects
into the $b$-fixed plane. To determine the elements with
cube one, write their images modulo $\langle a\rangle$
as $v b$. In class two and exponent three the central
coordinate of the cube is a quadratic form on
$\bar P/D$, as follows. Use the coordinates
$(v,s)(w,r)=(v+w,s+r+\frac12[v,w])$
for the extraspecial group, identifying $a$ with $1$
in the center. These coordinates can be constructed
by giving $P$ the abelian sum $g+h=gh[g,h]^{-1/2}$,
then choosing a linear section. The action of $b$
can be taken linear on the first coordinate with no
central correction. In fact $b$ already fixes the
whole preimage of its fixed plane pointwise, so
the linear correction vanishes on the kernel of
$b-1$ and can be absorbed by changing the section
by a linear functional. Use the linear action
$v\mapsto b v$ for conjugation on the left. The cube
of $(v,s)b$ has central coordinate
$$
  \tfrac12\bigl([v,bv]+[v,b^2v]+[bv,b^2v]\bigr)
               =\tfrac12[v,(b-1)v].
$$
The last displayed expression descends to $\bar P/D$,
since $D$ here denotes its own image, the isotropic
kernel and image of $b-1$. Its polar form is
$[v,(b-1)w]$, nondegenerate because $b-1$ maps
the quotient bijectively to $D$ and is skew-adjoint.

## 7. The two-dimensional form

There is a short way to decide anisotropy without choosing
matrices for $2.A_5$. The group $W_0=P Q/Q$ is Sylow at
three in $M$, and identifies with $\bar P/D$ via conjugation.
For $w$ represented by $p\in P$ above $v$, the value
$[v,(b-1)v]$ is zero exactly when
$$
                   (w-1)^2 Q=0 .
$$
Indeed $[Q,p]\le\langle a\rangle D$. The second commutator
with $p$ vanishes on $\langle a\rangle D$, while on $b$ it
is the pairing of $v$ with $\pm(b-1)v$ in $\bar P$.
This vanishing test is invariant under $N_M(W_0)$.

Now $M_0=\mathrm{PSL}_2(9)$ has ten Sylow groups at
three, from its ten projective points. They are precisely
the Sylow groups at three of $M$. Thus
$|N_M(W_0)|=72$, and a Sylow group of order eight there
acts freely on the eight nonzero members of $W_0$.
Indeed a nontrivial stabilizer would supply an involution
whose centralizer in $M$ contained an element of order
three, contrary to (3) and conjugacy. The action is
therefore transitive, so vanishing at one nonzero vector
would mean vanishing everywhere, contrary to the
nondegenerate polarization. This proves anisotropy and
completes §6.

All order and module tests use the indicated centralizers
and quotients in the given table. The largest auxiliary
linear spaces have dimension four. The only low-rank
classification inputs are [III.8](../../RankTwo/08-four-recognition.tex),
[III.14](../../RankTwo/14-dihedral.tex) and the order formula
of [IV.1](../../FinalRank/01-fusion.tex). They are used on
simple components or minimal normal subgroups proved to
have the specified Sylow groups. Neither character values
of a proposed ambient group nor a tabulated order of that
group are used here.

## 8. Order nine and mixed counts

For the arithmetic use of this calculation the centralizers
contain the following numbers of elements. The entries
refer to the two classes at three and their union is the
entire set of order-three elements in the indicated row.
$$
\begin{array}{c|rrr}
      &a^G&x^G&\text{order nine}\\ \hline
 C_G(a)&182&600&4320\\
 C_G(x)&20&276&432
\end{array}
$$
In fact $P\cap Q=\langle a\rangle D$ has just the two
singles $a,a^{-1}$. To see this, the $P$-orbits of
$b,b^{-1}$ each have length nine by §5, are disjoint
by projection modulo $P$, and lie in $Q$ since $P$
normalizes $Q$. With $a,a^{-1}$ they already exhaust
the twenty singles there. Thus by §6 all elements of
$P-\langle a\rangle$ are doubles. The twenty cosets of
$P$ over elements of order three of $2.A_5$ each have
nine singles, eighteen doubles and $216$ elements of
order nine, by conjugation to $Pb$ and §§6–7. In particular
all the latter cube to $a$ or $a^{-1}$. This gives the
first row.

For the second row $C_G(x)/Q=A_4$ has eight elements
of order three. A coset over one of these has the form
$Qp$ with $p\in P$ after conjugation in $N_G(Q)$.
Indeed any order-three element of $M$ lies in a
conjugate of its Sylow subgroup $W_0$. Conjugation
in $N_G(Q)$ suffices since only the global classes
in that coset are being counted. In $Qp$ the order-three elements are exactly
$(Q\cap P)p$, all doubles, by the calculation of cubes
in §§6–7. The other $54$ elements have order nine.
This proves the second row.

There are exactly two classes of elements of order
nine in $G$, interchanged by inversion, with centralizers
of order $27$ isomorphic to $C_9\times C_3$. Indeed
every such element has a conjugate in $R=P\langle b\rangle$.
Its cube is conjugate to $a$, so we count the orbits
with cube $a$ under $C_G(a)$. Put $g=p b$ with
$p\in P$, $g^3=a$. Then $C_G(g)\le C_G(a)$.
Modulo $P$ the centralizer lies in the cyclic order-six
centralizer of the image of $b$. Its involution cannot
occur since $t$ negates the nonzero coordinate of $p$
in $P/(\langle a\rangle D)$, which conjugation by $P$
does not change. Inside $P$ the fixed subgroup projects
into $D$ and is the preimage of the line in $D$
orthogonal to $p$ by (6), since $b$ centralizes $D$.
Together with $g$ this gives the asserted centralizer.
Exactly $2160$ elements in $C_G(a)$ have cube $a$
by inversion, giving $2160/(29160/27)=2$ classes.

To check inversion use a lift $r$ of $(1\,2)(4\,5)$.
It inverts $a,b$ and preserves $P,Q$. On
$P/(\langle a\rangle D)$ it has square $t$, acting
as $-1$. Hence it preserves no line. The elements
$g$ and $(g^{-1})^r$ have cube $a$, both project to
$bP$, and the lines of their respective $p$-coordinates
are distinct. They cannot be conjugate by $C_G(a)$,
since a conjugator must project into that same cyclic
centralizer of order six, which acts on the coordinate
by at most sign. Thus the inverse belongs to the other
class.
