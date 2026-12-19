# Part VI, Chapters 1–10. Reading of the assembled reduction

## Scope and finding

I read the ten chapters in [the integrated order](../../Abelian/abelian-sylow.tex#L9-L18)
at revision `381ed33`. This is a mathematical author reading
within the project. The sources and statement numbers below refer
to that copy. My conclusion is that the argument proves
[Proposition 1.3](../../Abelian/01-reduction.tex#L103-L115) and
the independent [Theorem 5.1](../../Abelian/05-planes.tex#L5-L14)
with their stated hypotheses. I found no blocking defect in these
implications. The distinction between a quotient and the full
centralizer, the two separate descents and the extension of odd
actions are essential to this conclusion.

For the [title and abstract](../../Abelian/opening.tex#L5-L30)
these chapters supply elementarity, all the stated projective
alternatives, ascent at a local eight, and the reduction of the
remaining case to **actual** nonsoluble involution centralizers.
Their field group can still be nontrivial at this stage. The
recognition, occurrence and witness assertions of Theorems 1.1
and 1.2 continue past Chapter 10. I checked the handoff to
[the two final proofs](../T04/02-witness.tex#L115-L196).
The computations and recognition proofs in Chapters 11–31 are
outside this reading. The [earlier readings](../../Abelian/REVIEW.md)
and their old digests retain their original scope. This reading
does not give a release verdict or a formalization.

### Copies read

The [Part VI manifest](../../Abelian/SHA256SUMS) had SHA-256
`8224a02b8be30928088ed4ab67e3f05ecffa13c3025217b3bc544a5dc8bd2cbb`.
I compared all 142 entries to the file bytes. All matched.
For the ten chapters the SHA-256 list is

~~~text
3cdcacc912bf7eec158e27102e23bff570e429595fa5d241e1bd143299905674  01-reduction.tex
6faf032d6be02056ddcc44941d992e42c59a83c1ef93bd076ccd889168da1b70  02-eight.tex
0613e6b93fffc23d715848e035a67b2988156dc336db37ef9fda2f21cec9f79b  03-balance.tex
88fd45092cf07305291b8db2e6d2620604bfd2a9e0aef4a57842da76d8eed069  04-quadratic.tex
4340600aa6378a2a147b7dee92ccedc8160b0a8da378295d2ff44ad53352b16b  05-planes.tex
2565c76d45497762d159765d0e768b7a39cbbd9a556220660078dd6cb35d06a0  06-growth.tex
f4791a5876a02bf5e955c17064e8bfc84d4ebb99b7e852276649e84cedaa6284  07-rotations.tex
87a3ddb08569971ba01a67820bb644d5e3b4f9898e7ff5d5fb5df28c55e740b2  08-components.tex
25fba95983cd80ed09fc6d01d6a8dd63a8e8478f0c183b70a761fdde09f40cfc  09-kernels.tex
e10f6f167dd71829bb1cd234a4ab2d2eb944f469b0dd114c4797b620126c3dc2  10-separation.tex
~~~

I used the earlier proofs at the editions identified in the
[paper](../../Abelian/sources.tex#L7-L32) and the
[application register](../../Abelian/INPUTS.md).
The individual files cited below agree with their local editions'
digest lists. The links in this table point to the lists.

| Part | Revision cited by VI | SHA-256 prefix of local digest list |
| --- | --- | --- |
| [I](../../OddOrder/SHA256SUMS) | `0477c1ee77bc` | `5b56a70c2e8f` |
| [II](../../Embedding/SHA256SUMS) | `5c0b2df3c7a0` | `e88272002b2c` |
| [III](../../RankTwo/SHA256SUMS) | `cedc161063a0` | `5e2a6429ee54` |
| [IV](../../FinalRank/SHA256SUMS) | `6ff2c4420569` | `51bace2beed2` |
| [V](../../Double/SHA256SUMS) | `5a58fa3359f3` | `b50f0ce3b393` |

I checked the statements, conventions, needed proof constructions
and the actual applications. Each paper is a linked project proof.
No published classification or unpublished external theorem is needed
as a further premise here. This reading does not repeat the five
preceding volumes' proofs. There is no essential standalone numerical
computation for Chapters 1–10.

## 1. Induction, arithmetic and the first reduction

### Which assertions can be tested

[Chapter 1](../../Abelian/01-reduction.tex#L72-L130) must support
two inductions, with no recognition of an unknown smaller
nonsoluble eight. I checked them with
[I.1.2–4](../../OddOrder/01-arithmetic.tex#L86-L207) and
[I.1.6–7](../../OddOrder/01-arithmetic.tex#L318-L342).

* Fix a table of order $n$. For $D\triangleleft U\le G$ the
  three colors are outside $U$, in $U-D$, and in $D$. This gives
  at most $3^n$ pairs. Quotient representatives may be taken by
  least label with identity first. The inverse images of a nested
  pair of subgroups give another such pair, and the natural
  bijection respects products, Sylow subgroups, centralizers and
  the tested marks. In a section of order $h$ one can test all
  $2^h$ masks, all $h^h$ self maps and all $h^{h^2}$ product
  arrays. A strict series of distinct nested subgroups has at
  most $h$ strict changes. These bounds suffice also for the
  normal closures and terminal derived groups here.
* Test Proposition 1.3 on all simple entries up to each order and
  all abelian Sylow choices. Solubility uses the stationary derived
  series. The order of any proposed projective factor bounds its
  field size, so $q\le h$. Field operations can be tested on
  finite tables. A projective comparison, a marked direct product,
  an odd subgroup of a specified field group and a semidirect
  action are finite lists, with the multiplication equations and
  images of the chosen involution checked. This is enough to
  recognize the specified **shape** of every centralizer. The
  alternative at $d=3$ in this predicate neither names the
  ambient group nor asks for presentation derivations.
* Separately test Theorem 5.1 with a nonabelian simple section,
  a marked involution and an elementary Sylow eight in its
  nonsoluble centralizer. The conclusion tests each odd core.
  A failure at a smaller section can be pulled back to the
  original list. The sole descent, in Lemma 5.4, has smaller
  numerator. For the main induction the applications in Chapter 8
  have numerator inside a proper involution centralizer. The
  auxiliary groups of Chapters 4, 7 and 9 do not require either
  simple-section assertion.
* Finite operator groups, their subgroups, maps on them and the
  products of action targets are covered by the dependent finite
  products of I.1.4. For example a component in a table of order
  $h$ has at most $h^h$ automorphisms and there are at most
  $2^h$ candidate component masks. The same finite-list rule gives
  the choices of invariant Sylow subgroups, characteristic
  subgroups and tied maxima. The induction in Lemma 9.1 is
  on smaller odd groups with the same tested operator action,
  allowing quotient labels. Simultaneous diagonalization in
  Chapter 7 needs only a splitting extension for roots of unity
  of order dividing the order of the odd group involved.
  [I.3.1–2](../../OddOrder/03-characters.tex#L47-L66) and
  [the field construction](../../OddOrder/03-characters.tex#L153-L227)
  give dimension and norm computations and a degree bound by
  the order of the required roots. Chapter 4 first needs a
  single root of an irreducible factor of a characteristic
  polynomial of degree the matrix dimension, and then at most
  a quadratic extension. Nilpotency there gives a finite word
  bound as detailed below. None of these is an induction over
  arbitrary arithmetic proofs.

### Table labels and the deferred witness

The [indexed test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L462)
and its [signed case](../../../../releases/cfsg-v2.0.0/cfsg.tex#L525-L578)
are at edition `cfsg-v2.0.0`, revision `31167aac2188`, TeX
SHA-256 `5fa688dbc613ec707a868e1eac2103eddf3404f27fa057c6e906af57262eb594`.
For arbitrary table labels one first normalizes the identity.
For a passing input the identity is already zero and the original
$n^2$ entries remain the table, as in the last part of
[IV.22.4](../../FinalRank/22-catalogue.tex#L389-L405) and
[II.12.6](../../Embedding/12-recognition.tex#L226-L258).
The latter's predecessor-rank argument applies to the input
tests. The low-rank classification assertion of IV.22.4 would
not apply to arbitrary rank. Only its coding argument is used.

For a relabelling $\psi:X\to X'$ the first three tags compose a
map out of $X'$ with $\psi$. The signed tag takes generator images
back by $\psi^{-1}$ and uses words and transitions at $\psi(h)$
for $h\in X$. In particular the endpoint at a signed letter agrees
by multiplication and the empty word remains at the identity.
[The closing proof](../T04/02-witness.tex#L145-L196) has exactly
this direction. [V.1.5](../../Double/01-transfer.tex#L155-L179)
requires a fixed standard centralizer bound proved in arithmetic,
a tested marked hypothesis and a transportable conclusion. The
use announced at VI.1 lines 128–130 is deferred. The case
$\langle t\rangle\times\mathrm{PSL}_2(5)$ has order $120$ for the
centralizer, since the field group at five is trivial. No such
uniform constant is inferred at variable $q$, and this principle
is unnecessary for Proposition 1.3.

### Fusion, graph and soluble case

At [VI.1 lines 132–169](../../Abelian/01-reduction.tex#L132-L169)
[I.11.1–2](../../OddOrder/11-conclusion.tex#L9-L60) give
solubility of odd subgroups and even order for nonabelian simple
tables. Thus [II.1.8](../../Embedding/01-reduction.tex#L393-L396)
gives a four, also inside any simple factor later considered.
A subset of the abelian $P$ transported back into $P$ has its
image centralized by both Sylow groups. Matching them inside
that centralizer proves fusion control, also in overgroups of
$P$. The automizer is odd since the centralizer contains $P$.
Its action on $A$ is faithful by
[III.2.1](../../RankTwo/02-shapes.tex#L23-L41) even if the
exponent of $P$ is large. A global fixed involution contradicts
[III.1.18](../../RankTwo/01-isolation.tex#L903-L915). At $d=2$
the entire group has 2-rank two by Sylow conjugacy, so
[III.2.3](../../RankTwo/02-shapes.tex#L57-L65) makes $P$ a four
and [III.8.10](../../RankTwo/08-four-recognition.tex#L646-L654)
gives the first row with all its congruences.

For a 2-group on an odd group the parity argument applies to
an invariant coset, Sylow list or conjugator set, each of odd
size. Invariant extension follows by the strictly larger
normalizer in a larger $p$-group. To see the fixed Sylow claim,
extend a Sylow subgroup of the fixed group to an invariant one
and use fixed conjugacy. This works for each operator subgroup.
Hyperplane generation [I.2.16](../../OddOrder/02-solvable.tex#L748-L762)
requires rank at least two. Completion
[I.11.3](../../OddOrder/11-conclusion.tex#L64-L89) requires
rank at least three and all the fixed-group inclusions. Here
its lines are the individual involutions. Chapters 1, 3 and 9
use it at ranks at least three, exactly three, and at least
four, respectively.

In [Lemma 1.4](../../Abelian/01-reduction.tex#L171-L193)
Sylow conjugacy within $M$ puts the full centralizer of each of
its involutions there. The commuting component stays inside $M$
and cannot contain an entire ambient conjugacy class by simplicity.
[II.12.3](../../Embedding/12-recognition.tex#L119-L146) gives
a strongly embedded component stabilizer, which contains $H_x$
for its vertex $x$. By [II.12.1](../../Embedding/12-recognition.tex#L12-L33)
this stabilizer is soluble. In the [unitary](../../Embedding/02-models.tex#L172-L188)
and [Suzuki](../../Embedding/02-models.tex#L568-L590) root groups
the first coordinates $1,b$ give commutators with entries
$b+b^q$ and $b+b^\theta$ respectively. The relevant automorphisms
are nonidentity, so one can choose a nonzero commutator in each
case. Only the [projective translations](../../Embedding/02-models.tex#L122-L133)
remain. In [Lemma 1.5](../../Abelian/01-reduction.tex#L195-L218)
the soluble $X_x$ has Fitting group $O_2(X_x)\le P$, since
$O(X_x)=1$. The abelian $P$ centralizes this group, so
[I.2.9](../../OddOrder/02-solvable.tex#L362-L387) forces equality.
The image of $C_{U_y}(x)$ in $C_{X_x}(y)$ is normal there by
surjectivity of the intersection map. It commutes with the
normal Sylow group there and thus vanishes by the same Fitting
bound. Completion gives the odd $W$. Lifting the normalizer
by conjugacy in $U_xP$ gives $H_x=U_x N_{H_x}(P)$, so the
indicated proper normalizer contains every $H_x$. This finishes
the soluble case without a subsequent recognition theorem.

## 2. Ascent, the first simple quotient and the seven points

In [Lemma 2.1](../../Abelian/02-eight.tex#L10-L78) a square root
of $t$ would have order four in its centralizer, impossible.
At every step $i\ge1$ we have $E\le S_i$ and $|C_{S_i}(t)|=8$, so the conjugates
inside $S_i$ fill $t\Phi_i$ by the index. The inverse image of
the stabilizer of $t\Phi_i$ normalizes the previous group
$\Phi_i\langle t\rangle$, including at $i=1$ where that
normalizer is $H$. It has Sylow subgroup $S_i$. Thus the kernel
modulo $S_i$ is odd and the image group $D$ is even at a strict
step. The odd vector stabilizer containing a three-cycle has
order three since its order divides 24. Its orbits on the seven
points have lengths $1,3,3$. The $D$-orbit through $t_0$ is even,
so has length four. If it contained $B^\#$ the complementary
invariant triple would sum to $t_0$, a contradiction.

It follows that $|D|=12$ and its kernel on $B$ is the full
translation four, since it is nontrivial and invariant under
the rotation. $S_{i+1}/S_i$ maps isomorphically to this four.
The inverse image $V_i$ of $B$ is normal in $S_{i+1}$. The
square of any element modulo $V_i$ is in $\langle tV_i\rangle$.
A nontrivial one would give a square root of a conjugate of
$t$. This bounds $\Phi_{i+1}$ above by $V_i$, and $\Phi_i$
with the commutators of $t$ gives the reverse bound. To adjust
the rotation use Sylow conjugacy in the inverse image of the
translation four. A final $S_{i+1}$ factor can be discarded,
so one adjusts by the action kernel. The coset $t\Phi_i$ then
allows correction by $S_i$ to fix $t$ itself. Conjugation on
the translation four retains order three.

For [the final Sylow argument](../../Abelian/02-eight.tex#L80-L103)
only the coset product in
[I.2.18](../../OddOrder/02-solvable.tex#L893-L917) is needed.
The homomorphism to $S/V$ is defined because $S'\le V$.
Every two-cycle at $t$ telescopes to the identity, and if no
conjugate of $t$ lay in $V$ every fixed coset would give the
nonidentity element. There are oddly many fixed cosets. This
contradicts perfectness and requires no assumption of fusion
control by $S$. As all elements of $t\Phi$ are involutions, $t$
inverts $\Phi$, which is therefore abelian. A conjugate $b$
in $\Phi$ would be centralized by $\Phi\langle t\rangle$ of
order greater than eight for $j\ge3$. At $j=2$ the translation
action fixes the whole $V_1=\Phi$ in $S_1$ of exponent two,
so $S_2$ centralizes $b$. Otherwise $|C_S(b)|\le8$ makes
$b^S=b\Phi$ by comparison with the quotient of order eight.
The three nonzero cosets in the plane are all involutory
by rotation. Two such lifts with distinct nonzero images and
their product invert $\Phi$, forcing exponent at most two.
Then $V$ is elementary of order at least sixteen, impossible.

For [Lemma 2.2](../../Abelian/02-eight.tex#L120-L159), $U_t$ is
soluble by I.11.1. Transfer to the abelian Sylow eight of $X_t$
has value $t^{[X_t:E]}=t$ at its central involution. A linear
functional taking value one there splits it off. The remaining
factor $Y$ has trivial odd core, is nonsoluble, and has a Sylow
four. A nonidentity $O_2(Y)$ would leave a quotient of 2-part
at most two. This quotient has a normal odd complement by
[I.2.19](../../OddOrder/02-solvable.tex#L941-L955) if even, so
would be soluble in either case. Thus both cores vanish.

In the [minimal normal subgroup argument](../../Abelian/02-eight.tex#L107-L118)
distinct minimal normal images commute by their trivial intersections.
Their product is characteristic, and its center is trivial in
the nonabelian characteristically simple case. Each nonabelian
factor intersects the product of the others centrally, giving a
direct product. A proper nontrivial normal subgroup of one factor
would now be normal in the whole product. For $Y$ above only
one simple factor $S$ can occur since each requires a four.
Consequently $V\le S$, $[Y:S]$ is odd, and $C_Y(S)$ is normal
odd by $Z(S)=1$, so trivial. This gives a faithful map into
$\operatorname{Aut}(S)$ containing the inner group.

The use of III.8.10 here gives precisely $S=\mathrm{PSL}_2(q)$,
$q\ge5$ odd, $q\equiv3,5\bmod8$. I checked the subsequent
matrix facts against [III.4, projective line](../../RankTwo/04-tori.tex#L404-L430),
[III.8.1](../../RankTwo/08-four-recognition.tex#L14-L44) and
[III.8.3](../../RankTwo/08-four-recognition.tex#L148-L204).
The order is $q(q^2-1)/2$. The defining Sylow subgroups are
translations, the other odd Sylow subgroups cyclic. Distinct
eigenlines over the ground field or its quadratic extension
give tori of orders $(q-1)/2,(q+1)/2$, with a swap inverting
them. A nonidentity odd semisimple element has centralizer its
torus. The involutions form one class, each with a dihedral
centralizer of order $q-\epsilon$, $\epsilon=\pm1$ the residue
modulo four. The centralizer of a four in the projective linear
group is just the four. The determinant class and field projection
embed the outer group into a product of a group of order two
and the cyclic field group. The odd index of $S$ kills the
determinant class, and inner corrections put each represented
pure field automorphism into $Y$ itself. Thus the indicated
semidirect decomposition holds. The field degree is odd because
every even power of an odd prime is one modulo eight.

Abelian Sylow fusion supplies a three-cycle in $N_S(V)$.
Lifting it in $H_t$ and matching $E$ in $U_tE$ preserves its
action, giving ascent. In [the seven-point argument](../../Abelian/02-eight.tex#L163-L193)
the odd automizer divides 21. Its stabilizer at $t$ has order
three, and $t$ moves by III.1.18, so its order is 21. A Sylow
seven is normal by the Sylow count and transitive on the seven
nonzero vectors and on their seven planes. An element of order
three fixes its line and rotates its displacement plane.
The prime-field four exists because the prime has the same
residue modulo eight. At the prime three the direct calculation
gives the faithful order-12 action on four points, whose index
two image is the sign kernel. This handles the one prime-field
parameter outside the $q\ge5$ hypotheses above. Conjugating
the four to this choice preserves the inner group and leaves
the pure field transformations available.

Finally [Lemma 2.3](../../Abelian/02-eight.tex#L195-L211) uses
$H_t\le M<G$. The stabilizer at $t$ is already represented.
Movement of $t$ would give all seven centralizers inside $M$ by
conjugation, contradicting Lemma 1.4. Any commuting conjugate
can be put into $E$ in $H_t$, then compared by fusion in $M$.
So $t$ is isolated in $M$, the exact hypothesis of
[III.1.16](../../RankTwo/01-isolation.tex#L795-L810). This gives
$M=O(M)H_t$. The product $O(M)U_t$ is normal odd in this product,
and the reverse containment on fixed groups follows by
normality in $H_t$.

## 3. Balance without a quotient by a fixed group

In [Lemma 3.1](../../Abelian/03-balance.tex#L14-L54) minimality
of $B$ among characteristic subgroups outside $R$, and odd
solubility, give $B'\le K=B\cap R$ and a nontrivial primary
abelianization. If there were several primary
components their inverse images would all lie in $R$ and together
generate $B$. Thus $K$ is normal in $B$ and
$R$, and $B/K$ is a $p$-group. In the primary case $K\ne1$
by hypothesis, so $T=O_p(R)$ works by normalizer growth in
$BT$, whose intersection with $R$ is $T$. In the other case
a prime $\ell\ne p$ dividing $|B|$ divides $|K|$. For
$S\in\operatorname{Syl}_\ell(R)$, $S\cap B$ already has the
full $\ell$-part of $B$, so $S$ is nontrivial Sylow in $BS$.
Then $O_{\ell'}(BS)\le O_{\ell'}(B)\le K$ by projection and
minimality. [I.4.6](../../OddOrder/04-uniqueness.tex#L337-L344)
is applied to this odd soluble $BS$, with exactly the same
intersection $d(S)$ of largest abelian subgroups. The order
of the two factors can be reversed by normality of the core.
Every $B$-conjugate of $d(S)$ is therefore an $R$-conjugate,
and generation over all $S$ gives a characteristic nontrivial
subgroup with larger normalizer.

[Earlier finding VI-R1](../../Closure/PartVI/Findings.md#L5-L9)
matters at [Proposition 3.2](../../Abelian/03-balance.tex#L66-L114).
Put $D=O(M)$ with $H_t\le M<G$. The equality $C_D(t)=U_t$
does not exhibit a normal subgroup of $D$. The integrated proof
takes $Y=\pi_j(C_D(j))$ for $j\ne t$. Every $t$-fixed image
has a fixed representative in its odd fiber, hence in
$C_{U_t}(j)$, which has trivial image by balance. Thus $t$
is fixed-point-free on $Y$. The displacement map on $Y$ is
injective and hence bijective, forcing inversion on $Y$ and
commutativity. Inversion on the cyclic field projection is
also the identity there, so that odd projection vanishes.
The order-two coordinate vanishes by oddness. Therefore $Y\le S_j$.

The image of $H_t\cap H_j$ normalizes $Y$ and contains the
dihedral centralizer of the projection $u$ of $t$ to $V_j$.
A nontrivial defining-primary subgroup of the abelian $Y$
would force the four to preserve the unique point of some
translations. The triangular stabilizer has cyclic Sylow
2-subgroup, which excludes this. Otherwise any nontrivial
$Y$ determines a torus by a common eigenline pair. At five
the only possible odd torus has order three with normalizer
of order six. At $q\ge11$ the nontrivial odd rotations of
order $m=(q-\epsilon)/4$ at $u$ preserve the pair pointwise
by odd order. A nonidentity one has that torus as centralizer,
putting $u$ in it, contrary to inversion. Thus $Y=1$ in all
cases and $C_D(j)\le U_j$.

[The maximality step](../../Abelian/03-balance.tex#L116-L142)
uses I.11.3 on the eight and I.2.16 on $D$ to obtain
$O(M)\le W$ for every such $M$. If $U_t\ne1$, take the
maximal $H_t$-invariant $U_t\le R\le W$. Equality with $W$
would put $H_t,N_G(E)$ in its proper normalizer in violation
of Lemma 2.3. Every nonidentity characteristic prime-power
subgroup of $W$ has a fixed point group at some involution by
four generation, hence at $t$ by transitivity and preservation
of $W$. Lemma 3.1 now gives $T$. In $M=N_G(T)$ the image of
$N_W(T)$ modulo $O(M)$ is pointwise fixed by $t$. Lifting
there by parity gives representatives in $C_W(t)=U_t\le O(M)$.
Thus $R<N_W(T)\le O(M)\le W$, contradicting maximality.
The conclusion used in Chapter 5 is precisely its contrapositive.

## 4. Quadratic action and replacement

The [added simplicity proof](../../Abelian/04-quadratic.tex#L28-L46)
closes the point raised in the [earlier Chapter 4 reading](../T01/Review-01-04.md#L3-L9).
For every odd field size $a\ge5$ the upper and lower translations
generate projectively by elimination. A diagonal with a nonidentity
square multiplier exists since $(a-1)/2>1$. Its commutators
with each translation group fill that group. Thus the group is
perfect. It is faithful and doubly transitive with soluble point
stabilizer. Orbits of a nonidentity normal subgroup give a nontrivial
invariant partition unless transitive, so the quotient is an image
of a soluble stabilizer and is perfect, hence trivial. A normal
subgroup of a group between this $S$ and $S\rtimes\Gamma$ either
contains $S$ or centralizes it. Its centralizer is trivial inside
$\operatorname{Aut}(S)$. This proves the quotient condition needed
in Lemma 4.3. Elementary abelian Sylow 2-subgroups pass to sections
by Sylow intersection with normal subgroups, projection, and
conjugacy for an arbitrary subgroup.

In [Lemma 4.2](../../Abelian/04-quadratic.tex#L50-L93), if
$XYu=cu$ with $c\ne0$, then $w=Yu\ne0$, $Xu=Yw=0$ and
$Xw=cu$, proving independence. The two nontrivial transvections
on this plane have different unique fixed lines. Their image
has elementary abelian Sylow 2-subgroup by taking a section,
and the only involution in the special linear plane group
in odd characteristic is $-I$. Thus the projective image is
odd. It is generated by nontrivial projective unipotents and
is soluble by I.11.1. Its minimal nontrivial normal subgroup
has a unique fixed line in defining characteristic, or a common
eigenline pair otherwise. In the second case interchanging the
lines would invert a nontrivial odd ratio, impossible for
commuting projectivities. The whole odd group preserves the
pair pointwise. Either alternative contradicts the two different
fixed lines. If the dimension is $h$, this leaves $(XY)^h=0$
by the adjugate identity. Then $(YX)^{h+1}=0$, and every word
of length $2h+2$ vanishes by alternation. The nonunital algebra
has a finite basis among shorter words with positive length.
Adding one gives a group of $p$-power order by a finite inverse
series. This justifies the uniform operator test.

For [Lemma 4.3](../../Abelian/04-quadratic.tex#L97-L155), pass
to the quotient by the $p$-core. The soluble radical $D$ there
has Fitting group $F$ of order prime to $p$. For $b\in F$
the element $[x,b]$ lies in $F$ and in the $p$-group generated
by $x,x^b$. It vanishes. Thus $[x,D]\le C_D(F)\le F$ by
I.2.9 and the same test applies again. If $x\in D$, it now
belongs to the characteristic $p$-part of $Z(D)$ and vanishes.
In the other case a nontrivial power of its image in the simple
factor would have pairwise commuting conjugates, since **every**
odd Sylow subgroup of the simple factor is abelian by the
projective facts above. This contradicts simplicity. The
projection to the field group therefore has the full order
$e=p^j>1$ of the image, with $p$ odd.

For the semilinear representative $T$, $T^e$ is scalar and
commutation forces that scalar into the fixed field. Surjective
norm permits rescaling. The sums of the $T^i(\lambda u)$ for
$i<e$ then span since any annihilating functional vanishes on
$u$ by independence of the distinct Frobenius monomials of
degree below the field size. This proof does not divide by $e$.
In a fixed basis the simple projective group is preserved under
the coordinate change. If the field characteristic differs from
$p$, a moved translation gives a nontrivial commutator of order
prime to $p$. Otherwise use a diagonal ratio of order $(a-1)/2$,
which exceeds $a_0-1$ for $a=a_0^e$, $e\ge3$. Its commutator
has the same forbidden property.

In [Theorem 4.1](../../Abelian/04-quadratic.tex#L160-L199) the
action on $B/\Phi(B)$ is a quotient of the group in the theorem.
A member of an abelian subgroup normalized by $B$ induces a
quadratic operator, necessarily a $p$-element in this image.
Lemmas 4.2–3 apply to that operator and all its conjugates.
The intervening kernel is a $p$-group by
[I.2.4](../../OddOrder/02-solvable.tex#L185-L209), so the
abelian subgroup lies in $K_B$. For $Q=O_p(H)$ the centralizer
condition implies $K_Q=Q$. If the core $U$ of $d(P)$ is proper
there, a central line in $d(P)/U$ under $P/U$ gives $X$, abelian
and normalized by $Q$, hence in $Q$. With $B$ its normal closure
we have $[B,Q]\le U$ and $[U,B]=1$ by conjugating the original
relations. Thus $B\triangleleft P$, $B'\le Z(B)\cap d(P)$,
$B\nleq d(P)$ and $p$ is odd. These are precisely the hypotheses
of [I.4.5](../../OddOrder/04-uniqueness.tex#L280-L288). It gives
a largest abelian subgroup $A$ missing $B$ and normalized by it.
Now $A\le T=P\cap K_B$ and $d(P)\le d(T)\le A$, by equality of
largest abelian orders. As $T$ is Sylow in $K_B$, conjugacy gives
$H=K_BN_H(T)$ and $K_B=C_H(B)T$. Every conjugate of $X$ lies
in $d(T)$, impossible.

For [Corollary 4.4](../../Abelian/04-quadratic.tex#L201-L236)
$Y$ maps isomorphically modulo $K$ since $|K|$ is prime to $p$.
The inverse image $K d(Y)$ is normal, and its Sylow subgroups
are $K$-conjugate. Among these the ones normalized by $P$
form a single $C_K(P)$-orbit. The conjugator set in $K$ is a
nonempty coset of order prime to $p$ stable under $P$, so has
a fixed member. This orbit has odd size if $K$ is odd. It is
$E$-stable because $E$ preserves $K,P$ and takes $Y$ to another
Sylow subgroup, with $K d(Y)$ unchanged by normality. This yields
$E$-invariance of **$d(Y)$** while keeping $P\le Y$. Requiring
$Y$ itself invariant would invalidate the application.

## 5. Failure of balance and the seven marks

### The three maps

At [VI.5 lines 19–57](../../Abelian/05-planes.tex#L19-L57),
$E=\langle i\rangle\times V_i$ in the chosen coordinates and
$F=\langle i,j\rangle$. The projection of $j$ to $V_i$ is
nontrivial. The torus normalizer for it has order $4m$ with
$m=(q-\epsilon)/4$ odd. The complement of its odd rotations
in that normalizer is a four. The prime-field choice makes
$\Gamma_i$ centralize $E$, and the involutions outside $F$
invert the odd rotations. Thus the preimage of
$T_{i,F}\rtimes\Gamma_i$ is odd normal of index eight, giving
exactly $A_F$ in (5.1).

For Lemma 5.2 an odd $V_i$-stable linear intersection in $S_i$
has a minimal nontrivial $V_i$-invariant normal subgroup if
nontrivial. Solubility makes this elementary abelian by taking
its derived, primary and prime-exponent characteristic subgroups.
As in Chapter 3 a defining-characteristic subgroup would force
a fixed point for $V_i$ with cyclic Sylow stabilizer. Otherwise
the common eigenline pair is preserved by the whole intersection,
pointwise by oddness. Its stabilizer in $V_i$ fixing both lines
has order two, since the pointwise group is cyclic. The unique
involution there determines the pair and the corresponding
plane. This also shows why a rotation preserving the intersection
forces it to vanish.

By [the failure calculation](../../Abelian/05-planes.tex#L61-L84),
$\pi_j(C_{U_i}(j))$ is a nontrivial odd normal subgroup of the
projected plane centralizer. With trivial field projection it
meets the odd torus nontrivially. With nontrivial projection one
may take a power giving the $s$-power action on the field for
$q=s^e$, $e\ge3$ odd. The possible exponents on the torus are
$\pm s$ by III.8.3. Since $(s^3-1)/4>s+1$ even at $s=3$, neither
fixes all odd rotations. Commutators therefore give the needed
nontrivial intersection. This argument permits a prime $p$
dividing both $m$ and the field degree.

In [Lemma 5.3](../../Abelian/05-planes.tex#L86-L128) the image of
the invariant Sylow $p$-group $P$ contains the entire $p$-part
of the normal cyclic torus. All $v\in E-F$ give the same action.
Their displacements project into the torus and cover its $p$-part
by inversion, with no assertion of trivial field projection on
$P$ itself. The normal odd group $C_{U_i}(j)$ is $U_i\cap A_F$.
Sylow intersection and projection give the nontrivial linear
image of $[P\cap U_i,v]$ at $j$. The three kernels on $P^*=[P,v]$
have equal indices and the first two differ. The plane rotation
can be corrected inside $C_{A_F}(E)$ by the invariant Sylow
argument of Chapter 1. It still rotates the three points and
preserves $P^*$, so the three kernels all differ. Thus $P^*$
cannot be cyclic. For every ordered pair the first kernel has
a nontrivial image on the second side, necessarily linear.
Commuting such an element once more with $v$ preserves nontriviality
there. Transport around the seven planes and invariant Sylow
conjugacy yield the one common prime with the required witnesses.

### The smaller simple quotient

The [two observations](../../Abelian/05-planes.tex#L130-L168)
do not require the transitive action to be inner. With $O(L)=1$
and an elementary Sylow $B$ of order four or eight, a nontrivial
$O_2(L)$ contains an orbit and therefore equals $B$. Then
$C_L(B)$ has central Sylow $B$, and its characteristic odd
complement vanishes. If both cores vanish, two nonabelian simple
factors even across distinct minimal normal subgroups would
require 2-part at least sixteen by the rank bound. Hence there
is one characteristic simple subgroup. Its intersection with
$B$ is nontrivial by evenness and Sylow intersection, hence
all of $B$ by transitivity. Its centralizer is normal odd,
so trivial.

For $W=\pi_i(C_M(i))$, $L=W\cap S_i$ contains $V_i$. The
external rotation from $N_W(E)$ excludes $O(L)\ne1$ by
Lemma 5.2. A nontrivial odd torus element in $L$ centralizes
one member of $V_i^\#$. If $V_i$ were normal it would centralize
all of $V_i$, impossible. Thus $J\triangleleft W$ is the simple
subgroup of $L$ just proved to exist. In $W_0$ complementary to
$\langle i\rangle$ the centralizer of $J$ is normal odd because
$J$ contains a Sylow four. Conversely any odd normal subgroup
centralizes $J$. Passing to the quotient by this centralizer gives
the projective shape with possible odd field group by III.8.10
and III.8.3.

In [Lemma 5.4](../../Abelian/05-planes.tex#L169-L205),
$EP\le M<G$ and the assumed full action give the needed
rotation at every $i\in F^\#$. The normal odd subgroup
$C_{O(M)}(i)$ has trivial projected intersection with $S_i$
by Lemma 5.2. If $E$ were normal in $X=M/O(M)$, its image
would be self-centralizing. Mutual normalization would make
the odd image of $P$ centralize it and vanish, contrary to the
nontrivial linear image of $P^*$. The eight version of the
first observation therefore gives $J_0\triangleleft X$ simple,
containing the eight, of odd index.

Both maps from $C_M(i)$ onto $C_X(i)$ and $W$ have odd
kernels. The first is onto by matching the lifts inside the
odd extension of $\langle i\rangle$. For either map the
inverse image of the odd core is the odd core. This identifies
the two odd-core quotients, so $C_X(i)$ has a nonsoluble
projective factor. Its subgroup $C_{J_0}(i)$ is normal of odd
index, and its image contains the perfect factor since the
quotient is soluble. Its Sylow subgroup is the eight. Choose
the preceding witness in $[P\cap U_i,v]$ with nonzero linear
image at $j$. It is in $U_i\cap M$, so maps into $O(C_X(i))$.
It survives modulo $O(M)$ by the exclusion at $j$. In $X$ it
belongs to $J_0$ by the commutator with $v\in J_0$. Hence
$O(C_{J_0}(i))\ne1$. This is a genuine failure of Theorem 5.1
on $J_0$ with numerator inside $M<G$, contradicting the
separate minimal choice in Chapter 5. It does not assume the
answer to Proposition 1.3 on that section.

### The marks and the remaining stabilizer

For [VI.5 lines 207–243](../../Abelian/05-planes.tex#L207-L243)
a mark at $i$ for a plane $L$ has an actual witness in $C_B(L)$
by parity in the fiber of the action of $L$ on $C_B(i)$.
The torus is centralized by $L$. Conversely nontrivial linear
image of such a fixed element forces that plane by the unique
involution of the four determining the torus. Choose $h\in F^\#$
and extend inside $U_hP$, then maximally among $E$-invariant
$p$-subgroups. The first extension ensures $Q\cap U_h$ is
Sylow in $U_h$. Its fixed groups at $u\notin F$ give all
the marks $\langle h,u\rangle$ by the common-prime result.
The three marks on $F$ already come from $P$.

Every other plane meets $F$ at a point marked $F$. Thus the
pattern singles out $F$ and then $h$. Its stabilizer is trivial
in the group of order 21. Therefore $E$ is central in its
normalizer within $N_G(Q)$, and I.2.19 gives a normal odd
complement. Invariant extension in that complement and the
maximal choice of $Q$ make $Q$ Sylow there and hence in
$N_G(Q)$. Normalizer growth then makes it Sylow in $G$.
It strictly contains $P$ since an outside witness in $P$
would be $E$-fixed and have odd nonzero image centralizing
$V_u$ in $S_u$. To transport the pattern first conjugate one
Sylow $p$-subgroup to the other and then match the eights
inside the latter's normalizer.

In [Lemma 5.5](../../Abelian/05-planes.tex#L245-L276) the
remaining normalizer action has order three and fixes the
outside point $v$. Its isolation in $M$ follows by fusion,
so III.1.16 gives $[P,v]\le O(M)$. An invariant Sylow $Y$
inside $M$ would have $Y\cap O(M)$ invariant Sylow there.
Taking $F$-fixed groups and using the nontrivial images of
$[P,v]$ forces all three marks of $F$ on $Y$, even if
$P\nleq Y$. Choose $u$ off $F$ avoiding $v,hv$. Then
$v\notin\langle h,u\rangle$, so commuting the witness with
$v$ keeps its nonzero linear image by inversion and places it
in $O(M)$. Rotating gives a witness through a different
$h'\in F^\#$, again seen in the fixed Sylow subgroup for
the rotated plane. This contradicts the transported pattern.

## 6. Growth of a normalizer

For [the choice of $N$](../../Abelian/06-growth.tex#L3-L38),
$N_G(P)$ is proper by simplicity and $1\ne P$ of odd order.
It is a candidate since the rotation can be adjusted by
$C_{A_F}(E)$. It contains $N_Q(P)>P$, so $|N|_p\ge p|P|$.
In $X=N/O(N)$ the point $v$ is central by Lemma 5.5. The
coset transfer to the abelian Sylow eight followed by projection
to $E/F$ is nonzero at $v$ by odd index and trivial on $F$
since the rotation supplies all its displacements. This gives
$X=\langle v\rangle\times X_0$ with $F$ Sylow in $X_0$,
still admitting the rotation. The first observation of Chapter 5
applies. In the normal-four case the automizer in $X_0$ has
odd order, embeds into the group of order six and contains a
rotation, hence has order three. Otherwise the projective
description is justified as in Lemma 2.2.

For [Lemma 6.1](../../Abelian/06-growth.tex#L40-L71) let
$K=O_{p'}(O(N))$. In $\widetilde N=N/K$ the odd core $O_0$
has trivial $p'$-core by inverse images. Its Fitting group is
$D=O_p(\widetilde N)=O_p(O_0)$ by characteristicity. I.2.9
gives $R\cap O_0=Z(D)$ for $R=C_{\widetilde N}(D)$. In
particular $[R,O_0]\le Z(D)$. For an involution of $R$ each
of its displacements on $O_0$ is fixed, inverted and odd,
hence trivial. If $R\nleq D$ it has even order by normality.
It then meets $\widetilde E$ nontrivially and invariantly
under the rotation. It cannot contain $\tilde v$, as $v$
inverts its individual displacements and their images lie in
$O_0$ while $P^*$ injects modulo $K$. Thus the invariant
intersection contains $\widetilde F$, which centralizes $O_0$.

I checked both contradictions in
[VI.6 lines 73–120](../../Abelian/06-growth.tex#L73-L120).

1. In the projective case the normal closure $J$ of
   $\widetilde F$ centralizes $O_0$ and maps **onto $S$**
   because $S$ is simple normal and contains $F$. Lift a
   rotation from $S$ in $J$. The intersection
   $\widetilde E O_0\cap\widetilde E J$ equals
   $\widetilde E(O_0\cap J)$. Indeed the projection of an
   element of $J\cap\widetilde E O_0$ belongs to
   $S\cap E=F$, whose lifts in $\widetilde E$ already lie
   in $J$. The two copies of $\widetilde E$ lie in this
   intersection so conjugacy corrects by $O_0\cap J$, retaining
   centralization of $O_0$. After a second correction through
   $K$ the lift normalizes $E$ and acts trivially on the image
   of $P^*$. The two copies of $P^*$ are Sylow in $KP^*$.
   Conjugators between them in $K$ form a nonempty odd
   $E$-stable set. Correction by a fixed conjugator gives
   pointwise centralization since $K\cap P^*=1$. Such a
   rotation cannot cycle three distinct kernels in $P^*$.
2. If $E$ is normal self-centralizing in $X$, every invariant
   $p$-subgroup of $N$ maps trivially there by mutual
   normalization. Its image in $\widetilde N$ centralizes
   $\widetilde F$ and it is normalized by $F$ before projection.
   Injectivity gives actual centralization. Extend $P$ to an
   invariant Sylow in $O(N)$. This extension still centralizes
   $F$ and hence equals $P$, Sylow in $C_G(F)$. The bounds
   $p|P|\le|N|_p\le3|P|$ give $p=3$ with equality. The tie
   convention now forces $N=N_G(P)$ since the latter already
   contains $N_Q(P)>P$. This exhibits an invariant $p$-group
   larger than $P$ inside $N$, impossible.

At [the last step](../../Abelian/06-growth.tex#L124-L173)
the quotient of $\widetilde N$ by its soluble radical in
the projective case is precisely $X_0$. The preimage of
$\langle v\rangle$ is soluble and $X_0$ has no nonidentity
normal soluble subgroup by its faithful simple core. In the
other case $\widetilde N$ is soluble. Its Sylow 2-subgroups
are elementary, and Lemma 6.1 supplies the centralizer
hypothesis of Theorem 4.1. For $Y\in\operatorname{Syl}_p(N)$
through $P$, Corollary 4.4 makes $T=d(Y)$ invariant while
keeping $P\le Y$. An odd-kernel adjustment in $KT$ preserves
the rotation on $E$ and normalizes $T$. In particular
$EP\le M=N_G(T)$ since $P$ normalizes $T$ by characteristicity
in $Y$. This is a proper candidate as $1\ne Z(Y)\le T$.
It contains $N_G(Y)$, so maximality forces $Y$ to be Sylow
in $G$. Conjugacy with $Q$ supplies an eight normalizing $Y$.
Conjugate that eight to $E$ **inside $M$**, carrying $Y$ along.
The resulting invariant Sylow subgroup contradicts Lemma 5.5.
This proves Theorem 5.1 without assuming $Y$ invariant at the
start or invoking the later recognition.

## 7. Odd linear groups

The [scope clarification](../T02/Review-05-07.md#L55-L57) is
present in [Lemma 7.1](../../Abelian/07-rotations.tex#L19-L60).
Here $r\ge1$, $K=\mathbf F_2[D]$ and $d=[K:\mathbf F_2]$
are defined before the temporary nonabelian $p$-group assumption.
For each abelian normal subgroup averaging gives complete
reducibility, and an isotypic decomposition cannot have two
summands by transitivity on nonzero vectors. On copies of a
single irreducible module a nonzero element of the commutative
operator algebra acts invertibly, so the algebra is a field.
This includes $D=1$, $K=\mathbf F_2$.

Take $D$ maximal abelian normal and $C=C_L(D)$. Every abelian
characteristic subgroup of $C$ lies in $D$ by applying maximality
to its product with $D$. A nonabelian Sylow $p$-subgroup $P$ of
the nilpotent Fitting group of $C$ is characteristic in $C$.
Then $Z=Z(P)$ is cyclic and lies in $D$, and $W/Z$ formed from
the elements killed by $p$ in $Z(P/Z)$ is nonzero. We have
$Z(W)=Z$ since $Z(W)$ is characteristic in $C$ and hence central
in $P$. The alternating commutator pairing on $W/Z$ is therefore
nondegenerate with values in the order-$p$ scalars. In particular
$d\ge2$ in this branch and $\dim(W/Z)=2a$, $a\ge1$.

For [the eigenvalue bounds](../../Abelian/07-rotations.tex#L62-L105)
commuting with $D$ gives $K$-linearity. Over a finite splitting
extension a simultaneous weight for the inverse image of a
maximal isotropic $a$-space has stabilizer that inverse image.
Indeed outside it the form gives a nonidentity central scalar
on conjugating some member, changing the weight. The $p^a$
distinct weight spaces give $r\ge d p^a$. The $p$-th power
map to $Z/Z^p$ is linear by class two and oddness, since the
commutator exponent is $p$. Its kernel has a nonzero entry.
Correcting the lift gives $w$ of order $p$ outside $Z$.
Conjugation by $W$ multiplies $w$ by all $p$ scalar roots
of unity, already in $K$, so the eigenspaces have equal
binary dimension $r/p$. On any line of $W/Z$ meeting the
class, its members in the class differ from nonzero powers
of one lift by scalars, so their fixed spaces occur among
these $p$ eigenspaces. Since $W,Z$ are normal in $L$,
transitivity covers all nonzero vectors this way. Dividing
by $2^{r/p}-1$ gives an upper bound
$p(p^{2a}-1)/(p-1)<3p^{2a}/2$. The geometric sum is greater
than $2^{r-r/p}\ge4^{p^{a-1}(p-1)}$. At $a=1,p=3$ the latter
is $16>27/2$, and the two growth comparisons in the text
prove strictness for all the required integer pairs.

It follows that the Fitting group of $C$ lies in $D\le Z(C)$.
The soluble group $C$ satisfies I.2.9, giving $C=D$.
The action on $K$ then gives $|L|\le d(2^d-1)$, impossible
for $d\mid r$, $d<r$. Thus the action is semilinear on the
one-dimensional space over $K$. An element projecting to a
field automorphism of order $e>1$ has $e$-th power in the
scalars fixed by that automorphism, hence has order at most
$e(2^{r/e}-1)<2^r-1$. This proves the [full-cycle consequence](../../Abelian/07-rotations.tex#L107-L120).

In [Theorem 7.2](../../Abelian/07-rotations.tex#L124-L162)
the sum $T=V+W$ equals the displacement under the generated
group $Y$, and averaging gives a fixed complement. In the
commuting case a nonzero mutual displacement is invariant
under both rotations and forces equality of moving spaces.
Then the fixed spaces equal the common complement by dimension.
For noncommuting rotations decompose $T$ completely reducibly.
A generator can move only one summand by irreducibility of its
own displacement space. Distinct choices force commutation,
and $T$ has no fixed summand, proving irreducibility. When
$V\cap W\ne0$ the shared orbit meets the moved vectors of
every coset of $V$, since each has at least two members of
$W$ and exactly one vector fixed by the rotation on $V$.
Any other orbit would span a proper fixed space.

For [disjoint spaces](../../Abelian/07-rotations.tex#L164-L219)
both graph maps are nonzero or one space would be invariant.
With larger size $k\ge8$ a map $M$ of rank at least two
leaves $3k/4-1>k/2$ neighbors in every row. At rank one
a row outside its image meets every row's neighborhood
because it misses only one column and each row has at least
$k/2-1$ neighbors. Each column has at least one neighbor.
This connects the row and column orbits, which cover all
nonzero vectors. At $k=4$ an irreducible odd group in
dimension four is abelian by the isotypic argument. A
nontrivial abelian normal subgroup exists by I.11.1, its
isotypic pieces have equal dimension and odd number dividing
four, and the scalar field has degree two or four. Its Galois
group has 2-power order. In dimension two over $\mathbf F_4$
the odd order divides 45. A Sylow five, if present, is
normal by the Sylow count, central by oddness, and its
irreducible operator has cyclic centralizer. Otherwise the
order divides nine. All these cases exclude noncommutation.

Now apply Lemma 7.1. A rotation fixing a nonzero vector acts as a
field map in that basis. With both moving dimensions below
$r=\dim T$ the larger $s$ satisfies $2^s-1\mid r\le2s$,
forcing $s=2,r=3$. If one is full, the smaller $j$ satisfies
$r-j=r/(2^j-1)$ and $2^j-1\le r$, again forcing $j=2,r=3$.
Two full rotations commute. The noncommuting subgroup of the
group of order 21 is thus the full group. This argument has
no recognition input.

## 8. From each quotient to a common list of simple factors

### The pointwise stabilizers

[VI.8.1](../../Abelian/08-components.tex#L15-L100) asks for a
strictly smaller nonabelian simple section. I used only the
three conclusions of VI.1.3 there.

* At rank two the field degree is odd by the residues of $q$,
  and the field quotient in [III.8.3](../../RankTwo/08-four-recognition.tex#L148-L204)
  thus sees no element of 2-power order. The four centralizes
  only itself in the projective linear group. Involutions in
  the four are fused by its normalizer in the simple group,
  giving the rotation. The involution centralizer in the simple
  group is dihedral.
* On the binary projective line the translations form both
  a Sylow group and the centralizer of a specified involution.
  The Sylow groups index the points. The permutation induced
  on them by an automorphism determines it, by conjugating
  the faithful action of each group element. A permutation
  commuting with the translations preserves their single fixed
  point and is determined by the image of zero on the other
  orbit. This gives exactly the translations themselves.
* In the unresolved eight write $H=C_J(u)$ and
  $D=C_J(V)=V\times\Gamma$. This equality uses the **actual**
  shape of $H$ in the induction conclusion and the prime-field
  four in $S$. The odd factor is characteristic in $D$.
  The group $N/D$, $N=N_J(V)$, of order 21 is nonabelian since
  the centralizer of a seven-cycle on seven letters has order
  seven. Its derived group has order seven. That group acts
  trivially on $\Gamma$ since $\operatorname{Aut}(\Gamma)$
  is abelian. A representative of a three-cycle in $H\cap N$
  over the prime field centralizes $\Gamma$ as well. Thus $N$
  centralizes $\Gamma$.

  For $\alpha$ fixing $H$ pointwise, $d_n=n^{-1}\alpha(n)$
  lies in $D$ because the actions on $V$ coincide. In
  $d_{nm}=d_n^m d_m$ the odd projection is now a homomorphism
  on $N/D$, zero at the three-cycle, hence zero. For the
  remaining right affine action on $V$ sum the orbit of any
  point. Its cardinality is odd, so the sum $v$ is fixed.
  This gives $d_n=(v^n)^{-1}v$, or $\alpha(n)=v^{-1}nv$.
  Since $\alpha$ fixes the chosen three-cycle, $v\in\langle u\rangle$.
  Correct by this conjugation. Both $H,N$ are now fixed
  pointwise. They contain or supply all involution centralizers
  at $V$ by transitivity, so generate by VI.1.4 since $H$ is
  nonsoluble. Conversely conjugation by $u$ does fix $H$.

  A 2-element fixing $V$ preserves $H$ and its terminal derived
  group $S$. Its restriction to $S$ can be corrected by
  $V\cap S$ by the first case. Fixing $u,S$ then forces a
  change of a field element to differ by a member of
  $C_H(S)=\langle u\rangle$, since the field group injects
  into the outer group by III.8.3. Odd order forces no
  change. The just proved pointwise assertion applies.
  Thus all 2-elements in the pointwise stabilizer of $V$
  lie in $V$. This gives the claimed 2-part and normality.

### The terminal product and rank three

In [VI.8.2](../../Abelian/08-components.tex#L104-L165) the group
$X=X_x$ has trivial odd core. Here $D=O_2(X)$ is abelian and
$Y=C_X(D)$ is normal in $X$ and contains $P$. By characteristic
subgroups $O_2(Y)=D$, $O(Y)=1$. The preimage argument for
$O_2(Y/D)$ is immediate. A normal odd subgroup of $Y/D$ has
inverse image with central Sylow subgroup $D$. Its odd complement
by I.2.19 is characteristic and normal in $Y$, hence trivial.
Thus the minimal normal subgroups of $Y/D$ are products of
nonabelian simple groups, by the finite minimal normal argument
of Chapter 2 and solubility of odd groups. Their product has
trivial centralizer, since a nonidentity normal centralizer
contains a minimal normal subgroup, impossible in this
centerless product. This also handles the trivial quotient.

Transfer from $Y$ to the abelian Sylow group $P$ takes $d\in D$
to $d^{[Y:P]}$ because $d$ is central. The exponent is odd,
so $Y'\cap D=1$. The derived subgroup of the preimage of each
simple factor therefore maps isomorphically onto it. The
preimage is the direct product of this lift and $D$.
Commutators between lifts lie in $Y'\cap D$, so vanish. The
lifts are permuted by $X$, using uniqueness and the description
of the simple factors as minimal normals of their direct product.

Write $E$ for the lifted product. For each lift $J$ we have
$J\triangleleft E\triangleleft X$. Sylow intersection down this
chain gives $V_J=P\cap J\in\operatorname{Syl}_2(J)$. It is
nontrivial by I.11.1 and abelian. Every member of $P$ fixes
$V_J$ and thus preserves the factor. Since $H_x<G$, VI.8.1
applies and each action is inner by a member of $V_J$. One
can make all these corrections simultaneously. The residue
lies in $C_Y(E)=D$. This proves $P=D\times\prod V_J$.
Thus $DE$ is normal of odd index, $X=DE N_X(P)$, and
$X/E$ is soluble by the abelian image of $D$ and I.11.1.
Perfectness of $E$ gives $E=X^{(\infty)}$.

For $d=3$ and nonsoluble $H_x$ at least one simple factor
exists. Each requires rank at least two and $x\in D^\#$.
There is one factor with elementary Sylow four and $D$ has
rank one. If $P$ were not elementary, $P^2\cap A$ would
then have a unique nonidentity member, a forbidden global
fixed point by III.1.18. This gives precisely the eight
required by Chapters 2–5. The next argument uses $d\ge4$.

### Common comparisons and lifts over triples

In [the comparison](../../Abelian/08-components.tex#L169-L231)
the splitting and $Z(J)=1$ give $A=V\oplus B$ for each
component. The indicated rotation in $J$ normalizes $P$ by
the same splitting and adjusts on lifting by $U_x$. For a
simultaneous fixed group, lift the element that centralizes
the images of the points. The given elementary subgroup
and its conjugate are Sylow in its preimage modulo the odd
kernel. The Sylow conjugator can be taken in that kernel,
and then fixes the desired identification pointwise by
injectivity on the elementary subgroup. This proves the
claimed surjections. The odd cores of the targets pull back
to the odd core of the common centralizer.

For $E=\prod J$ the displayed equality on
[lines 207–212](../../Abelian/08-components.tex#L207-L212)
is exactly $C_{X_x}(y)\cap E=\prod C_J(u_J)$ because $y$
acts on each component by its own projection. The quotient
embeds in $X_x/E$. Intersecting with $DE$ instead would
retain the extra factor $D$. The [earlier concern](../T03/Review-08-10.md#L36-L44)
is therefore resolved in this copy. In a nonsoluble eight
a single nontrivial projection retains the simple factor
on the complementary plane to its line, so adds the line
to $B$. A second independent projection acts nontrivially
on the plane's group by an inner involution and leaves only
a soluble centralizer. All other nontrivial projections
already have soluble centralizers.

The terminal product centralizes the odd core since both are
normal and their intersection is trivial. Thus the images
of the retained factors are faithful. If a member of $A$
acts trivially after passage to the quotient its commutators
in a retained factor lie in the trivial intersection. If
instead it belongs to that factor modulo the odd core, its
commuting odd coordinate has square one and so vanishes.
This checks both spaces of the pair after passage to the
common quotient.

For a maximal pair and $y\in B^\#$ the full factor at the
defining point survives comparison. If the other side gave
an internal factor, the containing component would strictly
enlarge the moving space and shrink the fixed space. This
is excluded. At a triple in $B^\#$, take the terminal derived
subgroup over the common simple factor after removing the
triple odd core, as in [lines 244–261](../../Abelian/08-components.tex#L244-L261).
It maps onto the common factor by perfectness. On each side
it maps into the direct product of the actual factor and
the odd core of that projected simultaneous centralizer.
Projection of the perfect image to the soluble odd group
is trivial. Hence its representatives already give full
images in the actual factors on each side. They induce the
specified pair comparisons since those factors inject into
each pair quotient. This proves agreement around triples.
The [VI-R3 repair](../../Closure/PartVI/Findings.md#L19-L23)
avoids any assumption of nested odd cores.

Finally, in [VI.8.3](../../Abelian/08-components.tex#L263-L323)
noncommuting rotations would have a common fixed space of
codimension three by VI.7.2, hence a common nonzero fixed
point. Components there are distinct on disjoint summands
or coincide. In the latter case the rotations on the common
moving space are full cycles in the odd transitive group
generated by their restrictions. VI.7.1 realizes both as
scalars in the same field. Both cases force commutation.
Distinct maximal pairs thus have mutually annihilating
projections by VI.7.2, and subtracting their sum from the
identity gives the remaining projection to $A_0$.
A one-dimensional $B_V$ would leave no room for a second
maximal pair, making its point fixed globally. Thus every
$B_V$ has rank at least two. A nonmaximal pair at $x$
below $V$ requires $x_V\ne1$. Compare at any $b\in B_V^\#$.
Only the component on $V$ there can supply it. Conversely
a plane retained inside a three-space there must be a
full component on that plane at $x$, since the three-space
itself is impossible and there is no intermediate dimension.
This gives exactly the stated internal components.

## 9. Odd actions and their common kernels

### Extending fixed-subgroup maps

For [VI.9.1](../../Abelian/09-kernels.tex#L11-L49), expansion
of $(uv)^{-1}(uv)^e$ shows normality of the displacement
group $[U,E]$ in $U$. Its cosets are stable under the 2-group
$E$ and odd in size, giving $U=[U,E]C_U(E)$. Taking
displacements and using normalization by $C_U(E)$ gives
$[[U,E],E]=[U,E]$. The identity applied to $[U,E]$ gives
the desired inclusion for $U$ because all its hyperplane
fixed groups lie in the corresponding ones of $U$. The
reverse inclusion follows directly.

Now assume $U=[U,E]$. For $X_F=[C_U(F),E]$, the hyperplane
centralizers $C_U(F)=X_F C_U(E)$ generate by I.2.16.
The subgroup generated by the $X_F$ is normalized by
$C_U(E)$, hence normal, and leaves trivial action on the
quotient. So it is $U$. For minimal nontrivial $E$-invariant
normal $D$ of $U$, characteristic derived and power
subgroups and I.11.1 make $D$ elementary abelian. Every
required fixed lift in $U/D$, including one through the
image of $X_F$, exists by odd fibers. Hence induction
gives $C_U(E)=B C_D(E)$ for $B=\langle C_{X_F}(E)\rangle$.

When [$D$ is noncentral](../../Abelian/09-kernels.tex#L52-L62),
$[D,U]=D$ by minimality. Differences along a product of
generators telescope into $\sum_F[D,X_F]$ with each new
input still in $D$. The fixed projector for $E$ preserves
each summand. For $F$ its projector commutes with $X_F$
because $X_F\le C_U(F)$. Thus
$C_{[D,X_F]}(F)=[C_D(F),X_F]\le X_F$, the containment by
normality of $X_F$ in $C_U(F)$. Taking $E$-fixed parts
gives the claim.

When [$D$ is central](../../Abelian/09-kernels.tex#L64-L105),
the norm kills the abelianization generated by displacements
and acts invertibly on its fixed part. So $C_D(E)\le U'$.
Choose a Sylow $p$-subgroup $P$ invariant under $E$ by the
odd Sylow count. It contains $D$ by normality. Transfer
to $P/P'$ on a central element of $D$ takes the $[U:P]$-th
power modulo $P'$. This homomorphism kills $U'$, and the
power is prime to $p$, so $C_D(E)\le P'$. This application
uses no fusion hypothesis on $P$.

For the lower central series the commutators defining $P_i$
are central modulo $P_{i+1}$. Their pairing is therefore
additive in both slots, killing $P_i$ in the first and $P'$
in the second. The abelian layers may have large exponent.
The commuting projectors $(1\pm e)/2$ still exist on every
odd abelian layer. Projecting to fixed points leaves exactly
the contributions from equal signs. For two trivial signs,
fixed lifts have bracket in $C_U(E)'\le B$ by the induction
formula and $D\le Z(U)$. For matching nontrivial signs with
kernel $F$, lift the $(-2)^{-1}$ multiples in the two
specified layers to $F$-fixed elements of $P_{i-1}$ and
$P$. Displacing by $e\notin F$ gives the original images
with representatives in $X_F$ in those subgroups. Their
commutator in $X_F\cap P_i$ has fixed image. The fiber
**within this intersection** is stable and of odd size,
so provides an $E$-fixed representative in $B\cap P_i$.
Consequently the fixed part at every stage from $P_2$
down is reached, yielding $C_{P'}(E)\le B$.

In [VI.9.2](../../Abelian/09-kernels.tex#L107-L123) each
hyperplane has $b\in F^\#$ even at rank two. The map
$f_b$ kills $[C_U(b),E]$ by invariance. Hence the common
restriction kills $C_{[U,E]}(E)$ by the identity just
proved, and factors through $C_U(E)\twoheadrightarrow U/[U,E]$.
The composite on $U$ agrees with each $f_b$ by the product
formula inside $C_U(b)$. The fixed groups of a four generate,
proving uniqueness. The target need not be abelian and the
action need not be faithful. Both points matter for reuse.

### From comparison to completion

The [image at $b$](../../Abelian/09-kernels.tex#L125-L174)
of $C_{U_x}(b)$ is odd normal in $C_{X_b}(x)$ by simultaneous
surjectivity. The product of the components on which $x$
acts trivially is normal there and has trivial odd core.
It commutes with the image. The nontrivial inner labels
of $x$ on all remaining components generate a normal
elementary abelian subgroup, since the labels are intrinsic
and permuted. The odd normal image centralizes it and thus
preserves each labeled component. On one of rank at least
three it centralizes $C_J(u_J)$ by intersection with a
normal odd group and VI.8.1, which also gives a 2-group
for the pointwise stabilizer of this centralizer. At five
the involution stabilizer in $\operatorname{PGL}_2(5)$
has order eight and the field group is trivial.

For an internal plane under a three-space $V$, take
$c\in B_V^\#$. It fixes the internal group pointwise at
$b$, so every action in question has a $c$-fixed
representative in $C_{U_x}(b)$ by odd fibers. At $c$ this
representative centralizes the full group on $V$ by the
rank-three case. It centralizes the retained factor in
the pair quotient and hence the internal group at $b$
by injectivity. This leaves only the listed full odd
projective groups with $q_V>5$ and $x_V\ne1$.

For [the action maps](../../Abelian/09-kernels.tex#L176-L204)
left conjugation gives homomorphisms. The comparison for
$b,c$ carries both the full factor and the conjugation of
every element centralizing $b,c$. Triple agreement makes
these the same action in the chosen abstract coordinates.
On the target $A$ acts via the $V$-projection by the direct
product calculation. In particular the local maps are
$B_V$-invariant and agree on $C_{U_x}(B_V)$. The rank
bound from VI.8.3 gives VI.9.2. Uniqueness transports
equivariance under $A$. For $x_V=1$ one may use $b=x$,
giving zero action on all of $U_x$. For a single fixed
$b\in B_V^\#$ the displacement group $[U_x,b]$ is in
the kernel and the fixed group supplies all values.
A member of $H_x$ fixing $b$ and preserving the indicated
factor therefore preserves the kernel. Centralizing that
factor preserves each value.

For [VI.9.4](../../Abelian/09-kernels.tex#L208-L240) the
image of $C_{Y_x}(y)$ in $X_y$ centralizes all components
by the exceptions just analyzed and the defining kernels.
It centralizes $O_2(X_y)$ because the latter is contained
in the abelian $P$, hence normal in $C_{X_y}(x)$, and
$C_{U_x}(y)$ has normal odd image there. The common
centralizer is $O_2(X_y)$ by VI.8.2. This odd image is
therefore trivial. Now $C_{Y_x}(y)\le U_y$ is invariant
under each $B_V$. On generators fixed by a point of a
four in $B_V$, the $x$ and $y$ maps are the same action
at that point. This gives $C_{Y_x}(y)\le Y_y$. Thus the
completion of Chapter 1 applies on $A$, whose rank here
is at least four. Transport of all factors and maps by
$N_G(P)$ gives normalization of $W$ by uniqueness.
A member of $C_G(A)$ fixes each full factor's distinguishing
nonzero point, so the single fixed point argument gives
normalization too.

Finally [the generation argument](../../Abelian/09-kernels.tex#L242-L271)
uses the subgroup $U_x/Y_x$ inside the action product.
It need not be the entire product. Displacements by a
single $V$ are supported there and are fixed by $B_V$.
They lift through the odd kernel to $C_{U_x}(B_V)$.
The fixed part for $A$ lifts to $C_{U_x}(A)$, proving the
formula by the displacement decomposition. A generator
$g\in C_{U_x}(B_V)$ with $x_V\ne1$ fixes $x_V$ since it
fixes $x$ and $B_V$. For $b\in B_V^\#$ there is no
condition from $V$ on $Y_b$. For every other relevant
$T$ use $x_V\in B_T^\#$ and $T\le B_V$. Then $g$ preserves
$J_{T,x_V}$, so normalizes $\ker f_{b,T}$ by the one
fixed point argument. Hence $g$ normalizes all $Y_b$
on a four in $B_V$ and therefore $W$. This proves
$U_x\le M$ without requiring $U_x\cap U_y$ to be normal
in either group.

## 10. Separation and recovery in the original group

### Supplying centralizers

By [simultaneous lifting](../../Abelian/10-separation.tex#L9-L38)
a component on $(T,B)$ at $s$ is covered from $C_G(B)$ since
$s\in B$ and the component centralizes $B$ in the quotient.
For any subgroup containing $U_s,N_G(P)$ this suffices to
recover $H_s$ once all components are covered, by VI.8.2
and Sylow adjustment in $U_s$. For $C_G(B_T)$, an overlap
point with every relevant $B_V$ suffices for normalization
of $W$. Indeed $V\le B_T$ for $V\ne T$, so at such a point
the $V$ factor is preserved. Apply the kernel test to each
point on a four in $B_T$ and use completion. For an internal
plane the additional line of $T$ works against all the
relevant $V$ since $T$ has rank three and is not in
$\mathcal T$.

In [VI.10.1](../../Abelian/10-separation.tex#L40-L73)
the rotation normalizes the generated subgroup $L$. It can
act externally for the argument preceding VI.5.4. There is
a nontrivial odd torus at every point of the four since
$q\ge11$. The eigenline argument in VI.5.2 gives $O(L)=1$.
Normality of the four would make any such odd torus act
trivially on it, because the torus fixes a point and the
point stabilizer in the automorphism group has order two.
That contradicts inversion by a reflection. Hence the
characteristic simple subgroup $J_0$ contains the four
and has odd index. III.8.10 supplies its parameter $a$.
Each odd torus is contained in $J_0$ since inverted by
a member of $J_0$ and odd. The entire involution centralizer
is therefore present. Its order gives $q-\epsilon\le a-\delta$.
For $a<q$ odd this forces $a=q-2$. The proposed index
$q(q+1)/((q-2)(q-3))$ is strictly between one and two,
since $q^2-11q+12>0$ for $q\ge11$. Thus $a=q$.

### Two different uses of a pair of involutions

In [the dihedral calculation](../../Abelian/10-separation.tex#L75-L89),
$w=yx'$ of odd order would make $x',y$ conjugate. The
2-part of $w$ together with $y$ generates a 2-group and
so commutes. Since $y$ inverts $w$, its 2-part has order
two. For $|w|=2k$ with $k$ odd set $z=w^k$. Conjugation
of $x'=yw$ by $w^{(k-1)/2}$ gives $yz$ in $H_z$.

In [VI.10.2](../../Abelian/10-separation.tex#L91-L132)
failure of an overlap means $A=T\oplus V$ with
$V\in\mathcal T$. Oddness precludes interchanging these
two spaces. At a mixed point only internal components are
possible and they are supplied already. At $y\in T^\#$
we also need the full component on $V$. The overlap test
suffices unless $T\in\mathcal T$. In that case $T$ is a
four, and at its points the only action that matters is
the $T$-coordinate. For any $u\in V^\#$ the group
$C_G(T,u)$ preserves the full component on $T$ at $u$
and normalizes each kernel on $T^\#$ using that fixed
point. Hence $C_G(T,u)\le M$. It supplies the centralizer
of $u$ in the full component at $y$ by simultaneous lifting.
VI.10.1 supplies the whole component. Thus $H_y\le M$.

For $x\in V^\#$ and $x'$ any conjugate, the classes of
$x'$ and $y$ differ by fusion control. Put $z$ as above
and move it to $P$ in $H_y$. This adjustment lies in $M$.
By fusion the adjusted $yz$ belongs to $V^\#$, forcing a
mixed $z$. Its centralizer therefore lies in $M$, also
before adjustment. Thus $x'\in M$ for every conjugate.
Simplicity gives $M=G$ and oddness gives $W=1$. Where
there is no exception all $H_s$ are supplied directly
and VI.1.4 gives the same conclusion.

For [VI.10.3](../../Abelian/10-separation.tex#L134-L173)
suppose an invariant partition into two nonempty parts
exists. Use the same conjugation with $x,y$ in the two
different summands. Now $y_V=1$ or $z_V$ on each maximal
moving space. Thus $y$ centralizes every component at
$z$, including the internal ones whose fixed spaces
contain $\langle z_V\rangle$. It also centralizes
$O_2(X_z)\le P$. VI.8.2 puts its image in $O_2(X_z)$.
Since $z$ is central and $x'$ is conjugate to $yz$ in
$H_z$, the same holds for $x'$. Their product modulo
$U_z$ has square one in this abelian group, so $yx'=za$
with $a\in U_z$ by oddness of $k$. The actions now
separate the elements of $U_z$ since $Y_z\le W=1$.
On each target $y$ acts either trivially or as $z$,
and $z$ centralizes the source. Thus $y$ centralizes
$a$ while inverting $za$, forcing $a=1$. Undoing the
adjustment preserves commutation with $y$. This would
centralize every conjugate of $x$, impossible. Hence
$A_0=1$ and transitivity holds. With nonzero $B_V$
and an odd orbit size there are at least three factors.

### Actual components

For [VI.10.4](../../Abelian/10-separation.tex#L177-L225),
$C_G(B_V)$ surjects onto $C_{X_b}(B_V)$ at any
$b\in B_V^\#$. The factor at $V$ survives whole. In
each other component the intersection centralizes that
component's Sylow 2-subgroup, contained in $B_V$. This
intersection has central Sylow subgroup and hence is
soluble by I.2.19 and I.11.1. The same holds internally.
The intersections separate by factors since $B_V$
preserves each, and the outer quotient is soluble by
VI.8.2. Therefore $K_V=C_G(B_V)^{(\infty)}$ maps onto
precisely $J_{V,b}$.

For every other coordinate $T$ use $c\in(B_T\cap B_V)^\#$
from a third space. At $c$, $K_V$ centralizes the full
factor on $T$ modulo $U_c$. The one fixed point criterion
gives preservation of every value on $U_b$. The own
coordinate is trivial there. Joint injectivity proves
$[K_V,U_b]=1$. Hence the entire preimage is $K_V U_b$
with commuting factors. Its terminal group is $K_V$,
and $Z(K_V)=K_V\cap U_b$ is odd by the simple quotient.
For distinct $V,T$ the two lifts normalize one another
via their terminal descriptions at a common point.
Their commutator lies in the odd kernel and in both
groups, hence is central in each. Displacement is then
a homomorphism to the center, killed by perfectness.

Finally [the product normalizer](../../Abelian/10-separation.tex#L227-L257)
is proper since the nonabelian commuting factors cannot
generate a simple group. It contains $N_G(P)$ by the
intrinsic summands. Each $C_G(B_T)$ normalizes its own
terminal group and preserves every other full component
at a common point by fixing its Sylow subgroup. Thus it
normalizes each lift. The generation formula with $Y_x=1$
now puts all $U_x$ there. Simultaneous lifting supplies
all components, including the internal ones, giving every
$H_x$ in this proper normalizer against VI.1.4. This closes
the induction for VI.1.3 with no recognition assumption
on a nonsoluble eight.

## Handoff and effects on strong closure

The [start of Chapter 11](../../Abelian/11-columns.tex#L3-L13)
uses exactly the transitivity and actual centralizer supplied
above. At [the field quotient](../../Abelian/11-columns.tex#L45-L90)
the argument from VI.8.1 is repeated at the ambient group.
The smaller-section hypothesis would preclude directly applying
that lemma here. The cyclic odd part $R$ in $C_G(P)$ is
characteristic and the derived seven and the prime-field
rotation again centralize it. Agreement of the field maps
on commuting pairs follows by their common restriction to
$R$ and the torus $[P,D]$, including the trivial torus.
For noncommuting pairs use the conjugator in their dihedral
group in odd order, or compare with the central involution
power in even order. The unrestricted coset homomorphism
at the end uses the construction in I.2.18. Inserting an
intermediate representative is sufficient. Agreement on
intersections gives the value on $H$ by the cycle products,
so perfectness yields $g\mid r$. No Sylow hypothesis on
the subgroup for this transfer is needed.

The [marked input in Chapter 17](../T01/01-rotation.tex#L3-L45)
has a simple group and an actual centralizer, hence a Sylow
eight there and the required normalizer rotation. VI.2.1
gives ascent. The seven-point calculation applies including
at five. The [two tables in Chapter 31](../T04/02-witness.tex#L18-L33)
are simple with nonsoluble actual centralizers and Sylow
eights there, supplying VI.2.2. In [the local theorem](../T04/02-witness.tex#L110-L143)
VI.2.2 again gives ascent, and VI.1.3 eliminates the odd
kernel at the given involution. In [the main theorem](../T04/02-witness.tex#L145-L168)
the abelian Sylow eight is contained in an involution
centralizer after conjugation, giving the converse input.
The valuation issue [VI-R2](../../Closure/PartVI/Findings.md#L11-L17)
belongs to subsequent recognition. No inference in the
reduction depends on the disputed valuation.

### Specific applications in T05

The [T05 input list](../T05/INPUTS.sha256#L2-L11) contains
exactly the ten chapter hashes above. I checked each of the
following uses against the integrated statements.

* [The statement](../T05/01-statements.tex#L38-L54),
  [the ambient scope](../T05/02-closure.tex#L413-L424) and
  [the section induction](../T05/03-reduction.tex#L5-L11)
  distinguish the simple table from a moving component in
  an odd-core quotient. VI.1.3 is invoked only on a simple
  group with abelian Sylow group. The ambient group in the
  comparison may have nonabelian Sylow group.
* For [rotations and retained factors](../T05/03-reduction.tex#L64-L121)
  the rank-two, even projective and unresolved eight cases
  give exactly the cyclic actions required. A nontrivial
  projection in the last case retains the projective factor
  on a plane with the additional kernel line. The possible
  odd cyclic field extension is harmless. The other abelian
  rows have soluble involution centralizers. The strong
  closure proof checks the two additional root groups and
  central kernels separately. In particular it does not
  transfer the abelian Sylow splitting of VI.8.2 to its
  own ambient group.
* The [list at a plane](../T05/04-planes.tex#L14-L16) and
  [the larger component](../T05/04-planes.tex#L80-L138)
  use VI.1.3 on simple components. The only part of the
  VI.8.1 argument needed there is proved again in $J_y$.
  Its Sylow group is $A$ and its centralizer has the actual
  shape. An odd automorphism fixing the centralizer gives
  a discrepancy in the odd part of $C_{J_y}(A)$ by iteration.
  This part embeds in the field group. The conjugates of
  the point stabilizer generate the group of order 21,
  annihilating that discrepancy. This requires no induction
  on an ambient abelian Sylow group. The [four case](../T05/05-four.tex#L19-L38)
  allows exactly the odd projective parameters of VI.1.3
  and treats the exceptional trivial field case at five.
* In [the partition argument](../T05/03-reduction.tex#L215-L223)
  the group is faithful and odd on the binary space after
  reversal interchanges the two orbits, and transitive on
  nonzero vectors. Thus VI.7.1 gives the stated bound.
  In [the Suzuki argument](../T05/09-suzuki.tex#L369-L377)
  $N/P$ is faithful and odd, and contains a full scalar
  group. The full cycles are scalars for the same field
  by the order bound for a nontrivial field projection
  proved in VI.7.1.
* In [the multiple-summand case](../T05/03-reduction.tex#L301-L350)
  $U_x$ is odd and $B_i$ has rank at least two. The maps
  into each identified automorphism group are invariant
  under $B_i$ and agree on the common fixed subgroup.
  VI.9.2 therefore applies to every full coordinate, with
  equivariance by uniqueness. The [bounded construction](../T05/03-reduction.tex#L427-L435)
  needs only coset representatives for the displacement
  group and finite permutation lists. In [the other use](../T05/05-four.tex#L229-L247)
  $B'$ is a four. Its hyperplanes each have one nonzero
  member, which suffices in VI.9.2. The simultaneous
  extension and one-point argument work coordinatewise
  in both applications. Neither application needs the
  restricted exceptional list of VI.9.3.
* In [the elementary conclusion](../T05/10-conclusion.tex#L5-L27)
  an abelian Sylow group in the simple input is elementary
  by VI.1.3. All three actions are transitive, so the
  nonzero strongly closed subgroup fills it. Only the
  [additional catalogue conclusion](../T05/10-conclusion.tex#L80-L145)
  uses VI.1.1–2 and VI.16.4 for the final two rows. The
  parameter five in the simple projective row and five
  inside a nonsoluble involution centralizer lead to
  different tags. The latter and the Ree identification
  require the later chapters.

**Disposition.** No new repair to Chapters 1–10 or change
to T05 is indicated by this reading. The integrated versions
address the earlier balance, comparison, projective simplicity
and scope concerns at the places checked above. T05's
[unitary calculation](../T05/FINDINGS.md) is independent
of these changes. This record covers the proof through the
reduction and its indicated uses. It leaves the independent
recognition and computational checks to the corresponding
readings.
