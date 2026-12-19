# Reciprocal fixed groups and a pair modulo an odd subgroup

## 1. Statement

Continue with the singleton occurrence hypothesis of
[Theorem C](04-Singleton.md). For this argument we require only
that $G$ be nonabelian simple, $\Delta$ conjugation-invariant
and $M_t,K_t,Q_t,R_t$ equivariant and normal in their respective
groups, with a common isomorphism type $M$ of quasisimple
component, and the following comparison. Every involution
of $R_t$ belongs to $\Delta$ and is matched with $t$, with
(C1) including its isomorphism on common fixed groups.
The comparison is proved in C §2. We need no assumption on the
ranks of $Q_t$ at occurrences away from the given configuration.

Take a crossing $a,b$ and elementary abelian groups $F,E$ of
ranks at least two satisfying
$$
     a\in F\le R_a\cap K_b,\qquad
     b\in E\le R_b\cap K_a,\qquad [F,E]=1.                    \tag{G1}
$$
Thus each line of either group is internal to the component
at every line of the other group. Indeed, for $f\in F^\#$
the match with $a$ gives $F\le R_f$, $E\le K_f$ by (C1),
and similarly for $e\in E^\#$. No $f,e$ are matched by (C1),
or $a,b$ would be. In particular $F\cap E=1$.
Assume the following two generation tests:
$$
 M_a=\langle C_{M_a}(e):e\in E^\#\rangle,\qquad
 M_b=\langle C_{M_b}(f):f\in F^\#\rangle.                      \tag{G2}
$$
Each holds simultaneously after replacing $a,b$ by any $f,e$
respectively by the equivariance of (C1). Write
$$
 D_{fe}=U_f\cap U_e,\qquad
             W=\langle D_{fe}: f\in F^\#,\ e\in E^\#\rangle.
                                                               \tag{G3}
$$

**Theorem G.** If $W$ has odd order, then $M$ is simple and
there is an equivariant family of proper subgroups $L_i$ with
$L_i/O(L_i)\simeq M\times M$. For the preimages $A,B$ of
the two factors of any one such quotient the following hold.

* Every involution of $A$ or $B$ belongs to $\Delta$, and
  uniquely determines both its subgroup $L_i$ and which of
  its factors it belongs to. Thus $H_x$ for any such $x$
  preserves both factors individually, including their
  preimages. For distinct members of the family every
  intersection of two factor preimages has odd order.
* For every involution $x$ of $A$, $K_x\le B$ and
  $K_x O(L_i)=B$. The analogous assertion holds with
  $A,B$ reversed.
* For two commuting such involutions in the same $L_i$,
  membership in the same factor is equivalent to matching.
  In this assertion distinct involutions in opposite factors
  need only commute modulo $O(L_i)$ unless actual commutation
  is specified.

The oddness hypothesis on $W$ is automatic if either rank
in (G1) exceeds two. When both ranks are two, it suffices
to supply a single odd group containing all nine $D_{fe}$.
The [pair argument](06-Pairs.md) deals with the resulting
configuration. In particular this construction does not
assume a prior identification of actual commuting quasisimple
lifts in $G$.

## 2. Pure values

Here only (G1) is assumed. Call the elements of $F^\#\cup E^\#$
pure. For $f\in F^\#$ and $e\in E^\#$ put
$$
       \theta(f)=\langle D_{fe}:e\in E^\#\rangle,\qquad
       \theta(e)=\langle D_{fe}:f\in F^\#\rangle .
$$
Each value is in its own odd core. We prove
$$
 \begin{gathered}
       [U_f,E]\le\theta(f),\qquad [U_e,F]\le\theta(e),\\
       C_{\theta(x)}(y)\le\theta(y)
                    \qquad(x,y\text{ pure}).                 \tag{G4}
 \end{gathered}
$$
This is the pure part of [S §§3–5](02-Separation.md).
Here are details accounting for the different local hypotheses.

At a pure $y$ the images of $F,E$ lie respectively in the
commuting normal subgroups $Q_y,M_y$ when $y\in F^\#$ and
in $M_y,Q_y$ when $y\in E^\#$. They each have trivial odd
core. For pure $x$ the image of $C_{U_x}(y)$ is normal odd
in $C_{X_y}(\pi_y(x))$ by odd lifting. Hence it centralizes
the normal subgroup on the side opposite to $x$. Moreover
the two odd cores in $X_y$ at $\pi_y(f),\pi_y(e)$ intersect
trivially. Indeed the latter centralizes the normal subgroup
containing $\pi_y(f)$, whose centralizer is normal in $X_y$
and contained in $C_{X_y}(\pi_y(f))$. Its intersection with
the former odd core is therefore trivial. It follows that
$$
  [C_{U_f}(y),E]\le U_y,\qquad [C_{U_e}(y),F]\le U_y,\qquad
                    C_{D_{fe}}(y)\le U_y.                     \tag{G5}
$$
These arguments also apply at coinciding points.

For a four $E_0\le E$, (S8) and the argument of (S9) give
$$
 [U_f,E_0]\le\langle D_{fe}:e\in E_0^\#\rangle,\qquad
 C_{[U_f,E_0]}(E_0)\le\bigcap_{e\in E_0^\#}U_e.
$$
For the second inclusion each fixed element on the right
of (S8) belongs to some $D_{fe}$, and to $U_{e'}$ for all
$e'\in E_0^\#$ by (G5). In fact the generated
subgroup on $E_0$ is $\theta(f)$: for $d\in E^\#$ and a
fixed $e\in E_0^\#$,
$$
 D_{fd}=[D_{fd},e] C_{D_{fd}}(e)
             \le [U_f,e]D_{fe}
             \le \langle D_{fe'}:e'\in E_0^\#\rangle .
$$
The same argument works with a different commuting family
$E'$ through the same $e$, provided both families satisfy
(G1) with the same $F$. Thus $\theta(f)$ is unchanged by
such a replacement. In particular we can use any four in $E$
through $e$ in (S9) to get $[U_f,e]\le\theta(f)$, and
$C_{\theta(f)}(E)\le U_e$. Use also the reversed conclusions.

For $Z=C_{\theta(x)}(y)$ take the action of the group opposite
to $x$. Its displacement subgroup lies in $U_y$ by (G5),
and its fixed subgroup lies in some $D_{fe}$ and so in $U_y$
by (G5). This gives $Z\le U_y$. Now use the action of the
group opposite to $y$ on $Z$. Its displacements are in
$\theta(y)$ by the first part of (G4). Its fixed points
belong to the odd core at every point opposite to $y$ by
the just-proved inclusion applied with those points in place
of $y$. Thus they too are in $\theta(y)$, proving (G4).

If $E$ has rank at least three,
[I.11.3](../../OddOrder/11-conclusion.tex#L64) on $E$ gives
an odd group generated by the $\theta(e)$, which is already
$W$ by (G3). Likewise for $F$. When both ranks are two
we need only oddness of $W$ and the containments
$\theta(x)\le W$, with no claim about equality of fixed groups.

## 3. Independence through a pair

Write $W(F,E)$ for (G3). Its definition as the subgroup
generated by the values on either side and the replacement
calculation in §2 show that this group is unchanged if
one side is replaced through the same point, while retaining
(G1). Any two choices $F,E$ and $F',E'$ through $a,b$
can be compared this way, after an adjustment in $D_{ab}$.
In fact $[F,E']\le D_{ab}$ since $F\le R_a\cap K_b$ and
$E'\le R_b\cap K_a$. Also $D_{ab}$ is normal in $H_a\cap H_b$.
By parity the group $E'$ normalizes a Sylow 2-subgroup
$F^u$ of $FD_{ab}$, with $u\in D_{ab}$. It centralizes
$F^u$ since commutators lie also in $D_{ab}$. Thus pass from
$F^u,E^u$ to $F^u,E'$ and to $F',E'$. Since $u\in W(F,E)$,
the claimed independence follows, without assuming oddness.

Write the common group as $W(a,b)$. It is normalized by
$H_a\cap H_b$. Moreover $W(a,b)=W(f,e)$ for all pure pairs
from (G1). Under (G2), $K_a$ is generated by its $C_{K_a}(e)$:
the fixed elements in $M_a$ lift by parity, and the odd
kernel is generated by its fixed groups on a four.
Likewise for $K_b$. Therefore **all** $K_f,K_e$ normalize
$W$. By (G4), $[U_f,E]\le W$ and we have
$$
                         [U_f,K_f]\le W                       \tag{G6}
$$
since $K_f$ normalizes both $W\cap U_f$ and $U_f$, and the
normal closure of $E$ in $K_f$ is $K_f$. For the latter,
$E$ has noncentral image since $E^\#$ is unmatched with
$f$. Its normal closure therefore maps onto $M_f$ and
has soluble odd perfect quotient, hence equals $K_f$.
The corresponding assertion holds at each $e$.

## 4. A commuting pair of images

Now assume $W$ odd. Use hats for images in $N_G(W)/W$.
Each $\widehat K_f$ is quasisimple, with central odd kernel
over $M_f$ by (G6), and similarly on the other side. Here
$K_f\cap W$ is normal odd in $K_f$, hence contained in
$K_f\cap U_f$. A central extension of a quasisimple group
by a central kernel, if perfect, is quasisimple since a
lift of a central element has a central displacement
homomorphism on the perfect group. For any matched $a,f$
the common last derived group of (C1) maps onto both
components, so covers both quasisimple images by perfectness.
Consequently
$$
     \widehat A=\widehat K_f\ (f\in F^\#),\qquad
     \widehat B=\widehat K_e\ (e\in E^\#).
$$
For each $f$ the group $C_{K_b}(f)$ normalizes $K_f$.
Thus $\widehat B$ normalizes $\widehat A$ by (G2), with
the reverse also true. They are distinct since the image
of $F$ is noncentral on $\widehat B$ and centralizes
$\widehat A$ by (G1), (G6) and perfectness. The two
quasisimple groups therefore commute.

In fact $Z(M_b)=1$. Otherwise choose a central involution of
$M_b$. Each element of $F E$ fixes it modulo $U_b$, since
$F\le K_b$, $E\le R_b$. In $C_{K_b}(F E)$ it has an
involution lift $z$ by parity and Sylow lifting. Then
$z\in R_b$, and $z$ centralizes $\widehat A$ modulo $W$
because $z\in K_b$. For any $f\in F^\#$ it normalizes
$K_f$ since it centralizes $f$. Hence
$[z,K_f]\le K_f\cap W\le U_f$, giving $z\in R_f$. This
contradicts the odd intersection of $R_f,R_b$ at a crossing.
All component centres under consideration are 2-groups,
so $M$ is simple and $\widehat A,\widehat B$ have odd centres.

## 5. Propagation to all involutions in a factor

Put $A^*=K_a W$, $B^*=K_b W$. We prove
$$
 c\in B^*\text{ an involution}\quad\Longrightarrow\quad
        c\in\Delta,\qquad K_c W=A^*.                          \tag{G7}
$$
The assertion on $A^*$ holds symmetrically. First work in
$K_b$. Start at $a$ with $F,E$ as in (G1). Along a path of
commuting involutions of $K_b$ we keep at the current $f$
a configuration as follows:
$$
 f\in F_0\le R_f\cap K_b,\qquad b\in E\le R_b\cap K_f,
 \qquad [F_0,E]=1,\qquad W=W(f,b),\quad K_f W=A^*.
$$
Both ranks are at least two and $E$ gives fixed generation
on $M_f$. There is no need for $F_0$ to give fixed generation
on $M_b$ after the first step.

Let $c\ne f$ be the next involution, commuting with $f$.
Since $c\in K_b$, it centralizes $\widehat A$ modulo $W$,
and normalizes $K_f$ by $c\in H_f$. Thus $c\in R_f$ and
is matched with $f$. We may arrange $[c,E]=1$ by conjugating
$c$ by a member of $C_{O(K_b)}(f)$. Indeed $E$ normalizes
$C_{K_b}(f)$ and acts trivially on its image modulo
$O(K_b)$, since $E\le R_b$. Obtain a fixed representative
for the image of $c$ by parity, then an involution above
that image by taking a power. The old and new representatives
are conjugate by the odd kernel by Sylow conjugacy. This
conjugation fixes $b,f$ and belongs to $K_b$, which normalizes
$W$ and $A^*$. We may undo it after the step, carrying
the new configuration with it.

Now $F_1=\langle f,c\rangle$ and $E$ satisfy (G1) through
$f,b$. We have $E\le K_c$ by (C1), so they also satisfy
(G1) through $c,b$, and $E$ gives fixed generation on $M_c$
by (C1). Independence in §3 gives $W=W(c,b)$ and
$W=W(c,e)$ for every $e\in E^\#$. Thus $K_c$ normalizes
$W$, and (G6) holds at $c$ using just the generation by
$E$. By (C1) with $f,c$ we obtain $K_c W=A^*$ as in §4.
This completes the step.

Each involution of $K_b$ is conjugate in $K_b$ to one in
a chosen Sylow subgroup through $a$, where the path exists
via a central involution. Conjugation in $K_b$ preserves
$W$ and $A^*$. Also each involution of $B^*$ is conjugate
into $K_b$ since the latter has odd index. This proves (G7).

## 6. Recovering the pair intrinsically

For commuting $c\in B^*, d\in A^*$ involutions we have
$d\in K_c$ and $c\in K_d$. In fact $K_c W=A^*$ by (G7),
and $K_c$ is normal in $H_c$. Thus $H_c\cap A^*$ modulo
$K_c$ is odd, giving the assertion. For two commuting
involutions in $B^*$ the action of one on the other's
component is trivial by projecting modulo $W$, since each
$K_c$ projects to $\widehat A$. Thus such a pair is matched.
Similarly for $A^*$. The sets of involutions in $A^*,B^*$
are disjoint since their images modulo $W$ meet centrally
in groups of odd centre.

Form the undirected graph on $\Delta$ with an edge between
distinct commuting $c,d$ when $d\in K_c$ and $c\in K_d$.
Take the connected component $i$ containing $a,b$ and let
$$
                        L_i=\langle K_c:c\in i\rangle .
$$
Every edge incident with a vertex in one of $A^*,B^*$
goes to the other by (G7). Also every involution of $K_c$
is a neighbor for $c\in i$, by the first paragraph.
Consequently $i$ consists of involutions of $L_i$, and each
$K_c$ preserves $i$ by equivariance since it fixes $c$.
Thus $L_i$ preserves $i$. It normalizes $A^*,B^*$ since
their images commute. Modulo $W$, $L_i$ has image
$\widehat A\widehat B$ since it contains $K_a,K_b$.

The inverse image in $L_i$ of
$Z(\widehat A\widehat B)$ is precisely $O(L_i)$ since the
kernel is odd, the centre odd and the remaining quotient
a direct product of two nonabelian simple groups of type $M$.
The two factor preimages in $L_i$ are therefore the products
$K_a O(L_i),K_b O(L_i)$. Their involutions are exactly the
vertices of $i$. Indeed each such involution can be conjugated
into $K_a$ or $K_b$ in $L_i$ by odd index inside the relevant
factor preimage. Conversely each vertex, by an incident edge,
lies in the preimage on the corresponding side. No involution
occurs on both sides. These descriptions prove $K_c O(L_i)$
equals the opposite factor preimage for each vertex by (G7).

Transport along $G$ gives the family on the conjugates of $i$,
with no choices since the graph is intrinsic. Each vertex
stabilizer preserves the two factor preimages individually
by the same descriptions. The groups $L_i$ are proper by
simplicity of $G$ and the displayed direct product quotient.
If only one graph component occurred in this orbit, $L_i$
would be normal in $G$, impossible. This proves Theorem G.
