# Transport with the four-group and the odd torus

Use the semidihedral setting of [sd-local](sd-local.md). Assume
$\Gamma=1$ and that
\[
      A=C_{O_a}(E)\quad\text{is independent of }a\in E^\#,
      \qquad (|A|,k)=1,\qquad k=(q-\delta)/2 .
\]
Thus $K=O_{2'}(C_G(E))$ has a cyclic quotient $K/A$ of order $k$.
Choose a complement $T$ of $A$ in $K$ by odd solvability and Hall
conjugacy. Its image in each $H_a/O_a$ is the full odd torus of
order $k$. Write $F=ET=E\times T$.

**Transport theorem.** Let $B$ be any odd subgroup of $G$ normalized
by $F$. Let $r$ be an odd prime not dividing $k$.

1. Every $F$-invariant $r$-subgroup of $B$ lies in an $F$-invariant
   Sylow $r$-subgroup of $B$.
2. Any two $F$-invariant Sylow $r$-subgroups of $B$ are conjugate
   by $C_B(F)$.
3. For $N\triangleleft B$ invariant under $F$, the map
   $C_B(F)\to C_{B/N}(F)$ is onto.
4. The image of $C_B(a)$ in the projective group at $a$ lies in
   the torus of order $q-\delta$ or, when $\delta=1$, in one of
   the two Borel subgroups containing that torus. In particular
   $C_B(a)$ has all its $r$-subgroups inside $O_a$ unless $r=p$
   and $\delta=1$.

The possible common primes of $B$ and $T$ matter here. In an
arbitrary solvable group a cyclic group of order prime to $r$
can move every Sylow $r$-subgroup.

## 1. Fixed cosets and transporters

An invariant odd coset for the action of $E$ has a fixed point.
In particular fixed cosets lift over odd kernels for $E$ or any
one of its involutions. For 3 choose $x\in C_B(E)$ lifting the
prescribed coset. Then $x\in K$, and for $t\in T$ we have
$x^{-1}x^t\in C_N(E)\cap A$ because $K/A$ is abelian. The coset
$x(C_N(E)\cap A)$ is invariant under $T$, which acts coprimely
on $C_N(E)\cap A$. Hence it contains a $T$-fixed representative.

We recall the latter fixed-coset argument. If $xD$ is invariant
under a group of automorphisms $T$ preserving $D$, the condition
$x^{-1}x^t\in D$ makes the conjugate of the acting $T$ by $x$
a complement to $D$ in $D\rtimes T$, working in the abstract
semidirect product. Coprimality and solvability give conjugacy of
complements by $D$. Adjusting $x$ on the right by an element of
$D$ thus makes it normalize the acting $T$. Projection onto $T$
shows it centralizes $T$.

For 2 take an $E$-fixed transporter $x\in B$ by the odd coset
argument between Sylow subgroups $P,Q$ with $P^x=Q$. Now
$x^{-1}x^t\in C_B(E)\cap N_B(Q)\cap A$ for every $t\in T$.
This last subgroup is $T$-invariant. The same adjustment proves 2.

## 2. The torus on an elementary section

For each $a\in E^\#$ take $b\in E^\#\setminus\{a\}$. The image
of $\langle b,T\rangle$ in the projective group at $a$ is the
full torus of order $q-\delta$. It normalizes the odd image of
$C_B(a)$, so their product is solvable and proper. The elementary
overgroup calculation in [rep-distinct §3](rep-distinct.md)
places the product in the torus normalizer or a Borel subgroup
at one of the two split eigenlines. That calculation concerns
the projective group only and is independent of distinctness of
the three fixed groups. The odd part inside a torus normalizer
lies in the torus. This proves 4.

In either possibility there is a homomorphism
\[
             \rho_a:C_B(a)\longrightarrow C_{q-\delta}
\]
obtained by projecting to the torus, killing translations in
the Borel case. It is invariant under $b$ and its kernel on
$C_B(E)$ is $C_B(E)\cap A$. Indeed on $K$ the original projective
map has kernel $A$ since $K$ is odd, and the torus survives
the projection.

Let $D_1\le D_0$ be normal subgroups of $B$, both invariant
under $F$, and let $D=D_0/D_1$ be elementary abelian at a prime
$s\mid k$. We claim that every $E$-invariant $r$-subgroup $R$
of $B$ centralizes $C_D(E)$.

The map $\rho_a$ induces a map on $C_D(a)$ with target
$\rho_a(C_{D_0}(a))/\rho_a(C_{D_1}(a))$ by fixed-coset lifting.
It is invariant under $C_B(a)$ and under $b$. Its restriction to
$C_D(E)$ is injective. Indeed
$\rho_a(C_{D_1}(a))=\rho_a(C_{D_1}(E))$ by lifting through the
odd kernel for $b$. Thus a class in $C_D(E)$ killed by the map
can first be lifted to $C_{D_0}(E)$ and then corrected by
$C_{D_1}(E)$ into $A$. Its image in $D$ is trivial by
$(|A|,s)=1$.

Take $v\in C_D(E)$ and average it over $C_R(a)$ in characteristic
$s$. This is possible since $r\ne s$. The average remains fixed
by $a$ and by $b$, as $b$ normalizes $C_R(a)$. Its image under
the induced map is unchanged by invariance under $C_B(a)$.
Injectivity on $C_D(E)$ shows that the average is $v$ itself.
Thus $C_R(a)$ centralizes $C_D(E)$ for all three $a$. These
subgroups generate $R$ by the four sign spaces and fixed-coset
lifting. This proves the claim.

## 3. Existence through a prescribed subgroup

We include the details for passage to sections. The assertion
proved in §2 holds for every $F$-invariant elementary abelian
normal section of every $F$-invariant subgroup $B_0\le B$ at
primes $s\mid k$, with $R$ any $E$-invariant $r$-subgroup of
$B_0$. It therefore also holds in $F$-invariant quotients of
such subgroups. For this last statement lift an $E$-invariant
$r$-subgroup of a quotient to an $E$-invariant Sylow $r$-subgroup
of its odd preimage. This maps onto the given subgroup and acts
on the section as prescribed.

Induct for assertion 1 on the order of the odd group, using
just this inherited assertion and solvability. Let $X$ be the
prescribed $F$-invariant $r$-subgroup. If $B\ne1$, choose a
minimal nontrivial $F$-invariant normal subgroup $D$ of $B$.
It is elementary abelian at some prime $s$ by solvability.
By induction choose an invariant Sylow $r$-subgroup of $B/D$
through $XD/D$, and let $L$ be its preimage. If $s=r$, take
$L$. Otherwise $L$ has an $E$-invariant Sylow $r$-subgroup
$R$ containing $X$ by the odd-group argument at the end of
[sd-local §3](sd-local.md).

All Sylow $r$-subgroups of $L=DR$ are conjugate under $D$.
The ones containing $X$ are precisely the $R^d$ with
$d\in C_D(X)$. In fact $X^{d^{-1}}\le R$ forces equality of
each element and its conjugate by projection to $L/D$.
The transporter labels are therefore a torsor for the additive
group $C_D(X)/C_D(R)$, since $N_D(R)=C_D(R)$. If $s\nmid k$,
$F$ has coprime order on this affine space. Its action is affine
because $D$ acts by translations and $F$ normalizes that action.
Averaging the orbit of $R$ gives an invariant Sylow subgroup
containing $X$.

If $s\mid k$, every $E$-invariant choice has a label in
$C_D(X)^E$ by fixed-coset lifting. Section 2 gives
$C_D(E)\le C_D(R)$, so the $E$-invariant choice is unique.
It is preserved by $T$ as well. This completes the induction.

The fixed coset and affine calculations require only the finite
Hall, orbit and elementary abelian operations of Volume I.
The only additional assumption beyond the common cyclic quotient
is the stated coprimality of $A$ with $k$.
