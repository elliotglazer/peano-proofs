# Semidihedral centralizers with a common fixed subgroup, the torus primes

## 1. Statement

Continue the hypotheses of [sd-local §1](sd-local.md), including the
smaller-section input. Here we assume $\Gamma=1$ and
\[
       A=K\cap O_a\quad\text{is the same for all }a\in E^\#,
        \qquad K/A\simeq C_k,\qquad k=(q-\delta)/2 .
\]
We take **any prime $r\mid k$**, allowing $r=3$. No coprimality
between $|A|$ and $k$ is assumed. The cyclic quotient follows
from [the first centralizer torus](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md).
Use $H_i,O_i,L_i,Y_i,E,K,\pi_i$ as in the companion note.

**Theorem.** For each Sylow $r$-subgroup $P$ of $O_i$,
\[
                      \pi_i(C_{H_i}(P))\ge L_i.                 \tag{1}
\]
Consequently $(|A|,k)=1$. This supplies the input of
[the transport lemma](sd-transport.md).

The conclusion on $A$ follows immediately once (1) has been proved.
Indeed an element of order $r$ in $A$ lies in Sylow $r$-subgroups
of $O_i$ and $O_j$ for $i\ne j$. Its centralizer would cover at
both involutions and have nontrivial odd core, contrary to
[the two-cover exclusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md).
We prove (1) by assuming its failure for the chosen prime. Failure
then holds at every involution and every corresponding Sylow
subgroup by conjugacy.

## 2. Extending the quadratic lemma to the double cover

We need the following variation of [sd-local Lemma 2.1](sd-local.md).
Suppose that $J/B=Y=\mathrm{SL}_2(q)\rtimes C_2$ with odd kernel
$B$, $q\ge7$ odd and $Y/Z(Y)=\mathrm{PGL}_2(q)$. Let $r$ be any
odd prime not dividing $q$. For a normal $r$-subgroup $X$ of $J$
put $K_X/C_J(X)=O_r(J/C_J(X))$.

**Lemma 2.1.** An $r$-element acting quadratically on $X/\Phi(X)$
belongs to $K_X$. In particular an abelian $r$-subgroup normalized
by $X$ belongs to $K_X$.

**Proof.** Write $J_0$ for the linear image on $X/\Phi(X)$.
An element acting quadratically in that image has order one or $r$.
If the kernel of $J\to J_0$ has nontrivial projective image,
its projective image contains the simple special projective group.
Its image in $Y$ then contains the whole special linear group by
perfectness, since the remaining kernel is central of order two.
Thus $J_0$ is solvable with cyclic Sylow $2$-subgroups. The pair
argument of [sd-local Lemma 2.1](sd-local.md) applies. Otherwise
there is a map
\[
          J_0\longrightarrow\mathrm{PGL}_2(q)
\]
whose kernel is an odd group extended by a group of order at most
two. Any quadratic $r$-element in this kernel lies in the
characteristic $r$-core of the kernel by the same solvable pair
argument, and hence in $O_r(J_0)$. It remains to exclude a quadratic
element $x$ with nontrivial projective image.

For a conjugate $y$ of $x$, the irreducible factors of the pair
are trivial or two-dimensional unipotent pairs in $\mathrm{SL}_2$
in characteristic $r$, by the argument with two square-zero
matrices in [sd-local §2](sd-local.md). On an irreducible
two-dimensional factor the normal odd subgroup supplied by the
projective kernel acts trivially. Indeed its image would be a
solvable odd normal subgroup. A minimal nontrivial normal subgroup
of the pair image contained in it would be elementary abelian,
by solvability. A normal $r$-subgroup acts trivially by fixed
vectors. At other primes the two generators, of odd order, cannot
permute two weights nontrivially, and an odd scalar in
$\mathrm{SL}_2$ is trivial. The image of the entire projective
kernel of the pair therefore has order at most two and is scalar.
Here the kernel of the pair means its intersection with the
kernel of the displayed map.

### The trace obstruction for $r\ge5$

Write $X_0$ for the unique order-$r$ lift to $\mathrm{SL}_2(q)$
of the image of $x$. We may choose $y$ so that its corresponding
lift $Y_0$ satisfies
\[
          \operatorname{tr}X_0=\operatorname{tr}Y_0=\alpha,
                    \qquad \operatorname{tr}(X_0Y_0)=0 .         \tag{2}
\]
To see this diagonalize $X_0$ with eigenvalues $z,z^{-1}$.
Choose the diagonal entries $u,\alpha-u$ of $Y_0$ by
$zu+z^{-1}(\alpha-u)=0$. The required off-diagonal product is
$u(\alpha-u)-1$, which is nonzero. Otherwise the eigenvalues of
$X_0Y_0$ would be $1,1$ or $z^2,z^{-2}$, both impossible at trace
zero. In the nonsplit case use conjugate eigenvectors as basis.
Then $u^q=\alpha-u$ and a conjugate pair of off-diagonal entries
with the given product exists by the quadratic norm. The resulting
matrix is rational over the original field. It is conjugate to
$X_0$ by its trace and determinant, and the needed projective
conjugation lifts to $J_0$.

In particular the projective pair does not commute. An element of
odd order $r$ in its torus fixes the two eigenlines individually.
An element interchanging them has projective order two. Thus the
pair has trivial projective centralizer and normalizes no common
nontrivial $r$-subgroup. Indeed such a subgroup would be cyclic
with a preserved eigenline pair and both generators would fix
the two lines individually.

On a two-dimensional irreducible factor of the linear pair, $xy$
has scalar square by (2). It cannot itself be scalar since the
two generators would commute and preserve a common line.
Consequently its trace is zero. For two unipotents $1+P,1+Q$
on this factor the trace of the product of powers $a,b$ is
$2+ab\operatorname{tr}(PQ)$ since $P^2=Q^2=0$.
It follows that $x^2 y^{(r+1)/2}$ also has trace zero there.
Its square is scalar on every irreducible factor, including the
trivial factors. The commutators of that square with $x,y$ lie
in the kernel of the pair on the direct sum of its composition
factors. This kernel is an $r$-group by unitriangularity. Its
projective image is trivial by the preceding paragraph.

Let $W=Y_0^{(r+1)/2}$ and $\beta=\operatorname{tr}W$. We conclude
that $(X_0^2W)^2$ is projectively central in the pair and hence
scalar. Since $X_0^2W$ cannot be scalar for a noncommuting pair,
it has trace zero. But $W^2=Y_0$ and Cayley–Hamilton in (2) give
\[
     \operatorname{tr}(X_0 W)=\alpha/\beta,\qquad
     \operatorname{tr}(X_0^2W)=\alpha^2/\beta-\beta .
\]
Here $\beta\ne0$ by odd order, and $\alpha\ne\pm\beta$ since an
order-$r$ eigenvalue of $W$ is neither its square nor the inverse
of its square for $r\ge5$, and minus an odd-order eigenvalue has
even order. This is a contradiction. The commutators of the
square are important. Information about the fourth power alone
in the projective quotient would not suffice.

### Order three

If $3\mid q-1$, diagonalize the projective image over the ground
field and take its conjugate by a nonzero translation. The
projective pair generates an odd group containing a nontrivial
translation, so the linear pair has cyclic Sylow $2$-subgroups
by the kernel description. The pair argument would make it a
$3$-group, impossible.

Suppose $3\mid q+1$, so $q\ge11$. We construct a projective pair
generating $\mathrm{PSL}_2(q)$. In a conjugate basis over the
quadratic field let $Z$ have diagonal entries $a,a^{-1}$ where
$a$ generates the norm-one group. Take $X_0$ of determinant one
and trace $-1$ with diagonal entries
\[
                        -a/(a+1),\qquad -1/(a+1).
\]
They are conjugate, and conjugate off-diagonal entries can be
chosen by the norm. Their product is nonzero since equality
$a=(a+1)^2$ would give $a^2+a+1=0$. Now $Y_0=X_0^{-1}Z$ has
trace $-1$ as well. We realize this pair by a simultaneous change
of coordinates and conjugating $x$ for the second member, as
projective elements of order three in this case are conjugate.
The projective group $D_0$ generated by the pair contains the
nonsplit torus of order $d=(q+1)/2$ and does not preserve its
eigenline pair, by the matrix entries.

For completeness put $\ell=\operatorname{char}\mathbf F_q$.
If $\ell\nmid |D_0|$, the fixed-pair count on the quadratic
projective line gives
$\sum(1-1/m_a)=2-2/|D_0|$ for orbit stabilizer orders $m_a>1$.
Stabilizers are cyclic by the multiplier map. Thus there are
two stabilizers of order $|D_0|$, or three of types
$(2,2,m),(2,3,3),(2,3,4),(2,3,5)$ by ordering their sizes.
The eigenline stabilizer has order $d\ge6$, leaving only the
cyclic or $(2,2,d)$ case, both preserving the pair. In the latter
case its orbit has size two, and the torus must fix the second
point as well.

Thus $\ell\mid|D_0|$. On the rational line the torus has two
orbits of size $d$, acting freely. They cannot both be $D_0$-orbits,
since an element of order $\ell$ has a single fixed point and
$\ell\nmid d$. Write $s c$ for the point stabilizer order in
the transitive group, with $s>1$ the translation order and
$c\le s-1$ the multiplier order. Counting fixed points over
the quadratic extension gives at most $2(|D_0|-1)-(q+1)(s-1)$
in total, by the number of nonidentity translations at each
rational point. The rational points and even one eigenline orbit
contribute at least $(q+1)(sc-1)+2sc(d-1)$. Hence
\[
                       s(q+1-2c)\le 2q .
\]
If $s<q$, then $q\ge\ell s\ge5s$. But the inequality requires
$(s-2)q\le2s^2-3s$, impossible for $s\ge5$. Thus all translations
at every point occur, proving $D_0=\mathrm{PSL}_2(q)$.

At least one two-dimensional factor of the pair is nontrivial,
otherwise its image would be a $3$-group. On this factor the
pair image maps onto $D_0$ with scalar kernel of order at most
two. Indeed the kernel of the map from the pair to its factor
has normal image in $D_0$. A nontrivial such image would be
all of $D_0$, and then the factor would be generated by images
of the projective kernel alone, which are scalar by the
observation at the beginning of this section.
The translations therefore lift to a unique Sylow $\ell$-subgroup
of their preimage, since its index is at most two. Its nontrivial
weights occur in orbits of length $(q-1)/2$ under the square
multipliers, by the free action on nontrivial additive characters.
This is impossible in dimension two.

The projection of a quadratic element to the projective group
is therefore trivial in all cases. The automorphism kernel on
$X/\Phi(X)$ is an $r$-group as in [sd-local §2](sd-local.md).
This completes the proof. $\square$

### Normality of $d(S)$

We use $d(S)$ as defined in [sd-local §2](sd-local.md).
If $Q\triangleleft J$ is Sylow in $B$ at $r$ and $C_J(Q)$
has image in $Z(Y)$, then
\[
                d(S)\triangleleft J\qquad (S\in\mathrm{Syl}_r(J)).
                                                                  \tag{3}
\]
Indeed the image of $K_Q$ modulo $BC_J(Q)$ is a normal $r$-group
and hence trivial. It follows that $K_Q\cap S=Q$ since
$BC_J(Q)/B$ has order at most two. This is precisely the input at
the beginning of [sd-local Lemma 2.2](sd-local.md). Its remaining
proof uses the quadratic assertion for normal $r$-subgroups, now
provided by Lemma 2.1, and the class-two replacement lemma.

We need one further variant at $r=3$. If $J/B=A_7$ with $B$ odd,
$Q\triangleleft J$ Sylow at three in $B$, and $C_J(Q)\le B$, then
\[
                   d(S)\triangleleft J
          \quad\text{for every }3\text{-subgroup }S\ge Q.         \tag{4}
\]
The quadratic proof in [sd-local Lemma 2.1](sd-local.md) applies
because $A_7$ has dihedral Sylow $2$-subgroups and abelian Sylow
$3$-subgroups. A quadratic element in a linear image that still
maps onto $A_7$ has trivial image there since it commutes with
all its conjugates there by the pair argument. A kernel projecting
nontrivially to $A_7$ leaves a solvable quotient with the same pair
argument. For the replacement proof the only adjustment when $S$
is not Sylow is the final factorization for $K_F$ and
$S_0=S\cap K_F$, in the notation of [sd-local Lemma 2.2](sd-local.md).
If $K_F\le B$, then $S_0$ is Sylow in $K_F$, as required there.
Otherwise $K_F$ maps onto $A_7$ by normality and $C_J(F)$ does
also by the $3$-group quotient. Thus $J=C_J(F)BS$. Since $S$ is
Sylow in $BS$, $S_0$ is Sylow in its normal subgroup $K_F\cap BS$.
Consequently
\[
   BS=(K_F\cap BS)N_{BS}(S_0),\qquad
   K_F\cap BS=C_{BS}(F)S_0 .
\]
This gives $J=C_J(F)N_J(S_0)$ exactly as needed. Normality (4)
is useful because not every four-group in $A_7$ preserves a
Sylow $3$-subgroup.

## 3. An odd quotient on every invariant $r$-subgroup

Fix $A_*\in\mathrm{Syl}_r(K)$ and put $A_0=A_*\cap A$.
Write $T_r$ for the subgroup of order $k_r$ of $K/A$. Consider
an $E$-invariant $r$-subgroup $X$ of $G$ containing $A_*$. Then
$C_X(E)=A_*$. For every $a\in E^\#$ the image of $C_X(a)$ in
$Y_a$ is precisely the image of $A_*$, which already has the
full Sylow order $k_r$ since $r\mid k$ and $r\nmid q(q+\delta)$.
Thus it defines a homomorphism
\[
                \phi_a:C_X(a)\longrightarrow T_r
\]
with kernel $C_X(a)\cap O_a$, using the identification on $K/A$.
The three homomorphisms coincide on $A_*$ and are invariant under
$E$.

**Lemma 3.1.** There is a homomorphism $\phi_X:X\to T_r$ extending
all three. Its kernel is
\[
               \theta(X)=\langle C_X(a)\cap O_a:a\in E^\#\rangle .
                                                                  \tag{5}
\]
For $A_*\le X\le X_1$ of this kind, $\phi_{X_1}|_X=\phi_X$.
Hence $N_{X_1}(X)$ normalizes $\theta(X)$.

**Proof.** We first prove $X'\cap A_*\le A_0$. Use the lower
central groups $\gamma_l=\gamma_l(X)$, with $\gamma_1=X$.
For $l\ge2$ the factor $\gamma_l/\gamma_{l+1}$ is generated by
bilinear brackets from $\gamma_{l-1}/\gamma_l$ and $X/X'$,
since commutation with an element of $\gamma_{l-1}$ is a
homomorphism modulo $\gamma_{l+1}$. Decompose both source groups
into the four sign groups for $E$. The fixed part of the target
is generated by brackets of equal signs, by projecting this
spanning set to the fixed group using the four-term average.
For the principal sign lift both inputs inside $C_X(E)$.
Their commutator lies in $A_0$ since $K/A$ is abelian.
For any other sign lift both inputs inside $C_X(a)$ for its
nonidentity kernel element $a$. The commutator then belongs
to $C_X(a)\cap O_a$ by cyclicity of the image. Its coset modulo
$\gamma_{l+1}$ is $E$-fixed. Intersect this coset with
$C_X(a)\cap O_a$ and choose an $E$-fixed representative by
oddness. It lies in $A_0$ and still in $\gamma_l$.
Thus an element of $C_{\gamma_l}(E)$ can be corrected by a
product in $A_0$ into $C_{\gamma_{l+1}}(E)$. Iteration from
$l=2$ proves the assertion.

Project $X/X'$ onto its $E$-fixed part by averaging and use
\[
 C_{X/X'}(E)=A_*X'/X'\longrightarrow A_*/A_0\simeq T_r .
\]
This defines $\phi_X$. It agrees with $\phi_a$ because that map
is invariant under $E$, has abelian image, and averaging a member
of $C_X(a)$ can be carried out first in the abelianization of
$C_X(a)$. Its fixed class lifts to $A_*$ there. These fixed groups
$C_X(a)$ generate $X$, giving uniqueness and compatibility.
The right side of (5) lies in the kernel, is normalized by $A_*$
and together with $A_*$ generates $X$, since
$C_X(a)=(C_X(a)\cap O_a)A_*$. Its intersection with $A_*$
is exactly $A_0$, proving (5) by orders. Normalization follows
by restriction from the homomorphism on $X_1$. $\square$

## 4. Distinguished maximal subgroups at $r$

We continue under the assumed failure of (1). Choose an
$E$-invariant Sylow $r$-subgroup of $O_i A_*$ containing $A_*$
and write it as $P A_*$ with $P$ Sylow in $O_i$. This is possible
by the odd-group argument in [sd-local §3](sd-local.md).
Its kernel in (5) equals $P$, since the group lies in $H_i$.
Here $1\ne P$, and $N_G(P)$ covers at $i$ by Sylow conjugacy.

Maximize $|V|$ among $E$-invariant $r$-subgroups through $P A_*$
for which $N=N_G(\theta(V))$ covers at $i$. Let $B=O_{2'}(N)$.
As $\theta(V)\ge P$ is nontrivial, [sd-local (2)](sd-local.md)
gives
\[
       N=B C_N(i),\quad C_B(i)=C_N(i)\cap O_i,\quad
       N/B\simeq Y_i.                                            \tag{6}
\]
We have $V\le N$ and $V\cap B=\theta(V)$ since $V=\theta(V)A_*$
and $A_*\cap B=A_0$. The image of $A_*$ is Sylow at $r$ in $N/B$.

If an $E$-invariant $r$-group properly contains $V$, its normalizer
of $V$ is an $E$-invariant $W>V$ by normalizer growth. By Lemma 3.1
we have $W\le N$, hence $W\le B A_*$ by the Sylow order in (6).
Extend $W$ to an $E$-invariant Sylow $r$-subgroup $X$ of the odd
group $B A_*$. Then $\theta(X)=X\cap B$. Indeed with $D=X\cap B$
one has $C_D(E)=A_0$. Every $C_D(a)$ maps into the $E$-centralized
cyclic group in §3, so its image is already that of $C_D(E)$ by
fixed-coset lifting, and is trivial. This gives $D\le\theta(X)$
by generation and equality by orders. But $D$ is Sylow in $B$.
For $g\in C_N(i)$ the $i$-stable Sylows $D,D^g$ of $B$ are
conjugate by $C_B(i)\le O_i$. Correcting $g$ shows that
$N_G(\theta(X))$ covers at $i$, contradicting maximality.

Thus $V$ is maximal among **all** $E$-invariant $r$-subgroups.
Extending $V$ within $B A_*$ likewise shows that $\theta(V)$
is Sylow in $B$ and $V$ Sylow in $N$. The centralizer of
$\theta(V)$ in $N$ has image in $Z(Y_i)$ modulo $B$. Otherwise
its normal image contains $L_i$ by the perfectness argument of
§2. Every such image is obtained already by a member centralizing
$i$. In fact for $c\in C_N(\theta(V))$ the commutator $[i,c]$
lies in $B\cap C_N(\theta(V))$ by (6) and normality. Conjugacy of
involutions over this odd group corrects $c$ within that group
to centralize $i$ without altering its image. Since
$P\le\theta(V)$ this would prove (1). Consequently
(3) gives $d(V)\triangleleft N$.

In particular $N_1=N_G(d(V))$ covers at $i$. It has nontrivial
odd core $B_1$ and satisfies (6) in place of $N$. The image of
$A_*$ is still Sylow at $r$ in $N_1/B_1$. Hence $V\le B_1 A_*$
and extending inside this odd group proves $V$ Sylow in $N_1$.
Since $N_G(V)\le N_1$ by characteristicity, normalizer growth
gives
\[
             V\in\mathrm{Syl}_r(G),\qquad
             N_G(d(V))\text{ covers at }i .                      \tag{7}
\]
These are exactly the properties of the distinguished orbit that
will be used. In particular we do not infer coverage for $N_G(V)$
from coverage for the kernel in (5).

## 5. Comparing two maximal subgroups

The intersection proof of [sd-local §4](sd-local.md) works here
with the changes detailed below. We use the same letters for its
subgroups. A maximal $E$-invariant $r$-subgroup intersecting a
$K$-conjugate of $V$ in a subgroup containing a Sylow $r$-subgroup
of $K$ and of order greater than $|A_*|$ must be in that orbit.

First extend the structural lemma [sd-local §3](sd-local.md) as
follows. Take $J<G$ containing $E$ and an $E$-invariant $r$-group
$W\le J$ containing $A_*$. Put $B=O_{2'}(J)$ and take bars modulo
$B$. If $[\bar W,\bar E]\ne1$ then the alternatives are
\[
 \begin{array}{ll}
   \mathrm{PSL}_2(t)\le\bar J\le\mathrm{P}\Gamma\mathrm L_2(t),
     \quad r\nmid t,
      &W\text{ extends to an } E\text{-invariant Sylow in }J,\\
   \bar J=A_7,\quad r=3 .&
 \end{array}                                                      \tag{8}
\]
Indeed replace $W$ by $W_0=\theta(W)$ in the verification of
[sd-local (4)](sd-local.md). We have $C_{W_0}(a)\le O_a$ by
Lemma 3.1 for every $a$, while $W=W_0 A_*$ with $A_*$ fixed by
$E$. Hence $[\bar W_0,\bar E]\ne1$. This supplies all uses of
the coprimality with the centralizer quotient in that verification.
A central involution is again impossible. If a normal four-group
occurs in $\bar J$, its centralizer is itself as there. At $r=3$
the only additional options are $A_4,S_4$ by the argument of
[B3.13 §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralStructure.md). In both groups the
normalizer of a nontrivial $3$-subgroup contains no four-group,
contrary to $\bar E$ normalizing $\bar W_0$. For a simple socle
of semidihedral type the contradiction of [sd-local §3](sd-local.md)
applies to $W_0$. The alternating case can now occur only at
three by the involution centralizer order. In the linear case
$[\bar W,\bar E]$ is a nontrivial cyclic subgroup of the linear
socle by the same proof as there. In the eigenline pair stabilizer
$F$, the action on the dihedral $2$-group $F_0/Z$ preserves its
subgroup of rotations, the image of the pointwise stabilizer
inside $F_0$. Even for the four-group this restricts the action to
a $2$-group. Thus the argument for a normal Sylow $r$-subgroup
of $F/Z$ and the invariant extension of $W$ works for $r=3$
as well. This proves (8).

Suppose the intersection assertion fails, maximizing
$|U|=|V_1\cap V_2|$ for failure with $V_1$ a $K$-conjugate of $V$,
$V_2$ outside its orbit, and $A_*\le U$ after simultaneous
$K$-conjugation. Put $M=N_G(U)$, $R=O_{2'}(M)$ and
$W_a=N_{V_a}(U)>U$ for $a=1,2$. As in [sd-local §4](sd-local.md)
we have $U$ Sylow in $R$. Otherwise extend both $W_a$ in the odd
groups $RW_a$, align the larger Sylow subgroups of $R$ by
$C_R(E)\le K$, and obtain a larger failure. Those Sylow subgroups
of $R$ contain $U$ and hence a Sylow $r$-subgroup of $K$.
In particular $W_1\cap R=U$, and $C_{W_1}(E)=A_*$ implies
$[W_1,E]\nleq R$. By (8), $M/R$ has trivial center and is
nonsolvable. The same argument as in [sd-local §4](sd-local.md)
gives faithful action of $E$ on $U$ since $|U|>|K|_r$.

Choose a largest proper $J\ge M$ with
$Q=U\cap B\triangleleft J$, $B=O_{2'}(J)$, starting with $M$.
Again $W_1\cap B=Q$, and $Q$ is Sylow in $B$ by growth in $BU$.
Both facts hold without the normality condition and thus for every
proper overgroup of $M$. In particular (8) applies to $J$ with
$W=W_1$. We have $[U,E]\le Q$.
For a linear socle use the eigenline pair argument in
[sd-local §4](sd-local.md), since $\bar U$ is normalized by
$\bar M$, which maps onto $M/R$. For $\bar J=A_7$ the image
$\bar U$ would be a normal $3$-subgroup of the nonsolvable
$\bar M$. Its normalizer in $A_7$ is solvable if $\bar U\ne1$.
Indeed a subgroup of order nine is generated by disjoint
$3$-cycles and its normalizer preserves the two triples and one
point. A subgroup of order three generated by two disjoint cycles
has the same orbit partition. One generated by a single cycle
has normalizer contained in $S_3\times S_4$. This proves the claim.
As before $E$ acts faithfully on $Q$, and $C_J(Q)\le B$.

For the linear case choose an invariant Sylow $r$-subgroup $S$
of $J$ containing $W_1$ by (8), and extend it into a maximal
$E$-invariant $r$-subgroup $V_3$ of $G$. Then $V_3\cap J=S$ and
$d(S)\triangleleft J$ by [sd-local Lemma 2.2](sd-local.md).
In the alternating case take $V_3=V_1$ and $S=V_3\cap J$.
It contains $Q$, so (4) gives $d(S)\triangleleft J$ without a
Sylow assertion. In both cases $V_3$ belongs to the specified
orbit by maximality of the failure, since $W_1\le V_3\cap V_1$.

Now $J_1=N_G(d(S))$ contains $J$. If $S=V_3$, (7) gives coverage
at $i$ for $J_1$. This forces $i$ central modulo the odd core of
$J_1$ and thus modulo $R$ in $M$, impossible. Otherwise
$N_{V_3}(S)>S$ is contained in $J_1$ and not in $J$, since
$S=V_3\cap J$. Put $B_1=O_{2'}(J_1)$ and $Q_1=U\cap B_1$.
Exactly as in [sd-local §4](sd-local.md), $Q_1=Q\cap B_1$ is
normal in $J$ and Sylow in $B_1$. Hence $N_{V_3}(S)$ normalizes
$Q_1$, its intersection with $B_1$. Then $J_2=N_{J_1}(Q_1)$
strictly contains $J$, and $J_1=B_1J_2$ gives
$O_{2'}(J_2)=B_1\cap J_2$. This contradicts the choice of $J$,
proving the intersection assertion.

For $a\ne i$ in $E^\#$ extend $C_V(a)$ to an $E$-invariant Sylow
$r$-subgroup of $O_a A_*$, which contains $C_V(a)$ by §3.
Repeat §4 there to get $V_a$ containing $C_V(a)$ and satisfying
(7) at $a$. The two-cover exclusion applied to $N_G(d(V_a))$
puts $V_a$ outside the $K$-orbit of $V$. Thus $C_V(a)=A_*$
by the intersection assertion. As the fixed groups generate $V$,
\[
                   V=C_V(i)=P A_*,\qquad r\nmid [G:H_i].          \tag{9}
\]
Here $P A_*$ already has the full Sylow order of $H_i$.

## 6. The index and the small dimension

Put $b=|P:A_0|$. Since $P$ was extended through $A_*$, we have
$A_0=C_P(E)$ and $b=|O_i:A|_r$. Put $a=v_r(k)>0$, $c=v_r(b)$,
and write $X'=X+Y_1-1$. By the index equation of
[sd-local §6](sd-local.md) and (9),
\[
         2v_r(X-h)=2c+a+v_r(X)+v_r(X-1).
\]
In particular $X\equiv h\equiv1\bmod r$. If $v_r(X-h)<a$ then
$v_r(X-1)=v_r(X-h)$, which is impossible in the equation. If
$v_r(X-h)=a$ we get $c=0$ and $v_r(X-1)=a$. If $v_r(X-h)>a$
then $v_r(X-1)=a$ and $v_r(X-h)=a+c$. Thus always
$v_r(X-h)=a+c$. For $c>0$ the denominator $h^2-X$ has valuation
$a$, so
\[
                         v_r(X'-h)=c
\]
by $X'-h=h(h+1)(X-h)/(h^2-X)$. In particular both differences
are divisible by $b$. The congruences modulo $4m$ there give
the slightly stronger bounds
\[
                 2m k_r b\mid X-h,\qquad 4m b\mid X'-h .          \tag{10}
\]
Since $\min(|X|,|X'|)<2q^2$, this implies
$b<(2q^2+q)/16$.

In [sd-local §6](sd-local.md), the final rank test on $P/\Phi(P)$
still applies. To check the only changed point, let $F$ be the
kernel in $N_{H_i}(P)$ of the action on that space. It contains
$i$ and $P$. If $\pi_i(F)$ is nontrivial projectively it contains
$L_i$. Then $F/C_F(P)$ is an $r$-group by the automorphism
kernel calculation. The perfect residual of $F$ therefore
centralizes $P$ and maps onto $L_i$ by perfectness, proving
(1). This argument replaces the use of $P$ Sylow in $H_i$ in
the coprime case. Otherwise [sd-local (7)–(9)](sd-local.md)
give
\[
          b\ \ge\ r^d,\qquad
          d=\operatorname{rank}(j-1\mid P/\Phi(P))
                   \ \ge\ \frac{q-1}{4(1+1/p)} .
\]
For $r\ge5$ the contradiction is the same as in that note.
At $r=3$ the condition $3\mid k$ requires $q\equiv 5,7\bmod12$.
For $7,17,19$ the lower bounds on $d$ are respectively $2,4,5$,
each giving $3^d>(2q^2+q)/16$. For $q\ge29$ use
$3^{3(q-1)/16}>(2q^2+q)/16$ by the value at $29$ and the growth
factor $3^{3/16}>(30/29)^2$. This proves (1), contrary to the
failure assumed at the outset.

## 7. Dependency and scope checks

The field equations and common fixed subgroup in §1 are explicit
assumptions here. Neither the transport lemma nor control at the
other primes was used to establish the coprimality needed there.
All uses of the smaller semidihedral recognition input are exactly
as in [sd-local §1](sd-local.md). In particular the comparison
group in §5 has a linear or alternating simple section by the
inductive centralizer property, with no premise about its unknown
odd core at the original parameter.

The calculations use only the finite arithmetic of the companion
note. Section 2 uses conjugation inside a projective group,
a quadratic field, and linear images on finite elementary factors.
Section 3 uses the lower central series of a given $r$-group and
the four eigenspaces on finite abelian groups of odd order, using
the inverse of four modulo the exponent. The maxima in §§4–5 are
over subgroup masks in the original table. The last numerical
comparisons use only integer powers after clearing exponents.
