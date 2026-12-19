# Five letters with a shared component four

## J1. Selection and fusion data

Take the singleton hypotheses of [07 §1](07-ReciprocalGrid.md)
at $A_5$. If each $K_i$ contains a label, apply
[T09 K2](../T09/TwoCrossing.md) and [13](13-FiveGrid.md).
We treat the other case. Restrict to the nonempty subset
$\Delta_0$ of [T09 K1](../T09/TwoCrossing.md), closed under
matching there. Call its points marked. We prove that the
group is $J_2$, with the tag-three index six witness of
[06 W3–W4](06-Witness.md).

Use [T09 K3–K10](../T09/TwoCrossing.md) and
[L1–L4](../T09/TwoCentralizer.md). In particular their uses
of [T05 S](../T05/01-statements.tex) include the case of
the simple group $G$ itself. Write $P=\widehat P$ as in L1,
so that
$$
 \begin{gathered}
 |P|=128,\quad P=P_0\rtimes\langle v\rangle,\qquad
 A=Z(P_0)=P_0',\quad |A|=4,\quad A=\langle a,b\rangle,
 \quad Z(P)=\langle a\rangle ,\\
 V,V'\le P_0,\qquad V^v=V',\quad |V|=|V'|=16,\qquad
 V\cap V'=A .
 \end{gathered}                                                \tag{1}
$$
Here $P$ is Sylow in $G$, $V,V'$ are elementary, $v$ is an
involutory semilinear interchange, and $C_{P_0}(v)$ is
quaternion of order eight. The equality for $P_0'$ follows
from the mixed commutator $et$ in K5. On $A$ the action of
$v$ fixes just $\langle a\rangle$. The marked points in $P$
are the twenty-four members of $(V\cup V')-A$. All the others,
namely $A^\#$ and the eight involutions outside $P_0$, form
a second class. The marked points in $P$ form a single orbit
under $N_G(A)$. Indeed K7 realizes the conjugacies on $V'-A$
by the rotation and the mixed commutators, preserving $A$,
and $v$ interchanges the spaces. The rotation also cycles
$A^\#$. The eight outside involutions form a $P$-class.

For $t\in V-A$ write $T_t=R_t\cap V$. In $X_t$ we have
$$
                    X_t=M_t\times Q_t,\qquad
    M_t\simeq A_5,\qquad Q_t=T_t B_t/B_t,\qquad
                   M_t\cap (VB_t/B_t)=AB_t/B_t .             \tag{2}
$$
This uses K10 and the absence of a field part at five.
The four $T_t$ is the matched plane of $t$ in $V$. In particular
$V=T_t\times A$, and $V$ is Sylow in $H_t$.

## J2. A normalizer criterion

Fix $t\in V-A$. We claim that for $N\le G$,
$$
            N\ \ge\ \langle N_G(A),H_t,B_a\rangle
                     \quad\Longrightarrow\quad N=G .         \tag{3}
$$
We prove this criterion also with K10 at arbitrary $q$
in its range. For that formulation replace (2) by the
statement of K10 including its cyclic odd quotient.
In either case $P\le N$.

First $A$ cannot be strongly closed in $P$ with respect to
$N$. Otherwise apply [T05 N1](../T05/02-closure.tex) to
$Y=N/O(N)$, identifying $P$ with its image. The image
of $A$ is not normal in $Y$. Indeed $O(N)\cap H_t\le B_t$,
and the image of $A$ in $X_t$ is a nonnormal Sylow four
of $M_t$. Thus there is a moving component $J$ of $Y$.
Any such component is simple with $J\cap A=A$. In fact
the image of its intersection in its simple quotient has
rank at least two by T05 S and N1a, which already uses up
all of $A$ and leaves no room for a nontrivial center
$Z(J)\le A$. Distinct such components cannot commute and
have this intersection in common. Consequently $P_0$,
which centralizes $A$, normalizes $J$.

By T05 S the involutions of $P\cap J$ are just $A^\#$ and
the nonabelian Sylow alternative at rank two is only
$\operatorname{PSU}_3(4)$. That would give $|P\cap J|=64$,
so its intersection with $V$ would have order at least
eight, impossible. Hence $A$ itself is Sylow in $J$.
The abelian Sylow conclusion of [T04](../T04/02-witness.tex)
and T05 S gives $J\simeq\operatorname{PSL}_2(s)$ with
$s\equiv3,5\bmod8$ odd. A two-group acting on $J$ and
centralizing $A$ has abelian image. Indeed the extension
degree is odd, so that image is projective. The centralizer
of the inner four in the projective group is just the four
by the rotation and reflection calculation of
[T09 J2](../T09/TwoGrid.md) and
[LineRoots §4](../../HighRank/standard/LineRoots.md).
Thus $P_0'=A$ centralizes $J$, contradicting simplicity.
This proves the failure of strong closure.

It follows from (1) and the two classes that $v$ is conjugate
to $a$ in $N$. Choose a conjugation taking $v$ to $a$ and
adjust in $C_N(a)$ so that $C_P(v)$ goes into $P$.
The element $a$ is the nonidentity square in
$C_P(v)=C_{P_0}(v)\times\langle v\rangle$. Its image is
therefore a nonidentity involutory square in $P$, so belongs
to $P_0$ by index two and to $A$ by its class. Apply a
further rotation of $A$ in $N$ to send that image back
to $a$. We have found an element of $C_N(a)$ sending $v$
into $A-\langle a\rangle$.

Use now the extraspecial group $D\lhd X_a$ of L1.
Its five singular points in $D/\langle a\rangle$ are
$\bar b$ and the four images of the interchange involutions.
The image of $P$ fixes $\bar b$ and is transitive on the
other four. Thus $C_N(a)$ acts transitively on all five.
It also contains the full stabilizer of $\bar b$ in $H_a$.
Indeed a lift of a stabilizer normalizes $A B_a$ since
$A/\langle a\rangle$ represents that point. Adjust by
$B_a$ by Sylow conjugacy there to normalize $A$ itself.
Both groups used for this adjustment are in $N$ by (3).
It follows that $H_a\le N$.

By (1) the two classes on involutions in $P$ are already
realized in $N$, and their representatives $a,t$ now have
their full centralizers in $N$. Sylow conjugacy shows that
$N$ controls fusion of its involutions and contains their
centralizers. If $N$ were proper, adjusting each transporter
between such involutions by an element of $N$ would give
strong embedding. This contradicts
[II.1](../../Embedding/01-reduction.tex) with the two classes.
This proves (3).

## J3. The odd values on the entire four-space

Return to $q=5$ and (2). Put $B_i=O(H_i)$ for **every**
$i\in V^\#$, including those in $A$. We show
$$
                       C_{B_i}(j)\le B_j
                  \qquad(i,j\in V^\#).                         \tag{4}
$$
The image on the left in $X_j$ is odd normal in the image
of $H_i\cap H_j$, which is $C_{X_j}(i)$ by odd fixed lifting.
So it is enough to show $O(C_{X_j}(i))=1$.

* For $j\in V-A$ the point $i$ either belongs to $T_j$,
  giving $C_{X_j}(i)=X_j$, or has nonidentity component
  in the four $A$ of (2). In the latter case the centralizer
  is a two-group since a double transposition in $A_5$ has
  centralizer a four.
* For $j\in A^\#$ and $i\in V-A$, L4 gives a two-group.
* For distinct $i,j\in A^\#$ rotate $j$ to $a$. Use the
  group $D$ of L1. Any odd normal subgroup of $C_{X_a}(i)$
  centralizes $C_D(i)$ since both are normal there. On
  $D/\langle a\rangle$ it therefore fixes pointwise the
  hyperplane $\bar i^\perp$ for the commutator form.
  It acts trivially on the remaining quotient of order
  two. A linear map fixing a hyperplane pointwise and its
  quotient has square one in characteristic two, so the
  odd subgroup acts trivially. The kernel on this space
  is $D$ by L4. This proves triviality. Equal points use
  $O(X_a)=1$ directly.

By [I.11.3](../../OddOrder/11-conclusion.tex#L64) at rank
four, the $V$-invariant odd values (4) generate an odd
subgroup $U$ with $C_U(i)=B_i$ for every $i\in V^\#$.
For any four $F\le V$ coprime generation now gives
$$
                  U=\langle B_i:i\in F^\#\rangle .             \tag{5}
$$
Take $F=A$ to get $N_G(A)\le N_G(U)$, and take $F=T_t$
to get $N_G(T_t)\le N_G(U)$. In $H_t$ we have
$R_t=B_t T_t\lhd H_t$ by (2), so $H_t=B_t N_{H_t}(T_t)$
by Sylow conjugacy in this product. Hence $H_t\le N_G(U)$.
Also $B_a\le U$. By (3), $U\lhd G$, forcing $U=1$.
In particular the odd kernels at both classes vanish.

## J4. Recovering a standard component

Take the actual subgroup $J=M_t=H_t'\simeq A_5$ of (2).
Put $C=C_G(J)$ and $T=T_t$. For every $r\in T^\#$ the
matched comparison (C1) gives $M_r=J$ and $R_r=T$.
Indeed $T$ is central in $H_t$ and the actual common
perfect restrictions identify the two components once
the odd cores have vanished. Thus
$$
                    C_C(r)=T\qquad(r\in T^\#).                 \tag{6}
$$
It follows that $T$ is Sylow in $C$, since a larger
two-group through it would have a larger normalizer
of $T$, whose action on $T^\#$ fixes a point, contrary
to (6).

Also $C\le C_G(A)$ since $A\le J$. This latter group is
in $H_a=X_a$ and acts on the five singular points of L1
fixing $\bar b$. The kernel on them is a two-group, so
the odd part of $|C|$ divides three. Hence $|C|=4$ or
$12$. If $T$ were not normal, $N_C(T)=T$ and central
Sylow transfer would give a normal odd complement of
order three. Some involution of $T$ centralizes this
complement, contrary to (6). Thus all involutions of $C$
belong to $T$. In particular any one of them uniquely
determines $J$ as its centralizer's derived group.
This proves that $C$ is tightly embedded and
$N_G(C)=N_G(J)$. No conjugate of $J$ lies in $C$ by order.

The hypotheses of [SmallFive §1](../../HighRank/standard/SmallFive.md)
are therefore satisfied. Every involution of $J$ is conjugate
to a member of $A^\#$, hence unmarked. All involutions of
conjugates of $C$ are marked. Thus no involution of $J$
centralizes a conjugate of $J$. Apply
[Theorem J](../../HighRank/standard/SharedExchange.md)
and [Theorem JG](../../HighRank/standard/SharedGlue.md).
These give order $604800$ and the explicit comparison
on the $315$ involutions. Use [06 W3–W4](06-Witness.md)
at index six for the required marked generators and
literal presentation witness on $G$.

The new actions here use the two elementary groups of
order sixteen, $P$ of order $128$, and the five singular
points. The odd subgroup in (5) is a closure in the input
table and (3) uses conjugator lists from the same table.
All mappings into quotients are on the specified subgroup
masks. With the bounds of K, L, T05, Part I and 06 these
arguments transfer uniformly to $I\Sigma_1$.
