# An unavoidable four for a single component of the chosen type

## 1. Inputs and conclusion

Use the notation of [Theorem P](01-ProjectedSelection.md), with
$G$ nonabelian simple. Maximize simple quotient order, choose
any of the tied simple types, and choose any one maximum cover
type $M$ over that type, of 2-rank at least two. Use **all**
occurrences of this cover. Assume the following two conditions.

* Each $X_t$ has at most one component isomorphic to $M$.
* At each occurrence its centralizer in $X_t$ has 2-rank at
  least two.

Other component types, including other covers of the same simple
group, are allowed. Let $\Delta$ be the set of such $t$, and
write $M_t,K_t,Q_t,R_t$ as in P at those $t$. The occurrence
is unique so $M_t\triangleleft X_t$ and $K_t,R_t\triangleleft H_t$.
Call commuting $a,b\in\Delta$ **matched** when $b\in R_a$.
An unmatched commuting pair is called a crossing. A crossing
is large on the $a$ side if $C_{R_a}(b)$ contains a four.
Such a four can be taken through $a$ by centrality.

**Theorem C.** Either there is a large crossing, or the following
all hold.

1. There are no crossings.
2. For $P\in\operatorname{Syl}_2(G)$ there is a $t\in Z(P)\cap\Delta$.
   The subgroups $P\cap K_t$ and $P\cap R_t$ are strongly closed
   in $P$. Their intersection contains a nontrivial strongly
   closed elementary abelian subgroup $V(P)$ mapping isomorphically
   onto $\Omega_1 Z(M_t)$.
3. The automorphism group of $M$ fixes no nonidentity element
   of $\Omega_1 Z(M)$ globally. If $M$ has a noncentral
   involution, $V(P)$ misses an involution of $P$.

Thus a large crossing is compulsory when $M$ is simple, when
$Z(M)$ is cyclic or more generally when $\operatorname{Aut}(M)$
fixes a central involution of $M$. With the elementary abelian
strongly closed conclusion S of [T05.N §1](../T05/NormalClosure.md)
on $G$ it is compulsory for the remaining covers as well.
The first three cases are independent of T05.

At a large crossing, take $F\le C_{R_a}(b)$ a four through $a$.
For all $f\in F^\#$ one has $f\in\Delta$, $F\le R_f$ and
$R_f\cap R_b$ odd. In particular $F$ acts faithfully on $M_b$,
and $b$ acts nontrivially on each $M_f$. In this whole result
the odd kernels are unrestricted.

**Restriction.** One may instead take any nonempty union $\Delta$
of conjugacy classes of occurrences, provided each of those
occurrences satisfies the rank bound and uniqueness, and every
involution of every $R_t$ for $t\in\Delta$ belongs to $\Delta$.
No rank bound is then needed outside this union. Indeed the
comparison below stays in the union by this assumption. The
additional points used in §§3–7 either come from these $R_t$
or are conjugate to points already in the union.

## 2. Local comparisons

For every $a\in\Delta$ and involution $b\in R_a$, the single-edge
argument of [P §2](01-ProjectedSelection.md) gives $b\in\Delta$
and $a\in R_b$. Indeed an interchanged pair would give two
components isomorphic to $M$ at $b$. So matching is symmetric.
In particular the following identities hold for matched $a,b$:
$$
 C_{R_a}(b)=C_{R_b}(a),\qquad
 C_{K_a}(b)^{(\infty)}=C_{K_b}(a)^{(\infty)}.                  \tag{C1}
$$
In the common centralizer a 2-element belongs to $K_a$ if and
only if it belongs to $K_b$. This is because each indicated
last derived group has odd index in its fixed group by surjectivity
onto the perfect component. The common subgroup in (C1) identifies
the two quotient components. These conclusions use no maximum
on projected ranks.

At a crossing $a,b$ the intersection $R_a\cap R_b$ has odd
order. Indeed a common involution $c$ would imply $a,b\in R_c$
and then $b\in R_a$ by (C1). For $F$ as above, each $f\in F^\#$
is matched with $a$, and $F\le R_f$ by (C1). A match of $f$ with
$b$ would imply $b\in R_a$, again by (C1). This proves the
assertions about the large crossing.

## 3. Consequences of having only small crossings

Suppose until §7 that there is no large crossing on either side.
For each $i\in\Delta$ put bars on images in $X_i$ and let
$\Delta_i$ be the set of images of members of $\Delta\cap H_i$.
Every involution above such an image belongs to $\Delta$ by
Sylow conjugacy above its group of order two. Each involution
of $Q_i$ belongs to $\Delta_i$. Moreover
$$
                       \Delta_i\cap M_i\subset Z(M_i).         \tag{C2}
$$
Indeed an involution $u\in H_i$ projecting into $M_i$ centralizes
$Q_i$ modulo $U_i$. Every element of $Q_i$ has a fixed lift in
$R_i$ under $u$ by parity on the odd fibre. Thus $C_{R_i}(u)$
contains a four by Sylow lifting. For $u\in\Delta$ this forces
a match, proving (C2).

For a crossing $i,j$ let $E=\langle i,j\rangle$. At $i$ take
a $j$-invariant Sylow 2-subgroup $T$ of $R_i$, by intersecting
with a Sylow subgroup of $R_i\langle j\rangle$ through $j$.
The group $C_T(j)$ has the sole involution $i$ and is proper
in $T$. On its left cosets in $T$ the action of $j$ fixes a
second coset by parity. A representative $x$ has
$x^{-1}x^j\in C_T(j)$ nontrivial and inverted by $j$, hence
equal to $i$. We obtain
$$
                       j^x=ij,\qquad x\in R_i.                \tag{C3}
$$
The same argument at $j$ proves that $i,j,ij$ are conjugate.
All their pairs are crossings, by the subgroup property of
$R_i,R_j$ and symmetry. Thus the same argument applies at
each of the three points of $E^\#$, giving all transpositions
in the action of $N_G(E)$.

For matched distinct $i,j$ one has $ij\in\Delta$ simply by
$ij\in R_i$. Consequently $\Delta$ is closed under products
of distinct commuting members. The same holds for $\Delta_i$,
by lifting a four through $U_i$ and using Sylow conjugacy.
In particular, for a crossing $i,j$ the centralizer of
$\bar j$ in $Q_i$ has sole involution $\bar i$: a commuting
lift of each involution is available in $C_{R_i}(j)$ by fixed
lifting and Sylow conjugacy, and $i$ is central in $H_i$.

## 4. A root in the component

Fix a crossing $i,j$, put $k=ij$, and work in $X_i$. In
$L=M_i\langle\bar j\rangle$, $\bar j$ is noncentral modulo
$O(L)$ since its commutators with $M_i$ belong to $M_i$,
which has trivial odd core, and its action is nontrivial.
By [III.1 on isolated involutions](../../RankTwo/01-isolation.tex#L795)
there is a distinct commuting conjugate of $\bar j$ by $M_i$.
Their product belongs to $M_i\cap\Delta_i$ and so to $Z(M_i)$
by (C2). As it commutes with $\bar j$ it equals $\bar i$.
In particular $\bar i\in Z(M_i)$.

Now apply III.1 in $L/\langle\bar i\rangle$. The image of
$\bar j$ is still noncentral modulo the odd core. Indeed
$M_i/\langle\bar i\rangle$ has trivial odd core by its
2-group centre and nonabelian simple quotient. An action trivial
modulo $\langle\bar i\rangle$ on $M_i$ would be trivial on the
perfect group, by taking the central displacement homomorphism.
Hence a conjugate $\bar j'$ by $M_i$ is distinct and commuting
modulo $\langle\bar i\rangle$. It cannot commute with $\bar j$
itself, by the preceding product argument. Thus
$$
            r=\bar j\bar j'\in M_i,\qquad
            r^2=\bar i,\qquad r^{\bar j}=r^{-1}.              \tag{C4}
$$
In particular $\bar j r$ is a conjugate of $\bar j$.
This argument does not require a restriction on the rank
of $Z(M_i)$.

## 5. The common centralizer and its three cyclic groups

Continue with $E=\langle i,j\rangle$ as above. Put
$D=C_G(E)$, $Y=D/O(D)$, and identify $E$ with its image in $Y$.
For $h\in E^\#$ let $A_h$ be the image of $D\cap R_h$ in $Y$.
These are normal in $Y$. They are pairwise disjoint. Indeed
before projection the intersections have odd order, and their
images still intersect in odd order by the product order
formula and oddness of the projection kernel. Such intersections
are normal in $Y$, so trivial. In particular the $A_h$ commute
pairwise.

For each $h$ take a 2-element $x_h\in R_h$ inducing the
transposition on $E^\#-\{h\}$ given by (C3). The following
holds for **every** such choice. By $D\le H_h$ and normality
of $R_h$ in $H_h$ we have
$$
        [Y,x_h]\le A_h,\qquad x_h^2\in D\cap R_h.             \tag{C5}
$$
For $h=i$ the subgroups $A_j,A_k$ therefore have equal
images modulo $A_i$. They commute, so this common image is
abelian. By disjointness each is abelian. This applies to all
three. Their odd parts vanish by normality in $Y$. Each has
a unique involution, namely its own point, because $D\cap R_h$
has just that involution and the projection kernel is odd.
Hence they are cyclic 2-groups of the same order.

Writing a generator $u$ of $A_j$ as $u^{x_i}=u v$, the element
$v$ generates $A_i$. Otherwise a nontrivial power of $u$
would be fixed and lie also in $A_k$. Since $x_i^2$ fixes $u$
by (C5), it follows that $v^{x_i}=v^{-1}$. In particular:
$$
 \begin{aligned}
      &x_i\ \text{inverts } A_i,\qquad x_i^2 O(D)\in\{1,i\},\\
      &\text{each } y\in Y\ \text{acts by the same exponent on }
                  A_i,A_j,A_k .
 \end{aligned}                                                \tag{C6}
$$
For the second assertion, conjugate $uv\in A_k$ by $y$ and
compare both coordinates in $A_j\times A_i$.

The projection $D\to C_{X_i}(\bar j)$ is onto by parity,
with odd kernel $D\cap U_i\le O(D)$. Thus $Y$ identifies
with this latter centralizer modulo its odd core, and $A_i$
with the image of $C_{Q_i}(\bar j)$. By (C3) and (C4),
$r\bar x_i$ centralizes $\bar j$. Write $y$ for its image in
$Y$. Since $r\in M_i$ centralizes $Q_i$, the action of $y$
inverts $A_i$ and so also $A_j$ by (C6). As $y^{x_j}=y w$
for some $w\in A_j$, we get $(y^2)^{x_j}=y^2$. But
$y^2=i x_i^2 O(D)$ is $1$ or $i$, and $x_j$ moves $i$.
Consequently $x_i^2 O(D)=i$. Since $x_i$ is a 2-element and
$i$ centralizes it, $x_i^2=i$ already in $H_i$.

Record the result in $X_i$. Write $e=\bar i$. For **any**
$u\in\Delta_i-Q_i$ the following statements hold:
$$
 \begin{gathered}
  C_{Q_i}(u)\text{ has cyclic Sylow 2-subgroups},\\
  p\in Q_i\text{ a 2-element},\quad u^p=ue
       \ \Longrightarrow\ p^2=e,\quad
       p\text{ inverts every }p\text{-invariant 2-subgroup of }
                       C_{Q_i}(u).                            \tag{C7}
 \end{gathered}
$$
Indeed lift $u$ to an involution $j\in\Delta\cap H_i$, giving
a crossing. A 2-element $p$ as above lifts in $R_i$ to an
element sending $j$ to $ij$, by conjugating the resulting
involution to $ij$ over its order-two image using $U_i$.
One can take the 2-part of that element, since the permutation
on $E$ has order two and the given image has 2-power order.
Now use (C6) and the square calculation, projecting back to
$X_i$. The map to $A_i$ on $C_{Q_i}(u)$ has odd kernel, so
inversion holds on each indicated invariant 2-subgroup.

## 6. A second displacement

Work wholly in $X_i$ for a supposed crossing $i,j$. Set
$b=\bar j$, $e=\bar i$. Take a $b$-invariant Sylow 2-subgroup
$P$ of $Q_i$. In this section this letter denotes a local Sylow
subgroup, of rank at least two. Put $A=C_P(b)$, cyclic by (C7).
The same fixed-coset argument as in (C3) supplies $x\in P$
with $x^{-1}x^b=e$. By (C7) we have $x^2=e$ and $x$ inverts
$A$, which it normalizes since $b^x=be$. Consequently
$B=\langle A,x\rangle$ has sole involution $e$, and $B<P$.
Also
$$
                 B=\{q\in P:q^{-1}q^b\in\langle e\rangle\}.
$$
This follows from the definition of $A$ and the displacement
of $x$.

We first show that the root $r$ of (C4) lies outside $Z(M_i)$.
Otherwise $r$ belongs to $Q_i$ and is central in $Q_i$ since
$Q_i$ centralizes $M_i$. Hence $r\in Z(P)$, and $b^r=be$.
By (C7) this forces $|A|=2$. Choose a maximal $b$-invariant
cyclic subgroup $T=\langle h\rangle$ in $P$ containing $r$.
It is proper by the rank assumption. By normalizer growth
$N_P(T)/T$ is nontrivial, so its involutions have a fixed
member $qT$ under $b$, by parity. Write
$$
       h^b=h^\alpha,\quad h^q=h^\beta,\quad
       q^b=q h^\gamma,\quad q^2=h^\lambda .
$$
Since $b$ inverts $r$ of order four and $q$ centralizes it,
$\alpha\equiv-1$ and $\beta\equiv1$ modulo four.
If $\gamma$ were even, the congruence
$(1-\alpha)u=\gamma$ modulo $|T|$ would have a solution.
This would put $q h^u\in A\le T$, impossible. Thus $\gamma$
is odd. Squaring the relation for $q^b$ gives
$(\alpha-1)\lambda\equiv(\beta+1)\gamma$ modulo $|T|$,
so $\lambda$ is odd as well. Now $\langle q\rangle$ is a
larger $b$-invariant cyclic subgroup through $T$, a contradiction.
This proves $r\notin Z(M_i)$, equivalently $r\notin Q_i$.

Take a nonidentity fixed left coset of $B$ in $P$ under $b$,
again by parity, and write $d=q^{-1}q^b\in B$ for the
displacement of a representative $q\notin B$. It cannot lie
in $A$, since it is inverted by $b$ and would then be $1$ or
$e$. Thus $d\in xA$, $d^2=e$, and $b d$ is conjugate to $b$
(use $b^q=b d^{-1}$, or conjugate further by $b$). On the
other hand $br$ is conjugate to $b$ by (C4). The product of
these two involutions is $r^{-1}d$, an involution since $r,d$
commute, have equal square and $r\notin Q_i$.

For any displacement $d$ just obtained and root $r$ as in
(C4) outside $Z(M_i)$, the involution $r^{-1}d$ belongs to
$\Delta_i-Q_i$ by closure, since it acts on $M_i$ by the
noncentral $r^{-1}$. It acts on $P$ by $d$. Hence by (C7)
$C_P(d)$ is cyclic, and each $p\in N_P(\langle d\rangle)
-C_P(d)$ has square $e$ and inverts $C_P(d)$, as it sends
$r^{-1}d$ to $(r^{-1}d)e$.

Put $N=N_P(\langle d\rangle)$. It strictly contains
$\langle d\rangle$ by normalizer growth. If $N=C_P(d)$,
or if $|C_P(d)|>4$, the subgroup $\langle d\rangle$ is
characteristic in $N$, since all elements outside that cyclic
centralizer have order four, and inside the cyclic centralizer
the order-four subgroup is unique. In the second case the
centralizer is generated by the elements of order greater than
four. This would give $N=P$ by normalizer growth, impossible
as $N$ has only one involution. Necessarily $N$ is quaternion
of order eight. This argument applies to each such displacement.

The action of $b$ normalizes $N$ and stabilizes $\langle d\rangle$.
The larger normalizer $N_P(N)>N$ permutes the three order-four
subgroups of $N$ as a group of order two, with $\langle d\rangle$
moved (its stabilizer is $N$). Since $b$ normalizes this
permutation group and stabilizes a moved point, it fixes all
three points. On a quaternion eight an automorphism fixing
each order-four subgroup is inner, by the four sign choices
on two generators. So $b$ acts there as conjugation by a
generator $a$ of one of the two order-four subgroups other than
$\langle d\rangle$, since $b$ inverts $d$. In particular
$\langle a\rangle\le A$. Since $B=\langle A,d\rangle$ and
$a$ commutes with $A$, the action of $b$ on all of $B$ is
also conjugation by $a$.

Choose $q\in N_P(B)-B$. The displacement $d'=q^{-1}q^b$
acts on $B$ by conjugation by $(a^q)^{-1}a$. It therefore
belongs to $B$ since $C_P(B)\le C_P(d)=\langle d\rangle\le B$.
In fact the discrepancy lies in $Z(B)=\langle e\rangle$.
As $q\notin B$ we have $d'\notin A$, by the same displacement
test used for $d$. Thus $\langle a\rangle$ is moved by $q$.
If $|A|>4$, then $A$ is characteristic in $B$, generated by
its elements of order greater than four, impossible. Hence
$A=\langle a\rangle$ and $B=N$. Now $q$ transposes two of
the three order-four subgroups of $N$. The product
$(a^q)^{-1}a$ generates the third one, fixed by $q$, as does
$d'$ since the discrepancy is central.
Then $d'\in N-\langle a\rangle$ has square $e$,
$b^{q b}=b d'$ and the preceding argument gives
$N_P(\langle d'\rangle)$ quaternion of order eight. Yet it
contains $N$ and $q$, a contradiction.

## 7. No crossing

There are now no crossings at all. Every 2-subgroup $P$ meeting
$\Delta$ contains a member of $\Delta$ in its centre. To see
this, maximize $|C_P(t)|$ for $t\in P\cap\Delta$ and write
$T=C_P(t)$. The intersection $Z(T)\cap\Delta$ together with
$1$ forms a nontrivial elementary abelian subgroup by product
closure. It is invariant under $N_P(T)$. If $T<P$, parity on
its nonidentity elements gives one centralizing $N_P(T)>T$,
contrary to maximality.

Take $P\in\operatorname{Syl}_2(G)$, which meets $\Delta$ by
Sylow conjugacy, and $t\in Z(P)\cap\Delta$. Form
$$
        J=P\cap K_t,\qquad D=P\cap R_t,\qquad
                    V(P)=\Omega_1(J\cap D).
$$
Both $J,D$ are independent of this choice by (C1). They are
Sylow at two in $K_t,R_t$ respectively since $P\le H_t$ and
both groups are normal there. Their projections are the
intersections of $\pi_t(P)$ with $M_t,Q_t$ by odd index of
$K_t$ in the full preimage and the definition of $R_t$.
Thus $J\cap D$ maps isomorphically to $Z(M_t)$ since this
normal 2-subgroup of $X_t$ lies in $\pi_t(P)$. In particular
the intersection is abelian.

For $x\in P$ and $x^g\in P$ both $t$ and $s=t^{g^{-1}}$
belong to $C_G(x)$. Take a Sylow 2-subgroup $T$ of $C_G(x)$
through $t$ and conjugate $s$ into $T$ by some $h\in C_G(x)$.
There is a member $z\in Z(T)\cap\Delta$ as just proved.
The consecutive pairs along $t,z,s^h$ are matched, allowing
coincidences. Since $x$ centralizes all three, (C1) gives
$$
        x\in K_t\ \Longleftrightarrow\ x\in K_{s^h}\
                     \Longleftrightarrow\ x^g\in K_t,
$$
and the same holds for $R_t$. Thus $J,D$ are strongly closed
in $P$, and so is $V(P)$ by preservation of order. The first
two subgroups are nontrivial. By [Theorem S](02-Separation.md)
their intersection is nontrivial. Hence $V(P)\ne1$.

In the same argument for $x\in V(P)$, the component
isomorphisms along $t,z,s^h$ carry the projection of $x$
to the projection of that very element at each step. Indeed
the common last derived group in (C1) contains $x$ by odd
index. Composing with conjugation by $h^{-1}g$ yields an
automorphism of $M_t$ taking $\pi_t(x)$ to $\pi_t(x^g)$.
Thus any nonidentity element of $\Omega_1 Z(M_t)$ fixed
by every automorphism would have a unique lift $x\in V(P)$
with no distinct conjugate in $P$. In particular $x\in Z(P)$.
Any commuting conjugate can be moved into $P$ inside $C_G(x)$
by Sylow conjugacy, so $x$ is isolated, contrary to III.1.
Finally a noncentral involution of $M_t$ can be conjugated
into $\pi_t(J)$ and lifted into $J$, giving an involution
outside $V(P)$. This proves Theorem C.

For the conditional corollary using T05, there is no need for
a separate catalogue test for noncentral involutions. If
$V(P)=P$, then $\pi_t(J)\le Z(M_t)$ is Sylow in $M_t$.
This would give odd order for the nonabelian simple quotient
of $M_t$, contrary to I.11. The Suzuki and unitary alternatives
have soluble involution centralizers by [II.2, point
stabilizers](../../Embedding/02-models.tex#L709). Indeed a
nonidentity involution lies in a Sylow subgroup, so has just
its unique fixed point, and its centralizer belongs to the
soluble point stabilizer. This contradicts the perfect image
$M_t$ in $X_t$.

The passage to the large crossing is independent of any
claim that an odd core is central. Its use as input to
recognition requires the additional analysis of the faithful
action on $M_b$. Arithmetic conventions and witnesses are
given in [03-Transfer](03-Transfer.md).
