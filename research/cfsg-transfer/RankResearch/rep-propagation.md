# The defining prime of a split semidihedral centralizer

## 1. Scope

Use [sd-local §1](sd-local.md), including its order-induction premise,
with trivial field quotient and a common fixed subgroup as in
[sd-balanced](sd-balanced.md). Thus $G$ is nonabelian simple,
$E=\{1,i,j,l\}$ is a four-group, and for $a\in E^\#$,
\[
 H_a=C_G(a),\quad O_a=O_{2'}(H_a),\quad
 \pi_a:H_a\longrightarrow Y_a=H_a/O_a,\quad
 C_G(E)=E\times K,\quad A=K\cap O_a .
\]
Here $A$ is independent of $a$. We take the split parameters
\[
    q=p^f\equiv3\pmod4,\qquad q\ge7,\qquad k=(q-1)/2\text{ odd},
    \qquad m=(q+1)_2 .
\]
As before $L_a=\operatorname{SL}_2(q)$ has index two in $Y_a$,
whose quotient by the central involution is projective linear.
Say that a subgroup covers at $a$ if it contains $a$ and the image
under $\pi_a$ of its centralizer of $a$ contains $L_a$.

**Theorem.** For every Sylow $p$-subgroup $P$ of $O_i$,
\[
                          \pi_i(C_{H_i}(P))\ge L_i .              \tag{1}
\]
The proof below uses the other-prime results in [sd-local](sd-local.md),
[sd-balanced](sd-balanced.md) and [rep-balanced](rep-balanced.md),
the transporter in [sd-transport](sd-transport.md), and the theorem
of [ws-split](ws-split.md) for an odd normal subgroup in a group
covering at one involution. The prime-field case is
already [LG-09, equation (11)](../Transfer/LocalGroups.md), with
$r=p=q$. Henceforth $f>1$, so $f$ is odd and at least three.
We assume $p\mid |O_i|$, since otherwise (1) is immediate.

At every prime $s\ne p$ of $O_i$, coverage (1) with $s$ in place
of $p$ is available. Thus $A$ is a $p$-group. Indeed a subgroup of
any other prime order in $A$ lies in such Sylow subgroups of both
$O_i$ and $O_j$. Its normalizer would cover at both letters,
contrary to [the two-cover exclusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md).
This step is essential in using literal equality of the subgroups
below.

Choose a complement $T$ to $A$ in $K$. It is cyclic of order $k$.
Put
\[
                 F=ET,\quad T_0=T^{p-1},\quad
                 |T_0|=\frac{q-1}{p-1}>1.                       \tag{2}
\]
Indeed $\gcd(k,p-1)=(p-1)/2$ since $f$ is odd. Every $F$-invariant
$p$-subgroup containing $A$ is normalized by $K=AT$. Transport
therefore has the following uniqueness consequence. In an odd
$F$-invariant group containing $A$ there is exactly one $F$-invariant
Sylow $p$-subgroup through $A$, since the conjugators given by
transport belong to $K$. In particular let $P_a$ be this subgroup
in $O_a$. Every $F$-invariant $p$-subgroup of $O_a$ through $A$
belongs to $P_a$.

## 2. Roots and their signs

At $a$ the images of $E,T$ give the full split projective torus
of order $q-1$. The two root groups are the full translation
subgroups at its two rational eigenlines. In $Y_a$ take their
unique odd lifts over the central involution. A nontrivial
$p$-subgroup normalized by this torus is one of the two root
groups. Indeed a nontrivial $p$-subgroup lies in a translation
group by Sylow conjugacy. Its unique fixed point must be one of
the eigenlines, and all nonzero translation parameters occur by
the multipliers.

To coordinate signs, fix at $i$ the action of $T$ on one root
group as the positive scalar action on $\mathbf F_q$, with the
inverse action negative. The two actions are inequivalent over
$\mathbf F_p$. A generator has order $k$ in the multiplicative
group, so equivalence would give $p^d\equiv-1\bmod k$ for some
$d$. This is impossible since the order of $p$ modulo $k$ divides
the odd integer $f$ and $k>2$. The transported actions at $j,l$
are well defined as follows. The group $N_G(E)\cap N_G(T)$ still
induces $S_3$ by conjugacy of complements in $K$. Its action on
$T$ is trivial for even permutations and inversion for odd ones.
In fact an element inducing the identity centralizes $T$ by the
abelian quotient $K/A$ and $C_G(E)=E\times K$. An element inducing
a transposition fixing $a$ has projective image swapping the two
lines at $a$, so inverts $K/A$ and hence $T$. Transport the
positive action by a three-cycle. Then conjugation by an odd
permutation reverses the signs and an even permutation preserves
them, in each case permuting the letters as indicated.

Throughout let a maximal group mean an $F$-invariant $p$-subgroup
of $G$ through $A$ maximal under inclusion with these properties.
For any $F$-invariant $p$-subgroup $X$ through $A$, write
$\mathcal R(X)$ for the set of signed letters at which
$\pi_a(C_X(a))$ is nontrivial, with the sign of that root group.
Call $X$ admissible if this set is empty. Inclusion of groups
implies inclusion of the sets. Also
\[
                         \mathcal R([X,T_0])=\mathcal R(X),        \tag{3}
\]
where the same definition of the set applies even without $A$.
Indeed $[C_X(a),T_0]\le C_{[X,T_0]}(a)$ maps onto the whole
root whenever it is present, since a nonidentity scalar minus
the identity is invertible.

For each signed letter $a^\epsilon$ the inverse image in $H_a$
of the corresponding root group is odd and $F$-invariant. Denote
its unique invariant Sylow $p$-subgroup through $A$ by
$P_a^\epsilon$. It is Sylow in $H_a$, contains $P_a$ and has the
specified root image. Every invariant $p$-subgroup of this inverse
image through $A$ lies in $P_a^\epsilon$. In particular any maximal
group having that signed letter can be compared with a maximal
group through $P_a^\epsilon$ along a subgroup already having
that letter.

## 3. Propagation across an intersection

**Lemma.** Let $X_1,X_2$ be maximal groups and put $U=X_1\cap X_2$.
If $\mathcal R(U)\ne\varnothing$, then
\[
                         [X_1,T_0]=[X_2,T_0].                    \tag{4}
\]
If $|U|>|A|$, then either both maximal groups have a letter or
both have none. If in addition every maximal group has at most one
letter, then $X_1,X_2$ have the same set of underlying letters,
forgetting the signs.

We prove (4) first. Choose a failure with $|U|$ maximal. In
particular $|U|>|A|$. Set
\[
 M=N_G(U),\qquad R=O_{2'}(M),\qquad W_b=N_{X_b}(U)>U\quad (b=1,2).
\]
If $U$ is not Sylow in $R$, extend $W_b$ to an invariant Sylow
$p$-subgroup of $RW_b$ by transport and then to a maximal group
$Y_b$. Both $Y_b$ contain the same invariant Sylow $p$-subgroup
of $R$ by the uniqueness from §1. The successive intersections
along $X_1,Y_1,Y_2,X_2$ all strictly contain $U$, so (4) holds
across each of them, a contradiction. Thus $U$ is Sylow in $R$,
$W_b\cap R=U$ and $[W_b,E]$ has nontrivial image in $M/R$ by
fixed-coset lifting and $C_{W_b}(E)=A\le U$.

### The quotient of a normalizer

The image of $E$ in $M/R$ contains no central involution. If the
image of $a$ is central, then $M=R C_M(a)$. The image of
$C_M(a)$ under $\pi_a$ contains the full projective torus after
taking the central quotient. By [rep-distinct §3](rep-distinct.md)
it is projectively a subgroup of a torus normalizer or Borel
subgroup, or it contains the special projective group. In the
first two cases its image modulo its odd core is a $2$-group.
Since $C_M(a)\cap O_a$ has trivial image in $M/R$ by odd
normality in $C_M(a)$ and surjectivity, $M/R$ would also be a
$2$-group. This is impossible by the preceding paragraph. In the
last case $M$ covers at $a$ since $a\in M$. Then
[sd-local (2)](sd-local.md) gives the hypotheses of
[ws-split (1)](ws-split.md). All three fixed subgroups of $R$
therefore lie inside the corresponding $O_b$. Since $U\le R$
has a root, this too is impossible.

We detail the proper-group argument needed here because (3) of
[rep-balanced](rep-balanced.md) is unavailable at the split prime.
For any $M\le J<G$ with $B=O_{2'}(J)\ne1$, put bars on images
modulo $B$. The commutator $[\bar W_1,\bar E]$ is nontrivial
as $M\cap B\le R$. No element of $\bar E^\#$ is central since it
would give a central element of $M/R$. Thus
\[
 \begin{array}{ll}
 \operatorname{PSL}_2(t)\le\bar J\le
       \operatorname{P}\Gamma\operatorname L_2(t),
       &t\text{ odd},\ t\ge5,\ p\nmid t,\quad\text{or}\\
 \bar J=A_7,&p=3 .
 \end{array}                                                       \tag{5}
\]

Indeed the $2$-core argument of [rep-balanced §2](rep-balanced.md)
rules out a normal four-group with trivial odd core, since then
involution centralizers have no odd-order elements. This case is
impossible even without admissibility, by generation of $\bar W_1$
by its three fixed groups. The socle is therefore nonabelian simple
with trivial centralizer by the rank argument of [sd-local §3](sd-local.md).
A semidihedral socle would give a Sylow $2$-subgroup of $J$
of order at least sixteen. Its central involution belongs to $E$
when the Sylow subgroup contains $E$, by rank two. The centralizer
in $J$ of this involution then has full $2$-part of at least
sixteen. Its projective image contains the split torus and cannot
be in a torus normalizer or Borel, since these have $2$-parts
four and two respectively, with the central lift contributing only
another factor two. Thus $J$ covers at that involution. By
two-cover exclusion and the isolated involution theorem this
makes it central modulo $B$, impossible. In this argument one can
apply the two-cover exclusion to $N_G(B)$ since $1\ne B$ is odd
and normal in $J$.

Dihedral recognition now gives (5), with the possible outer
extensions and the exclusion of field involutions exactly as in
[sd-local §3](sd-local.md). In the projective case the outer
quotient is abelian, so the moving commutator lies in the linear
socle. Some $[C_{\bar W_1}(\bar a),\bar E]$ is nontrivial and
lies in a projective involution centralizer, a dihedral group of
order $2(t\pm1)$. This gives $p\nmid t$ without admissibility.
For $A_7$ its involution centralizers have order $24$, giving
$p=3$. In the projective case the line-pair argument of
[rep-balanced §2](rep-balanced.md) gives an $F$-invariant Sylow
$p$-subgroup through $W_1$ in $J$. In the alternating case only
a maximal $F$-invariant $p$-subgroup through $W_1$ in $J$ is needed.

### Enlargement and the last quotient

The action of $E$ on $U$ is faithful by the same argument as in
[rep-balanced §4](rep-balanced.md). Otherwise $C_G(U)$ has an
involution in $E$ but no four-group by $|U|>|A|=|K|_p$. The
isolated involution theorem in this centralizer would make that
involution central modulo $R$ in $M$.

Choose $J$ of largest order with
\[
          M\le J<G,\qquad 1\ne Q=U\cap B\triangleleft J,\qquad
                        B=O_{2'}(J).
\]
The initial $J=M$ works. For each proper overgroup containing $M$
with nontrivial odd core, before imposing normality of $Q$, we
have $W_1\cap B=Q$, $Q$ Sylow in $B$ and $[U,E]\le Q$. Indeed
$M\cap B\le R$. If $U$ were properly contained in a Sylow
$p$-subgroup of $BU$, its normalizer in that Sylow subgroup would
strictly contain $U$ inside $M\cap BU=(M\cap B)U\le R$.
In (5) the
image of $U$ meets the simple socle trivially since otherwise
the image of $M$ would normalize a nontrivial $p$-subgroup there.
Its normalizer in the indicated overgroup is solvable, by the
line pair in the projective case or the orbit partition on seven
letters in the alternating case. But the image of $M$ maps onto
the nonsolvable $M/R$. This proves $[U,E]\le Q$ and in particular
$Q\ne1$.

Since $U=A[U,E]$, $E$ acts faithfully on $Q$. Hence $C_G(Q)$ is
odd by the odd cardinality of the involution set in any group of
even order and the fact that every involution centralizing $E$
belongs to $E$. In the chosen $J$ it follows that $C_J(Q)\le B$.
Take $S$ through $W_1$ as specified after (5), Sylow in the first
case and maximal invariant in the second. Write $d(S)$ for the
intersection of its abelian subgroups of largest order. By
[sd-local Lemma 2.2](sd-local.md) or the partial Sylow variant of
[rep-balanced §3](rep-balanced.md), we have $J\le J_1=N_G(d(S))$.

Extend $S$ to a maximal group $X$ of $G$. It meets $X_1$ along
at least $W_1>U$. If $S<X$, then $W=N_X(S)>S$ lies in $J_1$.
Put $B_1=O_{2'}(J_1)$, which contains the nontrivial $d(S)$.
By the preceding facts $Q_1=U\cap B_1$ is nontrivial and Sylow
in $B_1$. Since $J\cap B_1\le B$, we have
$Q_1=Q\cap B_1\triangleleft J$. Moreover $W\cap B_1=Q_1$.
Thus $N_{J_1}(Q_1)$ contains both $J$ and $W$ and is strictly
larger than $J$ by maximality of $S$ among invariant subgroups
in $J$. Its odd core is its intersection with $B_1$ by the
Frattini argument. This contradicts the choice of $J$. Therefore
$S=X$.

Now $S\cap B=Q$ and
\[
                              [S,T_0]\le U .                     \tag{6}
\]
To prove this, in the projective case $[\bar S,\bar E]$ lies in
the linear socle and is cyclic since $p\nmid t$. An element of
$T$ acts on this cyclic $p$-group by an automorphism of order
dividing $p-1$, as $(|T|,p)=1$. Thus $T_0$ centralizes the image.
In the alternating case a $3$-subgroup lies in $C_3^2$, and a
group of odd order prime to three acts trivially on such a group
since $|\operatorname{GL}_2(3)|=48$. In either case
$\bar S=[\bar S,\bar E]\bar A$, $\bar A\le\bar U$ and $T_0$
normalizes $A$. For $\bar s=xy$ with $x$ in the commutator group
and $y\in\bar A$ we have $\bar s^{-1}\bar s^t=y^{-1}y^t$ for
$t\in T_0$. Hence $[\bar S,T_0]\le\bar U$, proving (6) since
$Q\le U$. Coprime action now gives
\[
             [S,T_0]=[[S,T_0],T_0]=[U,T_0].                      \tag{7}
\]
For this identity use $S=C_S(T_0)[S,T_0]$ by coprime fixed-coset
lifting. If $s=xy$ with $x\in C_S(T_0)$ and $y\in[S,T_0]$, then
$s^{-1}s^t=y^{-1}y^t$ for $t\in T_0$. This proves the first
equality, and $[S,T_0]\le U\le S$ gives the second by inclusion.

Since $S=X$ meets $X_1$ along $W_1>U$, maximality of the failure
in (4) implies $[X_1,T_0]=[U,T_0]$. Repeating the argument starting
from $W_2$ gives $[X_2,T_0]=[U,T_0]$, a contradiction. This proves
(4). Notice that enlarging $U$ to $S$ has preserved precisely the
commutator with $T_0$. Equality of orders of the groups themselves
was not required.

For the remaining assertions take as invariant first the truth of
$\mathcal R(X)\ne\varnothing$, and then, under the extra hypothesis
of at most one letter, the underlying set of letters ignoring signs.
Maximize $|U|>|A|$ for a pair with different invariants. The same
argument through the choice of $M,R,W_1,W_2$ applies, using equality
of these invariants in place of (4) across larger intersections.
If $a$ is central modulo
$R$, then $M$ covers at $a$ as before. Since $W_b/U$ has nontrivial
image modulo $R$ for both $b$, and $a$ is central there, each
$C_{W_b}(a)$ maps nontrivially into $M/R$ by fixed-coset lifting.
By [sd-local (2)](sd-local.md) this gives a root at $a$ in both
groups, impossible in either comparison. Choose the
first label so that $X_1$ has a root. The entire enlargement above
works unchanged, giving $S=X$ with the same invariant as
$X_1$, since it meets $X_1$ along $W_1>U$. But (3) and (7) force
a root in $U$, contrary to the two different invariants. This proves
the lemma.

## 4. The possible signed sets

Fix a signed letter $a^\epsilon$. All maximal groups bearing that
letter have the same subgroup $[X,T_0]$. Indeed choose a maximal
group through $P_a^\epsilon$. Every maximal group with that letter
meets this one in at least its own $C_X(a)$ by §2. Apply (4).
In view of (3), the entire signed set of such a maximal group is
therefore determined by any one of its signed letters. In fact
every maximal group has a letter. If $X$ had none, each $C_X(a)$
would be contained in $P_a$ by transport, hence in a maximal group
through $P_a^+$. By the second assertion of §3 this forces
$C_X(a)=A$ for all $a$. But then $X=A$ by four-group generation,
contrary to $P_a^+>A$.

Suppose a maximal group has at least two distinct letters. Transport by a
three-cycle in $N_G(E)\cap N_G(T)$. If there were exactly two
letters with the same sign, this would give two different sets
sharing a signed letter. If they had opposite signs, conjugating
by the transposition interchanging these two would preserve the
pair, but a three-cycle would make the three pairs of opposite
signs disjoint as sets of signed letters. We treat this latter
possibility explicitly below. Three letters with mixed signs are
impossible by the same three-cycle test, since a sign occurring
twice would be shared. With three letters of uniform sign, the
two possible sets are interchanged by a transposition and all
six signed letters are accounted for.

Thus, as soon as a maximal group has more than one letter, either
the two uniform triples occur or three opposite pairs occur,
after possibly reversing all signs.
\[
       \{i^+,j^-\},\qquad \{j^+,l^-\},\qquad \{l^+,i^-\}.
\]
In either possibility every signed letter is accounted for. If
there is no group with multiple letters, the remaining possibility
consists of the six singletons.

Here is a local construction used with these possibilities. For each
$a$, choose $V_a$ of largest order among $F$-invariant $p$-groups
through $P_a$ whose normalizer covers at $a$. Initially $P_a$
works by Frattini. With $N=N_G(V_a)$ and $B=O_{2'}(N)$, (8) of
[rep-balanced](rep-balanced.md) applies by two-cover exclusion.
\[
         N=B C_N(a),\qquad C_B(a)=O_a\cap C_N(a),\qquad N/B=Y_a .
\]
By [ws-split](ws-split.md), $V_a$ is admissible. It is Sylow
in $B$. Indeed choose an $F$-invariant Sylow $p$-subgroup $Q$ of
$B$ through it. For $g\in C_N(a)$ the transporter in $B$ from
$Q^g$ to $Q$ is an $a$-invariant coset of odd size. A fixed member
$x$ satisfies $gx\in N_{C_N(a)}(Q)$ and lies in $C_B(a)\le O_a$.
Thus $N_G(Q)$ still covers at $a$ and $Q=V_a$ by maximality.
It is also maximal admissible. Indeed the normalizer of $V_a$ in a larger
admissible group would strictly contain $V_a$ and be contained in
$B$ by fixed-coset lifting at $a$. For either sign the preimage of
the corresponding root in $N/B$ is odd and $F$-invariant. Extend
$V_a$ to an invariant Sylow $p$-subgroup there. It has the root at
$a$ with the specified sign by fixed-coset lifting at $a$, and its
other two fixed subgroups lie in $V_a$ since the other involutions
invert that root and $V_a$ is Sylow in $B$.

Thus there are maximal groups $X_+,X_-$ through $V_a$ with opposite
roots at $a$.

## 5. The simultaneous letters

Assume (1) fails. Then $A\ne1$. Otherwise $j$ acts without
nonidentity fixed points on $P_i$, so acts by inversion there by
surjectivity of $x\mapsto x^{-1}x^j$. Its action is central in the
automorphism group of $P_i$. Hence $C_{H_i}(P_i)$ contains the
commutators with $j$ in $N_{H_i}(P_i)$ and their conjugates there.
The latter normalizer maps onto $Y_i$ by Frattini. The commutators
generate a normal image containing $L_i$ by the simplicity of the
special projective group and perfectness of $L_i$. This contradicts
the assumed failure.

Suppose now that the possible signed sets are the two triples or
the three pairs. For each such set $\sigma$ let
\[
             B_\sigma=[X,T_0]\quad(\mathcal R(X)=\sigma),\qquad
             J=\bigcap_\sigma N_G(B_\sigma).
\]
By §4 the group $B_\sigma$ does not depend on the choice of $X$.
It is a normal subgroup of each such $X$, and has exactly the same
signed set by (3). Its normality follows from the commutator
identity for the action of $T_0$ on $X$. The group $N_G(E)$
permutes the $B_\sigma$ transitively. Indeed this holds for the
subgroup normalizing $T$ by the permutation of signed sets.
Every member of $N_G(E)$ can be adjusted into that subgroup by an
element of $A$, and $A\le X$ normalizes every $B_\sigma$.

Choose a $p$-subgroup $V$ through $A$ of largest order invariant
under $N_G(E)$. Such a choice exists since the common $A$ is
invariant. Put $M=N_G(V)$ and $R=O_{2'}(M)$. For each $a\in E^\#$
the image of $C_M(a)$ in the projective group is exactly the torus
normalizer. Indeed $N_G(E)$ supplies that normalizer by the torus
and the swap. A larger image would cover at $a$ by
[rep-distinct §3](rep-distinct.md), hence cover at all three letters
by conjugacy, impossible since $V\ne1$. In particular
\[
         C_M(a)\ \text{has all its }p\text{-subgroups in }O_a .
                                                                    \tag{8}
\]
Thus $V$ is admissible. An invariant Sylow $p$-subgroup of $R$
through $V$ is unique by §1 and therefore normalized by
$N_G(E)\cap N_G(T)$, as $R$ is normal in $M$. It is also normalized
by $A$, hence by $N_G(E)$. This proves $V$ is Sylow in $R$.

Extend $V$ to a maximal group $X$. Its signed set is nonempty by
§4. Transport by $N_G(E)\cap N_G(T)$ supplies such an extension
for every possible set. Thus $V\le J$, since each of these
extensions normalizes its corresponding $B_\sigma$. Consequently
\[
                            O_p(J)\le V .                         \tag{9}
\]
Indeed $J$ is normalized by $N_G(E)$ and $V O_p(J)$ is an
invariant $p$-subgroup, so maximality gives (9).

Fix one set $\sigma$. Since $V$ normalizes $B_\sigma$ and the latter
has roots while $V$ has none, $V B_\sigma$ is a $p$-group strictly
larger than $V$. Thus
\[
                      W=N_{V B_\sigma}(V)>V .
\]
The group $W$ is $F$-invariant since $V B_\sigma$ and $V$ are.
Also $W\cap R=V$ and $C_W(E)=A\le V$. In particular
$W/V=[W/V,E]$ by fixed-coset lifting. The nontrivial group $W/V$
is cyclic. Here are details of this last fact.

There is no central involution in $M/R$, since by rank two it
would be in the image of $E$, whereas $N_G(E)$ permutes its
three members transitively. The argument for (5) applies to $M$
with $W$ in place of $W_1$. All it used for that group was
nontrivial odd core, the full torus at every letter, the absence
of a central involution and a nontrivial moving image. In the
projective case $W/V$ lies in the linear socle by the abelian
outer quotient, so is cyclic. In the alternating case $p=3$ and
an elementary abelian subgroup of order nine would be Sylow in
$A_7$. Its two orbits of size three and its fixed point are
preserved as a partition by its normalizer. The even permutations
of this partition have order $36$ and cyclic Sylow $2$-subgroups.
In fact interchanging the triples by the three matched
transpositions and then swapping two letters inside one triple
is even of order four. Thus the normalizer cannot contain a
four-group, excluding order nine. This proves cyclicity in both
cases.

The action of $E$ on the nontrivial cyclic $p$-group $W/V$ has
kernel exactly one subgroup of order two. It cannot be trivial
by $W/V=[W/V,E]$, and a cyclic odd prime-power group has just one
automorphism of order two. The corresponding letter must be fixed
by each permutation in $N_G(E)\cap N_G(T)$ preserving $\sigma$,
since that subgroup preserves $V$, $B_\sigma$ and $W$.

For a uniform triple the three-cycle preserves $\sigma$ and fixes
no letter, a contradiction. For the remaining case write
$\sigma=\{a^+,b^-\}$ and let $c$ be the missing letter. The
transposition of $a,b$ preserves $\sigma$, so the kernel letter
is $c$. By fixed-coset lifting,
\[
                      W=V C_W(c),\qquad C_W(c)\le P_c ,
\]
where the second containment is (8) and invariant transport
through $A$. Both of the other signed sets contain a sign at $c$.
By the extensions in §4, $P_c$ normalizes $B_\tau$ for both such
sets $\tau$. Thus $W$ normalizes both of them, and it already
normalizes $B_\sigma$ by its construction. We have proved $W\le J$.
But $W\cap B_\sigma\le J\cap B_\sigma\le O_p(J)\le V$ by (9).
Since $V\le W\le V B_\sigma$ this gives $W=V$, the contradiction.

## 6. A single letter

In the only remaining possibility every maximal group has a
single letter. Fix $V_i$ as in §4. If $V_i>P_i$ then some
$C_{V_i}(b)>A$ for $b=j$ or $l$, since the three fixed groups
generate $V_i$ and $C_{V_i}(i)=P_i$. By admissibility and transport
$C_{V_i}(b)\le P_b$. A maximal group through $V_i$ with letter $i$
and one through $P_b^+$ therefore meet in more than $A$, impossible
by the last assertion of §3. Thus $V_i=P_i$.

We justify the final use of the index calculation, since it is at
this point that a new root could otherwise enlarge the Sylow order.
By §4, $P_i$ is Sylow in the odd core of $N=N_G(P_i)$. Under the
assumed failure of (1), the proof of [rep-balanced §5](rep-balanced.md)
applies through $N\le J_1=N_G(d(S))$ for a Sylow $p$-subgroup
$S$ of $N$. Indeed $i$ centralizes $P_i$, and the quadratic action
on normal subgroups of $P_i$ in that proof factors through a group
with projective quotient and odd kernel. Write $D=O_{2'}(J_1)$.
Then $J_1$ covers at $i$ with nontrivial odd core, so (8) of
[rep-balanced](rep-balanced.md) applies and $P_i\le D$. By
[ws-split](ws-split.md), an invariant Sylow $p$-subgroup of $D$
through $P_i$ is admissible. It equals $P_i$ by maximal
admissibility in §4. Hence $|J_1|_p=|P_i|q=|S|$, and
$N_G(S)\le J_1$ forces $S$ Sylow in $G$. This yields
$[G:H_i]_p=1$.

Finally [rep-balanced §§6–7](rep-balanced.md) gives both
$|P_i:A|\ge q$ and $|P_i:A|<(2q+1)/8$. For the lower bound use
the two outer involutions with product of order $(q+1)/2$ in the
projective quotient. The primitive-prime calculation there is
valid since $2f\ge6$, including $p=3$. The upper bound uses
the two signed degree differences and their $p$-valuations with
$h=q$. This proves (1).

## 7. Verification boundaries

The three-letter calculation requires the separate opposite-sign
pair case. A three-cycle alone would leave the partition into
three opposite pairs possible. The choice of $V$ in §5 is made
among all subgroups through $A$ invariant under $N_G(E)$, with
membership in $J$ proved afterwards. The uniqueness in §1, and
hence this choice in §5, would not follow merely from having a
common fixed subgroup with $k$-coprime order. Coverage at all
primes outside $p$ came first. The enlargement of §3 uses only
overgroups with nontrivial odd core, including $J_1$ by its
characteristic intersection and the final enlarged normalizer by
$Q_1\ne1$.

All maxima range over subgroup masks in $G$, with the signed
letters extracted by projection onto the explicit projective
line. The action of $T_0$ uses exponent $p-1$ directly. The only
extra prime-order computations at the last step are those bounded
in [rep-balanced §8](rep-balanced.md). All other quotient and
fixed-coset calculations are finite subgroup operations in the
arithmetic framework of Volume I.
