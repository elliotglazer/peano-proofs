# Removing the odd-kernel assumption on a square line, II

Continue [the preceding note](02-RedKernels.md), retaining the odd
group $U$ and $N=N_G(U)$. We prove $N=G$ **before** any assumption
on the action of $L_t$ on an odd kernel. The nonred involution
centralizer requires a separate argument. We will use only §§1–3 of
[LinePair](../../HighRank/standard/LinePair.md) (LP) until we have
an actual lift.

## 1. The transporters already in the normalizer

We keep $E=\langle t,d\rangle$, $z=td$, $Z=\langle z\rangle$ and
$S=(A_t\times A_d)\rtimes\langle\rho\rangle$ of LS. Since $N$
contains $H_t,H_d$ and the interchange in $N_G(V)$, it contains
$N_G(E)$ and $S$. We claim

* the red involutions of $S$ are all $N$-conjugate to $t$,
* the nonred ones are all $N$-conjugate to $z$.

In the base every involution belongs to one of the spaces
$V'=\langle d,x'\rangle\times\langle t,y'\rangle$ for some two
reflections. The permutations needed in LS §4 on any such space are
supplied by $H_t,H_d$. For six red points they are independent full
permutations on the two triples, with the interchange of $t,d$
already available in $N_G(E)$. For ten they are the two disjoint
pair stabilizers generating $S_5$. This proves both assertions in
the base. In fact for each ten-red space $N_G(V')\le N$, since the
entire induced group has just been supplied and $C_G(V')\le H_t$.

The outside involutions are conjugate in $S$ to $\rho$. We recall why
the conjugacy to a base red point in LS §6 may be taken in $N$.
Take the ten-red space on a four in the first dihedral group and
its copy in the second. Both $\rho$ and $(v,v)$ for a rotation $v$
of order four act by double transpositions on the five nonred points.
The coset $(v,v)V'$ contains a red involution $(v x',v x')$.
The two cosets modulo $V'O(C_G(V'))=C_G(V')$ are conjugate inside
$N_G(V')$. The projection of $\rho V'$ modulo the normal odd group
$O(C_G(V'))$ is bijective onto its coset and preserves orders there,
since it is in a two-group. Hence some involution in $\rho V'$ is
conjugate in $N_G(V')$ to a red base involution, by conjugacy of
involution lifts inside a single odd fiber. This proves the claims.

Put
$$
         X=H_z/Z,\qquad T=S/Z,\qquad M=(H_z\cap N)/Z .
$$
The image of an involution with both lifts red is called paired.
For each paired element of $T$ an ordered pair of red lifts is
$N$-conjugate to $(t,d)$. First take the first lift to $t$ by the
preceding result, then use $H_t\le N$ since the second lift is
over an involution of $L_t$ by LR (2). The conjugator fixes the
product $z$. Also $C_X(tZ)=N_G(E)/Z\le M$.
We obtain the following transporter property.
$$
 \begin{gathered}
 T\le M,\qquad
  p,p'\in M\text{ paired},\quad p^g=p',\quad g\in X
                         \ \Longrightarrow\ g\in M.
 \end{gathered}                                               \tag{1}
$$
Indeed $T$ is Sylow in $M$, so the paired elements there are one
$M$-class. Conjugate their centralizers from $C_X(tZ)$.
In addition for any single element $yZ\in T$ with just one red
lift $y$,
$$
                          C_X(yZ)\le M,                        \tag{2}
$$
since a lift of a centralizer element must fix $y$ and $H_y\le N$
by the red fusion just proved.

## 2. The two pure classes

We record exactly the LP input. From LP §§1–3 there is
$K\lhd X$ with $X/K=C_2^2$, $X=TK$, and
$$
              A=T\cap K=A_1\times A_2,\qquad
                       A_i\cong D_m ,
$$
where the dihedral group has order $m$ and $D_4$ is a four.
The involutions supported on just one coordinate are pure, meaning
that both lifts have square $z$. Those in both coordinates are
paired. The two sets of pure involutions have disjoint $K$-classes,
called $\mathcal P_1,\mathcal P_2$. The involution
$yZ$ with $y=(x,1)$ for a reflection $x$ of the first original
dihedral group is single and interchanges $A_1,A_2$. In particular
$A_i$ here are the two factors of the quotient of the quaternion
product LP (1), distinct from the two original dihedral factors.

For the dependence on fusion, LP §2 separates the two single classes
in $T/A$ via their unique red lifts and the two distinct types of
inner fours in $L_t$. This uses the absence of determinant signs in
LS. For $m\ge8$ the two central pure involutions cannot fuse in $K$
since normalizer adjustment would interchange their pair in $Z(A)$
by a group acting there with odd order. If any pure class met both
factors, move an involution in one factor to a fully centralized
representative in the other, adjusting to carry the entire source
Sylow centralizer into $A$. Here fully centralized means that the
centralizer in $A$ has largest order among all representatives
there, hence is Sylow in the actual centralizer by Sylow conjugacy.
Every involution of the opposite source factor gives a paired product
with the source involution. It must land in the factor opposite the
target, so that whole factor is carried onto its mate. This fuses the
two central pure involutions, a contradiction. At $m=4$ one uses
the odd action of $N_K(A)$ on the two pure triples and abelian
Sylow fusion. We use no uniqueness of pure coordinates outside $A$.

## 3. A transfer lemma for a pure centralizer

Suppose $m\ge8$. Put $a\in Z(A_1)^\#$ and $J=C_K(a)$, so $A$ is
Sylow in $J$. We construct $R\le J$ with Sylow group $A_2$ and
$J=R A_1$.

First, two reflections of $A_1$ conjugate in $J$ are conjugate
in $A_1$. Indeed any $J$-conjugate of a reflection lying in $A$
is an involution of $A_1$ by the pure-class separation. It is
different from $a$, since that is central in $J$. Thus it is
a reflection. Its centralizer in $A$ always has order $4m$,
so is Sylow in its centralizer in $J$. Adjust the given transporter
to map one such Sylow centralizer to the other. It must send $A_2$
to $A_2$, by separation on its generating involutions.
Now in
$$
                            P=N_J(A_2)/A_2
$$
the group $D=A_1$ is Sylow and its central involution $a$ is
central in $P$. We justify reflection fusion in this dihedral case.

A transporter of reflections in $P$ carries their fours generated
with $a$ to each other. For a proper dihedral subgroup $D_0$ of
$D$ containing $a$ and a reflection (including a four), its
normalizer in $D$ has order $2|D_0|$. Indeed if the rotation group
is $\langle h\rangle$ and the rotations in $D_0$ are
$\langle h^j\rangle$, a rotation $h^s$ normalizes $D_0$ exactly
when $j\mid 2s$, and one reflection is already present.
The normalizer is itself dihedral. This order is maximal for
its $P$-conjugates inside $D$, since each is noncyclic of the same
order, and so $N_D(D_0)$ is Sylow in $N_P(D_0)$. To see the last
step, move a Sylow subgroup of $N_P(D_0)$ containing $N_D(D_0)$
into $D$ by conjugation in $P$ and use the order bound there.
Moreover the induced automorphism group is a two-group. For a four
it fixes $a$, and for a larger dihedral group this follows by the
choices of an odd power for the rotation and an arbitrary reflection
for the other generator.

Thus a transporter on $D_0$ may be extended, without changing its
restriction there, to one carrying $N_D(D_0)$ to the corresponding
normalizer at the target. Use Sylow conjugacy in the target normalizer
in $P$ and remove the final factor in its Sylow subgroup, since the
induced automorphism group is already covered by that Sylow subgroup.
Iterate until reaching $D$. All automorphisms of $D$ induced by
its normalizer in $P$ are induced by $D$ itself for the same reason.
This proves reflection fusion in $P$, and hence in $J$ since both
reflections were in $A_1$.

Transfer in $J$ from $A$ to $A_1/A_1'$ now agrees on $A$ with
the natural projection. For reflections every fixed coset contributes
that projection and the number is odd. Every conjugate of an involution
in $A_2$ lying in $A$ is in $A_2$, so contributes trivially. The
remaining cycles have length two. These involutions generate $A$.
Write $J_1$ for the kernel. Then
$$
            J=J_1 A_1,\qquad A\cap J_1=A_1'\times A_2=:T_1,
                         \qquad T_1\in\operatorname{Syl}_2(J_1).
$$
To remove the remaining cyclic factor, suppose at some stage $J_i$
has Sylow group $C\times A_2$ for $C$ a nontrivial subgroup of
$A_1'$. Use transfer to $C/C^2$ by first projection. It kills
$A_2$ by separation on its generating involutions. For a generator
$u$ of $C$, every conjugate of a nonidentity power $u^j$ lying in
$C\times A_2$ has involution power $a$, since $a$ is central in $J$.
Thus the first projection has the full order of $u^j$. In the transfer
on $u$ the fixed cosets all contribute the nontrivial element
of $C/C^2$, and longer cycles contribute trivially since the relevant
power has smaller order. This uses only first-coordinate **order**.
Control of fusion from the center into the center would not justify
an assertion about all conjugates into a Sylow subgroup. The kernel
$J_{i+1}$ of this transfer has Sylow group $C^2\times A_2$ and
$J_i=J_{i+1} C$. Iterating gives the required $R$ with
$J=R A_1$ and $A_2$ Sylow in $R$.

## 4. The dihedral case

Still suppose $m\ge8$. The intersection $R\cap M$ contains $A_2$.
If proper it is strongly embedded in $R$. Indeed a transporter in
$R$ between involutions $b,b'$ in $A_2$ would carry the paired
element $ab$ to the paired element $ab'$, so belongs to $M$ by (1).
Sylow conjugacy in $R\cap M$ gives the assertion for all its
involutions. By [II.12, e12:series](../../Embedding/12-recognition.tex)
a group with a strongly embedded subgroup and a four has Sylow
two-group isomorphic to one of the three strongly embedded simple
models' Sylow groups. In each, the involutions of one Sylow group
commute pairwise, by e12:read and its proof there. This is impossible
in $D_m$ of order $m\ge8$. Thus $R\le M$, giving $C_K(a)\le M$.
Similarly $C_K(b)\le M$ for $b\in Z(A_2)^\#$.

For $g\in K$ the element $a b^g$ has even order $2e$, since otherwise
the two involutions would be conjugate in their dihedral subgroup.
Put $u=(a b^g)^e$. It centralizes $a,b^g$. If $e$ is even then
$au$ is conjugate to $a$ and $b^g u$ to $b^g$, by the reflection
classes. Conjugate the commuting pair $a,au$ into $A$ by $K$.
Both must lie in $A_1$, so $u\in\mathcal P_1$. Similarly
$u\in\mathcal P_2$, impossible. If $e$ is odd then $au$ is
conjugate to $b^g$, so the same pair shows $u$ is paired.
Now $u\in M\cap M^g$ by the two centralizer inclusions. Apply (1)
to $u^{g^{-1}}$ and $u$. It follows that $g\in M$. Hence $K\le M$,
and $M=X$.

This uses the parity argument of LP §5 up to detection of a paired
involution. The final step uses (1), avoiding any uniqueness assertion
for decompositions of paired involutions outside $A$.

## 5. The case of two fours

If $m=4$, then $A$ is elementary abelian of order sixteen. Put
$B=O_{2'}(K)=O_{2'}(X)$, where equality follows from $[X:K]=4$.
We have $B\le M$, by four generation on the diagonal four of
$A_1\times A_2$, whose three involutions are paired. Their
centralizers in $X$ lie in $M$ by (1). Use hats for images modulo
$B$ and identify $A$ with its image.

Fusion of subsets of $A$ in $\widehat K$ is controlled by the
normalizer of $A$ by Sylow adjustment. It is unchanged on passing
through $B$, since any transporter into $A$ modulo $B$ can be
adjusted in the odd preimage by Sylow conjugacy to give the indicated
images exactly. The action induced by $N_{\widehat K}(A)$ is
$C_3\times C_3$ on the two fours. Indeed it preserves the pure triples
separately, so its odd order divides nine. The nine paired elements
are one $\widehat K$-class by LP §3. Thus the order is nine. The only
proper nonzero invariant subspaces are the two factors. To check this
use differences under a rotation acting on one factor only, which
span that factor from any vector with nonzero projection there.

If $O_2(\widehat K)\ne1$, it lies in $A$ and is stable also under
the interchange by $yZ$. Thus it is $A$. Then $K=B N_K(A)$ by
Sylow conjugacy in $BA$, and $N_K(A)\le M$ by (1). As $X=TK$
this suffices.

Suppose $O_2(\widehat K)=1$. Choose a minimal normal subgroup of
$\widehat K$, a product of nonabelian simple groups by the two
trivial cores. Each factor has a Sylow group of order at least
four by Parts I and II. Thus there are at most two such factors.
The normalizer of $A$ preserves each. Indeed $A$ cannot interchange
them, since it centralizes the nontrivial intersections with itself
of the two direct factors. These intersections are Sylow there,
by normality of the product and the direct product order formula.
The normalizer modulo $A$ has odd order. Thus each factor has
Sylow group one of $A_1,A_2,A$. The last possibility is excluded
by [VI.1, a01:reduction](../../Abelian/01-reduction.tex), proved
through [VI.10](../../Abelian/10-separation.tex), independently of
the later rank-three recognition. A simple group with abelian
Sylow two-group of rank four would be $\operatorname{PSL}_2(16)$,
with all nonzero elements of $A$ conjugate by scalar multiplication,
contrary to separation.

We therefore have a simple factor with Sylow group $A_i$, normal
in $\widehat K$ by the Frattini argument on the minimal normal
subgroup and its Sylow group if needed. Explicitly $\widehat K$
is the product of that minimal normal subgroup with the normalizer
of its intersection with $A$. This intersection is a product of the
corresponding Sylow groups, normal in $A$, so $A$ is Sylow in the
normalizer. The action of that normalizer on the at most two factors
is trivial by the same argument as above. Conjugating by $yZ$ gives
a distinct simple normal factor on the other four. They commute.
Write $J=J_1\times J_2$ for their product inside $\widehat K$,
with $A_i\le J_i$. It contains $A$. Each factor has one class of
involutions by [III.8](../../RankTwo/08-four-recognition.tex) and
the rank-two shape theorem, or by the fixed-point-free rotation
induced on its own Sylow four by abelian Sylow fusion and isolation.

The image $\widehat M$ contains the full centralizer of
$\widehat{yZ}$ by (2) and odd fixed lifting. It thus contains the
diagonal of the two factors under their interchange. It contains
$A_1$ individually. Conjugating $A_1$ by the diagonal generates
$J_1$ by simplicity, hence also $J_2\le\widehat M$. The paired
elements of $A$ form one $J$-class. Since $J\lhd\widehat K$ and
contains $A$, every $\widehat K$-conjugate of such an element lies
in $J$ and is conjugate inside $J$ into $A$, still paired by odd
lifting. Thus $\widehat K=J C_{\widehat K}(p)$ for a paired $p\in A$.
Its centralizer lifts into $M$ by (1). Again $M=X$.

## 6. Consequence and bounds

We have shown $H_z\le N$. By §1 and $H_t\le N$ the full
centralizers in $G$ of all involutions of $S$ lie in $N$ and their
fusion is realized in $N$. Thus if $N<G$ it is strongly embedded.
Indeed a transporter between any two involutions of $N$ can first
be adjusted into a transporter on $S$ by Sylow conjugacy in $N$,
then corrected by an element of $N$ to fix its source. This
contradicts [II.1, e01:points](../../Embedding/01-reduction.tex),
since there are two involution classes. Hence $N=G$, and the
normal odd group $U$ is trivial.

By (4) of the preceding note $B_t$ is cyclic of order dividing
$k$. The last derived subgroup $\mathcal L_t$ of the preimage
of $L_t$ is perfect and projects onto $L_t$. Since
$\operatorname{Aut}(B_t)$ is abelian it centralizes $B_t$.
Consequently $\mathcal L_t$ is quasisimple of odd center, normal
in $H_t$. This supplies the hypothesis missing from LP §4.
For $r=3$, $k=1$ so $B_t=1$ outright.

All transfers just used are transfers of explicit homomorphisms
on two-subgroups of subgroups of $H_z/Z$.
Each stage is a table calculation using [I.2, c02:transfer](../../OddOrder/02-solvable.tex).
Successive normalizer extensions strictly increase the dihedral order,
and cyclic transfers strictly decrease $|C|$, at most $|G|$ steps
each. Tests for intermediate groups, centralizers and fusion use
subgroup masks in the initial table or a table of smaller size. The
minimal normal subgroup in §5 is chosen within one such table by
a bounded search. VI.1, a01:reduction, is used only on a specified
simple factor with elementary Sylow group of order sixteen. No
conclusion about $G$ is supplied by the proper-section catalogue
premise.
