# Rank one at the literal index 23

## 1. Result

Let $G$ be finite nonabelian simple, $t$ an involution,
$H=C_G(t)$ and $X=H/O_{2'}(H)$. Suppose $M$ is a
normal component of $X$ whose simple quotient has a
tag 3 witness at position 23.

**Theorem V.** The projected centralizer $C_X(M)$
cannot have 2-rank one.

The [T11 fixed calculations](../T11/Local23.md)
will be cited as L1–L8. We use also the cover proof
in [Perfect §§5–6](Perfect.md). Those inputs use the
signed transitions of the given witness. No recognition
of an ambient group by name is needed.

We argue by contradiction. The first step gives a
central product inside a Sylow group containing
an extraspecial group $Q$ of order $2^{11}$. There
are two relevant normalizers, of $Q$ and of an
index-two subgroup with cyclic centre. A large action
at $Q$ gives instead a direct product of two
extraspecial groups. We prove that the Sylow groups
of the relevant normalizers suffice for transfer.
All uses of a quotient by a normal odd subgroup
allow noncentral action on that subgroup.

## 2. Three facts about the eight-dimensional action

By L1–L8 and Perfect, $M$ is simple, all its
automorphisms are inner, and it has one involution
class. For $z$ in that class put
$$
     K=C_M(z),\quad E=O_2(K),\quad Z=\langle z\rangle,
     \qquad V=E/Z,\qquad A=K/E\simeq A_9.
$$
Thus $K$ is perfect, $C_K(E)=Z$, every automorphism
of $K$ is inner, and $E$ is extraspecial of plus type
and order $2^9$. On $V$ use the quadratic form $q$
of squares in $E$ and its nondegenerate polar form
$(\, ,\, )$ of commutators. The image of $A$ has orbits
of lengths 135 and 120 on the nonzero vectors, the
first singular, with trivial linear centralizer and
$N_{\operatorname{GL}(V)}(A)=A$.

Here and below an elementary subgroup means elementary
abelian at two. The following additional local facts
use [spin.py](spin.py), with [output](spin.txt).

**V1.** A nonidentity elementary group $Y\le A$ fixes
a space of codimension strictly greater than its rank.

Indeed $Y$ has rank at most four, since on nine letters
each orbit of size $2^k$ uses a quotient of rank $k$,
and $2^k\ge2k$ for $k>0$. Both involution classes on
the letters have fixed space dimension four on $V$.
For four moved letters all sixteen fixed vectors are
singular, and for eight moved letters just eight are
singular. These counts use the L2 matrices on all 256
vectors for the two L6 words. A group of rank four
must contain both classes. If there are $d$ nonidentity
elements moving four letters, the number of orbits on
the letters is $(24+4d)/16$ by counting fixed letters,
excluding $d=0,15$. Hence the common fixed space then
has dimension at most three.

**V2.** There is no homomorphism from $A$ to
$\operatorname{Aut}(E)$ inducing the given action on $V$.

Use the generator permutations $j,k$ of L3 and denote
their particular lifts in L2 by the same symbols.
Any lifting actions on $E$ differ from the two L2
actions by linear corrections into $Z$. Encode their
sixteen bits on the eight ordered basis elements by
a vector, $j$ first, low bit first. The following
relations in $A$ and input basis positions give four
linear equations for this vector. The mask means
scalar product over the binary field.
$$
\begin{array}{c|r|r|r}
 \text{relation}&\text{position}&\text{mask}&\text{right side}\\ \hline
 j^2 &4&80&0\\
 k^6 &0&59904&0\\
 (jk)^6 &7&513&0\\
 (jkjkkk)^4&2&59473&1
\end{array}
$$
The masks sum to zero by exclusive-or, but the right
sides sum to one. For verification start with the
basis element in the nine-bit coordinates of L2 and
mask zero. At a letter add the low eight input bits
to the mask, shifted left by eight at $k$. Then act
by the given nine-bit images of that letter, extending
by the product in L2. The final sign bit is the right
side. The four permutation relations are checked
simultaneously. This proves V2.

**V3.** Every $v\in K$ with $v^2=z$ is a product of
two involutions of $K$.

In $E$ write the nonsingular vector as a sum of
singular vectors with pairing one. Such a pair gives
one example and $A$ is transitive on nonsingular
vectors. Both lifts are covered by adjusting a sign.
For a projection moving eight letters use $j$ from L6.
In its fibre the elements with square in $Z$ number
$2\cdot16=32$, by the fixed-space size in V1. All
are involutions by L6. This leaves the double
transpositions. One example is $j j^w$ where
$$
                         w=kjkjkjkkkkjkkkk .
$$
The permutation is $(04)(15)$ and its conjugation
action on $E$ has images
$$
                     342,\ 345,\ 8,\ 4,\ 76,\ 203,\ 28,\ 311
$$
in the L2 convention. Squaring this action is the
identity, so the square belongs to $Z$, and it must
be $z$ by L6. For a fixed projection of this class,
any two elements with square in $Z$ differ modulo $Z$
by a vector fixed by that projection. Its fixed
space is the image of its difference from the identity
by V1. Hence the elements are conjugate by $E$ modulo
$Z$. This suffices since a central sign can be absorbed
in either involution. Conjugacy of double transpositions
finishes V3.

## 3. The first central product

Suppose the centralizer in Theorem V has rank one.
As in [Semidihedral §§1–2](Semidihedral.md) we have
$X=M\times C$ with $t$ the unique involution of $C$,
and a conjugate of $t$ different from it commuting
with it. In the image of a Sylow group of $H$, take
$U$ Sylow in $M$ containing $E$, so $U$ is Sylow in
$K$ and the centralizer of $E$ in $U$ is just $Z$.
The commuting conjugate may be chosen as $y=z$ or
$tz$ by the one class and odd lifting.

In the common centralizer modulo its odd core we
have $K\times C=K_1\times C_1$ as in (1) there,
with $K_1\simeq K,\ C_1\simeq C$ and $y\in C_1$.
Of the two commuting images in $K$, one must cover
the simple quotient $A$ and the other lies in $E$.
The second therefore lies in $Z$ since $A$ has no
nonzero fixed vector on $V$. By perfectness of $K$
the first image is all of $K$. As in Semidihedral §2
this cannot come from $C_1$ since $y$ projects to $z$
and $C_1$ has no other involution. Thus $C_1$ projects
centrally to $K$ and $y$ cannot have a square root
in $C_1$. We get $C=\langle t\rangle$ by transfer as
there. The centre of $K_1$ projects to $z$ with zero
$t$-coordinate by perfectness. Hence $y=tz$.
In particular
$$
       P=U\times\langle t\rangle\in\operatorname{Syl}_2(H),
       \qquad t\sim_G tz,\quad t\not\sim_G z .                \tag{1}
$$
All involutions of $U$ have class $z$. We use the
rule of Semidihedral §2 throughout. For $x\sim_G t$
and $v\ne x$ an involution commuting with $x$, exactly
one of $v,xv$ has class $t$, and the other has class
$z$. We also use the transfer test of Semidihedral §1:
no binary homomorphism on a Sylow group of $G$ can
take value one on all its members conjugate to $t$.

Since $Z(P)=\langle z,t\rangle$, the fusion in (1)
forces $P$ to be properly contained in a Sylow group of
$G$. Indeed the normalizer controls fusion on a Sylow
centre and would have odd image there, fixing $z$
because $z$ is in the derived group of $P$ and $t$
is not. Thus the next normalizer in a Sylow group
has index two over $P$, with outside elements sending
$t$ to $tz$ as in Semidihedral §3.

Such an element normalizes $C_G(t,z)$ and acts on
its quotient $K\times\langle t\rangle$, preserving
the derived group $K$. Its induced automorphism of
$K$ is inner of 2-power order, realized by a 2-element
normalizing $U$, hence by a member of $U$. Adjust it
by this member to act trivially on $K$ and thus on
$U$. The square is in $Z(P)$ and fixed, hence in
$Z$. Adjust by $t$ to obtain an involution $n$.
Set
$$
 c=tn,\quad c^2=z,\quad
 T=U\circ\langle t,n\rangle,\quad
 Q=E\circ\langle t,n\rangle,\quad F=E\circ\langle c\rangle .
                                                                    \tag{2}
$$
The central products identify precisely $Z$, and
$Q$ is extraspecial of order $2^{11}$.

The group $C_G(t,n)$ maps onto $K$ with odd kernel.
Indeed it lies in $C_G(t,z)$ and the fixed subgroup
of $n$ on $K\times\langle t\rangle$ is $K$, so use
odd lifting. It contains $U$. By Sylow conjugacy in
the preimage of $E$, the subgroup
$$
                        K_* = N_{C_G(t,n)}(E)
$$
still maps onto $K$, and it contains $U$. It normalizes
$F,Q$ and induces $A$ on $V$. Its odd kernel
centralizes $E$ by normality and hence $Q$.

## 4. Some linear bounds

The symplectic group on $2l$ binary coordinates has
order $2^{l^2}\prod_{i=1}^l(2^{2i}-1)$, by choosing
successive hyperbolic pairs, with $2^{2l}-1$ choices
of first member and $2^{2l-1}$ choices of partner.
For a plus form $q$ the orbit of quadratic refinements
consists of
$$
                      q(x)+(v,x)\qquad(q(v)=0).
$$

All refinements differ by a linear form. Translation
by $v$ shows the singular count would change if $q(v)=1$,
while for $q(v)=0$ the symplectic transvection
$x\mapsto x+(v,x)v$ works. Thus the orthogonal group
$O(V)$ has index 136 in $\operatorname{Sp}(V)$.
Its order has 2-part $2^{13}$ and is divisible by
neither 11 nor 17.

There is **no** subgroup of $\operatorname{Sp}(V)$
of order $136|A|$. Indeed a subgroup of order 17
acts irreducibly since two has order eight modulo 17.
Its linear centralizer is the multiplicative group
of the field of order 256, as seen by adjoining a
generator acting on $V$. The adjoint on this field
with respect to the polar form takes the generator
to its inverse, so it is the sixteenth-power map.
The isometric centralizer thus has order 17. The
normalizer acts on the field by field automorphisms,
so the normalizer order in the proposed subgroup
is $17i$ with $i=1,2,4,8$. The four possible Sylow
counts $136|A|/(17i)$ are respectively $9,13,15,16$
modulo 17, a contradiction.

We shall also need the following bound. If a nontrivial
elementary subgroup of $O(V)$ has rank $a$ and its
common fixed space has codimension $f$, then
$$
                            a<2f .                              \tag{3}
$$
For $f=1,2,3$, write $W$ for the fixed space.
Count images of a basis modulo $W$ successively.
After fixing the previous basis members the next
displacement lies in the orthogonal complement of
their span with $W$. The corresponding bounds on
orbit lengths are $2^f,2^{f-1},\ldots,2$. For
$f\ge2$ the first bound can be made strict: choose
the first vector $x$ so $q(u)+(x,u)$ does not
vanish identically on $W^\perp$. Such a vector
exists since $V/W$ gives the whole dual and has
more than one nonzero member. The displacement
must make that expression zero. This proves (3)
for those codimensions.

For larger $f$ it suffices to bound $a$ by seven.
An elementary group fixes a nonzero singular vector
by parity. Write it as $y$, take a singular partner
$x$, and let $V_0$ be the perpendicular complement
of their plane. Its stabilizer, meaning the group
fixing $y$, acts on $y^\perp/\langle y\rangle=V_0$
with image $O(V_0)$, the plus group on six dimensions.
The kernel consists of the translations
$$
  x\longmapsto x+v+q(v)y,\qquad
  w\longmapsto w+(w,v)y\quad(w\in V_0),\qquad y\longmapsto y   \tag{4}
$$
for $v\in V_0$. These formulas follow from preserving
the pairing and squares. They also show that conjugation
acts on this kernel by the given action on $V_0$.

The six-dimensional group has order 40320 by the
symplectic count and the 36 singular vectors including
zero. It is $S_8$, since even subsets of eight letters
modulo complementation, with quadratic form half
cardinality modulo two, give a faithful action on a
plus space of dimension six. The polar form is parity
of intersection, nondegenerate on this quotient.
The plus count identifies the form by removing
hyperbolic planes as in Perfect §6. Thus the elementary
image has rank $a_0\le4$ by orbit sizes. If its fixed
space has codimension $f_0$ then
$a\le a_0+6-f_0$ by (4). For $a_0=2,3,4$ respectively
we have $f_0\ge1,2,3$ by the same small-codimension
bounds, and for $a_0\le1$ no extra bound is needed.
This proves (3).

## 5. The subgroup with cyclic centre

Let $N=N_G(F)$ and $D=C_G(F)$. We first prove that
a Sylow group of $D$ is cyclic. Choose a $t$-invariant
Sylow group $B$ there. It contains the central element
$c$ of order four, inverted by $t$, and $C_B(t)=Z$.
Indeed in $C_G(t,z)$ the elements centralizing $E$
project into $Z\times\langle t\rangle$. To centralize
$c$ as well as $t$ they must centralize $n$, leaving
only $Z$ in this projection.

Take a largest $t$-invariant cyclic subgroup
$\langle b\rangle$ of $B$ containing $c$. If it is
proper, its normalizer in $B$ is larger. Choose a
$t$-fixed involution in that normalizer modulo
$\langle b\rangle$, using parity, and write $u$ for
its lift. We have $b^t=b^j$ with $j\equiv-1\bmod4$
and $b^u=b^k$ with $k\equiv1\bmod4$. Write
$u^t=u b^i$. If $i$ is even we may correct $u$ by
a power of $b$ to centralize $t$, a contradiction.
But if $u^2=b^l$, comparing its images under $t$
gives
$$
                    (j-1)l\equiv(k+1)i\bmod |b| .
$$
Thus $i$ odd forces $l$ odd, so $\langle u\rangle$
is a larger such cyclic group. This proves the claim.

Write $m=|B|$. This cyclic Sylow group gives a
normal odd complement $O$ in $D$. For completeness
the normalizer acts trivially on $B$ since the
automorphism group is a 2-group. Fusion in the
abelian Sylow group is controlled by its normalizer
by aligning Sylow groups in the target centralizer.
Transfer restricted to $B$ is therefore the odd
index power map, giving the complement. In particular
$O=O_{2'}(D)$ is normal in $N$.

The action of $N$ on $F/\langle c\rangle=V$ is
symplectic with kernel $E D\langle t\rangle$.
In fact $Z(F)=\langle c\rangle$. After adjustment by
$t$ a kernel element fixes $c$. Its corrections on
$E$ are in $\langle z\rangle$ by squaring, hence
are induced by $E$ using the pairing. Also $E$
corresponds exactly to the refinement $q$: on each
vector the two possible square values of representatives
in $F$ differ by $z$, and the representatives with
square $z^{q(v)}$ are in $E$.

We claim the stabilizer of this refinement in the
symplectic image is precisely $A$. Indeed in $N/O$
every element preserving $E$ sends $t$ to some
$t b^i$. This follows since it still centralizes
$E$ and inverts $c$. More explicitly in $N$ an
element with those properties differs from $t$ by
an element of $D$. Conjugation by $B$ changes the
exponent by all even increments since $t$ inverts
$c$. The stabilizer of $t$ in this subgroup of $N/O$
has image $A$: lift it through the odd kernel to
centralize $t$ and use $C_G(t,z)$, and conversely use
$K_*$ of §3. The $B$-orbit of $t$ has at most two
translates in that orbit since there are at most
two exponent parities and $B=D/O$ is normal.
Hence $A$ has index at most two in the refinement
stabilizer in the image. By $N_{\operatorname{GL}(V)}(A)=A$
the index is one. Now $A$ is transitive on the other
135 refinements of plus type. A larger symplectic
image would have order $136|A|$, impossible by §4.

Consequently $N/O$ is the product of the image of
$K_*$, isomorphic to $K$, with $B\rtimes\langle t\rangle$,
identifying their centres $Z$. Indeed the kernel of
$K_*\to K$ centralizes $F$ and is odd, while
$K_*\cap O$ has odd image centralizing $E$, hence
trivial image. The perfect group $K$ centralizes the
cyclic $B$, and $K_*$ centralizes $t$ already.

Choose a Sylow group $R$ of $N$ through $T$ and use
this description to identify it with
$$
                         U\circ (B\rtimes\langle t\rangle).
                                                                    \tag{5}
$$
Identify the cyclic rotation subgroup in this Sylow
group with $B$ by its image. The original $c$ is a
generator of its subgroup of order four.

We now exclude $m\ge8$. In this case $b^t=b^{-1}$
or $b^{-1}z$, by solving $j^2=1\bmod m$ with
$j\equiv-1\bmod4$. Thus $R/Z$ is a direct product
of $U/Z$ and a dihedral group of order $m$. Here
$Z=Z(R)$. In $U/Z$ the unique elementary subgroup
of maximum order is $E/Z$. Indeed the image $Y$ of
an elementary subgroup in $A$ contributes its rank,
and its part in $V$ is fixed by $Y$, so V1 applies.
In the dihedral group all maximum elementary groups
are fours, with intersection the centre. An elementary
subgroup in a product attaining the product bound must
be the product of its projections. Hence the intersection
of all maximum elementary groups of $R/Z$ is $F/Z$.
Thus $F$ is characteristic in $R$, so $R$ is Sylow in
$G$ by normalizer growth.

Conjugation by $b$ changes the rotation exponent of a
reflection by all even increments. Hence $n=t c$
is conjugate to $t$. For any involution $a$ in $U$,
both $ta$ and $na$ have class $t$ by the rule in §3.
The involutions in $U B$ are those of $U$ and the
products $v c$ with $v\in U$ and $v^2=z$. We show
these also have class $z$. By V3 in $K$ write $v=a b_1$
for two involutions. The subgroup they generate is
dihedral of order eight, so we can conjugate it in
$K$ into $U$. This step on $v$ is legitimate in $G$
with $c$ fixed. Lift the conjugator in $K_*$ and
adjust by the odd kernel there, using Sylow conjugacy
in the preimage of the target cyclic group of order four.

Thus we may suppose $a,b_1\in U$. Then $v c=(ta)(n b_1)$
is an involution, the product of two commuting involutions
of class $t$, so has class $z$. Transfer to $R/U B$
contradicts (1). This proves
$$
            m=4,\qquad T\in\operatorname{Syl}_2(N_G(F)).       \tag{6}
$$

## 6. The extraspecial normalizer

Now in $T/Z$ the unique elementary subgroup of
maximum order is $Q/Z$, by the same product argument,
since the other direct factor is a four. In particular
$Q$ is characteristic in $T$. Write $N_Q=N_G(Q)$.
Its action on $Q/Z$ preserves the quadratic form
$$
             V\perp\langle t,n\rangle,\qquad
           q(v+\alpha t+\beta n)=q(v)+\alpha\beta ,
$$
using the same letters for images modulo $Z$. Denote
the linear image by $I$. The kernel is $Q C_G(Q)$
by the nondegenerate pairing. Also $C_G(Q)$ has
central Sylow subgroup $Z$, by projection into
$C_G(t,z)$ and the fixed group of $n$. It has a
characteristic normal odd complement $O_Q$ by transfer.
Consequently $N_Q/O_Q$ has normal subgroup $Q$
with quotient $I$.

The stabilizer $I_t$ equals the group $A$ acting on
$V$ and fixing both $t,n$. Indeed adjust a lift by
$n$ to fix the actual $t$. Its action on
$C_Q(t)=E\times\langle t\rangle$ comes from
$K\times\langle t\rangle$ by projection in $H$,
hence preserves $E$ and acts on $V$ by $A$. It
then fixes $n$ modulo $Z$ by preserving the hyperbolic
plane and $t$. Use $K_*$ for the reverse inclusion.

The nonzero singular vectors of $Q/Z$ carry the
class of their involution lifts, since the two lifts
are conjugate in $Q$. The singular vectors of $V$
different from zero have class $z$. For $v$ singular,
$t+v$ has class $t$, and $n+v$ has class $t$ exactly
when $n$ does, by §3.

For $q(w)=1$ take $w=u+v$ with $u,v$ singular
and $(u,v)=1$. The vectors $t+u,n+v$ are
orthogonal, so by the same rule $t+n+w$ has
class $t$ exactly when $n$ does not. In particular
the set of vectors of class $t$ consists of the
singular vectors pairing to one with
$$
    d=\begin{cases}
          t+n &\text{if } n\sim_G t,\\
          n   &\text{otherwise}.
       \end{cases}
$$
Thus $I$ fixes $d$, since the singular vectors span.

Suppose $n\sim_G t$. The action on $d^\perp/\langle d\rangle$
has symplectic image on eight coordinates. Its kernel
has order at most two: an element trivial on this
quotient fixes $d^\perp$ pointwise by preservation
of squares and $q(d)=1$. It can only send $t$ to
$t$ or $n$. The orbit of $t$ under $I$ is a union
of $A$-orbits of sizes $1,1,135,135$ containing $t$.
Sizes $137$ and $271$ are impossible by the order
of $\operatorname{GL}_{10}(2)$, neither prime
dividing any $2^i-1$ for $1\le i\le10$.
If the orbit contains $n$, the interchange of $t,n$
fixing $V$ pointwise occurs in $I$. Indeed any element
sending $t$ to $n$ swaps the pair, preserves $V$
and normalizes $I_t=I_n=A$. Adjust by $A$ using
the linear normalizer in §2. Thus the kernel above has
order two exactly when $n$ occurs. An orbit of size
136 or 272 would now give a symplectic image of order
$136|A|$, excluded in §4. The interchange is itself
impossible by (6), since it preserves $F$ and the
preimage of its two-element group together with
$A$ in $N_Q$ would have 2-part $2|T|$.
Hence $I=A$ in this case.

Suppose $n\not\sim_G t$. Then $I$ is a subgroup
of $V\rtimes O(V)$ by (4), with $x=t,y=n$.
The possible orbit sizes are $1,136,121,256$ from
the three $A$-orbits on $V$. The two intermediate
sizes are impossible by the primes 17 and 11.
At 256 the image cannot inject into $O(V)$ since
$256|A|$ has 2-part $2^{14}$. Hence all translations
occur by irreducibility, giving $I=V\rtimes A$.

If $I=A$ then $T$ is Sylow in $N_Q$ and hence Sylow
in $G$ by characteristicity of $Q$. For $n\sim_G t$
the same transfer as after (5) applies with $m=4$:
the conjugacy of $n,t$ is all that was needed there
to handle $v c$. For $n\not\sim_G t$ use transfer
to $T/\langle U,n\rangle$. The involutions in this
kernel are involutions of $U$, $n$ and $n a$ for
involutions $a\in U$. None have class $t$ by the
rule in §3. We are left with
$$
                       I=V\rtimes A,\qquad n\not\sim_G t.      \tag{7}
$$

## 7. A direct product forced by the translation action

Work temporarily in $N_Q/O_Q$, identifying $Q,T$
with their images. The image of $K_*$ is a copy of
$K$, as in §5. Write $B$ now for the preimage of the
translations in (7), a normal 2-group of order $2^{19}$.
Put
$$
                L=C_B(n),\qquad W=\langle n,z\rangle .
$$
Since $n$ is fixed modulo $Z$ and $n^t=nz$, the group
$L$ has order $2^{18}$ and $B=L\langle t\rangle$.
We have $L\cap Q=E W$ and $W\le Z(L)$.
Both $K$ and $t$ normalize $L$. We prove
$$
          L=E_2\times E_3,\qquad E_3=E_2^t ,
                                                                    \tag{8}
$$
where $E_2$ is extraspecial of plus type of order
$2^9$, with centre $\langle n\rangle$.

For $x\in L$ above translation $v\in V$ and $e_w\in E$
above $w\in V$, (4) gives
$$
       [e_w,x]=n^{(w,v)}z^{f_x(w)},\qquad
       t^x\equiv t e_v n^{q(v)}\pmod Z .                       \tag{9}
$$
Here $f_x$ is linear by centrality of $W$ in $L$.
The commutators and squares in $L$ belong to $E W$
and centralize $E$, since the first action in (9)
is by corrections into the fixed group $W$.
Consequently $L',L^2\le W$. In fact $L'=W$ by
the first formula and $E'=Z$.

Let $J$ be the subgroup of $L$ with $f_x=0$.
Since displacements by $E$ supply all the linear
forms by the nondegenerate pairing, $L=E J$,
$E\cap J=Z$, and $J/W$ identifies with the translation
space $V$. The group $K$ preserves $J$ as it preserves
$E$ and fixes $W$ pointwise. The induced action is
the original $A$ on $V$.

Write $x^2=n^{a(v)} z^{b(v)}$ on $J/W$. From (9)
we have $x^t=x e_v n^{q(v)}$ up to a central sign
in $Z$. Since $x$ commutes with $e_v$ for $x\in J$,
squaring gives $a(v)=q(v)$ by $n^t=nz$.
Both functions are quadratic and $A$-invariant.
Any invariant quadratic function vanishing at zero
is zero or $q$. Indeed its polarization gives an
endomorphism commuting with $A$ via the polar pairing.
Any nonzero such endomorphism is invertible by
irreducibility and is the identity by L3. The difference
of two refinements is a linear form, with no nonzero
invariant choice. Thus $b=0$ or $q$.

If $b=q$, then $J/\langle n\rangle$ is extraspecial
of the same type as $E$, with the same quadratic
coordinates $V$. The group $K$ acts on it through
$A$ since $E$ acts by corrections in $\langle n\rangle$.
This contradicts V2. The coordinate isomorphism here
needs no classification: choose lifts of the eight
L2 basis vectors. Their squares and mutual commutators
are exactly those of L2 and the ordered products give
all elements, with the central sign as last bit.

Thus $b=0$ and $J/\langle n\rangle$ is elementary.
Choose $E_2\le J$ containing $n$ and lifting a
complement to the line of $z$ there. Then $E_2$
is extraspecial with centre $\langle n\rangle$ by
its square form $q$. For two lifts $x_u,x_v\in E_2$
we have $[x_u,x_v]=n^{(u,v)}$ by polarization.
The additional factor $e_v$ in $x_v^t$ contributes
that same commutator by (9). Hence $E_2$ centralizes
$E_2^t$. Their distinct centres give trivial intersection,
and the order proves (8). In particular
$$
     Z(L)=W,\qquad C_L(t)=E,\qquad L/W=V\oplus V
$$
with $t$ interchanging the two summands and $K$
acting diagonally by $A$. Indeed $E$ centralizes $t$
and has the full diagonal order. On the first summand
use the action on $J/W$ and on the second conjugate
by $t$.

Return to actual subgroups of $G$. Lift $B$ through
$O_Q$ by choosing a Sylow group in its preimage
containing $Q$, or choose first a Sylow group in
$N_Q$ containing $T$ and intersect. This identifies
$L,B$ with actual subgroups including the specified
elements above. The action of $K$ on $L/W$ occurs
in $N_G(L)$ since $N_{N_Q}(L)$ maps onto $N_Q/O_Q$.
Indeed $L$ is normal in the latter, by invariance
under $B,K$, and Sylow conjugacy applies in its
preimage. In this assertion $E=C_L(t)$ is the same
actual $E$ as in (2).

## 8. The full normalizer of the direct product

Let $N_L=N_G(L)$. Among $W^\#$ the element $z$ is
characteristic in $L$. The quotient $L/Z$ has centre
of order two, whereas dividing by either factor
centre leaves an elementary direct factor of order
$2^8$. The two summands of $L/W$ are therefore preserved
or interchanged, since they are the radicals of the
commutator forms after dividing by the respective
factor centres. On either summand its square form
is preserved under that identification. Hence the
linear image on $L/W$ lies in
$$
                (O(V)\times O(V))\rtimes\langle t\rangle ,
$$
with $t$ the interchange.

We claim the kernel on $L/W$ is $L O_L$ for a normal
odd group $O_L$ centralizing $L$. First $C_G(L)$
has Sylow group $W$. Choose a $t$-invariant Sylow
group $P_1$ there. Then $C_{P_1}(t)=Z$ by the
projection on $K$ at $C_G(t,n)$ and $C_K(E)=Z$.
If $P_1>W$, take a $t$-fixed involution coset
$uW$ in $P_1/W$. Write $u^t=u w$. Then $w\in C_W(t)=Z$
and $[W,t]=Z$ permits adjusting $u$ to centralize
$t$, impossible. The central Sylow group $W$ gives
a characteristic normal odd complement $O_L$ there
by transfer.

Every kernel element acts on $L$ by central corrections
and fixes $W$ pointwise since $W=L'$. Thus the kernel
modulo $O_L$ is a 2-group, since its action group on
$L$ is contained in $\operatorname{Hom}(L/W,W)$.
If larger than $L$ modulo $O_L$, take a nonidentity
$t$-fixed coset $uL$ there. As above $u^t=u l$ with
$l^t=l^{-1}$, now $l\in L$. Every such correction
can be removed, since in the coordinates exchanged
by $t$ an element inverted by $t$ has form
$(a,a^{-1})=[(1,a),t]$.

Now lift through $O_L$ to centralize $t$ by odd
lifting, taking a representative of 2-power order.
The lift centralizes $n$ and induces the identity
on $E/Z$ since $E\cap W=Z$. In $C_G(t,n)$ this
puts it over $E\le K$, in a preimage with odd kernel.
It normalizes the actual $E=C_L(t)$, a Sylow group
of that preimage. Hence it lies in $E$, a contradiction.
This proves the kernel claim.

Write $D_0\le O(V)\times O(V)$ for the subgroup of
the linear image preserving the two summands. Then
$$
                 D_0\cap\operatorname{diag}O(V)
                              =\operatorname{diag} A.          \tag{10}
$$
One inclusion follows from §7. For the other, lift
a diagonal action to $N_L/O_L$. Its commutator with
$t$ lies in $L$, so the identical interchange
calculation adjusts its lift to centralize $t$.
Lift through the odd kernel to centralize the actual
$t$. It acts on $E/Z$ via $K$, since it fixes $n$
and preserves $C_L(t)=E$. The diagonal on $L/W$
is exactly the image of $E$, giving (10).

There are just two cases needed. Both projections
of $D_0$ are injective, or $D_0=A\times A$.
Indeed a subgroup acting on just the first coordinate
is carried to the second by $t$. For any $(g,1)$
in it, $(g,g)\in D_0$, so $g\in A$ by (10). The
set of all such $g$ is normal in $A$. If nontrivial
it is $A$, giving both direct factors, which must
also be normalized in the respective projections.
Use $N_{\operatorname{GL}(V)}(A)=A$.

## 9. Sylow transfer for the direct product

Take $S$ Sylow in $N_L$ containing $B$ of §7 and
put $J_0=C_S(W)$. It has index two in $S$, since
$t$ exchanges the two factor centres. Moreover
$Z(J_0)=W$, since the kernel calculation in §8
gives a faithful action of $J_0/L$ on $L/W$.

We show $L/W$ is the unique elementary subgroup of
maximum order in $J_0/W$. If an elementary subgroup
has nontrivial image $Y$ in $D_0$, write $a$ for
its image rank, $a_i$ for the two projection ranks,
and $f_i$ for the two codimensions of fixed spaces.
Its intersection with $L/W$ has rank at most
$16-f_1-f_2$. If $D_0=A\times A$, by V1 we have
$a\le a_1+a_2<f_1+f_2$. If the projections are
injective, then $a=a_1=a_2$ and (3) gives the same
strict inequality. This proves the assertion.
In particular $L$ is characteristic in $J_0$.

The centre of $S$ equals $Z$, and the preimage
of the centre of $S/Z$ is $W$. In fact any element
centralizing $L$ modulo $Z$ acts trivially on $L/W$,
so lies in $L$ and then in $W$ by the nondegeneracy
of the commutator form of $L/Z$. Conversely $W$
is central modulo $Z$. Thus $J_0$ is characteristic
in $S$, hence so is $L$. By the normalizer condition,
$S$ is Sylow in $G$.

Now $n$ cannot be conjugate to $z$. Otherwise adjust
such a conjugation in $C_G(z)$ to carry $J_0$ into
$S$. The image of $z$ is distinct from $z$ and
centralizes this index-two subgroup of $S$. It has
exactly two $S$-conjugates. The product of the two
is a central involution since the subgroup is normal
and they both lie in its centre. Thus the product is
$z$, and the image of $z$ belongs to $W-Z$. Its
centralizer in $S$ is $J_0$. Hence the conjugation
normalizes $J_0$ and therefore $L$, contrary to the
characteristic position of $z$ in $L$.

By (7), $n$ is conjugate neither to $t$ nor to $z$.
No conjugate of $t$ in $S$ can therefore belong to
$J_0$ by the rule of §3. Transfer to $S/J_0$ is
nontrivial on $t$, a contradiction. This proves V.

## 10. Application and arithmetic

Under the [maximum quotient hypotheses](PROJECT.md),
the literal index 23 is now **excluded**. Indeed
[Perfect §§1,5,6](Perfect.md) gives no proper perfect
central 2-cover. By the T08 exclusions cited there
each occurring component of that simple quotient
type is unique in its projected group, hence normal,
and some occurrence has projected centralizer of
rank one. Theorem V contradicts this. This includes
a tie in maximum order. The same local theorem
excludes an actual standard component by Perfect §5
and the projection argument of
[Elementary §5](Elementary.md).

The signed input and the fixed calculations use the
bounds in T11 L8 and [Checks](Checks.md). The tests
V1–V3 add only products on the 512 nine-bit words,
the given finite permutations, binary masks of
length sixteen and finite word evaluations. All linear
calculations in the proof take place on fixed-dimensional
spaces, including the direct sum in §7. The order
and orbit computations of §4 are constant or use
the displayed recursions with at most four steps.
All group and odd-kernel operations, including the
two changes from projected to actual Sylow groups,
are subgroup, coset and map operations on bounded
tables as in [I.2](../../OddOrder/02-solvable.tex).
The cyclic rotation argument uses a maximal choice
inside a given 2-group and congruences on orders at
most $|G|$. Isolation uses
[III.1](../../RankTwo/01-isolation.tex). This proves
the stated transfer to $I\Sigma_1$ on the supplied
witness, with the general T08 inputs confined to
the indicated maximum-quotient application.
