# A point stabilizer modulo its odd core

## 1. Statement and induction

Let $G$ be finite nonabelian simple, $P$ a Sylow 2-subgroup
and $A\le Z(P)$ an elementary abelian **strongly closed**
subgroup of order $q\ge4$. Write $O$ for the odd core.
Suppose there is a proper subgroup $M$ such that
$$
         N_G(P)\le M,\qquad C_G(a)\le M\quad(a\in A^\#),
         \qquad A\,O(M)\triangleleft M.                       \tag{1}
$$
Then every involution of $G$ is conjugate to a member of
$A^\#$, the subgroup $M$ is strongly embedded and its
odd core is trivial. In particular $G$ and its point action
are one of the three groups in [II.12](../../Embedding/12-recognition.tex)
with parameter $q$. The proof uses the following result of
[Separated](Separated.md), [FixedLines](FixedLines.md),
[SuzukiLines](SuzukiLines.md), [SuzukiForms](SuzukiForms.md),
[UnitaryLines](UnitaryLines.md) and [UnitaryOverlap](UnitaryOverlap.md).
If distinct conjugates of $A$ have no commuting nonidentity
members, every involution is conjugate into $A$.
That proof uses induction only in the separated case.
We now induct on the simple group order for (1) itself.

Let $\Omega$ be the cosets of $M$ with $d=|\Omega|$,
$H_i$ the stabilizer of $i$, $W_i=O(H_i)$ and
$D_i=A_i W_i$ the translate of the normal subgroup
in (1), using a chosen translate $A_i$ of $A$.
Put $I=(A^\#)^G$, $I_i=I\cap H_i$. These are exactly
the involutions of $D_i$, all conjugates under $W_i$
of members of $A_i^\#$. Indeed Sylow conjugacy in $H_i$
and strong closure give the first assertion, and conjugacy
in $D_i$ gives the second. The *label* of a member of $I_i$
is its image in $D_i/W_i$.

Each member $a$ of $I$ fixes just one point. If $a$ fixes
$i$, then $C_G(a)\le H_i$ by (1) and conjugacy just proved,
and $a$ belongs to a Sylow subgroup of $G$ inside $H_i$
whose normalizer lies there. If $a$ fixes two points,
match the two such Sylow subgroups by conjugacy in $C_G(a)$,
where both are Sylow by centrality. Their common normalizer
then fixes both points. To see the last uniqueness explicitly,
the original coset is the only coset fixed by $P$: any
translate of $M$ containing $P$ matches its Sylow to $P$
inside that translate, so the coset representative can be
chosen in $N_G(P)\le M$. Thus the points coincide.

In particular distinct points have no commuting members
of their attached sets $I_i$. The product of members at
distinct points has odd order. For if $a,b$ gave even order
$2e$, then $w=(ab)^e$ would commute with both and $aw$
would be conjugate to $a$ or $b$. Hence $a,aw\in I_i$
at the point of $a$ and $w\in I_i$, contradicting
commutation with $b$. Thus $I$ is one conjugacy class
by the argument of Separated §1. At one point two members
of $I_i$ have odd product if and only if their labels agree.

All nonzero labels at each point have the same number
$m$ of representatives in $I_i$, by transitivity on $I$
and point uniqueness. Hence $|I|=d(q-1)m$.
If there are no other involutions, point uniqueness proves
strong embedding. By II.12 the point stabilizer is the
corresponding root normalizer with trivial odd core. Indeed
the odd part acts faithfully on the normal root group,
so a normal odd subgroup must be trivial. We assume from
now on that other involutions exist, and call their set $Y$.

## 2. Counting with several representatives per label

For $y\in Y$, let $L_y=\Omega^y$ have size $f_y$.
The number is positive since $d$ is odd. At each $i\in L_y$
we can choose $A_i$ centralized by $y$: place $y$ in
a Sylow subgroup at $i$ and take the corresponding
translate of $A$. The members of $I_i$ commuting with
$y$ are all conjugates under $C_{W_i}(y)$ of members
of $A_i^\#$. Indeed $C_{D_i}(y)=C_{W_i}(y)A_i$ and
use Sylow conjugacy there. In particular for a label
represented by $a\in I_i$ centralizing $y$, its number
of $y$-fixed representatives is
$$
                  m_y(i,a)=|C_{W_i}(y):C_{W_i}(y,a)|.
$$
The involution $w=ya$ belongs to $Y$. Otherwise it would
belong to $I_i$ by commutation with $a$, so $y$ would be
an involution of $D_i$. The two fixed sets meet just at
$i$ since $a$ has a unique point. Importantly
$$
                     m_y(i,a)\ m_w(i,a)=m.                   \tag{2}
$$
To verify this, the right side is $|W_i:C_{W_i}(a)|$.
Take an elementary abelian series of $W_i$ invariant under
$\langle a,y\rangle$, using solubility by Part I and refining
characteristic abelian factors by prime and exponent.
Centralizer orders multiply by coprime fixed lifting.
On each factor the negative eigenspace of $a$ is the
direct sum of its $y$-fixed part and its $w$-fixed part.
This gives (2) including trivial actions.

For $b\in I$ the product $yb$ has even order $2e$ and
$e$ is odd. Indeed when $e$ is even, $u=(yb)^e$ gives
$bu$ conjugate to $b$ and commuting with it. Thus $u$
is attached at the point of $b$ and $y$ preserves that
point. There $y$ centralizes $D_i/W_i$, as the Sylow
subgroups centralize their associated $A_i$, so $(yb)^2$
is in the odd $W_i$, impossible. With $e$ odd, $yu$
is conjugate to $b$, and we have a unique expression
for the involution power as $u=ya$ with $a\in I$
commuting with $y$. Conversely $u=ya$ arises precisely
when $[u,b]=1$ and $ab$ has odd order.

The group $K_y$ generated by all attached involutions
centralizing $y$ is normal in $C_G(y)$. If $f_y>1$ it
acts transitively on those involutions, since distinct
points give odd products. Thus $m_y(i,a)$ is a common
number $m_y$ and $f_{ya}$ has one value $h$. For fixed
$a$ at $i$, count the possible $b$. At $i$ there are
$m_w(i,a)$, and at each other point of $L_w$ there are
$(q-1)m_w(i,a)$ by the same transitivity when $h>1$.
Therefore (2) gives
$$
       d(q-1)m=f_y(q-1)m_y m_w(i,a)\bigl(1+(h-1)(q-1)\bigr).
$$
In particular $h>1$ by faithfulness. Interchanging $y,w$
gives $h=f_y$ since $q>2$. There cannot be $f_y=1$:
all corresponding $w$ would also have $f_w=1$ and the
count label by label using (2) would give $d=1$.
Thus there is a common $f>1$ with
$$
                        d=f(1+(f-1)(q-1)).                    \tag{3}
$$

## 3. The simple action on a fixed set

Fix $y$, write $L=L_y$ and $K=K_y$. The group $K$
is perfect since it is generated by an involution class
containing a four. Each proper normal subgroup $N$ meets
the attached involutions centralizing $y$ trivially by
conjugacy. For such an involution $a$ at $i$ there is
no distinct commuting conjugate under $N$. Indeed $a^n$
would belong to $D_i$, so $aa^n\in N\cap D_i$ has odd
order since $N\cap D_i$ has no involution. Apply
[III.1](../../RankTwo/01-isolation.tex) in $N\langle a\rangle$
to obtain $[N,a]\le O(N)$. Thus for $U=O(K)$,
the group $K/U$ is quasisimple.

The subgroup $U$ fixes $L$ pointwise. For any $i\in L$
choose $A_i$ centralized by $y$. Its nonidentity members
have unique point $i$. Their fixed groups on $U$ generate
$U$ by four-group generation, proving the claim.
An element central modulo $U$ fixes $L$ as well since
it preserves the permutations induced by the attached
involutions, each with its unique point. Consequently
the action on $L$ is the faithful action of the simple
central quotient $J$ of $K/U$. The kernel is proper by
transitivity, so cannot be larger.

Here is the precise inheritance of (1) by $J$. Take a
Sylow subgroup of $K$ through $A_i$. Its image is Sylow
in $J$. The image of $A_i$ has full order $q$, since
its nonidentity elements move all other points of $L$.
It is central in that Sylow subgroup by embedding the
original Sylow subgroup into one of $G$ containing $A_i$.
It is also strongly closed there. In fact the preimage
of the Sylow subgroup of $J$ is the chosen Sylow subgroup
of $K$ times the action kernel. A conjugate mapping into
the Sylow subgroup can be brought into the chosen Sylow
by conjugation by that kernel, so its image belongs to
the image of $A_i$ by strong closure in $G$. The Sylow
normalizer and all the indicated centralizers in $J$
preserve $i$ by the unique fixed point. The preimage
in $K$ of the stabilizer of $i$ is $K\cap H_i$.
The normal subgroup $D_i\cap K$ there is
$A_i(W_i\cap K)$, with odd second factor, giving the
last condition of (1) after projection. This proves
the inheritance.

The group $J$ is smaller than $G$ since $K\le C_G(y)$.
Induction therefore identifies its action on $L$ with
one of the three models of II.12 of parameter $q$.
The $q-1$ nonzero labels at $i$ now correspond bijectively
to the nonidentity elements of the model attachment there.
Indeed $W_i\cap K$ acts trivially on $L$, since its image
is normal odd in the model point stabilizer. The attached
representatives in $K$ with a common label therefore
have identical images, and the chosen $A_i$ maps injectively.

## 4. Transitivity on the complement

The 2-part of $Z(K/U)$ is trivial. To apply FixedLines §2,
we check the lifting of the torus used there. At $i$ the
image of $D_i\cap K$ modulo $U$ is exactly the image
of $A_i$ since $W_i\cap K$ is normal odd in $K\cap H_i$,
and maps into the center of $K/U$, a 2-group. Hence
this image of $A_i$ is normal in the preimage of the
point stabilizer. For the Suzuki and unitary rows use
the invariant bilinear form argument and transfer in
FixedLines §2. In the projective row the preimage of
the model Sylow subgroup in $K/U$ is already a direct
product of that central kernel with the image of $A_i$,
so transfer again kills the kernel. Thus $K/U=J$.

Let $Q$ be Sylow in $K$ through $A_i$. It has order
$f-1$, all its involutions belong to $A_i$, and it
centralizes $A_i$. Therefore it acts regularly on
$L_{ya}-\{i\}$ for every $a\in A_i^\#$ by point uniqueness.
Every external point belongs to one such punctured
fixed set after allowing any $i$ and any attached
representative centralizing $y$, by the involution-power
argument of §2. The transitivity there on the attached
representatives now proves that $K$ acts transitively
on $\Omega-L$. In particular all $U$-orbits outside $L$
have one common length $s$.

## 5. Two orbits of the same odd size

Fix $i\in L$ and $a\in A_i^\#$ with $[A_i,y]=1$.
The group $U$ fixes $i$ and acts trivially on $D_i/W_i$.
Indeed it acts trivially on $L$, so preserves the model
elements at $i$ and hence their labels by §3. Thus
$[U,a]\le U\cap W_i$, and coprime fixed lifting gives
$$
                      U=(U\cap W_i)\,C_U(a).                  \tag{4}
$$
On $L'=L_{ya}$ the group $C_U(a)$ fixes $i$ and centralizes
the projected attachment there. For the latter assertion,
it normalizes $K_{ya}$ and preserves all the labels in
$D_i/W_i$, so use §3 now on $L'$. In all three models
this odd automorphism group fixes some $j\in L'-\{i\}$.
For the projective row the attachment acts regularly on
the punctured line, so its permutation centralizer there
is a 2-group. For the Suzuki row use
[SuzukiLines §1](SuzukiLines.md). For the unitary row use
[UnitaryLines §1](UnitaryLines.md) and conjugate the odd
subgroup into the scalar torus by normal complement
conjugacy in the product of the root group and the
norm-one scalars. This proves the assertion also when
the action has a kernel.

Consider the $W_i$-orbits on $\Omega$. Each meeting
$L-\{i\}$ meets it exactly once. Indeed the root group
$Q$ in §4 acts regularly there and normalizes $W_i$.
The stabilizer in $Q$ of any $W_i$-orbit has a fixed
point on that odd orbit. On an orbit off $i$ this forces
that stabilizer trivial by the involutions of $Q$.
Hence no two points of $L-\{i\}$ can lie in one orbit.

The orbit $j^{W_i}$ is $U$-invariant by (4), and misses
$L$. Otherwise $ya$ would fix its unique point in $L$,
impossible since $ya$ fixes only $i$ there. This orbit
has size divisible by $s$. On the other hand $j^{W_i}$
has the same size as an orbit meeting $L-\{i\}$. To see
this it suffices to conjugate $ya$ to $y$ in $H_i$.
Choose $b\in A_i^\#-\{a\}$. In $K_{yb}$ the stabilizer
of $i$ acts transitively on the nonzero labels by §3.
Its normal subgroup $D_i\cap K_{yb}$ contains $A_i$
as a Sylow subgroup. Correct a transporter by an element
of this normal subgroup to preserve $A_i$, without
changing its action on the labels. Taking $b$ to $ab$
now interchanges the required endpoints in the sense
that $y=(yb)b$ is taken to $ya$. This proves equality
of the sizes since $W_i$ is normal in $H_i$.

Every $W_i$-orbit meeting $L-\{i\}$ is also invariant
under $U$ since $U$ fixes that point and normalizes
$W_i$. Its size is one modulo $s$. The two equal sizes
give $s=1$. Thus $U$ fixes every point and is trivial.

Now $W_i\cap K_y=1$ by §3 and faithfulness on the line.
Every label at $i$ has precisely one $y$-fixed
representative. This holds at each such incidence, hence
(2) gives $m=1$. It follows that $I_i=A_i^\#$ and that
all the conjugates of $A$ are separated. The result
recalled in §1 rules out $Y\ne\varnothing$, finishing
the proof.

All extra checks in passing from separated conjugates
to (1) use finite actions on at most $|G|$ points and
subgroup, image and quotient tables of groups from the
given table. The elementary series used for (2) can
be chosen of length at most $|G|$. The induction at §3
uses the least counterexample among bounded tables as
in FixedLines §3, without any general simple-section
classification.
