# The normal component step for semidihedral Sylow subgroups

## 1. Statement and induction boundary

Let $G$ be nonabelian simple with semidihedral Sylow $2$-subgroups
of order at least $16$. Use the notation of the
[semidihedral reduction](lowrank-index.md). For an involution
$i$ set
\[
 H_i=C_G(i),\qquad O_i=O_{2'}(H_i),\qquad
 \pi_i:H_i\longrightarrow Y_i\rtimes\Gamma=H_i/O_i .
\]
The parameter $q=p^f$ of the quotient is an odd prime power,
$L_i=\mathrm{SL}_2(q)\triangleleft Y_i$ has index two,
$Y_i/\langle\pi_i(i)\rangle=\mathrm{PGL}_2(q)$, and the cyclic
field group $\Gamma$ has odd order. Write
\[
 h=\delta q\equiv-1\bmod4,\quad \delta=\pm1,\qquad
 k=(q-\delta)/2\text{ odd},\qquad m=(q+\delta)_2 .
\]
The Sylow $2$-order is $4m$. The inputs for these assertions are
[fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) and the
[centralizer quotient](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md).

**Theorem.** Suppose $q\ge7$. Use odd solvability, rank-one
exclusion, the isolated involution theorem and dihedral recognition,
and suppose semidihedral recognition is available on nonabelian
simple sections of proper subgroups with the same Sylow $2$-order
as $G$. Then
\[
             L_i\le \pi_i(C_{H_i}(O_i)) .                         \tag{C}
\]
In particular the centralization assumption in the semidihedral
reduction follows under its order induction. We prove no analogous
assertion for wreathed Sylow subgroups here.

More precisely, the noninductive group inputs are
[Volume I](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R081/research/cfsg-transfer/OddOrder/README.md), [rank one](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/RankOne.md),
[the isolated involution theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) and the
[dihedral theorem](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/DihedralRecognition.md). The inductive
input is used in two forms.

* The [two-cover lemma](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-cover.md) uses the
  identification of the actual simple section constructed in its §1.
  A proper subgroup $M$ containing two different commuting
  involutions $i,j$ and satisfying
  $\pi_a(C_M(a))\ge L_a$ for both $a=i,j$ has trivial odd core.
  In particular this cannot happen for the normalizer of a
  nonidentity odd-order subgroup.
* In [the intersection argument, §3](sd-local.md) one also uses
  centrality of the odd core in each involution centralizer of a
  smaller simple semidihedral section of full Sylow $2$-order.
  This follows from recognition and the
  [model calculations](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md). The two uses
  allow a different local field on the smaller group. In the
  two-cover lemma equality of the field sizes is **proved** by
  comparing the orders of the perfect residuals of the centralizer
  quotients.

Each smaller simple group is a section of a proper subgroup and
has order at most $|G|/2$. The induction runs on group order, even
when the Sylow orders or field sizes are equal. For example, over
the sections of one fixed input group, order subgroups and normal
subgroups by table masks. A section of $U/V$ is represented by
two preimages between $U$ and $V$. The hypotheses and recognition
conclusions at smaller orders can therefore be used by bounded
induction on a single order parameter. An arbitrary catalogue
entry for each smaller section would not by itself supply the
required model descriptions.

## 2. Passing from the three local quotients to a common kernel

We give the assembly of the proofs here. References to the
individual lemmas include their mathematical proofs. In particular
the files with local character arguments in the earlier reduction
are distinct from the local subgroup arguments in this directory.

Take $E=\{1,i,j,l\}$ a four-group. All ordered commuting pairs of
different involutions are conjugate, $N_G(E)$ induces $S_3$, and
$C_G(E)=E\times K$ with $K$ odd. Put
\[
                  A_a=K\cap O_a=C_{O_a}(E),\qquad a\in E^\# .
\]
The odd core in the centralizer of one involution need not
initially centralize the other involutions. We only use the
subgroups $A_a$ fixed by all of $E$.

The [local character table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md),
[ordinary columns](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md) and
[twist and even-element formulas](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md)
precede (C). In particular the two signed rows
$\widehat B_0,\widehat B_1$ have degrees $X,X'$ satisfying
\[
 X'=-q^2(X-1)/(X-q^2),\qquad
 [G:H_i]=[O_i:A_i]^2
             \frac{h(h-1)(h+1)^2X(X-1)}{(X-h)^2}.                 \tag{1}
\]
One of their underlying ordinary characters has degree $<2q^2$.
Indeed if $|X|\ge2q^2$ then $|X-1|<2|X-q^2|$. After selecting the
sign $\epsilon$ that gives an ordinary character $\chi$, the
even-element formulas give
\[
 \chi(ix)=\epsilon h \quad(x\in O_i),\qquad
 \chi(ju)=\epsilon(1+2\delta k[u\in A_j])
                     \quad(u\in K,\ \pi_j(u)\in Y_j).           \tag{2}
\]
The restriction on $u$ in (2) is material. The twist calculation
also rules out a nonprincipal odd-order linear character of $H_i$
whose restriction to $C_G(E)$ is $N_G(E)$-invariant.

These are exactly the semidihedral character inputs of the
[field-factor theorem](ws-field.md), with scalar $2$-part $c=2$.
In applying that theorem the three projections to the field
group start separately. Nontrivial field order would give
surjective pairwise differences by the twist exclusion, and
a primitive prime in the torus at which the three coordinates
can be independently isolated. The dimension count there uses
[the point stabilizer argument](rep-field-borel.md) in the
split case. Thus $\Gamma=1$. This step does not use the later
field elimination that assumes (C).

It follows that $K/A_a$ is cyclic of order $k$. In fact the image
of $C_G(E)$ at $a$ is the centralizer of a noncentral involution
of $Y_a$, via conjugacy of lifts over the odd kernel. The first
local torus has order $4k$ and $2$-part the image of $E$. In
particular all $A_a$ have equal order. If any two differ, put
$b=[A_i:A_i\cap A_j]>1$ after relabelling. Apply
[the distinct kernels theorem](rep-distinct.md). Its six-character
argument extends invariant weights of $O_i$ before forming the
odd torus combinations, so that no centralizing lift of $L_i$ is
needed. It yields $X=h^3$ and $O_i\le Z(H_i)$, which imply (C).

We can now suppose $A=A_i=A_j=A_l$. When $A=1$ there is a direct
proof. The involution $j$ acts without nonidentity fixed points on
$O_i$, so it acts by inversion on an abelian group. Indeed the
injective map $x\mapsto x^{-1}x^j$ is onto and all its values are
inverted. Hence $[H_i,j]$ acts trivially on $O_i$ since inversion
is central in its automorphism group. The normal closure of these
commutators maps onto the special projective group, since $j$ acts
nontrivially on that simple normal subgroup. Together with $i$
this gives the full special linear group in the image of
$C_{H_i}(O_i)$. This includes $O_i=1$.

## 3. The primes of a common kernel

Assume henceforth $A\ne1$. We prove, for every prime $r\mid |O_i|$
and every Sylow $r$-subgroup $P$ of $O_i$,
\[
                       \pi_i(C_{H_i}(P))\ge L_i .                \tag{3}
\]
No common choice of the lifts of $L_i$ in (3) will be required.
By conjugacy the assertion for one involution and one Sylow
subgroup at a specified prime gives it for all corresponding
choices.

A useful consequence throughout is that **after** proving (3)
for $r$ we may infer $r\nmid |A|$. Otherwise take $x\in A$ of
order $r$, choose Sylow subgroups of $O_i$ and $O_j$ through
$x$, and apply (3) twice. Then $C_G(x)$ covers at $i$ and $j$
and has nontrivial odd core, contradicting the two-cover lemma.

1. For $r\nmid |Y_i|$, [the outside primes theorem](sd-local.md)
   proves (3). Its first conclusion is that $P$ is Sylow in $G$.
   The resulting absence of $r$ in the global index bounds
   $[O_i:A]_r$ in (1), whereas failure of (3) forces the rank
   of $j-1$ on $P/\Phi(P)$ to be large. No normality of the
   fixed subgroup in a Sylow subgroup is required.
2. For $r\mid k$, [the torus primes theorem](sd-balanced.md)
   proves (3) without assuming $(|A|,k)=1$. At such primes $P$
   need not be Sylow in $H_i$. A larger invariant subgroup has
   a canonical quotient tracking its image in the odd torus.
   The proof uses the kernel to apply the two-cover argument,
   and compares **full** Sylow orders for the global index bound.
   It includes the separate quadratic calculation in characteristic
   three. We may now infer $(|A|,k)=1$.
3. Choose a complement $T$ to $A$ in $K$, cyclic of order $k$.
   The [transport lemma](sd-transport.md) applies to $F=ET$ on odd
   invariant groups at all $r\nmid k$. It permits primes of $T$
   in the ambient odd group. The
   [remaining nonsplit-prime argument](rep-balanced.md) then
   proves (3) at the odd primes dividing $q+\delta$ for both
   signs, and at $r=p$ for $\delta=-1$. Its partial Sylow argument
   for $A_7$ at three avoids presupposing that $E$ normalizes a
   Sylow $3$-subgroup there.
4. For the split defining prime with $f=1$, use
   [LG-09, equation (11)](../Transfer/LocalGroups.md) with
   $r=p=q$. For $\delta=1$ and $f>1$, all other primes have
   just been dealt with, since
   $|Y_i|=2q(q-1)(q+1)$. Thus $A$ is a $p$-group. This is the
   stage at which the common kernel may be used as a Sylow
   $p$-subgroup of $K$. The remaining proof is in §4.

The prime-field shortcut and the index contradictions in the
other cases need no assumption that $O_i$ itself is nilpotent or
a group of prime-power order.

## 4. The split defining prime and the two-letter obstruction

Here $q=p^f\equiv3\bmod 4$ and $f>1$ is odd. Use the
[split covering-subgroup theorem](ws-split.md) and
[the defining-prime argument](rep-propagation.md). We spell out the
points at which their exact versions matter.

If $N=N_G(U)$ for some $E$-invariant odd subgroup $U\ne1$ and
$N$ covers at $a$, put $R=O_{2'}(N)$. The two-cover exclusion
makes $a$ isolated in $N$. Thus
\[
           N=R C_N(a),\quad C_R(a)=O_a\cap C_N(a),\quad N/R=Y_a
\]
by [the normalizer factorization](sd-local.md), since $\Gamma=1$.
The odd normal group $R$ may have other prime divisors. The split
covering-subgroup theorem gives $C_R(b)\le O_b$ at each other
letter $b$ in $E^\#$. It uses the dimension of the complement to
the $O_b$-fixed space of a small ordinary representation, which is
strictly less than $(q-1)^2$. A translation image at $b$ would give
at least $(q-1)^2$ distinct character spaces of $R$ with no fixed
vectors under $C_R(b)\cap O_b$. This application is to $R$ itself.
In contrast, a general $ET$-invariant $p$-subgroup may well have
translation images.

For each $a$ write $P_a$ for the invariant Sylow $p$-subgroup of
$O_a$ through $A$, and $P_a^\pm$ for the invariant Sylow subgroups
above the two root groups in $Y_a$. Uniqueness follows from
invariant Sylow transport since $A$ is now a $p$-group and
$K=AT$. Put $T_0=T^{p-1}$, of order $(q-1)/(p-1)>1$.
Maximize $ET$-invariant $p$-subgroups $X$ through $A$ under inclusion.
Record a signed letter $a^\pm$ when $C_X(a)$ projects onto the
specified root group. These are the only nonzero projections since
the full split torus acts. The proof in
[the propagation lemma, §3](rep-propagation.md) gives three
conclusions about two such maximal subgroups.

* If their intersection has a root, their subgroups $[X,T_0]$
  agree as subgroups of $G$.
* If their intersection strictly contains $A$, either both have
  at least one root or neither does.
* If every maximal subgroup in this sense has at most one signed
  letter, an intersection strictly containing $A$ forces equality
  of the underlying sets of letters, ignoring signs.

For the second point, the two normalizers of the intersection
inside the maximal groups both have nontrivial moving image in
the quotient by the odd core after the Sylow adjustment. A central
letter in this quotient forces **both** maximal groups to have a
root. The alternative uses the common enlargement argument and
$[S,T_0]=[X_1\cap X_2,T_0]$ at its terminal group. In particular
one does not need normality of the intersection of the largest
abelian subgroups in a defining-characteristic special linear
extension with arbitrary action of its center.

Every maximal $X$ has a root. Otherwise $C_X(a)\le P_a$ for each
$a$, and comparison with a maximal group through $P_a^+$ gives
$C_X(a)=A$ by the second point. The three fixed groups generate
$X$, contradicting maximality. A signed letter determines the whole
signed set and $[X,T_0]$, by comparison along $C_X(a)$ with a
maximal group through $P_a^\pm$ and the first point. In particular
the signed sets partition the six possibilities.

There is a genuine combinatorial exception in this partition.
Odd permutations reverse the signs. Consequently both the two
uniform triples and the three pairs
\[
                \{i^+,j^-\},\quad\{j^+,l^-\},\quad\{l^+,i^-\}
\]
are possible from the permutation argument alone. A three-cycle
cannot exclude the pairs. The following local test from
[the simultaneous-letter argument, §5](rep-propagation.md)
excludes both configurations under failure of (3).

For each occurring set $\sigma$ put $B_\sigma=[X,T_0]$ for
a corresponding $X$, and $J=\bigcap_\sigma N_G(B_\sigma)$.
The subgroups $B_\sigma$ have all the indicated roots by the
nonidentity scalar action of $T_0$. The group $N_G(E)$ permutes
them transitively since its elements can be adjusted by $A$ to
normalize $T$, and $A$ normalizes each $B_\sigma$.
Take a largest $N_G(E)$-invariant $p$-subgroup $V$ through $A$.
It lies in $J$ by extending it to a maximal $X$ and conjugating
that extension to the other sets. Thus $O_p(J)\le V$ by maximality.
For $M=N_G(V)$, $R=O_{2'}(M)$, each projective image of $C_M(a)$
contains the full torus normalizer, so it equals it by the
[two-torus overgroup test](rep-distinct.md) and two-cover exclusion.
Indeed $V\ne1$ and $N_G(E)$ would transport coverage to another
letter. Hence $V$ has no roots. It is Sylow in $R$ by invariant
Sylow uniqueness and maximality.

Now $W=N_{VB_\sigma}(V)>V$, and $W/V$ is cyclic by the
normalizer-quotient argument in §5 of the same proof. In the
projective case $W/V=[W/V,E]$ lies in the simple socle and is
in cross characteristic. In the alternating case a Sylow subgroup
of order nine in $A_7$ has a normalizer with cyclic Sylow
$2$-subgroup and so cannot be the image of the invariant $W$.
The nontrivial $E$-action on the cyclic group $W/V$ has kernel
of order two. Its nonidentity letter is fixed by the stabilizer
of $\sigma$. This is impossible for a triple. For a pair
$\sigma=\{a^+,b^-\}$ it must be the missing letter $c$.
Thus $W=VC_W(c)$, and $C_W(c)\le P_c$ since $M$ has no roots.
The two other sets each contain a sign at $c$, so $P_c$ normalizes
both of their $B$-groups by comparison with the two extensions
through $P_c^\pm$. This gives $W\le J$, whence
$W\cap B_\sigma\le O_p(J)\le V$, contrary to $V<W\le VB_\sigma$.
A [separate proof for the triples](sd-roots.md) avoids the
normalizer-quotient calculation for that case.

Finally suppose every signed set is a singleton. Take a largest
$ET$-invariant $p$-group $V_i$ through $P_i$ whose normalizer
covers at $i$. The split covering-subgroup theorem shows that it
has no roots and that it is maximal among groups with no roots.
It extends to a maximal group with a root at $i$. If $V_i>P_i$,
some other $C_{V_i}(b)>A$ lies in $P_b$. Comparison with a maximal
group through $P_b^+$ violates the third propagation conclusion.
Hence $V_i=P_i$. The concluding calculation of
[the singleton case, §6](rep-propagation.md) now gives
$[G:H_i]_p=1$ under failure of (3). Here one applies the quadratic
argument **with** $i$ centralizing $P_i$, as guaranteed in this
case. By [the two rank bounds and degree comparison](rep-balanced.md)
we get simultaneously
\[
                      q\le |P_i:A|<(2q+1)/8 ,
\]
an impossibility. The primitive divisor used for the first bound
has order $2f$ for the base $p$, and $f\ge3$. This accounts for
all split defining primes.

## 5. From the prime-wise conclusions to (C)

This step is the argument of
[B3.23 §5](SemidihedralLocalPrimes.md) with (3) now
available for every prime. Let $D$ be the last derived subgroup
of $H_i$. It is perfect, and $\pi_i(D)=L_i$ by perfectness of
$L_i$ and solvability of the quotient by $L_i$.

Take a chief series of $H_i$ inside $O_i$, with consecutive terms
$U\le V$. Since $O_i$ is solvable the factor $V/U$ is elementary
abelian at some $r$. For a Sylow $r$-subgroup $P$ of $O_i$ the
group $P\cap V$ is Sylow in $V$ and maps onto $V/U$.
Consequently $C_{H_i}(P)$ acts trivially on that factor.
By (3), for each $d\in D$ there is an element of $C_{H_i}(P)$
with the same image in $Y_i$ as $d$. The action image of $D$
on $V/U$ therefore lies in the solvable image of $O_i$, and is
perfect, hence trivial.

The full group of automorphisms preserving this series and acting
trivially on its factors is solvable. Induct by restriction to
the penultimate term $V_0$. An automorphism $\alpha$ in the kernel
has $x^{-1}\alpha(x)\in V_0$ for every $x\in O_i$ and fixes $V_0$
pointwise. The table of these differences embeds this kernel in
a direct product of copies of $V_0$, since
\[
 x^{-1}\alpha(\beta(x))=(x^{-1}\alpha(x))(x^{-1}\beta(x)).
\]
This proves solvability. Hence $D$ centralizes $O_i$, and (C)
follows on projecting. The proof does not intersect the different
centralizers in (3) and presume their intersection still covers.

## 6. Consumers and finite scope

The [semidihedral reduction](lowrank-index.md) may now
invoke its normal layer, confinement, degree, scalar-index and
recognition steps for $q\ge7$. Those steps are downstream of (C).
The exceptional smaller local parameters $q=3,5$ use
[the order-three parameter](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralThree.md),
[the order-five local argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralFiveLocal.md)
and [its identification](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/SemidihedralFive.md). They do
not require an application of this theorem at a smaller value of
$q$ outside its range.

This is a paper proof relative to the indicated ordinary character
and group arguments, with the stated induction on actual sections.
All the new searches for subgroups, characteristic subgroups,
series, invariant Sylow subgroups and their maxima run through
table masks. The arithmetic bounds for the larger auxiliary
representations, torsion fields and the trace tests are supplied
at the ends of the corresponding character arguments. The only
additional automorphism group in §5 acts on a subgroup of the
given table and is bounded by the permutations of that subgroup.
The assembly adds no iteration through unbounded auxiliary groups
and assumes no machine verification.
