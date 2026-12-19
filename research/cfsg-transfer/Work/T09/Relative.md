# Relative rank and reciprocal projective grids

These strengthen some estimates independently of the exclusion in
[Fusion](Fusion.md). They give a local consequence in the larger-kernel
setting of [T08 Theorem C](../T08/04-Singleton.md) considered by T12.

## V1. Relative parity and a dual generating set

Let $P$ be a finite two-group, $R\triangleleft P$, and choose $E\le R$
maximal by inclusion among elementary abelian subgroups **normal in $P$**.
For $B\le R$ elementary, put $k=\dim E$, $D=C_B(E)$, $W=C_E(B)$,
$w=\dim W$. Then
$$
 \dim B\ \le\ w+\dim(B\cap E)+w(k-w)
     \ \le\ \left\lfloor (k+2)^2/4\right\rfloor .                 \tag{1}
$$

In [P1](Parity.md) use $xE$ with $x\in C_R(E),x^2=1$ and count
first under $P$. The fixed cosets consist of $E$ alone, by maximality
among $P$-invariant subgroups of $R$. Right multiplication in each
fiber stays inside $R$, so exactly the same proof gives
$\dim D\le w+\dim(B\cap E)$.

For the action bound use the dual space $E^*$ and put
$U=\sum_{b\in B}(b-1)E^*$. Its annihilator in $E$ is $W$, so
$\dim U=k-w$. Lift a basis of $E^*/U$ to $w$ vectors. Their $B$-orbits
span $E^*$. Otherwise the quotient by the span is nonzero, hence has
a nonzero fixed functional by parity on the nonzero vectors of its
dual. Pulled back, that functional vanishes on $U$ and on every
chosen lift, impossible. A member of $B/D$ is determined by the
images of the $w$ vectors, since it commutes with all of $B$ and the
orbits span. Each image is in a prescribed coset of $U$. This gives
$|B/D|\le2^{w(k-w)}$. Finally $\dim(B\cap E)\le w$ and
$w(k+2-w)\le (k+2)^2/4$ by completing the square.

For $k\le2,3,4,5,6$ the resulting bounds are respectively
$4,6,9,12,16$. Only the case $k\le4$ is needed for F4.

## V2. Stronger bounds at a field partner

Retain the coordinates of [R3](Rank.md), allowing the odd core and all
outer images. Write $X=X_c$ and $S$ for the Sylow subgroup of $C_X(t)$
there. Every normal elementary subgroup of $S$ lies in
$\langle t,c,z\rangle$. The smaller projective group centralizes the
chosen field involution and the inner rotation has order at least eight.

1. For a component $K$ normalized by $S$ with $c\notin K$,
   $$m_2(K)\le4.$$
   Indeed choose $R$ Sylow in $K$ invariant under $S$ by parity, and
   put $P=RS$. Then $C_R(t)\le S$. For any $E\triangleleft P$
   elementary in $R$, $C_E(t)\le\langle t,c,z\rangle\cap R$ has rank
   at most two. In rank two it contains $t$ or $tc$, since $c\notin R$.
   Either implies $E=C_E(t)$ by centrality of $c$. Otherwise the
   square-zero operator $t-1$ gives rank at most two for $E$ as well.
   Apply (1). This improves the independent abelian estimate R2.
2. If $t$ and $tc$ are not conjugate in $X$, then
   $$m_2(X)\le6.$$
   Choose $P$ Sylow in $X$ through $S$ and $E\triangleleft P$
   maximal normal elementary. It contains the central involution $c$.
   As in P2, rank four would force $t\notin E$ and
   $[E,t]=C_E(t)$ of rank two. But then $c=[e,t]$ gives
   $t^e=tc$, impossible. Thus $k\le3$ and (1) applies. This is
   available for rows I, II and cyclic III by F2 and odd lifting.

The possible translation $t\mapsto tc$ obstructs the second argument
in the transitive branch. The four signed presentation exclusions in
F4 use the bound nine, which avoids this distinction.

## V3. Two reciprocal inner involutions

For clarity, start afresh with a finite group $G$ and commuting
distinct involutions $b,f$. For an involution $u$ let $H_u=C_G(u)$,
$O_u=O_{2'}(H_u)$ and $X_u=H_u/O_u$. Suppose $X_b,X_f$ have normal
simple groups $M_b,M_f$ of types $\operatorname{PSL}_2(q_b)$,
$\operatorname{PSL}_2(q_f)$ with odd parameters. Let
$\pi_i:H_i\to\operatorname{Aut}(M_i)$ be the conjugation maps and
$R_i=\ker\pi_i$ for $i=b,f$. Assume

* $R_b\cap R_f$ is odd,
* $fO_b\in M_b$ and $bO_f\in M_f$,
* $n_i=(q_i-\eta_i)_2/2\ge8$ where $\eta_i\in\{1,-1\}$
  satisfies $q_i\equiv\eta_i\bmod4$.

In particular this is the reciprocal inner situation at a crossing
of T08 §2. We do not assume that the two coordinates give a full
direct product. Set $v=bf$, $H=H_b\cap H_f=H_v\cap H_b$.
Choose $S\in\operatorname{Syl}_2(H)$. Its image in $X_v$ identifies
it with a Sylow group of $C_{X_v}(b)$ by odd lifting. Its image
in $X_b$ is Sylow in $C_{X_b}(f)$ by the same argument and likewise
at $f$. The two maps $\pi_b,\pi_f$ are jointly injective on $S$
by the first hypothesis. On each side the projection of $S$ contains
a Sylow subgroup of the inner involution centralizer, by normality of
$M_i$. In particular the two half-turns of these inner dihedral
groups are the projections of $f,b$ respectively. On the other
coordinate each projects to the identity.

For each elementary normal subgroup $A$ of $S$ take its image under
the pair of field projections. Since each field image is cyclic this
is a binary space of dimension at most two. Let $d$ be the maximum
of these dimensions over such $A$. Then
$$
 \boxed{\quad
      m_2(X_v)\le (2+d)^2,\qquad 0\le d\le2 .
       \quad}                                                      \tag{2}
$$
In particular when the field degrees are odd we have $m_2(X_v)\le4$.
The other bounds are nine and sixteen.

To prove this, on the $b$ coordinate $\pi_b(A)$ is normal elementary
in $\pi_b(S)$. Each member with trivial field projection belongs to
the projective dihedral centralizer of $f$, with rotation order of
two-part $2n_b$. Indeed it preserves or interchanges the two eigenlines
of a projective involution, working over a quadratic extension for the
nonsplit case. In the latter case the projective rotations are the
quotient of the quadratic field units by the ground field units and
the other coset acts by inversion. A reflection does not commute with
its conjugate by the inner rotation of order $n_b$, since their product
has order $n_b/2\ge4$. The only remaining nonidentity involution in
the rotation subgroup is the half-turn $f$. Apply the same argument
at $f$. By joint injectivity, the kernel of the two field bits on $A$
is $A\cap\langle b,f\rangle$. This proves
$\dim A\le 2+d$ and equality forces $b,f\in A$.

Take $P$ Sylow in $X_v$ through the copy of $S$ and $E$ maximal normal
elementary in $P$. As $S=C_P(b)$, $C_E(b)$ is normal elementary there.
If $b\in E$, $k=\dim E\le2+d$. Otherwise $\dim C_E(b)\le1+d$ and
$k\le2+2d$ by the square-zero operator. Now (1) proves (2). In the
odd-degree case, if there is also a grid of commuting elementary
fours $E_b,E_f$ through $b,f$ with trivial intersection and contained
in $H$, then $m_2(X_v)=4$ since their product survives the odd kernel.

## V4. Independent squares at a grid

In V3 suppose in addition that an elementary four $E_b\le R_b\cap S$
projects to an inner four in $M_f$, and symmetrically $E_f\le R_f\cap S$
projects inside $M_b$. Write $K_i$ for the preimage of $M_i$ in
$H_i$. Then the two inner dihedral rotation squares occur independently.
More precisely, for $p_b\in S\cap K_b$ projecting to a generating
inner rotation on the $b$ side, $p_b^2\in R_f$. The symmetric statement
holds at $f$.

Such lifts exist because $H\to C_{X_b}(f)$ is onto with odd kernel,
and its preimage of $C_{M_b}(f)$ is precisely $H\cap K_b$.
On $S$, $S\cap K_b$ commutes with $S\cap R_b$ since the commutator
is in $S\cap O_b=1$. Thus the $f$ projection of $S\cap K_b$ lies
in the automorphism centralizer of the inner four $\pi_f(E_b)$.
This centralizer is abelian. Its intersection with the projective
group is the four, since commuting with the half-turn preserves
the pair of eigenlines and commuting with the reflection leaves
only a rotation of square one or its product with that reflection.
This kernel is central in the centralizer and the quotient is cyclic
by the field projection. But $S\cap K_b$ itself maps isomorphically
onto the inner dihedral Sylow at $b$ since $M_b$ is centerless and
$O_b$ is odd. Its derived group contains $p_b^2$, proving the claim.
When choosing $S$ for these arguments it suffices to take a Sylow
of $H$ through the given commuting grid.

The additional interface (2) concerns $X_v$ only. It does not assert
that a grid already supplies a normal projective component at $v$.
All tests are on subgroup masks, actions and quotient tables as in
[P4](Parity.md). For the dual calculation list the $2^k=|E|$
functionals, and construct orbit spans by finite closure. The
eigenline description uses only a quadratic field extension and the
projective-line automorphism calculation of
[III.8](../../RankTwo/08-four-recognition.tex). These proofs apply
uniformly in $I\Sigma_1$.

