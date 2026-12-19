# A common fixed group and the primes outside the odd torus

## 1. Statement and order of the proof

Use the semidihedral setting and proper-section induction inputs of
[sd-local §1](sd-local.md), with $\Gamma=1$. Thus $G$ is simple,
$E=\{1,i,j,l\}$ is a four-group, and for $a\in E^\#$ we have
\[
 H_a=C_G(a),\qquad O_a=O_{2'}(H_a),\qquad
 \pi_a:H_a\longrightarrow H_a/O_a=Y_a,\qquad
 Y_a/\langle\pi_a(a)\rangle=\operatorname{PGL}_2(q).
\]
Here $q=p^f\ge7$ is odd, $h=\delta q\equiv-1\bmod 4$,
$k=(q-\delta)/2$, $m=(q+\delta)_2\ge4$ and $L_a=\operatorname{SL}_2(q)$
has index two in $Y_a$. A subgroup covers at $a$ if it contains $a$
and the image of its centralizer of $a$ contains $L_a$. For subgroups
of $H_a$ we also use the condition $\pi_a(D)\ge L_a$ directly.

Assume
\[
 K=O_{2'}(C_G(E)),\qquad C_G(E)=E\times K,\qquad
 A=C_{O_a}(E)\ \text{independent of }a,\qquad (|A|,k)=1.           \tag{1}
\]
The last coprimality is an input from the primes dividing $k$.
To derive it from coverage at those primes, take $1\ne x\in A$ of
prime order $s\mid k$. A Sylow $s$-subgroup of each of $O_i,O_j$
through $x$ has centralizer covering at the corresponding involution
by that earlier result. This would give two covers in $N_G(\langle
x\rangle)$, contrary to [sd-cover](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md).
This deduction uses no coverage outside $k$.

**Theorem.** Suppose $r\mid |O_i|$ is a prime and either

* $r\mid q+\delta$, or
* $r=p$ and $\delta=-1$.

Then for any Sylow $r$-subgroup $P$ of $O_i$ we have
\[
                          \pi_i(C_{H_i}(P))\ \ge\ L_i .           \tag{2}
\]

We use the transport theorem of [sd-transport](sd-transport.md)
under (1), the quadratic and intersection arguments of [sd-local](sd-local.md)
with the modifications proved below, and the degree and index
identities of [sd-columns](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md). In particular
we assume neither the normal component conclusion (C) nor a bound on
the $r$-part of the global index. Section 5 obtains the required
index condition under the negation of (2). The defining-prime
numerical argument in §6 works for either sign whenever that index
condition is available and $q+1$ has an odd primitive divisor as
specified there.

Choose a complement $T$ of $A$ in $K$. It is cyclic of order $k$.
Write $F=ET$, $D_0=C_K(F)$. By transport, for every $F$-invariant
$r$-subgroup $W$ of $G$ we have
\[
                         C_W(a)\le O_a\qquad(a\in E^\#).          \tag{3}
\]
This is where the split defining prime is excluded. For every odd
$F$-invariant group, invariant Sylow $r$-subgroups exist through
every invariant $r$-subgroup and are conjugate by elements centralizing
$F$. Such conjugators belong to $D_0$, since they have odd order and
centralize $E$.

Choose an $F$-invariant Sylow $r$-subgroup $P$ of $O_i$, and put
$A_r=C_P(E)$. It is Sylow in $K$. Indeed the $r$-part of $K$ lies
entirely in $A$ in the sense that every $r$-subgroup is contained
in $A$. An $F$-invariant Sylow $r$-subgroup of $A$ extends to one
of $O_i$ by transport, and these latter Sylow subgroups are conjugate
by $D_0$.

## 2. A proper subgroup with a moving image

Here and below a bar means reduction modulo the odd core of the
group under consideration. Suppose $F\le J<G$, $B=O_{2'}(J)$ and
$W\le J$ is an $F$-invariant $r$-subgroup with
$[\bar W,\bar E]\ne1$. Then either
\[
 \operatorname{PSL}_2(t)\le\bar J\le\operatorname{P}\Gamma
 \operatorname L_2(t),\qquad t\ge5\text{ odd},\quad r\nmid t,    \tag{4}
\]
or
\[
                         \bar J=A_7,\qquad r=3.                 \tag{5}
\]
In (4), $W$ belongs to an $F$-invariant Sylow $r$-subgroup of $J$.
In (5) we will take an $F$-invariant $r$-subgroup maximal in $J$
through $W$. We require no invariant Sylow assertion in (5).

Here are the details of the changes to [sd-local §3](sd-local.md).
By (3) and odd-kernel lifting,
\[
                 C_{\bar W}(\bar a)\le O_{2'}(C_{\bar J}(\bar a))
                         \qquad(a\in E^\#).                    \tag{6}
\]
A central involution in $\bar J$ would belong to $\bar E$ by rank
two and contradict (6). A nontrivial $2$-core would therefore give
a normal four-group with centralizer equal to itself, by the
centralizer of a four-group in a semidihedral group and transfer.
More explicitly, take the central elements killed by two of the
$2$-core. They give a characteristic subgroup of rank one or two,
with rank one excluded. The odd direct factor of its centralizer is
characteristic there and normal in $\bar J$, hence trivial. An odd
subgroup of the centralizer of any involution of $\bar J$ now
vanishes. Indeed, for an involution in the normal four-group its
centralizer induces a point stabilizer of order at most two on the
four-group. For one outside, its induced action is a transposition
and its centralizer induces a subgroup of the order-two centralizer
of that transposition. This excludes the $2$-core case by (6) even
at $r=3$.

With both cores trivial, the minimal normal subgroup argument of
[sd-local §3](sd-local.md) gives a unique nonabelian simple socle
with trivial centralizer. The smaller semidihedral case is excluded
there using (6) and centrality of odd cores in the smaller recognized
models. Dihedral recognition leaves (4) or $A_7$. In $A_7$ the
involution centralizers have order $24$, so (6) allows only $r=3$.
In the projective case the involutions are projective linear as
in that proof. The commutator group $[\bar W,\bar E]$ belongs to
the linear socle since the outer quotient is abelian. Some
$[C_{\bar W}(\bar a),\bar E]$ is nontrivial, and this lies in the
dihedral projective centralizer of $\bar a$, giving $r\nmid t$.

For (4), $[\bar W,\bar E]$ is nontrivial cyclic and normalized by
$\bar W\bar F$. Its eigenline pair has stabilizer $J_*$ in $\bar J$
containing $\bar W\bar F$ and having the full $r$-part of $\bar J$,
by transitivity of the linear socle on pairs of the same type.
Let $J_0$ be its projective linear part and $Z$ the odd part of the
pointwise stabilizer of the pair in $J_0$. The quotient $J_0/Z$
is cyclic or dihedral of $2$-power order and the cyclic subgroup
coming from the pointwise stabilizer is preserved by $J_*$. For
order four dihedral this specifies a subgroup of order two, so
the automorphisms preserving it still have $2$-power order.
In larger dihedral groups this follows from a generator and one
reflection. Thus every $r$-element of $J_*/Z$ centralizes $J_0/Z$,
including at $r=3$. Because $J_*/J_0$ is cyclic, two such elements
commute. In fact take the one with larger image order, and multiply
the other by a suitable power of it into $J_0/Z$. Consequently
$J_*/Z$ has a normal Sylow $r$-subgroup. Its inverse image in $J$
is odd, contains $W$, has full $r$-part and is $F$-invariant.
Transport gives the required Sylow subgroup.

## 3. Two adjustments to the quadratic argument

Write
\[
 d(S)=\bigcap\{X\le S:X\text{ abelian of largest order in }S\}
\]
for a nontrivial $r$-group $S$. It is characteristic and contains
$Z(S)$. We record two variants of [sd-local Lemmas 2.1–2.2](sd-local.md).
In each let $Q\triangleleft J$ be Sylow at $r$ in $B=O_{2'}(J)$.

1. If $\bar J=A_7$, $r=3$, $C_J(Q)\le B$ and $Q\le S\le J$ is
   any $3$-subgroup, then $d(S)\triangleleft J$.
2. If $\bar J=Y_i$, $i\in J$ maps to its central involution,
   $[i,Q]=1$ and $C_J(Q)$ has image at most the center in $\bar J$,
   then $d(S)\triangleleft J$ for every Sylow $r$-subgroup $S$ of
   $J$. Here $r$ may be the defining prime.

For any $X\triangleleft J$ inside $Q$ put
$K_X/C_J(X)=O_r(J/C_J(X))$. We claim that an $r$-element acting
quadratically on $X/\Phi(X)$ lies in $K_X$. In case 1 use $J/B$.
In case 2 use $J/(B\langle i\rangle)=\operatorname{PGL}_2(q)$.
The normal subgroup $B\langle i\rangle$ has odd image in the
action, since $i$ centralizes $Q$. In either case the image on
$X/\Phi(X)$ is therefore solvable or maps onto the indicated
quotient with odd kernel. Indeed a nontrivial normal subgroup of
either indicated quotient contains its simple socle. In the second
case, a nonsolvable image still has the indicated projective quotient
since the image of the action kernel modulo $B\langle i\rangle$
must then be trivial.

For clarity, apply the two-generator proof of [sd-local Lemma 2.1](sd-local.md)
in the action image. The subgroup generated by odd $r$-elements
has Sylow $2$-subgroups isomorphic to subgroups of dihedral groups,
because the odd kernel contributes none and in the projective case
the generators lie over $\operatorname{PSL}_2(q)$. This applies
also in a solvable action image by taking the image of the group
generated by $r$-elements upstairs modulo the odd image of the
specified kernel. The proof shows that two conjugate quadratic
elements generate an $r$-group. This pair property descends to a
quotient. In $A_7$ every Sylow $3$-subgroup is abelian, as it is
generated by two disjoint $3$-cycles. In the special projective
group odd Sylow subgroups are cyclic away from $p$, and elementary
abelian at $p$. In either quotient a nontrivial element with the
pair property would have commuting conjugates generating a
nontrivial normal abelian subgroup. It follows that any such element
of the action image is in its solvable normal kernel, or in a
solvable image from the start. The solvable argument of that lemma
puts it in the $r$-core. The kernel of the action of
$\operatorname{Aut}(X)$ on $X/\Phi(X)$ is an $r$-group, giving
the claim. In particular any abelian $r$-subgroup normalized by
$X$ belongs to $K_X$.

In both cases $K_Q\cap S=Q$. Indeed $Q\le K_Q$, and modulo $B$
or $B\langle i\rangle$ the image of $K_Q$ is a normal $r$-group,
hence trivial. Now follow the replacement argument with $I$ the
largest subgroup of $d(S)$ normal in $J$. If it is smaller, take
$I<X\le d(S)$ with $[X,S]\le I$. Then $X\le Q$ by the quadratic
claim and its normal closure $U$ in $J$ satisfies
\[
                U\le Q,\qquad [U,Q]\le I,\qquad
                U'\le I\cap Z(U),\qquad U\nleq d(S).
\]
Here each conjugate of $X$ centralizes $I$. By the class-two
replacement lemma of Volume I choose an abelian subgroup $D$ of
largest order in $S$ normalized by $U$ but missing part of $U$.
Then $D\le K_U$ and, writing $S_0=S\cap K_U$, we have
\[
                       X\le d(S)\le d(S_0)\le D.                \tag{7}
\]

If $S$ is Sylow in $J$, then $S_0$ is Sylow in $K_U$ and
$J=C_J(U)N_J(S_0)$ by the Frattini argument, since
$K_U/C_J(U)$ is an $r$-group. This works also when $K_U\le B$
since $Q\le S$ is Sylow in $B$. In the remaining case
$\bar J=A_7$ and $K_U$ maps onto $A_7$. Here
\[
                    K_U=(K_U\cap B)C_J(U)
\]
because $K_U/C_J(U)$ is an $r$-group and $A_7$ is perfect.
As $Q\le K_U$ by $U\triangleleft J$, $Q$ is Sylow in $K_U\cap B$
and so $K_U=Q C_J(U)$. Also $J=BK_U=B C_J(U)$.
For $b\in B$, both $S_0,S_0^b$ are in $(B\cap K_U)S_0$ since
$K_U$ is normal and their images coincide modulo $B$. Both are
Sylow there since $Q\le S_0$ is Sylow in $B\cap K_U$. Adjust $b$
into $N_J(S_0)$ by a conjugator in
$B\cap K_U=(B\cap C_J(U))Q$. The $Q$-factor already normalizes
$S_0$, so we have $J=C_J(U)N_J(S_0)$ in this case as well.
In every case (7) now puts all conjugates of $X$ in $D$,
a contradiction.

## 4. Maximal invariant groups

Call an $F$-invariant $r$-subgroup maximal if it is maximal under
inclusion among such subgroups of $G$. We prove that $P$ is maximal.

First maximize $|V|$ among $F$-invariant $r$-subgroups containing
$P$ whose normalizer covers at $i$. The Frattini argument in $H_i$
supplies $P$ as an initial choice. Put $N=N_G(V)$ and $B=O_{2'}(N)$.
By [sd-local (2)](sd-local.md), using two-cover exclusion and the
isolated involution theorem, we have
\[
       N=B C_N(i),\qquad C_B(i)=O_i\cap C_N(i),\qquad N/B\simeq Y_i.
                                                                    \tag{8}
\]
These facts hold for every such normalizer. In particular $V$ is
Sylow in $B$. Indeed choose an $F$-invariant Sylow $r$-subgroup of
$B$ through $V$ by transport. Its normalizer still covers at $i$
since $i$-invariant Sylow subgroups of $B$ are conjugate by $C_B(i)$.
This proves the assertion by maximality of the order. Moreover $V$
is maximal among all $F$-invariant $r$-subgroups. In a larger one
its normalizer would be an $F$-invariant $r$-subgroup $W>V$ in $N$.
Since $i$ is central modulo $B$, fixed cosets lift to give
$W=(B\cap W)C_W(i)$. By (3) and (8) this implies $W\le B$, impossible.

We need the following intersection assertion. If a maximal subgroup
in this sense meets a $D_0$-conjugate of $V$ in a subgroup containing
a Sylow $r$-subgroup of $K$ and of order greater than $|A_r|$, then
it is itself a $D_0$-conjugate of $V$.

Suppose otherwise and maximize the order of the offending intersection
$U=V_1\cap V_2$ with $V_1$ in the specified orbit and $V_2$ outside.
All appeals to this maximum below preserve the requirement of
containing a full Sylow $r$-subgroup of $K$. Set
\[
 M=N_G(U),\qquad R=O_{2'}(M),\qquad W_b=N_{V_b}(U)>U
                      \quad(b=1,2).
\]
We have $F\le M$, $U\le R$. If $U$ is not Sylow in $R$, extend
$W_b$ to an $F$-invariant Sylow $r$-subgroup of $RW_b$ by transport,
then to a maximal invariant $r$-subgroup $X_b$ of $G$. Meeting
$V_b$ along $W_b$ forces $X_1$ into the orbit and $X_2$ outside it.
But the Sylow subgroups chosen in $RW_b$ meet $R$ in invariant
Sylow subgroups of order greater than $|U|$, conjugate by $D_0$.
This gives a larger offending intersection. Thus $U$ is Sylow
in $R$ and $W_b\cap R=U$. In particular $[W_1,E]$ has nontrivial
image in $M/R$ since $C_{W_1}(E)\le U$ and fixed cosets lift.
Section 2 gives (4) or (5) for $M/R$, with trivial center.

The action of $E$ on $U$ is faithful. Otherwise $C_G(U)$ contains
some $a\in E^\#$ but no four-group since $|U|>|K|_r$ and all
four-groups are conjugate. All its involutions are conjugate and
isolated by the unique involution in each Sylow $2$-subgroup.
They lie in a single coset of its odd core by the isolated
involution theorem. Since $C_G(U)\triangleleft M$, this would make
$aR$ central in $M/R$.

Now choose $M\le J<G$ of largest order subject to
\[
               Q=U\cap B\triangleleft J,\qquad B=O_{2'}(J).
                                                                    \tag{9}
\]
Initially $J=M$ works. For every such overgroup, even before
requiring normality in (9), we have the following facts.

* Since $M\cap B\le R$, $W_1\cap B=Q$ and $[W_1,E]$ has nontrivial
  image in $J/B$. Section 2 applies.
* $Q$ is Sylow in $B$. Otherwise a Sylow $r$-subgroup of $BU$
  through $U$ would strictly contain $U$, with its normalizer of
  $U$ larger than $U$ inside $M\cap BU\le R$.
* $[U,E]\le Q$. In (4), the image of $U$ intersects the linear
  socle trivially since a nontrivial such intersection would be
  cyclic, with its line pair stabilized by the image of $M$.
  This would put a group mapping onto $M/R$ inside a solvable
  stabilizer. The outer quotient is abelian, giving the assertion.
  In (5), a nontrivial image of $U$ would be a $3$-subgroup
  normalized by the image of $M$. Its orbits on seven letters
  have sizes $3$ or $1$, with one or two orbits of size three.
  The stabilizer of that orbit partition is solvable, again
  impossible.

Since $U=C_U(E)[U,E]$, $E$ acts faithfully on $Q$. Thus $C_G(Q)$
is odd. Otherwise $E$ would fix an involution there by the odd
number of involutions. All involutions of $C_G(E)$ belong to $E$,
contradicting faithfulness. Under (9) this gives $C_J(Q)\le B$.

Choose an $F$-invariant $r$-subgroup $S$ through $W_1$ which is Sylow
in $J$ in case (4) and maximal among invariant ones in $J$ in
case (5). In both cases $Q\le S$ and $J\le J_1=N_G(d(S))$ by
[sd-local Lemma 2.2](sd-local.md) or §3 above. Extend $S$ to a
maximal invariant $r$-subgroup $V_3$ of $G$. Since $W_1$ is shared
with $V_1$, $V_3$ lies in the specified orbit. If $V_3=S$, then
$N_G(V_3)\le J_1$ gives coverage at $i$. The group $J_1$ has
nontrivial odd core and (8) makes $i$ central modulo that core.
This would make $iR$ central in $M/R$. Thus $S<V_3$ and
$W=N_{V_3}(S)>S$ lies in $J_1$.

Put $B_1=O_{2'}(J_1)$ and $Q_1=U\cap B_1$. Then
$Q_1=Q\cap B_1\triangleleft J$. Also $Q_1$ is Sylow in $B_1$ by
the second fact above, so $W\cap B_1=Q_1$. Consequently
$J_2=N_{J_1}(Q_1)$ contains both $J$ and $W$. It strictly contains
$J$ since $S$ was maximal among invariant $r$-subgroups of $J$.
The Frattini argument gives $J_1=B_1J_2$, whence
$O_{2'}(J_2)=B_1\cap J_2$. This gives (9) for $J_2$, contradicting
the maximum. This proves the intersection assertion.

Finally, for $a=j,l$ we have $C_V(a)\le O_a$ by (3) and this
subgroup contains $A_r$. Extend it to an $F$-invariant Sylow
$r$-subgroup of $O_a$ and repeat the initial maximization at $a$.
The resulting maximal invariant group cannot be in the orbit of
$V$, since its normalizer would cover at $i$ and $a$ and have
nontrivial odd core. Thus $C_V(a)=A_r$ by the intersection assertion.
Together with $C_V(i)=P$ by (3), the three fixed groups generate
$V=P$. This is the required maximality.

## 5. The global index under failure of coverage

Suppose (2) fails. Apply (8) with $N=N_G(P)$ and $B=O_{2'}(N)$.
Then $P\triangleleft N$ is Sylow in $B$. Under the isomorphism
$N/B\simeq Y_i$ the normal subgroup $C_N(P)$ has image at most
the center. Indeed its preimage contains $i$, and a noncentral
image must cover the special projective group, hence contain $L_i$
as well. Every element of that image has a lift in $C_N(P)$
centralizing $i$: adjust within the odd kernel $B\cap C_N(P)$
by conjugacy of involution lifts. This would give (2).

Take any Sylow $r$-subgroup $S$ of $N$. By §3, case 2,
$N\le J=N_G(d(S))$, so $J$ has nontrivial odd core $D$ and covers
at $i$. Again (8) applies. Since $P\le C_J(i)\cap O_i$, we have
$P\le D$. Transport extends it to an $F$-invariant Sylow
$r$-subgroup of $D$, which can only be $P$ by §4. Hence
\[
                |J|_r=|P|\,|Y_i|_r=|N|_r=|S|.
\]
But $N_G(S)\le J$ by characteristicity of $d(S)$. Normalizer growth
in a larger $r$-subgroup would contradict this order, so $S$ is
Sylow in $G$. Since $|H_i|_r=|P|\,|Y_i|_r$, this proves
\[
                           [G:H_i]_r=1 .                        \tag{10}
\]
At a shared prime it is $S$, not necessarily $P$, whose order
must be compared with the global Sylow order.

## 6. Two rank bounds

Under the same failure assumption let $V=P/\Phi(P)$ and put
$d=\operatorname{rank}_V(j-1)$,
$b=|P:A_r|$. Then $r^d\le b$, since $A_r$ maps into the fixed space.
The group $J=N_{H_i}(P)$ maps onto $Y_i$, and the action image of
$J$ on $V$ maps onto $\operatorname{PGL}_2(q)$ with odd kernel.
Indeed the action kernel $D$ contains $i,P$. A noncentral image
of $D$ in $Y_i$ would cover $L_i$. But $D/C_D(P)$ is an $r$-group
by the Frattini quotient, so $C_D(P)$ would still cover $L_i$ by
perfectness. This contradicts failure of (2). The odd kernel of
the projective map follows since its preimage in $J$ is
$\langle i\rangle(J\cap O_i)$.

If $r\ne p$, apply [sd-local §§5–6](sd-local.md) to this action
image. The argument with four outer involutions and the affine
multiplier uses only the indicated quotient with odd kernel and
$r\ne p$. It gives
\[
                   d\ge\frac{q-1}{4(1+1/p)}
                      \ge\frac{3(q-1)}{16}.                     \tag{11}
\]

For $r=p$ and $\delta=-1$ we prove
\[
                                  d\ge f.                       \tag{12}
\]
Choose an odd prime $s$ dividing $q+1$ with
$\operatorname{ord}_s(p)=2f$. For $f=1$, $q\equiv1\bmod4$
implies $q+1\equiv2\bmod4$, so its odd part exceeds one and every
odd prime divisor works. For $n=2f\ge4$ here is the elementary
primitive-divisor argument. By the rational trace proof of
[ws-field §3](ws-field.md),
\[
                          \Phi_n(p)\ge(p-1)^{\varphi(n)}.
\]
Indeed multiply $(p-\zeta^u)(p-\zeta^{-u})=
(p-1)^2+p(1-\zeta^u)(1-\zeta^{-u})$ over primitive exponents.
The product is the positive rational square $\Phi_n(p)^2$.
In the expansion all terms have nonnegative rational trace by
Volume I, Chapter 3, so the stated bound follows by the constant
term and positivity of $\Phi_n(p)$, or one can use absolute values.

For odd $s\mid\Phi_n(p)$, write $a=\operatorname{ord}_s(p)$.
If $a<n$, binomial lifting
$v_s(p^{au}-1)=v_s(p^a-1)+v_s(u)$ and comparison of cyclotomic
factors show that $n=a s^v$ for some $v\ge1$, with valuation
exactly one. In detail factors with index not divisible by $a$
contribute nothing. On the divisors of $u$ the contributions of
indices $a s^j$ for $j\ge1$ dividing $a u$ account for $v_s(u)$,
as follows inductively by subtracting proper divisors. Thus $s$
is the largest prime factor of $n$ since $a\mid s-1$. For the
prime two use
\[
 v_2(p^u-1)=
 \begin{cases}
 v_2(p-1),&u\ \text{odd},\\
 v_2(p^2-1)+v_2(u)-1,&u\ \text{even}.
 \end{cases}
\]
The first step is odd geometric summation and all squarings after
the first add one. Hence at $n\ge4$ the factor $2$ occurs only
when $n$ is a power of two and then exactly once. If no odd prime
of order $n$ occurred, $\Phi_n(p)$ would have absolute value at
most the largest prime factor $P_0$ of $n$. When $P_0\ge3$,
$2^{\varphi(n)}\ge2^{P_0-1}>P_0$. When $P_0=2$, we have
$\varphi(n)\ge2$. Both contradict the bound. A prime of order
$2f$ divides $p^f+1$ and is odd. The same proof works at
$f\ge2$ for the other sign.

In $\operatorname{PGL}_2(q)$ take a generator $t$ of a nonsplit
torus of order $q+1$. Its pair stabilizer contains a reflection $x$
outside the special projective group. Indeed on the quadratic
extension model the field conjugation inverts the torus, and its
product with a torus generator changes the determinant square
class by norm surjectivity. Both $x$ and $xt^2$ are outer
involutions and their product has order $(q+1)/2$, divisible by
$s$. Lift them to involutions of the action image. Both are
conjugate to the image of $j$ by the single outer class and
odd-kernel conjugacy. Their product $u$ has
$\operatorname{rank}(u-1)\le2d$. Its order is divisible by $s$,
so an eigenvalue of $u$ has order divisible by $s$, since the
unipotent part has $p$-power order. Its Frobenius orbit has at
least $2f$ members by the order of $p$ modulo $s$. Thus
$\operatorname{rank}(u-1)\ge2f$, proving (12).

## 7. The degree comparison

Let $e=|O_i:A|$, so $e_r=b$. The signed degrees of
[sd-columns §§2–4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md) satisfy
\[
 \begin{aligned}
 X'&=\frac{h^2(X-1)}{h^2-X},&
 X'-h&=\frac{h(h+1)(X-h)}{h^2-X},\\
 [G:H_i]&=e^2h(h-1)(h+1)^2\frac{X(X-1)}{(X-h)^2}.
 \end{aligned}                                                   \tag{13}
\]
Here $X'$ denotes $X+Y_1-1$ of that note. The differences
$X-h,X'-h$ are both nonzero and divisible by $2m$ by the
congruences there. Also $\min(|X|,|X'|)<2q^2$ by the first formula
when $|X|\ge2q^2$.

First let $r\mid q+\delta$. In (13), $h\equiv-1\bmod r$ and
$r$ is odd. By (10), $r\mid X-h$, so both $X$ and $X-1$ are units
at $r$. The valuation in (13) now gives
\[
             v_r(X-h)=v_r(b)+v_r(h+1).
\]
Since $h^2-X\equiv2\bmod r$, the same lower bound holds for
$v_r(X'-h)$. Combining with $2m\ge8$ and $r^d\le b$ gives
\[
                    r^{d+1}\le b|h+1|_r<\frac{2q^2+q}{8},       \tag{14}
\]
where $|h+1|_r$ denotes the $r$-part of the absolute value.
At $q=7,9$ the number $q+\delta$ is eight. For $q=11,13$
the sharper inequality of (11) gives $d\ge3$, contradicting
(14) even with $r=3$. For $q\ge17$ we have
$3^{1+3(q-1)/16}>(2q^2+q)/8$, starting at $81>595/8$ and
using $3^{3/16}>(18/17)^2$ for a unit increment. This also
contradicts (14).

Finally let $r=p$. Write $x=v_p(X)$, $a=v_p(X-h)$ and
$c=v_p(b)$. By (10) and (13) we have $a>0$, hence $x>0$ and
\[
                            2a=2c+f+x .
\]
If $x<f$ then $a=x$, impossible. If $x>f$ then $a=f$, also
impossible. Thus $x=f$ and $a=c+f$. The denominator $h^2-X$
has valuation $f$, giving $v_p(X'-h)=a$ as well. Both differences
are divisible by $2m q b$. Consequently
\[
                          b<\frac{2q+1}{8}<q .
\]
This contradicts $b\ge p^d\ge p^f$ by (12). This proves (2).

## 8. Scope and checks

The reduction needs exactly (1) in addition to the named local
and proper-section inputs. It uses the smaller-section hypothesis
in the two-cover exclusion and in excluding a semidihedral socle in
§2. No index conclusion was used to construct an invariant Sylow
subgroup or to obtain the action image. The order comparison in
§5 precedes all degree estimates. The case of order three in the
normalizer of a line pair requires preservation of the cyclic
rotation subgroup even when the $2$-quotient has order four. In
the alternating case only a maximal invariant subgroup was used,
because an invariant Sylow $3$-subgroup need not exist. The prime
two in the cyclotomic calculation was treated separately. The
remaining defining-prime case $\delta=1$ has a genuine extra
possibility in (3), where a nonzero translation subgroup is
normalized by $ET$.

All subgroup choices above range over masks of the given group.
The overgroup maxima use the two explicitly stated order
conditions. The degree and rank tests need only the finite
arithmetic of Volume I. For the eigenvalue argument an irreducible
factor of the characteristic polynomial of $u$ suffices, of degree
at most $\dim V$. The cyclotomic factorization at $n=2f$ involves
divisors of $p^{2f}-1=q^2-1$, normalized trace in the field of
$n$-th roots, and at most $2^n$ terms in the expansion. The growth
comparison in (14) uses only sixteenth powers and positive integer
cross multiplication.
