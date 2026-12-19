# T05.T. The seven moving planes

Continue [T05.R §3](Reduction.md) with $r=3$, $L$ odd and transitive on $A^\#$ and with movement. We show this case forces $P$ abelian. This is the overlap argument of [ClosedThree](../../HighRank/outer/ClosedThree.md) with the proper-section and Sylow adjustments made explicit.

## 1. Sylow comparison and a complement

At each $a\in A^\#$ the moving component $J_a$ of $X_a$ is unique. Its kernel is $\langle a\rangle$, and its moving space $V_a=A\cap J_a$ is a plane. The seven planes are distinct since the fibers have equal sizes dividing seven and a constant plane would be invariant. The components are isomorphic by transitivity. By N1, VI.1.3 and II.2, either each is $\mathrm{PSU}_3(4)$ or each is a projective line group with Sylow four.

We have $A\le Z(P)$. Identify $P$ with its image in each $X_a$ and write $Q_a=P\cap J_a$ inside the actual $P$. The group $Q_a$ is normal in $P$ since $P$ fixes $V_a$ pointwise and distinct components cannot contain its noncentral elements. Suppose the unitary option holds. The root subgroup $Q_a$ has derived group $V_a$ and each element outside $V_a$ has commutator set with $Q_a$ equal to $V_a$, by the nondegenerate polar form of the norm in II.2. For $a\ne b$, the intersection $Q_a\cap Q_b$ is central in each, since otherwise normality would force $V_a\le Q_b$ or the reverse. Hence
$$
 [Q_a,Q_b]\le V_a\cap V_b,\qquad |V_a\cap V_b|=2 .
$$
The induced automorphisms of $J_a$ by $Q_b$ fix $V_a$ and $Q_a/V_a$ pointwise, hence are inner by elements of $Q_a$ by the root calculation of [T05.N §3](NormalClosure.md) before the final correction into $V$. A nontrivial action on $Q_a$ would give the full commutator set of size four. Thus $Q_b$ centralizes $Q_a$ and acts on $J_a$ by inner elements of $V_a$.

In $J_a$ take a torus element rotating $V_a^\#$. Its commutators with $Q_b$ belong to $V_a$ by the preceding inner description, so it normalizes the image of $Q_bV_a$ in $X_a$. Adjust its lift through $U_a$ to normalize the actual $Q_bV_a$. The commutators are still in $V_a$, which is central there. It follows that this element fixes $Q_b'=V_b$ pointwise while fixing only $\langle a\rangle$ on $A$, impossible. This argument does not require a simultaneous lift normalizing $P$.

In the projective row, $P$ acts on $J_a$ by inner elements of $V_a$ by T05.N §3. The resulting retraction $P\to V_a$ has kernel on $A$ equal to $\langle a\rangle$, and kills $\Phi=P'P^2$. Taking all $a$ gives $A\cap\Phi=1$. Choose a projection $P/\Phi\to A$ identical on $A$. Transfer from $C$ to $A$ using this projection is the identity on $A$ by odd index and centrality. Average the conjugate homomorphisms under $N/C$ with its action also on the target (inner automorphisms of $C$ do not change the homomorphism). Their sum is still the identity on $A$, since $N/C$ is odd. Its kernel $D$ is normal in $N$, and
$$
 C=A\times D,\qquad P=A\times R,\qquad R=P\cap D.
 \tag{1}
$$
Here $R$ is strongly closed by fusion control on $P$ in T05.N §2. This complement construction works in any dimension given $A\le Z(P)$ and a retraction. If $R=1$ we are done, so assume $R\ne1$.

Let $d$ be **any** involution in $C$ and $S$ Sylow at two in $H_d$ through $A,d$. Then $S\le C$ and $S=A\times(S\cap D)$. In $X_d$ every moving component $J$ has abelian Sylow group. Otherwise a nonidentity square in its corresponding root group lies in $A\cap J$, impossible since the projection of $S$ to $A$ kills squares. Thus $S$ acts by inner elements of $V=A\cap J$ by T05.N §3 (it preserves $J$ since it fixes $V$ pointwise). Choose a rotating element in $J$ as in T05.R §2. It normalizes the image of $S$, since its commutators with $S$ are in $V$, and it lifts through $U_d$ to a member of $N_{H_d}(S)$ with commutators still in $V$. This lift preserves $A$ by strong closure, so normalizes $D$. Its commutators with $S\cap D$ are trivial, as $V\cap D=1$. The only inner element of $V$ commuting with the rotation is identity. Therefore in $X_d$
$$
 [S\cap D,J]=1 .
 \tag{2}
$$

## 2. One larger component

Fix an involution $y\in D$. By (2) and conjugation in $D$ it centralizes every indicated $J_a$ in $X_a$. Indeed $D\le H_a$ preserves $J_a$ since it fixes $V_a$ pointwise, and $R$ is Sylow in $D$. In the comparison of $H_y\cap H_a$ modulo its odd core, the simple subnormal group $J_a$ survives whole, with moving space $V_a$, on the $a$ side. This only requires centralization by $y$. On the $y$ side we can apply [T05.R §2](Reduction.md) verbatim because the operator imposed there is $a\in A$ and $A\le H_y$. There is room for only one moving group in $X_y$. A full retained plane can only supply that same plane, whereas we need all seven. Thus the group $J_y$ uses all of $A$ and is in the nonsoluble eight row of VI.1.3. In particular
$$
 O(C_{X_y}(a))=1\qquad (a\in A^\#).
 \tag{3}
$$
Here is the odd-kernel check, giving the part of the argument of [VI.8.1](../../Abelian/08-components.tex#L15) needed here directly in the simple group $J=J_y$. In $J$ the group $A$ is Sylow and
$$
 H=C_J(a)=\langle a\rangle\times (S\rtimes\Gamma),\qquad
 S=\mathrm{PSL}_2(s),\qquad N_0=N_J(A),\quad D_0=C_J(A).
$$
Here $S$ in this display denotes the projective factor, and $\Gamma$ is the possible odd cyclic field group of VI.1.3. Thus $O(H)=1$ since an odd normal subgroup centralizes $S$, and $C_H(S)=\langle a\rangle$ by III.8.3. Moreover $A\cap S$ is a Sylow four in $S$, whose centralizer in $S$ is itself by the dihedral calculation of III.8.1. Consequently the projection to $\Gamma$ has kernel $A$ on $D_0$. In particular $D_0$ is abelian, since $A$ is central there and the quotient is cyclic. Its odd part $D_1$ embeds in $\Gamma$.

The subgroup $N_0\cap H$ centralizes $D_1$ by projection to $\Gamma$. Its image in $N_0/D_0$ has order three and its conjugates generate that group of order $21$. Otherwise this stabilizer would be normal, hence trivial by faithfulness and transitivity on $A^\#$. Thus $N_0$ centralizes $D_1$. An odd-order automorphism $\alpha$ of $J$ fixing $H$ pointwise sends $n\in N_0$ to $n d_n$ with $d_n\in D_0$ since it fixes $A$. It fixes $D_0$ too, so iteration gives $d_n\in D_1$. Hence $n\mapsto d_n$ is a homomorphism killing $N_0\cap H$, necessarily trivial. Now $N_0,H$ generate $J$. Indeed their group contains every centralizer at $A^\#$ by transitivity, so if proper it would be strongly embedded by the unique-point argument of T05.R §1 since every involution of $J$ is conjugate into $A$. This contradicts solubility of strongly embedded subgroups in II.12.1. Thus $\alpha=1$.

Finally an odd normal subgroup of $C_{X_y}(a)$ centralizes $O_2(X_y)$ because $a$ centralizes it. It centralizes every other component by subnormality, and preserves $J_y$ since the nontrivial inner label of $a$ singles it out. Its intersection with $H$ is trivial, so it centralizes $H$ by normality of both. It therefore centralizes $J_y$ by the automorphism argument and vanishes by (3) of T05.N.

## 3. The mixed odd cores

For $a,u\in A^\#$ put $z=ay$. We claim
$$
 C_{U_a}(u)\le U_u,\qquad [C_{U_z}(u),A]\le U_u .
 \tag{4}
$$
Take $d=a$ or $z$. The image of $C_{U_d}(u)$ in $X_u$ is normal odd in $C_{X_u}(d)$ by lifting. It preserves $J_u$. Indeed $d$ acts there by the same inner element as $a$ by (2). For trivial action use subnormality in $C_{X_u}(d)$. Otherwise take the set of **all** centerless components preserved by $d$ with nonidentity inner action. Their unique inner involutions generate an elementary normal subgroup of $C_{X_u}(d)$, centralized by the odd normal image. Thus $J_u$ is preserved even if other components are permuted.

The action on $J_u$ is already supplied by $C_{U_d}(u,y)$ by parity on the odd fibers, since $y$ centralizes $J_u$. These elements lie in $U_y$ by (3), because $d$ and $a$ induce the same conjugation in $X_y$. Now $C_{U_y}(u)$ has odd normal image in $C_{X_u}(y)$ and therefore centralizes $J_u$ by subnormality. Hence $C_{U_d}(u)$ acts trivially on $J_u$.

For $d=a$ the image also centralizes the other components and $O_2(X_u)$ since $a$ does. For $d=z$, take its commutator with $A$. Its image centralizes the other components collectively and $O_2(X_u)$, since $A$ centralizes both and the image preserves them. In this second case the commutator still belongs to $C_{U_z}(u)$ as $A$ normalizes that group. The centralizer bound (3) of T05.N now proves (4).

Complete the first part of (4) on the eight $A$ by I.11.3. Then
$$
 W=\langle U_a:a\in A^\#\rangle\text{ is odd},\qquad M=WN<G.
$$
The second part gives $C_{U_z}(u)\le U_u C$ by the fixed-point decomposition of the odd group under $A$. Generation by the centralizers of a four in $A$ gives
$$
 U_{ay}\le M
 \tag{5}
$$
for every such $a,y$. This does not assert $U_{ay}\le W$.

## 4. A transport argument also used at a four

Fix $a\in A^\#$ and let $v$ be any conjugate of a fixed involution in $R$. It is not conjugate to $a$ by strong closure. Hence $|av|=2e$ is even. Its $2$-part is exactly two because the $2$-part of $\langle av\rangle$ is both inverted and centralized by $a$. Indeed $\langle a,(av)_{\!2}\rangle$ is a $2$-group, and any Sylow subgroup containing $a$ contains a conjugate of $A$ containing $a$ by strong closure. That conjugate is central there. Thus $a$ commutes with the $2$-part. Put $z=(av)^e$. In the dihedral group inside $H_z$, $az$ is conjugate to $v$ and $vz$ to $a$ since $e$ is odd.

Move $z$ into $P$ by $h\in H_a$. There $z^h=ay$ with $y\in R$ an involution by strong closure of $R$. The move can be done in $M$. Indeed in $X_a$ write the image of $h$ as a normalizer of $A$ followed by a member of $J_a$ using N1. The target $ay$ centralizes $J_a$ in $X_a$ by (2), so the last factor can be dropped. Lift the normalizer into $N\cap H_a$ and adjust by $U_a\le M$ to match the actual involutions over their common image by Sylow conjugacy. Hence assume $z=ay$ after a conjugation within $M$.

Take $S$ Sylow in $H_z$ through $A,y$. In $X_z$, the element $a=zy$ centralizes every moving group by (2), hence belongs to $O_2(X_z)$ by N1. Therefore its $H_z$-conjugate $vz$ belongs to $S U_z$. This lies in $M$ since $S\le C$ and (5) holds. As $z\in M$, the original $v$ lies in $M$. This places an entire nonidentity conjugacy class of the simple group $G$ inside a proper subgroup, impossible.

The same final argument applies to a central four with a complement (1) when $M$ is proper and already contains every $H_a$ and $N$. In that setting all transporters at $a$ belong to $M$, and (5) follows directly by four generation of $U_{ay}$ under $A$ as its fixed groups lie in the $H_u$. One only needs that $a$ belongs to $O_2(X_{ay})$. This follows by the same proof of (2), using the retraction and N1, or by excluding any moving group there as in [T05.F](Four.md).

Throughout, Sylow choices in a centralizer are made in that centralizer, including for the mixed involutions. Averaging uses at most $|G|$ homomorphisms of tables of order at most $|G|$. The comparisons and the transfer product are bounded as in T05.N and T05.R. No extra induction is used.
