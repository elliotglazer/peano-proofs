# T05.S. The simple theorem and the indexed answers

## 1. The assertion to be proved

For a $2$-group $P$ write $\mathcal I(P)=\{x\in P:x^2=1\}$. Include
the identity in this set even when it is not a subgroup.

**Theorem S.** In $I\Sigma_1$, let $G$ be a nonabelian simple group,
$P\in\operatorname{Syl}_2(G)$, and $1\ne A\le P$ abelian, strongly
closed in $P$ with respect to $G$. Then $A=\mathcal I(P)\le Z(P)$
is elementary abelian of order $q=2^n$, $n\ge2$. The alternatives are
* $P=A$.
* $P$ is nonabelian, $Z(P)=A$, and $G$ is the Suzuki group
  $\mathrm{Sz}(q)$ with $n\ge3$ odd or the unitary group
  $\mathrm{PSU}_3(q)$.

In the first alternative [VI.1.3](../../Abelian/01-reduction.tex#L103)
gives the following finer conclusion. For $n=2$ the group is
$\mathrm{PSL}_2(s)$ for an odd prime power $s\ge5$ congruent to
$3$ or $5$ modulo $8$. For $n\ge3$ with all involution centralizers
soluble, the group is $\mathrm{PSL}_2(q)$. Otherwise $n=3$,
$N_G(P)/C_G(P)$ is transitive of order $21$, and at every involution $t$
$$
 C_G(t)=\langle t\rangle\times(L_t\rtimes\Gamma),\qquad
 L_t\simeq\mathrm{PSL}_2(s),\qquad s\ge5,\quad s\equiv3,5\bmod8 ,
$$
with $\Gamma$ an odd group of field automorphisms. This exact reduction
suffices in all the arguments proving S, [N1 and N2](NormalClosure.md).
Identification of this last family is used only for the additional
catalogue conclusion in §4.

## 2. Elementary inputs

First prove S for elementary $A$. Induct on the order of a simple
section of the given group, using the same assertion for every
elementary input on all smaller nonabelian simple sections. Fix
a nontrivial strongly closed subgroup $A_0$ minimal by inclusion
inside $A$. Its existence uses a finite subgroup list.

If $P$ is abelian, VI.1.3 gives $P$ elementary. Its normalizer is
transitive on $P^\#$. At a four, Sylow matching in the centralizer
of the target controls fusion, and [III.1.18](../../RankTwo/01-isolation.tex)
excludes a fixed involution, so the action contains a three-cycle.
In the even projective model the nonzero scalars occur by
[II.2.9](../../Embedding/02-models.tex#L749). At the remaining eight,
transitivity is part of VI.1.3. Thus $A_0=P$ in every case.

If $G$ has a strongly embedded subgroup, [II.12.1](../../Embedding/12-recognition.tex#L11)
gives one of the three actions in even characteristic. By
[II.2.8–9](../../Embedding/02-models.tex#L709), $\mathcal I(P)$ is
central elementary abelian of order the model parameter and a subgroup
of the pair stabilizer acts transitively on its nonidentity elements.
Hence $A_0=\mathcal I(P)$. In the two nonabelian root groups this is
the whole center. In Suzuki coordinates the commutator form is
$x u^\theta+u x^\theta$, $\theta=2^{(n+1)/2}$, and for $x\ne0$ it
is nonzero at $u=tx$ with $t^\theta\ne t$. In unitary coordinates
the corresponding form $x\bar u+u\bar x$ is nonzero for $u=tx$
with $t\notin\mathbf F_q$. These are the laws of II.2.4 and II.2.7.

Suppose neither case holds. Apply [T05.R](Reduction.md) to $A_0$,
using [T05.T](Three.md) and [T05.F](Four.md) at the indicated small
dimensions. Its uses of N1 are in proper subgroups only and require
just the induction hypothesis. We obtain (R) for $A_0$, including
the two assertions about its normalizer action. Now [T05.P](PointAction.md)
applies. Both its simple quotients are sections of proper subgroups
and have smaller order. There is an outside involution, since otherwise
the point stabilizer would be strongly embedded. The fixed sets of
all outside involutions have one common size, $p+1$, $p^2+1$ or $p^3+1$,
where here $p=|A_0|$. The respective alternatives are impossible
by [T05.L](Projective.md), [T05.Z](Suzuki.md) and [T05.U](Unitary.md).
This contradiction ends the induction step. In either surviving case
$A_0=\mathcal I(P)$, so also $A=\mathcal I(P)$.

## 3. Arbitrary abelian inputs

Now $\mathcal I(A)$ is a nonidentity elementary abelian strongly
closed subgroup. Apply §2, obtaining $\mathcal I(A)=\mathcal I(P)$.
If $P$ is elementary this finishes the proof. Otherwise $A$ contains
$V=Z(P)$ and is invariant under $N_G(P)$. In the Suzuki row the pair
torus acts on $P/V$ by the nonzero scalars of $\mathbf F_q$. In the
unitary row it acts by scalars of order $(q^2-1)/(3,q+1)>q-1$ on
$\mathbf F_{q^2}$ by II.2.9. A scalar generator in the second case
generates the full field over $\mathbf F_2$ since each proper subfield
has order at most $q$. In either case a nonzero invariant additive
subgroup is the whole space. Thus $A>V$ would force $A=P$, contrary
to commutativity. This proves S. Applying [N1 and N2](NormalClosure.md)
now proves the local and ambient results without any restriction
on $H$ or on the order of the moving quotients.

## 4. The exact catalogue use

Use the [indexed test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590)
on each **simple table** in the theorem, in particular on any
$J/Z(J)$ supplied by N1. Its parameters, tags and indices are as
follows. The last two rows use the additional identification
[VI.1.1–2](../../Abelian/01-reduction.tex#L26), whose
[closing argument](../T04/02-witness.tex) applies after the reduction.

| Simple model | Condition | Tag | Index |
| --- | --- | ---: | --- |
| $\mathrm{PSL}_2(5)$ | Sylow four | $1$ | $5$ |
| $\mathrm{PSL}_2(s)$ | $s=p^e>5$ odd, $s\equiv3,5\bmod8$ | $2$ | $(0,1,p,e)$ |
| $\mathrm{PSL}_2(2^n)$ | $n\ge3$ | $2$ | $(0,1,2,n)$ |
| $\mathrm{Sz}(2^n)$ | $n\ge3$ odd | $2$ | $(13,0,2,n)$ |
| $\mathrm{PSU}_3(2^n)$ | $n\ge2$ | $2$ | $(1,2,2,n)$ |
| $J_1$ | nonsoluble centralizer at $s=5$ | $3$ | $5$ |
| ${}^2G_2(3^f)$ | nonsoluble centralizer at $s=3^f$, $f\ge3$ odd | $2$ | $(14,0,3,f)$ |

For the additional identification the Sylow eight centralizes every
one of its involutions, so the full nonsoluble centralizer has Sylow
eight. This supplies the local hypothesis of VI.1.2. The distinction
between $s=5$ in a centralizer and $s=5$ for the whole group matters
for the output tag. On the hypotheses of [IV.22.5](../../FinalRank/22-catalogue.tex#L426)
only the last two rows remain. The four is excluded by rank, and
II.12.1 gives a strongly embedded subgroup in the other three
models. This application does not use $K_C(G)$.

For the first two rows use III.15.5 in dimension two. The small
parameter $5$ uses the degree-five alternating group, and $9$ is
$1\bmod8$. For the next three use [II.2.12](../../Embedding/02-models.tex#L894),
including the field transport of II.2.1 and the passage to the
actual carrier $H'/Z(H')$ of II.2.11. A projective model at $4$
also gives tag $1$, index $5$. The unitary index uses the smaller
field. For the Ree case use the permutation comparison and matrix
map of VI.1.1. In every such case take the list of images from the
input table to the target table in its prescribed order. One may
also test the $m^m$ such lists at table size $m$, since equality
of sizes and existence of a multiplication-preserving bijection
have already been proved. At $J_1$ use VI.16.4 with full involution
centralizer order $120$.

In more detail, given a table isomorphism $\psi:X\to X'$ and an
answer on $X'$, use $w\circ\psi$ in tags $1,2$. In tag $3$ use
$\psi^{-1}$ on the generator images and take the representative
word and signed transitions at $\psi(h)$ for every $h\in X$.
The condition on the empty word is preserved. The transitions have
the required endpoints by the product equation, and the word moves
themselves have not changed. This handles quotient representatives,
changes of identity label and the first Janko comparison. No lift
to the nonsimple table or to the preimage in $G$ is asserted.

## 5. Arithmetic induction and codes

For the fixed input order $m$, use at most $3^m$ sections $U/D$,
$D\triangleleft U\le G$. A section of any one of them is identified
with an entry by inverse images. These quotient bijections preserve
strong closure and carry every action used above. Test elementary
S simultaneously on all entries of order at most $j$, $j=0,\ldots,m$.
At each entry the tests for subgroups and conjugations range over
masks and table elements. All order and model tests are bounded,
using $q\le m$, field sizes at most $m^2$, matrices of size at most
four in §2 and lists of images of length at most $m$. Minimality
of a subgroup, choices of complements and changes of Sylow subgroup
are likewise tests on finite lists. All uses of the elementary
induction hypothesis decrease the order of the simple section,
including the cases in which an action kernel or odd core was
removed. The auxiliary operator groups need no such hypothesis.
The more detailed bounds in each part of the proof are closed under
composition by [I.1.4](../../OddOrder/01-arithmetic.tex#L180).
Thus I.1.7 gives precisely this induction. In particular a statement
about existence of varying presentation derivations never enters
its predicate.

Finally encode fixed tuples by right nesting of $(x+y)^2+x$, and
lists by $(\ell,b,c)$ with $c>0$ and entry $j<\ell$ equal to
$b\bmod(1+(j+1)c)$. Apply I.1.2 to the lists, including the three
lists of a signed certificate when needed. The finite tests on
supplied witnesses have accepting traces by I.1.4. As in II.12.6
a valid original input has the prescribed identity label and we
read just its first $m^2$ table entries. The witnesses constructed
on that table apply directly to the original code. All the arithmetic
uses are in a fixed proof in $I\Sigma_1$.
