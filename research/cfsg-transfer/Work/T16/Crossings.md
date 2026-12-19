# Passing to a generating four at Mathieu crossings

## 1. A local statement

Use a finite group $G$ and a conjugacy-invariant set $\Delta$
of involutions. For $a\in\Delta$ put $H_a=C_G(a)$.
Suppose given equivariantly normal subgroups
$K_a,R_a\triangleleft H_a$, where
$M_a=K_a/O_{2'}(K_a)$ is a perfect central cover of a
simple group $S_a$. Let
$$
             \alpha_a:H_a\longrightarrow\operatorname{Aut}(S_a)
$$
be the conjugation action with kernel $R_a$. On $K_a$ use
the canonical quotient to identify its image with $S_a$.
In particular $a\in R_a$ and $[K_a,R_a]$ is odd by the
central displacement homomorphism on $M_a$.

Assume every involution of $R_a$ belongs to $\Delta$.
For commuting $a,b\in\Delta$ say they match if $b\in R_a$,
and require this relation to be symmetric. For matched pairs use
$$
 C_{R_a}(b)=C_{R_b}(a),\qquad
 I_2(C_{K_a}(b))=I_2(C_{K_b}(a)),                   \tag{1}
$$
where $I_2$ denotes the set of 2-elements. For an unmatched
commuting pair require $|R_a\cap R_b|$ odd.

A large crossing consists of an unmatched commuting pair $a,b$
and a four $F$ containing $a$ in $C_{R_a}(b)$. It is
**generating** if, on $S_b$,
$$
 \big\langle D(v):v\in\alpha_b(F)^\#\big\rangle=S_b,
 \qquad
 D(v)=\langle x\in C_{S_b}(v): |x|\text{ odd}\rangle .       \tag{2}
$$
The action is faithful by odd intersection. All members of
$F^\#$ match one another and none matches $b$, by (1).

**Theorem M.** Suppose all $S_a$ have a common simple type
with a literal tag 3 witness at one of indices $2,3,4$.
If there is a large crossing then there is a generating
large crossing. The two crossings may have different
base involutions. The theorem assumes neither equality of
matched lifts nor centrality of any odd kernel.

The numerical input is the finite proof in
[Signed §§1–4](Signed.md). The point of the implication
is that generation at *every* four is unnecessary. In
particular the proof does not discard the residual orbits
in the finite calculation.

## 2. Transport inside one crossing

Suppose there is a large crossing but none generates.
Fix one $a,b,F$ and put $\alpha=\alpha_b$, $K=K_b$,
$M=M_b$, $S=S_b$. By Signed, $V=\alpha(F)$ is **inner**.
At each $c\in F^\#$ use lower-case $t=\alpha(c)\in S$
and $u$ for either other member of $V^\#$.

For any involution $c$ acting on $K$ and inducing the
inner automorphism $t$ on $S$, its action on $M$ is
conjugation by any lift of $t$ by perfectness. Thus
$\alpha(C_K(c))$ contains $D(t)$ and every $h\in S$
with $h^2=t$. For the first assertion, commutation
against a lift of $t$ defines a homomorphism on $C_S(t)$
to $Z(M)[2]$, since that lift squares centrally.
For the second take any lift of $h$, whose square is
central times the chosen lift of $t$. Lifting fixed
elements from $M$ to $K$ uses odd fibres.

Since $F\le R_c$ and $C_K(c)$ normalizes $R_c$,
the differences of an element of $F$ with its conjugates
under $C_K(c)$ all belong to $R_c\cap K$. By Signed §4
their images generate a subgroup containing $t$. Indeed
on a spread orbit the differences $u u^d$ for $d\in D(t)$
suffice, and on the narrow orbit a square root of $t$
interchanges $u,tu$. Thus
$$
                        c\in K.                              \tag{3}
$$
To check the last step, take $r\in R_c\cap K$ inducing
$t$. Then $cr\in R_c\cap R_b$ has odd order. As $c$
centralizes $r$, an odd power of $r$ equals $c$.
This works for every member of every large crossing
under the standing assumption that none generates.

Two useful details on transport follow.

* Suppose $P\le K\cap R_c$ is elementary abelian and
  contains $c$. The action $\alpha$ is injective on
  it, by odd intersection. Every nonidentity member $f$
  is in $\Delta$, matches all others, and satisfies
  $P\le R_f$ by (1). No such $f$ matches $b$.
  Conjugation by any member of $K$ preserves this
  description, with the corresponding conjugate of $c$.
* Take such a conjugate $P'$ and a subgroup $T\le P'$.
  If $\alpha(T)$ is contained in the image of
  $C_M(\bar f)$ in $S$, where $\bar f$ denotes the
  image in $M$, then one may conjugate $P'$ by
  $O_{2'}(K)$ so that $[T,f]=1$, keeping the same
  $\alpha$-images. Indeed every lift of each member
  of $\alpha(T)$ to $M$ centralizes $\bar f$.
  Hence $T$ acts on the odd fibre of $\bar f$ in
  $K$ and fixes some representative. Its 2-part
  is an involution in that fibre. This involution
  is conjugate to $f$ by the odd kernel by Sylow
  conjugacy above $\langle\bar f\rangle$.

Suppose now $y\in T^\#$ after this adjustment and
$\alpha(f),\alpha(y)$ generate a four satisfying (2)
on $S$. Then $f,y$ cannot match, since otherwise
$\langle f,y\rangle$ would give a generating crossing
at $f,b$. If $|T|\ge4$, use a four in $T$ through $y$
at $y,f$. It gives by (3)
$$
                          y\in K_f.                          \tag{4}
$$
Notice that generation is tested at $b$ whereas the
consequence of its absence is taken at $f$.

## 3. The spread orbits

In the notation of §2 take the subgroup
$$
                     E=\langle t,u^{D(t)}\rangle\le S.
$$
This is elementary of order eight or sixteen on the
orbits called spread in Signed. It is covered by a
subgroup of $R_c\cap K$ containing $F$, by (3) and the
fixed lifting above. Take the preimage of $E$ there and
a Sylow 2-subgroup $P$ through $F$. The kernel is odd,
so this is an elementary group mapping isomorphically
onto $E$. For $f\in P^\#$ write $z=\alpha(f)$.
The image of $C_M(\bar f)$ contains
$$
              J(z)=\langle E,D(z),h:h^2=z\rangle ,
$$
using that $P$ is abelian.

By Signed §4 one can choose $z\in E^\#$, a conjugate
$E'$ in $S$ and $w\in E'\cap J(z)$ such that

* $|E'\cap J(z)|\ge4$, and $\langle z,w\rangle$
  is a four satisfying (2) on $S$,
* some $e\in E$ has $|ew|$ divisible by four.

Take the conjugate $P'$ via $K$ and use §2 for the
subgroup mapping to $E'\cap J(z)$. By (4) the element
$y$ there over $w$ belongs to $K_f$. But $P\le R_f$.
The commutator of a lift in $P$ of $e$ with $y$ has odd
order, whereas its image $(ew)^2$ or its inverse has
even order. This contradiction excludes the spread orbits.

## 4. The narrow orbit at index 4

Here $V$ has order four and $C_S(t)$ is generated by
$D(t)$ and square roots of $t$. In particular
$C_M(\bar c)$ covers $C_S(t)$. By Signed §4 the following
elements $w$ generate a subgroup containing $V$.

* There is a conjugate $V'$ of $V$ in $S$ containing $w$
  and centralizing $t$.
* The pair $t,w$ generates a four satisfying (2).

With $P=F$, $f=c$, each $V'$ and $T=P'$ in §2, obtain
lifts of these $w$ inside $K\cap K_c$. Thus some
$d\in K\cap K_c$ maps to $u$. Take $h\in C_K(c)$
mapping to a square root of $t$ interchanging $u,tu$.
Let $s\in F$ map to $u$. Both $[d,h]$ and $[s,h]$
belong to $K$ and have **the same image in $M$**, since
$d,s$ differ centrally there. This image projects to
$t$. The first commutator belongs to $K_c$, the second
to $R_c$. Therefore the action of $[d,h]$ on $S_c$ has
odd order, since it has the same action as an element
of $O_{2'}(K)\cap H_c$. An odd power of $[d,h]$ lies
in $K\cap K_c\cap R_c$ and induces $t$ on $S$.
As in (3) we obtain $c\in K_c$.

This holds for all three members of $F^\#$. By (1)
each belongs to every one of the three lifts $K_c$.
In particular $s\in K_c\cap R_c$, so its image is central
in $M_c$. But at index 4 the simple quotient has trivial
outer group by Signed. Every action on $M_c$ by $H_c$
is inner by perfectness. Hence $[s,h]$ lies in the odd
kernel of $K_c$, impossible since it induces $t$ on $S$.
This proves Theorem M.

## 5. Exact applications

**Projected singleton.** With the hypotheses of
[T08 Theorem C](../T08/04-Singleton.md) at indices $2,3,4$,
its large-crossing exit gives a generating crossing.
The setup of §1 is exactly T08 §2, using the unique
component of the chosen maximum cover at each occurrence.
The noncentral involution hypothesis in the alternative
without a crossing is available on all covers by Signed §2.
No assertion that (2) alone excludes the projected
crossing is included here.

**Actual standard component.** At indices $2,3,4$ an actual
standard component as in [L4](Covers.md) has centralizer
of rank one. For $a$ in the centralizer $C_i$ of the
conjugate $L_i$, put $K_a=L_i$ and $R_a=C_{C_i}(a)$.
Use as $\Delta$ all these involutions. Each has unique
attachment by odd intersections, and $H_a\le N_G(L_i)$.
The kernel of the action on the simple quotient equals
$R_a$ by perfectness. Matching means the same attachment
for commuting involutions, so (1) and the remaining
hypotheses hold. If the rank is at least two, StrongCross
as in L4 gives a four $F\le C_i\cap N_G(L_j)$ at distinct
attachments. By parity $F$ fixes an involution $b$ in
$C_j$. Taking any $a\in F^\#$ gives a large crossing.
By Theorem M some large crossing generates, contradicting
L4's commutator argument applied to that crossing, using
[L1](Covers.md) for this particular four.

All these operations on a group table of order $n$ use
at most $2^n$ subgroup masks and bounded conjugation,
power, kernel and quotient calculations. The only extra
numerical checks are those of Signed, on fixed input
indices. Thus the local implication and the stated uses
of it have the same internal $I\Sigma_1$ scope as their
specified inputs.
