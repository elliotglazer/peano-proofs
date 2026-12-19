# A second component in the normalizer of a universal lift

## 1. Hypotheses and result

Use [Universal](Universal.md) at its rank-at-least-two exit.
Put $K$ for the selected perfect subgroup,
$I=O(K)$, $M=K/I$, $N=N_G(K)$, $C=C_G(K)$, and
$$
             \rho:N\longrightarrow\operatorname{Aut}(K)
$$
for conjugation with kernel $C$. Here and below $O$ means
the odd core. Every involution $t$ of $C$ exhibits $K$ as
the canonical lift of a component of $X_t=C_G(t)/O_t$,
where $O_t=O(C_G(t))$. In particular $I\le O_t$.

Suppose at some such $t$ there is a **different** component
of $X_t$ isomorphic to $M$, with canonical lift $L$. This
includes the case of a distinct conjugate of $K$ sharing
a centralizing involution. The two canonical lifts normalize
one another and
$$
                      [K,L]\le I\cap O(L).
$$
Indeed each normalizes the other's image component and
hence the characteristic perfect subgroup of its preimage.
Their images commute. The problem here is the case
$$
                  B=[K,L]\ne1,\qquad J=\rho(L).            \tag{1}
$$
Then $J$ is perfect and nontrivial. The simple quotient
order is maximal as in [Selection](Selection.md).

We prove the following conclusions.

* At **every** involution $u\in C$ there is a unique
  canonical lift $L_u$ from a component of $X_u$ different
  from the one for $K$, with $\rho(L_u)=J$. Its quotient
  modulo the odd core is isomorphic to $M$, and
  $[K,L_u]=B$. In particular $L_t=L$.
* $[C,L_u]\le O(C)$ for every $u$. All these lifts have
  the same image modulo $O(C)$. The subgroup
  $T=\langle L_u:u\in C,\ |u|=2\rangle$ is a perfect
  subnormal subgroup of $N$ with
  $T/O(T)\cong M$, canonical for a component of $N/O(N)$,
  and
  $$
        [C,T]\le O(C),\qquad [K,T]=B,\qquad
        L_u=C_T(u)^{(\infty)}.                             \tag{2}
  $$

The argument uses no assertion
that the outer groups of larger simple sections of $N$
are soluble. The proof of (2) in particular allows
$C\cap L_u$ to have even order.

## 2. Moving the action across an edge

At $t$ write $N_t=N\cap C_G(t)$ and $C_t=C\cap C_G(t)$.
In $X_t$ the image of $N_t$ is the stabilizer of the
image of $K$, by the canonical definition. It contains
the layer $E(X_t)$. The image of $C_t$ is normal in that
stabilizer. It cannot contain the component from $L$,
since then $L\le C_t O_t$ and perfectness and odd-order
solvability would put $L$ in $C_t$. Hence it centralizes
that component by the component dichotomy.

Take another involution $u\in C$ commuting with $t$.
It follows that $u$ normalizes $L$ and acts trivially
on $L/O(L)$. Put $D=C_L(u)^{(\infty)}$. Then
$$
                  \rho(D)=\rho(L)=J.                       \tag{3}
$$
Indeed for $l\in L$ the displacement $l^{-1}l^u$ belongs
to $O(L)\cap C$. Every coset of that subgroup in $L$
therefore has an $u$-fixed representative, by odd order.
Now use perfectness of $J$.

In $X_u$ the image of $D$ is a component or a diagonal
of two interchanged components by [Universal §§1–2](Universal.md).
It normalizes the image of $K$. Its supporting factors
are contained in the image of $N_u=N\cap C_G(u)$,
which contains the entire layer. An interchanged pair
would be moved by $t\in C_u=C\cap C_G(u)$. The image
of $C_u$ is normal in that stabilizer, so each moved
factor belongs to the image of $C_u$, since it does
not centralize it. This would put $D\le C_u O_u$ and
then $D\le C$ by perfectness, contrary to (3). The
single component cannot be the image of $K$, since
$t$ centralizes $K$ and transfer to that component
would give
$D=C_K(t)^{(\infty)}=K$ by Universal §3. But $D\le L$
and their images at $t$ are on distinct components.

Let $L_u$ be its canonical lift. Thus
$$
     D=C_L(u)^{(\infty)}=C_{L_u}(t)^{(\infty)},\qquad
     L=D O(L),\qquad L_u=D O(L_u) .                         \tag{4}
$$
Since $t$ centralizes $D$ and belongs to $C$, (3)
applied at the other end gives $\rho(L_u)=J$. Equation
(1) and the definition of the action on $K$ then give
$[K,L_u]=B$ as an equality of actual subgroups.

Uniqueness follows because two distinct such components
at $u$ would have their canonical lifts normalizing one
another with odd commutator. Their images could not both
be the same nontrivial perfect group $J$. Consequently
the construction applies along every edge inside $C$,
and $L_u^g=L_{u^g}$ for $g\in C$ whenever the groups
are defined. Choose a Sylow 2-subgroup of $C$ through
the original $t$. A central involution in it and then
every involution in it admit this construction. All
involutions of $C$ are covered by conjugacy. In particular
$C_C(u)$ normalizes $L_u$ and
$$
            [C_C(u),L_u]\le O(L_u)\cap C,\qquad
            |C_{L_u}(v):C_{L_u}(v)^{(\infty)}|
                          \text{ odd}                      \tag{5}
$$
for any commuting involutions $u,v\in C$. The first
inclusion follows by the normal subgroup argument at
the beginning of the section. The second follows from
(4). For $u=v$ it follows from perfectness.

## 3. Labels on a common central kernel

Write $M_u=L_u/O(L_u)$ and $J_0=J/O(J)$. The map
$M_u\to J_0$ induced by $\rho$ is onto with central
kernel. Indeed the image of $O(L_u)$ is contained in
$O(J)$ and $J$ is nontrivial and perfect, hence not
soluble. Thus the kernel in $M_u$ is proper and central.

All $M_u$ have canonical identifications over $J_0$.
For commuting $u,v$ the two maps from (4) identify
$D/O(D)$ with both $M_u$ and $M_v$, compatibly with
$\rho$. For $C$-conjugate involutions use conjugation,
which also preserves $\rho$. These steps connect all
the involutions as above. Uniqueness holds because an
automorphism of $M_u$ acting trivially on $J_0$ has
central displacements, hence is trivial by perfectness.

Suppose $p$ is an involution of $C$ with $p\in L_p$.
Then
$$
                          p O(C)\in Z(C/O(C)).             \tag{6}
$$
In fact if $q=p^g$ commutes with $p$, for $g\in C$,
then $q\in L_q$ and $q\in L_p$ by (4)–(5). The image
of $q$ from $M_q$ corresponds to the image of $p$
in $M_p$ by conjugation. It also corresponds to the
image of $q$ in $M_p$ by (4), since $q$ lies in the
common perfect subgroup by (5). Thus $p,q$ have the
same image in $M_p$. They commute and the kernel is
odd, so $p=q$. Apply the isolated-involution theorem
[III, Chapter 1](../../RankTwo/01-isolation.tex).

In this situation
$$
             C=C_C(p)O(C),\qquad O(C_C(p))\le O(C).       \tag{7}
$$
The first equality is the last assertion of that theorem
and the second follows by taking the image in $C/O(C)$.

## 4. Centralizing the other centralizer modulo its odd core

For every involution $u\in C$ apply
[FixedAction §§1,7](../outer/FixedAction.md) to the action
of the perfect group $L_u$ on $C$, with distinguished
automorphism conjugation by $u$. These actions commute.
The subgroup $O(L_u)\cap C$ is odd and normal in $C_C(u)$
by (5) and the normalization proved there, so
$$
       [L_u,C_C(u)]\le O(C_C(u)).
$$
The fixed-action theorem gives $[L_u,C]\le O(C)$, the
conclusion (9) below. This also covers $u\in Z(C)$, where
the displayed inclusion already gives (9). Continue with §5.

### An alternative using noncentral involutions

For comparison there is a direct proof when
[Noncentral](../../B5/Noncentral.md) applies on the
selected quotient.

Assume now $M$ has a noncentral involution. Take
$P\in\operatorname{Syl}_2(C)$ and $u\in Z(P)$ an
involution. By (5), $P$ normalizes $L_u$, acting
trivially modulo $O(L_u)$. Choose a Sylow 2-subgroup
$Q$ of $L_u$ normalized by $P$, by parity of the number
of such subgroups. Then $[Q,P]=1$ by (5), and $Q$
contains an involution $x$ projecting noncentrally in
$M_u$. In particular $x\notin C$.

Every involution $p\in C$ commuting with $x$ satisfies
$$
                              x\in L_p .                   \tag{8}
$$
Indeed $P$ is Sylow in $C_C(x)$, so some conjugate
of $P$ by $C_C(x)$ contains $p$. The corresponding
conjugate $u'$ of $u$ commutes with $p$ and $x\in L_{u'}$.
Now (4)–(5) give (8). Conjugating (8) gives the same
assertion for all $C$-conjugates of $x$.

Take any $g\in C$ such that $h=xx^g$ has even order.
Its involution power $p$ belongs to $C$ and commutes
with both involutions. Thus $x,x^g\in L_p$ by (8),
so $p\in L_p$ and (6)–(7) apply. In $M_p$ the image
of $h$ is central, since $h\in C$ and $M_p\to J_0$
has central kernel. As $x$ inverts $h$,
$$
               h^2\in C\cap O(L_p)\le O(C_C(p))\le O(C).
$$
Here the first inclusion on the right uses the
normalization in (5). Consequently $h$ has 2-part
two and $hO(C)=pO(C)$.

Let $Z=Z(C/O(C))[2]$ be the elements of the center
killed by two, and let $C_0$ be their preimage in $C$.
Then $O(C/C_0)=1$. Indeed a normal odd subgroup there
would lift to a normal subgroup of $C/O(C)$ with
central Sylow 2-subgroup $Z$. Its characteristic normal
odd complement by transfer contradicts $O(C/O(C))=1$
unless the odd subgroup is trivial.

Work in $C\langle x\rangle/C_0$. The image of $x$ is
isolated. All conjugates there come from $C$-conjugates.
For a distinct commuting conjugate the product would
have order two, while the preceding calculation sends
every even-order product to the identity. The odd core
of this group is trivial since the subgroup $C/C_0$
has index two. The same isolated-involution theorem
gives $[x,C]\le C_0$.

The normal closure of $x$ in $L_u$ is all of $L_u$.
It maps onto $M_u$ by noncentrality, so has solvable
quotient in a perfect group. Therefore $L_u$ acts
trivially on $C/C_0$. It fixes $Z$ pointwise as well.
Indeed every member of $Z$
has a representative in $P$ by Sylow surjectivity,
and $[x,P]=1$. Thus $x$ fixes $Z$ pointwise and so
does its normal closure, since $Z$ is characteristic.
An automorphism fixing $Z$ pointwise and inducing the
identity modulo $Z$ on $C/O(C)$ lies in an abelian
group of central corrections. Its displacements form
a homomorphism into $Z$, and composition adds the maps.
Perfectness gives
$$
                           [L_u,C]\le O(C).                \tag{9}
$$

For any involution $v\in P$, (4) gives a subgroup of
$L_u\cap L_v$ surjecting onto $M_v$. Its action on
$C/O(C)$ is trivial by (9). Perfectness and the odd
kernel therefore give (9) for $L_v$. Conjugacy by
$C$ gives (9) for all the lifts.

## 5. A single larger perfect subgroup

The lifts $L_u$ all have the same image modulo $O(C)$.
Indeed they all lie in $L C$ since they have the
same image $J$ under $\rho$. Modulo $O(C)$ the product
$L C$ is a commuting product by (9). The image of
each $L_u$ centralizes the image of $C$, so lies in
the product of the image of $L$ with the center of
the image of $C$. By perfectness it lies in the
image of $L$. Interchanging the two gives equality.
Hence for $T=\langle L_u:u\in C,\ |u|=2\rangle$,
$$
                 T=L_u\bigl(T\cap O(C)\bigr)
                           \quad\text{for every }u .       \tag{10}
$$
It is perfect and $T/O(T)\cong M_u\cong M$. In fact
the normal odd kernel in (10) leaves a group isomorphic
to $L_u/(L_u\cap O(C))$, whose odd core has preimage
$O(L_u)$ in $L_u$. Also (9) gives $[C,T]\le O(C)$,
and $\rho(T)=J$ gives $[K,T]=B$.

To see subnormality in $N$, for every $g\in N$ the
image $J^g$ occurs at $t^g\in C$ and hence at $t$
by §2, with its own unique lift there. Distinct such
images normalize one another because their lifts
at $t$ normalize one another. The stabilizer of
$J$ in $N$ normalizes $T$, by the uniqueness of
all $L_u$ and $C\triangleleft N$. Thus the $N$-conjugates
of $T$ normalize one another, so $T$ is normal in
their product, itself normal in $N$. Its image in
$N/O(N)$ is an actual component, since a subnormal
odd subgroup of $N$ lies in $O(N)$. The terminal
derived subgroup of the preimage $T O(N)$ is $T$.

Finally $C_T(u)$ contains $L_u$, and by (10)
$$
          C_T(u)=L_u\, C_{T\cap O(C)}(u).
$$
The second factor here is odd and normalized by
$L_u$. Also $C_{O(C)}(u)\le C_C(u)$ normalizes
$L_u$ by (5). Thus the quotient by $L_u$ is
soluble, giving $C_T(u)^{(\infty)}=L_u$. This
proves (2).

## 6. What has and has not been transferred

An edge of the original problem supplies two universal
conjugates $K,L$ with an involution centralizing both.
When they do not commute, (1)–(2) hold in both directions.
The common odd subgroup $B$ lies in $K\cap L$ and is
fixed pointwise by both $C_G(K)$ and $C_G(L)$. Moreover
$$
                        [B,K]=B=[B,L].
$$
For instance $[B,K]$ is normal in $K L$. Modulo it
the displacement of a member of $K$ by a fixed member
of $L$ takes values in the central subgroup $B/[B,K]$
of the image of $K$. This gives a homomorphism out of
the perfect $K$, which is trivial. Interchange the
roles for the other equality.

The subgroup $T$ in (10) need not yet be a canonical
lift **in an involution centralizer**. Its centralizer
in $C$ might have odd order. Maximality of $|K|$
among the original lifts therefore cannot by itself
be used to identify $T$ with $L$. When $T=L$ and
$L$ is a conjugate of $K$, all the $L_u$ need not
yet have order $|T|$ either. These distinctions matter
for trying to rule out (1), or proving tightness by
a different argument.

All transfers use only the original simple order
maximum. The noncentral involution premise is confined
to the alternative proof in §4. The subgroups and all conjugates
involved are in the original finite table. The
identifications over $J_0$ need at most a pair of
commuting edges and a conjugation in $C$. Every
quotient and normal closure fits the arithmetic
bounds of [I, Chapter 1](../../OddOrder/01-arithmetic.tex).
