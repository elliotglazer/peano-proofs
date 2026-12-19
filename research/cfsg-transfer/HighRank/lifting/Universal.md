# A universal canonical lift before the B property

Use the notation of [Selection](Selection.md). Assume the
existence of a component of some $X_t$. We need no hypothesis
on lifting, catalogue sections or outer automorphism groups.
The odd-order theorem of I suffices for all solvability uses.
The argument applies in every rank.

For a component $M$ of $X_t$ write $K=K(t,M)$ for the last derived
subgroup of the preimage of $M$. It is perfect and subnormal in
$H_t$, with $I=O(K)=K\cap O_t$ and $K/I\simeq M$. We call it a
canonical lift without requiring $I$ to be central. Recall
$O(X_t)=1$, so the centre of every component of $X_t$ is a
2-group, by subnormality of the centre.

**Theorem.** For each pair $(t,M)$ let $d(t,M)$ be the largest
rank of an elementary abelian 2-subgroup of $C_G(K)$ containing
$t$. Choose a pair maximizing in lexicographic order
$$
  \bigl(|M/Z(M)|,\ |M|,\ |K(t,M)|,\ d(t,M)\bigr).
  \tag{1}
$$
Let $s=r_2(K)=r_2(M)$, the equality following from the odd
kernel. Then one of the following holds according to $s$.

* If $s\ge2$, for every involution $b\in C_G(K)$, the subgroup
  $K$ itself is the canonical lift of a component of $X_b$,
  with the same maximal first three entries. We call this
  universality of the canonical lift.
* If $s=1$, some involution $u$ lies in the canonical lift $L$
  of a component of $X_u$ with the same maximal first two entries.
  In particular $u\in Z(L)$ and the Sylow 2-subgroups of $L$ are
  generalized quaternion.

When $s\ge2$ and $[K,I]=1$, this gives universality as an
actual component with no other lifting assumption. For $s=1$
the analogous test is $[L,O(L)]=1$ at the exit of the theorem.
Neither test is asserted here.

## 1. The component of the common centralizer

For the first step only the first entry of (1) need be maximal.
Suppose $b\ne t$ is an involution of $H_t$ whose image
centralizes $M$. It normalizes $K$ by the definition of $K$.
Put
$$
 F=H_t\cap H_b,\quad R_0=O(F),\quad
 D=C_K(b)^{(\infty)}.
$$
The map $C_K(b)\to M$ is onto by odd fibers, so $D$ maps onto
$M$ by perfectness of $M$. Also $C_K(b)$ is subnormal in $F$
by intersection, whence $D$ is subnormal there. The kernel on
$D$ lies in $C_{O_t}(b)\le R_0$. Conversely the image of
$D\cap R_0$ is normal and odd in $M$ and therefore trivial.
Thus
$$
 D/(D\cap R_0)\simeq M,\qquad D\cap R_0=O(D).         \tag{3}
$$
For the equality with $O(D)$ use characteristicity followed by
subnormality of $D$ in $F$. A subnormal odd subgroup always lies
in the odd core, by successive normal closures in a subnormal
chain. In particular every nontrivial image of $D$ has order at
least $m$. Indeed if its kernel projects onto $M$, this image
is a solvable image of $O(D)$ and perfect, hence trivial. All
other kernels project into $Z(M)$.

## 2. Entry into the other layer

Use bars now for the quotient $X=X_b$ and put
$$
 v=\bar t,\quad C=C_X(v),\quad R=O(C),\quad
 Q=O_2(X),\quad E=E(X),\quad J=\bar D .
$$
The natural $F\to C$ is onto with odd kernel, so it sends $R_0$
onto $R$. The image of $J$ in $C/R$ is a component isomorphic
to $M$ by (3). Apply [FixedAction §§7–8](../outer/FixedAction.md)
to the perfect $J$ and the characteristic subgroup $QE$.
It gives
$$
                  J\le QE\quad\text{or}\quad[J,QE]=1 .       \tag{4}
$$
Indeed in the second branch of the component dichotomy
modulo $R$, all displacements on $C_{QE}(v)$ lie in the
odd normal subgroup $R\cap QE$. The perfect action theorem
then gives centralization since $O(QE)=1$. As
$C_X(QE)\le QE$ by [Components §3.1](../../B5/Components.md),
both alternatives put $J$ inside $QE$, hence in $E$ by
perfectness. This argument has used no size comparison.

Every nontrivial simple-coordinate projection of $J$ is onto,
by its image-order bound and the definition of $m$. The odd
core of $J$ projects trivially to every simple coordinate, and
is therefore contained in $Z(E)$, a 2-group. Hence $O(J)=1$.
Applying (3), or simply taking the image of $D\cap R_0$ in
$J$ and using that the kernel on $D$ is odd, gives
$$
                     J\simeq M.                      \tag{5}
$$
In particular $J$ is now an actual component of $C$, so the
orbit argument of [Selection §1](Selection.md#1-the-exact-obstruction-for-a-commuting-pair)
applies directly inside $E$. We have either one component
$M_b=J$ fixed pointwise by $v$, or a pair $L,L^v$ with $J$
the image of $l\mapsto ll^v$. Each supporting factor has
simple quotient of order $m$. For a choice maximizing the first
two entries of (1), (5) makes the diagonal map injective in the
paired case. There $L\cap L^v=1$. Indeed their intersection
is a central 2-group, and a nonidentity intersection would
contain an involution fixed by $v$ by parity, in the kernel
of the diagonal map.

## 3. Comparison before taking the odd-core quotient

For a single supporting factor $M_b$, let $K_b=K(b,M_b)$.
Then $D\le K_b$ since $D$ is perfect in the full preimage.
Moreover
$$
 C_K(b)^{(\infty)}=D=C_{K_b}(t)^{(\infty)},\qquad
 K=I D,\qquad K_b=O(K_b)D.                           \tag{6}
$$
Indeed the second fixed subgroup contains $D$ and lies in
$F$. The quotient of $C_{K_b}(t)$ by its intersection with
$O_b$ is covered by $D$. The latter intersection is contained
in $R_0$. Since $D$ is subnormal in $F$, intersect its chain
with $C_{K_b}(t)$. Every step is solvable as a quotient of a
subgroup of $R_0$, proving the equality. The product assertions
follow by the full images. If $P$ is Sylow in $D$ then it is
Sylow in both $K,K_b$ and all three groups induce the same
fusion on $P$. For example if $A\le P$ and $A^g\le P$ for
$g\in K$, write $g=do$ with $d\in D$ and $o\in I$. The groups
$A^d,A^g$ lie in $D$ and agree elementwise modulo $D\cap I$.
Conjugate $A^d$ onto $A^g$ inside $(D\cap I)A^g$ by Sylow
conjugacy, using a conjugator in $D\cap I$ after dropping
the final $A^g$-factor. Equality elementwise follows by
injectivity modulo $I$ on $A^g$. The proof for $K_b$ is the
same.

Suppose henceforth that the first three entries of (1) are
maximal and $b$ actually centralizes $K$. Then $D=K$. In the
single case $K=K_b$ by (6) and maximality of $|K|$. In the
pair case let $B,B^t$ be the canonical lifts of $L,L^v$.
Both are normal in the full preimage of $LL^v$, since each
is characteristic in the corresponding preimage, normal there.
Their product has solvable quotient in the full preimage,
so contains $K$. Write
$$
 I_1=O(B),\qquad I_2=O(B^t),\qquad Z=B\cap B^t .
$$
Since $L\cap L^v=1$, we have $Z=I_1\cap I_2$ and
$BB^t\cap O_b=I_1I_2$. The kernel on $K$ in (5) has order
$|I|$ and is contained in $C_{I_1I_2}(t)$. Modulo $Z$ the
two odd groups form a direct product interchanged by $t$.
Consequently
$$
 |I|\le |C_{I_1I_2}(t)|\le
        |C_Z(t)|\,|I_1/Z|\le |I_1|.                  \tag{7}
$$
Since $|L|=|M|$, maximality of $|K|$ implies equality
throughout. In particular $t$ fixes $Z$ pointwise.

The two actions of $B,B^t$ on $Z$ have the same image since
$t$ fixes $Z$. They commute modulo $\operatorname{Inn}(Z)$
since $[B,B^t]\le Z$. Thus the common image modulo inner
automorphisms is abelian and perfect, hence trivial. The
inner group is solvable since $Z$ is odd. The whole action is
therefore trivial by perfectness. Thus $Z$ is central in
$BB^t$ and $[B,B^t]=1$ by the central correction argument.

Modulo $Z$, $BB^t$ is a direct product with $t$ swapping
the factors. The diagonal $\Delta=\{xx^t:x\in B\}$ maps
onto its fixed group. Thus $C_{BB^t}(t)=\Delta Z$ and the
perfect $K$ is contained in $\Delta$. Counting gives
$$
              K=\Delta,\qquad B\xrightarrow{\sim}K,
                   \quad x\longmapsto xx^t.         \tag{8}
$$
Indeed $|K|=|B|$ by (7). The pair $B,B^t$ is preserved
by $N_{H_b}(K)$ since it is recovered from the two
noncentralized components in $X_b$. An element centralizing
$K$ and preserving both factors individually centralizes
both. It acts trivially on their quotients by $Z$ by
projection of (8), hence trivially by the central correction
argument.

This explains the choice of the third entry. Comparing the
full Sylow orders of $C_{X_t}(M)$ and $C_{X_b}(L)$ instead
would have a defect. For $T$ a lift of a Sylow subgroup of the
first centralizer containing $b$, only $C_T(b)$ is available
in $H_b$. The loss can be large when $b$ is noncentral in $T$.
Inequality (7) holds with no such centrality hypothesis.

## 4. Propagation for rank at least two

Assume $s\ge2$ and all entries of (1) maximal. Put $C=C_G(K)$
and take an elementary abelian $A\le C$ of rank $d=d(t,M)$
through $t$. Call $a\in C$ of order two good if $K$ is a
canonical lift in $H_a$. The first three entries are then
maximal there too, since $K/O(K)$ is unchanged. The preceding
results may start from every good $a$.

Every $b\in A^\#$ is good. Otherwise by §3 we have the
pair $B,B^t$ in $H_b$. The kernel $A_0$ on the pair has
index two and contains $b$. It centralizes both lifts.
Also $A_0\cap B^t=1$, since an element there lies in both
factors by commutation with $t$, and their intersection is
odd. Multiplying $A_0$ by a rank $s$ elementary abelian
subgroup of $B^t$ gives an elementary abelian subgroup of
$C_G(B)$ of rank $d-1+s>d$ through $b$. The first three
entries are maximal for $(b,L)$ by (7), a contradiction.

When $d\le s$, the same argument rules out the pair for any
$b\in C$ of order two commuting with a good $a$. In fact
$b$ centralizes both supporting lifts and is fixed by $a$,
so $b$ is outside the mate. Together with a rank $s$
elementary abelian subgroup of that mate it gives rank
$1+s>d$. A central involution of a Sylow subgroup of $C$
through $t$ is now good, hence all involutions in that Sylow
are good. Conjugacy in $C$ proves universality.

Suppose $d>s$, so $d\ge3$. An involution $b\in C$ commuting
with a good four is good. If it were bad, each of the three
involutions of the four would interchange the same intrinsic
pair in $H_b$ by (8), impossible. Let $P$ be Sylow in $C$
through $A$. It has a normal four $U$ by the elementary
2-group argument of [OddCores §2](../../B4/OddCores.md#2-normal-fours-and-coverage).
Put $T=C_P(U)$, of index at most two. As $A\cap T$ contains
a good four, all involutions of $U$ are good, hence all
involutions of $T$ are good.

For $b\in P-T$ of order two, $U$ has exactly one nonidentity
element $z$ fixed by $b$. We have $T>U$ since otherwise
$A\cap T=U$ would give $A\le T$. In $T/U$ there is a
nonidentity coset $xU$ fixed by $b$ by parity. Write
$x^b=xc$ with $c\in U$. Then $c$ is fixed by $b$, so is
$1$ or $z$. Both occur as $u^{-1}u^b$ with $u\in U$, so
some representative outside $U$ is fixed. Thus
$R=C_T(b)$ has order at least four. If it contains another
involution besides $z$, they give a good four centralized
by $b$. Otherwise $z$ is a square in $R$, by taking powers
of any element of order greater than two. If $b$ were bad,
then $z$ would interchange the supporting lifts in $H_b$,
although $R\le C_{H_b}(K)$ preserves that pair. A square
cannot induce a transposition. This proves universality
again by Sylow conjugacy.

## 5. Rank one and the central involution

Here only the first two entries of (1) are needed. If $s=1$
the even group $M/Z(M)$ has a four by II, so $Z(M)$ has
an involution. The perfect group $M$ cannot have cyclic
Sylow 2-subgroups by transfer. A rank-one Sylow subgroup
is therefore generalized quaternion by II, Chapter 1, and
its unique involution is in $Z(M)$ and is a square. Let
$z$ be the involution in a Sylow subgroup of $K$. It maps
to this central involution and commutes with $t$. If $z=t$
we are done. It need not be central in $K$ in general.

Use §§1–2 at $b=z$. We have $z\in D$ since $z\in C_K(z)$
and $C_K(z)/D$ is odd by (3) and the full image in $M$.
If the support is single, then $z$ lies in the canonical
lift at $z$ by (6), as desired.

Suppose the support in $X_z$ is the pair $L,L^{\bar t}$.
It is a direct product. In it the image of $z$ is the
diagonal of the central involutions of the two factors by
(5) and injectivity. Let $B,B^t$ be the canonical lifts.
Choose a Sylow 2-subgroup $P$ in the full preimage of the
product invariant under $t$, possible since the number of
these Sylow subgroups is odd. Then $z\in P$ by centrality
in $H_z$. The map to the quotient identifies $P$ with the
direct product of Sylow subgroups of the two factors.
Their inverse images inside $P$ lie in $B,B^t$, respectively,
since the full preimages modulo the canonical lifts are odd.
Hence for a central involution $u$ of the first Sylow
subgroup and some $y$ of the second,
$$
                 z=uu^t,\qquad u^t=y^2,\qquad [u,y]=1.
$$
The square root exists by the quaternion structure, since
$L\simeq M$. In particular $u\ne z$. Further $y$ normalizes
$B$ since both canonical lifts are normal in the preimage
of the product.

Repeat §§1–2 with $(z,L)$ and $b=u$. This is legitimate
since $u$ projects to the central involution of $L$ and
the first two entries are still maximal. Now $y$ normalizes
$C_B(u)^{(\infty)}$ in $H_u$. A pair in $X_u$ would be
preserved by $y$ because the support of this image is
intrinsic. The interchange induced by $z=uy^2$ would be
impossible since $u$ is central in $H_u$ and a square
preserving the pair in this way acts trivially on it.
Thus the support is single. Again $u\in C_B(u)^{(\infty)}$
by odd index, so (6) gives the required canonical lift.

## 6. What this proves and what remains

The result concerns **one** chosen canonical lift, or one
quaternion exit, before treating the B property. It gives
no commutation assertion about two *different* universal
canonical lifts. In general their images in one quotient
commute when distinct, whereas their exact commutator may
lie in an odd group. In particular a proof using [Blocks](../../B5/Blocks.md)
still has to establish that the selected lift is quasisimple
or supply a replacement for exact commutation. If it is
quasisimple, all of its conjugates are actual universal
components. [Selection §2](Selection.md#2-consequences-for-selection-and-commuting-blocks)
then removes the remaining use of lifting in the commuting
block argument. In rank one a recognition theorem that
starts from a quaternion component in the quotient $X_u$
containing the image of $u$ can instead start directly at §5.

All orders in (1), (3), (5), (7) are bounded by $|G|$,
and strict changes of derived groups or subnormal chains
by the same number. The sign, orbit, centralizer and Sylow
arguments search only subgroups, elements and conjugations
in the supplied finite table and its sections, with at most
$2^{|G|}$ subgroup masks and $|G|^{|G|}$ action tables for
individual permutations. The integer comparisons and fixed
point counts need only bounded induction. No minimality
argument on a classification hypothesis is required.
