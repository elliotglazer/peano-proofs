# An elementary Sylow eight and a linear rank-one component

## 1. A fixed-point hypothesis

Let $G$ be nonabelian simple, with an elementary abelian
Sylow 2-subgroup $E$ of order eight and $t\in E^\#$.
Use $H_i=C_G(i)$, $U_i=O_{2'}(H_i)$, $X_i=H_i/U_i$.
Suppose $q=p^f\ge43$ is odd, $q\equiv3,5\bmod8$, and
$$
       X_t=\langle\bar t\rangle\times
              (\operatorname{PSL}_2(q)\rtimes\Gamma),          \tag{1}
$$
where $\Gamma$ is an odd subgroup of the field group
(possibly trivial). We prove
$$
                    C_{U_t}(E)=1\quad\Longrightarrow\quad
                                   U_t=1 .                    \tag{2}
$$
The argument uses Parts I–III and the odd-span theorem.
No catalogue input is needed in (2). The assumption about
the fixed subgroup in (2) concerns the odd core alone.
In particular the field group in (1) is allowed.

For the stronger result at every admissible $q\ge5$,
with no assumption on $C_{U_t}(E)$, see
[EightBalance](EightBalance.md). The argument below
retains the independent module and fixed-point estimates.

## 2. Two representation tests

Put $S=\operatorname{PSL}_2(q)$ and let $V\le S$ be a
four-group. We use the natural two-dimensional matrices.
All involutions are conjugate. Indeed their determinant-one
lifts have trace zero and square $-I$, and ordinary
conjugacy on such matrices can be adjusted by their
centralizer, with all determinants available on a split
diagonal or a quadratic field. Their centralizer in $S$
has order $q-\epsilon$ where $\epsilon=1$ or $-1$
according to $q\bmod4$. It is the ordinary split or
nonsplit torus together with inversion, modulo scalars.
Any nonidentity element in $S$ has centralizer of order
at most $q+1$: commuting matrices are in the quadratic
scalar algebra, and conjugacy to the negative of a
representative is possible only at trace zero. For a
nontrivial unipotent projectivity the centralizer has
order $q$. These calculations are also in
[III, Chapter 4](../../RankTwo/04-tori.tex).

**Module test.** In odd characteristic different from
$p$, every nonzero representation of $S$ has a nonzero
$V$-fixed vector. It suffices to prove this for a simple
constituent after scalar extension, since averaging over
$V$ lifts and detects its fixed vectors. Take a splitting
field for the indicated field and torus scalars. A trivial
module already suffices, so let the irreducible module
$M$ be nontrivial and suppose $C_M(V)=0$.

All three nontrivial sign groups of $V$ then have equal
dimension by conjugacy of the involutions and the sign
decomposition. Thus an arbitrary involution of $S$ has
negative space of dimension $2\dim M/3$. Write $s$ for
a generator of the split torus $T$, of order
$n=(q-1)/2$, and $w$ for the projective signed exchange
inverting it. The two involutions $w,ws$ have negative
spaces meeting in dimension at least $\dim M/3$.
Their product therefore gives
$$
                         \dim C_M(T)\ge\dim M/3 .             \tag{3}
$$
This argument allows the coefficient characteristic to
divide $n$.

Let $A$ be the additive upper root group, and put
$u=\dim C_M(A)$. If $u>0$, a $T$-eigenline there gives
a surjection to $M$ from the module induced from that
line under $AT$. On the projective line $A$ has one
fixed point and one regular orbit. On the induced module
the fixed position contributes one dimension and the
regular orbit one, since a basis there can be taken by
transport under $A$. Averaging over $A$ gives $u\le2$.
One may see the surjection directly by transporting a
nonzero vector on the line over coset representatives.
The resulting span is the whole irreducible module.

The nontrivial weights of $A$ have free $T$-orbits,
since a nonidentity scalar in the square group has
invertible difference from 1 on the additive field.
Each orbit of weight spaces contributes its total
dimension divided by $n$ to $C_M(T)$ by cyclic transport.
Consequently for some integer $k\ge1$ we have
$$
          \dim M=u+nk,\qquad \dim C_M(T)\le u+k.
$$
Here $k\ne0$ since the conjugates of $A$ generate $S$.
Then (3) gives $(n-3)k\le2u\le4$, impossible for $q\ge17$.
This proves the module test in that whole range.

**Permutation test.** In every nontrivial transitive
permutation action of $S$ there is a free $V$-orbit
when $q\ge43$. Suppose otherwise, and let $L<S$ be a
point stabilizer. If $i(X)$ counts involutions of $X$,
each involution fixes the same fraction $i(L)/i(S)$
of the points. The three fixed sets cover the action,
so $i(L)\ge i(S)/3\ge q(q-1)/6$. Also $[S:L]\ge n$,
since the characteristic-zero permutation module has
a nontrivial $A$-weight and its entire orbit of length
$n$. Thus $|L|\le q(q+1)$. Products of two involutions
of $L$ giving a fixed nonidentity element have at most
$q+1$ choices, since the first must invert that element
and the second is determined. Hence
$$
       q^2(q-1)^2/36\le i(L)^2
          \le i(L)+(|L|-1)(q+1)\le q(q+1)(q+2).
$$
But $q(q-1)^2>36(q+1)(q+2)$ for $q\ge43$, as follows
by expansion in $q-43$. This proves the second test.

## 3. The odd kernel has defining characteristic

Suppose a group $K$ has an odd normal subgroup $U$ with
$K/U=S$ and $V$ is an actual four mapping to a four in $S$.
If $C_U(V)=1$, then $U$ is a $p$-group.

Induct on $|U|$, taking for $U\ne1$ a minimal nontrivial
$K$-normal subgroup $A\le U$. This is elementary abelian
of odd characteristic $l$ by Part I. The image $P=U/A$
still has no $V$-fixed point except 1, by lifting through
odd fibers. Hence $P$ is a $p$-group. Suppose $l\ne p$.
On the vector space $A$, extend the coefficients to split
the action of $P$. Since $P$ acts by conjugation through
$K/A$, the isotypic subspaces of this semisimple action
are permuted through $S$. A free $V$-orbit of such
subspaces gives a nonzero fixed vector by summing the
translates of a nonzero vector in one member. Thus every
isotypic subspace is invariant under $K$ by the permutation
test of §2 applied to each orbit.

If $P$ acts nontrivially on one such subspace, its image
there is a nontrivial $p$-group with nontrivial center.
The center acts by scalars, by irreducibility on each
simple summand and their isomorphism. So $V$ fixes that
center pointwise. Lifting a nonidentity member through
the odd kernel to $P$ contradicts $C_P(V)=1$. Thus
$P$ acts trivially and $A$ is an $S$-module. This
contradicts the module test of §2. Hence $l=p$,
proving the assertion.

Apply it to the preimage of $S$ in $H_t$ and the four
in $E$ projecting to its Sylow 2-subgroup. Such a four
is $E$ intersected with that preimage, by (1). Since
$t$ fixes $U_t$, hypothesis (2) applies to this four.
Thus $U_t$ is a $p$-group.

## 4. Fusion and the common $p$-group

The group $A_E=N_G(E)/C_G(E)$ is odd since $E$ is an
abelian Sylow subgroup. Its order divides 21 by the
order of $\operatorname{GL}_3(2)$. Its stabilizer of $t$
contains an element of order three. Indeed in $S$ the
four has a cyclic permutation of its three involutions
by abelian Sylow fusion, or by the quaternion matrices.
It lifts to $N_{H_t}(E)$ by Sylow conjugacy through
the odd kernel. Fusion on $E$ is controlled by its
normalizer: for elements of $E$ conjugate in the ambient
group, the two Sylow subgroups through the image are
conjugate in its centralizer. This applies inside every
overgroup of $E$. The element $t$ is not isolated by
[III, Chapter 1](../../RankTwo/01-isolation.tex). Thus
$|A_E|=21$ and it is transitive on $E^\#$. In particular
every involution is conjugate to $t$.

We will use two consequences. First, in every proper
overgroup $L$ of $H_t$, the involution $t$ is isolated
up to the odd core:
$$
                          L=O_{2'}(L)H_t.                    \tag{4}
$$
Indeed if $N_L(E)$ moves $t$, its image is all of $A_E$
since it contains the subgroup of order three. Then $L$
contains the centralizers of every involution of $E$
and hence every involution in $L$, by Sylow conjugacy.
The commuting involution graph would be disconnected,
with a component through $t$ whose stabilizer contains
the nonsolvable $H_t$. This contradicts [II, Chapter 12](../../Embedding/12-recognition.tex).
Thus no distinct $L$-conjugate of $t$ can commute with
it, by fusion on $E$ and Sylow conjugacy inside $H_t$.
Now use the isolated involution theorem of III.1 in $L$.

Second, if $P$ is any $E$-invariant $p$-group with
$C_P(E)=1$, then
$$
                         C_P(i)\le U_i\quad(i\in E^\#).       \tag{5}
$$
Indeed the image of $C_P(i)$ on the field group is
trivial by fixed-point lifting, since $E$ centralizes
the field quotient. Thus its image in $X_i$ lies in
$S$. A nontrivial $p$-subgroup of $S$ fixes a unique
point of the projective line: conjugate it into the
upper unipotent Sylow subgroup. Its normalizer therefore
lies in the point stabilizer, which has cyclic Sylow
2-subgroups. The four induced by $E$ cannot normalize it.
This proves (5).

In particular $P=U_j$ satisfies (5) for every $j\in E^\#$
by conjugacy and §3. Hence
$$
             W=\langle U_i:i\in E^\#\rangle
          \text{ is odd},\qquad C_W(i)=U_i                   \tag{6}
$$
by [OddSpan](../../B4/OddSpan.md). It is a $p$-group
by the four-group order formula there, since every
fixed group is a $p$-group. Also $C_W(E)=1$ and $W$
is normalized by $N_G(E)$. Every $P$ as in (5) lies
in $W$ by four-group generation.

## 5. Growth through normalizers

Suppose $U_t\ne1$. Starting at $R=U_t$ take any
$H_t$-invariant $U_t\le R\le W$. Then $L=N_G(R)$
is proper by simplicity. Put $O=O_{2'}(L)$. We have
$R\le O$, $C_O(t)=U_t$ and (4). By fixed-point lifting
$t$ acts without nonidentity fixed points on $O/R$.
Thus $O/R$ is abelian, since this action is inversion
by bijectivity of the displacement map. In particular
the Sylow $p$-subgroup $P$ of $O$ is normal in $L$.
It satisfies $C_P(E)=1$ by $C_O(t)=U_t$, so $P\le W$
by (5)–(6).

We claim $P=N_W(R)$. The inclusion in the normalizer
is clear. Conversely $N_W(R)$ is $E$-invariant with
trivial fixed group under $E$. Its image in
$L/O=H_t/U_t$ is therefore an $E$-invariant $p$-group
with that same fixed-point condition. The argument
of (5) makes this image trivial. So $N_W(R)\le P$,
as claimed. Whenever $R<W$, the group $P$ is strictly
larger by the normalizer condition and remains
$H_t$-invariant. Iteration gives $H_t\le N_G(W)$.
But $N_G(W)$ also contains $N_G(E)$, contradicting
the proof of (4) since $W\ne1$. This proves (2).

All subgroup series and growth steps have length at
most the initial group order. The scalar extensions,
weight-space and module arguments are finite ones
using the bounds of [I, Chapter 3](../../OddOrder/03-characters.tex).
The induction in §3 decreases the order of an odd
normal subgroup, with all tables, quotient actions and
four-groups bounded by the initial data. The one remaining
assumption in this argument beyond the local shape and
Sylow and field ranges is $C_{U_t}(E)=1$.
