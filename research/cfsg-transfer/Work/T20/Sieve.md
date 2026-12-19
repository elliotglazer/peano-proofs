# The primitive quotient with a nonzero image of the passive space

Continue [Theorem E](Escape.md) outside (D3). The new issue compared with [Unique §4](../../HighRank/quasithin/Unique.md#4-selecting-a-catalogue-row) is the absence of its elementary offender on $\Omega_1Z(Q)$. We use the displacement of an **odd product** on a different section of $Q$, as well as the normality of $V$ in the point stabilizer. In particular we do not assume (41) of [OddLinear](../../B6/OddLinear.md).

## 1. Statement and inputs

**Theorem S.** Under the inputs of [E §1](Escape.md#1-inputs-and-conclusion) and the earlier catalogue reductions specified in §3 below, the case $V\not\le Q$ implies (D3). Consequently, with also the hypotheses of [Theorem R](Regular.md), one has $V\le Q$.

This theorem concerns one minimal escaping group $H$ with $H\le C_G(Z)$. The inputs in [R §1](Regular.md#1-assumptions-and-statement) are needed for that **consequent**. No action hypothesis on $\Omega_1 Z(Q)$ is required. This is an application to T17 and to the part of T20 where [A3](Normalizer.md#3-sylow-reduction-and-enlargement) fails. It does not identify $G$.

Suppose $V\not\le Q$ outside (D3), using $A$ for the action of $M$ on $V$ as in E. Write
$$
      D=H/Q,\quad R=H_0/Q,\quad D_*=H/H_0,\quad B=H_1/H_0,\quad
      W=TH_0/H_0,\qquad E=VH_0/H_0 .
$$
Thus $W$ identifies with the Sylow group $T/Q$ in $D$, $E$ is elementary of rank $k\ge4$, and $E\triangleleft B$ since $H_1=N_H(V)$. We use right conjugation. In particular the image in $D_*$ of the stabilizer of $X^h$ is $B^h$ by E §2. A bar on an element of $H$ will denote its image in $D_*$.

The module used below can always be chosen as a binary irreducible factor $Y$ of $Q/\Phi(Q)$ on which $O^2(H)$ acts nontrivially. Otherwise all odd-order elements act trivially on all factors and thus on $Q/\Phi(Q)$ by unitriangularity. They would centralize $Q$ by [I, Lemma 2.4](../../OddOrder/02-solvable.tex#L185) and belong to $Q$ by characteristic two, making $H=T$. On the chosen $Y$ the kernel in $H$ lies in $H_0$ since otherwise it generates $H$ with $T$. Thus the kernel in $D$ lies in $R$. This argument uses no condition on the action on $\Omega_1Z(Q)$.

## 2. Three tests for an odd product

Take an involution $a\in E$ and an involution $w\in D_*$ such that $aw$ has odd order greater than one. There are lifts $v\in V$, $h\in H$ with $h^2=1$ and $vh$ of odd order greater than one. In fact fix any lift $v$ in $V$. The odd order of $aw$ gives conjugacy of $w$ to $a$ in their dihedral group. Thus we can lift $w$ to a conjugate $b$ of $v$. If $2^e$ is the 2-part of $|vb|$, choose an exponent $m$ divisible by $2^e$ and congruent to one modulo $|aw|$ by coprimality. Now $h=v(vb)^m$ has the required properties.

Use $v'=v^h$, $g=vv'=(vh)^2$ and the pair in [E §§2–4](Escape.md#2-choosing-the-pair). In particular $h\in\langle v,v'\rangle$, $h\notin H_1$, $X'=X^h$ and $K=X\cap X'$. Recall the ranks
$$
 r=\dim X/K,\qquad n=\dim V_0/I,\qquad
 t=\dim V/V_0=\log_2|E:E\cap B^w|,
$$
where $I=V\cap V'$ and $V_0=N_V(X')$. Outside (D3) we have $r\le n\le t$.

**Test S1.** Every such pair satisfies $t\ge4$.

We refine the proof for $k\le3$ in E §4. The case $r=1$ and the case $r=2$ with $[X,X']\ne1$ are excluded there independently of $k$. If $r=2$ with $[X,X']=1$, then the elementary image of $X'$ of rank two has fixed space containing $XI$. Thus
$$
                 4\le \dim V/C_V(X')\le t+n-r .
$$
For $t\le3$ equality is possible only for $n=t=3$. We treat this case separately below. For $r=3$, $t\le3$ implies $r=n=t=3$. Then $C_X(X')=K$ since $XI\le V_0$, $\dim XI/I=3$ and the fixed codimension is at least six. The same three-dimensional alternating argument in E §4 applies verbatim.

For the remaining case $r=2$, $n=t=3$, use $V'_0$ in place of $X'$. It has image rank three on $V$ and fixed space precisely $I$ by (E2) and the codimension bound six. Its commutator pairing with $V_0$ on the three-spaces $V_0/I,V'_0/I$ has zero radical on both sides. Indeed an element of $V_0$ centralizing $V'_0$ lies in $I$, and conversely by symmetry. For $s\in V$ define
$$
                  B_s^0:V'_0/I\longrightarrow V_0/I,\qquad
                           yI\longmapsto[y,s]I .
$$
These maps are linear and additive in $s$ by E §3. Their kernel as a family indexed by $s$ is exactly $V_0$. For if $[V'_0,s]\le I$, then $[X',s]\le I\cap X=K$ and $s\in V_0$. The map $B_v^0$ is invertible by (E1). The same alternating constraint as (E5) holds since $[y,s]\in V_0$ is inverted by $y$. Now the scalar rank-two and radical-line argument of E §4 applies to this three-dimensional space of operators and this pairing with zero radical, impossible. This proves S1.

**Test S2.** It is impossible that for every $s\in V-V_0$ there is some $j\in\langle s,V'\rangle$ sending $X'$ to $X$.

Indeed under this hypothesis each nonzero operator $B_s$ of (E4) would be invertible. For $y\in X'$ with $[y,s]\in K$, the subgroup $\langle s,V'\rangle$ takes $y$ into $yK$ since it fixes $K$ pointwise. Thus $y\in K$ by the stipulated transport. Evaluating the space of operators on a fixed nonzero $yK$ gives an injection into $X/K$, so $t\le r$. Consequently $t=n=r$ and this evaluation is onto at **every** nonzero $yK$. By (E5) the entire commutator pairing vanishes. But $V_0=XI$ now centralizes $X'$, contradicting $2r\le\dim V/C_V(X')\le t$.

**Test S3.** On the module $Y$ of §1 one has
$$
                         \dim[Y,g]\le 2r\le2t\le 2k .             \tag{S3}
$$
Work first on $Q/\Phi(Q)$. The displacements of $v$ and $v'$ are in the images of $X,X'$ since they normalize $Q$ and $Q$ normalizes $V,V'$. These two images generate an invariant subspace for the pair. The displacement space of $g$ is contained there and meets the image of $K$ trivially since $g$ has odd order and fixes $K$. Taking dimensions gives the first bound. Passing to a subquotient cannot increase the rank of an operator. No element of the odd kernel is assumed to act trivially on $Y$.

## 3. Earlier catalogue reductions used here

The primitive group $D_*$ has no abelian minimal normal subgroup by Theorem E. Apply [Socle §§1–3](../../B6/Socle.md) in this case, without the preliminary argument there excluding the abelian case. Its inputs are the unique maximal subgroup over $W$, oddness of $R$ and the odd-rank bounds on $D$. The latter hold by odd Sylow lifting across $Q$, since $H\le N_G(Q)$, and all odd **sectional** bounds needed are three by [B6, Lemma 2](../../B6/B6.md). We obtain
$$
 N=N_1\times\cdots\times N_m\triangleleft D_*,
 \quad C_{D_*}(N)=1,\quad D_*=NW,\qquad m=1\text{ or }2 .
$$
Here $N$ is the unique minimal normal subgroup, with nonabelian simple factors permuted transitively by $W$, and $D^{(\infty)}$ maps onto $N$ with central kernel $R$. For two factors all odd Sylow groups in either factor are cyclic and $R=1$. Each $U_i=N_i\cap W$ is Sylow in $N_i$ and $W\cap N=\prod U_i$. The point stabilizer $B$ contains $N_N(W\cap N)=\prod_i N_{N_i}(U_i)$, since $N_{D_*}(W\cap N)$ contains $W$ and is proper by core-freeness and $O_2(D_*)=1$. The latter equality follows by lifting a normal 2-core into $RW$ in $D$, or directly since any nontrivial normal subgroup of $D_*$ contains $N$.

For each factor let $W_i$ be the automorphisms induced on it by its stabilizer in $W$. The invariant-overgroup test (42) holds as stated in [OddLinear §1](../../B6/OddLinear.md). In fact two proper $W_i$-stable subgroups of $N_i$ containing $U_i$ cannot generate $N_i$. Otherwise adjoining $W$ to each and, when $m=2$, including their copies transported by a factor interchange, gives two proper overgroups of $W$ generating $D_*$. Each such overgroup intersects $N$ in just the indicated subgroup or product, by the $W$-invariance and the containment of $W\cap N$.

Take the indexed $K_C(G)$ answer on one factor via the preimage in $H\le N_G(Q)<G$. Use conjugation to transport it to a second factor if present, as in [K §5](Kernel.md#5-central-kernels-and-indexing). The following are precisely the parts of the earlier indexed sieve used here. It is important to retain the conditional status of those earlier calculations and the [Lie](../../HighRank/quasithin/Lie-review.md) and [sporadic](../../HighRank/quasithin/Sporadic-review.md) audits. The present argument reuses their finite certificates. It does not require a displacement hypothesis in the rows listed as excluded here.

* Tag 1. [Classical §2](../../B6/Classical.md) gives the rank exclusions and the invariant-overgroup tests for degrees seven and eight. Degree five reduces to the even linear group of degree two, and six to the odd group of degree two. Tag zero cannot give a nonabelian factor.
* Tag 2, indices 0–5. [Classical §§3–5](../../B6/Classical.md) uses rank, independent sign and characteristic-normalizer tests for the higher rows, including the odd symplectic case. The remaining rows are the linear groups in dimension two, linear or unitary in dimension three with odd fields necessarily prime, and the even symplectic four-space. The small binary dimension-three comparison is [EvenThree, introduction](../../B6/EvenThree.md).
* Tag 2, indices 6–12 and 14–16. Use the odd-rank and sign arguments of [Exceptional](../../B6/Exceptional.md) and [Special §1](../../B6/Special.md), and the two generating overgroups of [RankTwo](../../B6/RankTwo.md) and [Octagon](../../B6/Octagon.md) with [Specialization](../../HighRank/quasithin/Specialization.md) for the literal carriers. This leaves index 13, the Suzuki groups, in addition to the cases in the preceding bullet.
* Tag 3. Use the actual presentations and transition-witness comparisons in [SporadicRank](../../B6/SporadicRank.md), the characteristic or invariant subgroup tests in [SmallActors §1](../../B6/SmallActors.md), [BinaryActors](../../B6/BinaryActors.md), [Held](../../B6/Held.md) and [J4](../../HighRank/quasithin/J4.md). These eliminate all but $M_{11}$ and $J_1$. For those use only the finite group checks of [SmallActors §2](../../B6/SmallActors.md), including the involution product, ranks and automorphism tests.

We give the rest of the sieve below. In particular no module exclusion in the earlier papers predicated on (41) is being applied here.

## 4. Small ranks and the odd fields

For $M_{11}$ the automorphisms are inner and 2-rank at most two. Two copies are impossible by its noncyclic odd Sylow. For $J_1$ the automorphisms are inner and the 2-rank is at most three. Thus $k\ge4$ leaves only two copies of $J_1$. The coordinate-preserving part of $E$ is then elementary of rank at most six, and if $E$ contains an interchange this part embeds into one coordinate by commutation with the interchange, giving $k\le4$. In all cases $4\le k\le6$. Choose a nonidentity preserving $a\in E$ with first coordinate nontrivial, numbering accordingly. In that coordinate use the single involution class and the verified pair product of order 19 to choose an involution $w_1$ with $|a_1w_1|=19$. Take $w=(w_1,a_2)$, so $aw$ has order 19. In S3 the action of $g$ on $Y$ has order divisible by 19 since the kernel lies in $R$ and $\bar g=(aw)^2$. Thus its displacement rank is at least 18 by taking an element of order 19 in this cyclic image and using the length of the nontrivial Frobenius orbits on nineteenth roots. Indeed $2^9=-1\bmod 19$ and $2^6\ne1\bmod19$. This contradicts $2k\le12$.

The odd three-dimensional linear and unitary groups have one factor and $W$ has elementary rank at most three by the inner dimension and outer automorphism calculations of [OddThree §§1–2](../../B6/OddThree.md). For the odd projective linear groups of dimension two use [OddLinear §§1–2](../../B6/OddLinear.md) through the elementary rank bound. In one factor the defining degree is at most two and the rank of $W$ is at most three. In two factors the defining degree is one and the projection of the preserving part of $E$ into each automorphism group has rank at most two. If $E$ contains an interchange then $k\le3$ by the same projection argument as above. Otherwise $k\ge4$ forces $E$ to be the direct product of two fours in the two automorphism groups. In the first four take a nonidentity involution in $N_1$, possible since the inner subgroup has index at most two in $\mathrm{PGL}_2(p)$. Thus there is $a\in E$ supported in $N_1$. In that simple factor choose a conjugate with product with $a$ of even or odd order having nontrivial odd part by [EvenAffine §1](../../HighRank/balance/EvenAffine.md#1-a-two-element-test). As in E §2 we get an involution $w\in N_1$ with $aw$ of odd order greater than one. The second four lies in $B\cap B^w$, so $t\le2$, contradicting S1.

## 5. The rank-one actions in even characteristic

Suppose the factor is $\mathrm{SL}_2(q)$, $\mathrm{PSU}_3(q)$ or $\mathrm{Sz}(q)$ in even characteristic. Use the point actions and automorphism calculations in [Socle §4](../../B6/Socle.md), [EvenThree §§1,4](../../B6/EvenThree.md) and [Special §2](../../B6/Special.md), respectively. Only the independent calculation on projective points at the end of Socle §4 is used, without assuming $W$ abelian. In each factor $U_i$ is regular away from its unique fixed point $\infty_i$, and
$$
            B_i=N_{N_i}(U_i)
$$
is the stabilizer, a group $U_i$ extended by an odd cyclic torus acting transitively on the nonidentity involutions in $U_i$. These involutions together with identity are $Z(U_i)$ in the two nonabelian cases and $U_i$ in the linear case. In the unitary group the torus action on the central parameter is by norms and the involution test is the square on the first parameter. In the Suzuki group use the exponent $1+\theta$ from Special §2. Each torus is nontrivial for the admitted simple groups. Two point stabilizers at different points meet in an odd group. The unitary case has just one factor by the odd Sylow calculation in EvenThree §1.

Here $B\cap N=\prod B_i$. Indeed it contains that product. If an element of $B\cap N$ moves $\infty_i$ in any coordinate, adjoining it to the product gives the first stabilizer there and a conjugate stabilizer supported in that coordinate alone. A point stabilizer is maximal by double transitivity. We would get $N_i\le B$ and hence $N\le B$ since $W$ is transitive on the factors, impossible. In this argument the second supported stabilizer comes by conjugating the first supported one.

The group $E$ cannot exchange coordinates. Otherwise its commutator with a nonidentity odd torus element supported in one coordinate would be a nontrivial element of odd order in $E$, by normality in $B$. In each coordinate the induced elementary group $E_i$ is normalized by $B_i$. Its elements act trivially on $B_i/U_i$ because their commutators with $B_i$ are both inner and in $E_i$, hence in $U_i$. For this assertion $E_i$ normalizes $U_i$ since it comes from $W$, and the subgroup of inner automorphisms in $E_i$ is contained in $U_i$ by Sylow normality in $B_i$.

We check that $E_i$ is inner. For the Suzuki group the outer order is odd. For the linear group the only possible outer part is a field map, acting faithfully on the torus of order $q-1$. For the unitary group field maps act on the cyclic torus of order $(q^2-1)/\gcd(3,q+1)$ by the corresponding powers of two. This order exceeds $q-1$ for $q\ge4$, so no nontrivial field map of $\mathbb F_{q^2}$ acts trivially there, since every proper subfield has at most $q$ elements. In using this action, after the field map the remaining projective similitude normalizing $U_i$ acts trivially on the torus quotient. Indeed it fixes $\infty_i$ and after a multiplication in $U_i$ it fixes the opposite point as well, hence is diagonal. The diagonal outer index is odd. This proves the assertion.

It follows that $E\le\prod Z(U_i)$. Every projection is nontrivial by transitivity of $W$ and $k>0$. Commuting with a single supported torus gives a nonzero element supported in its coordinate alone, and the orbit under that torus then gives the entire $Z(U_i)$. Thus
$$
                         E=\prod Z(U_i).
$$

Take $a\in E$ nonidentity supported in coordinate one, and $w\in N_1$ an involution conjugate to $a$ with $aw$ of odd order greater than one, as in §4. It moves the first point $\infty_1$ since otherwise it would lie in $U_1$ and commute with $a$. Take $h$ lifting $w$ as in §2. For $s\in V-V_0$, the first coordinate of $\bar s$ is a nontrivial involution at $\infty_1$. Indeed the other coordinates are in point stabilizers unchanged by $w$, and $\bar s\notin B^w$. Choose $s'\in V'$ with image supported in the first coordinate, a nonidentity involution fixing $\infty_1^w$.

In coordinate one the two involutions have product of odd order. Otherwise a central involution in their dihedral group would commute with both, hence fix both of their unique points, contrary to the odd two-point stabilizer. A word in the pair therefore takes the second involution to the first by conjugation, and its permutation takes the second point to the first. The same word in $s,s'$ preserves all the other distinguished points. It gives $j\in\langle s,V'\rangle$ with $\overline{hj}\in\prod B_i\le B$, hence $X'^j=X$. This contradicts S2.

## 6. The even linear three-space

Let $N=\mathrm{PSL}_3(q)$ for $q=2^f\ge4$, with one factor and the groups and automorphism description of [EvenThree §§1–2](../../B6/EvenThree.md). Thus $U=N\cap W$ is upper unitriangular, and $W$ acts inside $U$ extended by field and graph automorphisms. Some element of $W$ has a graph component by the two generating parabolics and (42). Also $B$ contains the upper triangular subgroup in $N$. The group $E\cap U$ has rank at least $k-2>0$ since the elementary quotient contributions from graph and field are at most two. The two maximal elementary groups in $U$ are given by vanishing of one of the two neighboring entries, and the graph component interchanges them. As $E\cap U$ is $W$-invariant, it lies in their intersection $Z(U)$, the root group in position $13$. Conjugation by determinant-one diagonals supplies all nonzero scalar multiples there, so $E\cap U=Z(U)$.

Each element of $E$ centralizes this whole root group. A field component would act nontrivially on it, while the graph map (inverse transpose followed by coordinate reversal) is trivial on it. A graph component is also impossible since $[E,U]\le E\cap U=Z(U)$ whereas the graph interchanges the two neighboring entries modulo the center. Hence $E=Z(U)$.

Write $x(c)=1+c e_{13}$ and $y(c)=1+c e_{31}$ in projective notation. Take $a=x(1)$ and $w=x(1)y(1)x(1)$ interchanging the extreme coordinates. Then $aw$ has order three. For any $s\in V-V_0$ one has $\bar s=x(c)$ for $c\ne0$, and an element $s'\in V'$ has image $y(c^{-1})$. The word $j=ss's$ has image interchanging the two extreme coordinate lines with reciprocal scalings. Thus $\overline{hj}$ is diagonal in $N$, so belongs to $B$. This contradicts S2.

## 7. The even symplectic four-space

Let $N=\mathrm{Sp}_4(q)$, $q=2^f>2$. Use the identification in [Classical §4](../../B6/Classical.md) and the following parts of [EvenFour](../../B6/EvenFour.md). Its §1 shows there is one factor and the odd kernel $R$ is trivial, by the Sylow comparisons and transfer. Its §2 identifies the automorphism group, and the two generating parabolics there give an odd power of $\theta$ in the projection of $W$ by (42). Here $\theta^2$ is field squaring and the outer group is cyclic of order $2f$. None of these conclusions uses the displacement bound (41).

In the coordinates $u(a,b,c,d)$ of EvenFour §1 the center of $U=N\cap W$ is given by $a=c=0$. Indeed these parameters commute with every upper unipotent by multiplication, and vanishing of the commutator in position $13$ against all parameters forces $a=c=0$. Every involution in $U$ has $ac=0$ by squaring. Hence the image of $E\cap U$ on the additive pair $(a,c)$ lies in one axis. By (46) an odd graph power interchanges the axes, so $E\cap U\le Z(U)$. It is nontrivial since $k\ge4$ and the outer part is cyclic. The diagonal torus
$$
                    \operatorname{diag}(t,s,s^{-1},t^{-1})
$$
lies in $B$ and acts on the two central parameters $(b,d)$ by the independent multipliers $ts,t^2$ (or their inverses). The graph power interchanges those directions up to powers of two, so both occur in $E$. In detail one nonzero coordinate gives its full axis by subtracting its translates with the other coordinate fixed, and the graph power gives the second axis. The action of the cyclic outer group on this center is faithful since odd powers interchange axes and even powers act by the indicated field maps. As $E$ is abelian, this gives
$$
                              E=Z(U),\qquad k=2f .
$$

Reorder the last two basis vectors so that the alternating form has two identity off-diagonal blocks. In this order $E$ consists of upper unipotent block matrices with symmetric upper right block
$$
                       \begin{pmatrix}d&b\\ b&0\end{pmatrix}.
$$
Take
$$
   L=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
   a=\begin{pmatrix}1&L\\0&1\end{pmatrix},\qquad
   w=\begin{pmatrix}0&L\\L^{-1}&0\end{pmatrix}.
$$
Both matrices preserve the form, $a\in E$, $w$ is an involution and $aw$ has order three with no nonzero fixed vector by block multiplication. Thus $\bar g=(aw)^2$ has order three as well, and in $D$ the operator on $Y$ is precisely this element of $N$ because $R=1$.

We use the absolute simple modules from [EvenFour §3](../../B6/EvenFour.md#3-the-odd-classes-and-simple-modules), namely the $2^{2f}$ subsets of the $2f$ slots given by the natural four-space pulled back through $\theta^i$. The use of that result here is for an arbitrary moving $Y$ from §1. In particular $N$ acts nontrivially on it since the kernel lies in $R$. On extension of scalars, the composition factors for $N$ include a nontrivial module, since a 2-group of unitriangular transformations cannot represent the nontrivial perfect image. Their multiset is invariant under the cyclic shift by $\theta$. Indeed it is invariant under field squaring by the binary definition and under an odd graph power by the $W$ action, as in EvenFour §4.

Let $\omega$ be a primitive cube root of unity. On any even slot $\bar g$ has eigenvalues $\omega,\omega^2$ twice each since it is defined over the binary field and has no fixed vector. On an odd slot its eigenvalues are $1,1,\omega,\omega^2$. Indeed in the exterior square four eigenvalues are one and the invariant line and contraction quotient removed in constructing $\theta$ both have eigenvalue one. Thus on a one-slot orbit the sum of the displacement ranks is $6f$. For a tensor of $j\ge2$ slots the fixed dimension is at most $4^j/2$, since for every eigenbasis choice in the first $j-1$ slots at most two of the last four choices make eigenvalue one. Hence its displacement rank is at least $4^j/2\ge4j$. If its orbit length is $e$, the selected slots over the orbit cover all $2f$ positions, so $ej\ge2f$. Thus this orbit gives rank at least $8f$. The ranks add on a composition series for this odd-order operator by averaging. In all cases
$$
                          \dim[Y,g]\ge6f>2k ,
$$
contrary to S3. This completes the last row.

## 8. Arithmetic and conclusion

The new arguments in §§1–2 use only finite group and matrix tests on subgroups, elementary sections and permutation images of the given table. The bounded choice of $h$ can use an exponent below $2|H|^2$ by direct search. The induced maps of S1 and S2 have domains and ranges of cardinality at most $|H|$ and are enumerated in the function lists of [I, Theorem 1.4](../../OddOrder/01-arithmetic.tex#L180). The binary irreducible factor in S3 is chosen along a series in $Q/\Phi(Q)$ of length at most $\log_2|Q|$. Distinct composition factor lists can be compared by the finite refinement argument, or the module enumeration and character arguments of [ThreeModules §1](../../B6/ThreeModules.md) and EvenFour §3 can be used as in the [Lie review](../../HighRank/quasithin/Lie-review.md).

In §§3–7 the field sizes, dimensions and chart tables are given by the supplied indexed witnesses for the proper simple sections. All additional lists are primitive recursively bounded in those witnesses, including the tensor subsets of $2f$ slots, eigenbases for elements of order three or nineteen, and the field and torus parameters. The sporadic finite computations are precisely the earlier ones in §3, with no new presentation search. The arguments use the same v2 model identifications and the arithmetic qualifications recorded in those sources. In particular S3 requires only the earlier characteristic-zero-free module count, specialized to the odd product as shown. No completeness or reflection principle for a proof system is used.

Under the named inputs these exhaust all simple factors of $D_*$ and contradict $V\not\le Q$ outside (D3). With [Theorem R](Regular.md) this gives the desired containment for a minimal escape. It supplies a reduction to the [T17 orbit argument](../T17/Orbit.md), without any claim that its completion or the remaining cases of T20 have been proved.
